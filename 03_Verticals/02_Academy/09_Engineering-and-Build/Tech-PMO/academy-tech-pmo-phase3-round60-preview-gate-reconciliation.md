---
title: "Academy Tech PMO — Phase 3 Round 60 preview-login gate reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-preview-login-onboarding-mock-dispatch]]"
  - "[[academy-tech-pmo-phase3-t07-app-wide-gate-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, round-60, preview]
---

# Round 60 — synthetic preview-login fixture reconciliation

## Evidence attribution

This note records the report supplied in chat. Arena 1 has not independently inspected Academy platform commit `be04293` or rerun its tests. Arena 2 reports the commit on `arena/47675e82-quint-academy-platform`, pushed after `d2c1c79`.

## Reported implementation

`tooling/preview/dev-preview-shell.mjs` now returns `{status:"complete"}` at `GET /v1/onboarding` only if all four guards hold: non-production NODE_ENV, explicit `ACADEMY_PREVIEW_DEVELOPMENT_REVIEW=1`, a synthetic preview-login session minted by the same shell process, and matching synthetic credential. Other callers get `404 {error:"not_found"}`. `POST /v1/onboarding`, “Continue as learner”, real API/account store, and generated `node_modules` mock were not changed. README documents the fixture and opt-in browser command.

Reported tests: 12 shell tests, frontend 88 files/914, app-wide gate 4/4, T07 name 5/5, Round55 4/4, Round57 reflow 9/9, and 2 source-shell Playwright journeys on a temporary port; typecheck clean. Root suite still has 43 DB-backed failures / 254 passed / 51 skipped without a DB. Node22/no pnpm vs declared Node26/pnpm11.5.2; results preliminary. No AT/acceptance claim.

## Integration status / next action

The source-started shell successfully supports synthetic `preview-login`. A previously generated untracked `node_modules/.preview/mock-api.mjs` does not include the fixture; a preview served only through it can still show `unavailable`. The already-running shell on `:3003` predates the change and was intentionally not restarted; temporary `:3010` was stopped. To avoid disrupting a live preview, any further source-shell preview verification must use a new alternate port and the README restart/run command, not mutate generated mock files or kill the existing shell.

This is strictly a synthetic preview fixture, not an account, consent, acknowledgement, entitlement, or notice approval. `notice_required` remains blocked. T07 and Phase 3 remain incomplete; matrix remains 41 Pass / 14 N/A / 0 Not run for reviewed learner-safe content scope. No overall WCAG 2.2 AA claim.
