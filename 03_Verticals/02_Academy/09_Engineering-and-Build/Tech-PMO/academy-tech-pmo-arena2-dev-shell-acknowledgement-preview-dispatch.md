---
title: "Academy Tech PMO — Arena 2 dev-shell-only synthetic acknowledgement simulation"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-preview-synthetic-guard-reconciliation]]"
  - "[[academy-tech-pmo-arena2-preview-ack-synthetic-account-guard-dispatch]]"
tags: [academy, t07, development-preview, dev-shell]
---

# Arena 2 — complete the authorized acknowledgement preview using the dev shell only

## Reported blocker

The current synthetic preview UI passes its marker guard, then POSTs `/v1/privacy/notice/acknowledge`; Arena 2 reports the running preview shell has no such route, so it returns 404. Add only the smallest development-shell simulation needed for this user-authorized preview journey.

## Requirements

- Inspect the actual current source shell and proxy wiring first. Implement a success response only in the existing explicitly synthetic `preview-login-onboarding` dev-shell session path. Require valid shell-minted session token and exact fixture marker; no generic mock/API response.
- Keep synthetic completion ephemeral in shell memory, scoped to the shell process/session, idempotent for the same synthetic identity, and re-reported by the existing onboarding read so the preview can observe completion. If state resets on shell restart, document that. Do not write API/database, localStorage, fixture files, or persistent storage.
- For all other sessions/identities or production/API path, do not return success; preserve existing behavior (404/normal route) and prove no real endpoint is called. Do not change production API/server, schema, gate semantics, notice copy, or `direct-v0`.
- Add focused tests for accepted synthetic request, idempotence, re-report, invalid/missing token, wrong fixture marker, and source/API isolation. Keep build isolation test passing. No actual personal data or learner account.
- Preserve current preview servers; do not restart/change their process. Report explicitly that already-running shells may need a deliberate future restart to load code, but leave them untouched in this task. Use existing toolchain only, state Node mismatch, exact commands/results.

## Guardrails

This is a synthetic development preview simulation, not real acknowledgement, learner consent, production verification, or T07 acceptance. No deployment/release, DB changes, real account, matrix/status, AT/WCAG, or unrelated edits. Commit/push only necessary shell code/tests on current Academy branch.
