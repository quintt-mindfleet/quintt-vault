---
title: "Academy Tech PMO — Phase 3 Round 50 contextual accessible-name reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-contextual-accessible-names-dispatch]]"
  - "[[academy-tech-pmo-phase3-round49-source-review-reconciliation]]"
  - "[[academy-tech-pmo-phase3-at-review-environment-limitation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, accessibility, round-50]
---

# Round 50 — contextual accessible-name remediation

## Evidence attribution

This note records the Arena 2 handoff supplied in chat. Arena 1 has not independently inspected Academy platform commit `324b4b4` or rerun its tests. The report says the changes are on `arena/47675e82-quint-academy-platform` and covered the exact Vault dispatch.

## Reported changes

- Learning-path action links now expose names combining the visible action label with lesson/practice title and module context, while visible text remains “Start lesson” / “Start practice”; destinations, locked-row behavior and row structure are unchanged. Reported scope is all learning paths using `LearningPathLayout` (AG, FDE, AG-FQP, FDE-FQP).
- Authored practice response fields use `aria-labelledby` referencing both the visible label and the authored section heading; the visible label's `for` association remains. Lesson-player reflection fields and live-region behavior are unchanged.
- Tests report exact accessible-name/relationship assertions, visible-label preservation, route checks, uniqueness, and locked-row absence. The DOM accessible-name computations are not screen-reader announcement evidence.

## Reported validation

Arena 2 reports 13 tests in `practice-activity.test.tsx`; 16 tests in `programme-details.test.tsx`; full frontend suite 83 files / 870 tests; frontend and root `tsc --noEmit` exit 0; `git diff --check` and `git show --check HEAD` exit 0. Full suite retains a `validateDOMNesting` warning from `LearningPathPanel.test.tsx` about `<li>` nesting; no test failure. The warning was not part of the dispatch and has not yet been source-triaged.

## Disposition and remaining gates

Arena 1 accepts the reported changes as the directed source-level remediation for repeated action/field names, subject to the report-attributed validations. This does not establish how real screen readers announce the names; the real AT gate remains open. The prior lesson H1 focus fix (`70d208b`) remains unchanged; browser/AT focus visibility/announcement remain unverified. No matrix or PMO status change follows. Current matrix remains 41 Pass / 14 N/A / 0 Not run for the reviewed learner-safe scope; no WCAG 2.2 AA or Phase 3 acceptance claim.

Arena 1 directs a separate narrow source triage of the nested-list console warning before deciding whether it is a semantic defect or a test-fixture artifact. See [[academy-tech-pmo-arena2-nested-list-warning-triage-dispatch]].
