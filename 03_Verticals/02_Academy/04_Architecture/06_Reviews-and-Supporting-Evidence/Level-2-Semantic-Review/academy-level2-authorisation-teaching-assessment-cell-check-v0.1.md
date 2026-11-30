---
title: "Academy — Teaching, assessment and certification source-role cell check"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-l2-teaching-assessment-and-entitlement-authorisation-v1.0]]", "[[academy-l2-assessment-evidence-rights-and-certificate-review-v1.0]]", "[[academy-level2-authorisation-role-cell-reconciliation-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-authorisation-teaching-assessment-cell-check-v0.1.md"
tags: [academy, architecture, level-2, authorization, review, draft]
---

# Teaching, assessment and certification — source-cell comparison

This compares **10 actions / 30 source role cells** from [[academy-authorization-architecture-v1.2|Authorization]] §4.5 against [[academy-l2-teaching-assessment-and-entitlement-authorisation-v1.0|the approved action boundary]], with [[academy-l2-assessment-evidence-rights-and-certificate-review-v1.0|related approved Level 2 detail]]. Source values and conditions below are exact transcriptions, not additional grants. ✓ means allowed within scope, C conditional, A approval rather than execution, Assigned only explicitly assigned work, Own own account or work, — no grant by that role by default. A separately held role must be independently checked.

**Restated** means the reviewed action wording captures all role distinctions for that row, including exclusion by explicit “only” wording. **Source-dependent** means the approved action architecture maps the action and requires the exact source cells, but at least one role distinction is not independently stated in the reviewed wording. Source-dependence is not in itself a conflict or missing document; it is not proof of semantic equivalence or enforcement. Full source conditions and later applicable decisions govern.

| No. / source action | FA | AS | L | Source condition | Level 2 comparison |
|---|---|---|---|---|---|
| 40: Access learning as a learner | C | C | Own | Faculty and assessors need separate learner access and entitlement. | **Restated:** Faculty and assessor need separate learner grant; own learner entitlement checked. |
| 41: View teaching content and cohort roster | Assigned | — | — | Minimum necessary for assigned teaching. | **Restated:** Assigned faculty only; source row does not grant assessor or learner through those roles. |
| 42: Respond to learner escalation | Assigned | — | Own | Only the approved escalation context. | **Source-dependent:** Assigned faculty and approved context are stated; learner-own and assessor denial are not individually restated in this row. |
| 43: Submit a learner assessment | C | C | Own | A faculty member or assessor must have a separate learner grant. | **Restated:** Learner submits own work; faculty and assessor need separate learner grants. |
| 44: View a submission and assess Applied Project / Professional Review | C | Assigned | Own | Faculty requires a separate approved assessor grant and assignment. | **Restated:** Assigned assessor, separately approved faculty assessor grant/assignment and learner own are stated. |
| 45: Record an assessment outcome | C | Assigned | — | Assigned work and approved rubric only. | **Restated:** Assigned authorised human, conditional faculty and learner denial stated; rubric and evidence preserved. |
| 46: Assess own submission | — | — | — | Prohibited even when multiple roles are held. | **Restated:** Self-assessment denied even with multiple roles; conflict routed for review. |
| 47: Correct an assessment outcome | — | C | — | Controlled correction or appeal; retain original evidence. Procedure remains open. | **Restated:** Conditional assessor correction with retained evidence; no faculty or learner grant in source row. |
| 48: Issue or revoke a certificate | — | — | — | Quintuple-authorised process issues after human assessment and all programme requirements; correction or revocation requires controlled human review, recorded reason and appropriate notice. Specific issuing authority and procedures remain open. | **Restated:** Faculty, assessor and learner roles do not issue/revoke; separately authorised human process, reason and notice required. |
| 49: View/retain an earned completion certificate | C | C | Own | Entitled learner or separately authorised role; B2B learner may retain it after removal. | **Restated:** Learner retains own earned certificate; conditional separately authorised roles and B2B retention are stated. |

## Findings and limitations

- 9 rows are classified **restated** and 1 **source-dependent**. This is an action-text comparison, not a test of individually enforced permissions. No direct contradiction was identified in the reviewed action wording; other downstream specifications and implementations are not exhaustively checked.
- Source roles are not interchangeable: apply actual assignment, scope, purpose and separately held grants, including the conditions in the locked source. Candidate checks remain **unexecuted**; no actual access, policy configuration or operations are authorised.
- Other authorisation matrices and cross-document semantics require separate verification; a source reference is not evidence that downstream design or code enforces every source cell.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared source action cells with approved Level 2 wording and identified which distinctions still depend on the original matrix. |
