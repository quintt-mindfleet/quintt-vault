---
title: "Academy Tech PMO — FDE scenario selection browser test reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-fde-scenario-selection-browser-test-dispatch]]"
  - "[[academy-tech-pmo-phase3-fqp-m04-selection-coverage-reconciliation]]"
tags: [academy, tech-pmo, phase-3, fde, e2e]
---

# FDE scenario selection browser test reconciliation

## Attribution

Arena 2 reports maintained E2E spec `apps/frontend/e2e/fde-scenario-selection.spec.ts` at Academy commit `6f77a5a` (one new file), pushed to current Academy branch. Arena 1 has not independently inspected the spec or rerun it.

## Reported coverage/results

The new spec signs in using the maintained dev-preview contract, opens the FDE scenario catalogue, verifies initial no-selection state, selects Technology support and then Education, asserts selected button/tile state moves with exactly one tile selected, verifies the practice handoff href follows selection, and reads browser-local `localStorage` selection. It does not claim account/server persistence. Arena 2 reports the maintained Playwright config automatically includes the file; desktop and mobile projects both pass (2 tests total, one per project), with a negative control failing at the flipped expectation. Node22/npm vs declared Node26/pnpm; preliminary. No config edit, fixture, code, archived evidence, AT/WCAG, matrix/status, or acceptance change.

## Scope limit and next step

Reload persistence is not exercised by this browser test (component tests reportedly cover restoration). Arena 1 dispatched a separate narrow E2E addition to assert browser-local persistence after reload, without implying account/server persistence. This is optional regression evidence, not a Phase 3 acceptance gate. Phase 3 remains in progress.
