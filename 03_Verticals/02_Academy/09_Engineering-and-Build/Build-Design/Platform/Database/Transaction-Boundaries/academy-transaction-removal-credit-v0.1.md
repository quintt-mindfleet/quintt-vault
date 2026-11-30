---
title: "Academy Logical Transaction Boundary — Removal calculation and credit redemption"
version: "0.1"
status: draft
---

# Removal calculation and credit redemption

**Scope:** selected logical design for DT-05, DT-10, DT-11; sources [[academy-walkthrough-weights-credit-v0.1]]; [[academy-build-data-credit-fractions-integrity-v0.1]] and [[academy-cross-domain-walkthrough-batch-approval-v1.0|D-571]]. Controlled requirements prevail. This is not a physical schema, approved isolation strategy or executable instruction.

**Operation and authority:** a permitted representative formally removes a learner; calculation uses authoritative applicable programme version, completed units and removal evidence. Suspension is a different action and does not generate credit.

**Logical invariant:** approved equal-unit weights and exact ratios determine ≤20% full, >20–50% half, >50% none; standard eligible credit is automatic. Each originating credit keeps its original same-programme expiry; FQP remains restricted to the same FQP and original role pathway. Two eligible halves combine only while both are valid, and the later half survives earlier unused expiry.

**Proposed local commit boundary:** subject to approved source and authority, snapshot or reliably reference the relevant progress/version, record formal removal and its calculated eligible credit/result and attributable evidence together. A separate redemption must atomically validate and consume only the selected eligible unspent fractions under the eventually approved concurrency design. Source progress and entitlement contracts must define what is authoritative at the cut-off.

**Race/recovery:** removal competing with progress or two redemptions of the same fraction must produce one coherent evidenced outcome, not duplicate credit. Duplicate removal requests must not reissue credit. If expiry, valuation or pre-start FQP rules are undefined, hold the affected case rather than invent a result. Corrections retain history and require appropriate authority.

**Candidate checks / open:** exact threshold boundaries, source change concurrent with removal, independent half expiries, duplicate request, simultaneous redemption and expiry edge. Define valuation, ordering, time semantics and correction rules; all unexecuted.

## Common design boundary

No cross-repository, provider or file system effect is presumed atomic with PostgreSQL. Exact ownership, approved authority, schema, isolation/ordering, recovery, test criteria and ADR decisions must be finalised in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]]. Candidate checks have not run. No development, services or release is authorised.
