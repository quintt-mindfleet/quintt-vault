---
title: "Academy T07 — privacy notice approval input brief"
type: vertical-kb
status: proposed
version: v0.4
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-t07-name-onboarding-reconciliation]]"
  - "[[academy-frontend-account-access-trust-screen-inventory]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
  - "[[academy-t07-learning-platform-privacy-notice-founder-draft-v0.1]]"
  - "[[academy-t07-founder-decision-checklist-v0.1]]"
tags: [academy, t07, privacy, notice, approval-input]
---

# T07 — approval inputs required before learner notice implementation

## Purpose and approval authority

Prepare a fresh Academy learning-platform privacy notice and acknowledgement contract for **Founder review and approval**. Academy is in development; the Founder reports that no real learners have joined, and real learner signup is intended only after go-live. No external legal counsel is to be involved before go-live. The Founder approved the working draft for a development-only learner acknowledgement preview. Keep any preview acknowledgement test-only; the draft is not operative for real learners or live launch. Keep the live `notice_required` gate blocked until remaining facts and acknowledgement rules are confirmed and the final version is Founder-approved. After go-live, the Founder may involve qualified Indian legal counsel as a separate review.

Use the Vault's current-state processing inventory and technical facts only. Do not copy/reuse notices, terms, policy text, or assumptions from non-Vault sources. Distinguish confirmed development-stage facts from future live-state decisions; leave unresolved operational facts visibly marked for Founder decision/confirmation. Do not claim constitutional or statutory compliance as a legal conclusion.

## Founder decisions / confirmed platform facts needed to finalize

Founder approval must supply/version-control:

1. The applicable Academy learning-platform processing purposes.
2. Categories of learner data processed and which are required vs optional.
3. Recipients/processors and sharing purposes, including any AI/content service involvement.
4. Storage/processing location(s), retention periods/criteria, and deletion/withdrawal handling.
5. Learner rights and the operational contact/channel for requests or concerns.
6. Any distinct treatment for account, learning progress, practice notes, support, assessment, and audio/AI interaction records.
7. The exact notice identifier/version to be accepted by the API (current API default is reported as `direct-v0`), effective date, audience, and change/re-consent rules.
8. Exact acknowledgement wording, whether a learner must scroll/read/confirm, optional choices, refusal path, and what remains unavailable until acknowledgement.
9. Approved plain-language and accessible presentation requirements, including keyboard/screen-reader behavior and localization ownership.

## Explicit exclusions

- Do not reuse any prior website, enrolment, or other notice/terms text; author this Academy platform notice fresh from the Vault's verified current-state facts and Founder decisions.
- D-613 and D-643 establish lifecycle/contract decisions only, not final notice wording, lawful basis, rights or retention.
- Existing Account & Trust visuals are static/illustrative and do not approve fields or notice text.
- Do not infer consent, lawful basis, retention, data sharing or legal compliance from the technical API state.

## Development-stage handling

- Current Academy is development-only. Founder reports no real learners have joined; real learner signup is not available until go-live.
- The proposed notice is a fresh future-facing Academy platform draft for Founder review. It must not describe development fixtures as real accounts, consent, or acknowledgements.
- Keep all unknown future-live deployment, processor, retention, deletion, and contact details as explicit Founder decision fields; do not assert them from local code or tests.
- Founder alone approves Academy documents/processes before go-live. Legal counsel is deferred until after go-live per Founder direction.

## Current approval status

Founder approved the fresh working draft `academy-t07-learning-platform-privacy-notice-founder-draft-v0.1.md` in chat on 2026-12-20 and authorized its use in the development acknowledgement preview. This does not make it operative for live learners; the draft still lists unresolved Founder/system-owner fields and any preview acknowledgement is test-only. See [[academy-t07-founder-decision-checklist-v0.1]].

## Implementation consequence

Until the final notice and acknowledgement decisions are supplied and approved, keep `notice_required` as a named, honest blocking state. The recently implemented display-name step may proceed independently, but it must not route learners home or claim onboarding complete while the notice gate remains required. Once the notice is approved, Arena 1 can dispatch the exact versioned copy and acknowledgment behavior for implementation and verification.
