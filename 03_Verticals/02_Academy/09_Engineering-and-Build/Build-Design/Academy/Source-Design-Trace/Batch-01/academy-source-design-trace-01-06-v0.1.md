---
title: "Academy Source-to-Design Trace T01-06 — Scoped role assignment and reporting"
version: "0.1"
status: draft
---

# T01-06 — Scoped role assignment and reporting

**Controlled source:** [[academy-role-template-reporting-and-persona-recommendation-decision-v1.0|D-558 role-template and reporting decision]]. **Existing design evidence:** [[academy-enforcement-delegation-v0.1|Delegation enforcement]]. This is a scoped clause-to-design working trace, not an exhaustive audit or permission to implement. Later controlled decisions prevail.

## Interface and owning responsibility
`AssignRoleTemplate` records authorised assigning actor, template/version, subject, scope, validity and standard policies/dependencies; `ResolveAuthority` evaluates current context, relationships and explicit restrictions at each action.

## Permission and data boundary
Role recommendations made by personas require authorised human confirmation. Reporting relationship alone confers neither private manager communications nor the manager’s complete permissions.

## Failure and recovery design
Forged role, expired/revoked assignment or unavailable policy cannot permit the operation; no inherited blanket access from the reporting graph.

## Verification example — unexecuted
A subordinate with a reporting link requests the manager’s private support conversation: deny absent an independent applicable grant.

## Remaining dependencies
Template-to-policy matrix, revocation mechanics and audit retention still need approval/verification.

The operation name is logical, not an approved API endpoint or physical schema. This trace narrows the specified design gap; it does not claim implementation, executed tests, legal compliance or final detailed-design approval.
