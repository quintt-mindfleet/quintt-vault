---
title: "Academy Platform — Assessment Engine (SPEC-AE-001)"
doc_type: Specification
id: SPEC-AE-001
status: Accepted
version: v1.0
date: 2026-06-03
owner: "Quintuple Technology Private Limited"
decision_maker: "Founder (AG) — sole approver"
agent_scope: internal-exclude
governs: "academy-api assessment runtime: apparatus delivery, formative scoring + mastery gate, summative capstone/viva orchestration, certificate issuance"
related:
  - "[[Academy-Platform-Contract-Registry-v1.0]]"
  - "[[Academy-Platform-Data-Model-and-RLS-v1.0]]"
  - "[[Academy-Platform-ADR-P005-Assessment-Integrity-Model-v1.0]]"
  - "[[Academy-Platform-ADR-P004-Repo-Topology-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Academy-Platform-Tutor-Architecture-v1.0]]"
  - "[[Academy-Platform-System-Architecture-v1.0]]"
  - "[[Vertical-Core-Docs-Linkage-Registry-v1.0]]"

persona_routing:
  - ctopod
  - masterpod
  - pmopod


> **Programme link (2026-10-30).** This is a vertical reference document: it states what the product **is**. Authority for dated delivery decisions taken since 30 October 2026 — hosting, region, DNS, palette, sequence — sits in `02_Functions/03_Engineering-and-Technology/`:
> [[Academy-Delivery-Roadmap-2026-Q4-v1.0]] · [[ADR-ENG-002-AWS-Demo-Hosting-v1.0]] · [[AI-Governance-Experience-v1.0]] · [[academy-platform-completion-tracker]] · [[Build-Packets-Index-v1.0]] · [[Vertical-Core-Docs-Linkage-Registry-v1.0]]
> Where this document and those disagree, **the function documents win for what we do next, and this document remains authoritative for what the product is.** The join is maintained in [[Vertical-Core-Docs-Linkage-Registry-v1.0]], which records every divergence explicitly rather than editing this document's frozen decisions.

# Academy Platform — Assessment Engine (SPEC-AE-001)
## 1. Scope & Placement
The Assessment Engine is the apparatus consumer in `academy-api` (ADR P-004). It reads
platform-owned tables via the direct non-RAG service path — never pgvector — and
executes all assessment runtime logic: apparatus delivery, formative auto-grading,
mastery gate computation, summative capstone/viva orchestration, and certificate
issuance triggers.
The Assessment Engine is the Two-Consumer Split counterpart to the Tutor. The Tutor
reads canon via C3 pgvector (RAG); the Assessment Engine reads apparatus via
direct backend service access to `assessment_items` and the summative tables in
academy-platform. These are architecturally separated consumers of the same
curriculum source-of-truth — they share no code path and serve distinct purposes.
Owns: formative item delivery + auto-grading + mastery gate; summative capstone/viva
orchestration + rubric-scored assessment; program-tiered certificate issuance trigger.
Does NOT own: `/ingest` pipeline (academy-platform); escalation queue implementation
(academy-api Backend Services spec, G3); the Tutor (academy-tutor); admin item/rubric
authoring UI (Phase-2, C10).
## 2. Design Principles
- **Server-side scoring only (AE-D1).** `correct_option` and `canonical_answer` are
  never included in any student-facing response. Keys are read server-side, consumed
  immediately for grading or reveal, and never serialised into client payloads. This
  is a hard invariant; stripping is tested in contract tests (academy-infra).
- **Two distinct gates.** The mastery gate (formative, 95% MCQ) governs module
  progression; it is not the certificate gate. The certification gate (summative,
  capstone + viva `result=pass`) governs credential issuance. A student who passes
  the mastery gate has not earned a certificate; a student who earns a certificate
  has necessarily passed the mastery gate.
- **MCQ deterministic; SA formative-only.** MCQ items are auto-graded server-side
  (`answer == correct_option`). SA items are not auto-graded; attempts are appended
  with `is_correct=null`; the `canonical_answer` is revealed in the result response
  for self-assessment (AE-D4). SA answers are not gated.
- **`assessment_attempts` append-only; mastery is derived.** Every submit appends
  new attempt rows; no attempt is updated or deleted. `mastery_state_cached` on
  `progress` is derived from attempts on every submit and is rebuildable from
  `assessment_attempts` at any time (AE-D2). It is a cache, not a source of truth.
- **Certification is program-tiered (AE-D3).** Different programs carry different
  certificate gates. Phase-1: Foundations (formative only) and Practitioner
  (formative + capstone/viva). Builder is out of scope.
## 3. Data Dependencies (SPEC-DM-001 v1.1)
**Reads (direct service path, RLS-scoped via service role):**
- `assessment_items` — apparatus; direct path (never pgvector); APPARATUS RLS class
- `rubrics` — published scoring rubric for capstone/viva; TENANT-READ
- `capstone_submissions` — student submissions; STUDENT-SELF + ASSESSOR
- `viva_records` — assessor-written records; STUDENT-SELF + ASSESSOR
- `assessor_assignments` — assignment scope for ASSESSOR class
- `enrollments` — program, status, gate invariant (onboarding_complete → pending_payment → active → completed)
- `progress` — current module state + mastery_state_cached
- `completions` — all-modules-complete gate

**Writes (service/RPC, RLS-scoped; all append-only or targeted update):**
- `assessment_attempts` — append on every formative submit (is_correct, score)
- `progress.mastery_state_cached` — update on every submit (derived recompute, AE-D2)
- `progress.state` — advance on gate met (progression)
- `completions` — append when all-modules-complete + mastery gate met
- `certificates` — append on tiered gate trigger (AE-D3)
- Mediates student writes to `capstone_submissions` (versioned append); mediates
  assessor writes to `viva_records` (ASSESSOR class, assignment-scoped, append-only)
## 4. Formative Path
### Delivery — `GET /v1/assessments/{moduleId}/items`
Reads module's `assessment_items` via the direct apparatus path (APPARATUS class;
never pgvector). Strips `correct_option` from all MCQ items and `canonical_answer`
from all SA items before serialisation (AE-D5). Returns the full module bank;
item sampling and adaptive difficulty are Phase-2.
### Submit — `POST /v1/assessments/{moduleId}/submit`
For each submitted answer:
- **MCQ:** deterministic grade (`answer == correct_option`); append `assessment_attempts`
  row (`is_correct=true|false`, `score=1|0`).
- **SA:** no auto-grade; append attempt (`is_correct=null`, `score=null`); the
  `canonical_answer` is returned in the response for self-assessment (AE-D4); it is
  not a gate.

After all attempts appended, recompute mastery (AE-D2): module mastery % = count of
MCQ items with at least one correct attempt ÷ total MCQ items in module (best-attempt-
per-item model). Write `progress.mastery_state_cached`. If mastery % ≥ 0.95: set mastery
gate met, advance `progress.state`. Retries are unlimited.
### Result — `GET /v1/assessments/{attemptId}/result`
Returns per-item feedback: MCQ `is_correct` + explanation; SA `canonical_answer`.
Returns module mastery % and gate status at time of retrieval.
### Invariant
`mastery_state_cached` is derived and recomputed on every submit. A reconcile job
can rebuild it from the full `assessment_attempts` ledger for any student at any time.
The 95% gate is a progression gate only; it does not issue a certificate by itself.
## 5. Summative Path
### Capstone
A student submits `content_ref` + `ai_use_disclosure` (JSON: tools, purposes,
governance notes; required even when "no AI used" — the disclosure IS the
governance artefact per ADR P-005). The engine appends a `capstone_submissions` row
(versioned: each save = new row; latest per (user, enrollment, program) = current).
Capstone availability is gated on the program's formative mastery gate being complete
(Practitioner program).
### Assignment
On the student's final submission, an `assessor_assignments` row is created (Phase-1:
manual admin assignment; `status=assigned`). The assigned assessor gains ASSESSOR-
class access to the submission and its related viva record scope.
### Viva
The assigned assessor (ASSESSOR class, assignment-scoped per SPEC-DM-001 §4.2)
appends a `viva_records` row: `rubric_id`, per-criterion `scores` (JSON keyed to
rubric criteria), engine-computed weighted `total_score`, `result` (pass|fail|referred),
`recording_ref`, `notes`. Append-only: the viva record is an immutable assessment
record. `result` is the assessor's determination against the published rubric; the
engine records `total_score` for audit and analytics; an optional `rubrics.pass_mark`
field MAY advise the assessor but the default is assessor judgment.
### Resolution
- `pass` → certificate issuance path (§6).
- `referred` → student may submit a new capstone version and re-viva.
- `fail` → terminal for the cohort (policy; not a platform gate — the platform records
  the outcome; cohort retry policy is an operational decision).
## 6. Certificate Issuance (Program-Tiered, AE-D3)
- **Foundations program:** on formative mastery complete (all modules ≥ 95% MCQ mastery)
  + `completions` row appended → issue Certificate of Completion (no capstone or viva
  required).
- **Practitioner program:** on formative mastery complete + `capstone_submissions` row
  present + `viva_records` row with `result=pass` → issue Practitioner Certificate.
- **Builder program:** out of scope (platform does not auto-issue; selection-based).

Issuance appends a `certificates` row with an unguessable `verify_code` (UUID or
equivalent entropy) that drives the public verify endpoint (`GET /v1/certificates/verify/{code}`
per C1), which confirms issuance and that (for Practitioner) capstone + viva were
assessed — an auditable credential chain. Co-branding (certificate template, logo
placement) is a rendering concern outside this spec.
Idempotent: the engine checks for an existing active certificate per (user, enrollment,
program) before appending. Reissue (e.g., corrected cert) = new append-only row; the
old row is superseded by convention, not deleted.
## 7. Finalised C1 Assessment Endpoint Bodies (Resolves C1 Open Item)
These schemas are the canonical bodies referenced by the academy-api spec (3.3.D).
They resolve the C1 registry's prior "Open: full schema bodies finalised at 3.3.D"
note (see SPEC-CR-001 §C1, now updated to reference this section).
### GET /v1/assessments/{moduleId}/items — Response 200
```yaml
items:
  - item_id: string           # e.g. T1-C03-MCQ-07
    chapter_id: string        # mastery mapping
    section_ref: string       # golden-set grounding
    type: enum                # mcq | sa
    question_text: string
    options:                  # mcq only; correct_option STRIPPED (AE-D5)
      - { key: A|B|C|D, text: string }
    difficulty: enum|null     # easy|medium|hard — null if not set (Phase-2)
    bloom_level: string|null  # Phase-2
# correct_option and canonical_answer are NEVER present in this response
```
### POST /v1/assessments/{moduleId}/submit — Request Body
```yaml
answers:
  - item_id: string
    answer: string            # A|B|C|D for mcq; free text for sa
```
### POST /v1/assessments/{moduleId}/submit — Response 200
```yaml
attempt_id: string            # UUID — reference for /result lookup
results:
  - item_id: string
    type: enum                # mcq | sa
    is_correct: boolean|null  # mcq: true|false; sa: null (not auto-graded, AE-D4)
    score: number|null        # mcq: 0|1; sa: null
    canonical_answer: string|null  # sa only — revealed for self-assessment; mcq: null
mastery:
  module_id: string
  mastery_pct: number         # 0.0–1.0; % MCQ items with ≥1 correct attempt (best-attempt-per-item)
  mastery_cached: boolean     # true if progress.mastery_state_cached updated this submit
  gate_met: boolean           # true if mastery_pct ≥ 0.95
  progress_state: string      # current progress.state after this submit
```
### GET /v1/assessments/{attemptId}/result — Response 200
```yaml
attempt_id: string
module_id: string
items:
  - item_id: string
    type: enum
    is_correct: boolean|null
    score: number|null
    explanation: string|null  # mcq: short explanation of correct answer; sa: null
    canonical_answer: string|null  # sa only; mcq: null
mastery:
  mastery_pct: number
  gate_met: boolean
  progress_state: string
```
## 8. Failure Modes & Guards
- **Apparatus leakage:** `correct_option` and `canonical_answer` are stripped before
  any student payload is serialised. Stripping is a contract-tested invariant in
  academy-infra; a payload that includes either field fails the contract test.
- **Mastery-cache drift:** `mastery_state_cached` is derived on every submit and is
  rebuildable from `assessment_attempts` at any time. A reconcile job can correct
  any drift without user impact.
- **Mis-assignment (ASSESSOR class):** The ASSESSOR RLS policy (SPEC-DM-001 §4.2)
  blocks any assessor from reading or writing viva records for submissions not
  assigned to them via `assessor_assignments`. An unassigned assessor has no row
  access regardless of is_assessor() status.
- **Cert integrity:** Certificate issuance checks the tiered gate conditions before
  appending. The `verify_code` is unguessable; the public verify endpoint is
  unauthenticated but reveals only issuance status and credential chain — no PII.
- **AI-disclosure absent:** The engine rejects a capstone submit if `ai_use_disclosure`
  is null or absent. Even "no AI used" must be an explicit JSON disclosure. An
  undisclosed-AI-use finding at viva is an integrity flag per ADR P-005 (not a
  platform-automated outcome — the assessor flags it; the engine records it).
## 9. Out of Scope / Forward Refs
- `/ingest` pipeline (academy-platform — writes to assessment tables; Two-Consumer
  Split write path).
- Escalation queue implementation (academy-api Backend Services spec; G3 open).
- Item sampling and randomisation, difficulty/bloom-level adaptivity (Phase-2).
- Admin item/rubric authoring portal (C10, Phase-2 admin portal).
- The 210→AssessmentItem schema extraction (separate content task; C8 migration note).
- Proctoring (ADR P-005 threshold-only; not in Phase-1 scope absent named triggers).
- Assessor certification workflow (admin-managed; assessor_certifications table is
  admin-owned; certification of new assessors is an ops process outside platform scope).
## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-06-03 | Accepted. Founder-ruled AE-D1–D5: server-side-only scoring (AE-D1); mastery derived/cached, 95% gate, best-attempt-per-item (AE-D2); program-tiered certificate issuance (AE-D3); SA formative-only with canonical_answer reveal (AE-D4); delivery strips correct_option and canonical_answer (AE-D5). Finalises C1 assessment endpoint bodies (§7). Two-Consumer Split counterpart to the Tutor. | Anand Ganesan (Founder & MD) |
