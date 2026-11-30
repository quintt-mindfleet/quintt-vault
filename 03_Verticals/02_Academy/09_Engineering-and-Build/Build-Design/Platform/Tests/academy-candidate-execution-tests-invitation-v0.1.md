---
title: "Academy Candidate Verification — 02 — Invitations, seats and concurrency"
version: "0.1"
status: draft
---

# 02 — Invitations, seats and concurrency: candidate verification pack

> **UNEXECUTED.** These are proposed scenarios, not a runnable suite, test result, security assurance or release evidence. Uses synthetic fixtures only. The prior [[academy-technology-delivery-decision-batch-approval-v1.0|D-564]] approves decision-preparation briefs, not a selected test tool or environment.

**Sources:** [[academy-build-contract-organisation-invitation-v0.1]], [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0]].

| Local case | Fixture / precondition | Action | Expected factual invariant |
|---|---|---|---|
| IN-01 | Verified synthetic organisation, eligible representative and one available seat. | Concurrently issue two distinct valid invitations for the last seat. | At most one reservation succeeds; no oversubscription or duplicated local effects. |
| IN-02 | Invitation with evidenced Academy issue/queue instant T and 168-hour expiry. | Attempt eligible acceptance immediately before expiry, and in a separate fresh fixture at exactly T+168h. | Before expiry may accept subject to other checks; at expiry is invalid. |
| IN-03 | Pending invitation with reserved seat at expiry. | Race eligible acceptance and expire/cancel transitions with controlled ordering. | Only one valid state transition wins; an accepted allocation is not released by a stale expiry worker. |
| IN-04 | Invitation queued at T; simulated email fails or is delayed. | Inspect expiry and permitted new-issue flow. | Original clock remains T+168h; no silent reset or delivery-success claim; new issue requires existing fresh checks. |

## Execution handoff (not authorised yet)

Before an authorised run, map each case to exact requirement/version and implemented task, select fixtures and environments, record actual outcome, code and policy versions, reviewer and evidence location, and include negative direct DB, file, tool, API, service and privileged paths where applicable. A failure is investigated; changes to approved design or sequence use the agreed ADR/change process. No execution, release or completed compliance review is claimed here.
