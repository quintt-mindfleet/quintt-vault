---
title: "Academy Tech PMO — mobile lesson spec correction reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-mobile-lesson-triage-reconciliation]]"
  - "[[academy-tech-pmo-arena2-mobile-lesson-spec-correction-dispatch]]"
tags: [academy, tech-pmo, mobile, e2e]
---

# Mobile lesson spec correction reconciliation

## Reported change (not independently verified)

Arena 2 reports Academy test-only commit `a067b5fcff2721c174636197494c1a12df8f346d`, parent `c4d9120`, changing only `apps/frontend/e2e/lesson-authenticated.spec.ts` (+112/−44). The three original desktop assertions are grouped at 1440x900 without weakening. Shared preview entry flow is factored into a helper. Two mobile tests cover `/ask` drawer close then return, and plain lesson no-tutor-slot/no-overflow/return behavior at 390x844. O3 behavior (Escape, focus containment, backdrop dismissal, modal semantics) is explicitly excluded.

Arena 2 reports desktop project 5/5 (10.9s), Pixel 5 project 5/5 (16.0s; viewport pinned inside spec), and related preview-login 2/2 (2.2s), using temporary configs and existing deps. Node22/npm vs declared Node26/pnpm means preliminary, not matched. It reports preview services were preserved. No production source, config, content, fixture, DB, matrix, PMO, AT, or acceptance changes.

## Disposition

Test-scope correction only. No mobile accessibility claim or WCAG result follows. Phase 3 and relevant gates remain open; this report does not independently establish Academy behavior or acceptance.
