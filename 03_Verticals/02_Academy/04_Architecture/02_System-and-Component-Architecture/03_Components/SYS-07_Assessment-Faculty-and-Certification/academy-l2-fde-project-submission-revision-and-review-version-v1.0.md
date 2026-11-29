---
title: "Academy Level 2 — FDE project submission revision and review version"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-fde-project-submission-revision-and-review-version-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-assessment-and-certification-architecture-v1.2]]", "[[academy-product-scope-and-first-release-boundary-v0.4]]", "[[academy-fde-scenario-submission-delivery-controlled-amendment-proposal-v1.0]]", "[[academy-l2-fde-project-evidence-intake-and-review-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-07_Assessment-Faculty-and-Certification/academy-l2-fde-project-submission-revision-and-review-version-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# FDE project submission revision and review version

> **Founder-approved at stated scope (D-489).** Source-derived logical handoffs only; no implementation, processing, operational action or release is authorised.

## Source and identified Level 2 handoff

[[academy-assessment-and-certification-architecture-v1.2|Assessment Foundation]] §§5 and 8–9 requires protected submitted evidence, an independent human decision and fair continuity. [[academy-l2-fde-project-evidence-intake-and-review-v1.0|FDE evidence intake architecture]] covers ZIP receipt, safe handling and assigned review but leaves the revision and review-version handoff implicit. [[academy-product-scope-and-first-release-boundary-v0.4|Approved product scope]] §8 and the applied [[academy-fde-scenario-submission-delivery-controlled-amendment-proposal-v1.0|controlled FDE amendment]] AF-17 state that learners may revise ZIP submissions before formal review; later corrections use an approved traceable process. This draft does not choose the review-start event or establish a storage mechanism.

## Revision and assessment handoffs

| Stage | Responsibility and result | Constraint |
|---|---|---|
| Disclose conditions | SYS-07 relates the applicable programme/version, scenario, formal purpose, assistance, evidence, review and correction conditions to the learner's authorised work. | Review-start definition, cutoff, submission validity and notices remain open; do not invent a deadline or an operational review window. Formal evidence is separate from ordinary private tutoring and formative work. |
| Submit and revise before review | CMP-15/24 accept only independently authorised learner ZIP submissions and revisions, associating each applicable version with the relevant account, programme and evidence context. CMP-20 supports minimised trace. | Learners may revise before formal review under approved conditions; receipt is not proof of safe file, actual execution, completeness or a pass. Do not silently overwrite evidence or assume code execution. Secure storage, access and integrity design remain open. |
| Begin formal review | The approved future process identifies the applicable submitted version and evidence for the assigned reviewer; CMP-03 checks current learner/assessor, assignment, scope and each resource. | The moment review begins and version cutoff are not selected here. A version association is not proof an AI reviewer can access the ZIP; no inherited permission or automatic assessment verdict follows. |
| Later correction | Route a later correction through the separately approved traceable process, preserving relevant earlier evidence and its relationship to the correction; communicate supported status. | Do not silently alter reviewed evidence or remove challenge/reassessment rights. Correction does not automatically restart assessment, extend entitlement, permit a new submission deadline or trigger a result. Exact procedure, retention and fairness need approval. |
| Decision and after expiry | The assigned approved human considers relevant actual project/review evidence and independently decides under the applicable programme standard. SYS-07 may review and communicate a valid pre-expiry submission after expiry under appropriate controls. | FDE certification needs a reviewable record of at least one actual relevant run/test; a planned or claimed run is not observed evidence. AI ratings are advisory; no automatic pass or extension of general course access. |
| Unsafe, unavailable or disputed version | Hold affected protected work and route to authorised review with honest pending status; preserve available evidence where possible. | No automatic learner failure due to technical interruption; required permission or trace failure blocks affected operation absent an approved alternative. No guarantee of recovery or service capacity. |

## Candidate checks

Not executed: pre-review revision; traceable later correction without silent overwrite; changed scenario and correct evidence version; assigned assessor only; untrusted ZIP not auto-executed; valid timely submission reviewed after expiry; missing actual run/test cannot certify; trace outage. Privacy, safe file handling, disclosure, time boundaries and release remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for Founder review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-489); open decisions and unexecuted checks remain. |
