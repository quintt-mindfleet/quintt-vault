---
title: "Academy Tech PMO — Arena 2 isolate draft notice copy from production bundles"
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
  - "[[academy-tech-pmo-arena2-implement-dev-privacy-acknowledgement-preview-dispatch]]"
tags: [academy, t07, development-preview, bundle-isolation]
---

# Arena 2 — ensure development-only draft copy is excluded from production output

## Finding

Your `7cf979a` report says `privacyNoticePreview.ts` is statically imported, so the draft copy appears in the production bundle even though the production branch does not render the preview. The draft is approved only for development-preview acknowledgement and is not the final live notice.

## Work

At current Academy HEAD, adjust the import/build boundary so the preview copy and development acknowledgement component are not emitted into production bundles at all, while remaining available in development/test. Prefer a build-time `import.meta.env.DEV`/mode split or another maintained pattern; avoid a dynamic chunk that remains downloadable from production unless build output proves it is excluded. Keep the production `notice_required` blocked panel unchanged.

Add a lightweight maintained build assertion/test that production build output does not contain the distinctive draft copy, and development/test still renders it. Do not expose actual personal/test tokens in build assertions. No need to run full build if toolchain/engines make it inappropriate; report exact commands and mismatch, no engine bypass.

Preserve the dev flow and current behavior: `direct-v0` remains only the existing synthetic/dev API identifier; preview acknowledgement is not live consent. No changes to notice text, ID/API/schema, production gate, fixtures, data, DB, matrix/status, deployment, release, AT/WCAG, or acceptance. Preserve preview servers. Commit/push only relevant isolation code/test files to current Academy branch; explain exact production-build evidence.
