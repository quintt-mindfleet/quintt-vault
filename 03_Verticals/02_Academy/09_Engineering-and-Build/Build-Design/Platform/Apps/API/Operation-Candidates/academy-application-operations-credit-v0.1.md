---
title: "Academy Application Operation Candidates — Progress, removal and credit operations"
version: "0.1"
status: draft
---

# Progress, removal and credit operations

> **Later decision update:** [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] selects the India-time anniversary and leap-day mapping for the specified D-604 credit; earlier statements below that its calendar is undecided are historical. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected redemption until the D-605 committed-effect boundary is enforceable. Trusted removal-time evidence, precision, unknown outcomes and other stated gates remain open. This update does not approve the surrounding draft or execute tests.

> **Decision update:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-api-platform-repository-decision-v1.0|D-606]] supersede any earlier open statements below only within their stated scopes. Other unresolved cases and implementation details remain open.

**Logical owner(s):** Learning / Organisations / Entitlements. Sources: [[academy-logical-record-progress-credit-v0.1]]; [[academy-transaction-removal-credit-v0.1]]; [[academy-logical-record-models-batch-approval-v1.0|D-581]] approves record models at working scope. Controlled source decisions and prior contract packs prevail.

| Candidate operation | Request facts (not a wire schema) | Trusted owner checks | Factual outcome / evidence | Important boundary |
|---|---|---|---|---|
| Get weighted progress basis | Authorised actor, learner/programme and relevant event/cut-off context. | Authoritative completed units and approved applicable programme/version weights. | Return a scoped attributable progress basis or unresolved evidence state. | Progress is not a formal assessment result; precise cutoff and correction ordering remain open. |
| Formally remove learner | Authorised organisation actor and learner/programme; requested action is formal removal, not suspension. | Current authority, relationship, progress/version and original programme expiry where applicable. | Record removal and automatic eligible full/half/no credit using approved exact bands when facts/rules are established. | ≤20% full, >20–50% half, >50% none; suspension alone creates no credit. |
| Inspect usable credit | Authorised organisation, requested programme/pathway and current relevant time. | Originating credit fractions, individual expiries, consumption status and permission. | Return only applicable permitted credit status and known restrictions. | Each fraction retains original same-programme expiry; FQP remains same FQP and original faculty/assessor/combined pathway. |
| Consume eligible credit | Authorised application of specific eligible credit fraction(s) to matching programme/pathway. | Recheck both fractions valid if combining and guard concurrent consumption in the approved transaction design. | Record attributable consumption or a safe conflict/pending outcome; later valid half survives earlier unused expiry. | D-604 sets the specified paid sponsored pre-start exception, while its precise calendar calculation and other cases remain open. D-605 requires each credit valid strictly before expiry at committed redemption; reservation, concurrency mechanism and valuation remain open. |

**Design boundary:** This is a logical application operation catalogue, not approved endpoint paths, HTTP verbs, field types, database schema or an access grant. Actor, resource, purpose and current policy must be independently enforced. Exact protocol, errors, operation ownership, idempotency, retention and evidence are open. Examples are unexecuted; no development, real data access or release is authorised.
