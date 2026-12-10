---
title: "Academy Tech PMO — T05 identity and sessions scope"
type: vertical-kb
status: draft
version: v0.1
related: ["[[academy-tech-pmo-epic-sprint-task-plan-v0.1]]", "[[academy-tech-pmo-platform-agent-handoff-v0.1]]"]
tags: [academy, tech-pmo, identity, t05, draft]
---

# T05 — identity and sessions scope

> **Arena technical decisions, 2026-12-03, based on the read-only inventory at Platform `49a3057`.** Scope for the implementing agent. It is not a production approval, provider selection, or release. Development remains local-only in posture: no deploy, no AWS, no real users or data.

## 1. Decisions

| # | Question from inventory | Decision | Reason |
|---|---|---|---|
| D1 | In-memory or Postgres? START-HERE says in-memory; the repo persists in Postgres. | **Postgres is the store.** `simulator` is the local verification channel, not a storage layer. START-HERE's "in-memory only" note is superseded and must be corrected. | The plan specifies initial PostgreSQL. The RLS and migrations already depend on it. |
| D2 | What is "login"? | **Email plus a one-time verification code.** No passwords, no identity provider. Real provider flow is out of T05. | Plan defers the provider until selection. Module docs prohibit passwords and IdP packages. |
| D3 | Verification code | Generated per request with `crypto.randomInt`, six digits. Stored **hashed** (SHA-256 over the email and code), not in plaintext. Valid 15 minutes. Single use. A new request replaces any unused code. Delivered **only** through the local channel. | Expiry is needed for truthful state. Hashing prevents a database read from yielding usable codes. |
| D4 | Expiry of sessions | Sessions expire 7 days after creation (absolute, no sliding). `logout` sets `revoked_at`. Expired or revoked tokens return `401 session_expired` or `401 session_unavailable`. | The caller already holds the token, so a specific reason does not leak account existence. |
| D5 | Expiry of verification codes | Expired, used, wrong, or unknown codes all return the **same** response as today's bad-code failure (`401 verification_failed`). | Distinct errors would reveal that a code exists for an email. |
| D6 | "Interrupted" | Defined as **verification pending**: the account is registered but not verified. The API reports `verified: false` with state `pending`. The user resumes by requesting a new code. | Gives the term a testable meaning without inventing a new flow. |
| D7 | Recovery | **Re-request a verification code only.** The response is the same whether or not the email exists. Cooldown of 60 seconds per email: a request inside the cooldown returns the same generic success response. No password reset, no account deletion, no organisation recovery. | Account-safe recovery with non-disclosure and throttling, the minimum for T05. |
| D8 | Organisation verification | **Not persisted in T05.** Stays `pending_verification`. Deferred to E2 (S09). | No organisation verification process is defined yet. |
| D9 | Simulator and store divergence | One store (Postgres). The simulator implements the channel interface only and may not hold identity state. The intent set is the store's: `direct` and `organisation`. | Removes the duplicate state machine. |
| D10 | "Denied" depth | Add a defence-in-depth test: an unverified account with a session row inserted via the migrator role gets `403` on programmes, home and lessons. RLS changes are **not** in T05; they belong to T06. | Covers the currently unreachable `403 unverified` branches without changing policy. |
| D11 | Provider selection | Not in T05. No provider variables may be added. The local guard stays in force. | Plan order: provider selection is a separate Founder decision. |
| D12 | Rate limiting beyond the recovery cooldown | Not built in T05. Flagged for T08 operations. | Keeps T05 bounded. |

## 2. Schema (migration `0011_identity_lifecycle.sql`)

- `identity_account`: add `verification_code_hash TEXT NULL`, `verification_expires_at TIMESTAMPTZ NULL`, `verification_issued_at TIMESTAMPTZ NULL`.
- `identity_session`: add `expires_at TIMESTAMPTZ NOT NULL DEFAULT (now() + interval '7 days')` and `revoked_at TIMESTAMPTZ NULL`.
- No new roles, no policy changes, no new tables. Existing table grants cover the new columns.
- Every session-token lookup, in one shared helper, must check `expires_at > now()` and `revoked_at IS NULL`. Row-level policies are not changed in T05.
- The migration must be reviewed before it is applied. Do not edit migrations 0001–0010.

## 3. Behaviour

| Route | Behaviour |
|---|---|
| `POST /v1/auth/register` | Creates or keeps the account (`intent: direct`). Issues a code if none is active and the cooldown has passed. Always returns `{ verification: "pending" }` with the same body. |
| `POST /v1/auth/simulate-verify` | Checks the hash, expiry and single use. Sets `verified = true` and clears the code on success. Otherwise returns `401 verification_failed`. Name kept for compatibility; the code now comes from the local channel. |
| `POST /v1/auth/session` | Refuses unverified or unknown accounts with `401 session_unavailable`. Mints a token with `expires_at` set. |
| `GET /v1/auth/me` | Returns `{ email, intent, verified, state }`, where `state` is `verified` or `pending`. Expired or revoked token: `401 session_expired` or `session_unavailable`. |
| `POST /v1/auth/logout` (new) | Revokes the presented token. Returns `204`. Token reuse then returns `401`. |

The local channel is an interface, `VerificationChannel.deliver(email, code)`. The simulator implementation keeps the last code per email in memory so that tests can read it. It is wired only in the local and test builds. No production or external channel exists.

## 4. Tests

**Changed (T05 intent, each listed):**
- `identity-simulator.test.ts`: "allows programmes only after verify and session" reads the code from the local channel, not from a fixed `verifyCode`.
- `identity-simulator.test.ts`: `buildApp` options change from `verifyCode` to `channel`. Assertion values stay the same.

**Added:**
- Expired code returns the same body and status as a wrong code.
- Used code cannot be reused.
- A new request invalidates the previous code.
- Cooldown: a second request within 60 seconds returns the same generic body and sends no new code.
- Recovery request for an unknown email returns the same body as for a known email.
- Expired session returns `401 session_expired`.
- Revoked session returns `401` after logout.
- Unverified account with a forced session row gets `403` on programmes, home and a lesson route.
- `state` is `pending` for an unverified account and `verified` after verification.

**Also changed (correction, v0.2):** any integration file that obtains a verification code through the fixed `verifyCode` option or `simulate-verify` helper must read the code from the local channel instead. This applies to the shared verified-session helper and any file that calls it. Only the code source changes; assertions stay the same.

**Unchanged:** every other assertion in the 18 integration files, and all Platform tests, stay as they are.

## 5. Verification

- Typecheck: 0 diagnostics.
- Full integration suite on the Founder's Mac: `pnpm test:local`, full output reported (canonical gate).
- Sandbox run, if the embedded Postgres 16 works: report it separately. If the sandbox Node is not 26.14.0, `toolchain.test.ts` will fail by design. Exclude only that file in the sandbox run and say so.
- Migration review: a second read of `0011` for grants, defaults and the existing-row fill.
- `git diff` of tests: changed lines are limited to §4 "Changed".

## 6. Stop conditions

Stop and report if any of these is needed: a provider, an external message service, a password, a new role, a change to an existing migration, a change to row-level policy, any work against `academy`, or any assertion change not listed in §4.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| v0.1 | Decisions D1–D12 from the T05 inventory at Platform `49a3057`. | Arena technical decisions; for implementation by the Platform instance. Not a production approval. |
