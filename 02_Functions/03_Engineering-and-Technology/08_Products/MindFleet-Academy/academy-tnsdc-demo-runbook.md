---
title: "Academy TNSDC Demo Runbook"
type: operational-runbook
status: living
version: v1.3
last_updated: 2026-10-16
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
related:
  - "[[academy-platform-completion-tracker]]"
  - "[[academy-platform-engineering-handoff]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/08_Products/MindFleet-Academy/academy-tnsdc-demo-runbook.md
tags: [runbook, academy-platform, tnsdc, demo]
persona_routing:
  - ctopod
  - masterpod
  - pmopod


# Academy TNSDC Demo Runbook

Target: TNSDC demo, Thu 15 Oct 2026. Owner: AG. Scope: production demo of the AI Governance programme (Tier 1 and Tier 2).

## 1. Preconditions

- Production api v15: image `deployment-01M4V0DRRYJ6XZP21SM5ER1CV7`.
- Production frontend v18: image `deployment-01M4V2M1EDBTDAN28X3NAQXQT8`.
- Branch heads: api `3221a12` (`fix/certificate-name-and-title`, draft PR #7); frontend `531a645` (`fix/certificate-name-and-title`, draft PR #10).

## 2. Accounts

- Demo learner and demo assessor: `@quintt-demo.test`.
- Tenant: `33333333-3333-4333-8333-333333333333`.
- Certificate: verify code `5042213BF63E`.
- Credentials live ONLY in AG's local file; never in the vault.

## 3. T-60 min checklist

- [ ] Confirm the production versions (api v15, frontend v18).
- [ ] Sign in as the demo learner.
- [ ] Certificates page shows 1 card.
- [ ] Open the verify link signed-out.
- [ ] Browser zoom 80% and check there is no horizontal scrollbar (B-32).

## 4. Demo path

1. Tier 1 S01 (tables).
2. Certificates.
3. Public verify.

- Do not show a fresh signup through to a certificate (R16).
- If a name is needed, set first and last name on the profile BEFORE the viva (B-28).

## 5. Known quirks

- 12 console 422s on `PATCH /v1/progress` on completed lessons (B-33; harmless).
- Lesson 404 intermittent, not reproduced (B-24).
- Desktop 1712 overflow (B-32).

## 6. Do-not list

- No api or frontend deploy from main.
- platform-deploy (id 362226081) stays disabled.
- Migration 0088 is never applied.
- Do not delete demo data (B-30) before the demo.

## 7. Rollback (AG executes; nothing runs automatically)

- frontend v17: image `deployment-01M4V1RZJP4SMC98YDVBGVPQF2`.
- api v14: image `deployment-01M4TZHSV5E5T3JQV62ZM0NHN7`.

## 8. Evidence

- P-ENG04-R1 digest, 13 Oct 2026; local report dirs on AG's Mac.

## 9. Release state at 15 Oct 2026

- Production api `3b4c93b` (image `deployment-01M4Y7RG3ZYR6AB2WZV24C9RNE`).
- Production frontend release v26 (image `deployment-01M50KW3GR5Z6XF5X8TBR1S9YQ`, `7421c03`).
- Rollback chain: frontend `deployment-01M50HD6588MVSTTVDFP7MM3PT`, then `deployment-01M4Y83HPRZPPV56AKSYB16ZRM`, then `deployment-01M4XJPZFRE2AYVYYZZ3WYFWR5`.
- Demo flow: Dashboard tile -> Start here (once per browser; use a fresh browser profile to show it) -> Continue -> programme page. The four career streams are AG-approved text, not Strategy-validated; read the footnote aloud.
- The www.learn redirect is live.
- The H2 Test Org and its one claimed learner must NOT be revoked before the demo.
- Do not open /faculty during the demo.
- The Students and Analytics and Ops pages are unverified for the audience.
- The differential e2e gate: 8 passed, test 6 failing on "Question 0 of 10" and "Pass mark 90%", test 9 skipped.
- The QA robot's assessment attempts are exhausted today; opening the assessment screen appears to draw a question set and spend one of the 5 daily attempts per account (rehearse each account at most once; use a fresh account for any live assessment).
- Do not open the Students, Analytics and Ops or Batch progress pages on a shared screen (real learner emails).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.3 | 2026-10-16 | Release state to api 3b4c93b / frontend release v26; rollback chain; demo flow (Start here). | Founder (Anand Ganesan) |
| v1.2 | 2026-10-15 | Release state to api v21 / frontend v24; rollback by image tag; QA robot attempt exhaustion and shared-screen email warning. | Founder (Anand Ganesan) |
| v1.1 | 2026-10-15 | Added section 9: release state at 15 Oct 2026. | Founder (Anand Ganesan) |
| v1.0 | 2026-10-14 | Initial runbook for the 15 Oct 2026 TNSDC demo. | Founder (Anand Ganesan) |
