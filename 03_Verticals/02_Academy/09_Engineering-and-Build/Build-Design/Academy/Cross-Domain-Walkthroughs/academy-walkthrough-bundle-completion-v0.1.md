---
title: "Academy Cross-Domain Walkthrough — Direct bundle and delayed certificate"
version: "0.1"
status: draft
---

# Direct bundle and delayed certificate

**Illustrative design walkthrough, not an executed test.** Names, dates and events are synthetic assumptions, not real users or transactions. Sources: [[academy-lifecycle-programme-clocks-v0.1]]; [[academy-persona-source-curriculum-v0.1]]; [[academy-persona-knowledge-source-batch-approval-v1.0|D-570]] approves source-family drafts at working scope only. Existing controlled decisions prevail.

**Fictional setup:** A direct learner buys an AG+FDE bundle at 10:30 UTC on 10 April 2027. Full AG completion is later verified while the certificate is still pending. The learner then deliberately initiates eligible FDE at 12:00 UTC on 1 December 2027.

| Step | Expected result under existing rules | Evidence / boundary |
|---|---|---|
| Purchase | AG year begins at evidenced purchase; bundle purchase alone does not start FDE. | Verified purchase evidence and independent AG clock. |
| Completion | Verified full AG completion satisfies that bundled FDE prerequisite even if the certificate is pending. | Completion and certificate are separate; missing completion evidence remains pending. |
| Deliberate start | Eligible deliberate initiation starts FDE year at 12:00 UTC on 1 December 2027. | Separate start and anniversary; an automatic completion event is not the learner’s deliberate start. |
| Integration | The FDE entitlement check must consume an authoritative completion source. | Do not allow by default while completion integration is missing; DT-19 must integrate the source. |

**Design questions:** exact evidence mapping, time correction, confirmation experience and certificate workflow remain open. **Affected tasks:** DT-06, DT-07, DT-10, DT-13, DT-14, DT-19.

## Boundary

This selected example does not establish full-scope or atomic-clause coverage, approve open decisions, choose technology or authorise data ingestion, development, test execution or release. Actual test fixtures, expected outcomes, ownership and evidence must be separately completed and approved.
