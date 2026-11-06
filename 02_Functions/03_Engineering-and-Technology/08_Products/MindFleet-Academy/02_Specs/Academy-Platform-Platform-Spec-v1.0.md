---
title: "Academy Platform — Platform Spec (SPEC-PL-001)"
doc_type: Specification
id: SPEC-PL-001
status: Specified
version: v1.0
date: 2026-06-03
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "academy-platform repo: data model + migrations + RLS, vector store + ingest, @academy/contracts + codegen, command read-lane, audit substrate"
related:
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Academy-Platform-ADR-P006-OpenAPI-First-Contracts-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Academy-Platform-Data-Model-and-RLS-v1.0]]"
  - "[[Academy-Platform-Contract-Registry-v1.0]]"
  - "[[Academy-Platform-API-Backend-Spec-v1.0]]"
  - "[[Academy-Platform-Assessment-Engine-v1.0]]"
  - "[[Academy-Platform-Tutor-Spec-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.
>
> **Known divergence.** This spec governs migrations and the deploy gate but is silent on the gap that currently blocks every deploy: the production ledger stops at **`0061`** while the chain head is **`0100`**. Recorded as **R-1** in [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] — the single most consequential open item in the programme.

# Academy Platform — Platform Spec (SPEC-PL-001)

## §1 Purpose & Scope

academy-platform is the foundation repo for the 5-repo Phase-1 topology (ADR-P-004). It owns five surfaces:

1. **Data model, migrations, RLS** — schema correctness and enforcement substrate
2. **Vector store + ingest** — corpus pipeline and index management
3. **`@academy/contracts` + codegen** — contract package and generated types
4. **Command-centre read-lane** — isolated, audited cross-tenant read path
5. **Audit substrate** — append-only `audit_log`, shared by all writers

This spec does **not** own:
- HTTP provider behaviour → SPEC-AP-001 (academy-api)
- Tutor provider behaviour → SPEC-TU-001 (academy-tutor)
- Assessment logic and delivery → SPEC-AE-001 (academy-api)
- Deployment / CI execution / Swagger UI serving → academy-infra

This spec is a **responsibility map + orchestration decisions**. It composes locked canon (SPEC-DM-001, ADR P-002, P-003, P-004, P-006, Corpus-Boundary) and does not restate it.

## §2 Surface 1 — Data Model, Migrations, RLS

Composes **SPEC-DM-001 v1.2**: 27 tables, 8 RLS classes, 8 helpers, migrations 0001–0010. Read SPEC-DM-001 for the authoritative schema, RLS policies, and the command isolation design.

**PL-D2 — Migration ownership boundary:**
academy-platform **authors** the migration files and owns their correctness. academy-infra CI/CD **executes** them (`supabase db push`, gated, with rollback capability). Platform engineers do not trigger production migrations; infra pipeline does.

**G5 verification discipline:**
Platform MUST verify command-isolation against SPEC-DM-001 §10 before treating the command-lane as done. The isolation surface (`quintuple_command_ro` read-only role, aggregation-view skeleton, `command_read_log`) is the highest-precision risk item in the data model.

## §3 Surface 2 — Vector Store + Ingest

Composes:
- **ADR P-002** — pgvector HNSW, 768-dim, cosine metric
- **ADR P-003** — section-anchored chunking (512 tokens / 15% overlap / max 768), top_k=8, similarity_floor=0.70, min_chunk_count=2, RRF k=60 equal-weight, RAGAS gate
- **Corpus-Boundary v1.0.2** — 7-step pipeline, fail-closed `agent_scope:tutor` admit/exclude, pre-commit leakage-grep, MANIFEST

**PL-D1 — Ingest orchestration:**
`/ingest` is a controlled job (CLI invocation or CI-on-canon-commit trigger), not an HTTP endpoint, and is never webhook-exposed. Cadence: on-demand after a curriculum or canon update — not continuous. The job is not a runtime service; it is an operational tool.

Blue-green swap procedure:
1. Build new HNSW index in parallel (do not overwrite the live index)
2. Run leakage-grep on staged content (STOP if any `internal-exclude` or non-`tutor` scope passes)
3. Founder MANIFEST review (files_indexed, files_excluded, files_rejected, path_anomalies)
4. Atomic pointer swap to new index on MANIFEST approval
5. Retain prior index for one cycle as rollback target

Detailed execution steps → Index-build Runbook (§8 / AP-048).

**Dual-ingest module boundary (ADR P-004):**
- `/ingest/canon` → pgvector (RAG path for tutor retrieval)
- `/ingest/apparatus` → `assessment_items` table (non-RAG path for Assessment Engine)

This is a **write-path separation**, not a deploy separation. Both paths live in academy-platform. Integrity guards: leakage-grep at pre-commit + MANIFEST confirming zero apparatus rows enter the pgvector index.

**PL-D3 — Apparatus interface:**
`/ingest/apparatus` writes `assessment_items` under APPARATUS RLS. The Assessment Engine (academy-api) reads `assessment_items` directly via DB connection under APPARATUS RLS as the authorised backend service — no pgvector, no separate RPC or transport layer. Isolation is enforced by RLS policy on `assessment_items`.

**P-002 NOTE-B resolution note:**
ADR P-002 NOTE-B called for a locked canonical corpus-boundary document. That document is **Corpus-Boundary v1.0.2** (locked). ADR P-002 is locked; it is not edited. Resolution noted here for traceability.

## §4 Surface 3 — `@academy/contracts` + Codegen

Composes **ADR P-004** (academy-platform publishes the contracts package) and **ADR P-006** (openapi.yaml SSOT + codegen pipeline).

**PL-D4 — Codegen toolchain:**
- `openapi-typescript` → TypeScript types from `openapi.yaml`
- `openapi-fetch` → typed HTTP client, consumed by academy-frontend
- Server-side request validation driven from the same `openapi.yaml`
- Generated artifacts land in `@academy/contracts/generated`, imported by frontend and api

C8 shared types (`AuditEvent`, `Citation`, `Chunk`, `TenantContext`, `ErrorEnvelope`, `Manifest`, `AssessmentItem`) are authored as JSON Schema in `components/schemas` within `openapi.yaml` per ADR P-006 AP6.1.

Exact build commands and CI wiring → Index-build Runbook / infra contract-tests lane.

Swagger UI serving is academy-infra's responsibility per ADR P-006 AP6.3. Platform owns the `openapi.yaml` and codegen output; infra owns the Swagger serving configuration.

Tooling confirmation: PL-D4 is **reversible** — Mano to confirm the exact build toolchain before `@academy/contracts` is scaffolded.

## §5 Surface 4 — Command-Centre Read-Lane

Composes **G5 / SPEC-DM-001 §10**: `quintuple_command_ro` read-only role, aggregation-view skeleton in migration 0007, `command_read_log`.

**PL-D5 — Command-lane phasing:**
- **Phase-1 (locked):** the isolated, audited read-path is provisioned. `quintuple_command_ro` role, service-role lane, `command_read_log`, and the aggregation-view skeleton ship with the first migration set. The lane is available but the metric-view DDL is a skeleton only.
- **Phase-2 (deferred):** C6 metric views (adoption / engagement / outcomes / governance-proof / unit-economics) are authored as part of the cross-college command-centre product build. DDL deferred; the isolation infrastructure is not.

Isolation MUST be verified against SPEC-DM-001 §10 before Phase-1 is considered done. The command-lane is the highest-precision tenant-isolation risk surface in the platform.

## §6 Surface 5 — Audit Substrate

Composes the **append-only `audit_log`** (migration 0005) and **C9 tenant propagation**.

- `audit_log` carries `tenant_id` per row (C9). Platform owns the table schema and the immutability guarantee (AGF Rule 1: no UPDATE, no DELETE on audit rows).
- Writers own their emits: academy-api co-emits per SPEC-AP-001 G2; academy-tutor co-emits per SPEC-TU-001 §7.
- C4 semantics: write BEFORE response is surfaced. Audit-write failure = hard stop (Rule 1). Platform owns the substrate; it does not own the writers' emit discipline.
- `command_read_log` (migration 0007) is part of the audit substrate — every use of the `quintuple_command_ro` read-lane is logged.

## §7 Cross-Cutting — C9 Enforcement

Supabase Auth produces a session JWT with `tenant_id` bound. Every request carries this context. Postgres RLS policies enforce tenant isolation at the DB layer **before any read/write executes**, across:
- All 27 application tables
- The C3 pgvector index (hard filter at index-build + RLS at query time)
- The C4 `audit_log`
- The C6 command-lane aggregation views (ABOVE RLS, read-only role only)

Platform is the **enforcement layer** for C9. RLS policies are authored in migration files owned by academy-platform. No consumer surface bypasses them.

## §8 Mandated Deliverables + Open Items

**PL-D6 — Index-build Runbook** (AP-048):
- Location: `06_Runbooks/` (directory to-author)
- Content: 7-step pipeline execution; leakage-grep STOP gate; blue-green atomic swap; MANIFEST review gate; codegen build commands; rollback procedure
- Status: Not Started — separate Cowork packet

**NOTE-A — AI-ML-Infra §3.4 amendment** (AP-049):
- Gap: the AI-ML-Infra document §3.4 does not yet name the Academy Tutor corpus as a third corpus, nor does it cross-reference ADR P-002
- Resolution: separate Cowork packet; not in scope of this spec
- Tracked: AP-049

## §9 Forward Refs / Open

| Ref | Status | Notes |
|---|---|---|
| SPEC-DM-001 §10 G5-verification | Open — must complete before Phase-1 command-lane sign-off | Highest-precision isolation risk |
| Index-build Runbook (AP-048) | Not Started | PL-D6; 06_Runbooks/ to-author |
| NOTE-A AI-ML-Infra §3.4 (AP-049) | Not Started | Separate Cowork packet |
| C6 metric-views DDL | Phase-2 | Deferred to command-centre product build |

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-03 | Specified. academy-platform 5-surface responsibility map. PL-D1 ingest orchestration (controlled job, on-demand, blue-green + MANIFEST gate); PL-D2 migration author/deploy boundary (platform authors, infra executes); PL-D3 apparatus interface (direct DB read under APPARATUS RLS); PL-D4 codegen toolchain (openapi-typescript + openapi-fetch, Mano to confirm); PL-D5 command-lane phasing (isolation Phase-1, metric-views Phase-2); PL-D6 Index-build Runbook mandated. P-002 NOTE-B noted resolved (Corpus-Boundary v1.0.2). Founder-ruled. | Anand Ganesan (Founder & MD) |
