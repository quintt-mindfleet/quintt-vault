---
title: "D-2026-10-06 — Current-plan scoping and the golden path"
type: decision-log
status: living
version: v1.0
last_updated: 2026-10-06
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[Distributor-OS-Build-State-Register-v0.1]]"
  - "[[Distributor-OS-Build-Backlog-v0.1]]"
  - "[[D-2026-10-05-planner-is-the-database-engine]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-06-current-plan-scoping-and-the-golden-path.md
tags: [decision-log, planner, allocation, billing, live-suite, distributor-os]
---

# D-2026-10-06 — Current-plan scoping and the golden path

## Status

**decided** by ctopod (Engineering decision authority); AG informed 2026-10-06.

## Context

A re-planned run keeps every earlier version's rows forever (D119), and a stop can end SKIPPED or FAILED. The first end-to-end run through the API found that four consumers read "every line item of the run": allocation (reserved double after a re-plan), the confidence score, the stock-sufficiency check, and invoice generation (billed superseded versions and undelivered stops). It also found that two stops buying the same SKU could not be allocated at all, and that `dpe_persist_plan` could never complete behind PostgREST because Supabase loads pg_safeupdate for that role.

## Decision

1. `DispatchLineItemRepository.findByRunId` takes a required scope. `CURRENT` returns the line items of the run's current version for every stop and serves allocation, confidence and stock sufficiency. `DELIVERED` returns the same restricted to stops that were DELIVERED and serves single and batch invoicing. A new caller must choose.
2. Allocation reserves per SKU: demand is summed across stops before the allocator, because the reservation table holds one row per (run, batch). Making the database function aggregate as well is recorded as C117.
3. A function in schema `public` must not contain a DELETE or UPDATE with no WHERE clause, because PostgREST's role refuses it. Billing block `d152` scans every function source and fails the suite on one.
4. The live suite that goes through the running API is the gate for behaviour a direct database connection cannot show. The golden path (plan, re-plan, approve, allocate, start, deliver, skip, complete, invoice, pay) is part of it and asserts stock, reservations, ledger, billing and journal at each stage.

## Alternatives

- **Filter in each caller** — rejected: five callers would each need the same version and status logic, and a sixth would be unguarded.
- **Add a view of the current plan** — deferred: sensible once more consumers exist; the required parameter solves the present problem with no migration.

## Consequences

- Billing is correct for partial delivery at stop level; quantity-level partial delivery is not modelled.
- Reservations are still not reconciled at override or completion (C102), which needs its own design before a pilot runs an override.
- Usage is counted per tenant (D153, `5958a13`) but the billable unit and plan limits are a pricing decision for Strategy; enforcement waits for it.

## Evidence

Live suite 330 checks, 0 failed; billing suite 25 blocks, 250 assertions on both image tags; the first golden-path run failed six checks, all traced to the allocation defect, and passed after it was fixed. Commits `7c74aad`, `070b08b`, `84116a0`, `d3db13a`.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-06 | Birth. Logs the line-item scopes, per-SKU reservation, the unqualified-DML scan and the golden path as a gate. | ctopod (Engineering) |
