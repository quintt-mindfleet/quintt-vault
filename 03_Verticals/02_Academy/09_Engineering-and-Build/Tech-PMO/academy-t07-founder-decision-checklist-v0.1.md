---
title: "Academy T07 — Founder decisions to finalize the approved working notice draft"
type: vertical-kb
status: awaiting-founder-decisions
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-t07-learning-platform-privacy-notice-founder-draft-v0.1]]"
  - "[[academy-tech-pmo-t07-privacy-notice-approval-brief]]"
  - "[[academy-tech-pmo-phase3-t07-processing-facts-inventory-reconciliation]]"
tags: [academy, t07, founder-decisions, privacy]
---

# Founder decisions — T07 working notice draft

The Founder approved the fresh notice draft as a **working baseline** on 2026-12-20. The draft is not operative or publishable until the following facts/decisions are confirmed and the final version is approved. This checklist contains no legal recommendations; it only exposes unresolved product and operational choices from the Vault inventory.

## A. Development-stage statement

- [ ] Confirm the notice should state that Academy is in development, no real learners have joined, and real signup begins only after go-live.
- [ ] Confirm whether any external testers (not staff) will be allowed before go-live. If yes, specify what data they may enter and the applicable handling instructions.

## B. Categories and purposes for the future live service

For each, confirm include/exclude and purpose:
- [ ] Account email, password credential, verification/session records.
- [ ] Display name.
- [ ] Lesson progress/completion and timestamps.
- [ ] Practice responses and lesson reflections (currently browser/device-local only in the reported implementation).
- [ ] Support requests and free-text messages.
- [ ] Optional-memory setting/state.
- [ ] Assessment/review/certification records (currently reported absent from this implementation).
- [ ] Audio/tutor/AI interaction data (currently no AI provider or microphone/transcription path reported in source).
- [ ] Analytics, access/proxy logs, diagnostics, or other telemetry (deployed behavior unknown).
- [ ] Other category/purpose (Founder specifies).

## C. Deployment and recipient facts

System-owner confirmation before release:
- [ ] Hosting/operator and processing/storage locations.
- [ ] Database, backups, logs, retention and deletion arrangements.
- [ ] Email/verification delivery provider, if any.
- [ ] Other service providers/processors and what each receives.
- [ ] Staff roles that can access account/progress/support data and purpose of access.
- [ ] Any future AI, analytics, speech, or other vendor; enabled/disabled state.

## D. Retention, requests and contact

- [ ] Founder sets retention period or criteria for each server-side data category.
- [ ] Founder decides handling for account closure, correction, deletion, and export requests; distinguish supported capability from future plans.
- [ ] Founder approves the privacy request/contact channel and accountable owner.
- [ ] Founder decides how browser-local data on shared devices is described and what controls are supported.

## E. Notice acknowledgement and gating

- [ ] Notice identifier and version.
- [ ] Effective date and audience.
- [ ] Exact acknowledgement action/text; confirm acknowledgement is required before learner access can continue.
- [ ] Refusal behavior and what remains unavailable before acknowledgement.
- [ ] Optional choices, if any, and whether any are independent of core access.
- [ ] Notice changes that require renewed acknowledgement; handling of old acknowledgements.
- [ ] Accessible presentation and localization owner.

## Approval boundary

Once these items are resolved, Arena 1 can prepare the final clean version for Founder review and then dispatch implementation/verification. Until then, keep T07 `notice_required` non-completing. Founder approval of this working draft does not approve the unchecked items, switch the gate, mark T07 accepted, or close Phase 3. No pre-go-live legal counsel involvement; Founder may decide whether to involve counsel after go-live.
