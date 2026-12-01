---
title: "Academy Access Enforcement Design — Role assignment, delegation and revocation"
version: "0.1"
status: draft
---

# Role assignment, delegation and revocation

**Working enforcement design.** Controlled authority [[academy-authorization-architecture-v1.6]] and applicable later amendments prevail. Sources: [[academy-authorization-architecture-v1.6]]; [[academy-role-template-reporting-and-persona-recommendation-decision-v1.0]]. Proposed interfaces are not new grants, physical implementation, executed tests or development authority.

## Assignment operation
An authorised human requests assignment of an approved role template/version to a subject in an explicit scope. Verify human authority to assign that template in that scope against the controlled matrix, target relationship and any restrictions. Record assignment, scope, assigner, template version and attribution. Approved standard template policies and dependencies apply on authorised assignment; a persona recommendation alone does not grant anything. Reporting does not confer a manager's private communications or full permissions.

## Revocation and changes
An authorised role end/revocation changes effective status and preserves historical evidence; subsequent protected actions and queued work must use current authority. A stale cached permit or earlier role recommendation is insufficient. Changing template policies is not assumed to rewrite historical assignments or immediately propagate privileges: version rollout/migration policy is open and requires authorised change control. A role with a matrix dash may still have a separate applicable grant; evaluate actual grants individually rather than treating a dash as a global ban.

## Example boundary probes — unexecuted
A coordinator requests assignment outside their allowed scope → no assignment. Persona recommends a role → no change until authorised human confirmation. Revoke membership after a task was queued → execution rechecks current context. A second Super Admin cannot decide a Founder-only persona denial. Open: exact delegation matrix, template migration, cache invalidation and protected audit retention.
