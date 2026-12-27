---
title: "Academy Tech PMO — Arena 2 parallel Phase 3 audit dispatches"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, parallel-work, audit]
---

# Arena 2 — parallel Phase 3 implementation/evidence audits

## Purpose and phase guard

Phase 3 remains active; it is not at exit. The current ledger identifies T07, T09, T12, T14, T15 and T16 as implemented-but-unverified at the reconciled source baseline. The phase plan requires an end-to-end synthetic learner journey and WCAG 2.2 AA evidence before phase exit. To accelerate the next development loop, Arena 1 authorizes four **parallel, read-only** audits of non-overlapping Phase 3 slices. These are evidence discovery, not implementation approval or status acceptance. After reports return, Arena 1 will bundle concrete missing work into non-overlapping implementation dispatches.

All work must stay repository-backed and database-independent. No DB/Supabase, migrations, seeds, installs, publication, deployment, release, or changes to PMO/matrix. Do not rerun database-dependent suites or claim a full suite passes if blocked. Use existing local dependencies only; if a relevant test cannot run, report the blocker.

## Lane A — T14 content/API and learner-safe payload

Audit repository content flow from lesson/practice fixtures/manifests through API/content-service/frontend payloads. Verify route/ID coverage and whether internal/faculty/protected content can enter learner-facing payloads. Focus on T14 read/discovery path and the current repository-backed development-review goal; no DB. Run only relevant DB-free tests already present. Return source map, routes, exact payload tests/commands/results, omissions, and concrete T14 gaps.

## Lane B — T15 lesson journey and progress/recovery

Audit learner lesson route navigation, step progression, progress/resume behavior, unavailable/error/retry handling, and audio-interface fallback (no audio release). Include the reported lesson H1 focus change at `70d208b` in source/test review but do not claim browser/AT behavior. Run focused DB-free tests. Return source map, tested flows, gaps, and precise T15 work needed.

## Lane C — T16 formative practice and FDE scenario journey

Audit practice task/response save behavior, restore/resume, scenario selection/reselection, handoff routes, and separation from formal assessment/certification outcomes. Include the FQP task changes only as current content inputs; do not re-open their semantic dispositions. Run focused DB-free tests. Return source map, scenario/route coverage, gaps, and precise T16 work needed.

## Lane D — T07/T09/T12 learner shell and navigation

Audit onboarding/account entry, persona home, Explore/programme routes, shared layout/navigation, responsive/reduced-motion/keyboard source coverage, and error/empty states. This is a source/test review, not an AT pass; keep the real AT gate separate. Run focused DB-free tests only. Return source map, routes, evidence, gaps, and precise work needed for T07/T09/T12.

## Parallel execution and handoff

These four audits are independent and can run concurrently with the separate nested-list warning triage. Read-only only: do not edit code/content/tests. Each return must state repository branch/HEAD, scope, exact commands/results, tests not run and why, and a prioritized gap list. Do not duplicate the same broad test run across lanes; coordinate a single shared test run if required, but preserve per-lane evidence. Arena 1 will reconcile and dispatch separate, non-overlapping implementation tasks based on actual gaps. No criterion/task/phase is marked Verified or Accepted by this audit dispatch. No WCAG 2.2 AA or Phase 3 exit claim.
