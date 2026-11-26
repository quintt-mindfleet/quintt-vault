---
title: "FDE Learner Pack — Manifest"
type: learner-pack-manifest
programme: fde
status: living-production-record
version: v1.3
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
| T5b | Wiki-links inside a teachable body become plain citation titles: `[V3.2.1_DPDPA-2023](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/03_Canon-Layer-B/V3.2.1_DPDPA-2023.md)` → `DPDPA 2023` (ID prefix stripped, hyphens humanised). One chapter affected: F3.1.1 (Layer-B Indian anchors, three citations) | Gate-fired at emission; transform is mechanical only |
| T8 | `status: draft`, `version: "1.0"` until strand-close promotion | Matches canon status; promotion is a strand-close act, not a B1 act |

## 3. Module (unit) table — proposed rows for the `modules` table

Unit overviews are rendered from module metadata (F1 Strand Register is explicit: no vault doc).
The 12 titles below are **proposed by B1 and carry Founder sign-off at apply time**

**Sign-off status 2026-11-13:** provisionally approved by Founder's full-scope go-ahead (amendable at apply review); module/lesson pinned uuids + md5 register: `migration/_checksum-register-20261113160000.md`.; the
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

| Lesson | Unit | Week | Title | Min | Layer | Sandbox | Activity match_title | lc/fm hash (sha256:16) |
|---|---|---|---|---|---|---|---|---|
| F1.1.1 | U1 | 1 | Python as an Integration Language | 200 | A | pyodide | Lab: The Record Normalizer | `45a8a43fcf4048a5` / `2e18c3bff9bd54cc` |
| F1.1.2 | U1 | 1 | TypeScript and JSON Contracts | 200 | A | browser-ts | Lab: The Safe Parser | `84a6469d0e20fe50` / `d0127459ae9ce213` |
| F1.1.3 | U1 | 1 | Git, Tests and Repeatability | 200 | A | false | Lab: Three Commits and a Test Suite | `f20d4d4cf0d954af` / `f3e631ba53b64ad0` |
| F1.2.1 | U2 | 2 | HTTP Service Basics | 200 | A | pyodide | Lab: The Validated Endpoint | `4d970413543b1742` / `3462a718c8e51274` |
| F1.2.2 | U2 | 2 | Async and Production Hygiene | 200 | A | pyodide | Lab: One Hundred Slow Calls | `03d370ad59935a53` / `2b5dd0bf758cf9ab` |
| F1.2.3 | U2 | 2 | Model Internals and Selection | 200 | C | pyodide | Lab: The Model Selection Decision Record | `fbcb275a37306355` / `816e3a77c65a7ee9` |
| F2.1.1 | U3 | 3 | Specifying the Task | 200 | A | pyodide | Lab: Three Specifications, One Task | `4d07e6868726867e` / `68edc3e4d421c2d7` |
| F2.1.2 | U3 | 3 | Examples and Context | 200 | A | pyodide | Lab: Curating the Example Set | `801b5db7ec89dc96` / `8b559a722e789807` |
| F2.1.3 | U3 | 3 | Structured Outputs and Rationale | 200 | A | pyodide | Lab: Schema, Validator and Repair | `ac16ab7140229c80` / `ff21ba8a8dcd1d04` |
| F2.2.1 | U4 | 4 | Ingestion and Chunking | 200 | A | pyodide | Lab: Two Chunkers, One Corpus | `9c5ee374253e375d` / `ad77f71621945aa4` |
| F2.2.2 | U4 | 4 | Embeddings and Retrieval | 200 | A | pyodide | Lab: Calibrating the Floor | `9c4f4149f0b13c36` / `a39ed0a417eff4dd` |
| F2.2.3 | U4 | 4 | Grounded Generation and Citations | 200 | C | pyodide | Lab: The Citation Audit | `399b9446fb415b00` / `7443767a6e129b1b` |
| F2.3.1 | U5 | 5 | Retrieval Quality and Reranking | 200 | A | pyodide | Lab: Measuring, Then Justifying a Reranker | `9721eda44010fe5c` / `64abc1825786d5bd` |
| F2.3.2 | U5 | 5 | Tools, Loops and Control | 200 | C | pyodide | Lab: The Bounded Agent | `b0b85e4a617448d1` / `3cf01cb95659c9e3` |
| F2.3.3 | U5 | 5 | ReAct, Multi-Agent Patterns and MCP | 200 | C | pyodide | Lab: One Agent, Then Two | `11c332c1297a7545` / `5f5796c03ba8b56e` |
| F3.1.1 | U6 | 6 | Integration Patterns | 200 | B | pyodide | Lab: The Consent-Bound Integration | `133b98e6c382d096` / `7e5785b5f82d24f7` |
| F3.1.2 | U6 | 6 | Reliability and Contracts | 200 | C | pyodide | Lab: The Replayable Dispatch | `500f71e9287b057b` / `e45a1a06e4a2ef53` |
| F3.1.3 | U6 | 6 | Identity and Authorization | 200 | A | pyodide | Lab: Three Layers of Denial | `910f4981dd1f0aec` / `b5f2f59ae83af3cf` |
| F3.2.1 | U7 | 7 | Boundaries and Deployment Shape | 200 | A | pyodide | Lab: Draw It, Then Defend It | `c9ceed44ef7b595e` / `1463f836dc13b954` |
| F3.2.2 | U7 | 7 | Cloud Landing Zones and Containers | 200 | A | pyodide | Lab: Review a Landing Zone and a Container | `a40f7d7ca855ec1f` / `0c08fe8243591ac5` |
| F3.2.3 | U7 | 7 | Infrastructure as Code and Resilience | 200 | A | pyodide | Lab: Read a Plan, Design a Drill | `26ea5fa2dccffae3` / `698bc4d9dcaf5128` |
| F4.1.1 | U8 | 8 | Evaluation Starts with Intended Use | 200 | A | pyodide | Lab: Twenty-Five Items and a Thesis | `6e201933c6b918f5` / `6c1ea476af67197c` |
| F4.1.2 | U8 | 8 | RAG and Agent Evaluation | 200 | C | pyodide | Lab: Build the Gate, Then Break It | `8b89451957ec07d6` / `af89d1e3f23d3a4a` |
| F4.1.3 | U8 | 8 | Security, Privacy and Compliance | 200 | B | pyodide | Lab: A Data Map, a Deletion Drill, a Consent Event | `abf2b4c97ea088e9` / `84943f7c4ba7db70` |
| F4.2.1 | U9 | 9 | Logs, Metrics and Traces | 200 | A | pyodide | Lab: Ten Questions, Then an Incident | `dc1d7c2dcb3af177` / `5e34ee5a067a0d11` |
| F4.2.2 | U9 | 9 | Continuous Delivery and Release Gates | 200 | A | pyodide | Lab: Build the Way Back | `1622e803b9c7ec56` / `2bfdb396950d27dd` |
| F4.2.3 | U9 | 9 | Incident Response | 200 | C | pyodide | Lab: An Incident With a Misleading Theory | `4fd9ea8fff34643f` / `99a03b066852bc9d` |
| F5.1.1 | U10 | 10 | Interview for Workflow Evidence | 200 | C | pyodide | Lab: One Instance, End to End | `ecf0b048ce99b626` / `8e1e55a4c375e8b7` |
| F5.1.2 | U10 | 10 | Process Mapping and Opportunity Framing | 200 | C | pyodide | Lab: Map Three Versions of One Process | `6df01a4adc71f7b1` / `e961f36df74ae3a6` |
| F5.1.3 | U10 | 10 | Success Criteria and Scope | 200 | C | pyodide | Lab: Write the Criteria Before the Build | `d6cb9c02b39b6a57` / `acaea7125b9f2c68` |
| F5.2.1 | U11 | 11 | Audience-Specific Communication | 200 | C | pyodide | Lab: One Fact Set, Three Artefacts | `5cacc17c82e6c4fa` / `3ac4f7237a3aa8a7` |
| F5.2.2 | U11 | 11 | Scope, Objections and Change Control | 200 | C | pyodide | Lab: Run the Objection and the Change | `e0bae180403ebd37` / `e1f9eadd1bd31502` |
| F5.2.3 | U11 | 11 | Value Realization | 200 | C | pyodide | Lab: Measure One, Bound One, Claim Neither | `df1e95c939d60482` / `0f35767c0a945415` |
| F5.3.1 | U12 | 12 | Validating the Integrated System | 200 | C | pyodide | Lab: Walk the Path a Real User Walks | `9cc644f4d66454ef` / `b717027851985ce7` |
| F5.3.2 | U12 | 12 | Demonstration and Executive Narrative | 200 | C | pyodide | Lab: Build the Argument and Break It Yourself | `9755c0f42c8917ca` / `6c392ba05fe8d1b8` |
| F5.3.3 | U12 | 12 | Handover and Retrospective | 200 | C | pyodide | Lab: Hand It Over and Look Back | `638f863274ac8b23` / `0ac75977a2c87cb0` |

**Composition check (Blueprint §3.1/§3.3):** Layer A 18 (50%) · B 2 (6%) · C 16 (44%) — matches the
authored target (50/6/44, Layer C floor 35% met). Arithmetic: 12 units × 3 lessons × 200 min = 7,200 min = 120 h.

## 5. Completeness gates (checked before the migration is authored)

**ALL GREEN 2026-11-13 — `tools/verify_pack.py` exit 0; file-measured hashes == emitter-reported hashes (36/36).**

- [x] G1 — 36/36 record files exist; scan recount equals this table exactly
- [x] G2 — every record row carries both hashes (no `pending`)
- [x] G3 — per record: every `segments[]` title has exactly one `## ` heading (T7 re-proven by script)
- [x] G4 — `self_paced_activities[0].match_title` equals the activity segment title in all 36 (T6)
- [x] G5 — zero vault-absolute/`[[`-wiki/`03_Verticals` strings inside any learner_content body (T5)
- [x] G6 — canon source agreement: F4.1.2 canon frontmatter lacks `sandbox_required` — **canon patch proposed in the packet §D7**; record inherits the corrected value
- [x] G7 — Blueprint §2.4 slug parity: record filenames == canon slugs + `.pack.md`

## 6. Changelog

| Version | Date | Change |
|---|---|---|
| v1.3 | 2026-11-13 | **APPLIED TO RDS:** `20261113160000_fde_learner_content_pack.sql`; D4 green; per-row md5 == register 36/36. |
| v1.2 | 2026-11-13 | Emission landed (`migration/20261113160000_fde_learner_content_pack.sql` + D4 + checksum register); titles provisionally signed; register reference. |
| v1.1 | 2026-11-13 | **PACK COMPLETE: 36/36 records emitted and hash-locked.** Verifier added (`tools/verify_pack.py`); gates G1-G7 all green; A/B/C 18/2/16; 7,200 min. T5b added (wiki-link citation transform; F3.1.1). Canon one-key completion applied per packet D7b: F4.1.2 `sandbox_required: pyodide` (lab-intro evidence). B1 vault-side therefore complete; founder-local apply per BUILD-B1 P0->D7 remains.
| v1.0 | 2026-11-13 | Manifest authored. Canon recon measured 36/36 chapters complete (incl. the F5.3 trilogy — authored on the prior sprint branch, merged PR #219; earlier same-day find ran against a partially-materialized tree and is corrected here). Exemplar record F1.1.1 produced and hashed. Remaining 35 records in production cadence F1→F2→F3→F4→F5. |
