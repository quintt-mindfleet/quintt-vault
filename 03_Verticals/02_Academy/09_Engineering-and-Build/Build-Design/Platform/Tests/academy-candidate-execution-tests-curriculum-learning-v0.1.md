---
title: "Academy Candidate Verification — 05 — Curriculum, learning and protected retrieval"
version: "0.1"
status: draft
---

# 05 — Curriculum, learning and protected retrieval: candidate verification pack

> **UNEXECUTED.** These are proposed scenarios, not a runnable suite, test result, security assurance or release evidence. Uses synthetic fixtures only. The prior [[academy-technology-delivery-decision-batch-approval-v1.0|D-564]] approves decision-preparation briefs, not a selected test tool or environment.

**Sources:** [[academy-build-contract-content-learning-v0.1]], [[academy-corpus-and-persona-knowledge-boundary-v1.1]].

| Local case | Fixture / precondition | Action | Expected factual invariant |
|---|---|---|---|
| CL-01 | Published eligible lesson version, independent draft and withdrawn version. | Request each through permitted learner context. | Only the applicable authorised published version is returned; draft/withdrawn content does not leak as current. |
| CL-02 | Verified learner on free first-two AG/FDE lessons. | Request written/prepared audio and separately request AI teaching access. | Permitted free text/audio follow rules; first two free lessons do not grant teaching Tutor. |
| CL-03 | Same human has distinct personal and sponsored accounts. | Complete free activity personally then request sponsored progress. | No cross-account history transfer; carry eligible progress only within same account/version. |
| CL-04 | Synthetic protected source with stale/withdrawn search representation and object reference. | Attempt persona retrieval and direct object fetch without independent entitlement. | Neither index hit nor object reference grants permission; no protected source leakage. |

## Execution handoff (not authorised yet)

Before an authorised run, map each case to exact requirement/version and implemented task, select fixtures and environments, record actual outcome, code and policy versions, reviewer and evidence location, and include negative direct DB, file, tool, API, service and privileged paths where applicable. A failure is investigated; changes to approved design or sequence use the agreed ADR/change process. No execution, release or completed compliance review is claimed here.
