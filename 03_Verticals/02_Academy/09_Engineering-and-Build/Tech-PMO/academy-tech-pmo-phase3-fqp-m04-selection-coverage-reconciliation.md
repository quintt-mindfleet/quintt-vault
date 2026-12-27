---
title: "Academy Tech PMO — AG-FQP M04 scenario-selection coverage reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-fqp-m04-selection-coverage-audit-dispatch]]"
  - "[[academy-tech-pmo-phase3-exit-readiness-reconciliation]]"
tags: [academy, tech-pmo, phase-3, ag-fqp, coverage]
---

# AG-FQP M04 scenario-selection coverage reconciliation

## Attribution / result

Arena 2 reports a read-only audit at Academy `03292ef`; Arena 1 has not independently inspected that repository or rerun its test. Reported conclusion: AG-FQP M04 has no learner scenario-selection control by design. `PracticeScreen.tsx:404-410` gates scenario references to FDE; `LumiSubScreens.tsx:447-451` gates the scenario-hub entry to FDE; AG-FQP authored exercise uses a fixed inline scenario. Reported browser evidence asserts absence on AG-FQP, while FDE component tests exercise learner selection and resulting selected state.

Arena 2 reports the focused existing Vitest run passed 3 files / 19 tests under Node22/Vitest5.1.2; declared Node26.14/pnpm11.5.2 unavailable, so preliminary. This does not prove browser/AT behavior, account/DB persistence, live service behavior, or phase acceptance.

## Disposition

This is not a demonstrated AG-FQP learner-selection feature gap if the controlling T16 scope did not require an AG-FQP selector. The clean status correction is limited to that sub-row: describe it as **not applicable — no selection control by design**, supported by source and negative assertions, rather than imply an untested required feature. Do not alter T16 overall status, other rows, task acceptance, WCAG matrix, or Phase 3 conclusion. Arena 1 dispatched a docs-only matrix wording clarification; FDE browser selected-state coverage remains a separate optional test recommendation and is not required by this narrowly scoped correction.
