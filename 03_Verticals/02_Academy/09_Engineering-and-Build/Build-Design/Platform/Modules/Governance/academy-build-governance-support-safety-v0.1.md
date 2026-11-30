---
title: "Academy Build Design — 08 — Governance, support, trace and recovery"
version: "0.1"
status: draft
---

# 08 — Governance, support, trace and recovery

> **Connected working design — not approved implementation.** Drafted from approved requirements, current controlled amendments and the Founder-approved pre-product mental model. Proposed operations and states are not physical schemas, services or evidence of completed tests. Where specifics are open, do not invent them. No development or release authorised.

**Source anchors:** [[academy-support-governance-trace-safety-detailed-specification-v2.1]], [[academy-persona-pause-restart-safety-lifecycle-v1.0]], [[academy-persona-denial-review-lifecycle-v1.0]], [[academy-pre-product-experience-and-quint-oversight-decision-v1.0]]. Follow later controlled amendments where they apply; linkages here are scoped inputs, not an atomic completeness audit.

### Boundary and ownership
Governance owns policy/change and authorised oversight processes; support owns scoped support cases and human handoffs. A trace is an independently protected event/evidence record, not blanket storage of conversations. QUINT is the named governed technology and Founder-controlled oversight direction; Nex is a bounded persona, not the Founder. Treat administrators, human reviewers and personas as distinct actors.

### Candidate operational flows
Record appropriate actor, resource, purpose, policy decision and outcome with correlation and minimisation. Ordinary roles cannot alter or delete audit history; authorised traceable correction and separate lawful disposal remain possible. For sensitive support, learner approval is default subject to existing limited exceptions; a human support exception does not automatically authorise AI access. Support and communications explain known state, uncertainty and a safe next action without promising an undecided response time.

### Pause and denial safeguards
Actual denied persona requests go to Nex for Founder request-specific review and remain denied pending it. Independent controls and privacy restrictions still apply; recheck at execution. The Founder can pause a capability/persona/all personas; specifically authorised people may be permitted to pause; restart requires Founder approval. Define behaviour for stoppable versus completed/unstoppable work; do not claim a live switch exists. Separate safety containment, evidence and human follow-up.

### Candidate verification and open decisions
Test scoped support approval, logging failure, unauthorised audit modification, paused in-flight actions, restart without Founder approval, denial review and privacy boundaries. Unexecuted. Open: access/evidence retention, operational severity, actual queue/incident handling, recovery and who may receive which notices.

**Build and handoff:** Define concrete interfaces, ownership, safe failure modes, schema, package versions, test cases and sequence in the coordinated Tech PMO after design decisions. Interfaces between modules cannot bypass independent authorisation. Infrastructure requirements follow the approved design.
