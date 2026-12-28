---
title: "Academy Tech PMO — synthetic preview acknowledgement guard reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-preview-ack-synthetic-account-guard-dispatch]]"
  - "[[academy-tech-pmo-arena2-dev-shell-acknowledgement-preview-dispatch]]"
tags: [academy, t07, development-preview, synthetic-account]
---

# Synthetic preview acknowledgement guard reconciliation

## Attribution and finding

Arena 2 reports it verified the client preview action at Academy HEAD `59977b3` had only a session-token/version check; any signed-in account using the development UI could attempt the write. It reports the API continues to enforce ordinary session, notice ID, and name-required conditions, but has no synthetic-account authorization rule. Arena 2 reports it left the API contract/server unchanged.

## Reported change and evidence

Arena 2 reports Academy commit `aeb32d5` adds a client/UI guard based on the existing preview shell's exact `x-preview-fixture: preview-login-onboarding` marker, re-read immediately before the write. Reported cases cover synthetic, absent session, non-synthetic identity, stale ID and lookalike marker values; negative controls reportedly prove both guards are load-bearing. Reported 956 tests/91 files, typecheck clean, app-wide E2E 12, name E2E 5, and production bundle exclusion. Toolchain was Node22/npm rather than declared Node26/pnpm. Arena 1 has not independently inspected the diff or run these checks.

## Limitation and next action

This is a development-client guard, not server-side authorization. Arena 2 reports the running dev shell does not implement `/v1/privacy/notice/acknowledge`; therefore the synthetic UI's POST returns 404 in the live preview. A tightly bounded shell-only simulated response is dispatched separately. It must never persist to the real API/database or be represented as actual learner consent. Production notice gate and T07 remain blocked; no phase acceptance or compliance claim follows.
