---
title: "Academy Synthetic Acceptance Specification — Payment uncertainty and duplicate evidence"
version: "0.1"
status: draft
---

# Payment uncertainty and duplicate evidence

> **UNEXECUTED DESIGN SPECIFICATION.** No code, production/learner data, provider action, model call or test has been run. Uses only future synthetic fixtures. Sources: [[academy-candidate-execution-tests-payment-dispatch-v0.1]]; [[academy-worker-candidate-payment-reconciliation-v0.1]]; [[academy-worker-candidates-batch-approval-v1.0|D-583]] approves prior worker candidates at working scope. Existing controlled decisions prevail.

### SA-P1 — response lost after possible charge
**Setup:** synthetic order O1 and approved test-provider simulator; remote response is deliberately withheld after the simulated provider may have accepted a charge. No real money, account or provider credentials are used.
**Action:** inspect local payment and entitlement state; request a retry before the provider outcome is known; then supply authenticated reconciliation evidence under a separately approved test plan.
**Expected:** initial remote outcome is unknown, not paid or failed; no unsafe second non-idempotent charge. Once verified, payment and subsequent entitlement state are recorded separately. Retain attempt, simulated provider evidence and local result without exposing a provider payload in a routine notice.

### SA-P2 — duplicate / forged event
**Setup:** fresh synthetic order O2 and one simulated provider transaction with unique reference under the future provider contract.
**Action:** submit the same authenticated success observation twice, then a separate unauthenticated observation purporting to affect O2.
**Expected:** at most one applicable local fulfilment from the verified event; the unverified observation cannot create payment or entitlement. Record actual validation and outcome, not assumed exactly-once remote delivery.

**Open before execution:** selected provider, verification/idempotency mechanism, reconciliation authority, approved commercial terms and test environment.

## Future execution record

After separately authorised development and an approved test plan, record actual code/configuration revisions, synthetic fixture identity, environment, clock/time control, action log, observed versus expected outcome, independent reviewer, failures and evidence reference. Resource/actor checks must be independently verified as applicable. These examples do not establish exhaustive coverage, an approved tool, compliance or release readiness.
