---
title: "Academy Platform — Data Model & RLS (3.3.C)"
doc_type: Specification
id: SPEC-DM-001
status: Accepted
version: v1.0
date: 2026-06-03
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "academy-platform data model, RLS, migrations, audit substrate, command read-lane"
related:
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Academy-Platform-Contract-Registry-v1.0]]"
  - "[[Academy-Platform-System-Architecture-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[Observability-and-Audit-Infrastructure-v1.0]]"
  - "[[Distributor-OS-Data-Model-and-RLS-v1.0]]"
---
# Academy Platform — Data Model & RLS (3.3.C)
## 1. Status & Scope
ACCEPTED (v1.0). Entity model, RLS pattern, migration sequence, audit/vector
tables, and the three decision-blocks (G1, G2, G5) are all ruled and locked
(Founder, sole approver, 2026-06-03). G5 (command-centre cross-tenant lane) is
the tenant-isolation leak-risk surface; its implementation MUST be verified
against §10 before the academy-platform build treats it as done.
## 2. Design Principles (ported from Distributor-OS-Data-Model-and-RLS — house pattern)
- Derive tenant + role from `auth.uid()`. NEVER trust client-provided tenant_id/role.
- Every tenant table: `tenant_id uuid NOT NULL`; RLS enforces `tenant_id ∈ my_tenants()`.
- Deny-by-default: no policy ⇒ no access.
- Deterministic core: no AI logic in DB.
- Append-only ledgers: immutability = absence of UPDATE/DELETE policies.
- RLS enforced at the DB layer before any read/write executes.
- Phase-1 is single-tenant in operation; the tenant_id + RLS seam is built from
  migration 1 so Phase-2 is additive (Blueprint D10).
## 3. Entity Model (18 tables across 6 classes)
### 3.1 Tenant & Identity
- tenants(id, name, created_at)
- users(id, auth_uid, email_pseudonym, created_at) — maps auth.uid() → internal id
- enrollments(id, tenant_id, user_id, status, enrolled_at)
- consents(id, tenant_id, user_id, consent_type, action, basis, policy_version, created_at) — DPDPA consent EVENT log (action ∈ grant|withdraw); APPEND-ONLY; current consent derived from latest action per (user, consent_type). Phase-1 enrollment is 18+ only; under-18 (DPDPA "child") requires verifiable guardian consent + a separated child-data pipeline — OUT of Phase-1 scope, deferred.
### 3.2 Curriculum (read-mostly to students)
- modules(id, tenant_id, title, order_index, content_ref)
- lessons(id, tenant_id, module_id, title, order_index, content_ref) — PROPOSED as a child of modules (resolves the recon "lessons" ambiguity)
- assessment_items(item_id, tenant_id, chapter_id, section_ref, type, question_text, options, correct_option, canonical_answer, difficulty, bloom_level, agent_scope:'internal-exclude') — G4/C8 schema; APPARATUS — Assessment-Engine-only, never pgvector
### 3.3 Learning State (student-owned)
- progress(id, tenant_id, user_id, module_id, state, mastery_state_cached, updated_at)
- assessment_attempts(id, tenant_id, user_id, item_ref, answer, is_correct, score, attempted_at)
- completions(id, tenant_id, user_id, scope, completed_at)
- certificates(id, tenant_id, user_id, verify_code, issued_at) — verify_code drives the public verify endpoint (C1)
- mastery: PROPOSED as DERIVED from assessment_attempts, cached on progress.mastery_state for the 95% gate (Blueprint D7) — not a standalone table
### 3.4 Tutor Runtime
- sessions(id, tenant_id, user_id, started_at)
- audit_log(seq_id, session_id, turn_id, query_hash, retrieved_chunk_ids, similarity_scores, model, latency_ms, decision, abstention_reason, timestamp, tenant_id) — C4; APPEND-ONLY; immutable; write-before-respond
- escalation_queue(id, tenant_id, session_id, turn_id, abstention_reason, query_hash, state, assigned_mentor, created_at, resolved_at) — C7; states/SLA = G3 (3.3.D)
- system_errors(id, tenant_id_nullable, context, error_kind, payload, created_at) — APPEND-ONLY; captures audit-write failures + system faults out-of-band (G2)
- command_read_log(id, command_user, view_or_query, tenant_scope_accessed, read_at) — APPEND-ONLY; audits every command-centre cross-tenant read (G5)
### 3.5 Engagement
- gamification_events(id, tenant_id, pseudonymous_id, event_type, payload, created_at) — APPEND-ONLY; NO PII (Blueprint D4)
### 3.6 Vector
- chunks (pgvector C3) — see §6
Open modeling notes (Founder/CTO, non-leak): lessons-as-child vs rows-in-modules;
mastery-as-derived vs table. Proposed defaults above; adjust if preferred.
## 4. Canonical RLS Pattern (ported + adapted)
### 4.1 Helper functions (STABLE, non-volatile; no external calls; no JWT parse beyond auth.uid)
current_user_id() · my_tenants() · my_role(tenant_id) · is_admin(tenant_id) ·
is_trainer(tenant_id) · is_student(tenant_id) · current_student_id(tenant_id)
### 4.2 Policy classes (each table assigned one)
- **TENANT-READ** (modules, lessons): SELECT where tenant_id ∈ my_tenants(); writes = admin/service.
- **STUDENT-SELF** (progress, attempts, completions, certificates, sessions): user_id = current_user_id() AND tenant_id ∈ my_tenants(); admin tenant-wide.
- **APPEND-ONLY LEDGER** (audit_log, gamification_events, consents, system_errors, command_read_log): INSERT = service-role/RPC only; NO UPDATE/DELETE policy ⇒ immutable; SELECT scoped.
- **APPARATUS** (assessment_items): readable ONLY via the Assessment-Engine service path; agent_scope:'internal-exclude'; never in pgvector; correct_option/canonical_answer stripped before student delivery (api layer, C1).
- **VECTOR** (chunks): SELECT scoped by tenant_id (RLS on vector queries, P-002) AND agent_scope='tutor' (physical at index-build). Tutor read path = G1.
- **COMMAND** (cross-tenant read): G5 — §10.
### 4.3 Policy naming convention (Academy defines; Distributor lacked one)
`{table}_{role|service}_{operation}[_qualifier]` — e.g. progress_student_select,
audit_log_service_insert, audit_log_immutable, chunks_tenant_select.
## 5. Audit Substrate (C4)
Table per §3.4; APPEND-ONLY (no UPDATE/DELETE); seq_id immutable monotonic;
tenant_id per row. Write-before-respond LOCKED (Tutor-Arch §6; Observability-and-
Audit-Infra "write failure halts the action"). Transactionality + recovery = G2.
Serves as Langfuse/Metabase analytics + governance source.
## 6. Vector Table (C3 chunks)
chunks(chunk_id, chapter_id, section_heading, source_path, tenant_id,
agent_scope:'tutor', content, embedding vector(768)). Index: HNSW, cosine, 768-dim
(nomic-embed-text v1.5; P-001/P-002). RLS: tenant scope on vector queries +
agent_scope='tutor' physical gate at index-build (fail-closed; no query-time guard
compensates, Corpus-Boundary). Tutor tenant propagation = G1.
## 7. Migration Sequence
0001 extensions (pgvector) + helper functions + tenants + users
0002 enrollments + consents (DPDPA event log, APPEND-ONLY) + TENANT/STUDENT RLS + COMMAND read-only role skeleton (G5 designed-in from migration 1 per ADR-P-004; views land in 0007)
0003 modules + lessons + assessment_items (APPARATUS RLS)
0004 progress + attempts + completions + certificates (STUDENT-SELF) + mastery derivation
0005 sessions + audit_log (APPEND-ONLY) + chunks (pgvector + HNSW) + escalation_queue
0006 gamification_events (APPEND-ONLY, pseudonymous)
0007 COMMAND aggregation views + quintuple_command_ro grants + command_read_log (G5)
## 8. DECISION-BLOCK G1 — Eyes → pgvector tenant propagation  [DECIDED]
Problem: academy-tutor is a backend service with NO user JWT; the house auth.uid()
pattern can't apply directly, and the Distributor "service-role bypasses RLS" lane
is UNSAFE here — bypassing RLS in Tutor retrieval breaks student tenant isolation.
- **A (recommended):** academy-api mints a short-lived scoped JWT (student tenant/
  identity); academy-tutor uses it for the retrieval connection; RLS works via
  auth.uid(). One tenant-context mechanism; house-consistent.
- B: service-role + `SET LOCAL app.current_tenant` per request; chunks RLS reads
  current_setting(). Explicit but adds a second tenant-context mechanism.
- C: api executes retrieval under user context. REJECTED — breaks "Eyes reads pgvector directly."
Decision: Option A (Founder, 2026-06-03). academy-api mints the scoped JWT; tutor uses it; RLS via auth.uid(). One tenant-context mechanism, house-consistent.
## 9. DECISION-BLOCK G2 — Audit write/respond transactionality + fail-recovery  [DECIDED]
Locked: write-before-respond; audit-write-fail = Rule-1 hard stop.
- **A (recommended):** audit write = its own committed txn → on success, respond;
  on write failure, do NOT respond, raise to a separate `system_errors` log +
  Founder alert (Observability §3.6). Failed turn produces no audit_log row by
  definition; captured out-of-band by system_errors (+1 conditional table).
- B: outbox/2-phase. Heavier; unnecessary for v1.
Decision: Option A (Founder, 2026-06-03). Audit write = its own committed txn; on failure, no response + system_errors log + Founder alert. Confirms the system_errors table.
## 10. DECISION-BLOCK G5 — Command-centre cross-tenant read lane  [DECIDED — HIGHEST PRECISION, leak-risk]
Binding (ADR-P-004): Quintuple-only, audited, ABOVE RLS, in migration 1, never
reachable from a customer surface.
- Dedicated role `quintuple_command_ro` — read-only; the ONLY role permitted to
  read across tenants. **The Tutor MUST NEVER use this lane** (distinct from G1).
- **A (recommended):** read-only aggregation VIEWS / materialized views computing
  the C6 metric set (adoption, engagement, outcomes, governance-proof, unit-
  economics); quintuple_command_ro granted SELECT on the VIEWS only, never base
  tables. Least-privilege.
- B: direct base-table cross-tenant SELECT. REJECTED — larger blast radius.
- Every command read self-audited (command_read_log, append-only, +1 conditional table).
- Credentials managed separately from app env.
Decision: Option A (Founder, 2026-06-03). Dedicated read-only role quintuple_command_ro; SELECT on aggregation VIEWS only (never base tables); every read self-audited (command_read_log); credentials separate from app env. Implementation MUST be verified against this block — it is the leak-risk surface.
## 11. CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-03 | Locked. G1/G2/G5 ruled Option A (Founder, sole approver): G1 scoped-JWT; G2 own-txn + system_errors; G5 quintuple_command_ro read-only on aggregation views + command_read_log. Status Proposed → Accepted. +2 tables confirmed (system_errors, command_read_log) → 18 tables. | Anand Ganesan (Founder & MD) |
| v0.1 | 2026-06-03 | Proposed. 16 tables / 6 classes (incl. DPDPA consents event log); canonical RLS pattern ported from Distributor + Academy naming convention; migrations 0001–0007; audit + vector tables. G1/G2/G5 framed as CTO decision-blocks; locks to v1.0 on Mano sign-off. | Anand Ganesan (Founder & MD) |
