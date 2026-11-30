---
title: "Academy Candidate Verification — 03 — Payment, messages and external uncertainty"
version: "0.1"
status: draft
---

# 03 — Payment, messages and external uncertainty: candidate verification pack

> **UNEXECUTED.** These are proposed scenarios, not a runnable suite, test result, security assurance or release evidence. Uses synthetic fixtures only. The prior [[academy-technology-delivery-decision-batch-approval-v1.0|D-564]] approves decision-preparation briefs, not a selected test tool or environment.

**Sources:** [[academy-build-contract-payment-dispatch-v0.1]], [[academy-communications-business-event-review-bulk-v1.0]].

| Local case | Fixture / precondition | Action | Expected factual invariant |
|---|---|---|---|
| PM-01 | Synthetic purchase and unverified provider callback. | Submit forged or contradictory success evidence. | No verified payment or paid access from untrusted evidence; pending/review as appropriate. |
| PM-02 | Verified payment event linked to an order. | Replay event and the same local request with an idempotency key. | Do not duplicate financial or entitlement effects; retain appropriate attempt evidence. |
| PM-03 | Test double reports charge may have succeeded but response times out. | Ask for reconciliation, then request access while provider outcome remains unknown. | Outcome remains uncertain until verified; no second payment requested solely due to activation delay. |
| PM-04 | Approved business event and permitted recipient; delivery test double times out. | Attempt dispatch then reconcile outcome before retrying. | Intent is not delivery; do not claim sent/delivered without evidence; recheck recipient and avoid unsafe repeat. |

## Execution handoff (not authorised yet)

Before an authorised run, map each case to exact requirement/version and implemented task, select fixtures and environments, record actual outcome, code and policy versions, reviewer and evidence location, and include negative direct DB, file, tool, API, service and privileged paths where applicable. A failure is investigated; changes to approved design or sequence use the agreed ADR/change process. No execution, release or completed compliance review is claimed here.
