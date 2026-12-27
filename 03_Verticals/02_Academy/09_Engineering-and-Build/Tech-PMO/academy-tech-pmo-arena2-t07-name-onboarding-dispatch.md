---
title: "Academy Tech PMO — Arena 2 T07 display-name onboarding slice"
type: vertical-kb
status: proposed
version: v0.1
date: 2026-12-20
owner: Anand Ganesan (Founder & MD)
prepared_by: Arena 1 (CTO, vault)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-tech-pmo-phase3-round54-remediation-reconciliation]]"
  - "[[academy-tech-pmo-restart-phase-plan]]"
  - "[[academy-tech-pmo-restart-status-and-log]]"
tags: [academy, tech-pmo, phase-3, t07, onboarding]
---

# Arena 2 — T07 display-name onboarding slice

## Objective

Complete the `name_required` branch using only the existing account/onboarding API contract. Round 54 reports `/v1/onboarding/profile` is available but no frontend display-name step exists. This is a narrow T07 development slice; do not broaden it into new profile, identity, or privacy policy.

## Work

1. Inspect the current contract, API validation, response shape, and existing approved account/profile design references. Use only the required field the API actually accepts (reported as display/name); do not add optional personal data or imply a legal/privacy guarantee.
2. Implement a minimal accessible `name_required` form at the current onboarding gate, using `PATCH /v1/onboarding/profile` and handling validation, loading, retry, and server errors honestly. On success, re-fetch onboarding state; do not route home until API reports complete. Preserve the existing `complete`, `notice_required`, unavailable/error behavior.
3. Search authoritative Vault sources for approved privacy notice text and acknowledgement rules. If none is approved (the current account/access inventory says actual notice text is not established), do not author or display substitute legal text. Keep `notice_required` visibly blocked and return the exact missing approval input/source needed.
4. Add unit and browser-route tests for `name_required` → save → state refresh, invalid/error response, and unchanged notice-required block. Keep all data synthetic and avoid logging submitted names/secrets.

## Constraints and return

No database, migrations, seeds, installs, publication, deployment, release, changes to privacy policy, or PMO status/acceptance. Use existing dependencies and report Node/package-manager mismatch; do not bypass engine constraints. Return exact files, commands/results, and commit. This does not complete T07 while notice-required lacks authoritative approved content, and does not accept Phase 3.
