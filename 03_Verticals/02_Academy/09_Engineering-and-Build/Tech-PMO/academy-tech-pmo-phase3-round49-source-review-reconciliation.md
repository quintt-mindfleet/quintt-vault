---
title: "Academy Tech PMO — Phase 3 Round 49 source review reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-at-observation-source-review-dispatch]]"
  - "[[academy-tech-pmo-phase3-at-review-environment-limitation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, accessibility, source-review, round-49]
---

# Round 49 — source-level accessibility observations

## Evidence attribution

This note records the report supplied in chat. Arena 1 has not independently inspected Academy platform commit `70d208b` or rerun its tests. Arena 2 reports the commit on `arena/47675e82-quint-academy-platform` and no Vault, content, database, release, or PMO changes.

## Reported source findings

1. **Lesson route focus:** deterministic source defect fixed. Arena 2 says route handler focuses `main h1`; LessonPlayer's H1 was not focusable and the component then focused the step H2 on initial ready. The fix adds `tabIndex=-1`/title ref, focuses H1 on initial ready, retains H2 focus for later step changes, and resets on lesson ID/retry. A component regression test asserts initial H1 focus. This resolves the source-level target conflict, not screen-reader announcement or visible-focus behavior.
2. **Repeated learning-path action names:** exact accessible names remain “Start lesson” / “Start practice”. Same-list-item text may provide context in browse mode, but links-list interpretation is untested. Arena 2 classifies this as requiring AT; no change.
3. **Repeated practice labels:** textarea label remains “Your reflection” / “Your notes”; section heading is associated with the surrounding region but not the field. AT announcement/context is unknown; no change.
4. **Status/alert:** source uses `role=status`/`role=alert`, and tests assert roles/text; actual spoken announcements remain AT-only. No deterministic source defect reported.
5. Fixture pacing control remains gated and classified development-only/non-production.

## Reported validation and remaining evidence

Arena 2 reports focused tests (14 and 42 tests), full frontend suite (83 files/867 tests), both frontend and root TypeScript no-emit checks, and `git diff --check` passed. Full suite emitted a pre-existing nested-list warning in `LearningPathPanel.test.tsx`; it was not changed. The new focus test is component-level, not browser or AT route verification. Real AT remains blocked; no AT pass is claimed.

## Arena 1 technical disposition and next action

Arena 1 accepts the reported lesson H1 focus fix as resolving the deterministic source defect, pending eventual real-browser/AT validation of actual focus visibility and announcement. The repeated action names and repeated textarea labels are objectively ambiguous when controls are consumed outside their surrounding visual context. As CTO, Arena 1 directs a narrow source-level improvement that preserves visible copy but programmatically includes each row's lesson/practice title in action-link names and each practice section's heading in its response-field accessible name, with focused regression tests. Do not wait for unavailable AT to make names distinguishable; the real AT session must still verify actual announcements afterward. See [[academy-tech-pmo-arena2-contextual-accessible-names-dispatch]].

No WCAG matrix, PMO status, content, database, or deployment change is made by this note. Matrix remains 41 Pass / 14 N/A / 0 Not run for the reviewed learner-safe scope; AT remains open. No overall WCAG 2.2 AA or Phase 3 acceptance claim.
