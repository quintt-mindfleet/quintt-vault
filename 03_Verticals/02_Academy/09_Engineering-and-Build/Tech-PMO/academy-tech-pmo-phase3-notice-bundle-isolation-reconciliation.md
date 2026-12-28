---
title: "Academy Tech PMO — dev notice bundle isolation reconciliation"
type: vertical-kb
status: review
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-dev-privacy-ack-preview-reconciliation]]"
  - "[[academy-tech-pmo-arena2-privacy-preview-production-bundle-isolation-dispatch]]"
tags: [academy, t07, development-preview, bundle-isolation]
---

# Development notice production-bundle isolation reconciliation

## Attribution

Arena 2 reports Academy commit `59977b3`, parent `7cf979a`, pushed to current Academy branch. Arena 1 has not independently inspected the diff, run the build, or rerun tests.

## Reported result

Arena 2 reports the development copy/component/CSS moved behind a Vite build-time stub so production output contains no distinct draft strings or dev preview component chunk while the production `NoticeBlockedPanel` remains. A new maintained test checks static import boundaries and performs a production build-output assertion. It reports a negative control failed when the stub rule was disabled.

Reported verification: 91 frontend files / 950 tests; typecheck clean; T07 app-wide E2E 10; name-onboarding E2E 5; production output 18 MB with required blocked panel and without preview copy/component chunk. Node22/npm vs declared Node26/pnpm; preliminary. No install/engine bypass, DB/schema, status, deployment, AT/WCAG, or acceptance change.

## Remaining guardrail

Arena 2 reports the development API acknowledgement uses existing `direct-v0` on a synthetic development account. The client flow reportedly requires a session but does not establish from this report that the account is synthetic-only. Arena 1 dispatched a narrow code review/guard to ensure the preview acknowledgement cannot be recorded against a non-synthetic account in a dev build. Until verified, treat the dev acknowledgement as preview behavior only; live notice remains unapproved/non-operative.
