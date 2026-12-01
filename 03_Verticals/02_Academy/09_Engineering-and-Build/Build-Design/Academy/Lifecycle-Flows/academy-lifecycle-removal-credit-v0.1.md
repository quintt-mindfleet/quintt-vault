---
title: "Academy Lifecycle Flow — Formal removal and credit lifecycle"
version: "0.1"
status: draft
---

# Formal removal and credit lifecycle

> **Decision update:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-api-platform-repository-decision-v1.0|D-606]] supersede any earlier open statements below only within their stated scopes. Other unresolved cases and implementation details remain open.

**Working design, not an executable specification.** Sources: [[academy-decision-readiness-clocks-credit-v0.1]]; [[academy-candidate-execution-tests-entitlement-credit-v0.1]]; [[academy-decision-readiness-batch-approval-v1.0|D-567]] approves decision preparation only. Existing controlled decisions take precedence.

| Step | Intended transition and evidence | Exception, hold or boundary |
|---|---|---|
| 1. Identify action | Distinguish formal learner removal from suspension and capture authorised request and scope. | Suspension is not removal and does not by itself produce a credit. |
| 2. Establish progress | Read the approved applicable programme unit weights and the recorded progress state at removal. | If source/version or removal event is disputed, do not invent a value; use the later approved review process. |
| 3. Apply bands | At ≤20% completion use full credit; >20–50% half; >50% none. Standard eligible credit is automatic. | Use exact weight-based threshold comparison; do not add discretionary approval to standard eligible credit. |
| 4. Preserve restriction | Credit expires at the removed learner’s original same-programme expiry; FQP credit is restricted to same FQP and original role pathway. | Pre-start FQP expiry/valuation and related unresolved cases must be decided; do not create an invented expiry. |
| 5. Combine or consume | Two eligible same-programme halves combine only while both are valid; each retains its own originating expiry. | If the earlier half expires unused the later half survives; concurrent consumption and valuation need an approved transaction design. |

## Experience implication

Present suspended versus removed status and credit validity distinctly; no design here selects a refund or credit valuation.

## Open design and validation

Link final authority, evidence and exception decisions to the canonical task register before implementation. These flows are selected paths, not proof of exhaustive scope; candidate tests remain unexecuted. Physical schema, technology and operational procedures remain open. No development or release is authorised.
