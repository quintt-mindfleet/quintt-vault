---
title: "Academy Tech PMO — Phase 3 declared-toolchain validation blocker"
type: vertical-kb
status: blocked
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-phase3-declared-toolchain-validation-dispatch]]"
  - "[[academy-tech-pmo-phase3-round57-reflow-reconciliation]]"
  - "[[academy-tech-pmo-phase3-t07-name-onboarding-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, toolchain, blocker]
---

# Declared-toolchain validation — blocked before execution

## Evidence attribution

This note records the report supplied in chat. Arena 1 has not independently inspected platform evidence commit `1b201e2017d0a7314ec4c04fc2a1f474a5460758`. Arena 2 reports Academy platform branch `arena/47675e82-quint-academy-platform` at code tip `bccee09637ed1387b5550c5da8f8093670b4a38e`, with evidence at `docs/evidence/phase3-declared-toolchain-validation/declared-toolchain-blocker.md`.

## Reported environment

- Debian GNU/Linux 12, x86_64.
- Node `22.22.3`, npm `10.9.8`.
- pnpm absent from PATH; Corepack 0.34.6; cached pnpm 11.5.2 package can only run under available Node 22.
- Required: Node `26.14.0` and pnpm `11.5.2`; `.npmrc` has `engine-strict=true`.
- Arena 2 reports searching for other Node managers, container runtime, and SSH target; none found.
- Existing dependencies are present, but their creating Node version is unknown. No install, link, update, pnpm activation/download, or test run occurred.

## Validation status

No Phase 3 focused tests, full frontend suite, typechecks, Round56 API/fixture browser regression, Round57 reflow suite, or T16 manifest/scenario tests were run. This is a pre-execution environment blocker, not a test failure. Prior test reports remain preliminary under Node 22 and are not promoted to declared-toolchain evidence.

## Arena 1 disposition and next action

Stop repeated toolchain probes and do not use cached pnpm under Node 22 or bypass the engine. The declared-toolchain validation remains blocked until an already-provisioned supported host provides Node `26.14.0`, pnpm `11.5.2`, pre-existing dependencies, and browser infrastructure. No install or deployment is authorized. Once such a host is available, execute the existing validation dispatch exactly.

Phase 3 remains in progress. This limitation changes no task/phase status or matrix: 41 Pass / 14 N/A / 0 Not run for the reviewed learner-safe content scope; no overall WCAG 2.2 AA claim. AT remains separately open. T07 `notice_required` remains blocked pending approved learner-facing notice text.
