---
title: event_journal Schema Mismatch and 17 Fictional Table References (D140-B)
type: vertical-kb
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-09-27
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod]
related:
  - "[[Distributor-OS-Table-event_journal-v1.0]]"
  - "[[Distributor-OS-Spec-SPEC-EJ-001-Event-Journal-Architecture-v1.0]]"
  - "[[Distributor-OS-Spec-FIN-SPEC-001-Financial-Documents-and-Payment-Recording-Model-v1.0]]"
  - "[[Distributor-OS-ADR-FIN-002-SKU-Pricing-and-Invoice-Payment-Terms-Model-v1.0]]"
vault_path: 03_Verticals/01_Distributor-OS/Product-Architecture/Distributor-OS-Escalation-D140-B-event_journal-Schema-Mismatch-and-17-Fictional-Tables-v1.0.md
tags: [distributor-os, escalation, data-model, D140]
---

# event_journal Schema Mismatch and 17 Fictional Table References (D140-B)

**ESCALATED, NOT REMEDIATED.** Two related findings from the same discovery
arc; both require decisions this pass cannot make unilaterally.

## Finding 1 — `event_journal`: missing `actor_role` concept, not a naming mismatch

The real table (confirmed on a freshly-replayed 56-migration database)
requires:

tenant_id uuid not null
event_type text not null
actor_user_id uuid null
actor_role text not null CHECK (actor_role IN ('ADMIN','MANAGER','STAFF','SYSTEM'))
ref_type text not null
ref_id uuid not null
dispatch_run_id uuid null
dispatch_version int null
payload jsonb not null


`EventJournalRepository` and its ~20+ call sites write
`user_id`/`event_category`/`entity_type`/`entity_id`/`metadata` — none of
which are columns on this table — and never supply `actor_role` under any
name. This is not a rename: **the application has no representation of an
actor's role anywhere in the event-logging call path**, so no column mapping
closes it. Every `logEvent` call fails on insert.

**Blast radius, live-proven on a fresh database, not inferred:**
- `dispatch_run_service.ts` logs *after* the operation it audits has already
  committed (create, approve, cancel, start, complete — 5 call sites). Every
  one of these currently returns a 500 to the caller for a dispatch operation
  that actually succeeded, with no audit record written.
- The same after-commit-then-throw pattern repeats across `SignupService`,
  `OnboardingService`, `AuthService`, `TenantBootstrapService`,
  `ai_gateway_service`, `TenantUsageService`, `MembershipService`,
  `prompt_safety_service` — roughly 20+ call sites total.
- `payment_service.ts` is the sole exception: it wraps `logEvent` in
  try/catch. Payments therefore succeed with **no audit trail and no visible
  symptom**, the opposite failure mode from every other caller. An audit
  system that fails loudly everywhere except the one path governed by
  `FIN-SPEC-001`'s non-negotiable reconstruction guarantee is the worst
  combination of the two failure modes.
- Read methods (`findByEntity`, `findByEntityChronological`) filter on the
  same nonexistent columns (`entity_type`/`entity_id`) and swallow the
  resulting query error via `if (error) return []` — the identical pattern
  D139a found and fixed in `DispatchLineItemRepository`. `event_replay_engine.ts`
  is built on `findByEntity`, so replay and export currently produce a
  silently empty history rather than an error.

**Open questions for resolution:**
1. What determines `actor_role` at each call site? Candidates: always derived
   from the caller's `tenant_memberships` role at request time; a fixed
   `SYSTEM` value for backend/dispatch-RPC-triggered events with no human
   actor; or a per-service mapping decided case by case.
2. Do `ref_type`/`ref_id` fully replace the code's `entity_type`/`entity_id`
   concept as a 1:1 rename, or was a distinct reference vocabulary intended
   (e.g. `ref_type` scoped more narrowly than the entity taxonomy the code
   currently uses)?

## Finding 2 — 17 of 34 tables referenced by `src/repositories/*.ts` do not exist

Discovered by a full sweep prompted by Finding 1, now enforced going forward
by a committed, CI-verified conformance check
(`scripts/table-conformance.mjs`, commit `a890f92`). The canonical, current
list with recorded reasons lives in `table-conformance-allowlist.json` in
`mindfleet-core-api` — this document summarizes rather than duplicates it.

**AI-usage tier — 8 of 17.** `ai_conversations`, `ai_conversations_archive`,
`ai_prompt_logs`, `ai_prompts`, `ai_request_log`, `ai_request_logs`,
`ai_usage`, `ai_usage_monthly_summary`. Two apparent near-duplicate efforts
exist within this cluster — `ai_request_log` vs. `ai_request_logs`
(singular/plural, two separate repository files) and `ai_prompts` vs.
`ai_prompt_logs` — and neither member of either pair resolves to a real
table. This pattern (two spellings, both wrong) suggests uncoordinated
parallel work rather than a single typo. The real, existing AI table is
`ai_requests` (singular, confirmed on the replayed database); no repository
references it.

**Already tracked elsewhere.** `sku_catalog` is the NaN-price gap already
scoped for resolution via `sku_prices` (ADR-FIN-002/D139b) — no separate
decision needed here.

**Plausible existing counterpart, never wired.** `invoice_line_items` (real
table: `invoice_lines`, which `issue_invoice`/`save_invoice_transactional`
already write to correctly — `InvoiceLineItemRepository` appears to be dead
code from before D121–D137's billing rebuild). `shop_cadence` (real
mechanism: `shops.cadence`, a jsonb column, specified in canon).
`tenant_configs` (candidate: `tenant_settings`, unconfirmed).

**Concept may never have reached the schema.** `credit_limits`,
`tenant_plan_state`, `usage_counters`, `tenant_usage_counters`,
`feature_flags` (candidate mechanism: `tenant_settings.feature_flags`
jsonb, unconfirmed).

**Open question for resolution:** was the AI-usage tier ever fully specified
and built against real tables at some point, making this drift from a working
state, or was it scaffolded against a schema that was never implemented? This
determines whether the fix is "re-point existing repositories at existing
tables" (small) or "specify and build a new subsystem" (large).

## Consequences

- Positive: both findings are now impossible to silently reintroduce further
  — `table-conformance.mjs` fails the build on any *new* fictional table
  reference (the 18th), and the pattern (schema-fiction hiding behind a
  fully-mocked test suite) is documented for future repository work to avoid.
- Negative: the audit trail (`event_journal`) is non-functional today across
  roughly 20+ call sites, and the AI-usage tier is entirely non-functional.
  Neither is fixed by this document — both need a decision before code
  changes.
- Deferred: `event_journal`'s repair should happen before Distributor OS is
  treated as production-ready for any tenant, given `FIN-SPEC-001`'s explicit
  audit-reconstruction requirement. The AI-usage tier's priority depends on
  whether AI features are currently in the near-term roadmap.

## Spec Link
- `SPEC-EJ-001`, `FIN-SPEC-001`, `ADR-FIN-002`
- `table-conformance-allowlist.json` (mindfleet-core-api, commit `a890f92`)

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-27 | Initial creation. Documents the event_journal actor_role gap (blast radius: ~20+ call sites, false-failure-after-success pattern, payment_service.ts's silent-swallow exception) and the 17-table conformance finding (AI-usage tier accounts for 8). Both escalated pending KB-reviewed decisions; neither remediated in this pass. | ctopod (Engineering) |