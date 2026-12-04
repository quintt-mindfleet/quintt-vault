---
title: "Academy Tech PMO — Platform agent handoff"
type: vertical-kb
status: draft
version: v0.1
related: ["[[academy-tech-pmo-epic-sprint-task-plan-v0.1]]", "[[academy-tech-pmo-authoring-and-delivery-register-v0.1]]", "[[academy-tech-pmo-executive-dashboard-v0.1]]"]
tags: [academy, tech-pmo, handoff, platform, draft]
---

# Academy Platform agent handoff

> **Purpose:** resume Platform work with a new coding-agent instance without losing decisions. This is the handoff required by the plan's agent-switch rule. It contains no credentials, passwords, or environment values. The plan remains the single task-status sequence.

## 1. Scope of this handoff

- **Repository:** Platform only. The Mac path is `/Users/ag/AG Folder/Quintuple/Devlopment/Repositories/In-house/Quint-Academy/quint-academy-platform`. Remote: `quintt-ai/quint-academy-platform`, branch `main`.
- **Infra repository:** separate agent instance. No infra task is active. Do not start infra work from this handoff.
- **Working model (Founder direction, 2026-12-03):**
  - Development is still at the start. It is local-only in posture: no deploy, no AWS services, no real users or data. GitHub hosts the repositories, but the work is treated as local development.
  - No clones. Each repository has one long-running working branch per Arena 2 instance, kept open for the whole development: Platform (`quintt-ai/quint-academy-platform`) uses `arena/4250bc0b-quint-academy-platform`; Infra uses its own instance branch, likewise kept open. Work is pushed to that branch and merged into `main` as and when required. No other branches are created.
  - `main` is the complete development baseline. Branch protection and branch-based development start only after Academy development is complete, by Founder decision.
  - This Arena account (vault) plans, writes prompts and verifies evidence. It does not access the Mac or GitHub code directly.
  - The Arena 2 instance implements. Its session may be bound to its own branch; if so, it must report that and wait for direction, not switch branches on its own.
- **Database-backed checks (open, under discussion):** the canonical local Postgres is on the Founder's Mac and is not reachable from outside. Options under discussion: (a) the Founder runs `pnpm test:local` on the Mac and reports output; (b) the implementer runs a disposable Postgres 16 inside its own sandbox, for example the npm package `embedded-postgres`, with synthetic credentials only; (c) exposing the Mac database to a remote host is not recommended. Until decided, the Arena 2 instance runs non-database checks and reports which database checks are pending.

## 2. Repository state at handoff

| Item | Value |
|---|---|
| Platform HEAD on `origin/main` | `49a3057` (T04) |
| Previous baseline | `e2a5a8b` (T23 scaffold) |
| Infra | `cc018af` on `main`, read-only, untouched |
| Working tree | Expected clean. Confirm before any action. |

## 3. Task state

| Task | Status | Evidence level | Notes |
|---|---|---|---|
| T01 local configuration | Complete at approved scope | User-reported | Existing `quint-academy-postgres` reused by Founder decision. Stop/restart check passed. Provenance timestamps consistent. |
| T02 repository baselines | Complete at read-only scope | User-reported | Both repos matched, remotes without embedded credentials, env files ignored. Push permission untested. |
| T03 toolchain and lockfile | Complete at toolchain scope | User-reported | Frozen install from `pnpm-lock.yaml`. MPL-2.0 accepted for two build-time packages (see §5). |
| T04 test isolation, guarded reset, fixtures | **Complete.** Commit `49a3057` on `main`. Arena 2 git-history review passed all §4 checks. | Mac runs user-reported; review done on a fresh clone. |
| T05 identity and sessions | **Final sandbox commit `ccdfc70`** (atomic attempt limit verified by a 12-way concurrency test; 18 files / 60 tests passing in sandbox, toolchain test excluded). **Mac gate attempt 1 on `ccdfc70`: not passed.** `db:reset:local` ran. Both `test:local` runs were refused by the environment guard (`AWS_DEFAULT_PROFILE`, `AWS_REGION` set in the shell), so no tests ran. Typecheck printed no diagnostics; its exit code was not reported. **Next: unset the AWS variables in the test shell and rerun the gate. Do not edit the guard.** Migration 0011 application not yet confirmed. Earlier: sandbox fix committed `f18bc16` (attempt limit, `.env.example` cleanup, explicit `ACADEMY_PGDATABASE`, RLS note). 18 files / 59 tests passing in sandbox. Next: atomicity and concurrency check on the attempt limit, then the Mac gate. Earlier note: **implemented in sandbox, follow-up pending.** Commit `21b6a1f` on `arena/4250bc0b-quint-academy-platform`: 18 files / 55 tests passing on sandbox PostgreSQL 16 (beta binary) and Node 22; toolchain test excluded. Follow-up required before the Mac gate: attempt limit on codes, `.env.example` cleanup, explicit `ACADEMY_PGDATABASE`. Then the Mac gate (`pnpm test:local` on Node 26.14.0). | Scope: `academy-tech-pmo-t05-identity-scope-v0.1.md` v0.2. Mac gate not yet run. |

## 4. Open T04 check (first action for the new instance)

Two items were not confirmed before the handoff:

1. **`postgres-roles.test.ts` pool ordering.** The `...testDatabase()` spread replaces host, port and database lines. Confirm that the role-specific `user:` key comes **after** the spread, so the role still applies. A `user:` key after the spread overrides the spread's user and is expected. The defect to rule out is a spread placed **after** a role-specific `user:`, which would silently replace the role with `academy_migrator`.
2. **Per-file `user:` count, before and after, for the 18 integration files.** One spread site has no explicit `user:` removal. Confirm that its user value still comes from the same source. Any file whose after-count exceeds its before-count stops the check.

Run only these read-only checks. Do not commit, push or change files until both are confirmed. If either fails, report the exact lines and stop. Arena will decide the fix.

## 5. Decisions in force

- **Academy development database:** `quint-academy-postgres` (compose project `quint-academy-local`, port 5433, volume `quint-academy-pg-data`) is the dedicated local database. Keep it. Do not remove it.
- **`academy` database:** not used by tests. Earlier test runs truncated it, so its contents are treated as test residue. Do not drop, reset or migrate it.
- **Test database:** `academy_test` only. Selected by `ACADEMY_TEST_PGDATABASE`. The test helper refuses `academy`, `postgres` and template databases.
- **Reset rule:** the reset script may drop and recreate `academy_test` only. Never run `docker compose down`, any `-v` option, volume removal, prune, or container removal.
- **Node and package manager:** pin Node 26.14.0 via `$NVM_DIR/versions/node/v26.14.0/bin` on `PATH` in every shell. Use Corepack pnpm 11.5.2. Do not use the global Node 24 pnpm. Global pnpm symlink left unchanged for now; revisit at a later toolchain review.
- **Licences:** permissive licences accepted. MPL-2.0 accepted for `lightningcss` and `lightningcss-darwin-x64` as unmodified build-time tooling. Any other flagged licence stops the gate for Founder review.
- **Install policy:** dependency installs from the lockfile are within the approved task. System tool installs need explicit confirmation from the Founder.
- **Branch policy:** Platform commits land directly on `main`. Commit only after every check for the task passes.
- **Secrets:** never print, commit or paste values from `.env`, `.env.local` or any password variable. Variable names only.
- **Shell variables:** the `AWS_*`, `PROD`, `SMTP_`, `SENDGRID`, `RESEND` and `STRIPE_` guard blocks test runs when those variables are non-empty. Clear them in the shell for local test runs; do not weaken the guard.
- **Outbound services:** none are implemented yet. Simulators are added by the task that introduces each adapter, starting at T05 (identity simulator).

## 6. Forbidden actions (unchanged)

- Touching `quint-academy-infra`.
- Touching any `supabase_*` container or volume, port 54422, or the MindFleet Academy legacy folder.
- Connecting to, resetting, migrating or truncating `academy`.
- Changing any test assertion, test name, SQL statement or fixture unless the task explicitly authorises it.
- Using real learner, payment or production data, or any AWS or production resource.
- Pushing to any branch other than `main`, or creating branches or PRs unless the Founder directs it.

## 7. Working method

1. In the existing Platform workspace on `main` (commit `49a3057` or later; no clones, no new branches), run the open §4 checks read-only and report full output. The `postgres-roles` ordering check needs the file contents, not the database.
2. If both pass, record T04 complete in the plan, dashboard and register (Arena will do this).
3. Arena scopes T05 (direct registration, login, session, verification and recovery, with the local identity simulator). Wait for that scope before changing code.
4. For each task: Arena writes a bounded prompt, the Arena 2 Platform instance implements it on GitHub and reports full output, and Arena verifies the evidence before the plan is updated. Database-backed checks run on the Mac, through the Founder, with full output reported back.

## 8. Reporting format

Every report includes, in order:
- Repository hash and `git status -sb` before and after.
- Each command, its exit code and its summary line.
- Files created or changed, with paths.
- Any unexpected result, with the full evidence.
- Commit hash and push result, or the reason for not committing.

## 9. Stop conditions

Stop and report without committing if:
- Any check connects to a database other than `academy_test` in a test or reset.
- Any test assertion, test name, SQL statement or fixture changes without authorisation.
- A licence outside the approved list appears.
- A required check cannot run because of an environment or usage limit. Report the last completed step.
- The tree is not clean at the start of a task.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| v0.1 | Created the Platform agent handoff after T04 commit `49a3057`, for a switch to a new Platform instance. | Draft handoff. T04 final checks remain open; no T05 scope approved yet. |
