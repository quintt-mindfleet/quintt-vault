---
title: "Academy Detailed Build Design — 1. Identity, role templates and scoped delegation"
version: "0.1"
status: draft
---

# 1. Identity, role templates and scoped delegation

> **Working detailed design, not implementation authority.** Source requirements and controlled decisions take precedence. Candidate records, operations and checks are not final physical schema, approved technical protocols or executed tests; genuine open choices remain open.

**Source inputs:** [[academy-authorization-architecture-v1.6]], [[academy-role-template-reporting-and-persona-recommendation-decision-v1.0]], [[academy-contract-design-identity-policy-v1.1]].

### Design responsibilities and candidate records
Auth owns verified actor identity, account-to-actor links, role template references and authorization evaluation. Organisations owns the organisation relationship and any permitted reporting edges; no client claim or role name is proof. Candidate records: `role_template(version, actions, required_conditions, restrictions, status)`; `role_assignment(subject, template_version, account_scope, organisation_scope?, purpose_scope?, assigned_by, effective_at, ended_at?, decision_ref)`; `reporting_edge(subject, manager, org, valid_from, valid_to?)`; `delegation(issuer, recipient, permitted_actions, resource_scope, expiry?, authority_ref)`. Fields are conceptual, not DDL or selected retention. Protect references independently and do not make org mandatory for personal accounts.

### Operations and guarantees
| Operation | Inputs and required authority | Output / safe failure |
|---|---|---|
| `role.propose` | Human intent, relevant task and candidate scope; persona uses only authorised context | Human-readable recommendation of existing approved template, conditions and limitations; no assignment or new permission. |
| `role.assign` | Authorised human, target, approved template version and bounded scope | Recheck actor's actual assignment/delegation authority and target relationship, then record assignment and trace; fail on stale/missing scope, invalid template or unauthorised expansion. |
| `context.select` | Authenticated actor + selected account/relationship | Resolve current scope, no automatic B2C/B2B transfer or trust in submitted role. |
| `policy.evaluate` | Trusted actor, action, resource, purpose, current role/attributes/relationships | Allow/deny/needs-context/unavailable; default deny and separately enforce DB, file and tool checks. |
| `role.end` | Authorised role change, reason and current scope | End assignment and re-evaluate subsequent actions; preserve trace, don't erase history. |

### Logic and checks
Effective authority is the intersection of applicable template, verified assignment, scope, current conditions, restrictions and independently governed resource policy—not the union of a manager's rights and reportee rights. Reporting creates context only. Recheck before delayed execution and after revoked membership or permission changes; exact cache/session invalidation approach remains open. A Founder's additional Super Admin role does not grant Founder powers to other Super Admins. Test spoofed role, manager private data, delegation outside allowed scope, expired assignment, stale pool context and withdrawn membership. Tests unexecuted; delegation matrix and template-change rollout remain open.

## Delivery handoff

Complete operation-to-record, policy, error, test and authorised human trace in the Tech PMO; resolve open choices before the affected approved build step. Apply change control to an approved decision or sequence. No code, environment, test, production data or release is authorised here.
