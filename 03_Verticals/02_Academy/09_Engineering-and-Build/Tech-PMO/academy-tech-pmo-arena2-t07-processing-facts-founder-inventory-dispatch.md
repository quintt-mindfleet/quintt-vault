---
title: "Academy Tech PMO — Arena 2 T07 processing-facts inventory for Founder review"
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
tags: [academy, t07, privacy, data-inventory, founder-review]
---

# Arena 2 — current-state T07 processing facts inventory (read-only)

## Purpose

The Founder needs authoritative current-state facts to review a fresh Academy learning-platform privacy notice before go-live. Create a source-cited inventory for Founder review and system-owner confirmation; do not draft notice copy or make legal conclusions. Per Founder direction, legal counsel is deferred until after go-live.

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

Return a Founder-facing factual inventory and a gap list grouped as:
1. facts established by Vault/current Academy source;
2. development/live operational facts requiring system-owner confirmation;
3. decisions/questions requiring Founder approval;
4. controls that should remain blocking until answered.

Use only the authoritative Vault for requirements and source criteria. Do not refer to external or legacy notices as inputs; the new platform notice is to be authored fresh from Vault facts and Founder decisions.

## Guardrails

Read-only audit; no code, tests, content, docs, database, fixtures, secrets/PII access beyond source material, installs, or live API/account probing. No notice copy, legal advice, consent model, or compliance claim. No matrix/PMO/status/acceptance changes. Preserve all preview servers. Report evidence limits and exact source paths; Arena 1 will reconcile before presenting the facts and fresh draft to the Founder. No pre-go-live counsel involvement.
