---
title: "Academy Candidate Verification — 04 — Clocks, progress bands and credit"
version: "0.1"
status: draft
---

# 04 — Clocks, progress bands and credit: candidate verification pack

> **UNEXECUTED.** These are proposed scenarios, not a runnable suite, test result, security assurance or release evidence. Uses synthetic fixtures only. The prior [[academy-technology-delivery-decision-batch-approval-v1.0|D-564]] approves decision-preparation briefs, not a selected test tool or environment.

**Sources:** [[academy-build-contract-programme-clock-v0.1]], [[academy-build-contract-removal-credit-v0.1]], [[academy-four-programme-credit-weight-proposals-v1.2]].

| Local case | Fixture / precondition | Action | Expected factual invariant |
|---|---|---|---|
| EC-01 | One synthetic direct AG bundle and one sponsored bundle with evidenced events. | Record purchase, acceptance, free FDE preview and eligible deliberate FDE start. | Direct AG anchors to evidenced purchase; sponsored AG to acceptance; preview never starts FDE, eligible deliberate start does. |
| EC-02 | Approved weight version and synthetic paid-unit snapshots exactly 20% and 50%. | Formally remove eligible programme in independent fixtures. | At 20% full and at 50% half, using exact fractions; suspension alone produces no credit. |
| EC-03 | Two eligible same-programme half credits with different originating expiries. | Combine while both valid; in a fresh fixture let the earlier expire unused. | Combination only while both valid; later half remains half until its own expiry; FQP halves also require same role pathway. |
| EC-04 | FQP sponsored entitlement removed before any start/expiry is established. | Attempt to derive an original expiry or apply a credit using a guessed expiry. | Do not invent expiry or silently implement an unresolved policy; record dependency for human decision. |

## Execution handoff (not authorised yet)

Before an authorised run, map each case to exact requirement/version and implemented task, select fixtures and environments, record actual outcome, code and policy versions, reviewer and evidence location, and include negative direct DB, file, tool, API, service and privileged paths where applicable. A failure is investigated; changes to approved design or sequence use the agreed ADR/change process. No execution, release or completed compliance review is claimed here.
