---
title: "Academy Logical Transaction Boundary — Programme clock start and source evidence"
version: "0.1"
status: draft
---

# Programme clock start and source evidence

**Scope:** selected logical design for DT-07, DT-10, DT-19; sources [[academy-walkthrough-bundle-completion-v0.1]]; [[academy-build-data-programme-clocks-integrity-v0.1]] and [[academy-cross-domain-walkthrough-batch-approval-v1.0|D-571]]. Controlled requirements prevail. This is not a physical schema, approved isolation strategy or executable instruction.

**Operation and authority:** record a start only from the applicable verified anchor: direct AG purchase, sponsored prepaid AG acceptance, deliberate eligible bundled FDE initiation, or deliberate eligible paid FQP initiation. Eligibility and the actor’s authority must be confirmed for the route.

**Logical invariant:** programme clocks are independent, have attributable source/time and do not silently restart on duplicate requests. Bundle FDE requires verified full AG completion; a pending certificate alone is not evidence of non-completion. Paid FQP requires eligibility before deliberate initiation. Complimentary FQP timing remains open.

**Proposed local commit boundary:** for a deliberate start, validate current relevant eligibility and persist the unique start fact, source references, applicable programme and actor evidence with the local audit/event intent. Earlier payment and completion events may belong to other domains; use agreed versioned contracts and validated source evidence rather than pretending the domains or external providers share one atomic commit.

**Race/recovery:** concurrent starts must converge on the same valid clock rather than create a new date. If the completion source is unavailable or disputed, leave FDE initiation pending/blocked rather than allow by default. Correct a wrongly sourced time using the later-approved controlled correction process, retaining history; never silently overwrite evidence.

**Candidate checks / open:** duplicate initiation, conflicting completion evidence, Feb 29 anniversary, purchase-event verification and delayed source correction; clarify trusted time, source contract and affected-entitlement correction. All unexecuted.

## Common design boundary

No cross-repository, provider or file system effect is presumed atomic with PostgreSQL. Exact ownership, approved authority, schema, isolation/ordering, recovery, test criteria and ADR decisions must be finalised in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]]. Candidate checks have not run. No development, services or release is authorised.
