---
title: "Academy Lifecycle Flow — Account context and scoped authority"
version: "0.1"
status: draft
---

# Account context and scoped authority

**Working design, not an executable specification.** Sources: [[academy-decision-readiness-identity-authority-v0.1]]; [[academy-candidate-execution-tests-identity-context-v0.1]]; [[academy-decision-readiness-batch-approval-v1.0|D-567]] approves decision preparation only. Existing controlled decisions take precedence.

| Step | Intended transition and evidence | Exception, hold or boundary |
|---|---|---|
| 1. Establish identity | Person authenticates; trusted identity/session verified by the later-selected mechanism. | Unverified, expired or unavailable proof: stop protected action; do not infer identity. |
| 2. Select working context | Resolve applicable personal or organisation relationship and scope from trusted records. | Missing or ambiguous membership: request context or refer for review; no cross-organisation default. |
| 3. Evaluate authority | Evaluate current identity, approved template/policy, relationship, scope and required skills for the specific operation. | A reporting relationship does not inherit private communications or all manager privileges; denial stays denial. |
| 4. Perform and record | Authorised operation records actor, scope, policy/version and outcome under approved retention rules. | Check again at delayed worker/tool execution; revocation or policy unavailability prevents protected effect. |
| 5. Correct or recover | Authorised human follows the eventual recovery/correction procedure without silently granting authority. | Role recommendation by a persona requires authorised human confirmation; detailed recovery and delegation are open. |

## Experience implication

Context choice and explanations should be intelligible and accessible, but screen layout and onboarding fields are Founder-led and not decided.

## Open design and validation

Link final authority, evidence and exception decisions to the canonical task register before implementation. These flows are selected paths, not proof of exhaustive scope; candidate tests remain unexecuted. Physical schema, technology and operational procedures remain open. No development or release is authorised.
