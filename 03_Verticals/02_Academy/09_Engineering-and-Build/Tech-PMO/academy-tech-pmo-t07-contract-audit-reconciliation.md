---
title: "Academy Tech PMO — T07 notice contract audit reconciliation"
type: vertical-kb
status: active
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-t07-name-onboarding-reconciliation]]"
  - "[[academy-tech-pmo-t07-privacy-notice-approval-brief]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, t07, privacy, contract]
---

# T07 notice contract — source audit reconciliation

## Evidence attribution

This note records the detailed read-only source report supplied in chat. Arena 1 has not independently inspected Academy platform evidence commit `2e94320c378961b58aa728d3a758fc8921074a9b`. It identifies Academy code tip `bccee09637ed1387b5550c5da8f8093670b4a38e` and Vault review at `ca8914d`. No tests were run; no code/content/migrations/DB/PMO changes were made.

## Reported implemented contract

- `GET /v1/onboarding` returns `{status}`; derived status is name_required if no profile, notice_required if profile but no notice acknowledgement timestamp, complete otherwise.
- `POST /v1/privacy/notice/acknowledge` accepts a notice ID; current constant is `direct-v0`; successful call writes/upserts ID and timestamp; caller must refetch status.
- A single notice row stores only ID and latest timestamp; there is no version/content hash/history. No endpoint returns notice text or expected current notice ID before acknowledgement.
- T07 display-name branch reported at `bccee09` uses the existing profile API and routes home only after refetched complete.

## Critical integration gaps reported

- `VerificationScreen` has honest blocking copy, but `notice_required` falls through to the normal email-verification form (“Enter your code”), which is not the correct next action.
- The onboarding gate is not app-wide: sign-in routes to `#/`; app protected-route logic checks auth only; a verified user with `name_required`/`notice_required` can reach home by sign-in or direct protected hash.
- API `/v1/home` and content reads require a session/account but do not require onboarding completion. Whether this must be enforced API-side is a broader access/privacy decision; Arena 1 does not silently alter that policy in this dispatch.
- Current derivedStatus checks acknowledgement timestamp, not whether stored ID matches the current expected notice. Version invalidation/re-consent cannot be enforced without approved versioned contract.
- No approved learner notice content/ID/acknowledgement rules exist. Current `direct-v0` is implementation data, not approval evidence. Website draft remains excluded.

## Arena 1 technical disposition

Arena 1 directs a narrow **frontend-only** correction: `notice_required` must not display a verification-code form, and sign-in/direct protected routes must honor the existing onboarding status before rendering protected learner UI. This implements the existing state contract without authoring notice copy or changing API/data policy. `complete` may proceed; `name_required` remains on its display-name form; `notice_required` gets a clear non-completing notice-pending state; API unavailable/error remains explicit and retryable.

No API content-route gating, migration, notice versioning, legal copy, or policy change is authorized by this technical dispatch. Those remain blocked for approved input/decision. See [[academy-tech-pmo-arena2-t07-app-wide-gate-dispatch]].
