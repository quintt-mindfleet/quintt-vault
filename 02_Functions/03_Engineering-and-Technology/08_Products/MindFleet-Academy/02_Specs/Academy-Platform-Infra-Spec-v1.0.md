---
title: "Academy Platform — Infra Spec (SPEC-IN-001)"
doc_type: Specification
id: SPEC-IN-001
status: Specified
version: v1.0.1
date: 2026-06-03
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "academy-infra repo: CI/CD, deploy, secrets, observability, RAGAS-CI gate, ingest CI wiring + gated swap, contract-conformance, E2E, Swagger serving, command-centre dashboard deploy"
related:
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Academy-Platform-ADR-P006-OpenAPI-First-Contracts-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Academy-Platform-Platform-Spec-v1.0]]"
  - "[[Academy-Platform-Frontend-Spec-v1.0]]"
  - "[[Academy-Platform-Tutor-Spec-v1.0]]"
  - "[[Academy-Platform-API-Backend-Spec-v1.0]]"
  - "[[Academy-Platform-Assessment-Engine-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.
>
> **Known divergence — six statements.** §1 names the frontend deploy as **Cloudflare Workers** and carries no AWS anywhere: no ALB, no ECR, no SSM, no EC2. The current hosting decision is [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] and the executable sequence is [[BUILD-AWS-010-fly-to-aws-v1.0]], which **supersedes this spec for the migration** without amending it. The CI, secrets and observability *duties* this spec assigns to `academy-infra` all survive; only the substrate changes.

# Academy Platform — Infra Spec (SPEC-IN-001)

## §1 Purpose & Scope

`academy-infra` is the reliability / deploy / CI / observability substrate for the 5-repo Phase-1 topology (ADR P-004). It owns:

- **CI/CD pipeline** — build, test, and deploy orchestration across all repos
- **Deploy** — Cloudflare Workers (frontend), Supabase (platform + migrations)
- **Migration execution** — `supabase db push`, gated, with rollback (PL-D2)
- **Secrets** — management, rotation, access control (IN-D3)
- **Observability hosting** — Langfuse / Metabase / Grafana
- **RAGAS-CI gate** — per-build quality gate wired to tutor/corpus paths (§9)
- **Contract-conformance CI** — yaml-lint + implementation-vs-spec, drift=build-fail (P-006 AP6.4)
- **Ingest CI wiring + gated swap** — CI-on-canon-commit trigger; halts at MANIFEST gate; swap is manually gated (IN-D4)
- **E2E harness** — Playwright critical-path suite, pre-prod-promotion gate (IN-D7)
- **Swagger serving** — dev/staging always-on; prod OFF Phase-1 (IN-D6)
- **Thin command-centre dashboard deploy** — Metabase / Langfuse aggregation layer (P-004)

This spec does **not** own:

- Application code and contracts → academy-frontend, academy-api, academy-tutor, academy-platform
- The ingest code itself → academy-platform `/ingest` module (SPEC-PL-001 §3 PL-D1)
- Contract definition and codegen → `@academy/contracts` in academy-platform (PL-D4)
- The Bedrock DPA → legal / counsel (ADR P-001 FIX-3; pre-launch dependency tracked AP-053, §10)

This spec is an **implement-map** across locked obligations plus eight infra decisions. It composes locked canon (ADR P-001, P-002, P-003, P-004, P-006, SPEC-PL-001, Corpus-Boundary v1.0.2) and does not restate it.

## §2 CI/CD Platform + Environments — IN-D1, IN-D2

**IN-D1 — CI/CD platform:**
GitHub Actions — native to the repo host; integrates Wrangler (Cloudflare Workers deploy) and the Supabase CLI (`supabase db push`). Reversible engineering-lane choice; Mano to confirm before pipeline scaffolding.

**IN-D2 — Environment strategy: three-tier:**

```
local dev  →  staging  →  production
```

- **local dev** — developer machine; no CI gate; developer discretion
- **staging** — merge to `main` → CI gates fire automatically → auto-deploy to staging on all gates green
- **production** — manual gated promotion from a green staging build; no auto-deploy to prod

**CI gates (every build, every merge to main):**
- yaml-lint + contract-conformance (P-006 AP6.4; drift=build-fail)
- RAGAS 4-dim build-gate (§9; failure blocks deploy)
- Unit / integration tests

**Pre-prod-promotion gate:**
- E2E critical-path suite (§8) — runs before staging→prod manual promotion, not on every commit

## §3 Deploy Targets (locked obligations)

| Target | Deploy mechanism | Source | Notes |
|---|---|---|---|
| academy-frontend | Fly.io — frontend application `mindfleet-academy-frontend` serving `https://learn.quintt.co.in` | Build artifact from academy-frontend | FE-D1 (SPEC-FE-001 §2); ADR P-004 row 5. See §12 Live Production Reconciliation — this row was historically Cloudflare Workers; corrected here to remove self-contradiction. |
| academy-platform (Supabase) | `supabase db push`, gated, with rollback | Migration files from academy-platform | PL-D2 (SPEC-PL-001 §2); infra CI only; platform engineers never trigger prod migrations |
| LiteLLM gateway | Fly.io — gateway deployed 2026-09-24 | academy-tutor consumes | P-001: all model calls route through LiteLLM; no direct Bedrock calls from app code. **Deployed 2026-09-24 to region `sin` (Singapore) — NOT `bom` (Mumbai) as ADR P-001 v1.0.2 requires. Region availability under this Fly org unresolved as of this date. OPEN COMPLIANCE GAP — Founder decision required: resolve bom access, or ratify ADR amendment.** |
| nomic-embed-text v1.5 | On-prem (Mac Mini Pro, AI-ML-Infra §2.1) — infra provisions + monitors | academy-platform ingest consumes | P-001 / P-002; 768-dim cosine; existing deployment |
| Thin command-centre layer | Infra deploys (Metabase / Langfuse dashboards wired to C6 read-lane) | academy-platform `quintuple_command_ro` read-path | ADR P-004 folded concerns: "Phase-1 surface = Metabase/Langfuse + a thin aggregation layer deployed from infra" |

The embedding service (nomic-embed-text v1.5) runs on existing Mac Mini Pro infrastructure (AI-ML-Infra §2.1); infra owns its health monitoring and restart SOPs. LiteLLM gateway hosting moved to Fly.io (target row above; region flag open).

## §4 Secrets — IN-D3

No secret may be committed to any repo. Two primary stores for Phase-1: GitHub Actions encrypted secrets (CI context) and Cloudflare Workers secrets (frontend runtime). On-prem secrets stay on-prem.

| Secret | Store | Scope | Notes |
|---|---|---|---|
| Supabase service-role key | GitHub Actions encrypted secrets | CI only — migration execution (PL-D2) | Never in app runtime; never in CF Workers secrets |
| Cloudflare API token (Wrangler deploy) | GitHub Actions encrypted secrets | CI only | Scoped to academy-frontend deployment |
| RAGAS eval API key (if managed LLM judge) | GitHub Actions encrypted secrets | CI only | On-prem preferred; only if RAGAS uses a managed model for eval |
| Bedrock credentials (AWS) | On-prem LiteLLM gateway box — config only | Gateway config; never cloud | Never in GH Actions or CF Workers; stays on-prem per P-001 |
| LiteLLM config (model ARNs, rate limits, routing) | On-prem gateway box — config only | Gateway config; never cloud | Per P-001: model identity never exposed to app code |
| Langfuse API key | Appropriate runtime store (service environment) | academy-tutor runtime logging | In-region; Langfuse self-hosted (§6) |
| `quintuple_command_ro` credentials | Infra secrets store (GH Actions or equivalent) | C6 read-lane only | Never exposed to customer surfaces or app runtime |
| Ingest swap credential (Supabase service-role for atomic swap) | Infra secrets store — Founder/infra owner only | Manual gated swap step only (§5) | Not held by CI runner; held by Founder / infra owner; never automated |

**Rotation policy:** quarterly + on-incident. Rotation owner: Founder + infra owner. No third-party secrets manager (Vault / Doppler) for Phase-1 — GH Actions encrypted secrets and CF Workers secrets are the Phase-1 tooling. Mano to confirm tooling before pipeline scaffolding.

## §5 Ingest CI Wiring + Gated Swap — IN-D4

**Platform ↔ infra boundary:**
- academy-platform **owns** the `/ingest` code, the blue-green procedure, and the Index-build Runbook (PL-D6 / AP-048)
- academy-infra **owns** the CI wiring, the gated-swap mechanism, and the swap credential

**CI-on-canon-commit trigger:**
When a commit lands on the canon vault (curriculum content update), infra CI fires the ingest job (CLI invocation of academy-platform `/ingest`). The job executes and HALTS — it does NOT auto-swap:

1. **Build new (blue) HNSW index in parallel** — does not overwrite the live index
2. **Run leakage-grep STOP gate** (Corpus-Boundary v1.0.2 §Verification) — any hit aborts; no further steps; CI job fails
3. **Emit MANIFEST** (`files_indexed · files_excluded · files_rejected · path_anomalies`)
4. **HALT** — the CI job stops here; the atomic swap is not performed by the CI runner

**Gated swap (manual, Founder-approved):**
After the CI job halts and the MANIFEST is emitted, the atomic pointer swap (PL-D1 blue-green step 4) is a **separate, manually-triggered step** requiring:
- Founder MANIFEST review (files_indexed, files_excluded, path_anomalies)
- Leakage-grep pass confirmed (CI step 2 green)
- Swap credential held by Founder / infra owner — the CI runner does not hold it

The prior index is retained for one cycle as rollback target (SPEC-PL-001 §3 blue-green step 5).

This design preserves the governance gate (PL-D1; Corpus-Boundary §Verification) — the atomic swap cannot happen without Founder MANIFEST review, regardless of CI automation. Full CI automation of the swap step is deliberately prohibited.

## §6 Observability — IN-D5, IN-D8

Three surfaces. Hosting driven by DPDPA in-region discipline (ADR P-001 / AIGF §2.2): surfaces holding student data must run in-region.

**Langfuse — tutor per-turn traces (IN-D8: self-hosted, India region)**

Holds `tenant_id · student_id (pseudonymous) · query_hash (SHA-256) · retrieved_chunk_ids · retrieved_text · answer · citations · style_mode · model_version · latency_ms · token_cost · timestamp`. Contains student interaction data — **self-hosted, India region** (DPDPA reasonable-security-measures obligation per P-001). Trace-debug uses `query_hash + retrieved_chunk_ids + answer`; raw query text is never persisted in the observability store. DPDPA data-minimization governs the observability store and supersedes ADR P-001's 'question' field.

Scope: model cost per turn, p50/p95 latency, abstention rate, per-model routing decisions, session grouping by cohort (P-001 §Observability); retrieval latency, chunk retrieval hit-rate (P-002 §Observability).

Alert: daily inference-spend ceiling — Founder sets ₹ figure at launch; alert fires at 80% of ceiling.

**Metabase — corpus/HNSW ops + command aggregation (IN-D8: self-hosted, India region)**

Reads the India Supabase. Contains no student PII but reads student-adjacent operational data — **self-hosted, India region** (DPDPA alignment).

Scope: pgvector index size and p95 query-latency trend (Phase-2 Qdrant upgrade signal per P-002 §Observability); corpus boundary audit (files_indexed, agent_scope audit); aggregate cost/performance dashboard for Founder review (P-001 §Observability); thin command-centre aggregation (P-004).

Alert: pgvector p95 query-latency threshold — value set at launch, tuned post-data; crossing threshold is the Phase-2 Qdrant migration signal.

**Grafana — system metrics, no student data (IN-D8: flexible)**

Scope: infra error-rate, uptime, resource utilisation. The admin console surfaces three headline infra numbers then links out to Grafana; system observability is never rebuilt in-app (DS-001 §5 principle 6; SPEC-FE-001 §6 obligation 6).

No student data in scope → Grafana Cloud free tier or self-hosted both acceptable. Alert: error-rate threshold, uptime SLA. Mano to confirm hosting.

Alert threshold values (spend ceiling, latency trigger, error-rate) are set at launch and tuned with data — not locked in this spec (IN-D5).

## §7 Swagger Serving — IN-D6

Per ADR P-006 AP6.3 policy:

| Environment | C1 (student-facing API) | C2 internal (api→tutor) |
|---|---|---|
| Dev | Always on | Always on (separate internal-only instance, P-006 AP6.5) |
| Staging | Always on | Always on |
| Production | **OFF — default Phase-1** | OFF |

Production Swagger is disabled for Phase-1. The full C1 API surface is not publicly enumerable in production (P-006 AP6.3: "gated behind admin auth or disabled"). Admin-gated re-enable is available if a later prod need arises; the decision to re-enable requires Founder approval.

The internal C2 (academy-api → academy-tutor) Swagger UI is a **separate instance**, never public (P-006 AP6.5: "Internal Swagger UI may be a separate instance").

## §8 Contract Tests + E2E — IN-D7

Lives in academy-infra (absorbed from qa, ADR P-004 Folded concerns: "Contract tests and E2E live in academy-infra").

**Contract-conformance (P-006 AP6.4) — every build:**
- yaml-lint + implementation-vs-spec conformance
- Drift = build-fail; no exceptions
- Covers C1 (student API) and C2 (api→tutor internal) per P-006 AP6.5

**E2E harness:**
- Toolchain: **Playwright** — reversible; Mano to confirm before harness scaffolding
- Gate: **pre-prod-promotion** — runs before staging→prod manual promotion, not on every commit
- Phase-1 critical paths:
  1. **Enrollment funnel** — account → onboarding → plan → payment → active (SPEC-FE-001 §5 state machine end-to-end)
  2. **Tutor turn** — respond path (citation render visible, audit microline present); abstain path (abstention block rendered correctly); citation chip click-to-expand
  3. **Assessment → credential** — capstone/viva submission; certificate issuance + public verify link functional

Phase-1 scope is critical paths only. Full regression coverage is Phase-2 (aligned with academy-qa split, ADR P-004 DSD-P004-01).

## §9 RAGAS-CI Gate (locked obligation)

Per ADR P-003 D-C1 + SPEC-TU-001 §10. Wired to tutor/corpus paths (ADR P-004 Day-0 provisions: "RAGAS eval gate in CI — academy-infra, wired to tutor/corpus paths").

| Dimension | Threshold |
|---|---|
| Faithfulness | ≥ 0.90 |
| Answer relevancy | ≥ 0.85 |
| Context precision | ≥ 0.80 |
| Context recall | ≥ 0.80 |

Gate runs on **every build** before deploy. Failure blocks release. Applies per `style_mode`: all six modes (SPEC-TU-001 §10 / §5) must independently clear the faithfulness threshold ≥ 0.90. The golden Q&A set (AP-045, to-author, P-003 D-C2) is the eval data — it lives in the academy-tutor test suite and is the Phase-1 gate dependency for this CI job.

## §10 Pre-Launch Dependencies

**Bedrock DPA (AP-053) — launch-blocking.**

Phase-1 launch is gated on a DPDPA-compliant AWS Data Processing Agreement covering Bedrock inference (Mumbai, ap-south-1) being executed before any student query data flows through it (ADR P-001 FIX-3 verbatim: "Phase 1 launch is GATED on a DPDPA-compliant AWS Data Processing Agreement covering Bedrock inference (Mumbai, ap-south-1) being executed before any student query data flows through it").

This is a legal/commercial action (counsel / legalpod) — not an infra engineering deliverable. Infra cannot clear it.

**Infra constraint:** do not connect Bedrock to live student data until the DPA is confirmed and recorded. The LiteLLM → Bedrock route may be tested with synthetic data pre-DPA; student data is blocked at the gateway level until DPA confirmation is received. This constraint applies regardless of technical readiness.

## §11 Forward Refs / Open

| Item | Status | Notes |
|---|---|---|
| Index-build Runbook (AP-048) | Not Started | Platform-authored (06_Runbooks/); infra wires the CI per §5 |
| Alert threshold values | Launch-set | Langfuse spend ceiling (₹), Metabase p95 latency trigger, Grafana error-rate — set at launch, tuned with data |
| Mano confirmations | Open | CI platform (IN-D1 GitHub Actions), secrets tooling (IN-D3), E2E toolchain (IN-D7 Playwright), observability hosting (IN-D8 Grafana) |
| Bedrock DPA (AP-053) | Not Started | ADR P-001 FIX-3; legal gate; launch-blocking; counsel/legalpod action |
| Mentor escalation-queue surface (AP-054) | Not Started | SPEC-AP-001 §4 G3 fully specifies backend (mentor claim/resolve flow G3.3/G3.4); no UI in DS-001 11-surface inventory (SPEC-FE-001 §11); pre-launch functional gap — not infra scope; separate design + Cowork packet |
| academy-qa split | Deferred | ADR P-004 DSD-P004-01: split infra→standalone academy-qa repo at IaC + contract-surface maturity; Phase-2 default |
| RAGAS golden Q&A set (AP-045) | Not Started | P-003 D-C2; lives in academy-tutor test suite; coverage = all modules + abstention cases; Phase-1 gate dependency for §9 |

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-03 | Specified. academy-infra implement-map + 8 decisions. IN-D1 GitHub Actions; IN-D2 local/staging/prod, prod=gated manual promotion; IN-D3 secrets (GH Actions + CF Workers secrets, service-role CI-only, Bedrock creds on-prem, rotation policy); IN-D4 ingest CI builds+halts at MANIFEST gate, manual gated swap; IN-D5 alert categories (thresholds launch-set); IN-D6 Swagger prod-OFF Phase-1 + internal C2 separate; IN-D7 Playwright critical-path E2E, pre-prod gate; IN-D8 Langfuse+Metabase self-hosted in-region, Grafana flexible. Bedrock DPA pre-launch dependency (AP-053). Founder-ruled. | Anand Ganesan (Founder & MD) |
| v1.0.1 | 2026-06-04 | §6 Langfuse field list: raw `query` → `query_hash (SHA-256)`; DPDPA data-minimization governs observability store and supersedes ADR P-001's 'question' field; trace-debug uses query_hash + retrieved_chunk_ids + answer. AG ruling (option a) applied — closes contradiction with BUILD-IN-001 and PMO-IN v1.0.1-amendment banners. | Build-governance engine |


## §12 — Live Production Reconciliation (AP-S12, 2026-08-20)

The original infrastructure specification remains the design baseline, but the live commercial deployment profile is now reconciled as follows.

### Current deployment profile

The production frontend and API run on Fly.io. The frontend application is `mindfleet-academy-frontend` serving `https://learn.quintt.co.in`; the API is `mindfleet-academy-api`. Cloudflare Workers is not the active frontend runtime, and no Cloudflare nameserver migration was performed. Supabase remains the application database and migration authority.

### Current secrets and email profile

Supabase Custom SMTP uses verified Zoho ZeptoMail for transactional Auth email. Google OAuth credentials, Supabase keys, SMTP credentials, payment credentials, and service-role keys remain external secrets and must never be copied into Vault documentation.

### Release governance

The live operating baseline is documented in [[Production-Release-and-Observability-Baseline-v1.0]]. Production releases use isolated non-main branches, exact SHA verification, build/typecheck/test gates, coordinated frontend/API deployment where contracts change, verified rollback references, canary smoke tests, and explicit acceptance or rollback decisions. A push to GitHub is not evidence of production deployment.

### Observability

Frontend requests carry stable request IDs across retry attempts. The API accepts or generates `X-Request-ID`, returns it in response headers, and logs safe request duration/status metadata. Browser diagnostics record route, status, duration, outcome, and retry count without credentials or learner content. This is the current baseline; a full Academy observability product specification remains a separate future work item.

### Database migration control

Production Supabase migrations are applied through the controlled `academy-platform` workflow after the complete pending migration set is inspected. The migration process must stop if unrelated migrations are pending. The migration-0024 hypothesis for the admin-students incident [[INC-001-admin-students-500]] was rejected in read-only production verification — 0024 was already applied and is not the cause; the actual fix was API release v18 (commit `0de37b7`, deployed 2026-08-20), and the incident is resolved.

## CHANGELOG — AP-S12 RECONCILIATION

| Version | Date | Change | Author |
|---|---|---|---|
| v1.2-live-reconciliation | 2026-09-24 | Corrected §3 deploy-target rows to the live Fly.io profile: row 1 Cloudflare Workers → Fly.io (note added per Write 1); LiteLLM gateway on-prem → Fly.io with region flag — deployed `sin` (Singapore), NOT ADR-required `bom` (Mumbai), OPEN COMPLIANCE GAP flagged. Corrected §12 migration text: migration-0024 hypothesis rejected; INC-001 resolved via API v18 (commit `0de37b7`, 2026-08-20). | Founder-approved work record |
| v1.1-live-reconciliation | 2026-08-20 | Reconciled Fly.io deployment, ZeptoMail SMTP, release/rollback policy, request observability, and controlled migration rules with live commercial operation. Historical Cloudflare/On-Prem design remains preserved as prior baseline pending formal amendment. | Manus AI / Founder-approved work record |
