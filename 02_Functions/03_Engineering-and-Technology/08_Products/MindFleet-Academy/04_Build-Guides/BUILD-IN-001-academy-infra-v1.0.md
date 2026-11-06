---
title: "Academy Platform — Build Guide: academy-infra (BUILD-IN-001)"
doc_type: Build Guide
id: BUILD-IN-001
status: living
version: v1.0.2
date: 2026-06-04
last_updated: 2026-08-10
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "academy-infra repo developer build guide: CI/CD, deploy targets, secrets, ingest CI wiring, observability, contract tests, RAGAS gate, pre-launch dependencies"
related:
  - "[[Academy-Platform-Infra-Spec-v1.0]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[Academy-Platform-ADR-P006-OpenAPI-First-Contracts-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Academy-Platform-Platform-Spec-v1.0]]"
  - "[[Academy-Platform-Contract-Registry-v1.0]]"
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[PMO-academy-infra-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.
>
> **Known divergence.** This build guide describes the standing shape of `academy-infra`. For the Fly → AWS migration it is **superseded by** [[BUILD-AWS-010-fly-to-aws-v1.0]]. Note the naming rule: `BUILD-xx-NNN` in the vertical is a *build guide* (how a repository is built); the same prefix in [[Build-Packets-Index-v1.0]] is an *executable packet* (work to do now).

# Academy Platform — Build Guide: academy-infra (BUILD-IN-001)

## §0 Quick-Start

> **[PROPOSED — Mano confirm]** Directory layout reflects spec-grounded paths for `.github/workflows/`, `deploy/`, `ingest/`, `observability/`, and `tests/`. Module structure is PROPOSED; confirm before scaffolding. **IN-D1 gate: GitHub Actions must be confirmed by Mano before CI scaffold.** Source: SPEC-IN-001 §2 (## §2 CI/CD Platform + Environments — IN-D1, IN-D2).

> **NOTE: SPEC-IN-001 §6 (v1.0.1):** observability store holds `query_hash`, not raw query (DPDPA). This guide applies that ruling from birth. See §4.3.

### Directory Tree

```
academy-infra/
├── .github/
│   └── workflows/
│       ├── ci.yml               # IN-D1: yaml-lint + contract-conformance + unit/integration + RAGAS gate
│       ├── deploy-staging.yml   # IN-D2: auto-deploy on all CI gates green
│       └── deploy-prod.yml      # IN-D2: manual gated promotion (Founder approval)
├── deploy/
│   ├── cloudflare/              # Wrangler deploy — academy-frontend [SPEC-IN-001 §3 target 1]
│   ├── supabase/                # supabase db push + rollback [SPEC-IN-001 §3 target 2]
│   └── onprem/                  # nomic config only (Mac Mini Pro) [SPEC-IN-001 §3 target 4]; LiteLLM deploys to Fly.io (region flag: deployed `sin`, not ADR-required `bom` — see §4.2 row 3 / §10) [SPEC-IN-001 §3 target 3]
├── ingest/
│   ├── trigger.sh               # CI-on-canon-commit trigger (SPEC-IN-001 §5 IN-D4)
│   ├── leakage-grep.sh          # STOP gate — Corpus-Boundary ## Verification & Audit → ### Leakage-Grep Discipline
│   └── swap.sh                  # manual gated atomic swap (Founder-approved; SPEC-PL-001 §3)
├── observability/
│   ├── langfuse/                # self-hosted config, India region, query_hash discipline (IN-D8)
│   ├── metabase/                # self-hosted config, India region (IN-D8)
│   └── grafana/                 # [PROPOSED — hosting flexible; IN-D8]
├── tests/
│   ├── contract/                # yaml-lint + conformance (IN-D6; ADR P-006 AP6.4)
│   ├── e2e/                     # Playwright 3 critical paths (IN-D7) [PROPOSED — Mano confirm]
│   └── ragas/                   # RAGAS CI gate (ADR P-003 D-C1)
└── runbooks/                    # operational runbooks (AP-048 location)
```

Ingest paths grounded in SPEC-IN-001 §5 (## §5 Ingest CI Wiring + Gated Swap — IN-D4) and SPEC-PL-001 §3 (## §3 Surface 2 — Vector Store + Ingest). Test lanes grounded in SPEC-IN-001 §7 (## §7 Swagger Serving — IN-D6), §8 (## §8 Contract Tests + E2E — IN-D7), §9 (## §9 RAGAS-CI Gate (locked obligation)).

### Tech Stack (pinned)

| Component | Version / Value | Locked? | Source |
|---|---|---|---|
| GitHub Actions | [PROPOSED — Mano confirm; IN-D1 gate blocks CI scaffold] | No | SPEC-IN-001 §2 (## §2 CI/CD Platform + Environments — IN-D1, IN-D2) |
| Wrangler (CF Workers deploy) | [PROPOSED — Mano confirm version] | No | SPEC-IN-001 §3 (## §3 Deploy Targets (locked obligations)) |
| Supabase CLI (migration deploy) | [PROPOSED — Mano confirm version] | No | SPEC-IN-001 §3 (## §3 Deploy Targets (locked obligations)) |
| LiteLLM gateway | Fly.io — deployed 2026-09-24 to region `sin` (Singapore), NOT ADR-required `bom` (Mumbai) | Region flag OPEN — compliance gap, ADR P-001 v1.0.2 `bom` not satisfied | SPEC-IN-001 §3 (target 3); ADR P-001 v1.0.2 |
| nomic-embed-text v1.5 | On-prem, Mac Mini Pro, 768-dim cosine | Yes — re-embedding = full index rebuild | ADR P-002; SPEC-IN-001 §3 (target 4) |
| Langfuse | Self-hosted, India region | Yes — residency rule; query_hash not raw query (see Note above) | SPEC-IN-001 §6 (## §6 Observability — IN-D5, IN-D8) |
| Metabase | Self-hosted, India region | Yes — residency rule | SPEC-IN-001 §6 (## §6 Observability — IN-D5, IN-D8) |
| Grafana | [PROPOSED — hosting flexible] | No | SPEC-IN-001 §6 (## §6 Observability — IN-D5, IN-D8) |
| Playwright (E2E) | [PROPOSED — Mano confirm; IN-D7 gate] | No | SPEC-IN-001 §8 (## §8 Contract Tests + E2E — IN-D7) |
| RAGAS eval framework | [PROPOSED — confirm Python toolchain] | No | SPEC-IN-001 §9 (## §9 RAGAS-CI Gate (locked obligation)); ADR P-003 D-C1 |
| OpenAPI validator (yaml-lint) | [PROPOSED — Mano confirm] | No | ADR P-006 AP6.4; SPEC-IN-001 §7 (## §7 Swagger Serving — IN-D6) |

### Bootstrap (local dev only)

```bash
# GATE: Confirm IN-D1 (GitHub Actions) with Mano before CI scaffold.

# CI is the primary driver — there is no local "bootstrap" equivalent.
# Local tooling confirm steps:

# Contract lint [PROPOSED — confirm toolchain with Mano]
cd tests/contract && [PROPOSED]

# RAGAS eval local run [PROPOSED — confirm Python venv + RAGAS version]
cd tests/ragas && [PROPOSED]

# Playwright local E2E [PROPOSED — confirm toolchain with Mano]
cd tests/e2e && [PROPOSED]

# Staging deploy (CI-managed — do NOT run manually in production)
# deploy-staging.yml triggered by CI green

# Production deploy — MANUAL GATED ONLY (Founder approval required)
# deploy-prod.yml triggered manually after green staging + E2E gate
```

---

## §1 Intent

academy-infra is the reliability, CI/CD, and observability layer for the MindFleet Academy Platform. It owns the 3-tier CI/CD pipeline (IN-D1/D2), all 5 deploy targets (SPEC-IN-001 §3), secrets management (IN-D3), ingest CI wiring + gated atomic swap (IN-D4), observability stack (IN-D5/D8), contract tests + E2E harness (IN-D6/D7), RAGAS CI gate (ADR P-003 D-C1), and pre-launch dependency tracking (AP-053 Bedrock DPA, LAUNCH-BLOCKING).

**Boundary:** academy-infra does NOT own `/ingest` code logic — that is academy-platform's responsibility (SPEC-PL-001 §3 (## §3 Surface 2 — Vector Store + Ingest)). Infra owns the CI wiring, gated-swap mechanism, and swap credential around that code.

## §2 Scope — 8 Concern Areas

From SPEC-IN-001 §2–§11:

| Area | SPEC-IN-001 section | Decision ID(s) |
|---|---|---|
| CI/CD platform + environments | §2 (## §2 CI/CD Platform + Environments — IN-D1, IN-D2) | IN-D1 (GH Actions), IN-D2 (3-tier) |
| Deploy targets (5 locked obligations) | §3 (## §3 Deploy Targets (locked obligations)) | — (locked by spec) |
| Secrets management | §4 (## §4 Secrets — IN-D3) | IN-D3 (8-secret table) |
| Ingest CI wiring + gated swap | §5 (## §5 Ingest CI Wiring + Gated Swap — IN-D4) | IN-D4 |
| Observability stack | §6 (## §6 Observability — IN-D5, IN-D8) | IN-D5 (alert thresholds), IN-D8 (Langfuse/Metabase/Grafana) |
| Swagger UI serving + contract tests | §7 (## §7 Swagger Serving — IN-D6) + §8 (## §8 Contract Tests + E2E — IN-D7) | IN-D6, IN-D7 |
| RAGAS CI gate | §9 (## §9 RAGAS-CI Gate (locked obligation)) | ADR P-003 D-C1 |
| Pre-launch dependencies | §10 (## §10 Pre-Launch Dependencies) | AP-053 (LAUNCH-BLOCKING) |

## §3 Non-Goals

- **No /ingest code logic** — academy-platform owns it (SPEC-PL-001 §3)
- **No migration authoring** — academy-platform owns migrations (SPEC-DM-001 v1.2 §7 (## 7. Migration Sequence))
- **No openapi.yaml authoring** — owned by @academy/contracts in academy-platform (ADR P-006 AP6.1)
- **No Tutor inference logic** — owned by academy-tutor
- **No student data storage** — all storage is academy-platform (Supabase)
- **academy-qa split: Phase-2 deferred** — E2E + contract tests remain in academy-infra Phase-1 (SPEC-IN-001 §11)

## §4 Architecture

### §4.1 CI/CD Pipeline Architecture

Source: SPEC-IN-001 §2 (## §2 CI/CD Platform + Environments — IN-D1, IN-D2).

3-tier environment strategy (IN-D2): `local dev → staging → production`.

CI gate pipeline (every commit — `ci.yml`):
1. yaml-lint + contract-conformance (openapi.yaml; ADR P-006 AP6.4)
2. Unit + integration tests
3. RAGAS 4-dim gate (ADR P-003 D-C1 — faithfulness ≥ 0.90 / relevancy ≥ 0.85 / precision ≥ 0.80 / recall ≥ 0.80)
4. Staging auto-deploy on all gates green (IN-D2)

Pre-prod promotion gate (`deploy-prod.yml` — manual):
- E2E critical-path suite (Playwright 3 paths; IN-D7)
- Manual Founder approval
- Production deploy executes

Ingest CI sub-pipeline (triggered on commit to academy-platform `/ingest` path):
1. Build new HNSW index in parallel (no live overwrite)
2. leakage-grep STOP gate (Corpus-Boundary ## Verification & Audit → ### Leakage-Grep Discipline)
3. Emit MANIFEST (Corpus-Boundary ## Observability → ### Index-Build MANIFEST)
4. HALT — atomic swap is a **separate, manually triggered step** (Founder-approved; SPEC-IN-001 §5 IN-D4)

### §4.2 Deploy Target Map

Source: SPEC-IN-001 §3 (## §3 Deploy Targets (locked obligations)). Five locked obligations:

| Target # | Service | Tool | Notes |
|---|---|---|---|
| 1 | academy-frontend | Fly.io — `mindfleet-academy-frontend` at `https://learn.quintt.co.in` | See §10 (Live Production Reconciliation) — this row was historically Cloudflare Workers; corrected here to remove self-contradiction. |
| 2 | academy-platform (Supabase) | `supabase db push` | Gated; migration rollback: retain prior 1 cycle |
| 3 | LiteLLM gateway | Fly.io | ADR P-001 v1.0.2 residency; AP-053 DPA gate before live student data. **Deployed 2026-09-24 to region `sin` (Singapore) — NOT `bom` (Mumbai) as ADR P-001 v1.0.2 requires. Region availability under this Fly org unresolved as of this date. OPEN COMPLIANCE GAP — Founder decision required: resolve bom access, or ratify ADR amendment.** |
| 4 | nomic-embed-text v1.5 | On-prem (Mac Mini Pro, 768-dim) | ADR P-002 locked embedding model |
| 5 | Command-centre thin layer | Metabase/Langfuse to C6 | Infra deploys; wired to C6 read-lane |

### §4.3 Observability Architecture

Source: SPEC-IN-001 §6 (## §6 Observability — IN-D5, IN-D8). **SPEC-IN-001 §6 (v1.0.1): observability store holds `query_hash`, not raw query (DPDPA).**

Three-tool stack (IN-D8):

**Langfuse** (self-hosted, India region): Per-turn tutor traces. Stores: `tenant_id · student_id (pseudonymous) · query_hash (SHA-256) · retrieved_chunk_ids · answer_hash · citations · style_mode · model_version · latency_ms · token_cost · timestamp`. **Stores `query_hash`, NOT raw query text** (SPEC-IN-001 §6 (v1.0.1): observability store holds query_hash, not raw query (DPDPA)).

**Metabase** (self-hosted, India region): pgvector index size + p95 query-latency trend; corpus boundary audit; aggregate cost/performance dashboard.

**Grafana** [PROPOSED — hosting flexible]: infra error-rate, uptime, resource utilisation.

Alert thresholds (IN-D5 — set at launch, tuned with data):
- Daily inference-spend ceiling: alert at 80%
- pgvector p95 query latency: [PROPOSED — set threshold at launch per IN-D5]
- Infra error-rate: [PROPOSED — set threshold at launch]
- Uptime SLA: [PROPOSED — set threshold at launch]

### §4.4 Test & Validation Architecture

Source: SPEC-IN-001 §7 (## §7 Swagger Serving — IN-D6), §8 (## §8 Contract Tests + E2E — IN-D7), §9 (## §9 RAGAS-CI Gate (locked obligation)).

Three test lanes in `tests/`:

**Contract conformance** (`tests/contract/`): yaml-lint + openapi.yaml conformance (ADR P-006 AP6.4); drift = build fail; runs every CI commit.

**E2E Playwright** (`tests/e2e/`) — pre-prod gate only (IN-D7; [PROPOSED — Mano confirm]):
- Path 1: Enrollment funnel (account → onboarding → plan → payment → active)
- Path 2: Tutor turn (respond path + citation render + abstain path; citation chip click-to-expand)
- Path 3: Assessment → credential (capstone/viva → certificate issuance + public verify link)

**RAGAS gate** (`tests/ragas/`): 4-dim evaluation on every build before staging deploy (ADR P-003 D-C1). All 6 `style_mode` values must independently clear faithfulness ≥ 0.90 (SPEC-IN-001 §9). Dep: AP-045 golden Q&A set (to-author, PL-E8-S4).

## §5 Interfaces

| Contract | Infra role | Spec reference |
|---|---|---|
| C3 (Tutor Retrieval) | Infra CI wires the HNSW index build; swap credential held by infra; leakage-grep STOP gate | Contract Registry ### C3 — Tutor Retrieval (Eyes → pgvector)  [L3 SQL/RLS · academy-tutor reads academy-platform DB · Specified] |
| C4 (Audit-Write) | Infra CI validates C4 co-emit in integration tests; RAGAS gate includes audit-write verification | Contract Registry ### C4 — Audit-Write  [L3 SQL + L2 type · academy-tutor/api → academy-platform · schema LOCKED, semantics Specified] |
| C5 (Ingest/Corpus) | Infra owns CI wiring + gated swap around academy-platform /ingest | Contract Registry ### C5 — Ingest / Corpus  [L3 SQL + L2 type · academy-platform /ingest · canon path LOCKED, apparatus path resolved via G4] |
| C6 (Command Centre) | Infra deploys Metabase/Langfuse dashboards wired to C6 read-lane | Contract Registry ### C6 — Cross-Tenant Read (Command Centre)  [L3 SQL/RLS · academy-platform → academy-command · Specified (isolation lane); metric-views Phase-2] |
| openapi.yaml | Infra runs yaml-lint + contract-conformance on every CI run | ADR P-006 AP6.3, AP6.4 |

## §6 Failure Modes

- **FM-1 RAGAS gate failure** → deploy blocked; guard: RAGAS failure = build failure; dep: AP-045 golden set must be authored before gate is live (ADR P-003 D-C1; ADR P-003 D-C2)
- **FM-2 Ingest swap with corpus leakage** — guard: leakage-grep.sh STOP gate (zero-match required before swap); Corpus-Boundary ## Verification & Audit → ### Leakage-Grep Discipline
- **FM-3 Bedrock DPA not executed before live student data** — LAUNCH-BLOCKING; infra must not connect Bedrock to live student data until AP-053 DPA confirmed; ADR P-001 ## Consequences (Launch Gate — Phase 1 BLOCKED until resolved (FIX-3)); SPEC-IN-001 §10 (## §10 Pre-Launch Dependencies)
- **FM-4 Contract drift reaches production** — guard: CI yaml-lint + conformance fails build before staging deploy (ADR P-006 AP6.4)
- **FM-5 Secrets in CI log / plaintext** — guard: all 8 secrets in GitHub Actions encrypted secrets or infra secrets store; never plaintext; rotation quarterly + on-incident (SPEC-IN-001 §4 IN-D3)

## §7 Performance Budget

| Metric | Target | Source |
|---|---|---|
| RAGAS evaluation time per build | [PROPOSED — confirm with AP-045 golden set authoring] | ADR P-003 D-C1 (## Decision → ### Group C — Evaluation) |
| E2E critical-path suite runtime | [PROPOSED — confirm with Playwright harness] | SPEC-IN-001 §8 (## §8 Contract Tests + E2E — IN-D7) |
| Daily inference-spend ceiling alert | 80% of ceiling | SPEC-IN-001 §6 (## §6 Observability — IN-D5, IN-D8) |
| pgvector p95 query latency alert | [PROPOSED — set at launch; IN-D5] | SPEC-IN-001 §6 |
| Staging auto-deploy time from CI green | [PROPOSED — confirm] | SPEC-IN-001 §2 (## §2 CI/CD Platform + Environments — IN-D1, IN-D2) |

## §8 Security / RLS

- **8-secret table** (SPEC-IN-001 §4 (## §4 Secrets — IN-D3)): GitHub Actions encrypted secrets for CI (Supabase service-role key, CF API token, RAGAS eval key); infra secrets store for Langfuse API key, quintuple_command_ro, ingest swap credential; Fly.io (region flag: deployed `sin`, not ADR-required `bom` — see §4.2 row 3) secrets config for Bedrock credentials + LiteLLM config (ADR P-001 v1.0.2)
- **Swap credential**: Founder/infra owner only; manual gated step ONLY — never in automated CI (SPEC-IN-001 §5 IN-D4)
- **quintuple_command_ro**: infra secrets store; C6 read-lane only; never accessible from customer-facing surfaces (SPEC-IN-001 §4)
- **AP-053 Bedrock DPA (LAUNCH-BLOCKING)**: do not connect Bedrock to live student data until DPA executed (ADR P-001 ## Consequences FIX-3)
- **Rotation policy**: quarterly + on-incident; Founder + infra owner; documented in runbooks/

## §9 Observability

- Langfuse: per-turn tutor traces; `query_hash` not raw query (SPEC-IN-001 §6 (v1.0.1): observability store holds query_hash, not raw query (DPDPA)); daily spend ceiling alert
- Metabase: pgvector index health, p95 latency trend, corpus boundary audit (SPEC-IN-001 §6)
- Grafana: system error-rate, uptime, resource utilisation [PROPOSED — hosting]
- RAGAS CI gate report: 4-dim scores per build × 6 style_modes (ADR P-003 D-C1)
- MANIFEST per ingest build: `build_timestamp · vault_commit · files_indexed · files_excluded · files_rejected · path_anomalies` (Corpus-Boundary ## Observability → ### Index-Build MANIFEST)

## §10 Test Strategy

| Area | Test type | KB source | PMO |
|---|---|---|---|
| Contract conformance | yaml-lint + drift check (every CI run; failure = build fail) | ADR P-006 AP6.4; SPEC-IN-001 §7 (## §7 Swagger Serving — IN-D6) | IN-E6-S2 |
| RAGAS 4-dim gate | Every build, 6 style_modes (faithfulness ≥ 0.90/relevancy ≥ 0.85/precision ≥ 0.80/recall ≥ 0.80) | ADR P-003 D-C1 (## Decision → ### Group C — Evaluation); SPEC-IN-001 §9 | IN-E7-S1, IN-E7-S2 |
| Leakage-grep STOP gate | Pre-swap, every ingest build | Corpus-Boundary ## Verification & Audit → ### Leakage-Grep Discipline | IN-E4-S2 |
| E2E enrollment funnel | Playwright path 1 (pre-prod gate) | SPEC-IN-001 §8 (## §8 Contract Tests + E2E — IN-D7) | IN-E6-S4 |
| E2E Tutor turn + assessment→credential | Playwright paths 2+3 (pre-prod gate) | SPEC-IN-001 §8 | IN-E6-S5 |
| Secrets rotation audit | Quarterly; no-plaintext check | SPEC-IN-001 §4 (## §4 Secrets — IN-D3) | IN-E3-S4 |

## §11 Definition of Done (repo-level)

- [ ] GitHub Actions CI pipeline live: yaml-lint + contract-conformance + RAGAS gate + staging auto-deploy (IN-D1, IN-D2)
- [ ] All 5 deploy targets wired and tested in staging (SPEC-IN-001 §3)
- [ ] All 8 secrets provisioned; rotation policy documented (IN-D3)
- [ ] Ingest CI wiring operational: trigger → leakage-grep → MANIFEST → manual swap gate (IN-D4)
- [ ] Langfuse + Metabase self-hosted India region; query_hash discipline applied (IN-D8; SPEC-IN-001 §6 (v1.0.1))
- [ ] Swagger UI: dev + staging always-on; production OFF Phase-1 (IN-D6; ADR P-006 AP6.3)
- [ ] RAGAS CI gate live with AP-045 golden set (ADR P-003 D-C1; dep: AP-045 not-started, PL-E8-S4)
- [ ] Playwright E2E 3 critical paths passing on pre-prod gate (IN-D7; [PROPOSED — Mano confirm])
- [ ] AP-053 Bedrock DPA executed before Bedrock connected to live student data (LAUNCH-BLOCKING; ADR P-001 ## Consequences FIX-3)

## Open Items

| ID | Item | Owner | Blocker? |
|---|---|---|---|
| AP-053 | Bedrock DPA: DPDPA-compliant AWS DPA for Bedrock inference (ap-south-1) must execute before student query data flows through Bedrock | Founder + counsel/legalpod | Yes — launch |
| AP-045 | Golden Q&A set (PL-E8-S4): Phase-1 RAGAS gate dependency — not-started; all curriculum modules + abstention cases | Mano / content team | Yes — blocks RAGAS gate |
| IN-D1-gate | GitHub Actions confirmation: Mano confirm IN-D1 before CI scaffold | Mano | Yes — blocks IN-E1 |
| IN-D7-gate | Playwright confirmation: Mano confirm E2E toolchain before harness build | Mano | Blocks IN-E6-S3 |

| IN-D5-thresholds | Alert threshold values: specific values for spend/latency/error-rate/uptime set at launch per IN-D5 | Mano + AG | No — set at launch |

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.3 | 2026-09-24 | Deploy-target correction: §4.2 row 1 Cloudflare Workers → Fly.io (note added per Write 2); §4.2 row 3 + tech-stack row + §0 tree comment + §8 secrets — LiteLLM region corrected `bom` → deployed `sin` (Singapore) with OPEN COMPLIANCE GAP flag (ADR P-001 v1.0.2 `bom` not satisfied). | Founder-approved work record |
| v1.0.2 | 2026-08-10 | LiteLLM gateway hosting aligned with ADR P-001 v1.0.2: tech-stack row + §4.2 target map row 3 moved to Fly.io Mumbai (bom), residency flag updated, §8 secrets reference updated, deploy tree comment decoupled (onprem = nomic only). nomic-embed-text v1.5 remains on Mac Mini Pro — unchanged. | Anand Ganesan (Founder & MD) |
| v1.0.1 | 2026-06-05 | Cleared §6 query_hash 'pending' banners — SPEC-IN-001 §6 landed at v1.0.1; observability discipline now authoritative. | Build-governance engine |

## §10 — AP-S12 Live Production Reconciliation (2026-08-20)

Current production deploys the frontend and API on Fly.io. The frontend application is `mindfleet-academy-frontend` at `https://learn.quintt.co.in`; the earlier Wrangler/Cloudflare Workers path is retained as historical build context and must not be used for current production without a ratified amendment.

The operating controls are now codified in [[Production-Release-and-Observability-Baseline-v1.0]]: isolated non-main branches, exact commit SHA verification, build/typecheck/test gates, coordinated deploys, verified rollback targets, canary acceptance, request correlation, and failure-matrix validation. Supabase migrations are applied only after inspecting the complete pending set. ZeptoMail via Supabase Custom SMTP is the active transactional email path.

Phase 2 observability captures stable request IDs, response IDs, API duration logs, and safe browser events. Phase 3 frontend resilience adds bounded timeouts, bounded idempotent-read retries, one-time 401 refresh, cancellation, and typed failures. The admin-students 500 is separately tracked in [[INC-001-admin-students-500]] and must not be masked by deployment automation.

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1-live-reconciliation | 2026-08-20 | Added current Fly.io deployment profile, exact-SHA release policy, observability contract, frontend resilience gates, ZeptoMail path, and controlled migration/incident references. | Manus AI / Founder-approved work record |
