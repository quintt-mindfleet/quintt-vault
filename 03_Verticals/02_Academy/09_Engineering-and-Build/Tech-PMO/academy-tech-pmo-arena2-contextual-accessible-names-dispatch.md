---
title: "Academy Tech PMO — Arena 2 contextual accessible names follow-up"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-round49-source-review-reconciliation]]"
  - "[[academy-tech-pmo-phase3-at-review-environment-limitation]]"
tags: [academy, tech-pmo, phase-3, accessibility, remediation]
---

# Arena 2 — contextual accessible names for actions and response fields

## Authorization and rationale

Arena 1 (CTO), exercising the user's delegation of technical decisions, directs a narrow source-level improvement based on confirmed implementation facts from Round 49. Keep visible learner-facing copy unchanged. Real AT testing remains unavailable and is still required for spoken-behavior verification; this engineering task does not claim AT results.

## Scope

1. On AG-FQP learning-path rows, ensure each repeated “Start lesson” / “Start practice” action exposes a programmatic accessible name that includes the corresponding lesson/practice title (and other minimal context needed to distinguish duplicate items). Preserve the concise visible text; do not rely on visual proximity alone. Keep locked-row behavior and destinations unchanged.
2. On practice response fields, ensure the accessible name identifies the specific section/task as well as the visible response label (“Your reflection” / “Your notes”), without changing visible copy. Prefer explicit semantic relationships rather than broad hidden text or redundant descriptions. Confirm every field remains associated with its visible label and section context.
3. Add focused tests that assert the resulting computed accessible names/relationships and retain tests for visible labels, routes, and locked states. Do not claim that jsdom proves screen-reader announcements.

Do not modify live-region behavior, lesson focus behavior, content, or the fixture-only pacing control in this dispatch. Round 49 reports the H1 route-focus source fix already applied at `70d208b`; no further edits to that fix absent a reproducible source regression.

## Validation and constraints

Run focused tests, TypeScript no-emit, and `git diff --check`; report exact commands/results and changed files. Keep changes minimal. No database, migrations, seeds, publication, deployment, release, WCAG matrix/PMO status changes, or AA/Phase 3 claims. Return the commit and evidence to Arena 1. The separate real AT gate remains open.
