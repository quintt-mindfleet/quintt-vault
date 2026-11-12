---
title: "Academy Auth Migration Plan — Amazon Cognito"
type: plan
status: draft
version: v1.0
last_updated: 2026-11-12
owner: "Anand Ganesan (Founder)"
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, pmopod, engineer]
related:
  - "[[AWS-Activate-Credit-and-Supabase-Migration-v1.0]]"
  - "[[ADR-ENG-003-Inference-Gateway-Without-LiteLLM-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Academy-Frontend-Completion-Plan-v1.0]]"
  - "[[BUILD-AWS-014-ses-sns-setup-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/08_Products/MindFleet-Academy/Academy-Auth-Migration-Plan-Cognito-v1.0.md"
tags: [academy, auth, cognito, supabase, migration, ses, plan]
---

# Academy Auth Migration Plan — Amazon Cognito

> **Status: draft.** The Founder is evaluating Cognito; this document explains how it works and
> what migrating auth from Supabase entails. **It is not approval to execute.**

## 1. Purpose

Explain Amazon Cognito in plain terms, name what a Supabase → Cognito auth migration actually
costs, and lay out two paths with a recommended sequencing. The immediate priority is
**email verification for sign-ups** — SMS/OTP is explicitly **not** a priority (Founder,
2026-11-12).

## 2. How Cognito works — the mental model

Cognito has three pieces. Only two matter here.

| Cognito piece | What it is | Supabase equivalent |
|---|---|---|
| **User Pool** | The user directory — sign up, sign in, passwords (hashed), attributes (email, phone), MFA, verification settings | `auth.users` + Supabase Auth |
| **App Client** | The frontend's key to talk to the pool. A *public* client (browser) has no secret | Supabase project / anon key |
| **Identity Pool** | Optional; issues temporary AWS credentials | none — **skip it** |

The API does **not** talk to the user pool directly; it validates the **JWT** the frontend got
from Cognito.

## 3. The auth flow

1. **Sign up** — frontend calls `signUp(email, password)`. Cognito creates the user as
   **unverified**.
2. **Verify** — Cognito sends a **verification email** (via SES) with a code/link.
3. **Confirm** — frontend calls `confirmSignUp(code)`; the user becomes verified.
4. **Sign in** — `authenticate(email, password)` returns **JWTs**: an ID token, an access token,
   and a refresh token.
5. **API call** — the API validates the **access token**: signed by Cognito, issuer =
   `https://cognito-idp.{region}.amazonaws.com/{pool-id}`, keys from Cognito's JWKS
   (`/.well-known/jwks.json`).

## 4. Email verification (the priority)

- Cognito sends the verification email via **Amazon SES** → **SES must be set up first.** This is
  why SES is the first step and why email verification is the priority.
- **Default sender:** Cognito sends from a Cognito-managed identity.
- **Your own domain** (`no-reply@learn.quintt.co.in`): attach a **custom email sender Lambda**
  that receives the email event and sends via SES. Better deliverability and branding; a little
  more code.
- **Phone verification** (optional): SMS via SNS (India needs DLT) **or** email — you can choose
  email to avoid the SMS cost and compliance entirely.

## 5. The migration reality — what is actually hard

| Item | Supabase today | Cognito | What it means |
|---|---|---|---|
| Password hashes | PBKDF2/argon2 | Cognito's own scheme | **Cannot be ported.** Users must reset passwords, or you dual-run |
| JWT | Supabase JWKS + issuer | Cognito JWKS + issuer | The API's token validation code must change |
| Attributes | email, phone, `user_metadata` | Cognito attributes | Map them one by one |
| Verification state | Supabase-verified | Cognito-verified | Re-verify after migration |

So a full auth migration is a **project**, not a configuration flip. The two hard items are
**passwords** and **JWT validation**.

## 6. Two paths

**Path A — interim, then migrate (recommended).**
1. Set up **SES**.
2. Keep **Supabase Auth**, but switch its **SMTP from Resend to SES** — Supabase accepts any
   SMTP provider. Decommission **Resend** immediately. Email verification is preserved with
   **zero auth risk**.
3. Later, on your own schedule: set up Cognito, build the Cognito auth flow, migrate users,
   decommission Supabase Auth.

**Path B — straight to Cognito.**
1. Set up **SES + Cognito**.
2. Build the Cognito auth flow in the frontend and change the API's JWT validation.
3. Migrate users (password reset) and decommission Supabase Auth in one event.

Path B removes a system sooner but carries all the migration risk upfront. **Path A gets email
off Resend now and defers the hard auth work** — it matches the "email verification is the
priority, SMS is not" ruling.

## 7. Sequencing

| Order | Item | Why |
|---|---|---|
| 1 | **SES** (production access + domain + SMTP credentials) | email verification is the priority; Cognito needs it too |
| 2 | **Supabase Auth SMTP → SES** (decommission Resend) | preserves email verification, no auth risk |
| 3 | **Cognito auth migration** | the real auth move; needs the frontend + API work |
| 4 | **SNS OTP** (SMS) | **not a priority** — defer until email + auth are done |

## 8. Open questions (Founder)

- **Path A or Path B?**
- If Path B: forced password reset for all users, or dual-run Supabase auth during transition?
- Own-domain email sender (custom Lambda) or Cognito's default sender?
- Phone verification: email (avoid SMS cost/DLT) or SMS via SNS?

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-12 | Initial explainer. Cognito mental model (user pool / app client / identity pool); auth flow; email verification via SES (priority), phone via SNS or email; the migration reality (passwords cannot be ported, JWT validation changes); Path A (interim SES SMTP, then Cognito) vs Path B (straight to Cognito); sequencing SES → Supabase-SMTP-to-SES → Cognito → SNS OTP; open questions. | AG via session |
