---
title: "Academy Synthetic Acceptance Specification — Credit thresholds, expiry and race"
version: "0.1"
status: draft
---

# Credit thresholds, expiry and race

> **UNEXECUTED DESIGN SPECIFICATION.** No code, production/learner data, provider action, model call or test has been run. Uses only future synthetic fixtures. Sources: [[academy-walkthrough-weights-credit-v0.1]]; [[academy-transaction-removal-credit-v0.1]]; [[academy-worker-candidates-batch-approval-v1.0|D-583]] approves prior worker candidates at working scope. Existing controlled decisions prevail.

### SA-R1 — exact programme-weighted bands
**Setup:** three separate synthetic AG learners have the approved 23 equal paid units and verified completed counts A=4, B=5, C=12 at authorised formal removal. Original same-programme expiries are known.
**Action:** calculate each outcome using exact unit fractions, not rounded display percentages.
**Expected:** A=4/23 (≤20%) gives full credit; B=5/23 (>20–50%) half; C=12/23 (>50%) none. Eligible standard credit is automatic. Repeat with suspension only: suspension alone creates no removal credit.

### SA-R2 — independently expiring halves
**Setup:** two otherwise eligible same-programme synthetic half credits have original expiries 1 June and 1 August; neither has been consumed.
**Action:** assess the pair while both are valid, then inspect after the earlier half has expired unused; separately coordinate two attempts to consume the same eligible fraction.
**Expected:** halves can combine only while both valid; after the earlier expires unused, the later remains until its own expiry. No fraction is consumed twice. For FQP, the matching FQP and original faculty/assessor/combined pathway restriction applies.

**Open before execution:** expiry-instant ordering, trusted removal cut-off, valuation, pre-start FQP expiry and approved concurrency mechanism; no cash amount or unapproved tie-break is asserted.

## Future execution record

After separately authorised development and an approved test plan, record actual code/configuration revisions, synthetic fixture identity, environment, clock/time control, action log, observed versus expected outcome, independent reviewer, failures and evidence reference. Resource/actor checks must be independently verified as applicable. These examples do not establish exhaustive coverage, an approved tool, compliance or release readiness.
