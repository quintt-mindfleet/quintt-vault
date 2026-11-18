---
title: "Academy Admin Entitlement Compatibility — Founder Approval"
type: founder-contract-approval
status: approved-limited-platform-implementation-and-proof
approved_date: 2026-11-13
scope: [academy-platform, entitlements, authenticated, admin-students, admin-ledger-health]
classification: Hybrid IP
access: internal-restricted
related:
  - "[[Academy-Platform-Admin-Read-Compatibility-Design-2026-11-13]]"
  - "[[Academy-API-Admin-Entitlement-Projection-Inventory-2026-11-13]]"
  - "[[Academy-API-and-Platform-Contract-Lock-2026-11-18]]"
  - "[[../Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
tags: [quintuple-academy, founder-approved, platform, entitlements, rls, disposable-proof]
---

# Academy Admin Entitlement Compatibility — Founder Approval

## Approved scope

Founder approved the limited Platform scope presented in
`[[Academy-Platform-Admin-Read-Compatibility-Design-2026-11-13]]`:

> Authorize only the Platform Lane to create one forward-only migration granting `authenticated`
> column-specific `SELECT` on the locked 15 `public.entitlements` fields, and to add/run only focused
> synthetic disposable-baseline proof.

The locked entitlement column list is:

```text
tenant_id
status
user_id
source
reason
transaction_reference
verified_at
updated_at
created_at
suspended_by
suspended_at
suspension_reason
revoked_by
revoked_at
revocation_reason
```

## Permitted Platform Lane work

- One new forward-only migration after the authoritative live ledger head
  `20261116000000 harden_fde_activity_evidence`, using the repository's established migration naming
  convention and no historical migration edit.
- Column-specific entitlement read capability for exactly the locked fields and `authenticated` only;
  no grant option.
- Focused, synthetic, isolated disposable-baseline proof for the existing unchanged Admin Students and
  Ledger Health queries, including missing-access `42501`, Admin/tenant RLS, non-Admin denial, empty
  states, Students ordering/null semantics and Ledger Health evidence/HTTP semantics.
- Focused regression files only where they follow existing Platform test conventions.
- Commit and push only the assigned Platform Lane branch after validation; no merge to `main`, no
  production operation and no deployment.

## Explicit exclusions

This approval does not authorize:

- table-wide entitlement SELECT, `id` access, unlisted column access, write privilege or grant option;
- API source/query/route change, including a `COUNT(id)` rewrite;
- learner Analytics route work, `/v1/me/*` alias, certificates caller correction or any Frontend change;
- RLS, helper, role membership, ownership, `BYPASSRLS`, `service_role`, owner-role or definer-read
  change;
- direct production grant/query/migration, Aurora access, AWS/EC2/Caddy/DNS/infrastructure action,
  deployment or rollback operation;
- historical migration edit, reset, replay, production clone, unrelated cleanup or dependency work.

## Proof and release gate

The migration is not a production release authorization. A disposable-proof result, exact source diff,
commit identity, migration identifier/digest, test result and recovery implication must return to Vault
for review. Only then can a subsequent source-review/merge decision and separately controlled local
release planning be considered.

**FOUNDER APPROVAL RECORDED — PLATFORM IMPLEMENTATION/PROOF ONLY; NO PRODUCTION ACTION IS AUTHORISED.**
