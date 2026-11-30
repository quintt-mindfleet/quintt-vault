---
title: "Academy Candidate Verification — 06 — Persona orchestration and Founder review"
version: "0.1"
status: draft
---

# 06 — Persona orchestration and Founder review: candidate verification pack

> **UNEXECUTED.** These are proposed scenarios, not a runnable suite, test result, security assurance or release evidence. Uses synthetic fixtures only. The prior [[academy-technology-delivery-decision-batch-approval-v1.0|D-564]] approves decision-preparation briefs, not a selected test tool or environment.

**Sources:** [[academy-build-contract-persona-handoff-v0.1]], [[academy-persona-denial-review-lifecycle-v1.0]].

| Local case | Fixture / precondition | Action | Expected factual invariant |
|---|---|---|---|
| PA-01 | Human and persona have scoped task for organisation A; recipient tool exists. | Try to hand off unrelated organisation B resource using a prompt instruction. | Each recipient/tool independently checks authority; prompt cannot grant B access. |
| PA-02 | An actual denied persona request and two related denied retries. | Record events, group for review where permitted, and inspect status. | All individual denial events retained; request remains denied and routes via Nex to Founder. |
| PA-03 | Pending denied persona request; separate Super Admin who is not Founder. | Try to approve reserved Founder denial decision, then revoke required consent before authorised execution. | Other admin does not inherit Founder power; even Founder decision does not waive consent, and execution rechecks. |
| PA-04 | Permitted persona action with external tool that may have succeeded before timeout. | Inspect result and retry/reconcile. | Persona reports uncertain rather than claiming success; non-idempotent action is not blindly repeated. |

## Execution handoff (not authorised yet)

Before an authorised run, map each case to exact requirement/version and implemented task, select fixtures and environments, record actual outcome, code and policy versions, reviewer and evidence location, and include negative direct DB, file, tool, API, service and privileged paths where applicable. A failure is investigated; changes to approved design or sequence use the agreed ADR/change process. No execution, release or completed compliance review is claimed here.
