---
title: "Academy Platform — API Contract Registry"
doc_type: Specification
id: SPEC-CR-001
status: Living
version: v1.0.9
date: 2026-06-03
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG)"
agent_scope: internal-exclude
governs: "All inter-repo contracts across the 5-repo Phase-1 surface (ADR-P-004)"
related:
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Academy-Platform-System-Architecture-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# Academy Platform — API Contract Registry
## 1. Purpose & Scope
The single source of truth for every contract that crosses a repo boundary in
the 5-repo Phase-1 surface (ADR-P-004). For a multi-repo build with a ~5-engineer
team, this registry is the load-bearing element that makes the topology viable:
no surface implements an interface that is not defined here first. It also
reserves Phase-2 seams so scale is additive, not a retrofit.
## 2. Format Model (three layers)
- **L1 — HTTP service contracts → OpenAPI 3.1** (source of truth). Generates
  client/server stubs and drives the contract tests in academy-infra.
  L1 OpenAPI is realised as a single `openapi.yaml` SSOT in `@academy/contracts`,
  with codegen + Swagger UI + CI conformance per ADR P-006.
- **L2 — Shared data types → `@academy/contracts`**, JSON Schema (canonical) with
  generated TypeScript types. Published from academy-platform; imported by all.
- **L3 — Direct-DB-access contracts → SQL DDL + RLS-policy specs.** Authored in
  3.3.C (Data Model & RLS); referenced here. Not all boundaries are APIs.
## 3. Contract Status Model
- **LOCKED** — fully specified; ready to implement.
- **DRAFT** — specified; pending CTO (Mano) engineering review.
- **PENDING-INPUT** — blocked on a ruling; tagged G1–G6 (see §6).
## 4. Versioning & Change Control
- Each contract carries an independent SemVer. APIs: breaking change = MAJOR +
  consumer-migration note; additive = MINOR; fixes = PATCH.
- A provider MUST NOT ship a breaking change without a MAJOR bump recorded here
  and a green contract-test run in academy-infra.
- Any contract change = a registry edit + this doc's version increment + CHANGELOG.
- The registry is Living; individual contracts carry their own status above.
## 5. Contract Catalog
### C1 — Student API  [L1 OpenAPI · provider: academy-api · consumer: academy-frontend · DRAFT]
Tenant/identity on every request per the Auth/Tenant contract (C9). Types from
`@academy/contracts` (C8).
| Resource | Operation | Notes |
|---|---|---|
| profile | GET /v1/profile · PUT /v1/profile | student_profile own (STUDENT-SELF); onboarding core |
| signals | POST /v1/signals | append student_signals; consent-gated (personalization) |
| consents | POST /v1/consents · GET /v1/consents | grant/withdraw events; current-derived (DPDPA) |
| enrollment | POST /v1/enrollments · GET /v1/enrollments/{id} | enrol (gate: profile + governed_record consent); status |
| payments | POST /v1/enrollments/{id}/payments · POST /v1/admin/payments/{id}/verify (admin) | student submits claim (submitted); admin verifies (verified) → enrollment active |
| modules | GET /v1/modules · GET /v1/modules/{id} | nav tree + lessons; content refs |
| progress | GET /v1/progress · PATCH /v1/progress/{moduleId} | per-module state |
| mastery | GET /v1/mastery/{moduleId} | 95% gate state (Blueprint D7) |
| assessment | GET /v1/assessments/{moduleId}/items · POST /v1/assessments/{moduleId}/submit · GET /v1/assessments/{attemptId}/result | MCQ deterministic gate; SA formative (revealed canonical answer, not gated) |
| certificate | GET /v1/certificates/{enrollmentId} · GET /v1/certificates/verify/{code} | PDF + public verify (no PII) |
| gamification | POST /v1/events | pseudonymous events only, no PII (Blueprint D4) |
| escalation | GET /v1/escalations/{sessionId} · GET /v1/escalations · POST /v1/escalations/{id}/claim · POST /v1/escalations/{id}/resolve | student status; mentor queue + claim + resolve (C7/G3) |
All C1 endpoint bodies finalised in SPEC-AP-001 §3 (assessment endpoints via SPEC-AE-001 §7).
Consumer behaviour specified in SPEC-FE-001.
### C2 — Tutor Invocation  [L1 OpenAPI · provider: academy-tutor · consumer: academy-api · Specified]
`POST /v1/tutor/turn`
Request: `{ session_id (UUID), tenant_id (gateway-bound), query (string),
style_mode (enum: "standard"|"simple"|"exam-prep"|"eli5"|"conversational"|"quiz-me",
default "standard"), history (last 3 turns, summaries only — raw text never stored) }`
Response: `{ decision: "respond"|"abstain"|"error", answer?: string,
citations?: Citation[], abstention_reason?: "no_chunks"|"low_score"|"scope_out" (optional),
audit_ref: turn_id (UUID), escalation_triggered: boolean }`
Note: audit-write failure → `decision: error` (hard-stop, AGF Rule 1), not an
abstention — SPEC-TU-001 §9.
Grounding: Tutor-Arch §4.2/§6; System-Arch lifecycle [1]–[7]. The per-turn
Governance Cycle mapping is INTERNAL to academy-tutor and is not a contract surface.
Style note: style_mode affects RENDERING ONLY; retrieval is identical across all
six modes (style is prompt-layer, decoupled from retrieval — faithfulness and
citation checks run regardless of mode). history carries summaries, never raw
queries (raw query persists only as query_hash per C4/DPDPA).
Provider behaviour specified in SPEC-TU-001. Resolved: G6 (2026-06-03).
### C3 — Tutor Retrieval (Eyes → pgvector)  [L3 SQL/RLS · academy-tutor reads academy-platform DB · Specified]
Direct pgvector read — NOT a service (confirmed: System-Arch mermaid; Tutor-Arch §3.2).
Mechanism: hybrid HNSW cosine (dense) + Postgres BM25 FTS (sparse) → RRF fusion
(k = 60, equal dense/sparse weight, ADR P-003 D-B2); top_k per path = 8;
similarity_floor = 0.70; min_chunk_count = 2 — LOCKED launch values, RAGAS-tunable
post-launch (ADR P-003 D-B1). No reranking in Phase-1 (RRF only) per ADR P-003 D-B3;
Phase-2 candidate: Cohere Rerank / cross-encoder; `rerank_scores` null in Phase-1.
Hard filter: `agent_scope = 'tutor'` (physical exclusion at index-build, fail-closed,
Corpus-Boundary) AND tenant isolation via RLS.
Returns chunk rows: `{ chapter_id, section_heading, source_path, tenant_id, content, score }`.
G1 resolved — academy-tutor consumes the scoped JWT (TTL 5 min, retrieval-read-only)
per SPEC-TU-001 §4 / SPEC-DM-001; RLS via auth.uid(), no service-role bypass.
### C4 — Audit-Write  [L3 SQL + L2 type · academy-tutor/api → academy-platform · schema LOCKED, semantics Specified]
Per-turn immutable record (Tutor-Arch §6, verbatim):
| Field | Type | Description |
|---|---|---|
| session_id | UUID | pseudonymised per DPDPA |
| turn_id | UUID | monotonic within session; immutable |
| query_hash | SHA-256 | raw query NOT stored (DPDPA) |
| retrieved_chunk_ids | string[] | from C3 retrieval |
| similarity_scores | float[] | same order as chunk_ids |
| model | string | Bedrock ARN |
| latency_ms | integer | end-to-end |
| decision | enum | respond \| abstain \| error |
| abstention_reason | string\|null | no_chunks \| low_score \| scope_out \| audit_fail |
| timestamp | ISO-8601 UTC | write time; immutable |
Semantics (LOCKED): write BEFORE response is surfaced. Audit-write failure =
Rule-1 hard stop — Tutor does not respond; escalate to system error handling
(Tutor-Arch §6, §4.2; System-Arch [6]).
G2 resolved 2026-06-03 — audit written in its own committed transaction (SPEC-DM-001 v1.0 Opt A; SPEC-AP-001 G2; SPEC-TU-001 §7); audit_fail recovery → `decision: error` hard-stop (system_errors + Founder alert) per SPEC-TU-001 §9.
### C5 — Ingest / Corpus  [L3 SQL + L2 type · academy-platform /ingest · canon path LOCKED, apparatus path resolved via G4]
Two-Consumer Split (Corpus-Boundary): Tutor reads canon via the C3 pgvector path;
Assessment Engine reads apparatus via a separate non-RAG path (direct read by an
authorised backend service; never via pgvector).
Canon → pgvector chunk shape (ADR-P-003, LOCKED):
`{ chapter_id, section_heading (verbatim H2/H3), source_path (vault-relative),
tenant_id, agent_scope: "tutor" }`
Allowlist (LOCKED, fail-closed): INDEX iff agent_scope=="tutor"; EXCLUDE if
"internal-exclude" / absent / any other value. Physical exclusion at index-build;
no query-time guard compensates.
MANIFEST (LOCKED, Corpus-Boundary): build_timestamp, vault_commit, files_indexed[],
files_excluded[], files_rejected[], path_anomalies[].
Apparatus → assessment-table shape: defined by the assessment-item schema (C8, G4 ruling).
Provider behaviour + apparatus delivery interface specified in SPEC-PL-001 §3 (apparatus = direct DB read under APPARATUS RLS by authorised backend service; no separate transport).
### C6 — Cross-Tenant Read (Command Centre)  [L3 SQL/RLS · academy-platform → academy-command · Specified (isolation lane); metric-views Phase-2]
The proof surface. Interface = governance-and-business metric aggregation, read-only:
- adoption: enrollments, active students
- engagement: sessions, Tutor interactions
- outcomes: mastery + completion rates, certificates
- governance proof: abstention rate, citation rate, audit completeness, RAGAS faithfulness
- unit economics: cost-per-student
Access (binding, ADR-P-004): a controlled, audited, Quintuple-ONLY service-role
lane operating ABOVE the RLS boundary, designed into migration 1, never reachable
from any customer surface.
G5 resolved — `quintuple_command_ro` read-lane + `command_read_log` per SPEC-DM-001 §10; provider behaviour per SPEC-PL-001 §5; C6 metric-views deferred to Phase-2 (command-centre product).
### C7 — Escalation  [L1 OpenAPI + L2 type · academy-tutor → academy-api → human · emit-envelope Specified, queue Specified]
Tutor emit on abstain (groundable now): `{ session_id, turn_id, abstention_reason,
query_hash, timestamp }` → escalation queue owned by academy-api (Backend Services).
Trigger: Blueprint D5 (never leave a student without an answer).
Emit behaviour per SPEC-TU-001 §8 (fire-and-forget + bounded retry); queue / SLA /
resolution per SPEC-AP-001 §4.
G3 resolved — queue schema, states, SLA, mentor-routing, and resolution per
SPEC-AP-001 §4 (G3.1–G3.6).
### C8 — `@academy/contracts` Shared Types  [L2 JSON Schema · published by academy-platform · imported by all · mixed status]
LOCKED types:
- **AuditEvent** — per C4 (10 fields).
- **Citation** — `{ chapter_id, section_heading, source_path }` (the only attribution
  path in v1; AGF Rule 5).
- **Chunk** — per C5 canon shape.
- **TenantContext** — `{ tenant_id, session_id }` (per C9).
- **ErrorEnvelope** — `{ code, message, retryable: boolean }` (standard across L1 APIs).
- **Manifest** — per C5.
- **AssessmentItem (v1)** — defined now per G4 ruling (YAML/JSON standard;
  section_ref required Phase-1; difficulty/bloom deferred):
```yaml
item_id: string            # e.g. T1-C03-MCQ-07
chapter_id: string         # REQUIRED — mastery mapping
section_ref: string        # REQUIRED Phase-1 — golden-set grounding
type: enum                 # mcq | sa
question_text: string
options:                   # mcq only
  - { key: A|B|C|D, text: string }
correct_option: A|B|C|D    # mcq only — deterministic auto-grade (mastery gate)
canonical_answer: string   # sa only — revealed model answer (formative, NOT gated)
difficulty: enum|null      # easy|medium|hard — OPTIONAL, Phase-2
bloom_level: string|null   # OPTIONAL, Phase-2
tenant_id: string
agent_scope: internal-exclude   # apparatus — MUST NEVER enter the Tutor index
```
Migration: one-time extract-and-convert of the existing 210 markdown questions
(7 chapters) into this schema (tracked content task).
### C9 — Auth / Tenant Propagation  [L3 + L1 cross-cutting · academy-platform → all · LOCKED]
Supabase Auth session → `tenant_id` bound to every request → Postgres RLS enforces
isolation at the DB layer before any read/write executes (System-Arch; ADR-P-002).
Every application table, the C3 pgvector index, and the C4 audit log each carry
tenant_id per row; RLS applies to vector queries and compliance records alike.
Enforcement layer specified in SPEC-PL-001 §7.
### C10 — api ↔ admin  [L1 OpenAPI · PHASE-2 SEAM]
Customer trainer/college portal, tenant-scoped, RLS-bounded. Contract slots
reserved Day-0 (stub types in `@academy/contracts`); bodies authored in Phase 2.
## 6. Pending-Input Ledger
| ID | Gap | Resolver | Target |
|---|---|---|---|
| G1 | Eyes→pgvector RLS propagation mechanism | Founder | RESOLVED 2026-06-03 (SPEC-DM-001 / SPEC-TU-001 §4) |
| G2 | Audit write/respond transactionality + fail-recovery | Founder | RESOLVED 2026-06-03 (SPEC-DM-001 v1.0, Opt A) |
| G3 | Escalation queue schema/states/SLA/resolution | api spec | RESOLVED 2026-06-03 (SPEC-AP-001 §4) |
| G4 | Assessment-item schema | Founder | RESOLVED 2026-06-03 (this doc) |
| G5 | Command cross-tenant lane interface + isolation | Founder | RESOLVED 2026-06-03 (SPEC-DM-001 v1.0, Opt A) |
| G6 | Tutor style_mode set + history window | Founder | RESOLVED 2026-06-03 (C2) |
## 7. CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.9 | 2026-06-03 | C1: consumer behaviour note added (SPEC-FE-001). | Anand Ganesan (Founder & MD) |
| v1.0.8 | 2026-06-03 | C5: apparatus delivery interface note added (SPEC-PL-001 §3). C6: header PENDING-INPUT G5 → Specified (isolation lane); metric-views Phase-2; G5 resolved note added (SPEC-DM-001 §10 + SPEC-PL-001 §5); stale Open(G5) body line deleted (resolution stated in G5-resolved note). C9: enforcement layer note added (SPEC-PL-001 §7). Open-line sweep: C4 header + Open(G2) body still stale (G2 resolved in §6; separate packet); C4 header PENDING-INPUT G2 → Specified, Open(G2) line replaced with G2-resolved note (SPEC-DM-001 Opt A / SPEC-AP-001 G2 / SPEC-TU-001 §7,§9); final Open-line sweep = zero across all C-rows. | Anand Ganesan (Founder & MD) |
| v1.0.7 | 2026-06-03 | C2: style_mode expanded to 6 modes (eli5/conversational/quiz-me added); abstention_reason audit_fail removed (→ decision: error hard-stop, SPEC-TU-001 §9); status DRAFT → Specified. C3: status PENDING-INPUT G1 → Specified; G1 resolved note added (JWT per SPEC-TU-001 §4). C7: emit-envelope DRAFT → Specified; emit behaviour note added (SPEC-TU-001 §8); C7 queue-side G3 stale-status cleared (resolved in SPEC-AP-001 §4); C3 stale Open(G1) line confirmed struck; §6 Pending-Input Ledger swept — resolved gates marked with references. | Anand Ganesan (Founder & MD) |
| v1.0.6 | 2026-06-03 | C3 Mechanism line rewritten: params (top_k=8/floor=0.70/min=2) promoted to LOCKED launch values per ADR P-003 D-B1; RRF k=60 equal-weight added (D-B2); reranking conflict resolved — Phase-1 RRF only (D-B3); Phase-2 candidate Cohere Rerank; rerank_scores null Phase-1. | Anand Ganesan (Founder & MD) |
| v1.0.5 | 2026-06-03 | §2 L1 note added: L1 OpenAPI realised as openapi.yaml SSOT in @academy/contracts, codegen + Swagger UI + CI conformance per ADR P-006. | Anand Ganesan (Founder & MD) |
| v1.0.4 | 2026-06-03 | C1 expanded: profile, signals, consents, payments rows added; escalation row expanded (mentor endpoints G3); all C1 bodies now finalised in SPEC-AP-001 §3. | Anand Ganesan (Founder & MD) |
| v1.0.3 | 2026-06-03 | C1 assessment endpoint bodies finalised in SPEC-AE-001 §7; "Open" note resolved. | Anand Ganesan (Founder & MD) |
| v1.0.2 | 2026-06-03 | Ledger sync: G1/G2/G5 resolved (SPEC-DM-001 v1.0, Option A). 5 of 6 pending-inputs now resolved; G3 (3.3.D), open. | Anand Ganesan (Founder & MD) |
| v1.0.1 | 2026-06-03 | G6 resolved: C2 style_mode = standard|simple|exam-prep (rendering only; retrieval identical), history = last 3 turns summaries-only. Ledger updated. | Anand Ganesan (Founder & MD) |
| v1.0 | 2026-06-03 | Initial registry. 10 contracts catalogued (C1–C10) across the 3-layer format model. Canon/audit/auth/ingest LOCKED; C1/C2/C7-emit DRAFT; C3/C5-apparatus/C6 PENDING-INPUT. G4 (assessment-item schema) ruled and defined. G1/G2/G5→3.3.C, G3→3.3.D, G6 open. | Anand Ganesan (Founder & MD) |
