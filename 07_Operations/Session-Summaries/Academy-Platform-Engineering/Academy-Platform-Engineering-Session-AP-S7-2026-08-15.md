---
title: "Academy Platform Engineering — Session AP-S7 (2026-08-15 Security Hardening, Auth Infrastructure, Enrollment Funnel)"
type: session-recap
status: living
version: v1.0
last_updated: 2026-08-15
owner: ctopod (Engineering)
classification: Internal
vault_path: "Quintuple-KB/07_Operations/Session-Summaries/Academy-Platform-Engineering/Academy-Platform-Engineering-Session-AP-S7-2026-08-15.md"
session_id: AP-S7
session_dates: "2026-08-15"
tags: [session-recap, academy-platform, engineering, ctopod, security, rls, auth, provisioning, onboarding, enrollment, dashboard, hosted-supabase, custom-access-token-hook]
related:
  - "[[Academy-Platform-Engineering-Session-AP-S6-2026-08-15]]"
  - "[[Academy-Platform-Data-Model-and-RLS-v1.0]]"
  - "[[Academy-Platform-Frontend-Spec-v1.0]]"
  - "[[PMO-academy-frontend-v1.0]]"
---

# Academy Platform Engineering — Session AP-S7 (2026-08-15 Security Hardening, Auth Infrastructure, Enrollment Funnel)

> Session Recap — MindFleet Academy Platform — AP-S7

**Session ID:** AP-S7
**Date:** 2026-08-15
**Role:** Engineering / ctopod
**Scope:** Backend security (RLS/RBAC) → Frontend auth infrastructure (FE-D2/C9) → `/auth` surface → Onboarding real submission → Enrollment funnel (pricing/payment) → Dashboard real-data wiring. Session paused before Progress screen (STEP-0 discovery issued, not executed).

---

## 1. Headline

Found and closed two real, live security defects (self-role-escalation via an unrestricted `public.users` UPDATE grant; dead RBAC middleware trusting a JWT claim no production path ever populates) on both local and hosted Supabase, then built the frontend auth infrastructure that depended on that fix being safe (FE-D2/C9 session/role resolution), discovered and closed a genuine user-provisioning gap that had been silently masked by manual test-user creation across two prior packets, and used the now-real auth foundation to wire four frontend screens (`/auth`, `/onboarding`, `/pricing`, `/payment/$enrollmentId`, `/dashboard`) to real backend data with honest empty/gated states rather than fabricated content. Three backend blockers were surfaced and explicitly tracked rather than silently absorbed: Razorpay unconfigured, no admin-verify route for enrollment activation, and zero curriculum content across all tenants.

## 2. Completed This Session

### Phase 1 — Security hardening (local + hosted)

- **Self-role-escalation vulnerability closed** (migration `0034`): `0014`'s blanket `GRANT UPDATE ON public.users TO authenticated` combined with `users_update_policy`'s self-UPDATE branch (`id = current_user_id()`) let any authenticated user set their own `role` to `admin`/`trainer`, which `is_admin()`/`is_trainer()` then trusted system-wide. STEP-0 confirmed nothing legitimately self-edits `public.users` (profile data lives in the separate `profiles` table). Fix: revoked the blanket grant, `users_update_policy` is now admin-gated only. Verified adversarially local + hosted (`dqveqtiypwbgvwromfhd`); migration version sets confirmed byte-identical local↔hosted post-push.
- **Dead RBAC closed**: `requireRole()` in `academy-api` read JWT claims (`app_metadata.role`) that no production mechanism ever populates — `raw_app_meta_data` is always `{}` for real users; the only passing test used a hand-fabricated claim no real login could produce. Every admin/trainer-gated route (certificate issuance, escalation claim/resolve, assessor assignments) was silently unusable by real staff. Fixed to query `is_admin()`/`is_trainer()`/`is_assessor()` DB-authoritative RPCs via the RLS-scoped `dbClient`. Verified with real DB-seeded users, not fabricated claims; 49/49 integration suite passing.

### Phase 2 — Frontend auth infrastructure (FE-D2/C9)

- `@supabase/ssr` + `@supabase/supabase-js` added; server-only Supabase client on TanStack Start's SSR cookie primitives; `isFaculty` resolved server-side in root `beforeLoad` via the same DB-authoritative RPCs the RBAC fix uses (single source of truth, no divergent claim-based path).
- Root-caused and fixed a real bug found during verification: `supabase-js`'s storage key is host-derived (`sb-127-auth-token`), not the `auth-js` default — would have silently broken every real session had it shipped unverified.
- `wrangler.toml`'s committed-secrets anti-pattern (hosted anon key/URL in `[vars]`) caught before any deploy and corrected to `[secrets] required` declarative pattern, matching the system's existing `.env`/`~/.secrets` convention.

### Phase 3 — `/auth` surface

- Corrected a session-start misreading: `/auth` is explicitly exempted from Kombai design review per both `SPEC-FE-001 §4` and the Phase-2 design instructions ("not prototyped by design") — it does not need a design-approval gate, contrary to first assumption.
- Built email/password sign-in/sign-up directly from DS-001 primitives; sign-up → `/onboarding`, sign-in → `/dashboard` per `SPEC-FE-001 §5`. OAuth omitted — no provider configured in `config.toml` — flagged as follow-on rather than shipping dead buttons.
- Verified end-to-end with real GoTrue `signUp()`/`signInWithPassword()` flows, not fabricated sessions.

### Phase 4 — User-provisioning gap (found, then closed local + hosted)

- Discovered that no mechanism creates a `public.users` row on signup — every "new user" verification up to this point in the session had worked only because a `public.users` row was manually inserted as a STEP-0 step, silently masking a real production blocker (any genuine signup would 500 on first profile write with no recovery path).
- Fixed via migration `0035`: `AFTER INSERT ON auth.users` trigger (`handle_new_user`, `SECURITY DEFINER`, `ON CONFLICT DO NOTHING`, default tenant `33333333-3333-4333-8333-333333333333` / role `student`) + `custom_access_token_hook` injecting `tenant_id` into JWT claims at mint time.
- `seed.sql`'s `ON CONFLICT DO NOTHING` fixed in the same commit — would otherwise have let trigger defaults silently override seed's explicit tenant/role on a fresh reset.
- Verified with a genuinely cold signup through the real `/auth` UI — zero manual provisioning, first time all session a "new user" test was fully representative of production behavior.
- Hosted: migration pushed; hook required manual dashboard activation (Authentication → Hooks → Custom Access Token → `public.custom_access_token_hook`) since `config.toml` only governs the local CLI stack — completed by AG, verified live via a real hosted JWT probe showing the `tenant_id` claim firing.
- Flagged, not blocking: probing this surfaced an upstream GoTrue bug (`supabase/auth#1940`) affecting directly-inserted `auth.users` rows with NULL token columns — `seed.sql` already avoids it correctly but undocumented; worth a comment for future fixture authors.

### Phase 5 — Onboarding real submission (cross-repo, additive)

- Found the frontend onboarding UI (AP-S6, adult-professional persona fields) and the backend `profileSchema` (institution/stream/degree/year model, `.strict()`) were built for two different products — zero overlap on several fields.
- Extended `academy-api`'s schema additively (four new optional fields) rather than silently dropping frontend-collected data or deferring the whole surface.
- Wired real `PUT /v1/profile` + `POST /v1/consents`; single consent toggle replaced with three per-purpose toggles (`personalization`, `programme_updates`, `governed_record`) per DPDPA granularity; `governed_record` gates submission, matching the enrollment gate it feeds.
- Hand-ported stopgap typed client (`src/lib/api/client.ts`) established this session — flagged throughout as provisional pending real C1 codegen in `@academy/contracts`.
- Verified via real Playwright-driven browser E2E with actual DB row inspection, not just HTTP status.

### Phase 6 — Enrollment funnel (`/pricing` → `/payment/$enrollmentId`)

- Real tier selection → `POST /v1/enrollments`; 409-duplicate correctly routes to the existing enrollment; 422 gate violations redirect to `/onboarding` with inline reason.
- `/payment/$enrollmentId` shows real enrollment state honestly — explicitly gated "processing being finalized," no fake checkout button, after confirming payment endpoints are backend-blocked (see blockers below).
- Verified with real double-enrollment and gate-violation E2E tests.

### Phase 7 — Dashboard real-data wiring

- KPI row reduced from 4 fabricated cards to 2 real ones (lessons completed — correctly labelled at lesson granularity, not misrepresented as module-level; average mastery, correctly converted from the API's 0–1 scale).
- Streak, time-invested, and recent-activity removed entirely — no backing data source exists (gamification is write-only; no activity-feed table) — not stubbed with fake zeros.
- Course list wired to real `GET /v1/modules`; empty state is the honest, verified-real state for every current tenant.

## 3. Backend Blockers — Tracked, Not Absorbed

1. **Razorpay unconfigured** — `RAZORPAY_KEY_ID`/`KEY_SECRET`/`WEBHOOK_SECRET` absent from all env files; payment/verify/webhook endpoints 500.
2. **No admin-verify route** — spec describes `POST /v1/admin/payments/{id}/verify`; does not exist in code. Only activator toward `active` status is the Razorpay webhook (`service_role`), moot without (1). No student-facing path exists at all.
3. **Curriculum seeding absent** — `modules`/`lessons` tables empty across all three tenants. `GET /v1/modules` returns `[]` for every user regardless of enrollment status. Blocks Dashboard, Progress, Module/Lesson, Assessment from ever showing populated-state data until content is authored — a content/seeding gap, not a code gap.

## 4. Decisions Locked This Session

- **Provisioning defaults**: new self-serve signups get `tenant_id = 33333333-3333-4333-8333-333333333333` (MindFleet Academy, the real B2C tenant) and `role = 'student'` automatically. Staff roles (trainer/admin/assessor) remain manually provisioned — this mechanism is specifically for self-serve B2C signup, not general user management.
- **Frontend typed-client strategy**: continue hand-porting stopgap types from `academy-api/src/types/contracts.ts` screen-by-screen rather than blocking all further wiring on standing up full C1 OpenAPI codegen in `@academy/contracts` first — codegen is real, separate, larger scope, tracked as a follow-on, not a gate.
- **Curriculum-empty tradeoff**: continue wiring remaining screens against structurally-real endpoints even though most will only be verifiable in empty-state until content exists — the wiring work is real and independent of the content gap; pausing engineering to wait on content authoring was explicitly rejected as the wrong sequencing.
- **`supabase db push` discipline**: flagged for standing default to `--local` going forward given two incidents this session of hosted being touched (one deliberate, one accidental) — not yet formally adopted as a rule, needs Founder confirmation.

## 5. State at Session Close

- **Repos touched:** `academy-platform` (2 migrations, local+hosted), `academy-api` (RBAC fix, schema extension), `academy-frontend` (7 commits: FE-D2/C9, wrangler secrets, `/auth`, onboarding, pricing/payment, dashboard, E2E script cleanup).
- **Frontend completion (functional, not visual):** 5 of ~24 screens now genuinely real end-to-end (`/auth`, `/onboarding`, `/pricing`, `/payment/$enrollmentId`, `/dashboard`); remainder still placeholder, unblocked but untouched.
- **Working tree:** clean at `academy-frontend` HEAD `3bd2a47`.
- **Session paused mid-discovery**: STEP-0 packet for `/progress` screen issued but not executed — no code changes in flight, safe stopping point.

## Next session should open with

`/progress` screen wiring (STEP-0 discovery already drafted, needs execution) is the queued next step, following the same dependency logic as Dashboard. Alternatively: curriculum-seeding (blocker #3) may be worth addressing first if AG wants populated-state verification on the next several screens rather than continued empty-state-only proof. Founder ruling needed on `supabase db push --local`-by-default discipline.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-08-15 | Initial recap. Session AP-S7: closed self-role-escalation (0034) and dead-RBAC security defects local+hosted; built FE-D2/C9 auth infrastructure; corrected `/auth` design-gate misreading and built the surface; closed a real user-provisioning gap (0035, local+hosted, AG-completed hosted hook activation verified via live JWT probe); wired onboarding, pricing/payment enrollment funnel, and dashboard to real backend data with honest empty/gated states; surfaced three tracked backend blockers (Razorpay, admin-verify route, curriculum seeding) without absorbing them into "done." Session paused before Progress screen. | ctopod (Engineering) |