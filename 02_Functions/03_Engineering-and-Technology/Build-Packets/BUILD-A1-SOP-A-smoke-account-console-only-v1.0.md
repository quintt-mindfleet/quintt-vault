---
title: "SOP-A — Create a OTP-free smoke-test user via Supabase Dashboard ONLY (never the SQL editor)"
type: guide
status: final
version: v1.0
last_updated: 2026-11-13
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, engineer]
related:
  - "[[BUILD-A1-api-connection-swap-to-aurora-v1.0]]"
  - "[[SEC-EXPOSE-001-Results-2026-11-13-v1.0]]"
  - "[[044 - Supabase Project & Infrastructure Setup.md]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/Build-Packets/BUILD-A1-SOP-A-smoke-account-console-only-v1.0.md"
tags: [sop, supabase, auth, smoke-test, security-practice]
---

# SOP-A — OTP-free Smoke-Test User Creation (Supabase Dashboard ONLY)

> **Why this exists.** The BUILD-A1 flip's authenticated smoke needed a test user, but
> `academy-smoke-001@quintt.ai` isn't a deliverable mailbox, so the UI's OTP loop can't be used.
> The obvious-looking alternative — **create it via the SQL editor — is explicitly NOT allowed
> by Supabase itself** (the Supabase editor warning: *"writing to auth.users via SQL can break
> your users"*). This SOP records the canonical safe route and the doctrine behind it.

## Doctrine

**`INSERT INTO auth.users` by hand is forbidden.** Supabase's creation flow sets several derived
fields (encrypted password with the correct hash function, `raw_app_meta_data`, identity rows in
`auth.identities`, email-confirmation state, etc.). Getting any one wrong by SQL produces a user
that exists but cannot authenticate — or worse, partially corrupts auth state. **The Dashboard
uses the same admin API Supabase itself trusts; SQL does not.**

## The SOP (5 clicks, ~1 minute, OTP bypassed via "Auto-confirm")

1. **Open** Supabase Dashboard → project `dqveqtiypwbgvwromfhd` (per
   [[044 - Supabase Project & Infrastructure Setup.md]]) → **Authentication → Users**.
2. **Click "Add user" → "Create new user".**
3. Fill:
   - **Email:** `academy-smoke-001@quintt.ai`
   - **Password:** a fresh strong throwaway password you choose now (never reuses a real one).
   - **Auto Confirm User:** **toggle ON** — this is the OTP bypass; the account is
     email-confirmed at creation, so no email needs to exist.
4. **Create.** Verify the new row appears in the Users table (it should show email confirmed).
5. **(If the app's signup normally creates a matching `public.users` / `profiles` row:)** since
   the flip is already live, those domain rows will form on the **Aurora side** at first use —
   that's fine for the smoke; the login token comes from Supabase, which is all the login
   route needs. If the smoke call needs a domain row, note it in the run bundle and a one-line
   insert on the Aurora side (via the standing tunnel) will be authorized in follow-up.

**Cleanup (24-h chore):** when the flip has soaked, delete the smoke user from the same
Dashboard table (and if a domain row formed, the standing tunnel gets a one-column delete). This
is a U-lane routine, not part of BUILD-A1.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-13 | Initial SOP. Doctrine: SQL-editor writes to `auth.users` are forbidden (Supabase's own warning); the Dashboard's "Auto-confirm" is the supported OTP bypass. Password paste-once, throwaway, operator-chosen. | AG via session |
