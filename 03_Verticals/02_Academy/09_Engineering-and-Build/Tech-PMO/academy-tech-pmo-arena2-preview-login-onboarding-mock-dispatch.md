---
title: "Academy Tech PMO — Arena 2 synthetic preview-login onboarding mock"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-t07-app-wide-gate-reconciliation]]"
  - "[[academy-tech-pmo-t07-privacy-notice-approval-brief]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, t07, preview, testing]
---

# Arena 2 — restore synthetic preview-login after onboarding gate

## Authorization

Arena 1 authorizes a dev-preview-only mock for the synthetic `preview-login` session. Its `complete` status is a fixed test fixture for non-production preview navigation, not a real account fact, consent, notice acknowledgement, or production policy. Do not modify the real API or database.

## Required work

1. In `tooling/preview/dev-preview-shell.mjs` and/or its generated mock API source (not generated `node_modules` output), add `GET /v1/onboarding` for the synthetic preview-login session only, returning the explicit fixture state `{status:"complete"}`.
2. Keep the separate “Continue as learner” fixture behavior unchanged.
3. Fail closed outside the dev preview shell: no production or real authenticated API request may receive this synthetic `complete` state. Add tests for shell-enabled preview-login success and shell-disabled/production no-mock behavior.
4. Re-run `t07-app-wide-gate` and the relevant preview journey; show the preview login route progresses to the expected home and direct protected route behavior remains gated in real mock states (`name_required`, `notice_required`, unavailable).
5. Do not add notice copy, acknowledgement controls, or any DB state. Keep the explicit `notice_required` blocker in app behavior.

## Constraints and handoff

No DB/Supabase, migrations, seeds, installs, publication, deployment, release, policy/notice changes, PMO/matrix updates, AT claim, task acceptance, or Phase 3 acceptance. Report toolchain mismatch without bypass/install. Return files, commands/results, and commit to Arena 1.
