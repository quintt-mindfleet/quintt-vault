---
title: "Academy Tech PMO — Phase 3 Round 59 app-wide onboarding gate"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-t07-app-wide-gate-dispatch]]"
  - "[[academy-tech-pmo-t07-contract-audit-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, round-59, t07]
---

# Round 59 — T07 app-wide onboarding gate reconciliation

## Evidence attribution

This note records the handoff supplied in chat. Arena 1 has not independently inspected Academy platform commit `d2c1c79` or rerun its tests. Arena 2 reports the commit on `arena/47675e82-quint-academy-platform`, descended from evidence-only `2e94320` and code tip `bccee09`.

## Reported implementation and validation

Arena 2 reports app shell calls the existing `GET /v1/onboarding` after session check and before protected routes render. Only `complete` allows requested route; `name_required` presents existing display-name form; `notice_required` renders a dedicated non-completing “Privacy notice required” panel; unreadable/unknown states show retryable unavailable. A render-time guard is reported to prevent protected content flash. No API/content-route gate, notice content/versioning, or acknowledgement control was added.

Reported tests: frontend 88 files/914 tests; new app-wide gate 11/11; T07 name 5/5; Playwright gate 4/4, Round55 fixes 4/4, Round57 9/9; typecheck clean. Root suite has 43 DB-backed failures / 254 passed / 51 skipped without a database. Toolchain Node22/no pnpm vs declared Node26/pnpm11.5.2; preliminary. No AT or status change.

## Preview-login integration regression

The report states the non-production preview-login mock supplies `POST /v1/onboarding` only and lacks `GET /v1/onboarding`, so `preview-login` now correctly shows unavailable. The separate synthetic “Continue as learner” route is unaffected. Arena 1 authorizes a development-preview-only mock `GET /v1/onboarding => {status:"complete"}` for the synthetic preview-login identity, with explicit non-production guard and tests proving it cannot serve real/API/production sessions. This is a test-fixture assumption only; it does not attest a real account or notice acknowledgement. Dispatch: [[academy-tech-pmo-arena2-preview-login-onboarding-mock-dispatch]].

The privacy notice text and acknowledgement rules remain absent; `notice_required` must continue to block. T07 and Phase 3 are not accepted. Matrix remains 41 Pass / 14 N/A / 0 Not run for reviewed learner-safe scope; no overall WCAG 2.2 AA claim.
