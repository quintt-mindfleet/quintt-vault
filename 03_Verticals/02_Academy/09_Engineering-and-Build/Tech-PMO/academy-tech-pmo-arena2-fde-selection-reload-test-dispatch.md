---
title: "Academy Tech PMO — Arena 2 FDE selection browser reload persistence test"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-fde-selection-browser-test-reconciliation]]"
  - "[[academy-tech-pmo-arena2-fde-scenario-selection-browser-test-dispatch]]"
tags: [academy, tech-pmo, fde, e2e, persistence]
---

# Arena 2 — verify FDE scenario selection survives a page reload

## Rationale

The reported maintained E2E test proves learner selection and handoff in-browser and reads the localStorage value, but does not reload. Source/component tests reportedly cover restoration; add one maintained-browser assertion so the same browser-local behavior is exercised end-to-end.

## Work

Extend `apps/frontend/e2e/fde-scenario-selection.spec.ts` minimally: after selecting Education and verifying selected state/handoff, reload the same page/session and assert Education remains the sole selected scenario, Technology support remains unselected, and the handoff still targets the Education practice route. Preserve the test's existing login/mode setup. Do not imply account/server persistence; label the coverage browser-local/localStorage only.

Run the focused spec using maintained Playwright config, both projects. Use existing browser binary only; no downloads/install, no engine bypass. Preserve all preview servers. Report exact command/result and Node22 vs declared Node26/pnpm mismatch. Inspect diff and commit/push only the relevant test file.

## Guardrails

No production source, fixture, config, content, DB, archived evidence, matrix/PMO/status, release/deployment, AT/WCAG, or task/phase acceptance change. If reload clears the dev-preview session or harness cannot reliably restore the state, report the exact behavior rather than weakening assertions.
