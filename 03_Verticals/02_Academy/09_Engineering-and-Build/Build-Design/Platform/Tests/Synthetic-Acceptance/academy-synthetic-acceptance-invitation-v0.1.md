---
title: "Academy Synthetic Acceptance Specification — Invitation boundary and final-seat race"
version: "0.1"
status: draft
---

# Invitation boundary and final-seat race

> **UNEXECUTED DESIGN SPECIFICATION.** No code, production/learner data, provider action, model call or test has been run. Uses only future synthetic fixtures. Sources: [[academy-candidate-execution-tests-invitation-v0.1]]; [[academy-worker-candidate-invitation-expiry-v0.1]]; [[academy-worker-candidates-batch-approval-v1.0|D-583]] approves prior worker candidates at working scope. Existing controlled decisions prevail.

### SA-I1 — expiry boundary
**Setup:** synthetic verified organisation O1, authorised representative, eligible learner and available seat; an issued invitation has Academy issue/queue event T = 1 March 2027 09:00 UTC. All other applicable checks pass. Use two independent fresh fixtures to avoid an earlier acceptance changing the second case.
**Action:** attempt acceptance in fixture A at 8 March 2027 08:59 UTC and in fixture B at 09:00 UTC. The provider email delivery time is deliberately later than T.
**Expected:** A may succeed if all checks still pass; B must be expired at T+168 elapsed hours. Successful sponsored prepaid AG acceptance anchors that learner’s AG year. Delivery timing does not reset the original clock. Capture source/time, actual acceptance and separate delivery evidence.

### SA-I2 — one remaining seat
**Setup:** synthetic O1 has exactly one eligible unreserved seat; two independently eligible issuance requests target different learners. No external delivery is assumed.
**Action:** coordinate both requests so they contend on the same capacity before either commits; repeat with reversed scheduling after resetting fixtures.
**Expected:** at most one reservation succeeds; no duplicate seat allocation or fabricated delivery. If a request does not complete, its factual outcome must not be presented as issued. Preserve transaction outcomes and identifiers without asserting a specific locking algorithm.

**Open before execution:** trusted-time source, concurrency/locking method, exact event evidence, approved environment and expected error representation.

## Future execution record

After separately authorised development and an approved test plan, record actual code/configuration revisions, synthetic fixture identity, environment, clock/time control, action log, observed versus expected outcome, independent reviewer, failures and evidence reference. Resource/actor checks must be independently verified as applicable. These examples do not establish exhaustive coverage, an approved tool, compliance or release readiness.
