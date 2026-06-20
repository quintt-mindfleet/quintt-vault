---
title: "Edu OS — Data Architecture"
type: vertical-kb
status: living
version: v0.1
last_updated: 2026-06-21
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [ctopod, masterpod]
related:
  - "[[8-Layer-Architecture]]"
  - "[[Edu-OS-System-Architecture-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-ADR-P003-Coordination-and-Master-Orchestrator-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/04_Architecture/Edu-OS-Data-Architecture-v0.1.md
tags: [edu-os, architecture, data, rls, multi-tenant, pgvector, audit, governance-first]
---

# Edu OS — Data Architecture

> The Layer-2 data plane for Edu OS: one tenant-isolated Postgres holding application
> data, the curriculum vector index, and the append-only audit log, with the government
> aggregate channel as an isolated cross-tenant read-lane above it. The Persona-1 data
> substrate built in `academy-platform` is restated here tagged `BUILT`; never
> cross-referenced. Architecture-level only — table-level schema is R21, RLS policy R22,
> migration R23.

## §1 — Purpose & Scope
R09 fixes the data-plane architecture: the storage model, isolation strategy, the vector
and audit substrates, the minors/child-data seam, the government aggregate channel, residency,
and the scale path. It **defers**: consolidated schema/ERD → R21; RLS policy design → R22;
migration & live-DB drift reconciliation → R23; tutor/RAG retrieval internals → R08;
governance-cycle mechanics → R10; consent flows → R26; audit/observability detail → R27.
Governing decisions: ADR-P001 (fiduciary/moat), ADR-P002 (authz/RLS), ADR-P003 (Orchestrator data access).

## §2 — Design Principles (`BUILT` house pattern)
Tenant and role are derived from `auth.uid()` — never client-supplied. Every tenant table
carries `tenant_id NOT NULL`; RLS enforces `tenant_id ∈ my_tenants()` at the database layer
**before any read or write executes**. Deny-by-default (no policy ⇒ no access). Ledgers are
append-only — immutability is the *absence* of UPDATE/DELETE policies. No AI logic runs in the
database. The tenant-id + RLS seam is built from migration 1 so multi-tenant scale is additive.

## §3 — The Unified Store (single-Postgres pool model)
Application tables, the `chunks` pgvector index, and the append-only `audit_log` are
**co-resident in one Postgres** (managed, India region). This keeps tenant RLS, the
`agent_scope` corpus gate, and cross-table SQL JOINs at one layer, and keeps the
audit-before-respond guarantee inside a single ACID boundary. Validated as the correct,
de-risked default below ~10–20M vectors/rows; the scale path beyond that is §10.

## §4 — Data Classes & Isolation
RLS classes inherited `BUILT` — TENANT, STUDENT-SELF, APPARATUS (assessment items, never
indexed), COMMAND (cross-tenant read-lane), ASSESSOR, ESCALATION — extended `FRESH` with
per-domain classes for P2–P5 and a CHILD-DATA class (§7). Edu OS's Scope axis is deeper than
the substrate's (tenant → department → cohort → subject): therefore every RLS-predicate column
is indexed and the **reachable-scope set is materialised** (precomputed per principal) so SBAC
checks are index lookups, not recursive CTEs at query time. Tenant context propagates via the
`BUILT` short-lived scoped-JWT (`auth.uid()`); agents (Tutor, Orchestrator, government
aggregator) carry their own CapBAC tokens (ADR-P002/ADR-P003).

## §5 — Vector Plane
`chunks(… embedding vector(768))`, HNSW cosine, nomic-embed-text v1.5 (`BUILT`). Tenant RLS on
queries plus an `agent_scope` physical fail-closed gate at index-build (no query-time guard
compensates). Embedding task-prefix discipline (`search_query:` / `search_document:`) is
enforced at the ingest/query layer; the abstention `similarity_floor` is treated as a
calibration hypothesis, not a constant. Retrieval internals → R08.

## §6 — Audit Substrate
Append-only `audit_log` with `tenant_id` per row and monotonic `seq_id`; **write-before-respond,
audit-write failure = hard stop** (`BUILT`, LOCKED). `FRESH`: the audit log is a partitioned
table kept separate from the vector index so audit growth never degrades retrieval memory; the
log is extended to cross-domain orchestration events, and the government channel's every read is
appended to a command-read log (no unlogged cross-tenant read). Detail → R27.

## §7 — Minors / Child-Data Plane (`FRESH`)
The Persona-1 substrate was 18+ only and **deferred** the under-18 pipeline. Edu OS serves
school institutions (minors) per R03, so this is `FRESH` and MVP-required. R09 establishes the
data-plane seam: a CHILD-DATA class with separation from adult records, and a guardian-consent
**event ledger** (extending the append-only consent log: `action ∈ grant|withdraw`, current
state derived from latest event). Consent flow, verifiable parental consent, and withdrawal
mechanics → R26; fiduciary scoping → ADR-P001. No behavioural/predictive inference on minor
data enters any table or derived signal (Locked #2).

## §8 — Government Aggregate Channel (`FRESH` — moat)
Extends the `BUILT` cross-tenant read-lane: a dedicated read-only role + aggregation views that
sit **above** per-tenant RLS, with every invocation logged. The channel returns **aggregate
statistics only — never individual records** (ADR-P001) and runs under its own `govt-aggregator`
CapBAC token (ADR-P002). Privacy is layered: **k-anonymity** (min cell size, suppression) plus a
**differential-privacy seam** — an ε-budget, min-cell suppression, and a release-budget tracker —
**designed now, implemented Phase-2**, to defend against composition attacks accumulating across
institutions. The governance decision record for k-anon + DP-seam is **ADR-P001 (amended this
session)**.

## §9 — Data Residency (`FRESH` enforcement)
Postgres is in-region India (`BUILT`). Model inference (Bedrock) is **pinned to ap-south-1**,
enforced by SCP/IAM region conditions — never global cross-region routing. This is the backbone
of the DPDP residency claim; without enforcement the claim is unsound.

## §10 — Scale Path (`FRESH`)
Single-Postgres is validated below ~10–20M vectors/rows. A **pgvectorscale / partitioning
migration is pre-planned and triggered** when any tenant corpus or the audit log approaches that
threshold; binary/Matryoshka embeddings control index memory before a dedicated vector store is
ever considered. The single-store thesis is thereby defensible at 45k-institution scale. Migration
mechanics → R23.

## §11 — BUILT vs FRESH map
| Element | BUILT | FRESH |
|---|---|---|
| House RLS pattern, single-Postgres, scoped-JWT context | Yes | — |
| pgvector(768)/nomic, agent_scope gate | Yes | prefix/threshold calibration |
| Append-only audit, write-before-respond | Yes | partitioning; cross-domain events |
| Cross-tenant read-lane | Pattern (COMMAND) | government channel + k-anon + DP-seam |
| P2–P5 domain classes | — | Yes |
| Minor / child-data plane + guardian consent | — | Yes (MVP-required) |
| Deeper SBAC + materialised scope set | partial | Yes |
| Residency enforcement (Bedrock ap-south-1) | Postgres region | Bedrock pinning |
| Scale trigger (pgvectorscale/partitioning) | — | Yes |

## §12 — Cross-References
Depends on: R05 (topology), ADR-P001/P002/P003. Feeds: R21 (schema/ERD), R22 (RLS policy),
R23 (migration), R08 (retrieval), R10 (governance cycle), R24 (contracts), R26 (consent),
R27 (audit/observability).

## §13 — Open Flags
- DP implementation is Phase-2; the **seam** is mandatory now (ADR-P001 amendment records it).
- `similarity_floor` and embedding-prefix calibration are empirical, tracked under R08.
- Scope-hierarchy materialisation refresh strategy → R22.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial Edu OS Data Architecture. Single-Postgres pool model; house RLS pattern (BUILT); data classes + deeper SBAC with materialised scope set; vector + audit substrates (BUILT, partitioning FRESH); minor/child-data plane (FRESH, MVP-required); government aggregate channel extending the cross-tenant read-lane with k-anonymity + DP-seam (implementation Phase-2; record → ADR-P001 amendment); residency enforcement; pgvectorscale scale-trigger. | Founder (AG) — drafted with Chief Product Architect |
