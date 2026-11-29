---
title: "Academy — Communications functional specifications batch"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-payments-communications-detailed-specification-v1.1]]", "[[academy-user-experience-and-journeys-v0.3]]", "[[academy-communications-delivery-contract-v0.1]]", "[[academy-communications-account-verification-v0.1]]", "[[academy-communications-organisation-verification-v0.1]]", "[[academy-communications-invitation-seats-v0.1]]", "[[academy-communications-payment-uncertainty-v0.1]]", "[[academy-communications-learning-entitlement-v0.1]]", "[[academy-communications-assessment-certificate-v0.1]]", "[[academy-communications-faculty-pathway-v0.1]]", "[[academy-communications-tutor-memory-v0.1]]", "[[academy-communications-support-handoff-v0.1]]", "[[academy-communications-safety-denial-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Communications/academy-communications-specification-batch-v0.1.md"
tags: [academy, communications, functional-specification, draft]
---

# Communications functional specifications batch

> **Draft functional requirements for Founder review.** Source requirements prevail. Message IDs, wording, timing beyond explicitly approved rules, channel/provider and delivery mechanisms are proposals—not authorised live communications. Checks are unexecuted; no real person or system was contacted.

## Purpose

These 12 documents convert [[academy-payments-communications-detailed-specification-v1.1|PC-08–12]], [[academy-user-experience-and-journeys-v0.3|approved journeys]] and relevant component rules into a message catalogue and delivery behaviour for the Academy application. They define *when a candidate message is needed, who may receive it, what it may safely say and how to handle uncertain delivery*. They are Academy-specific and do not select a messaging vendor or authorise sending.

| File | Coverage |
|---|---|
| [[academy-communications-delivery-contract-v0.1|Common delivery contract]] | Recipient, authorisation, message states, deduplication and failure. |
| [[academy-communications-account-verification-v0.1|Account and email verification notices]] | Account verification and secondary-address lifecycle |
| [[academy-communications-organisation-verification-v0.1|Organisation verification notices]] | Organisation review status and delays |
| [[academy-communications-invitation-seats-v0.1|Invitation, seat and credit notices]] | Invitations, reservations and credits |
| [[academy-communications-payment-uncertainty-v0.1|Purchase, payment and reconciliation notices]] | Payment and access reconciliation |
| [[academy-communications-learning-entitlement-v0.1|Learning, entitlement and content notices]] | Learning access, expiry and content |
| [[academy-communications-assessment-certificate-v0.1|Assessment, outcome and certificate notices]] | Human assessment and certificates |
| [[academy-communications-faculty-pathway-v0.1|Faculty and FQP pathway notices]] | Candidates, qualification and assigned work |
| [[academy-communications-tutor-memory-v0.1|Tutor, AI and memory notices]] | AI disclosure, preferences and memory |
| [[academy-communications-support-handoff-v0.1|Support and human handoff notices]] | Support request and handoff |
| [[academy-communications-safety-denial-v0.1|Persona denial, pause and incident notices]] | Denials, pause, recovery and incidents |

## How to interpret the catalogue

- **Source obligation** states an already approved communication rule. **Candidate** is a proposed product detail or template; review it without treating the example copy or timing as an approved legal notice. Where the source requires a notice but not a channel or time, those remain open.
- All in-app views and sends require recipient/account, current role, purpose, resource and independent policy checks. Ordinary email goes to the current active address. Only expressly approved secondary verification, eligible renewal and recovery exceptions may use secondary B after their prerequisites. A destination captured at event time is not automatically valid at send time.
- Each entry gives safe content as **facts/actions**, not a demand to place private data in email. Templates must not reveal passwords, codes except in appropriately protected verification flow, raw answers, private chat, faculty notes, payment details or unpublished plans/prices. External text must avoid account enumeration.
- `queued`, `provider accepted`, `delivered` (only where independently verifiable), `failed` and `unknown` are different. A send attempt is not proof of receipt, payment, enrolment, qualification or resolution. Idempotency protects effects; preserve attempt evidence and reconcile uncertainty.
- Mandatory persona-denial review is separate from a user notification; aggregate alerts do not replace individual events. A pause is not automatically a user-request denial. Support and release decisions remain human-governed.

No exact template, preference setting, retention duration, delivery SLA or provider is decided here. Programme/script inputs are locked and are not rewritten. [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG amendment]] and [[academy-a11-authority-followup-batch-v0.1|#648 follow-up]] remain separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-linked message requirements and candidate checks; no send or testing. |
