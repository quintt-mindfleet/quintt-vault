---
title: "Edu OS — Environment, Config & Deployment"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-06-21
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-System-Architecture-v0.1]]"
  - "[[Edu-OS-Data-Architecture-v0.1]]"
  - "[[Edu-OS-AI-RAG-Tutor-Architecture-v0.1]]"
  - "[[Edu-OS-Refactor-Plan-v0.1]]"
  - "[[Edu-OS-Fresh-Build-Guide-v0.1]]"
  - "[[Edu-OS-Audit-Observability-and-Risk-Governance-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/08_Build-Guides/Edu-OS-Environment-Config-Deployment-v0.1.md
tags: [edu-os, build-guide, environment, config, deployment, infra, observability, scale]
---

# Edu OS — Environment, Config & Deployment

> The runtime substrate for the 5-repo Edu OS system: the environment ladder and parity rule, the
> configuration and secrets model, the data/state infrastructure (Postgres-of-record + Redis-
> ephemeral), the inference-serving seam, the deployment architecture and its test-gates, the
> observability plane, and the scale-by-infra-upgrade constraint. **Design grain:** this doc fixes
> *what the runtime must be*; the specific cloud-account/service/CI instantiation is pinned by the
> Stage-2 technical PMO.

## §1 — Scope & Placement
R30 owns the runtime environment, configuration, deployment architecture, the observability plane,
the inference-serving substrate, and the scale principle. It inherits the 5-repo layer topology
(ADR-P-004; restated BUILT in R05 §7), the single-Postgres data model (R09), the tutor/RAG runtime
(R08 / BUILT academy-tutor), and the audit/observability separation (R27 §3). It absorbs the BUILT
deploy reality: `academy-infra` is an empty scaffold and deploy mechanics live per-app-repo — so the
central infra plane is FRESH. It does **not** own BUILT-code disposition (R28), FRESH schema (R29),
the migration sequence (R23), the build sequence (R31), or the CI/CD *implementation* and cloud-
account *instantiation* (→ Stage-2 technical PMO).

## §2 — Environment Ladder & Parity
Three environments, **parity-enforced**: **dev** (development + functional QA), **staging**
(pre-production validation; production-equivalent config; the demo/UAT surface), **production** (live
institutional/government deployment). **Parity invariant:** all three run the *same managed stack*
(same Postgres+pgvector, same Redis, same inference seam, same RLS posture), differing only in scale
tier, data, and secrets — no environment-specific code paths. This closes the BUILT "works locally,
undefined in cloud" gap (empty infra repo; README-claimed-but-absent deploy): every environment is a
defined, reproducible target.
*Instantiation (→ Stage-2):* the managed services per environment. **Recorded lean:** cloud-first
(managed Postgres+pgvector, managed Redis, Bedrock inference, Render/Vercel hosting), no local — for
dev↔prod parity and a clean scale path.

## §3 — Configuration & Secrets Model
**12-factor:** all config in the environment, never in the repo; code identical across environments.
- **Connection:** Postgres DSN, Redis URL, inter-service URLs (the BUILT `ACADEMY_API_URL` pattern).
- **Secrets** (secrets-manager-sourced, never in repo): DB credentials, JWT signing key, inference-
  provider key, government-channel release credentials.
- **Identity/tenancy:** the JWT tenant-claim `current_tenant_id()` reads. **FRESH hardening
  (R09/R22):** the BUILT `user_metadata.tenant_id` fallback is *removed* — tenant_id resolves only
  from the authoritative `app_metadata` claim; config must not reintroduce it. Retrieval-scoped JWT
  carries the 5-min TTL (BUILT) + shared G1 public key for cross-repo verification.
- **Operational parameters:** RAG params (RRF k=60, similarity_floor 0.70, min_chunk_count 2 — BUILT,
  calibrated under R08), abstention threshold, model/provider selection, MV refresh cadence (§4),
  k-anonymity floor (→ ADR-P001).
- **Feature flags:** the BUILT `MOCK_RETRIEVAL` flag is **forced off** outside unit tests; flags gate
  Phase-2 seams (DP, ABAC) without code forks.

## §4 — Data & State Infrastructure
**System of record — Postgres (managed, +pgvector):** the single-Postgres pool model (R09) — the RLS
fiduciary perimeter (tenant isolation, consent gating, immutable hash-chained audit, aggregate govt
channel all live here). The connection pooler **must propagate per-request tenant context** (RLS-
benchmarked to ~10K tenants). pgvector (HNSW cosine, dim 768) is the retrieval store — no separate
vector DB. **Mongo excluded:** a store outside the RLS perimeter fragments the fiduciary boundary and
forces re-implementing tenant/consent/audit controls — a B2G/DPDP liability.
**Ephemeral coordination & cache — Redis (managed), FRESH:** the Orchestrator's shared ephemeral
state (circuit-breaker counters, rate limits, async dispatch/job state — R20), session/JWT cache, hot
read-cache (curriculum, aggregate dashboards). **Hard boundary rules:** ephemeral state only — keys
tenant-namespaced, TTL'd, **never a durable store of minor PII or learning content**; system of
record stays Postgres; no shadow record outside the audit/consent perimeter. *Deferrable in single-
instance dev; non-optional at horizontal scale* (per-instance memory can't hold shared breaker/rate
state).
**MV refresh:** `reachable_scope_mv` (scope/perf), `faculty_ops_analytics_mv` + `kpi_aggregates`
(aggregate, comprehension-only, k-floored), `faculty_workload_mv` need a defined cadence. **Mechanism
(trigger vs scheduled) is decided at R23 against live load; R30 owns the operational cadence + the
worker/scheduler infra that runs it.** Constraint: k-floored MVs re-suppress sub-k cells on every
refresh (ADR-P001) — no refresh path exposes an individual row.
**Residency:** data, cache, object storage, and inference pinned to an India region (BUILT
`BEDROCK_REGION=ap-south-1`) — B2G data-localization.

## §5 — Inference-Serving Substrate
**The seam (BUILT, KEEP per R28):** LiteLLM as the OpenAI-compatible gateway; the `LLMProvider`
interface (`generate()`/`healthCheck()`) is the **provider swap seam**; Bedrock is reached *through*
LiteLLM (default `bedrock/anthropic.claude-3-5-sonnet-…`, region `ap-south-1`). **FRESH:** the BUILT
system has the interface but no multi-provider factory/selection — R30 makes provider selection
config-driven (model + provider per environment) so the seam is actually swappable.
**R30 owns:** the LiteLLM deployment, the model/provider config surface, the inference timeout/retry
posture (BUILT retry+backoff; the tutor's G2 audit-before-respond hard-stop + 5-stage pipeline are
R08/R12, consumed here), and the in-region residency pin.
**Cost flag:** dev inference budget (e.g. the $100 Bedrock credit) covers **development + functional
QA only** — not load/scale testing or production. Production/scale inference is a separate budget →
Stage-2.

## §6 — Deployment Architecture
**Per-repo independent deploy.** The 5 layer-repos (frontend · api · tutor · platform · infra) deploy
on independent cadences — the BUILT pattern (CI/CD per app-repo, e.g. `academy-api/devops/
pipelines/`), retained; the central `academy-infra` plane is FRESH (empty scaffold).
**Deploy pipeline design** (per repo): `build → test-gate → deploy → health-check → rollback-on-
failure`. The **test-gate is mandatory** (QA-in-parallel, R31): no deploy without the repo's suite +
the compliance-invariant assertions passing (RLS/tenant-isolation, aggregate-only, no-behavioural-
inference, consent-gates — R31). The BUILT-claimed-but-absent RAGAS faithfulness gate (≥0.90) is
FRESH, in the tutor repo's gate.
**Inter-layer compatibility** is governed by the contract registry (R24): a layer-repo deploys
independently only while honouring its published contracts; contract-breaking changes are sequenced
(R31), not deployed unilaterally.
*Instantiation (→ Stage-2):* hosting targets (lean: Render backend, Vercel frontend), CI
implementation, pipeline-as-code.

## §7 — Observability Plane
Per R27 §3, observability is **external infrastructure** (structured logs, distributed tracing,
metrics) — **architecturally distinct from the compliance audit** (in-Postgres, hash-chained,
immutable; conflating them is a governance failure mode). R30 owns the design:
- **Tracing:** the C12 `trace_id` propagates across the 5 repos + the inference call.
- **Minimisation (Locked #2 / R27 §3):** logs/traces carry **no PII and no behavioural content** —
  operational metadata only. Hard infra rule.
- **Health/metrics:** per-service health endpoints (BUILT `healthCheck()` seam), breaker/error-rate
  metrics (R20), MV-refresh + queue-depth metrics.
*Instantiation (→ Stage-2):* the logs/traces/metrics backends (ABSENT in BUILT).

## §8 — Scale & Migration Principle
**Invariant: scale = upgrade infra, not rewrite code.** The architecture must satisfy: **stateless
services** (api/tutor/orchestrator) scale horizontally with all shared ephemeral state externalised
to Redis (§4); **externalised state** scales Postgres + Redis by managed-tier upgrade (the pooler
absorbs added instances); **named scale triggers** — pgvectorscale (vector store), MV pre-aggregation
(dashboards), the k-floor enforced *at materialisation* so scale never trades off the aggregate-only
guarantee. **Migration path:** MVP tier → larger managed tiers / read-replicas / partitioning (R09:
audit partitioning FRESH) as government-scale adoption lands — an *infra* operation, not an
architectural change. This is the contract that makes "approve MVP → scale massively" a procurement
reality, not a rebuild.

## §9 — BUILT vs FRESH
| Element | BUILT | FRESH |
|---|---|---|
| Postgres + pgvector (system of record, RLS) | Yes | partitioning; residency hardening |
| Per-app deploy pipelines | Yes (in app repos) | central infra plane (empty scaffold) |
| LiteLLM→Bedrock inference seam | Yes (interface + LiteLLM) | provider selection/factory; config-driven swap |
| RAG params + 5-stage pipeline | Yes | real retrieval wired (BUILT mocked) |
| Redis (ephemeral/cache/coordination) | — | Entire layer |
| Environment ladder + parity | — | Yes |
| CI test-gates (RLS / RAGAS / compliance-invariant) | — (RAGAS claimed, absent) | Yes |
| Observability plane (logs/traces/metrics) | — | Yes (minimised, audit-distinct) |
| MV refresh infra (scheduler/worker) | — | Yes |

## §10 — Governance Alignment
- **Observability minimisation** — no PII/behavioural content in logs/traces (Locked #2, R27 §3).
- **Redis boundary** — no durable minor PII/learning content outside the Postgres audit/consent
  perimeter (Locked #2/#4).
- **Aggregate channel infra** — the government release path runs on k-floored MVs / above-RLS
  aggregate views (R29 M8); no deploy/cache/observability path exposes an individual record to the
  government lane (Locked #1).
- **Residency** — India-region pin across data, cache, inference (DPDP / B2G localization).

## §11 — Cross-References & Open Flags
**Depends on:** R05 (topology), R09 (data architecture), R08 (tutor/RAG), R27 §3 (observability/audit
split), R28 (BUILT disposition), R29 (FRESH schema + MV definitions), ADR-P001 (residency, k-floor,
aggregate channel). **Feeds:** R31 (build sequence — env/deploy readiness gates each milestone), the
Stage-2 technical PMO (instantiation).
**Open flags:**
- **Instantiation → Stage-2:** cloud accounts/services/CI; hosting targets; observability tooling.
  (Lean: cloud-first — Supabase Pro / Bedrock / Render / Vercel.)
- **Inference budget:** $100 Bedrock = dev + functional QA only; scale/prod budget → Stage-2.
- **MV refresh mechanism** (trigger vs scheduled) decided at R23; R30 carries the cadence + worker.
- **Redis introduction point** in the build sequence (single-instance dev defers; horizontal-scale
  milestone requires it) → R31.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-21 | Initial Environment, Config & Deployment guide (design grain). Three parity-enforced environments; 12-factor config + secrets classes (user_metadata fallback removal carried); Postgres-of-record + Redis-ephemeral with boundary rules (Mongo excluded); LiteLLM→Bedrock swap seam with config-driven provider selection (FRESH); per-repo deploy with mandatory test-gates (RLS/RAGAS/compliance-invariant); observability plane minimised + audit-distinct (R27 §3); scale-by-infra-upgrade invariant; India-region residency pin. Instantiation deferred to Stage-2 technical PMO. Opens the env/deploy lane. | Founder (AG) — with Chief Product Architect |
