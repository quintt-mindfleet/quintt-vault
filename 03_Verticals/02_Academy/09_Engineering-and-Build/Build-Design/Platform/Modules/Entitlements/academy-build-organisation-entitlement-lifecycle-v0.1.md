---
title: "Academy Build Design — 05 — Organisations, invitations, entitlement and credit"
version: "0.1"
status: draft
---

# 05 — Organisations, invitations, entitlement and credit

> **Connected working design — not approved implementation.** Drafted from approved requirements, current controlled amendments and the Founder-approved pre-product mental model. Proposed operations and states are not physical schemas, services or evidence of completed tests. Where specifics are open, do not invent them. No development or release authorised.

**Source anchors:** [[academy-organisation-programme-entitlement-detailed-specification-v2.5]], [[academy-organisation-seat-invitation-lifecycle-v1.5]], [[academy-founder-clock-credit-and-exception-decisions-v1.0]], [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0]]. Follow later controlled amendments where they apply; linkages here are scoped inputs, not an atomic completeness audit.

### Boundary and ownership
Organisations own membership, verification, scoped administration, invitation and seat allocation; entitlements own programme-specific access, start/expiry and removal credit. Payment supplies independently verified evidence, not authority to invite or access. Require verified organisation and representative, appropriate payment approval, available seat and selected entitlement before invitation. Owner/admin or specifically delegated coordinator acts within scope; invitation acceptance creates or uses a separate sponsored account without transferring personal history.

### Lifecycle and invariants
Invitation expiry is exactly 168 elapsed hours after Academy issue/queue; it is invalid at or after expiry. Delivery delay/failure does not silently reset it; a newly issued invitation after expiry needs fresh checks. Direct AG including a bundle starts at evidenced purchase; sponsored AG at learner invitation acceptance; bundled FDE at deliberate eligible learner start. Eligible paid FQP starts on deliberate eligible FQP start. Annual expiry is same date/time next year, 29 February → 28 February in a non-leap year. Unverified purchase time remains pending/review; do not request another payment merely for activation delay.

### Removal and credit
Formal removal, not suspension, automatically determines eligible programme-specific credit: ≤20% paid weighted progress full; >20–50% half; >50% none, using approved exact-fraction weights and applicable source version. Unused credit expires at removed learner's original programme expiry; halves retain individual expiries and combine only while both valid. For eligible paid sponsored FQP use approved actual pathway weights; FQP halves also require the same FQP and role pathway. Access extension is exceptional and requires Founder or Platform Super Admin; normal credit is not approval-gated. Before programme start, FQP expiry evidence and special cases need further design; do not invent an expiry.

### Candidate verification and open decisions
Test 168h boundary, fresh invitation, payment uncertainty, separate clocks and FQP eligibility, exact 20/50% thresholds, half expiries, cross-pathway denial, suspension and credit/expiry race. Unexecuted. Open: trustworthy clock evidence, timezone display, pre-start removal expiry, credit consumption race/valuation, applicable FQP commercial offer and version mapping.

**Build and handoff:** Define concrete interfaces, ownership, safe failure modes, schema, package versions, test cases and sequence in the coordinated Tech PMO after design decisions. Interfaces between modules cannot bypass independent authorisation. Infrastructure requirements follow the approved design.
