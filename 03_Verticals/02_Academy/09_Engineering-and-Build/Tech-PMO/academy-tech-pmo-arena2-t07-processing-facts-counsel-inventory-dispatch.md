---
title: "Academy Tech PMO — Arena 2 T07 processing-facts inventory for counsel"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-t07-privacy-notice-approval-brief]]"
  - "[[academy-tech-pmo-t07-drive-source-triage-reconciliation]]"
tags: [academy, t07, privacy, data-inventory, legal-review]
---

# Arena 2 — current-state T07 processing facts inventory (read-only)

## Purpose

Qualified Indian privacy/legal counsel and Founder approval are blocked on authoritative facts for the learning platform. Create a source-cited current-state inventory to support that review; do not draft notice copy or make legal conclusions.

## Scope to inspect

At current Academy HEAD, inspect source/config/schema/migrations/contracts/docs for actual or intended learner data handling across:
- identity/account and display name/email; auth/session and onboarding acknowledgment fields/version;
- lesson progress/completion and resume checkpoints;
- practice reflections/answers and scenario selection;
- assessment/submission/grades/certification if present in Phase 3 scope;
- AI/tutor prompts, responses, audio/transcription/voice, safety logs or telemetry;
- support/contact, analytics, error/logging and third-party processors;
- storage locations, API routes, databases, localStorage/device storage, network vendors, retention/deletion/withdrawal, access roles and data exports.

For each item distinguish: implemented & exercised; implemented but not exercised; preview/mock-only; planned/absent; unknown. Cite exact paths/symbols/schema fields and any source of actual runtime confirmation. Clearly separate repository intention from deployed production facts. Do not infer retention, lawful basis, controller/processor roles, consent validity, data location, or deletion guarantees from code alone.

## Deliverable

Return a counsel-facing factual inventory and a gap list grouped as:
1. facts established by source;
2. runtime/deployment facts requiring system-owner confirmation;
3. decisions/questions requiring counsel/Founder;
4. controls that should remain blocking until answered.

Do not copy, adapt, or rely on the Drive enrolment notice as app notice text. Mention it only as a separate candidate artifact not established as platform-applicable or approved.

## Guardrails

Read-only audit; no code, tests, content, docs, database, fixtures, secrets/PII access beyond source material, installs, or live API/account probing. No notice copy, legal advice, consent model, or compliance claim. No matrix/PMO/status/acceptance changes. Preserve all preview servers. Report evidence limits and exact source paths; Arena 1 will reconcile before forwarding for qualified counsel/Founder review.
