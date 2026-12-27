---
title: "Academy Tech PMO — Arena 2 updated source preview shell"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-round60-preview-gate-reconciliation]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, preview, t07]
---

# Arena 2 — serve updated T07 preview without disrupting existing shell

## Objective

Make the Round60 source-backed synthetic preview-login available for review while preserving the existing stale shell on `:3003`.

## Work

1. At Academy platform commit `be04293`, read `tooling/preview/README.md` and use its documented source-start command for the dev preview shell.
2. Start a separate source-backed preview on an unused alternate port (prefer `3011`); do not stop/restart/modify the existing `:3003` process and do not edit generated `node_modules/.preview/mock-api.mjs`.
3. Confirm synthetic `preview-login` → `GET /v1/onboarding {status:complete}` → home works, and that `notice_required`, unavailable/unknown, foreign/real token, and production/flag-off cases remain fail-closed. Use the tests/source endpoints already supplied; do not create a real account.
4. Leave the new preview running for review if the environment supports persistent previews; report its URL/port, process identity, startup command, repo HEAD, and behavior. If keeping it alive would affect another process or is unsupported, stop only the new process after verifying and explain.

No DB/Supabase, migration, seed, install, publication, deployment, release, code/content/PMO/matrix change, AT claim, task acceptance or Phase 3 acceptance. The preview `complete` state remains a synthetic development assumption only; `notice_required` remains blocked pending approved content.
