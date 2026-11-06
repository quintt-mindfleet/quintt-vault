---
title: "Academy Platform — Build Guide: academy-platform (BUILD-PL-001)"
doc_type: Build Guide
id: BUILD-PL-001
status: living
version: v1.0
date: 2026-06-04
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "academy-platform repo developer build guide: directory structure, migration sequence, ingest pipeline, codegen, command-lane isolation, audit substrate"
related:
  - "[[Academy-Platform-Platform-Spec-v1.0]]"
  - "[[Academy-Platform-Data-Model-and-RLS-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Academy-Platform-ADR-P006-OpenAPI-First-Contracts-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Academy-Platform-Contract-Registry-v1.0]]"
  - "[[Academy-Platform-Infra-Spec-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# Academy Platform — Build Guide: academy-platform (BUILD-PL-001)

> **Governing spec:** [[Academy-Platform-Platform-Spec-v1.0]] (SPEC-PL-001)
> **Data model authority:** [[Academy-Platform-Data-Model-and-RLS-v1.0]] (SPEC-DM-001 v1.2)
> **Corpus boundary authority:** [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]] (locked v1.0.2)
> **Secrets SSOT:** [[Academy-Platform-Infra-Spec-v1.0]] §4 (SPEC-IN-001)

---

## §0 Quick-Start

> **[PROPOSED — Mano confirm]** Directory layout below reflects spec-grounded paths for `migrations/`, `ingest/`, and `contracts/`. The `rls/`, `audit/`, and `command-lane/` module structures are proposed; confirm before scaffolding. No version pins are stated here — confirm all tooling versions with Mano before initialising lockfiles (PL-D4 reversible per SPEC-PL-001 §4).

### Directory Tree

```
academy-platform/
├── migrations/
│   ├── 0001_extensions_helpers_tenants_users.sql
│   ├── 0002_enrollments_consents_rls_command_skeleton.sql
│   ├── 0003_modules_lessons_assessment_items.sql
│   ├── 0004_progress_attempts_completions_certificates.sql
│   ├── 0005_sessions_audit_log_chunks_escalation_queue.sql
│   ├── 0006_gamification_events.sql
│   ├── 0007_command_views_grants_read_log.sql
│   ├── 0008_assessor_tables_rubrics_capstone_viva_placement.sql
│   ├── 0009_student_profile_signals_payments_enrollments_v2.sql
│   └── 0010_escalation_queue_state_enum_resolution.sql
├── ingest/
│   ├── canon/        # /ingest/canon → pgvector C3 path (SPEC-PL-001 §3 PL-D1)
│   └── apparatus/    # /ingest/apparatus → assessment_items table (SPEC-PL-001 §3 PL-D3)
├── contracts/
│   ├── openapi.yaml          # SSOT — ADR P-006 AP6.1
│   └── generated/            # codegen output — PL-D4 [PROPOSED — Mano confirm toolchain]
├── rls/              # [PROPOSED — Mano confirm module structure]
├── audit/            # [PROPOSED — Mano confirm module structure]
└── command-lane/     # [PROPOSED — Mano confirm module structure]
```

Migration filenames are grounded in SPEC-DM-001 v1.2 §7 (## 7. Migration Sequence). The `ingest/` and `contracts/` module paths are grounded in SPEC-PL-001 §3 and ADR P-006. All other module structures are PROPOSED.

### Tech Stack (pinned)

| Component | Version / Value | Locked? | Source |
|---|---|---|---|
| Supabase (Postgres + Auth) | [PROPOSED — Mano confirm] | Infra decision | SPEC-IN-001 §2 |
| pgvector extension | [PROPOSED — Mano confirm] | Constraint: must support HNSW + cosine + 768-dim | ADR P-002 |
| HNSW index type | (pgvector feature) | Yes — index type locked | ADR P-002 |
| Embedding model | nomic-embed-text v1.5, on-prem (Mac Mini Pro) | Yes — re-embedding = full index rebuild | ADR P-002 |
| Embedding dimension | 768 | Yes — locked with embedding model | ADR P-002 |
| Supabase CLI | [PROPOSED — Mano confirm] | No | SPEC-IN-001 |
| openapi-typescript | [PROPOSED — Mano confirm; PL-D4 reversible] | No | ADR P-006 AP6.2; SPEC-PL-001 §4 |
| openapi-fetch | [PROPOSED — Mano confirm; PL-D4 reversible] | No | ADR P-006 AP6.2; SPEC-PL-001 §4 |
| OpenAPI validator | [PROPOSED — Mano confirm] | No | ADR P-006 AP6.4 |

> **Note:** No version pins are stated above for PROPOSED items — confirm all tooling versions with Mano before initialising lockfiles. Locked rows reflect ADR-level decisions; changing them requires an ADR amendment.

### Bootstrap (local dev only)

```bash
# Clone [PROPOSED — Mano confirm package manager and lockfile strategy]
git clone <repo-url> academy-platform && cd academy-platform

# Supabase local dev [PROPOSED — confirm supabase-cli version]
supabase start

# Run migrations — LOCAL DEV ONLY
# Production migrations are academy-infra CI's responsibility (PL-D2)
supabase db push

# Codegen [PROPOSED — confirm toolchain; PL-D4 reversible per SPEC-PL-001 §4]
# openapi-typescript (types) + openapi-fetch (client) from openapi.yaml SSOT
# See ADR P-006 AP6.2 and §4.4 of this guide
```

---

## §1 Intent

`academy-platform` is the foundation repo in the 5-repo Phase-1 topology (ADR P-004). It is the enforcement substrate for the entire platform: it authors the data model, migrations, and RLS policies that all other repos run against; it owns the corpus ingest pipeline that feeds the RAG tutor; it publishes `@academy/contracts` as the type-safe, codegen-backed contract package consumed by every downstream service; it provisions the command-centre read-lane for Quintuple-only cross-tenant analytics; and it owns the append-only audit log that every writer co-emits to.

No other repo owns schema correctness, corpus membership, shared contract types, or audit immutability. These responsibilities are non-negotiable surfaces of this repo.

> Source: SPEC-PL-001 §1

---

## §2 Scope — 5 Surfaces

### Surface 1 — Data Model, Migrations, RLS

`academy-platform` **authors** all migration files (0001–0010) and owns their SQL correctness. `academy-infra` CI/CD **executes** them (`supabase db push`, gated, with rollback). Platform engineers do not trigger production migrations — the infra pipeline does (PL-D2).

- 27 tables across 8 RLS classes; 8 helper functions for RLS policy authoring
- Migrations 0001–0010 execute in strict sequence; no skips permitted
- **G5-verification against SPEC-DM-001 §10 is an open gate** — Phase-1 command-lane sign-off requires it; see §6 FM-2

> Source: SPEC-PL-001 §2 (PL-D2); SPEC-DM-001 v1.2 §3 (entity model), §4 (canonical RLS pattern)

### Surface 2 — Vector Store + Ingest

Ingest is a **controlled CLI job** — invoked on-demand or triggered by CI on canon-commit. It is never a webhook-exposed runtime endpoint (PL-D1). Two-consumer write-path split:

- `/ingest/canon` → pgvector HNSW index (C3 RAG path for academy-tutor)
- `/ingest/apparatus` → `assessment_items` table under APPARATUS RLS (direct DB path for Assessment Engine; not via pgvector)

Both paths live in `academy-platform`. Isolation between them is enforced by RLS on `assessment_items` and by physical exclusion at index-build (fail-closed `agent_scope` gate per Corpus-Boundary v1.0.2).

> Source: SPEC-PL-001 §3 (PL-D1, PL-D3); ADR P-002; ADR P-003; Corpus-Boundary v1.0.2 (locked)

### Surface 3 — `@academy/contracts` + Codegen

`openapi.yaml` in `contracts/` is the SSOT for all contract shapes. On conflict: yaml is authoritative for shape; prose spec is authoritative for behaviour.

- Codegen: `openapi-typescript` (TypeScript types) + `openapi-fetch` (typed HTTP client for academy-frontend) + server-side validators for academy-api
- C8 shared types (`AuditEvent`, `Citation`, `Chunk`, `TenantContext`, `ErrorEnvelope`, `Manifest`, `AssessmentItem`) live in `components/schemas` within `openapi.yaml`
- Generated artifacts land in `contracts/generated/`, imported by academy-frontend and academy-api
- **PL-D4 is reversible** — Mano must confirm exact toolchain before `@academy/contracts` is scaffolded

> Source: SPEC-PL-001 §4 (PL-D4); ADR P-006 (AP6.1, AP6.2)

### Surface 4 — Command-Centre Read-Lane

Phase-1: isolation infrastructure is provisioned and must be verified before sign-off. Phase-2: C6 metric-view DDL is deferred to the command-centre product build.

- `quintuple_command_ro` read-only Postgres role, provisioned in migration 0007
- SELECT on aggregation VIEWs only — never on base tables
- Every read is self-audited in `command_read_log`
- Credentials are separate from app env; never exposed to customer surfaces

G5-verification against SPEC-DM-001 §10 is the **highest-precision tenant-isolation risk surface** in the platform. Phase-1 is not complete until this gate passes.

> Source: SPEC-PL-001 §5 (PL-D5); SPEC-DM-001 §10 (G5)

### Surface 5 — Audit Substrate

Append-only `audit_log` (migration 0005). AGF Rule 1: no UPDATE, no DELETE on audit rows — ever.

- `tenant_id` per row (C9 propagation)
- Co-emit: academy-api writes its request-side record per SPEC-AP-001 G2; academy-tutor writes its per-turn record per SPEC-TU-001 §7
- `academy-platform` owns the table schema and immutability constraint; it does not own the writers' emit discipline
- `command_read_log` (migration 0007) is part of the audit substrate — every use of the command read-lane is logged

> Source: SPEC-PL-001 §6

---

## §3 Non-Goals

These surfaces are explicitly outside `academy-platform`'s ownership:

| Surface | Owner repo / spec |
|---|---|
| HTTP provider behaviour (POST /v1/* endpoints) | academy-api — SPEC-AP-001 |
| Tutor provider behaviour (POST /v1/tutor/turn) | academy-tutor — SPEC-TU-001 |
| Assessment logic and delivery | academy-api — SPEC-AE-001 |
| Deployment, CI/CD execution, Swagger UI serving | academy-infra — SPEC-IN-001 |
| Production migration execution | academy-infra CI pipeline (PL-D2) |
| C6 metric-view DDL authoring | Phase-2 deferred — command-centre product build |

> Source: SPEC-PL-001 §1

---

## §4 Architecture

### 4.1 Migration Sequence

Execute in order only. No skips. `academy-platform` authors these files and owns their correctness; `academy-infra` CI owns execution.

| Migration | Surface | Key objects |
|---|---|---|
| 0001 | S1 | `pgvector` extension; 8 helper functions; `tenants`, `users` tables |
| 0002 | S1 | `enrollments`, `consents`; TENANT-READ + STUDENT-SELF RLS bootstrap; command-lane skeleton |
| 0003 | S1 | `modules`, `lessons`, `assessment_items` (APPARATUS RLS class) |
| 0004 | S1 | `progress`, `assessment_attempts`, `completions`, `certificates` |
| 0005 | S1 + S5 | `sessions`, `audit_log` (APPEND-ONLY LEDGER), `chunks` (pgvector HNSW, VECTOR RLS), `escalation_queue` |
| 0006 | S1 | `gamification_events` |
| 0007 | S4 | Aggregation VIEW skeleton; `quintuple_command_ro` role + grant (COMMAND RLS); `command_read_log` — **G5 isolation surface** |
| 0008 | S1 | `rubrics`, `capstone_submissions`, `viva_records`, `assessor_assignments`, `assessor_certifications`, `placement_outcomes`; `is_assessor()` helper; ASSESSOR RLS class |
| 0009 | S1 | `student_profile`, `student_signals`, `payments`; ALTER `enrollments`, `consent_types` |
| 0010 | S1 | ALTER `escalation_queue` state enum + resolution columns; ESCALATION RLS class |

> Source: SPEC-DM-001 v1.2 §7 (## 7. Migration Sequence); SPEC-PL-001 §2 (PL-D2)

### 4.2 Ingest Pipeline (7-Step, Corpus-Boundary v1.0.2 locked)

```
(1) Parse vault
    ↓
(2) Scope-gate  ← agent_scope: tutor → ADMIT
                ← internal-exclude or absent → EXCLUDE (fail-closed)
    ↓
(3) Chunk       ← section-anchored, heading-aware
                ← 512-token target / 15% overlap / 768-token hard ceiling (LOCKED D-A2)
    ↓
(4) Embed       ← nomic-embed-text v1.5, on-prem Mac Mini Pro, 768-dim
    ↓
(5) Write to pgvector chunks table under VECTOR RLS
    ↓
(6) Emit MANIFEST { build_timestamp, vault_commit, files_indexed[], files_excluded[],
                    files_rejected[], path_anomalies[] }
    ↓
(7) HALT — CI stops. Atomic swap is a SEPARATE Founder-approved manual step.
```

**PL-D1 constraint:** ingest is a controlled CLI job or CI-on-canon-commit trigger only. Never a runtime service; never webhook-exposed.

**Two-consumer split:**
- `/ingest/canon` executes all 7 steps above → pgvector HNSW index (C3 RAG path)
- `/ingest/apparatus` → writes `assessment_items` under APPARATUS RLS; Assessment Engine reads directly via DB; no pgvector; not part of the 7-step pipeline

**Blue-green swap procedure (expands step 7):**
1. Build new HNSW index in parallel — do not overwrite live index
2. Run leakage-grep on staged content — **STOP if any `internal-exclude` or non-`tutor` scope passes**
3. Founder MANIFEST review (verify files_indexed, files_excluded, files_rejected, path_anomalies)
4. Atomic pointer swap to new index on MANIFEST approval
5. Retain prior index for one cycle as rollback target

> Detailed execution steps → AP-048 Index-build Runbook (not yet authored; mandated by SPEC-PL-001 §8 PL-D6; target: `06_Runbooks/`)

### 4.3 RLS Architecture

8 classes govern all 27 tables. Helper functions deployed in migration 0001.

| Class | Key tables | Access pattern |
|---|---|---|
| TENANT-READ | `tenants`, `modules`, `lessons` | Any enrolled user, scoped to tenant |
| STUDENT-SELF | `users`, `enrollments`, `consents`, `progress`, `completions`, `certificates`, `assessment_attempts`, `sessions`, `gamification_events`, `student_profile`, `student_signals`, `payments` | Student reads/writes own rows only |
| APPEND-ONLY LEDGER | `audit_log` | Insert only — no UPDATE, no DELETE (AGF Rule 1) |
| APPARATUS | `assessment_items`, `rubrics` | Backend service-role only; no student read path |
| VECTOR | `chunks` | HNSW reads scoped to tenant + `agent_scope: tutor` hard filter |
| COMMAND | Aggregation VIEWs, `command_read_log` | `quintuple_command_ro` only; cross-tenant; SELECT on VIEWs — never base tables |
| ASSESSOR | `capstone_submissions`, `viva_records`, `assessor_assignments`, `assessor_certifications`, `placement_outcomes` | Assessor role + tenant scoping |
| ESCALATION | `escalation_queue`, `system_errors` | academy-api service-role write; student read own state only |

**Helper functions:** `current_user_id()`, `my_tenants()`, `my_role(tenant_id)`, `is_admin(tenant_id)`, `is_trainer(tenant_id)`, `is_student(tenant_id)`, `current_student_id(tenant_id)`, `is_assessor(tenant_id)`

**Policy naming convention:** `{table}_{role|service}_{operation}[_qualifier]`

> Source: SPEC-DM-001 v1.2 §4 (## 4. Canonical RLS Pattern)

### 4.4 Codegen Pipeline (Surface 3)

`openapi.yaml` in `contracts/` is the SSOT. The codegen pipeline runs in the academy-infra CI contract-conformance lane.

1. `openapi-typescript` → TypeScript types → `contracts/generated/types.ts` [PROPOSED — Mano confirm]
2. `openapi-fetch` → typed HTTP client → consumed by academy-frontend
3. Server-side request validation in academy-api derived from same `openapi.yaml`
4. Drift check runs on every CI build; drift = build fail (ADR P-006 AP6.4)

**PL-D4 is reversible** — confirm exact toolchain with Mano before scaffolding. See Open Items §.

> Source: ADR P-006 (AP6.1–AP6.5); SPEC-PL-001 §4 (PL-D4)

---

## §5 Interfaces

Authoritative contract definitions are in [[Academy-Platform-Contract-Registry-v1.0]]. This section maps which contracts `academy-platform` publishes, consumes, and enables.

### Published by academy-platform

| Contract | Registry ref | Status | Notes |
|---|---|---|---|
| C5 Ingest / Corpus | Contract Registry §C5 | Canon path LOCKED; apparatus path resolved | Corpus-Boundary v1.0.2 governs canon; apparatus = APPARATUS RLS + direct DB read |
| C6 Cross-Tenant Read | Contract Registry §C6 | Specified | Phase-1 isolation lane only; metric-views DDL Phase-2 deferred |
| C8 `@academy/contracts` | Contract Registry §C8 | AssessmentItem v1 defined; shared types LOCKED | `openapi.yaml` SSOT; PL-D4 codegen toolchain pending Mano confirm |
| Schema / RLS policies | (embedded in migrations) | Living | Platform authors; infra executes (PL-D2) |

### Consumed by academy-platform

| Contract | Registry ref | Source | Notes |
|---|---|---|---|
| C9 Auth / Tenant context | Contract Registry §C9 | Supabase Auth JWT | LOCKED; `tenant_id` claim in JWT is the RLS enforcement substrate |

### Downstream consumers enabled by academy-platform

| Consumer | What they consume | Notes |
|---|---|---|
| academy-tutor | C3 pgvector direct read | Scoped JWT (G1); RLS enforces tenant isolation transparently |
| academy-api | C4 audit-write substrate; APPARATUS RLS read | Own-txn co-emit (G2); Assessment Engine reads `assessment_items` directly |
| academy-api | C7 escalation queue | `escalation_queue` under ESCALATION RLS |
| academy-infra | Migration execution + codegen CI lane | `supabase db push`; contract-conformance lint; Swagger UI serving |

> Source: [[Academy-Platform-Contract-Registry-v1.0]]; SPEC-PL-001 §3–§7

---

## §6 Failure Modes

### FM-1 — Audit-Write Failure (G2 hard-stop)
**Condition:** `audit_log` INSERT fails within the committed transaction.
**Behaviour:** No response is surfaced to the caller. A `system_errors` record is written. A Founder alert is triggered.
**Not an abstention:** audit failure is an error-class outcome. The `audit_fail` state routes to `decision: error`, not `decision: abstain` (SPEC-TU-001 §9 / Contract Registry C2 coupled edit B).
**Mitigation:** G2 Opt A — audit write occurs in academy-tutor's and academy-api's own committed transactions, before the response is surfaced. `system_errors` table exists as the collection point.
**Ownership:** `academy-platform` owns the table schema and immutability guarantee. academy-tutor and academy-api own emit discipline.

> Source: SPEC-PL-001 §6; SPEC-TU-001 §7 (G2); Contract Registry C4

### FM-2 — Command-Lane Tenant Isolation Breach (G5 — highest precision risk)
**Condition:** `quintuple_command_ro` role accesses a base table directly (bypassing the aggregation VIEW layer); or a read is not recorded in `command_read_log`.
**Behaviour:** Tenant data from one college could leak into another college's analytics — a cross-tenant confidentiality breach.
**Mitigation:** `quintuple_command_ro` is granted SELECT on aggregation VIEWs only — never on base tables. `command_read_log` self-audits every read. G5-verification against SPEC-DM-001 §10 is a **mandatory open gate before Phase-1 command-lane sign-off**.

> Source: SPEC-PL-001 §5 (PL-D5); SPEC-DM-001 §10 (G5)

### FM-3 — Corpus Leakage (ingest scope failure)
**Condition:** A file with `agent_scope: internal-exclude` (or absent/unparseable) passes the scope-gate at step 2 and enters the pgvector index.
**Behaviour:** Governance-sensitive or operational vault content becomes retrievable by the Tutor RAG path, surfacing confidential platform content to students.
**Mitigation:** Fail-closed scope-gate at step 2 (absent = exclude, not admit); pre-commit leakage-grep; MANIFEST review gate before atomic swap; CI HALT at step 7 (no swap without Founder MANIFEST approval). The leakage-grep must run before every ingest run.

> Source: Corpus-Boundary v1.0.2 (locked; ## Failure Modes; ## Verification & Audit → ### Leakage-Grep Discipline); SPEC-PL-001 §3

### FM-4 — Migration Execution Failure
**Condition:** `supabase db push` fails mid-sequence in infra CI.
**Behaviour:** DB schema in an intermediate state; dependent services may fail or behave incorrectly.
**Mitigation:** Migrations are sequential; infra CI must gate execution and retain rollback capability. `academy-platform` authors correctness; `academy-infra` owns execution and rollback.
**Note:** Platform engineers must never attempt to run production migrations directly. PL-D2 boundary is hard.

> Source: SPEC-PL-001 §2 (PL-D2); SPEC-IN-001

### FM-5 — Codegen Drift (`contracts/generated` out of sync with `openapi.yaml`)
**Condition:** `openapi.yaml` updated without regenerating types; generated types diverge from SSOT.
**Behaviour:** Runtime type mismatches between academy-frontend / academy-api and the actual contract shape.
**Mitigation:** academy-infra CI lint + contract-conformance lane; drift = build fail (ADR P-006 AP6.4). PL-D4 codegen must be wired into CI before any consumer imports generated types.

> Source: ADR P-006 AP6.4; SPEC-PL-001 §4 (PL-D4)

---

## §7 Performance Budget

All locked values are from signed ADRs. Changing a locked value requires a new ADR or ADR amendment — do not tune in code without a corresponding ADR record.

### pgvector HNSW Index

| Parameter | Value | Locked | Source |
|---|---|---|---|
| Embedding dimension | 768 | Yes | ADR P-002 |
| Distance metric | Cosine | Yes | ADR P-002 |
| Index type | HNSW | Yes | ADR P-002 |
| Embedding model | nomic-embed-text v1.5, on-prem (Mac Mini Pro) | Yes | ADR P-002 |
| Phase-2 scale signal | ~10 M vectors → Qdrant isolated collection candidate | Guideline | ADR P-002 |

### Chunking Parameters (D-A2 — LOCKED; re-embedding forces full index rebuild)

| Parameter | Value | Source |
|---|---|---|
| Target chunk size | 512 tokens | ADR P-003 D-A2 |
| Overlap | 15% | ADR P-003 D-A2 |
| Hard ceiling | 768 tokens (never exceed) | ADR P-003 D-A2 |
| Chunk strategy | Section-anchored, heading-aware | ADR P-003 D-A1 |
| Per-chunk metadata | `chapter_id`, `section_heading` (verbatim H2/H3), `source_path`, `tenant_id`, `agent_scope: tutor` | ADR P-003 D-A1 |

### Retrieval Parameters (D-B1 — LOCKED launch values; RAGAS-tunable post-launch only via ADR amendment)

| Parameter | Value | Source |
|---|---|---|
| `top_k` per path | 8 | ADR P-003 D-B1 |
| `similarity_floor` | 0.70 | ADR P-003 D-B1 |
| `min_chunk_count` | 2 | ADR P-003 D-B1 |
| RRF fusion k | 60 (equal dense / sparse weight) | ADR P-003 D-B2 |
| Phase-1 reranking | None — RRF only | ADR P-003 D-B3 |

### RAGAS CI Gate (D-C1 — failure blocks release on every build)

| Dimension | Threshold |
|---|---|
| Faithfulness | ≥ 0.90 |
| Answer relevancy | ≥ 0.85 |
| Context precision | ≥ 0.80 |
| Context recall | ≥ 0.80 |

The gate covers all curriculum modules, abstention cases, and per-`style_mode` faithfulness (all six modes independently). The golden Q&A set (AP-045) is an open gate — must be authored before RAGAS gate can run.

> Source: ADR P-003 D-C1, D-C2; SPEC-TU-001 §10

---

## §8 Security / RLS

### C9 — Tenant Propagation (LOCKED)

Supabase Auth produces a session JWT with `tenant_id` bound. Every request carries this claim. Postgres RLS policies enforce tenant isolation at the DB layer **before any read or write executes**, across:
- All 27 application tables
- The `chunks` pgvector index (VECTOR class — `agent_scope: tutor` hard filter at index-build; RLS at query time)
- The `audit_log` (APPEND-ONLY LEDGER class — immutable)
- The aggregation VIEWs in the command read-lane (COMMAND class — sits above RLS, `quintuple_command_ro` role only)

RLS policies are authored in migration files owned by `academy-platform`. No consumer surface bypasses them.

> Source: SPEC-PL-001 §7; Contract Registry C9

### PL-D2 — Migration Ownership Boundary

`academy-platform` authors all migration SQL. `academy-infra` CI/CD owns execution. Platform engineers never trigger production migrations directly — this is a hard boundary, not a guideline.

### Secrets Boundary

The authoritative secrets table — storage locations, scope, and rotation policy — is in **[[Academy-Platform-Infra-Spec-v1.0]] §4** (SPEC-IN-001 §4). Do not duplicate it here.

The following boundaries are enforced within `academy-platform` code and config:

| Secret | Boundary |
|---|---|
| Bedrock credentials | On-prem LiteLLM gateway box ONLY — never in academy-platform repo, GH Actions, or CF Workers |
| Supabase service-role key | GH Actions CI (migration execution) ONLY — never in app runtime code paths |
| `quintuple_command_ro` credentials | Infra secrets store ONLY — never exposed to customer-facing surfaces |
| Ingest swap credential | Founder / infra owner ONLY — not held by CI runner |

> Source: SPEC-IN-001 §4

---

## §9 Observability

### C4 Audit Log (append-only, migration 0005)

The `audit_log` is the authoritative, immutable record of all platform activity. AGF Rule 1: no UPDATE, no DELETE — ever.

- `tenant_id` per row (C9)
- Co-emit: academy-api writes its request-side record (SPEC-AP-001 G2); academy-tutor writes its per-turn record (SPEC-TU-001 §7)
- Write failure = hard stop: no response surfaced; `system_errors` record written; Founder alert triggered
- `academy-platform` owns schema + immutability constraint; writers own emit discipline

### command_read_log (migration 0007 — G5 audit surface)

Every invocation of the `quintuple_command_ro` read-lane is appended to `command_read_log`. There is no unlogged command-lane read. This record is auditable evidence that the isolation lane is functioning correctly.

### MANIFEST (Corpus-Boundary v1.0.2, emitted at step 6 of 7)

After every ingest run, the pipeline emits:

```json
{
  "build_timestamp": "<ISO-8601 UTC>",
  "vault_commit": "<git SHA>",
  "files_indexed": ["<path>", "..."],
  "files_excluded": ["<path>", "..."],
  "files_rejected": ["<path>", "..."],
  "path_anomalies": ["<detail>", "..."]
}
```

Founder reviews before the atomic blue-green index swap proceeds. Zero unexpected entries in `files_rejected` and `path_anomalies` are required for swap approval.

### RAGAS CI Gate (ADR P-003 D-C1)

4-dimensional quality gate runs on every build before deploy. Any failing dimension blocks release. Thresholds are listed in §7. The golden Q&A set (AP-045) is the required input — it is an open gate; see Open Items below.

### system_errors Table

Hard-stop events (G2 audit-write failure; C7 escalation-emit failure) write to `system_errors`. Founder alert is triggered on any insert. This is a monitoring surface, not user-facing.

---

## §10 Test Strategy

> Approach-level only. Concrete acceptance criteria live in PMO per-story AC fields; this section maps each test concern to its governing spec and PMO owner stories.

### Migration Correctness
Apply migrations 0001–0010 in sequence against a clean Supabase instance. All 27 tables must exist; `supabase db push` must exit cleanly.
> KB: SPEC-DM-001 v1.2 §7 (## 7. Migration Sequence); SPEC-PL-001 §2 (PL-D2). PMO: PL-E2-S1 through PL-E3-S5.

### RLS Isolation (per policy class)
For each of the 8 RLS classes: attempt cross-tenant SELECT, cross-user SELECT, and any ROLE-denied operation. Each must return 0 rows or a permission-denied error. Tool: pgTAP [PROPOSED — Mano confirm] or equivalent Postgres testing framework.
> KB: SPEC-DM-001 v1.2 §4 (## 4. Canonical RLS Pattern). PMO: PL-E2-S2 through PL-E3-S5, PL-E6-S1.

### Contract Conformance (codegen drift = build-fail)
CI lints `openapi.yaml`; regenerates `contracts/generated/` and diffs against the committed copy. Any drift fails the build.
> KB: ADR P-006 AP6.4; SPEC-PL-001 §4 (PL-D4). PMO: PL-E5-S3.

### Audit Immutability (AGF Rule 1)
Attempt UPDATE and DELETE on `audit_log` and all APPEND-ONLY LEDGER tables as every role (including service-role). All must return permission-denied.
> KB: SPEC-DM-001 v1.2 §4 (## 4. Canonical RLS Pattern — APPEND-ONLY LEDGER class); SPEC-PL-001 §6. PMO: PL-E7-S1.

### Corpus Leakage Prevention (leakage-grep)
Inject a file with `agent_scope: internal-exclude` into the ingest scan path. Confirm: scope-gate excludes it; pre-commit leakage-grep returns non-zero exit; zero rows for this file appear in `chunks` after a test ingest run.
> KB: Corpus-Boundary v1.0.2 (## Failure Modes; ## Verification & Audit → ### Leakage-Grep Discipline). PMO: PL-E4-S2, PL-E4-S5.

### G5 Command-Lane Isolation (highest-precision risk)
As `quintuple_command_ro`: SELECT on each of the 27 base tables → all must return permission-denied. SELECT on each aggregation VIEW → must succeed. Execute N VIEW reads; assert exactly N `command_read_log` entries appear.
> KB: SPEC-DM-001 §10 (G5 — ## 10. DECISION-BLOCK G5); SPEC-PL-001 §5 (PL-D5). PMO: PL-E6-S3 (sign-off gate).

---

## §11 Definition of Done (repo-level)

Tied to PMO PL-E8-S5. Phase-1 is **not** complete until every item below is confirmed.

- [ ] Migrations 0001–0010 apply cleanly to staging environment with zero errors
- [ ] All 8 RLS classes enforced with passing isolation tests (cross-tenant SELECT = 0 rows per class)
- [ ] G5-verification passed — Founder sign-off on `quintuple_command_ro` isolation (SPEC-DM-001 §10)
- [ ] 7-step ingest pipeline operational with leakage-grep STOP gate and MANIFEST review gate (Corpus-Boundary v1.0.2)
- [ ] `@academy/contracts` published; codegen wired; CI drift check green (ADR P-006 AP6.4)
- [ ] Audit substrate append-only enforced — UPDATE + DELETE denied on `audit_log` for all roles (AGF Rule 1)
- [ ] Command read-lane isolated (aggregation VIEWs only) and fully logged (`command_read_log` complete)
- [ ] AP-053 Bedrock DPA resolved (**LAUNCH-BLOCKING** — no student data to Bedrock until confirmed; ADR P-001 FIX-3)
- [ ] AP-048 Index-build Runbook authored, validated, and Founder-ratified (SPEC-PL-001 §8 PL-D6)

---

## Open Items

| ID | Item | Status | Notes |
|---|---|---|---|
| G5-verification | SPEC-DM-001 §10 isolation verification | **OPEN** — Phase-1 sign-off blocked | Highest-precision tenant-isolation risk; must verify before command-lane ships |
| AP-048 | Index-build Runbook | Not Started | PL-D6; to author in `06_Runbooks/`; separate Cowork packet |
| AP-049 | AI-ML-Infra §3.4 amendment (Academy Tutor corpus) | Not Started | ADR P-002 NOTE-A; separate Cowork packet |
| PL-D4 | Codegen toolchain confirmation | **OPEN — Mano confirm** | Must resolve before `@academy/contracts` is scaffolded; reversible per SPEC-PL-001 §4 |
| AP-045 | Golden Q&A set | Not Started | RAGAS CI gate dependency; to author in academy-tutor test suite |
| AP-053 | Bedrock DPA | **LAUNCH-BLOCKING** | Legal / counsel action required; no student data to Bedrock until DPA confirmed; ADR P-001 FIX-3 |
| C6 metric-views DDL | Phase-2 aggregation views | Phase-2 deferred | Command-centre product build |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-04 | Initial authoring. Developer build guide for academy-platform: §0 directory tree (migrations spec-grounded from SPEC-DM-001 v1.2; ingest/contracts from SPEC-PL-001 + ADR P-006; rls/audit/command-lane PROPOSED); §1 intent from SPEC-PL-001 §1; §2 five surfaces with spec citations; §3 non-goals from SPEC-PL-001 §1; §4 migration sequence table (0001–0010), 7-step ingest pipeline (Corpus-Boundary v1.0.2 locked), blue-green swap, two-consumer split, RLS class table (27 tables / 8 classes / 8 helpers), codegen pipeline (PL-D4 PROPOSED); §5 interface map from Contract Registry; §6 five failure modes (FM-1 G2 hard-stop, FM-2 G5 isolation, FM-3 corpus leakage, FM-4 migration failure, FM-5 codegen drift); §7 pgvector / chunking / retrieval / RAGAS budgets (locked ADR P-002/P-003 values); §8 C9 tenant propagation, PL-D2 migration boundary, secrets boundary citing SPEC-IN-001 §4 as SSOT; §9 audit log, command_read_log, MANIFEST, RAGAS gate, system_errors; open items table with AP-053 LAUNCH-BLOCKING flag. | Build Governance Engine (Cowork) |
