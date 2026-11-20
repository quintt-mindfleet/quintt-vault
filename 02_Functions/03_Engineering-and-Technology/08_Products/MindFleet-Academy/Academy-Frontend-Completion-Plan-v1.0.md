---
title: "Academy Frontend Completion Plan"
type: plan
status: superseded-for-current-delivery
version: v1.2
last_updated: 2026-11-13
owner: "Anand Ganesan (Founder)"
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, masterpod, pmopod, engineer]
related:
  - "[[academy-platform-completion-tracker]]"
  - "[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]"
  - "[[Academy-Programme-Catalogue-v1.0]]"
  - "[[Academy-Delivery-Roadmap-2026-Q4-v1.0]]"
  - "[[AWS-Activate-Credit-and-Supabase-Migration-v1.0]]"
  - "[[vault-renaming-and-organisation-plan-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/08_Products/MindFleet-Academy/Academy-Frontend-Completion-Plan-v1.0.md"
tags: [academy, frontend, fde, branding, redesign, deferred, plan]
---

# Academy Frontend Completion Plan

> **Current-state pointer — 13 Nov 2026.** This document retains earlier frontend scope and sequencing;
> it is not a current implementation or release authority. The governing AWS-only MVP and
> production-live acceptance record is `[[Quintuple-Academy-Completion-and-Production-Live-Plan-v1.0]]`.
> Frontend redesign and non-gate Analytics/Insights/Skills/certificate-summary/streak/recommendation work
> remain frozen until MVP launch.
>
> **Active constraints superseding older alternatives below.** FDE is delivered AWS-hosted but executed
> only in browser-local Pyodide and a separate TypeScript Worker. There is no server-side runner,
> server code execution, server grading, server-verified correctness, assessment completion, viva or
> certificate completion from a local run. A successful local run plus the required evidence can advance
> only guarded practice progress. FDE write QA is fail-closed except for the dedicated Cognito learner,
> QA tenant and exact mapped activities. Cognito is invite/password-reset only; browser QA is restricted
> to HTTPS API/Cognito access, not direct database, service-role or broad production access.
>
> Platform PR #33/PR #34 at `academy-platform/main`
> `d15dcba2ff3bd477d099fea540ca5d2566600245` is source-only completion of the canonical schema-1
> execution/safety contract. It is not a frontend release, FDE acceptance, deployment, cutover or
> authorization for AWS/production/database/secrets access.

## 1. Purpose and the locked sequence

This document consolidates everything still owed on the **academy frontend** into one scope
note, so the frontend can be completed in one pass at the end. It is **not** authorisation to
start frontend work.

**Locked sequence (Founder, 2026-10-29): backend, DB and platform work first; the frontend
finishes last.** The frontend is the surface; it is judged against the backend, the database
and the platform behaviour. Building it before the backend lands means reworking it twice.

Order of the remaining programme, frontend excluded until the items in §7 are done:

1. **N-587** — SES + SNS setup (email + OTP on AWS; [[BUILD-AWS-014-ses-sns-setup-v1.0]]). Lands **before** the cutover so the decommission has no gap.
2. **N-576** — RDS cutover (Supabase → AWS RDS; one event per D32), carrying the Supabase Auth + Resend decommission.
3. **N-582** — in-app gateway features (rate limiting, then virtual keys/budgets, model routing last).
4. **N-577–N-579** — TTS: live voice tutor on the GPU box, batch voiceover of WS-T1 S01–S10 (EN+TA), new S3 bucket + `lesson_voiceovers` schema.
5. **Backend hardening** — the 13 PILOT-GATE rows, INC-001, the FDE content pack as a real DB-backed pack, FDE reindex into the tutor corpus.
6. **Frontend** — everything in §2–§6 of this plan.

## 2. FDE code-writing and compilation — integrate the run functions first

The **FDE (Forward Deployed Engineer)** programme requires learners to **write code and compile
it**. The FDE canon already records the execution environment: chapters carry
`sandbox_required: pyodide` (e.g. `F1.1.1_Python-as-an-Integration-Language.md`), i.e. Python run
in the browser via WebAssembly. The frontend therefore needs the code-run function integrated
**before** the redesign, because the FDE experience is meaningless without it.

Required functions (to be sized and sequenced against the backend):

| Function | What it is | Constraint / decision |
|---|---|---|
| Code editor | Learner-facing editor for Python (FDE canon) and TypeScript/JSON contracts (`F1.1.2`) | Reuse the existing design tokens; no new toolchain unless justified |
| Compile / run | Execute learner code and return output | Canon default = **pyodide, in-browser** (`sandbox_required: pyodide`); a server-side runner (Docker/Firecracker/Lambda) is the alternative and is a platform decision — pyodide keeps the surface client-side and cost-free, server-side keeps the runtime controlled and language-agnostic |
| Output capture | stdout / stderr / result object returned to the learner UI | Contract must match the FDE mastery-bank assessment shape |
| Grading integration | Feed the run result into the FDE assessment/mastery path | FDE content pack is currently static JSON (`fde-syllabus.ts`); the pack becomes DB-backed in backend hardening, then this hooks to it |
| Failure isolation | A learner's run must not touch the tutor corpus, the RLS boundary or other tenants | RLS + tenant scoping are backend concerns; the runner must not bypass them |

**Gate:** the FDE content pack as a real DB-backed pack (backend hardening) lands before the
grading integration. The editor + run functions are the first frontend build, not the last.

## 3. Branding changes (from the vault renaming plan)

The Founder has approved a vault-wide naming change; the learner-facing frontend inherits the
**current-name** column of the mapping. See
`07_Operations/Project-Tracking/vault-renaming-and-organisation-plan-v1.0.md` for the full
governed plan (it is on hold for the vault itself and does **not** authorise any folder move).

| Former product name | Current name | Frontend applies |
|---|---|---|
| MindFleet Academy (programme) | **AI Governance** | Programme title, tile, certificate, enrolment copy |
| MindFleet Academy Platform (platform) | **Academy** | Product / platform name in chrome, headers, footer |
| Edu OS | **Campus** | Any learner-facing "Edu OS" wording |
| Distributor OS | **Distribution** | Any learner-facing "Distributor OS" wording |

Rules carried over from the renaming plan:

- **Historical documents keep historical wording** — do not silently rewrite history. The
  frontend shows current names; archive copy stays as-is.
- The **vertical folders are read-only** per `AGENTS.md`, so the branding change **lands as a
  frontend change** (copy + design tokens), not as an edit to the vertical documents. The
  palette correction is already specified this way: N-78 records that the brand primary
  `#9B6FC4` (Royal Amethyst 500) and signal blue `#3B82F6` are absent from
  `Design-System.md` v0.3 and must land as **frontend tokens**, not vertical-doc edits.
- Use "formerly known as" copy where a learner may know the old name.

## 4. Frontend redesign — the deferred Phase 3 surface

Consolidated from the tracker and the catalogue's Phase 3. These are the redesign items the
Founder has been shown; they are **deferred** until §7 is done.

| Ref | Item | State |
|---|---|---|
| N-69 | B1 shell fixes — watermark overlay layering, content column width, role-scope the learner sidebar | OPEN |
| N-70 | B7 demo seed data — 3 colleges, rosters, enrolments, 5 completed lessons, 1 issued certificate (without it every redesign is judged against an empty screen) | OPEN |
| N-71 | B2 catalogue redesign — replace three identical locked tiles, active-programme card carries the page, mastery map replaces the 4px progress bar | OPEN |
| N-72 | B4 governance diagrams — decision-rights tree, risk classification flow, escalation ladder, audit chain (hand-authored SVG in React) | OPEN |
| N-73 | B3/B5/B6 — lesson experience, certificate reveal with verification page, motion system | OPEN |
| N-74 | C1 interactive labs (4–8 weeks, post-demo) | NOT STARTED |
| N-75 | C2 text-to-speech and speech-to-text (2–3 weeks, post-demo) | NOT STARTED |
| N-77 | Apply the official Quintuple palette — Platinum 50 ground, Amethyst 500 primary, Topaz 500 action (fill only), Verdant/Crimson/blue as state | OPEN |
| N-78 | Land `#9B6FC4` and `#3B82F6` as frontend tokens | OPEN |
| Catalogue §5 Phase 3 | Lesson-module redesign, name-recording flow, branching audio, hi/ta voiceover, CloudFront for audio | DEFERRED |

## 5. Auth and verification (Amazon Cognito + Amazon SNS OTP)

The RDS cutover decommissions Supabase Auth and Resend. Auth moves to **Amazon Cognito** and
mobile verification to **Amazon SNS OTP** — both are frontend surfaces:

| Function | What it is | Constraint / decision |
|---|---|---|
| Cognito auth flow | Login, sign-up, session, password reset, MFA for admins | Replaces Supabase Auth. The frontend implements the Cognito auth flow (N-584); existing users migrate in the cutover. |
| Onboarding phone verification | Mobile-number field with an SNS OTP before account creation | Replaces the current Supabase OTP path (N-586). The learner enters a mobile number on the onboarding screen and must verify it before the account is created. |
| Email receipts | Transactional email (verify, reset, certificate) | Amazon SES (N-585). Frontend templates and links point at the new SES sender. |

**Sequencing:** the Cognito flow and the SNS OTP onboarding are part of the frontend pass. SES +
SNS OTP land **ahead** of the cutover (N-587); the Cognito pool lands in the cutover (N-584), so
the frontend builds against them after N-576.

## 6. Immediate small frontend items (do not lose)

These are small and independent of the redesign; they can move earlier than §4.

- **N-583** — point `VITE_TUTOR_URL` at `https://learn.quintt.co.in/tutor`, rebuild + redeploy the
  frontend, verify the browser flow (login → tutor turn → citations render). The API's
  `ACADEMY_TUTOR_URL` (`http://tutor:3001`) is already correct on the box.
- **B-13** — frontend repo has no CI workflow and no lint script (typecheck and build are manual).
- **B-14** — frontend Dockerfile uses `pnpm@latest` and an unpinned Node via corepack; pin versions.
- **B-19** — no route sets a page `<title>` (repo-wide; there is no index.html, it is SSR).
- **B-20** — the API-contract probe script exists only on AG's Desktop; commit it under `scripts/` or drop it.
- **B-05b / B-15** — deploy stamping: the frontend carries no SHA stamp; replace the hand-typed
  `--build-arg GIT_SHA` with one deploy script per app that stamps, deploys, then asserts `/health`.

## 7. Frontend start condition (gate)

The frontend pass begins only when **all** of the following are true:

1. **N-576 RDS cutover DONE** — the database is on RDS and Supabase is decommissioned for the academy.
2. **N-582 gateway features DONE** (or explicitly scoped down by the Founder).
3. **N-577–N-579 TTS/S3 DONE** — voiceover audio is in S3, `lesson_voiceovers` schema exists.
4. **Backend hardening done** — PILOT-GATE rows, INC-001, the FDE content pack as a real DB-backed pack.
5. **N-583 tutor URL wired** in the browser (small, but it is the first thing a learner sees).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.2 | 2026-11-13 | Reclassified as earlier scope/sequencing context and pointed current decisions to the Production-Live Delivery Tracker. Added the frozen-redesign rule and the mandated Worker-only FDE, guarded-progress and restricted-QA boundaries; recorded the Platform source merge as non-release evidence. | Arena |
| v1.1 | 2026-11-12 | Adds §5 Auth and verification — Amazon Cognito auth flow (N-584), Amazon SNS OTP mobile verification on the onboarding screen (N-586), Amazon SES email receipts (N-585); Supabase Auth and Resend decommissioned in the RDS cutover. Renumbers immediate items → §6, start gate → §7. | AG via session |
| v1.0 | 2026-10-29 | Initial document. Locked sequence (backend/DB/platform first, frontend last). FDE code-writing/compilation run functions integrated first (pyodide per canon; server-side runner is the open platform decision). Branding mapping from the vault renaming plan, landing as frontend copy + tokens (vertical is read-only). Consolidated deferred redesign items (N-69–N-78, catalogue Phase 3). Immediate small items (N-583, B-13/B-14/B-19/B-20, B-05b/B-15). Frontend start gate §7. | AG via session |
