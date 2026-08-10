---
title: "Academy Platform Engineering — Session AP-S2 (2026-08-10/11 Schema-Drift Sweep)"
type: session-recap
status: living
version: v1.0
last_updated: 2026-08-11
owner: ctopod (Engineering)
classification: Internal
vault_path: "Quintuple-KB/07_Operations/Session-Summaries/Academy-Platform-Engineering/Academy-Platform-Engineering-Session-AP-S2-2026-08-10.md"
session_id: AP-S2
session_dates: "2026-08-10 to 2026-08-11 (single continuous session, crossed midnight)"
tags: [session-recap, academy-platform, engineering, ctopod, rls, schema-drift, consent-model, certificates, gamification, decision-log]
related:
  - "[[Academy-Platform-Engineering-Session-AP-S1-2026-08-09]]"
  - "[[Academy-Platform-Data-Model-and-RLS-v1.0]]"
  - "[[Academy-Platform-ADR-P002-Vector-Store-v1.0]]"
  - "[[D-2026-08-10-Academy-DPDPA-Consent-Model]]"
---

# Academy Platform Engineering — Session AP-S2 (2026-08-10/11 Schema-Drift Sweep)

**Session ID:** AP-S2 (continues the `07_Operations/Session-Summaries/Academy-Platform-Engineering/` series opened by AP-S1; the S-{n} vs AP-S{n} numbering-convention question raised in AP-S1 remains open — Founder/Brain to rule).

**Date:** 2026-08-10, running past midnight into 2026-08-11.
**Role:** Engineering / ctopod.

> Session summary: root-cause discovery revealed the entire `academy-api` backend was written against a **ghost schema** (`academy-api/scripts/rebuild-schema.ts` / `force-rebuild-schema.ts`) that never matched `academy-platform`'s real migrations. Ten independent drift instances were found and fixed this session, each following the same discipline: STEP-0 read-only discovery → design decision where needed (escalated when it touched compliance or product scope) → assert-gated write → adversarial/HTTP verification → commit → push. Two governance-critical defects (RLS fully bypassed; the AGF Rule 1 audit trail permanently failing closed) were fixed early and are the most consequential outcomes. All work is pushed; nothing is stuck local.

---

## 1. SHIPPED — 23 commits across 3 repos, all pushed, all verified

### 1.1 `academy-platform` (13 commits, migrations 0014–0025)

| Commit | Migration | What |
|---|---|---|
| `40956b7` | 0014 | Write grants to `authenticated`, scoped exactly to policy-verb map (closed the gap where every write-policy was grant-dead) |
| `3a87c31` | 0015 | `service_role` full privileges restored (was silently missing, blocking ingestion) |
| `9eec494` | — | Nomic embedding endpoint made configurable (`NOMIC_API_URL`) — `api.nomic.ai` network-blocked, `api-atlas.nomic.ai` confirmed genuine via Nomic's own docs |
| `d358be7` | 0016 | `progress.mastery` boolean → `mastery_pct` numeric (0–1, 0.95 gate); status enum widened to 3-state |
| `a7c3fd0` | 0017 | `module_progress` aggregation view, `security_invoker`-correct (RLS-verified through the view) |
| `b0cf13d` | 0018 | `assessment_attempts` table created — never existed, was silently breaking every mastery write |
| `2abbac5` | 0019 | `modules.description` + `lessons.content` added (frontend contract required both, neither existed) |
| `f4f695d` | 0020 | `consent_events` append-only ledger — **Decision D-2026-08-10** (see §4) |
| `7ed840f` | 0021 | `profiles.onboarding_data` jsonb (11 collected onboarding fields preserved, previously discarded) |
| `0df7a8e` | 0022 | `enrollments`+`payments` extended for self-serve purchase flow — **Option C hybrid decision** (see §4) |
| `9544ce7` | 0023, 0024 | `certificates` re-mapped to `enrollment_id`; **`is_admin()`/`is_trainer()` RLS recursion bug fixed** (pre-existing since migration 0011, found via scenario testing — see §3) |
| `80f9067` | 0025 | `gamification` points-ledger → event-stream shape (matches code/API contract/Blueprint D4 design) |

### 1.2 `academy-api` (11 commits)

| Commit | What |
|---|---|
| `2f92b65` | RLS made genuinely live — role switch to `authenticated`, full JWT claims blob, synthetic tenant fallback removed |
| `430cac0` | `progress` renamed to lesson-grain throughout; `*100` scale bug removed |
| `054f22e` | `AssessmentRepository` fixed to real `lesson_id` FK (was querying nonexistent `chapter_id`); mastery envelope unified |
| `9dce5e4` | `write-isolation.spec.ts` fixture updated to 3-state status enum |
| `c37a435` | `ModuleRepository` fixed to real columns; new `GET /v1/lessons/:id` route |
| `a697829` | `audit_log` wired to the real table; **ghost-schema scripts deleted** (`rebuild-schema.ts`, `force-rebuild-schema.ts` — root cause of the whole sweep) |
| `532d527` | `consents` rewired to `consent_events`, `consent_type`→`purpose` |
| `29e2437` | `ProfileRepository` rewritten against live `profiles` (closed a latent frontend crash — `dashboard.tsx` expected `{name, email}`, API returned neither) |
| `031a3f8` | `enrollments`/`payments` rewired to live columns; `verifyPayment` resolves amount/payee from the pending claim rather than trusting caller input |
| `f3ee126` | Certificate foundations auto-issuance + admin manual path; fixed `AssessmentRepository.getItemsByLessonId`'s grading-shape mapping (mastery could never reach the 0.95 gate before this) |
| `5528392` | `GamificationService` wired to the real `gamification` table (was silently 500ing every `/v1/events` call, blocking the Trophy.so integration entirely) |

### 1.3 `academy-tutor` (1 commit)

| Commit | What |
|---|---|
| `98ccbd6` | Nomic embedding endpoint made configurable, mirrors the `academy-platform` ingest-side fix |

### 1.4 Final repo state — all synced, zero ahead-of-remote

| Repo | HEAD |
|---|---|
| `academy-platform` | `80f9067` |
| `academy-api` | `5528392` |
| `academy-tutor` | `98ccbd6` |

---

## 2. PROVEN (not assumed) — verification standard held throughout

Every fix in §1 was verified by real writes against the live local DB, RLS-gated role-switch tests (`SET LOCAL ROLE authenticated` + claims), and/or real HTTP round-trips through the actual API — never by trusting that code "looked right." Specific adversarial proofs delivered this session:

- Cross-tenant write isolation (RLS) — proven per table, not assumed from policy text alone
- `security_invoker` view correctness — `postgres` vs `authenticated`-with-claims produce identical results through `module_progress`
- Payment idempotency — `ON CONFLICT` + unique index tested for actual double-delivery protection, not just presence of the constraint
- Certificate auto-issuance — partial completion correctly blocks issuance; full completion correctly triggers it; practitioner/builder correctly never auto-issue
- Gamification PII stripping — all 8 PII fields verified stripped from stored payloads, not spot-checked
- `is_admin()`/`is_trainer()` recursion — root-caused via reproducible bisection (heap order, planner dependency), not patched blind

---

## 3. KEY FINDING — root cause of the entire sweep

`academy-api/scripts/rebuild-schema.ts` and `force-rebuild-schema.ts` defined a **parallel ghost schema** — `audit_logs`, `consents`, `student_profile`, `student_signals`, `gamification_events`, plus invented columns on `modules`/`lessons`/`progress`/`enrollments`/`payments`/`certificates` — that several repositories were written against. These scripts were confirmed dead (no CI, no `package.json` script, no source reference) and **deleted** as part of the `audit_log` fix (commit `a697829`), removing the mechanism that could have silently reintroduced this drift.

**Secondary finding, not part of the original census:** `is_admin()`/`is_trainer()` (both defined in migration 0001) query `public.users` under RLS, and `users_select_policy` itself calls those same helpers — a self-referential loop that only manifests when a same-tenant admin/trainer row coexists with a denied write attempt (realistic in any populated tenant, invisible in single-user test fixtures). Fixed via `SECURITY DEFINER` on both helpers (migration 0024) — standard pattern, since they only ever check the caller's own row.

**Methodology gap identified and corrected mid-session:** the original five-table census (audit_log, consents, profiles, signals, gamification) only caught table-*name* mismatches. It missed cases where the table name is correct but columns are wrong — `enrollments` and `certificates` were both discovered this way, only surfacing during verification of adjacent fixes. Worth remembering for any future sweep: table-name grep is necessary but not sufficient.

---

## 4. DECISIONS LOCKED THIS SESSION

- **D-2026-08-10 (consent model):** `consent_events` append-only event ledger — `purpose`/`action`/`policy_version`, `controller` hardcoded `'Quintuple'` (no institution branch, Academy B2C only). Chosen over the live boolean `dpdpa_consents` shape because the enrollment/signal gating code already assumed latest-action-per-purpose semantics, matching DPDPA's withdrawal-right and audit-trail expectations. DPDPA/Counsel review remains scheduled at Launch Gate LG-3 per the Programme Charter — this was confirmed as the build-now decision, not provisional.
- **Wider audience clarification:** confirmed as adult-professional expansion (students, working professionals, jobseekers, business owners, AI-curious parties) — **not** minors. This resolves the ADR-P001 ambiguity flagged in AP-S1's headsup to Strategy & Capital: ADR-P001's 18+-only scoping stays as-is, no minors ruling is forced. A separate open question — whether onboarding should collect an explicit audience-segment field for these five personas — was deliberately deferred; `onboarding_data` (jsonb, schemaless) already accommodates capturing this loosely without a schema decision.
- **Enrollments/payments model (Option C hybrid):** extended the live admin-granted-membership lifecycle rather than replacing it with the code's pure self-serve model — added `program`, widened `status` to include `pending_payment`, added student self-INSERT RLS policies. Preserves `suspended`/`enrolled` states the code never had; matches what's actually shipped (a real self-serve paywall, confirmed via frontend `payment.tsx`).
- **Certificates issuance scope:** foundations auto-issues (module-completion-gated, computable today); practitioner/builder require an admin-manual `POST /v1/certificates/:enrollmentId/issue` endpoint instead of a grading-pipeline auto-trigger, because no accept/pass signal, no assessor role, and no grading persistence exist yet (see §5).
- **Gamification model:** extended the live points-ledger table to an event-stream shape (`event_type`/`payload`), matching the code/contract/Blueprint D4 design rather than the reverse — table was a pure write-sink with no existing reader to break.

---

## 5. STILL OPEN / NOT DONE — the pending queue, ordered by what surfaced most recently

1. **Capstone ghost-column bug** — `POST /v1/capstone` still 500s. `AssessmentRepository.appendCapstoneSubmission` writes `user_id`/`content_ref`/`ai_use_disclosure`; live `capstone_submissions` has `student_id`/`rubric_id`/`artifact_url`. Same drift class as everything fixed this session; discovered as a side effect of the certificates practitioner-path investigation, not yet fixed.
2. **Capstone/viva grading pipeline** — genuine new feature, not a fix. No `status`/grade/score column exists on `capstone_submissions` or `viva_records`; no assessor role exists in the `users.role` CHECK (`student`/`trainer`/`admin` only); `viva_records` has no INSERT policy for any role. Canon (vault UX docs) confirms human-assessor scoring against a rubric, not an automated threshold — needs its own design pass (status columns, assessor role/identity, grading endpoint, RLS for the new writes) before practitioner certificates can ever auto-issue.
3. **Contract-test harness** — `devops/contract-tests/` remains outside `vitest.config.ts`'s default `include`. `tenant-isolation.spec.ts` and `apparatus-leakage.spec.ts` have never run under CI's own command; this session's new specs (`write-isolation.spec.ts`) were run via explicit invocation as a workaround, not a fix. ADR P-006's "drift fails the build" gate remains unenforced.
4. **Nomic API key rotation** — flagged mid-session (key touched more shell/transcript surfaces than intended during troubleshooting). Deliberately deferred per your own call: one-shot rotation before cloud deployment, not urgent pre-launch.
5. **Frontend reconciliation** — not touched this session at all. Specific known gaps: certificate/gamification frontend pages are still fully stub-driven and expect richer shapes than the real API now returns (e.g. the stub certificate shape has `shieldLevel`/`competencyDetails`/`assessorName` — the real API returns `program`/`issued_at`/`verify_code` only); `dashboard.tsx` calls a `GET /v1/enrollments` collection endpoint that doesn't exist (only `GET /v1/enrollments/:id` does); the hardcoded `/chapters/WS-T1-S01.md` static fetch in the lesson route bypasses the now-working `/v1/lessons/:id` API entirely.
6. **`ModuleRepository`-adjacent leftovers** — the frontend's `/v1/modules` and `/v1/lessons/{id}` contracts were satisfied this session, but `academy-frontend/src/lib/api/contracts.ts` still only declares 4 paths total (`/v1/profile`, `/v1/modules`, `/v1/modules/{id}`, `/v1/lessons/{id}`) — every other endpoint fixed this session (`enrollments`, `payments`, `consents`, `events`, `certificates`) is called from the frontend via loose/untyped `as any` calls, not through the typed client. Worth a frontend contracts-file update pass at some point, not urgent.

---

## 6. FOR NEXT SESSION

- **Immediate action requested by AG:** update this vault's PMO tracking to reflect §1 (shipped) and §5 (pending) accurately — the canon registers for `academy-api`/`academy-platform`/`academy-tutor` predate this entire session and will read as stale against actual `git log` state until reconciled.
- **Resume point:** open with STEP-0 discovery on item 1 (capstone ghost-column bug) — same table-name/column drift pattern as everything closed this session, likely the fastest remaining fix. Item 2 (grading pipeline) is a real design conversation, not a quick fix — expect a scoping decision similar to the consent-model or enrollments-model calls made this session.
- **Do not re-litigate:** the ghost-schema-script root cause is closed (scripts deleted); the RLS-recursion bug is closed (SECURITY DEFINER applied); do not reopen either without new evidence.

---

## 7. KEY LEARNINGS & PRINCIPLES (session-specific, additive to AP-S1's list)

- **A table-name census is necessary but not sufficient.** Column-level drift can hide behind a correct table name — `enrollments` and `certificates` both slipped past the original five-table sweep for exactly this reason. Any future systemic sweep should check columns, not just table existence, from the start.
- **Ghost/ephemeral bootstrap scripts are a real drift vector.** `rebuild-schema.ts`/`force-rebuild-schema.ts` let the API repositories "work" against a schema that diverged from the real migrations for an unknown but clearly extended period. Any future onboarding/setup script that creates schema outside the migrations directory should be treated as a standing risk, not a convenience.
- **RLS recursion bugs are data-shape-dependent, not code-review-catchable.** The `is_admin()`/`is_trainer()` loop only manifested with a specific multi-user fixture shape (a same-tenant admin coexisting with a denied write). Single-user test fixtures — the kind that get written first, by default — will not catch this class of bug. Worth deliberately fixturing multi-role tenants in future RLS test design.
- **`ON CONFLICT DO NOTHING` can silently preserve stale fixture state across debug sessions**, producing confusing RLS-visibility symptoms that look like a security bug but are actually leftover data from an earlier, differently-shaped insert. When debugging RLS visibility, verify the underlying row's actual foreign keys before suspecting the policy.
- **Every write path this session that "looked done" and wasn't got caught by real verification, not code review**: the module-progress vacuous-truth gap (a single completed lesson could mark a whole module done — caught by hardening the certificate service's own query rather than trusting the view), the partial-PUT onboarding-data wipe (zod `.default([])` firing on every request — caught by an actual partial-update HTTP test), and the assessment grading-shape bug (mastery could never reach 0.95 — caught because certificate auto-issuance needed grading to actually work, not just compile).

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-08-11 | Session recap authored covering AP-S2 (2026-08-10/11): 23 commits across 3 repos closing 10 independent schema-drift fixes plus the pre-existing RLS-recursion bug; root cause (ghost-schema bootstrap scripts) identified and removed; consent model, enrollments/payments model, and certificate-issuance scope decisions logged; wider-audience/ADR-P001 ambiguity resolved; pending queue (capstone bug, grading pipeline, contract-test harness, frontend reconciliation) recorded for next session. | ctopod (Engineering) |
