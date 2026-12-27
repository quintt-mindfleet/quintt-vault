---
title: "Academy Tech PMO — Phase 3 exit-readiness pack reconciliation"
type: vertical-kb
status: active
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-phase3-exit-readiness-pack-dispatch]]"
  - "[[academy-tech-pmo-project-status-snapshot-2026-12-20]]"
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, exit-readiness]
---

# Phase 3 exit-readiness pack — reconciliation

## Evidence attribution

This note records the handoff supplied in chat. Arena 1 has not independently inspected Academy platform commit `3ec54c5` or the matrix body. Arena 2 reports docs-only file `docs/evidence/phase3-closeout/phase3-exit-readiness.md`, parent `be04293`, and no tests or code changes in that report.

## Key findings reported by the pack

- T07 **blocked**; T09/T12/T14/T15/T16 **verified-scope** recommendations, not Accepted. T07 name gate is implemented; notice gate remains blocked.
- Task subscopes remain distinct: T14 entitlement path not demonstrated; T15 prepared audio blocked; account-persisted progress not demonstrated; T16 AG-FQP scenario selection not demonstrated.
- Phase done-when clauses remain unproven: end-to-end synthetic journey, live API, published curriculum, synthetic accounts, persistence, AA checks. Repository-backed reads and scoped WCAG checks have evidence but do not satisfy those broader clauses.
- Scoped 1.3.3 content disposition 41 Pass / 14 N/A / 0 Not run is recorded in Vault but not in the Academy repo. It does not equal AA conformance. AT has zero checks; AA is not claimed.
- Round 57 reflow is reported 44/91 sampled shapes overflowing before and 0/225 after, with wide authored data tables scrolling in a focusable internal region. This remains reported, not independently reverified here.
- O1–O3 final tokens remain open; visuals/placeholders do not constitute their resolution.
- Critical evidence-retention issue: Round55/56 directories are untracked/local-only in the Academy sandbox and may be lost on reset. Pack flags this integrity gap. Rounds 41/42/43/57 and T07/toolchain evidence are reported committed.
- Founder walkthrough is recorded only as completed, with no itemized findings or acceptance.

## Arena 1 technical decision / next action

Preserve the minimum Round55/56 source reports and structured test artifacts in the Academy repo before the sandbox can reset. Do not stage entire folders indiscriminately: inspect each file, exclude secrets, tokens, `.env`, generated dependencies, and unnecessary large artifacts; commit only the durable summaries/specs/results needed to substantiate the readiness matrix. See [[academy-tech-pmo-arena2-preserve-round55-56-evidence-dispatch]].

Phase 3 remains in progress and is not closeable from this matrix alone. Keep task/phase statuses unaccepted; no overall WCAG 2.2 AA claim. The declared toolchain, real AT, T07 privacy notice, and broader done-when clauses remain unresolved.
