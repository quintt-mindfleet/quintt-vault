---
title: "Academy Data Design — 07 — Persona task, denial and oversight evidence"
version: "0.1"
status: draft
---

# 07 — Persona task, denial and oversight evidence: record and integrity design

> **Working logical design, not DDL or implementation approval.** Builds on [[academy-cross-domain-contract-packs-approval-v1.0|D-562]] and authoritative sources. Record names/fields are candidate concepts; R means required for the stated record or state, C means conditional—not a database nullability decision. No tests have been executed.

**Source inputs:** [[academy-data-design-persona-safety-v1.1]], [[academy-build-contract-persona-handoff-v0.1]], [[academy-persona-denial-review-lifecycle-v1.0]].

| Candidate record | Minimum logical facts | Scope and integrity |
|---|---|---|
| Persona task | task_ref R; requesting_actor R; persona_ref R; purpose R; resource_scope R; result_state R | Persona, human, service and model are distinct. Task is scoped; its existence does not grant tool, data, file or action access. |
| Recipient and tool handoff | task_ref R; recipient_ref R; permitted_purpose R; permission_evidence_ref C; result_ref C | Independently check each recipient and boundary; minimise context. A lead/specialist is a responsibility, not necessarily a service or model. |
| Actual denied persona event | denial_ref R; task_ref R; actual_policy_decision R; event_at R; minimal_context_ref C | Each actual denial remains distinct and denied, including repeated related retries; route through Nex to Founder. Missing context and unavailable checks require separate classification. |
| Founder review / pause evidence | denial_or_scope_ref R; deciding_human_ref C; decision_ref C; state R | Founder is the human for reserved denial decisions; QUINT is not a human approver. Founder or specifically authorised person may pause; Founder approval required for restart. |

## Transaction, policy and lifecycle

Founder review is request-specific and cannot waive consent, privacy or other independent controls. Recheck authority before executing after delay or decision. A withdrawn request stops the underlying work while preserving required denial review. Ordinary roles cannot rewrite audit history; traceable correction and lawful disposal are separate.

## Candidate checks and decisions

Test persona privilege escalation, unavailable policy, repeated denial events, other Super Admin attempting Founder decision, user withdrawal, in-flight pause and restart. Unexecuted. Open: review queue, actor identity representation, model/provider, trace retention and safe failure design.

Apply the [[academy-build-postgres-ownership-enforcement-v0.1|cross-domain PostgreSQL ownership and enforcement draft]] and [[academy-build-policy-resource-boundary-matrix-v0.1|policy matrix]] with locked sources. Specific types, key design, SQL/RLS, physical isolation, deployment and release require separately approved design and verification.
