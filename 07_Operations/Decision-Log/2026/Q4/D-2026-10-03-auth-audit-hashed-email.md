---
title: "D-2026-10-03 — auth audit by hashed email, not raw PII"
type: decision-log
status: living
version: v1.0.1
last_updated: 2026-10-03
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[D-2026-10-03-identity-token-verification]]"
  - "[[Distributor-OS-Build-State-Register-v0.1]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-03-auth-audit-hashed-email.md
tags: [decision-log, auth, audit, privacy, dpdpa, distributor-os]
---

# D-2026-10-03 — auth audit by hashed email, not raw PII

## Status

**decided, ratified** (AG alone; Founder-only project, Mano review vacant)

## Context

Login auditing went only to `event_journal`, whose `tenant_id` is NOT NULL (FK to
`tenants`), so a login attempt belonging to no tenant could not be recorded there.
Responses also exposed DB constraint names in 401 bodies (C5 partial). The audit
refactor (`749dc2e`) added `auth_audit_events` (migration
`20261004040000_auth_audit_events.sql`) for failed and successful logins, keyed by
a hash of the address rather than the address itself, aligned with the DPDPA work
(F3): an audit row must never be a store of raw email addresses.

## Decision

Log failed and successful logins to **`auth_audit_events` keyed by `email_sha256`**:
sha256 (hex) of the trimmed, lowercased address, never the address itself. The hash
is **unsalted** (one account always hashes to one key) and is therefore
pseudonymous, not anonymous: anyone holding a candidate address can recompute it.
The row's **`tenant_id` is nullable** and is never the all-zeroes uuid, so an attempt
that belongs to no tenant is recorded rather than dropped on the foreign key;
`user_id` is NULL when no account resolved, and is set NULL, not cascaded, on user
deletion. The `event_journal` schema, including its NOT NULL `tenant_id` FK, is
**left untouched**; login events still written there carry `email_sha256` in
metadata, not the address. The table has RLS enabled; privileges are revoked from
public, anon and authenticated, and `service_role` holds select and insert.

## Alternatives

- **Log raw email** — rejected: stores PII in an audit table, against DPDPA
  retention/erasure posture (F3).
- **Log by user UUID only** — rejected: does not link a failed login attempt to
  the attempted identity when no user exists.

## Consequences

- Failed and successful logins are audited without storing raw PII (C5 audit gap
  closed); throttling and verification remain open (C81).
- A foreign login attempt is attributable by `email_sha256` even when no user
  exists yet.

## Correction log

Corrected 2026-10-03 against [[Distributor-OS-Build-State-Register-v0.1]] and commit `749dc2e`. Decision intent unchanged; v1.0 factual statements corrected:

- Login auditing previously went to `event_journal` only (`tenant_id` NOT NULL FK), not "no audit row"; a login attempt belonging to no tenant could not be recorded there.
- `email_sha256` is an unsalted sha256 of the trimmed, lowercased address: pseudonymous and recomputable from a known address, not a "non-reversible handle".
- The `event_journal` schema is untouched, but login events written there now carry `email_sha256`, not the address.
- Added the table's nullability, `user_id` and privilege facts from migration `20261004040000_auth_audit_events.sql`.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-03 | Birth. Logs decision: auth audit keyed by email_sha256 (nullable tenant), no raw PII; event_journal untouched. | Anand Ganesan (Founder & MD) |
| v1.0.1 | 2026-10-03 | Factual correction against Build-State-Register-v0.1 and `749dc2e`: prior path was event_journal (NOT NULL tenant), hash is unsalted and pseudonymous (not non-reversible), journal rows carry the hash, table facts added. | ctopod (Engineering) |
