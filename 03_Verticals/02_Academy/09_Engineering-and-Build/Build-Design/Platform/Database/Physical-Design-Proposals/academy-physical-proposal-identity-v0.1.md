---
title: "Academy PostgreSQL Physical Design Proposal — Identity and assignment"
version: "0.1"
status: draft
---

# Identity and assignment

**Working design proposal, not approved SQL or authority to build.** Derived from [[academy-record-contract-identity-v0.1]] and its controlled sources. Names and groupings are illustrative candidates, not approved schema or independent services.

## Candidate entities and constraints

| Candidate entity | Key facts (types and nullability open) | Required semantic invariant |
|---|---|---|
| `account` | `id`, `category`, `state`, `created_at` | One account is one B2C or one B2B context; no automatic cross-account merge. |
| `account_address` | `id`, `account_id`, `address_key`, `state`, `is_active`, `created_at` | At most two currently associated addresses per account; no more than one active; currently associated address cannot belong to two accounts. Pending reservation semantics are unresolved. |
| `address_verification` | `id`, `association_id`, `outcome`, `proof_ref`, `verified_at`, `qualifying_at` | Evidence must apply to that association; delivery is not verification; a verified B requires approved A-first and B-own-proof rules. |
| `role_assignment` | `id`, `subject_id`, `template_version_id`, `scope_ref`, `assigner_id`, `effective_at`, `revoked_at` | Assignment references approved template version and an authorised human; reporting does not confer private access. |
| `organisation_relationship` | `id`, `account_id`, `organisation_id`, `status`, `evidence_ref` | Organisations owns this fact; email-domain or address possession is not a relationship grant. |

## Transactions and enforcement

**Constraint and transaction proposal:** store a privacy-preserving address comparison key only after defining canonicalisation and key security; preserve the actual address separately under restricted access. Use database-enforced uniqueness for associations in the finally approved associated states and an account-scoped locking/constraint strategy for two-address capacity and active switching. A simple count-before-insert without concurrency control is insufficient. Do not choose whether an unverified pending claim reserves an address until that policy is decided. Retain association provenance on controlled release without allowing a later account to inherit previous data.

**Access:** Auth controls account and role writes; Organisations controls relationship writes. Recovery, proof and policy actions must recheck current context; workers and privileged database paths require independent enforcement. Proposed address state, proof expiry, session management, delegation versions and data retention remain open. Unexecuted probes: two simultaneous address claims, active switch race, stale role assignment and recovery using expired B.
