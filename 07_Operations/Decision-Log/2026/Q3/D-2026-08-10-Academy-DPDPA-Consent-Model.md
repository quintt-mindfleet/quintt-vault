---
title: "Decision — Academy B2C Data Fiduciary Designation & DPDPA Consent Model"
type: decision-log
status: locked
version: v1.0
last_updated: 2026-08-10
decision_date: 2026-08-10
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
persona_routing: [masterpod]
related:
  - "[[AI-Governance-Framework-v1.0]]"
  - "[[Academy-Platform-Data-Model-and-RLS-v1.0]]"
  - "[[MindFleet-Academy-Platform-Programme-Charter-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q3/D-2026-08-10-Academy-DPDPA-Consent-Model.md
tags: [decision-log, academy-platform, dpdpa, data-fiduciary, consent-model]
---

# Decision — Academy B2C Data Fiduciary Designation & DPDPA Consent Model

## Context
academy-api's consent-handling code (POST /v1/consents, POST /v1/enrollments, 
POST /v1/signals) was written against an append-only consent-event ledger. 
The live `dpdpa_consents` table implements a current-state boolean instead — 
two different compliance designs, causing all three endpoints to fail live. 
This also intersects the open controller/processor flag from the June 19 
code audit (Flag 1, RED — no fiduciary designation present in code).

## Decision
1. **Data Fiduciary for Academy B2C = Quintuple Technology Private Limited.** 
   No institution sits in the chain for this product line; the institution-
   as-fiduciary carve-out (AI-Governance-Framework-v1.0, per-product-line 
   scoping, 2026-06-20) does not apply here. Every Academy consent record 
   carries `controller: "Quintuple"` — fixed, not conditional.
2. **Consent model = append-only event ledger, not a boolean snapshot.** 
   Table: `consent_events(id, tenant_id, user_id, purpose, action[grant|
   withdraw], policy_version, controller, created_at)`. No UPDATE/DELETE 
   policy — same immutability pattern as `audit_log` and `command_read_log`.

## Rationale
- DPDPA's withdrawal right requires demonstrable history — when consent 
  existed, when it was withdrawn — which a boolean cannot represent.
- Consistent with the platform's existing append-only governance pattern 
  (audit_log, command_read_log); a boolean consent table would be the one 
  architectural exception with no compliance justification for being one.
- The existing academy-api code was already written correctly against this 
  model — the database was the lagging artifact, not the code.
- Accommodates the parked minors/guardian consent question without a second 
  migration when that ruling eventually happens (not decided now).

## Scope
- Applies to academy-* repos only. edu-os-* is unaffected and continues its 
  own build independently.
- Bedrock DPA / DPDPA Counsel sign-off (Launch Gate LG-3) still applies as 
  the pre-launch review checkpoint; this entry supplies the ruling that 
  review will confirm against, not a substitute for it.

## Effect
academy-api's consent-gated code paths (enrollment, signals, consent 
recording) are unblocked to implement against `consent_events` immediately.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-08-10 | Initial decision log entry — Quintuple Technology Private Limited designated Data Fiduciary for Academy B2C; consent model locked to append-only event ledger (`consent_events`); unblocks academy-api consent endpoints. |
