---
title: "Academy Tech PMO — dev-shell acknowledgement simulation reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-dev-shell-acknowledgement-preview-dispatch]]"
  - "[[academy-tech-pmo-phase3-preview-synthetic-guard-reconciliation]]"
tags: [academy, t07, development-preview, dev-shell]
---

# Development-shell acknowledgement simulation reconciliation

## Reported implementation

Arena 2 reports Academy commit `9e055a8` (5 files, +390/−43), implementing `POST /v1/privacy/notice/acknowledge` only in `tooling/preview/dev-preview-shell.mjs`. Its reported predicate requires a shell-minted preview-login, development mode, non-production process, valid shell token, and `notice_id === direct-v0`; other callers retain 404, unknown IDs receive 400, and completion is an in-memory boolean re-reported by onboarding. No real API, DB, file, browser storage, fixture file, or external service is written/called by the simulation. Shell restart/new synthetic login resets the state.

Arena 2 reports 21 shell tests, frontend 956 tests/91 files, typecheck clean; opt-in preview-login browser tests 2, authenticated lesson tests 26, T07 gate tests 12 and 5; production bundle check still excludes preview strings/UI and contains blocked production panel. Node22/npm vs declared Node26/pnpm; preliminary. Arena 1 has not independently inspected the Academy diff or rerun tests.

## Scope decision: synthetic fixture status

Arena 2 reports the existing synthetic shell onboarding fixture returned `complete`, making the preview notice and acknowledgement route unreachable. The shell now returns `notice_required` for that synthetic preview session and `complete` only after its ephemeral simulated acknowledgement. Arena 1 approves this narrow **development-shell response behavior** as necessary for an end-to-end development preview, despite the phrase “fixtures” in the dispatch guardrail: it changes no persisted fixture file, account, production/API response, or real learner state. It is not real acknowledgement or consent.

## Operational limit

Arena 2 reports existing shells on ports 3003/3011 remain old and return 404; :5173 proxies to the old :3000 mock, so the default preview still cannot exercise this flow. No processes were changed. The updated source has been tested on a temporary shell/preview stack which was stopped after tests. A future deliberate preview-stack refresh is needed before the browser journey is available at the established preview URL. Preserve all current servers until that refresh is explicitly planned. T07 live remains blocked; no phase acceptance, compliance, or AT/WCAG claim.
