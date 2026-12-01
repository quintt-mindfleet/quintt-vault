---
title: "Academy Synthetic Acceptance Specification — Independent programme clocks and leap anniversary"
version: "0.1"
status: draft
---

# Independent programme clocks and leap anniversary

> **UNEXECUTED DESIGN SPECIFICATION.** No code, production/learner data, provider action, model call or test has been run. Uses only future synthetic fixtures. Sources: [[academy-candidate-execution-tests-entitlement-credit-v0.1]]; [[academy-walkthrough-fqp-leap-v0.1]]; [[academy-worker-candidates-batch-approval-v1.0|D-583]] approves prior worker candidates at working scope. Existing controlled decisions prevail.

### SA-C1 — bundle completion and deliberate FDE start
**Setup:** synthetic direct AG+FDE bundle purchase verified at 10 April 2027 10:30 UTC; AG full completion later verified while certificate remains pending. A separate eligible FDE initiation occurs 1 December 2027 12:00 UTC.
**Action:** inspect both programme clocks immediately after purchase, after completion, then after deliberate FDE initiation.
**Expected:** direct AG starts at purchase. FDE does not start at purchase or automatically at AG completion; verified completion with certificate pending satisfies that prerequisite, and deliberate eligible initiation anchors FDE on 1 December 12:00 UTC. Missing authoritative completion source must not produce default permission.

### SA-C2 — paid FQP leap-day start
**Setup:** a separate synthetic direct paid FQP learner has verified payment and applicable eligibility before deliberate initiation at 29 February 2028 14:15 UTC.
**Action:** record initiation and calculate the one-year anniversary; replay the same initiation event.
**Expected:** paid FQP starts at the deliberate eligible event; anniversary is 28 February 2029 14:15 UTC. A duplicate event does not restart the clock. Complimentary FQP timing is not assumed.

**Open before execution:** actual start evidence, clock correction and trusted-time mechanism; source-specific eligibility and appropriate synthetic fixtures.

## Future execution record

After separately authorised development and an approved test plan, record actual code/configuration revisions, synthetic fixture identity, environment, clock/time control, action log, observed versus expected outcome, independent reviewer, failures and evidence reference. Resource/actor checks must be independently verified as applicable. These examples do not establish exhaustive coverage, an approved tool, compliance or release readiness.
