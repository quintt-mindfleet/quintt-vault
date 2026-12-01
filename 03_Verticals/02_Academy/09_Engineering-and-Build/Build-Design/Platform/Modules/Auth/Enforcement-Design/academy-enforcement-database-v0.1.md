---
title: "Academy Access Enforcement Design — Database roles and protected execution"
version: "0.1"
status: draft
---

# Database roles and protected execution

**Working enforcement design.** Controlled authority [[academy-authorization-architecture-v1.6]] and applicable later amendments prevail. Sources: [[academy-physical-proposal-shared-v0.1]]; [[academy-auth-detail-data-enforcement-v0.1]]. Proposed interfaces are not new grants, physical implementation, executed tests or development authority.

## Privilege boundary
One PostgreSQL database is the approved initial direction, with module-owned records and restricted access. Design distinct ownership, application, background worker, migration and administrative paths with minimum privileges. A module must not gain unrestricted cross-module writes or another user's private facts merely because it shares a database. Identity and selected context used by enforcement must come from a trusted server-controlled path, never a client-set session variable without validation.

## Proposed review design
For each protected table/view/function document owner, grants, permitted operations, exact trusted context, policy conditions, bypass roles and responsible reviewer. If row-level security is selected, explicitly inspect owner, superuser, BYPASSRLS, security-definer functions and worker roles; do not assume RLS protects a privileged path. Define connection-pool reset and transaction-scoped context so one account's state cannot leak to the next. Migration and emergency paths require separate authorisation, trace and narrowly scoped controls. DDL, RLS, roles and migration tools are not selected by this document.

## Example boundary probes — unexecuted
Direct SQL through application, worker, owner and migration identities; stale pooled context after account switch; cross-module read/write; security-definer escalation; missing context. Record real role/configuration and independently inspect results when future testing is authorised. Open: physical schema, policy mechanism, identity propagation, emergency procedure and rollout.
