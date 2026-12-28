---
title: "Academy Tech PMO — Arena 2 verify and implement parent-scope lesson resume"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-t15-resume-choice-reconciliation]]"
tags: [academy, phase-3, t15, lesson-recovery]
---

# Arena 2 — continue T15 recovery work at the parent learning-path scope

The latest report identifies parent-scope resume from My Learning as a possible unbuilt T15 carry-over. First verify that this is explicitly required by the controlling Phase 3 plan / Vault-only Academy requirements and not merely a source observation.

## If controlling requirement is confirmed

Implement the smallest coherent My Learning → lesson recovery journey that offers the learner a choice to continue a valid saved lesson or start that lesson from the beginning. Reuse the `LessonPlayer` choice and existing local-only checkpoint behavior; do not invent cross-device/account persistence, modify APIs/DB, or silently resume. Keep disclosure that progress is device-local. Add focused unit and browser coverage including invalid/foreign checkpoint behavior and navigation.

## If not confirmed or evidence is ambiguous

Do not expand scope. Report the exact controlling-plan text/source and current implementation gap, then select the next explicitly recorded, implementation-ready learner-journey carry-over instead. Do not pick the 26 deferred no-argument suites absent explicit dispatch.

## Guardrails and report

Use Vault-only requirements. Preserve all running preview services, including isolated `:5189`→`:3013`. No production/deployment/release, no T07 changes, no WCAG/AT claim, no PMO/matrix/status/acceptance promotion. Use declared Node26/pnpm when available; do not install or engine-bypass. Report task rationale, exact files/commands/results, toolchain, blockers; commit/push only relevant changes to current Academy branch. Report evidence; do not mark Accepted.
