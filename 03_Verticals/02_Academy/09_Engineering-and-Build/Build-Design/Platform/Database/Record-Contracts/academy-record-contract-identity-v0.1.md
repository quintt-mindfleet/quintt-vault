---
title: "Academy Logical Record and Operation Contract — Identity, address and role facts"
version: "0.1"
status: draft
---

# Identity, address and role facts

**Items:** BD-M01, BD-F01. Source: [[academy-logical-record-identity-v0.1]], related controlled authorities and later amendments. These are candidate logical data/operation requirements, not physical schema, wire protocol, access grants or development authority. Retention, nullability, field types and exact representations remain open.

## Record families and invariants

| Fact | Minimum logical information | Owner / rule |
|---|---|---|
| Account | opaque account reference, account category, lifecycle status, creation evidence | Auth; direct and sponsored accounts remain separate; a person may have distinct accounts. |
| Address association | account, address reference, association state, active/default flag, association/verification evidence refs | Auth; no more than two addresses associated with an account and only one active/default at a time; address belongs to at most one Academy account, subject to controlled release. |
| Verification | association, proof outcome, qualifying event/time and method/evidence reference | Auth; dispatch is not proof; B requires prior proof of active A and its own proof, plus applicable organisation approval. |
| Role assignment | subject, approved template/version, scope, authorised human assigner, effective/revoked evidence | Auth with relevant owning authority; assignment activates standard policies within scope, not a reporting-line grant. |
| Relationship | account, organisation, kind/scope, current state, approval/revocation source | Organisations; an email domain or association is not membership. |

## Operations and recovery

**Proposed commands.** `AssociateAddress(account,address,proofRef,opId)` rechecks eligible actor and applicable prior proof/approval, then conditionally records a unique association. The unresolved pending-address reservation/release policy determines what a pending claim reserves; do not silently apply a verified-address rule to undecided pending states. `RecordProof(association,evidenceRef,opId)` validates proof against the relevant association and never marks verified from delivery alone. `AssignRole(subject,templateVersion,scope,opId)` validates the current human delegator and target, commits the scoped assignment, and preserves the template/evidence version.

**Consistency.** Uniqueness and two-address capacity must survive concurrent operations; a change of active address must not leave two active defaults. Identity provider, sensitive-address representation and database constraint mechanism remain open. Verified secondary eligibility, 30-day expiry/reminder and 15-day renewal path follow locked Auth rules; precise qualifying events and boundary remain unresolved. Unexecuted: concurrent duplicate association, B proof without A, expired recovery address, delegation after revocation.
