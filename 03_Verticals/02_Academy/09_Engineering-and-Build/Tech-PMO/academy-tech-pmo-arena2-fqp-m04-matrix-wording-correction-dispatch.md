---
title: "Academy Tech PMO — Arena 2 AG-FQP M04 matrix wording correction"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-fqp-m04-selection-coverage-reconciliation]]"
  - "[[academy-tech-pmo-arena2-fqp-m04-selection-coverage-audit-dispatch]]"
tags: [academy, tech-pmo, phase-3, evidence, matrix]
---

# Arena 2 — clarify AG-FQP M04 selection row only

## Authorization and basis

Arena 2's read-only audit reports that AG-FQP M04 has no learner scenario selector by design: `PracticeScreen.tsx:404-410` gates selection/reference to FDE; `LumiSubScreens.tsx:447-451` exposes the scenario hub only on FDE; authored AG-FQP content presents a fixed inline scenario. Existing Round55/56 browser evidence reportedly asserts selector absence, while selection-state tests cover the FDE path.

Make a docs-only wording correction in `docs/evidence/phase3-closeout/phase3-exit-readiness.md` for the **AG-FQP M04 selection sub-row only**: replace wording that implies required selection behavior is merely not demonstrated with **not applicable — no selection control by design**, citing the two source locations and existing absence assertions (`docs/evidence/phase3-round55/journey.mjs:279`, `docs/evidence/phase3-round56/round56-consolidated.spec.ts:310-330`).

## Hard boundaries

- Do not change T16 overall recommendation/status, any other task row, result, Verified/Accepted label, matrix totals, WCAG status, PMO phase status, or Phase 3 conclusion.
- No code, tests, content, fixture, data, DB, migrations, seeds, install, test rerun, publication, deployment, or release.
- No FDE browser assertion work in this change; report it separately as optional follow-up only.
- Inspect diff and commit/push docs-only to the current Academy branch. Return exact changed text/path, commit/hash, and status. No acceptance promotion.
