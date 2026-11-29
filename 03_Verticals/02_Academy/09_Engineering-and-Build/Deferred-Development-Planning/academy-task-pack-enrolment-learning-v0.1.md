---
title: "Academy — Task pack — enrolment and learning"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-development-execution-backlog-v0.1]]", "[[academy-data-design-content-learning-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/09_Engineering-and-Build/Deferred-Development-Planning/academy-task-pack-enrolment-learning-v0.1.md"
tags: [academy, development-planning, pmo, draft]
---

# Task pack — enrolment and learning

> **Draft for Founder review.** Planning only: no development, environment, access, deployment or production release is authorised by this document. No checks below have been executed.

## DEV-T005 — entitlement and assignment
**Outcome:** model a bounded synthetic enrolment flow in which purchase, qualification and assignment are distinct. **Sources:** [[academy-component-spec-enrolment-eligibility-v1.0]], [[academy-data-design-entitlement-payment-v1.0]], [[academy-contract-design-organisation-payment-v1.0]]. **Prerequisites:** T004; relevant seat, payment, expiry and transaction decisions. **Acceptance/checks:** bundle purchase can precede qualification but does not assign an ineligible learner; credit tiers at ≤20%, >20–50%, >50%; invitation reserves and cancellation/expiry releases credit; concurrent retries cannot consume twice. Test edges with approved precision only; unresolved precision blocks affected implementation. No real payment integration.

## DEV-T006 — authorised learning access
**Outcome:** enforce a small written-lesson access path and distinguish prepared audio and teaching Tutor. **Sources:** [[academy-component-spec-content-experience-v1.0]], [[academy-data-design-content-learning-v1.0]], [[academy-contract-design-learning-assessment-v1.0]]. **Prerequisites:** T004–T005 and approved file access design. **Acceptance/checks:** only two free written/prepared-audio lessons without teaching Tutor; FDE beyond those requires full verified AG completion including formal gates; metadata does not confer file access. Test direct and sponsored scopes, denied/deactivated/expired access and unavailable file service; preserve authorised reading on Tutor outage where possible. Use synthetic content; no upload or generation. Actual programme and scripts remain locked.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Initial execution-oriented authoring; no implementation or gate claimed. |
