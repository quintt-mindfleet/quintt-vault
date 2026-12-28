---
title: "Academy Tech PMO — development privacy acknowledgement preview reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-arena2-implement-dev-privacy-acknowledgement-preview-dispatch]]"
  - "[[academy-t07-learning-platform-privacy-notice-founder-draft-v0.1]]"
  - "[[academy-tech-pmo-t07-founder-draft-approval-reconciliation]]"
tags: [academy, t07, development-preview, acknowledgement]
---

# Development privacy acknowledgement preview reconciliation

## Attribution

Arena 2 reports Academy implementation commit `7cf979a`, parent `c7a97cc`, pushed to `arena/47675e82-quint-academy-platform`. Arena 1 has not independently inspected the diff or rerun its reported test suites.

## Reported behavior and results

Arena 2 reports 10 files changed (+764/−24): a development-only notice-copy module; `notice_required` renders the preview only in development/test, while production retains the prior blocked panel; acknowledgement validates the existing `direct-v0` API identifier, requires a session, posts through the existing route, and the gate clears only after server re-report. It reports no browser storage acknowledgement, no migration, no fixture change, and no treating synthetic `complete` as a real acknowledgement. Browser tests reportedly cover no POST before click, one POST after click, and completion only after server reports complete.

Reported test outcomes: 90 frontend files / 945 tests; focused set 37; app-wide gate E2E 10 across desktop/mobile; name onboarding 5; typecheck clean. Node22/npm vs declared Node26/pnpm; preliminary. No deploy/public release, DB migration, PMO/WCAG/status/acceptance, AT, or real-learner claim.

## Copy fidelity and limits

Arena 2 reports 23/25 rendered strings verbatim from the Founder-approved working draft; two intentional changes are (1) a composed development warning and (2) an §8 clarification that distinguishes live behavior from the development test acknowledgement. It omits internal decision annotations, unapproved contact section, and checklist. No independent copy comparison was performed by Arena 1.

Important implementation caveat reported by Arena 2: `privacyNoticePreview.ts` is statically imported, so its draft text is included in a production bundle although production does not render the preview. This should be resolved before any production build/release to avoid distributing unfinished draft copy. Arena 1 dispatched a narrow build-isolation follow-up.

The current preview writes the existing `direct-v0` identifier to a synthetic development account via API; this is a test-only state, not a final live notice version or real consent. The Founder-approved draft v0.1 still has unresolved system/Founder facts. T07 live status remains blocked. No real learner, live consent, legal compliance, WCAG, task/phase acceptance, or phase closure is claimed.
