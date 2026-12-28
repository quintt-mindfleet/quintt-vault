---
title: "Academy Tech PMO — Arena 2 enforce synthetic-account-only preview acknowledgement"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-dev-privacy-ack-preview-reconciliation]]"
  - "[[academy-tech-pmo-phase3-notice-bundle-isolation-reconciliation]]"
tags: [academy, t07, development-preview, synthetic-account]
---

# Arena 2 — ensure preview acknowledgement is synthetic-account-only

## Finding to verify

Your `7cf979a` report describes preview acknowledgements as test-only and synthetic-account-only, but the summary says `acknowledgeNotice()` checks for a session token and posts `direct-v0`; it does not state that a synthetic identity is enforced. Because this writes `account_privacy_notice`, verify the account identity is a known synthetic development account before posting.

## Work

1. Inspect current Academy HEAD, `DevelopmentNoticePreview`, `entryApi.ts`, session/auth sources and existing dev preview fixture routes. Determine whether non-synthetic signed-in accounts can render/click the dev acknowledgement or reach the endpoint through the UI.
2. If not already enforced, add the narrowest client guard so the development preview acknowledgement is available only for the specific supported synthetic preview account/fixture identity; all other identities see the development notice but cannot persist acknowledgement (or see a clear dev-only unavailable state). Do not use an email suffix alone as proof of synthetic identity; rely on the existing explicit fixture/session marker or report if none exists.
3. Tests must prove: known synthetic account can post once; no session and non-synthetic account do not POST; stale ID does not POST; production build still excludes all preview copy/UI. Keep live `notice_required` production behavior unchanged.
4. Do not add DB migration or new account. No real personal data. Use existing dependencies and current preview infrastructure; preserve servers. Report exact commands/results, Node/toolchain mismatch, and how synthetic identity is established.

## Guardrails

No notice text edits, new privacy/legal claims, production rollout, release/deployment, fixture that resembles a real account, matrix/status/acceptance, AT/WCAG, or live-consent claim. Do not alter `direct-v0` server contract unless you find a concrete defect and report it first. Commit/push only relevant code/tests to current Academy branch.
