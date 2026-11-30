---
title: "Academy Build Design — 07 — Assessment, qualification and independent decisions"
version: "0.1"
status: draft
---

# 07 — Assessment, qualification and independent decisions

> **Connected working design — not approved implementation.** Drafted from approved requirements, current controlled amendments and the Founder-approved pre-product mental model. Proposed operations and states are not physical schemas, services or evidence of completed tests. Where specifics are open, do not invent them. No development or release authorised.

**Source anchors:** [[academy-assessment-and-certification-architecture-v1.2]], [[academy-data-design-assessment-qualification-v1.1]], [[academy-contract-design-learning-assessment-v1.1]], [[academy-organisation-programme-entitlement-detailed-specification-v2.5]]. Follow later controlled amendments where they apply; linkages here are scoped inputs, not an atomic completeness audit.

### Boundary and ownership
Assessment owns submissions, review evidence and formal outcomes; qualifications owns credential/qualification status and certificate references. Learning progress and AI coaching are not a formal pass. Human faculty/assessor authority, programme requirements, role qualification and assignment are distinct. FQP pathway access does not itself qualify or assign a faculty member or assessor.

### Candidate workflow
Verify applicable readiness and learner context, accept evidence under an authorised assessment contract, record the exact submitted version and status, disclose the purpose, AI involvement and human review as applicable, and route to the authorised independent human reviewer. For FDE, apply D-526: the human considers the project ZIP and recorded Professional Review together; an actual relevant run/test is required, no mandatory live demo or automatic averaging. Status and correction must be traceable. A certificate may be issued after verified full AG completion, so a pending certificate alone is not a reason to deny an otherwise eligible FDE gate.

### Data and safety
Separate private learning conversations from formal evidence and sponsor reporting. Do not let a persona, sponsor or faculty role read protected evidence merely because it participates in a journey. File upload, object retrieval and assessment tools each require independent checks. If evidence or reviewer availability is unclear, report the actual status and route to a human determination; do not invent a review deadline or automatically mark an outcome.

### Candidate verification and open decisions
Test versioned resubmission, independent reviewer separation, actual-run evidence, access denial to answer keys, certificate pending after full completion, correction and scope isolation. Unexecuted. Open: detailed submission contract, evidence formats, retention, reviewer workflow, readiness calculation and response timing.

**Build and handoff:** Define concrete interfaces, ownership, safe failure modes, schema, package versions, test cases and sequence in the coordinated Tech PMO after design decisions. Interfaces between modules cannot bypass independent authorisation. Infrastructure requirements follow the approved design.
