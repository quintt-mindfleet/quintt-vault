---
title: "Academy Tech PMO — Arena 2 Phase 3 repository-backed E2E verification"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-round54-remediation-reconciliation]]"
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, e2e, verification]
---

# Arena 2 — end-to-end repository-backed Phase 3 verification

## Goal

After Round 54 updates at Academy HEAD `8fe3202`, verify the repository-backed development-review learner journey end to end without a database. Use the existing non-production development preview shell and API/fixture content path. This is browser-based functional verification, not screen-reader/AT evidence.

## Journey and assertions

1. Enter the preview shell as a synthetic development learner; do not create a real account or call a database.
2. Navigate programme chooser → AG-FQP learning path → lesson `ag-fqp-m03-l01`; confirm lesson-route H1 focus change and content. Reload/re-enter to confirm device-local step checkpoint resumes at the expected step and is labelled local-only.
3. Exercise unmapped/failed audio recovery; “Continue without audio” must let the learner proceed without falsely marking audio or lesson completion. Confirm normal mapped-audio completion gating remains intact where deterministic mock/audio fixture permits.
4. Navigate to `ag-fqp-m04-l02-practice` and `ag-fqp-integrated-application`; verify authored task wording, contextual action/field names from `324b4b4`, draft behavior, scenario selection/handoff, and visible copy.
5. Exercise progress success, genuine empty, loading, and error state; verify error does not show a false zero.
6. Exercise onboarding API mocks for `complete`, `name_required`, `notice_required`, unavailable/error; only `complete` may enter home. Confirm incomplete states state their blocker without inventing approval or silently bypassing it.
7. Request representative learner content payloads and assert internal/faculty/protected/provenance markers are rejected and valid lesson prose remains available.

## Method and constraints

Use existing Playwright/browser test infrastructure and installed dependencies only. Do not install packages, run DB-backed tests, contact PostgreSQL/Supabase, run migrations/seeds, or change content/code during this verification. Use synthetic fixtures/mocked API responses as required. If the current implementation requires a DB or production service, record that as a blocker and do not provision one.

Run on the declared Node 26.14.0 / pnpm 11.5.2 toolchain if already available; do not install or bypass engines. If unavailable, run only relevant existing checks and clearly mark all results preliminary/unmatched. Capture exact commands, versions, routes, journey steps, assertions, failures, console warnings, and artifacts. No DOM/jsdom or browser check is AT evidence. No WCAG matrix/PMO status change, WCAG 2.2 AA claim, task acceptance, or Phase 3 acceptance. Return evidence to Arena 1.
