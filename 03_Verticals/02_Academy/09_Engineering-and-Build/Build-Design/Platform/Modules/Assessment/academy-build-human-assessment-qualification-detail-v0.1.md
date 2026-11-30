---
title: "Academy Detailed Build Design — 7. Assessment evidence and qualification operations"
version: "0.1"
status: draft
---

# 7. Assessment evidence and qualification operations

> **Working detailed design, not implementation authority.** Source requirements and controlled decisions take precedence. Candidate records, operations and checks are not final physical schema, approved technical protocols or executed tests; genuine open choices remain open.

**Source inputs:** [[academy-data-design-assessment-qualification-v1.1]], [[academy-contract-design-learning-assessment-v1.1]], [[academy-user-experience-and-journeys-v0.5]].

### Data and human boundaries
Separate candidate facts for submission version, evidence references, programme/version, learner account, authorised review assignment, actual human decision, completion status and certificate/qualification. A persona's feedback and a progress indicator are not a formal pass. Faculty/assessor eligibility, FQP qualification and authorised assignment are separate facts.

| Operation | Preconditions | Outcome |
|---|---|---|
| Determine readiness | Current learner, programme/version and applicable requirements | Factual outstanding/completed requirements; not a pass. |
| Submit evidence | Authorised learner, eligible assessment, independently protected files | Record immutable version reference and receipt; permitted corrections/revisions follow existing process. |
| Allocate review | Authorised assignment, correct human reviewer and separation requirements | Record assignment and evidence access scope; no implicit access to private chats or unrelated learner records. |
| Human review and outcome | Assigned authorised independent human, applicable programme standard, actual evidence | Record human decision and trace. For FDE consider project ZIP and recorded Professional Review together and evidence a relevant actual run/test; no automatic average or mandatory live demo. |
| Recognise completion / certificate | Verified programme formal requirements; certificate issuance may be later | Separate completion and credential states; no certificate implied by study completion alone. |

### Failure and tests
If review evidence, deadline or human determination is unavailable, report what is known and route for a human determination; do not invent timing or pass. Test unauthorised answer access, evidence version race, incorrect assessor, missing actual test, correction trace and certificate pending after verified full AG completion. Unexecuted. Precise assessment state fields, evidence retention, reviewer capacity and UI remain open.

## Delivery handoff

Complete operation-to-record, policy, error, test and authorised human trace in the Tech PMO; resolve open choices before the affected approved build step. Apply change control to an approved decision or sequence. No code, environment, test, production data or release is authorised here.
