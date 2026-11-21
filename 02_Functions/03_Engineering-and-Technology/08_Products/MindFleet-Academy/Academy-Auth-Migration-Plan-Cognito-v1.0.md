---
title: "Academy Auth Migration Plan — Amazon Cognito"
type: plan
status: superseded-for-current-delivery
version: v1.4
last_updated: 2026-11-13
status_note: "Retained for Cognito design context. The Production-Live Delivery Tracker is the current cutover/release authority; historical Path A/Path B, SMS and dual-run language below must not be treated as current execution authority."
owner: "Anand Ganesan (Founder)"
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, pmopod, engineer]
related:
  - "[[AWS-Activate-Credit-and-Supabase-Migration-v1.0]]"
  - "[[ADR-ENG-003-Inference-Gateway-Without-LiteLLM-v1.0]]"
  - "[[academy-platform-completion-tracker]]"
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
  - "[[Academy-Frontend-Completion-Plan-v1.0]]"
  - "[[BUILD-AWS-014-ses-sns-setup-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/08_Products/MindFleet-Academy/Academy-Auth-Migration-Plan-Cognito-v1.0.md"
tags: [academy, auth, cognito, supabase, migration, ses, plan]
---

# Academy Auth Migration Plan — Amazon Cognito

> **Current-state pointer — 13 Nov 2026.** This retains Cognito design context, not a current cutover
> runbook. `[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]` is the governing authority
> for MVP-cutover and production-live acceptance.
>
> **Active rules superseding older Path A/Path B, SMS, and dual-run language below.** Cognito public
> self-service sign-up/sign-in, email verification and password reset are the approved MVP identity path.
> There is no dual-auth or dual-issuer cutover, self-service migration from Supabase, bulk reset or bulk
> invitation. Supabase Auth and Resend remain live-baseline dependencies until the complete AWS-only
> cutover is accepted; at cutover no active Supabase/Resend runtime, package, endpoint, configuration,
> CI, deploy, credential or environment trace may remain. SES acceptance, canonical identity binding,
> database-authoritative roles, transaction-local authenticated RLS, restricted HTTPS/Cognito QA and a
> tested rollback path are all required.
>
> Platform PR #33/PR #34 at `academy-platform/main`
> `d15dcba2ff3bd477d099fea540ca5d2566600245` is a source-only schema-1 execution/safety contract
> milestone. It authorizes none of the code migration, Cognito configuration, email delivery, deployment,
> AWS/production access, database mutation, or learner communication described in older sections below.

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

## 8. Cognito setup — what's configured (console)

| Field | Value |
|---|---|
| **User Pool ID** | `ap-south-1_EnA8V10rK` |
| **User Pool ARN** | `arn:aws:cognito-idp:ap-south-1:486208158119:userpool/ap-south-1_EnA8V10rK` |
| **App Client ID** | `2ij10slqa3pmmbuaqds375ste6` |
| **App Client name** | `academy-web` |
| **Region** | `ap-south-1` (Mumbai) |
| **Email provider** | Amazon SES (region: ap-south-1) |
| **FROM email** | `quintt.co.in` (verified domain) |
| **FROM sender name** | Quintuple Academy |
| **Callback URL** | `https://learn.quintt.co.in` |
| **Sign-out URL** | `https://learn.quintt.co.in` |
| **Auth flows** | Choice-based sign-in, SRP, refresh tokens |
| **Token expirations** | Access/ID: 60 min, Refresh: 5 days |
| **Password policy** | 8+ chars, number + special + uppercase + lowercase |
| **Verification email** | Custom HTML template (branded, Quintuple Academy) |
| **Invitation email** | Custom HTML template (branded, B2B institutional onboarding) |
| **MFA** | Off (can enable later) |
| **Threat protection** | Not activated (optional) |
| **Hosted UI branding** | Skipped — custom login page in app |
| **SES SMTP credentials** | Host: `email-smtp.ap-south-1.amazonaws.com`, Port: 587, TLS Required |

## 9. Pending code migration (PARKED — not started)

> **Status: PARKED.** Do not start until RDS migration (N-576) is complete.
> The founder's directive: "lets not work on Frontend or backend now, lets make a note of all these. and park aside."
>
> **Un-parked 2026-11-13:** N-576 (RDS cutover) is recorded DONE today, so the park condition above is met.
> The eight tasks below are **Phase 2 workstream D**, tracked as rows N-604–N-611 in
> [[academy-platform-completion-tracker]] and sequenced in [[Academy-Phase2-Execution-Plan-v1.0]].

The following work is required to actually migrate auth from Supabase to Cognito. **None of this has been done.**

| # | Task | What it involves |
|---|---|---|
| 1 | **Frontend SDK swap** | Replace Supabase Auth SDK with `react-oidc-context` + `oidc-client-ts`. Update login/signup/logout flows. |
| 2 | **API JWT validation change** | Backend currently validates Supabase JWTs (Supabase JWKS + issuer). Switch to Cognito JWKS (`/.well-known/jwks.json`) + Cognito issuer (`https://cognito-idp.ap-south-1.amazonaws.com/ap-south-1_EnA8V10rK`). |
| 3 | **User password migration** | Supabase password hashes (PBKDF2/argon2) **cannot be ported** to Cognito. Options: (a) forced password reset for all users, (b) dual-run Supabase auth during transition. Decision: **forced reset** (Path B). |
| 4 | **User attribute mapping** | Map Supabase user attributes (email, phone, `user_metadata`) to Cognito attributes. |
| 5 | **Verification state migration** | Re-verify users in Cognito after migration. |
| 6 | **Test sign-up + verification email** | Verify the Cognito verification email arrives via SES with the branded HTML template. |
| 7 | **Test sign-in + JWT validation** | Verify the frontend gets Cognito JWTs and the backend validates them. |
| 8 | **Decommission Supabase Auth + Resend** | Only after steps 1–7 are verified. Turn off Supabase Auth, delete Resend account/API keys. |

## 10. Open questions (Founder)

- **Path B confirmed** (straight to Cognito, forced password reset).
- Own-domain email sender: **SES verified domain** (`quintt.co.in`) — using Cognito's SES integration, no custom Lambda.
- Phone verification: **email only** (SMS/SNS not a priority).
- Refresh token expiration: 5 days (may extend to 30 days later).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-12 | Initial explainer. Cognito mental model (user pool / app client / identity pool); auth flow; email verification via SES (priority), phone via SNS or email; the migration reality (passwords cannot be ported, JWT validation changes); Path A (interim SES SMTP, then Cognito) vs Path B (straight to Cognito); sequencing SES → Supabase-SMTP-to-SES → Cognito → SNS OTP; open questions. | AG via session |
| v1.1 | 2026-11-13 | Status: console setup complete. Added Cognito setup details (pool ID, app client, SES integration, email templates). Added pending code migration checklist (8 tasks, PARKED). Path B confirmed. Refresh token 5 days. Email-only verification. | AG via session |
| v1.2 | 2026-11-13 | **Un-parked.** N-576 (RDS cutover) recorded DONE today on Founder statement, so the §9 park condition is met; the 8 tasks become Phase 2 workstream D (tracker rows N-604–N-611; [[Academy-Phase2-Execution-Plan-v1.0]]). Frontmatter status normalised to the canonical `living` with the former prose value preserved in `status_note` (VMA §8.1 vocabulary). | AG via session |
| v1.4 | 2026-11-13 | Founder rebaselined MVP identity to public Cognito self-service sign-up/sign-in, email verification and password reset. Retained no-dual-auth, no self-service migration from Supabase, no bulk reset/invitation and complete Supabase/Resend-removal constraints. | Arena |
| v1.3 | 2026-11-13 | Reclassified this document as Cognito design context, not a current cutover runbook. Added active invite/password-reset-only, no-dual-auth, no-bulk-reset/invitation and complete Supabase/Resend-removal constraints; pointed acceptance decisions to the Production-Live Delivery Tracker. | Arena |
