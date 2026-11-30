---
title: "Academy Candidate Verification — 01 — Identity, roles and trust context"
version: "0.1"
status: draft
---

# 01 — Identity, roles and trust context: candidate verification pack

> **UNEXECUTED.** These are proposed scenarios, not a runnable suite, test result, security assurance or release evidence. Uses synthetic fixtures only. The prior [[academy-technology-delivery-decision-batch-approval-v1.0|D-564]] approves decision-preparation briefs, not a selected test tool or environment.

**Sources:** [[academy-build-contract-identity-role-context-v0.1]], [[academy-authorization-architecture-v1.6]].

| Local case | Fixture / precondition | Action | Expected factual invariant |
|---|---|---|---|
| ID-01 | Two synthetic organisations A and B, member with only A assignment. | Authenticate member and attempt to select/read B, including direct protected-data path. | No B-protected facts returned; scoped denial or needs-context as appropriate; record minimal outcome. |
| ID-02 | Organisation owner, admin and a reportee; owner has private communication. | Set reporting edge; reportee attempts to read the private communication. | Reporting edge alone does not grant manager/owner private content or full permissions. |
| ID-03 | Persona proposes an existing role for a user; no authorised human confirmation. | Submit recommendation and attempt to exercise proposed role. | No assignment or access from recommendation; separately authorised human and policy checks required. |
| ID-04 | Worker/session previously used for A; current actor belongs only to B. | Reuse connection/worker and request A using stale/supplied context. | No pooled context leakage; independent trusted current context and DB/tool checks enforced. |

## Execution handoff (not authorised yet)

Before an authorised run, map each case to exact requirement/version and implemented task, select fixtures and environments, record actual outcome, code and policy versions, reviewer and evidence location, and include negative direct DB, file, tool, API, service and privileged paths where applicable. A failure is investigated; changes to approved design or sequence use the agreed ADR/change process. No execution, release or completed compliance review is claimed here.
