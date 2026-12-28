---
title: "Academy learning-platform privacy notice — fresh Founder-review draft"
type: vertical-kb
status: founder-approved-working-draft
version: v0.1
as_of: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-t07-privacy-notice-approval-brief]]"
  - "[[academy-tech-pmo-phase3-t07-processing-facts-inventory-reconciliation]]"
tags: [academy, t07, privacy, founder-review, draft]
---

# MindFleet Academy learning platform — privacy notice

> **Founder-approved working draft v0.1 — authorized for development-preview acknowledgement UI only; NOT operative for live learner signup or public launch.**
> Founder approval recorded in chat on 2026-12-20 authorizes this fresh draft as the working baseline and explicitly permits its use in the development learner-acknowledgement preview. It does not resolve the remaining Founder/system-owner checklist items or authorize real-user consent, live onboarding, external publication, or a compliance claim. Any preview acknowledgement is test-only. This document is not legal advice and does not claim compliance with the Constitution of India or any statute. Per Founder direction, legal counsel is not involved before go-live; counsel review may be considered after go-live.

## 1. Current service status

MindFleet Academy is currently in development. The Founder reports that no real learners have joined the Academy platform; real learner signup is intended only after go-live. Development previews and tests may use synthetic accounts and test data. **Do not enter real personal information into a development preview.**

This notice is a working draft for a future live Academy learning platform. It does not make the development preview a live service or treat a test account, fixture, simulated state, or preview acknowledgement as a real learner account, consent, or notice acceptance.

## 2. Information the platform is designed to handle

The current Vault inventory describes the following categories in the development implementation. Before this notice is approved for live use, the Founder must confirm that each category and purpose remains accurate for the release:

- **Account and access:** email address, password verifier (the password itself is not stored by the described implementation), verification/session records, and display name.
- **Learning progress:** lesson identifier, started/completed state, and update time associated with an account.
- **Support requests:** account email and the free-text message submitted to support.
- **Saved on the learner’s device:** lesson position, lesson reflections, practice responses, and scenario selection. The current implementation stores these in browser storage; the Vault inventory reports no server endpoint for these items.
- **Development-only records:** synthetic account, fixture, and preview state may be present in local development/test environments. These are not evidence of real learner enrolment, consent, or acknowledgement.

**Founder confirmation required before release:** whether any additional category is collected or generated in the actual deployment, including analytics, access/proxy logs, assessment records, audio/voice interactions, or support metadata.

## 3. Why information is used

The development implementation uses account information to provide account access and onboarding, progress data to show learning progress, and support messages to receive support requests. Some learning responses and lesson position are saved only in the browser on the device currently used.

**Founder decision required:** confirm the final purposes, whether each category is necessary or optional, whether optional-memory settings will be available, and whether any additional live-service purpose exists. No purpose or legal basis is asserted by this draft.

## 4. Storage and service providers

The Vault inventory describes a local development PostgreSQL database for account, progress, and support records; browser storage for the device-local items listed above; and a local filesystem path for optional lesson audio. It does not establish any live hosting provider, production location, backup, log collection, email/SMS provider, or other live-service processor.

**Founder/system-owner confirmation required before release:** identify the actual live service operator and hosting/data locations; database, backup and log arrangements; all providers that receive or can access learner information; and whether any such arrangement differs from the current development implementation. This section must be completed from confirmed deployment facts, not inferred from code.

## 5. Retention, deletion, and copies

The Vault inventory reports no approved retention policy for profile, progress, support messages, notice acknowledgements, or staff audit records, and no learner-facing export or account-deletion capability in the current implementation. Browser-local learning responses may remain in the browser profile until removed by the user or browser/device controls; exact behavior can vary by browser and managed-device settings.

**Founder decision required before release:** set retention periods or criteria for each server-side category; confirm backup/log retention; define how an account closure, deletion request, or other removal request will be handled; and decide what learner-facing controls and limitations must be explained. This draft makes no deletion or erasure guarantee.

## 6. Sharing and access

The source inventory reports account-scoped access controls in the development API and internal staff roles. It does not establish the live operator’s staff roster, deployment access, or production security configuration. It reports no AI/model provider, advertising SDK, analytics SDK, or email/SMS delivery provider in the reviewed Academy repository; that repository finding is not a claim about any external deployment.

**Founder/system-owner confirmation required before release:** confirm who may access live account, progress, and support information; the purpose and safeguards for that access; any service providers or other recipients; and whether any AI, analytics, communications, or other processing is enabled.

## 7. Learner choices and requests

The current development implementation does not provide learner-facing export or account deletion. The Vault inventory describes an optional-memory setting endpoint, but its live availability and meaning must be confirmed before it is described as a learner choice.

**Founder decision required before release:** identify the operational channel for privacy-related questions or requests; confirm what access, correction, withdrawal, deletion, or other request handling will actually be supported and within what process; and distinguish it from ordinary support requests. No contact details or response-time promise are inserted here because none is confirmed in the Vault facts.

## 8. Notice acknowledgement and access to the platform

The API currently recognizes an implementation identifier `direct-v0`; the Vault evidence says this identifier is not approval evidence and the learner UI does not complete the notice-required gate. It must not be treated as an approved notice version, consent record, or acknowledgement.

**Founder approval required before release:** approve the exact notice version and effective date; exact acknowledgement text/action; whether acknowledgement is required or optional; any separate choices; what remains unavailable before acknowledgement; refusal/withdrawal behavior; and which notice changes require renewed acknowledgement. A preview fixture or simulated “complete” state is not an actual learner acknowledgement.

## 9. Questions and contact

**Not yet approved.** Insert only the Founder-approved Academy contact channel and identify who receives and handles privacy-related requests. Do not use a personal or operational contact without explicit Founder approval.

## 10. Approval checklist — do not publish until complete

- [ ] Founder confirms development/live scope and intended audience.
- [ ] Founder confirms every information category and purpose against the deployed service.
- [ ] System owner confirms hosting, locations, providers/processors, logs, backups, access roles, and retention.
- [ ] Founder approves retention, deletion/request handling, and contact process.
- [ ] Founder approves notice identifier/version, effective date, acknowledgement wording, refusal path, and re-acknowledgement rules.
- [ ] Founder approves accessible presentation and localization plan.
- [ ] Notice is version-controlled, linked to the approved acknowledgement implementation, and its effective state is verified before onboarding can complete.

Until the checklist is resolved and the implementation reflects the final approved version, this document remains a working draft for development preview only. The dev preview may exercise a clearly test-only acknowledgement; do not treat it as real learner consent or final live T07 completion. After go-live, the Founder may decide to obtain legal counsel review; this draft does not substitute for such a later review or establish legal compliance.
