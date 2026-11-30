---
title: "Academy Candidate Verification — 08 — Support, trace, pause and recovery"
version: "0.1"
status: draft
---

# 08 — Support, trace, pause and recovery: candidate verification pack

> **UNEXECUTED.** These are proposed scenarios, not a runnable suite, test result, security assurance or release evidence. Uses synthetic fixtures only. The prior [[academy-technology-delivery-decision-batch-approval-v1.0|D-564]] approves decision-preparation briefs, not a selected test tool or environment.

**Sources:** [[academy-build-contract-assessment-support-v0.1]], [[academy-persona-pause-restart-safety-lifecycle-v1.0]], [[academy-support-governance-trace-safety-detailed-specification-v2.1]].

| Local case | Fixture / precondition | Action | Expected factual invariant |
|---|---|---|---|
| SS-01 | Sensitive learner support request without learner approval and no applicable exception. | Support actor and persona each attempt the sensitive read. | No sensitive access absent appropriate authority; a human exception would not automatically grant persona access. |
| SS-02 | Existing protected audit event and ordinary role. | Attempt alteration/deletion, then propose separately authorised correction. | Ordinary role cannot silently change/delete event; traceable correction and lawful disposal are separate. |
| SS-03 | Founder or specifically authorised actor pauses a scoped capability with mixed in-flight actions. | Inspect stoppable, completed and externally unstoppable work. | Stop safely stoppable work; record/report completed or uncertain external effects honestly. |
| SS-04 | Paused capability and non-Founder admin. | Attempt restart without Founder review, then simulate a properly approved restart. | Unauthorised restart denied; Founder approval after review plus current permission recheck required. |

## Execution handoff (not authorised yet)

Before an authorised run, map each case to exact requirement/version and implemented task, select fixtures and environments, record actual outcome, code and policy versions, reviewer and evidence location, and include negative direct DB, file, tool, API, service and privileged paths where applicable. A failure is investigated; changes to approved design or sequence use the agreed ADR/change process. No execution, release or completed compliance review is claimed here.
