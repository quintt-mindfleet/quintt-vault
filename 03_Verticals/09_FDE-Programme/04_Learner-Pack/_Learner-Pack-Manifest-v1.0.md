---
title: "FDE Learner Pack — Manifest"
type: learner-pack-manifest
programme: fde
status: living-production-record
version: v1.0
last_updated: 2026-11-13
owner: Founder
classification: internal
tracker_row: N-593
packet: "[[BUILD-B1-fde-learner-content-pack-v1.0]]"
source_of_truth: "[[FDE-Programme-Blueprint-v1.0]]"
tags: [fde, learner-pack, manifest, workstream-B, B1]
---

# FDE Learner Pack — Manifest (v1.0)

> **Workstream B row B1 (N-593).** This manifest is the authoritative production record for the
> FDE learner-content pack: 12 modules, 36 lessons, 7,200 minutes (120 hours), derived
> deterministically from the 36 canon chapters in `../01_Canon/`. It is what the
> `academy-platform` chain migration inserts, and it is what the apply-time hash gates assert.

---

## 1. What the pack is

Each lesson is one pack record file: `04_Learner-Pack/<strand-dir>/<canon-slug>.pack.md`.

- **Frontmatter** — the `lessons.frontmatter` JSONB object in YAML form, verbatim. Fields:
  the §7.1 identity set of [[Lesson-Module-Architecture-v1.0]] (`chapter_id`, `title`, `layer`,
  `total_minutes`, `agent_scope`, `type`, `status`, `version`), the LMS identity set
  (`programme`, `strand`, `strand_title`, `unit_id`, `week`, `estimated_hours`,
  `prerequisites`, `capstone_component`, `level`, `tool_volatility`, `sandbox_required`,
  `doc_kind`), canon's `segments[]` array verbatim, and the authored `self_paced_activities[]`
  in the exact N-216 field schema (`match_title`, `type`, `guidance`, `completion_rule`,
  `fields[]` of `{id, label, instruction, type, required, placeholder[, options]}`).
- **Body** — the `lessons.learner_content` markdown string, verbatim as inserted.

Nothing else is in a record. Provenance (source path, hashes) lives in this manifest only,
so the record frontmatter converts to JSONB with zero stripping.

## 2. Deterministic transform rules (canon → record)

Applied to every chapter; each rule exists because of a measured renderer or chain behaviour.

| # | Rule | Basis |
|---|---|---|
| T1 | Copy the body from the first `## <hook-title>` heading through the end of the closer section, ending with the `**Next: …**` navigation trailer | The renderer parses sections from `learner_content` and binds them to `segments[].title` by heading text (Lesson-Module-Architecture §7.2) |
| T2 | Drop the H1 title and the authoring preamble blockquote (layer-discipline / attribution note) | §7.2 sample starts directly at the first `##` segment; the preamble is authoring apparatus |
| T3 | Cut the four appendices at `## SMART Learning Outcomes`, `## Canonical Citation Format`, `## Canonical Definitions Glossary`, `## CHANGELOG` | These headings have no `segments[]` entry; unbound sections would render as untimed blocks. Appendices remain governance data in the canon files |
| T4 | Keep `###` sub-headings inside a segment section unchanged | They bind inside their parent segment |
| T5 | Strip any vault-absolute or `03_Verticals/...` path references from the body | N-365 / `0102_learner_content_strip_vault_paths` lesson: absolutes in shipped content are an incident class |
| T6 | Author exactly one `self_paced_activities[]` entry per chapter, `match_title` = the activity segment's title verbatim (`Lab: …`), `type` from the N-216 enum (`multi_part_response` default for code/artefact labs), `fields[]` derived from the lab's own task/requirements/tests/log sections | N-216 schema; N-342 resolver (`match_title` normalized-equals heading title); N-246/N-250 warning: an activity heading without a matching definition renders as prose with nothing to store |
| T7 | Every `segments[]` entry must correspond to exactly one `## <title>` heading in the body; the manifest gate re-proves this | Renderer's heading-binding rule |
| T8 | `status: draft`, `version: "1.0"` until strand-close promotion | Matches canon status; promotion is a strand-close act, not a B1 act |

## 3. Module (unit) table — proposed rows for the `modules` table

Unit overviews are rendered from module metadata (F1 Strand Register is explicit: no vault doc).
The 12 titles below are **proposed by B1 and carry Founder sign-off at apply time**; the
descriptions derive from the three lesson titles of each unit. Slugs: `fde-u01`…`fde-u12`.
`programme = 'fde'`, `order_index = week`.

| Unit | Week | Strand | Title (proposed) | Covers | Lessons |
|---|---|---|---|---|---|
| U1 | 1 | F1 | **Integration Programming Foundations** | Programming for integration: Python contracts, TypeScript/JSON contracts, repositories that reproduce | F1.1.1, F1.1.2, F1.1.3 |
| U2 | 2 | F1 | **Services, Async and Model Awareness** | HTTP services, production hygiene with async, and what models actually are | F1.2.1, F1.2.2, F1.2.3 |
| U3 | 3 | F2 | **Task Specification and Promptcraft** | Specifying the task, curating examples, structured outputs with rationale | F2.1.1, F2.1.2, F2.1.3 |
| U4 | 4 | F2 | **Retrieval-Augmented Generation** | Ingestion and chunking, embeddings and retrieval, grounded generation with citations | F2.2.1, F2.2.2, F2.2.3 |
| U5 | 5 | F2 | **Agentic Systems and Control** | Retrieval quality and reranking, tool loops with control, ReAct / multi-agent / MCP | F2.3.1, F2.3.2, F2.3.3 |
| U6 | 6 | F3 | **Enterprise Integration Contracts** | Integration patterns, reliability contracts, identity and authorization | F3.1.1, F3.1.2, F3.1.3 |
| U7 | 7 | F3 | **Deployment Shape and Infrastructure** | Boundaries and deployment shape, cloud landing zones and containers, IaC and resilience | F3.2.1, F3.2.2, F3.2.3 |
| U8 | 8 | F4 | **Evaluation and AI Safety** | Evaluation from intended use, RAG and agent evaluation, security/privacy/compliance | F4.1.1, F4.1.2, F4.1.3 |
| U9 | 9 | F4 | **Observability and Release Engineering** | Logs/metrics/traces, continuous delivery with release gates, incident response | F4.2.1, F4.2.2, F4.2.3 |
| U10 | 10 | F5 | **Discovery: Evidence, Mapping and Scope** | Interviewing for workflow evidence, process mapping, success criteria and scope | F5.1.1, F5.1.2, F5.1.3 |
| U11 | 11 | F5 | **Communication, Change Control and Value** | Audience-specific communication, scope/objections/change control, value realization | F5.2.1, F5.2.2, F5.2.3 |
| U12 | 12 | F5 | **Validation, Demonstration and Handover** | Validating the integrated system, demonstration and executive narrative, handover and retrospective | F5.3.1, F5.3.2, F5.3.3 |

## 4. Lesson inventory — 36 lessons, 7,200 minutes

Hash columns are `sha256[:16]` over the exact record parts (manifest hash basis: learner_content =
UTF-8 body bytes; frontmatter = the record's YAML block bytes). Concatenated assertions at insert
follow the chain-is-truth doctrine (N-51: the load-bearing gate is the chain asserting content
hashes, not a derived file agreeing with itself).

| Lesson | Unit | Week | Title | Min | Layer | Sandbox | Activity match_title | lc/fm hash |
|---|---|---|---|---|---|---|---|---|
| F1.1.1 | U1 | 1 | Python as an Integration Language | 200 | A | pyodide | Lab: The Record Normalizer | `45a8a43fcf4048a5` / `2e18c3bff9bd54cc` |
| F1.1.2 | U1 | 1 | TypeScript and JSON Contracts | 200 | A | browser-ts | Lab: The Safe Parser | pending |
| F1.1.3 | U1 | 1 | Git, Tests and Repeatability | 200 | A | false | Lab: Three Commits and a Test Suite | pending |
| F1.2.1 | U2 | 2 | HTTP Service Basics | 200 | A | pyodide | Lab: The Validated Endpoint | pending |
| F1.2.2 | U2 | 2 | Async and Production Hygiene | 200 | A | pyodide | Lab: One Hundred Slow Calls | pending |
| F1.2.3 | U2 | 2 | Model Internals and Selection | 200 | C | pyodide | Lab: The Model Selection Decision Record | pending |
| F2.1.1 | U3 | 3 | Specifying the Task | 200 | A | pyodide | Lab: Three Specifications, One Task | pending |
| F2.1.2 | U3 | 3 | Examples and Context | 200 | A | pyodide | Lab: Curating the Example Set | pending |
| F2.1.3 | U3 | 3 | Structured Outputs and Rationale | 200 | A | pyodide | Lab: Schema, Validator and Repair | pending |
| F2.2.1 | U4 | 4 | Ingestion and Chunking | 200 | A | pyodide | Lab: Two Chunkers, One Corpus | pending |
| F2.2.2 | U4 | 4 | Embeddings and Retrieval | 200 | A | pyodide | Lab: Calibrating the Floor | pending |
| F2.2.3 | U4 | 4 | Grounded Generation and Citations | 200 | C | pyodide | Lab: The Citation Audit | pending |
| F2.3.1 | U5 | 5 | Retrieval Quality and Reranking | 200 | A | pyodide | Lab: Measuring, Then Justifying a Reranker | pending |
| F2.3.2 | U5 | 5 | Tools, Loops and Control | 200 | C | pyodide | Lab: The Bounded Agent | pending |
| F2.3.3 | U5 | 5 | ReAct, Multi-Agent Patterns and MCP | 200 | C | pyodide | Lab: One Agent, Then Two | pending |
| F3.1.1 | U6 | 6 | Integration Patterns | 200 | B | pyodide | Lab: The Consent-Bound Integration | pending |
| F3.1.2 | U6 | 6 | Reliability and Contracts | 200 | C | pyodide | Lab: The Replayable Dispatch | pending |
| F3.1.3 | U6 | 6 | Identity and Authorization | 200 | A | pyodide | Lab: Three Layers of Denial | pending |
| F3.2.1 | U7 | 7 | Boundaries and Deployment Shape | 200 | A | pyodide | Lab: Draw It, Then Defend It | pending |
| F3.2.2 | U7 | 7 | Cloud Landing Zones and Containers | 200 | A | pyodide | Lab: Review a Landing Zone and a Container | pending |
| F3.2.3 | U7 | 7 | Infrastructure as Code and Resilience | 200 | A | pyodide | Lab: Read a Plan, Design a Drill | pending |
| F4.1.1 | U8 | 8 | Evaluation Starts with Intended Use | 200 | A | pyodide | Lab: Twenty-Five Items and a Thesis | pending |
| F4.1.2 | U8 | 8 | RAG and Agent Evaluation | 200 | C | (absent) | Lab: Build the Gate, Then Break It | pending |
| F4.1.3 | U8 | 8 | Security, Privacy and Compliance | 200 | B | pyodide | Lab: A Data Map, a Deletion Drill, a Consent Event | pending |
| F4.2.1 | U9 | 9 | Logs, Metrics and Traces | 200 | A | pyodide | Lab: Ten Questions, Then an Incident | pending |
| F4.2.2 | U9 | 9 | Continuous Delivery and Release Gates | 200 | A | pyodide | Lab: Build the Way Back | pending |
| F4.2.3 | U9 | 9 | Incident Response | 200 | C | pyodide | Lab: An Incident With a Misleading Theory | pending |
| F5.1.1 | U10 | 10 | Interview for Workflow Evidence | 200 | C | pyodide | Lab: One Instance, End to End | pending |
| F5.1.2 | U10 | 10 | Process Mapping and Opportunity Framing | 200 | C | pyodide | Lab: Map Three Versions of One Process | pending |
| F5.1.3 | U10 | 10 | Success Criteria and Scope | 200 | C | pyodide | Lab: Write the Criteria Before the Build | pending |
| F5.2.1 | U11 | 11 | Audience-Specific Communication | 200 | C | pyodide | Lab: One Fact Set, Three Artefacts | pending |
| F5.2.2 | U11 | 11 | Scope, Objections and Change Control | 200 | C | pyodide | Lab: Run the Objection and the Change | pending |
| F5.2.3 | U11 | 11 | Value Realization | 200 | C | pyodide | Lab: Measure One, Bound One, Claim Neither | pending |
| F5.3.1 | U12 | 12 | Validating the Integrated System | 200 | C | pyodide | Lab: Walk the Path a Real User Walks | pending |
| F5.3.2 | U12 | 12 | Demonstration and Executive Narrative | 200 | C | pyodide | Lab: Build the Argument and Break It Yourself | pending |
| F5.3.3 | U12 | 12 | Handover and Retrospective | 200 | C | pyodide | Lab: Hand It Over and Look Back | pending |

**Composition check (Blueprint §3.1/§3.3):** Layer A 18 (50%) · B 2 (6%) · C 16 (44%) — matches the
authored target (50/6/44, Layer C floor 35% met). Arithmetic: 12 units × 3 lessons × 200 min = 7,200 min = 120 h.

## 5. Completeness gates (checked before the migration is authored)

- [ ] G1 — 36/36 record files exist; scan recount equals this table exactly
- [ ] G2 — every record row carries both hashes (no `pending`)
- [ ] G3 — per record: every `segments[]` title has exactly one `## ` heading (T7 re-proven by script)
- [ ] G4 — `self_paced_activities[0].match_title` equals the activity segment title in all 36 (T6)
- [ ] G5 — zero vault-absolute/`[[`-wiki/`03_Verticals` strings inside any learner_content body (T5)
- [ ] G6 — canon source agreement: F4.1.2 canon frontmatter lacks `sandbox_required` — **canon patch proposed in the packet §D7**; record inherits the corrected value
- [ ] G7 — Blueprint §2.4 slug parity: record filenames == canon slugs + `.pack.md`

## 6. Changelog

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-13 | Manifest authored. Canon recon measured 36/36 chapters complete (incl. the F5.3 trilogy — authored on the prior sprint branch, merged PR #219; earlier same-day find ran against a partially-materialized tree and is corrected here). Exemplar record F1.1.1 produced and hashed. Remaining 35 records in production cadence F1→F2→F3→F4→F5. |
