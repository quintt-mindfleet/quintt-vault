---
title: "Academy Tech PMO — Arena 2 Phase 3 parallel remediation sprint"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-round53-audit-reconciliation]]"
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, implementation, parallel]
---

# Arena 2 — Phase 3 remediation sprint (parallel lanes)

## Authorization and boundaries

Arena 1 authorizes these five Phase 3 implementation lanes in parallel, based on Round 53 audit findings. Keep each lane isolated in its own commit/working branch context on the current Academy branch; do not cherry-pick or merge lanes into each other without reporting conflicts. If Arena 2 uses separate sessions, assign one lane per session. All changes must remain repository-backed and database-independent.

No DB/Supabase, migrations, seeds, installs, production content-service work, publication, deployment, release, or PMO/matrix status updates. Use existing dependencies only. Run the repo's declared Node 26.14.0/pnpm 11.5.2 when available; if unavailable, report the mismatch and do not misrepresent results as engine-matched. No full DB-dependent suite. Protect learner-safe payload boundaries and don't expose internal/faculty/protected material. No overall AA or Phase 3 acceptance claim.

## Lane 1 — T16 stale manifest hash (test-only)

Fix `tests/integration/t16-scenario-selection.test.ts` to use the committed manifest's canonical hash `6f1b84d5387ad635bde12afd8a5e6e23` or derive the value from the canonical loader without duplicating a stale literal. Do not change manifest/content. Run the T16 scenario-selection test and content-seed-selection test; report result. Keep this lane test-only.

## Lane 2 — T15 lesson recovery and audio fallback

In `LessonPlayer` and its focused tests, ensure a learner is not stranded when section audio is unavailable, unmapped, or fails: provide a clear text-based route to continue through the lesson, without falsely marking completion or weakening pacing when audio works. Add step-level resume using an existing no-DB mechanism/API if supported. If no account-backed position exists, use an explicitly device-local checkpoint only (lesson ID + step index), disclose that it is local and not cross-device, and clear/ignore invalid checkpoints safely. Do not add schema/migrations or claim durable account progress. Preserve normal playback, pause/resume, seek clamping and reset behavior. Run focused lesson/audio/progress tests.

## Lane 3 — T07 onboarding state and IntroWalk semantics

Use existing onboarding API response semantics to make complete vs incomplete status meaningfully distinguishable; do not invent profile fields, eligibility rules, or a new Founder policy. If the current API contract cannot define a safe next action, leave that branch unchanged and return a precise decision dependency. Correct IntroWalk's modal semantics: programmatic dialog naming, initial focus, contained keyboard focus, Escape/close behavior only if consistent with existing interaction, and focus restoration to its trigger; background must not remain an unintended tab target while modal. Preserve visible copy. Add focused tests for status branches and focus/modal semantics. Do not claim AT behavior from jsdom.

## Lane 4 — T12 progress error state

In `LearningScreen.tsx`, avoid reporting “0 programmes in progress” when the progress read failed. Keep genuine empty state distinct from unavailable/error state. Add regression assertions for loading, empty, loaded, and error states without changing successful copy or entitlements. Run focused tests.

## Lane 5 — T14 learner-safe runtime blocklist

Align `assertLearnerSafe` runtime checks with the stronger contract-test boundary identified in Round 53 (Founder/learner-release/content-approval/PR/approved-as-authored/sourcePath/vaultPath/hash/provenance patterns). Add focused tests for each denied marker and verify valid learner content still loads. Do not change content allowlists, route scope, production service policy, or DB behavior. Run focused content API and browser payload validation tests.

## Handoff requirements for every lane

Return lane number, branch/HEAD, exact changed files, diff summary, focused commands/results, test/toolchain mismatch, and any residual. Keep commits separate; do not mark T07/T09/T12/T14/T15/T16 accepted. Arena 1 will review and reconcile each lane. Real AT session remains separate and required; automated name/DOM tests are not AT evidence.
