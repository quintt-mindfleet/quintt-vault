---
title: "Academy T07 — privacy notice approval input brief"
type: vertical-kb
status: proposed
version: v0.2
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-t07-name-onboarding-reconciliation]]"
  - "[[academy-frontend-account-access-trust-screen-inventory]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, t07, privacy, notice, approval-input]
---

# T07 — approval inputs required before learner notice implementation

## Purpose

Prepare the missing input for the T07 `notice_required` learner flow without drafting or representing legal/policy copy. The Academy preview must remain blocked until an operative approved notice and acknowledgement rule exist.

## Required authoritative inputs

Qualified Indian privacy/legal review and Founder approval must supply/version-control:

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

- Do not reuse `privacy-notice-dpdp-draft-v0.2.md`: it is website-scoped, draft, and requires counsel review; learning-platform notice is marked pending.
- D-613 and D-643 establish lifecycle/contract decisions only, not final notice wording, lawful basis, rights or retention.
- Existing Account & Trust visuals are static/illustrative and do not approve fields or notice text.
- Do not infer consent, lawful basis, retention, data sharing or legal compliance from the technical API state.

## Additional source located — not approved for the T07 in-app gate

A Google Drive search surfaced `Student-Enrolment-Terms-Privacy-Notice.md` (document version 1.0, last updated May 2026). The retrieved document describes itself as a printable, signed student-enrolment form and contains institution/year/tier placeholders. The available file record does not establish qualified Indian privacy/legal review, Founder approval, current operational accuracy, or applicability to the Academy learning-platform `notice_required` flow. It is **not** an approved T07 notice or acknowledgement contract and must not be copied into the app or used to clear the gate. Qualified privacy/legal counsel and the Founder must explicitly assess applicability, gaps, current processing facts, and approve a versioned digital-platform notice and acknowledgement rules. No source notice text has been reused here.

## Implementation consequence

Until the approved inputs are supplied, keep `notice_required` as a named, honest blocking state. The recently implemented display-name step may proceed independently, but it must not route learners home or claim onboarding complete while the notice gate remains required. Once the notice is approved, Arena 1 can dispatch the exact versioned copy and acknowledgment behavior for implementation and verification.
