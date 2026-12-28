---
title: "Academy Tech PMO — Arena 2 FDE scenario selection browser coverage"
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
  - "[[academy-tech-pmo-phase3-exit-readiness-reconciliation]]"
tags: [academy, tech-pmo, phase-3, e2e, scenarios]
---

# Arena 2 — add browser-level FDE scenario selected-state coverage

## Rationale

Arena 2's prior read-only coverage audit reported component tests exercise FDE learner selection and selected state, while committed browser evidence clicks “Select Technology support” and verifies localStorage/handoff but does not assert the selected tile's browser-rendered `aria-pressed`/selected state or selection change. This is an optional test-strengthening task, not a claimed Phase 3 exit requirement.

## Work

1. Inspect current Academy HEAD and existing maintained E2E specs for the FDE scenario catalogue/project path; do not edit the archived `docs/evidence/phase3-round56/` artifact.
2. Add one focused browser-level test in the appropriate maintained E2E file: select Technology support, assert selected button/state and exactly one selected tile; select Education and assert state moves and handoff target updates. Keep AG-FQP pages out of selector assertions because that sub-scope is N/A by design.
3. Use existing project fixture/data and dependencies only. Run the focused test in the needed browser project(s); report exact command, result, environment/toolchain mismatch, and whether the current project actually includes this test.
4. Commit/push only the directly relevant test file(s). If no appropriate maintained test harness exists without introducing temporary-config assumptions, stop and report rather than editing archived evidence.

## Guardrails

No production code/content/fixture/DB/config change, installs, engine bypass, release/deployment, PMO/WCAG/matrix/status edits, task or phase acceptance. Do not claim account/server persistence; selection is browser-local per existing source. No AT/WCAG claim. Preserve all running preview servers and `google_drive/`.
