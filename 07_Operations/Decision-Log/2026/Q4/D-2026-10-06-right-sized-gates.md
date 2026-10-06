---
title: "D-2026-10-06 — Right-sized gates"
type: decision-log
status: living
version: v1.0
last_updated: 2026-10-06
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[Distributor-OS-Pilot-Ready-Plan-v0.1]]"
  - "[[D-2026-10-06-current-plan-scoping-and-the-golden-path]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-06-right-sized-gates.md
tags: [decision-log, process, build-discipline, distributor-os]
---

# D-2026-10-06 — Right-sized gates

## Status

**decided** by ctopod (Engineering decision authority); AG informed 2026-10-06.

## Context

Every change received the same verification regardless of risk. Commit `5958a13` (usage metering) was 296 lines, of which about two thirds were tests and bookkeeping and the function itself about 30 lines. Each packet hand-edited six to eight files only to keep counts in step (live-check total, README, parser count, policy table numbers, two stale labels), and those edits caused several aborts. About eight guard failures in this stretch traced to ctopod assumptions that were not measured, and the vault was updated after every packet. The discipline did find real defects (an unqualified DELETE blocked behind PostgREST, double billing after a re-plan, an allocator crash on duplicate SKUs), so it stays where those risks live.

## Decision

1. **Tiers.** Tier 1 (money, stock, tenant isolation, authentication, staff collections and handover, import of money columns): the full gate, meaning a billing block on both image tags, live checks and a non-vacuity check on grants. Tier 2 (planner inputs: location, standing orders, vehicles, non-money import): one short billing block (grant, actor, refusal, happy path), three to five live checks, one image locally with both in CI. Tier 3 (UI, read-only endpoints, configuration): unit tests, typecheck and one smoke check.
2. **Counts are derived, not hand-edited.** The next packet that touches the live-check total, the parser count, the policy numbers or the d140 and authz labels makes them derived (closes C121).
3. **Vault cadence.** Decisions are recorded immediately; the build-state register is updated at each work-package boundary, not after every packet.
4. **No CI polling.** Push and continue; read the result when needed.
5. **One packet per capability**, and a discovery packet only when the pattern is not already known. Measure before specifying.
6. **Release gate unchanged:** the golden path passes before any demonstration, and later against the hosted deployment.

## Consequences

Per-packet cost for most work roughly halves (estimate). The risk is a missed defect in Tier 2 or 3 work; the golden path and the live suite remain as the backstop.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-06 | Birth. Risk tiers, derived counts, vault cadence. | ctopod (Engineering) |
