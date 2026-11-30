---
title: "Academy — Learner information and reporting source-role cell check"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-l2-organisation-authority-and-reporting-v1.0]]", "[[academy-l2-organisation-report-generation-and-export-v1.0]]", "[[academy-level2-authorisation-role-cell-reconciliation-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-authorisation-learner-information-cell-check-v0.1.md"
tags: [academy, architecture, level-2, authorization, review, draft]
---

# Learner information and reporting — source-cell comparison

This compares **8 actions / 48 source role cells** from [[academy-authorization-architecture-v1.2|Authorization]] §4.4 against [[academy-l2-organisation-authority-and-reporting-v1.0|the approved action boundary]], with [[academy-l2-organisation-report-generation-and-export-v1.0|related approved Level 2 detail]]. Source values and conditions below are exact transcriptions, not additional grants. ✓ means allowed within scope, C conditional, A approval rather than execution, Assigned only explicitly assigned work, Own own account or work, — no grant by that role by default. A separately held role must be independently checked.

**Restated** means the reviewed action wording captures all role distinctions for that row, including exclusion by explicit “only” wording. **Source-dependent** means the approved action architecture maps the action and requires the exact source cells, but at least one role distinction is not independently stated in the reviewed wording. Source-dependence is not in itself a conflict or missing document; it is not proof of semantic equivalence or enforcement. Full source conditions and later applicable decisions govern.

| No. / source action | OO | OA | OC | FA | AS | L | Source condition | Level 2 comparison |
|---|---|---|---|---|---|---|---|---|
| 32: Invitation and enrolment status | ✓ | ✓ | C | Assigned | — | Own | Coordinator and faculty are scope-limited. | **Source-dependent:** Level 2 states scoped faculty/coordinator and learner-own handling; exact OO/OA and assessor denial require the source row. |
| 33: Progress percentage, completed and pending modules | ✓ | ✓ | C | Assigned | — | Own | Sponsored programme only; approved reporting fields. | **Source-dependent:** Sponsored approved fields and scoped faculty/coordinator stated; exact sponsor and assessor cells require source. |
| 34: Assessment status and final outcome | ✓ | ✓ | C | C | Assigned | Own | Faculty access only as required by assigned duties. | **Source-dependent:** Different status categories, faculty scope and assessor assignment are distinguished generally; exact row cells require source. |
| 35: Certificate and completion status | ✓ | ✓ | C | C | C | Own | Subject to approved reporting and relevant assignment. | **Source-dependent:** Certificate status and assignment are distinguished generally; exact faculty and assessor conditions require source. |
| 36: Raw assessment answers | — | — | — | C | Assigned | Own | Faculty only if specifically required and authorised. | **Source-dependent:** Sponsor denial, assigned assessor and conditional faculty are stated; learner-own cell is not expressly repeated in this row; see learner-copy boundary. |
| 37: Private tutor conversations | — | — | — | C | — | Own | Faculty access only under approved escalation/sharing process. | **Restated:** Sponsor and assessor denied by default, faculty conditional on approved sharing, learner own; exact source conditions control. |
| 38: Private faculty assessment notes or detailed tutor inferences | — | — | — | C | C | C | No sponsor access by default; access for a documented need only. Learner access and correction rights require policy review. | **Source-dependent:** No sponsor access by default and documented need are stated; separate faculty, assessor and learner conditional cells require source and policy review. |
| 39: Personal B2C or another organisation's learning | — | — | — | — | — | C | A person may access their own separate account; no transfer or organisational access. | **Source-dependent:** No organisation grant to separate B2C or other organisation account; own separate-account access is stated, but precise other role cells require source. |

## Findings and limitations

- 1 rows are classified **restated** and 7 **source-dependent**. This is an action-text comparison, not a test of individually enforced permissions. No direct contradiction was identified in the reviewed action wording; other downstream specifications and implementations are not exhaustively checked.
- Source roles are not interchangeable: apply actual assignment, scope, purpose and separately held grants, including the conditions in the locked source. Candidate checks remain **unexecuted**; no actual access, policy configuration or operations are authorised.
- Other authorisation matrices and cross-document semantics require separate verification; a source reference is not evidence that downstream design or code enforces every source cell.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared source action cells with approved Level 2 wording and identified which distinctions still depend on the original matrix. |
