---
title: "Academy Tech PMO — T15 lesson resume choice reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-refresh-ack-preview-stack-dispatch]]"
tags: [academy, phase-3, t15, lesson-recovery]
---

# T15 lesson resume choice reconciliation

## Attribution

Arena 2 reports Academy commit `1a935d0` (pushed from `9e055a8`) implements an explicit continue-or-start-over choice for a valid saved lesson checkpoint. Arena 1 has not independently inspected the diff or rerun the checks.

## Reported implementation and evidence

Arena 2 reports `LessonPlayer.tsx` no longer silently applies a saved position on mount; an inline `role=group` offer keeps the local-only disclosure and requires a choice before checkpoint writes. Continue, start-over, and Next/Previous/step-chip navigation settle the offer. It reports styles added with 44px targets and 60ch copy measure, expanded unit tests (9 passing), an E2E reload journey, 91 frontend files/960 tests, typecheck clean, Vite build success, and 28 authenticated lesson E2E instances on desktop/Pixel 5. Tests used Node22/npm, not declared Node26/pnpm; results are preliminary.

## Boundaries

No AT/screen-reader evidence, WCAG conclusion, matrix/status/acceptance change, or T07 change. T07 live remains blocked; the isolated preview remains synthetic and dev-only. Existing preview services were reportedly preserved. The next candidate is parent-scope resume from My Learning, but must first be checked against the controlling plan and current learner journey; no acceptance is inferred from this implementation report.
