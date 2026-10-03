---
title: "D-2026-10-03 — auth audit by hashed email, not raw PII"
type: decision-log
status: living
version: v1.0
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

Login auditing previously wrote no audit row and exposed DB constraint names in
401 bodies (C5 partial). The audit refactor (`749dc2e`) introduced
`auth_audit_events` for failed and successful logins while keeping PII posture
aligned with the DPDPA work (F3): the auth identity must be auditable by a
non-reversible handle rather than a raw email.

## Decision

Log failed and successful logins to **`auth_audit_events` keyed by
`email_sha256`** (hashed email), not the raw email address. The event's
**tenant is nullable** (a login can occur before a tenant is known). Existing
`event_journal` tenant FK is **left untouched**.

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

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-03 | Birth. Logs decision: auth audit keyed by email_sha256 (nullable tenant), no raw PII; event_journal untouched. | Anand Ganesan (Founder & MD) |