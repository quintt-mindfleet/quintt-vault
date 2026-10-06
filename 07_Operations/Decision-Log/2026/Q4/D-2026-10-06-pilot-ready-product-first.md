---
title: "D-2026-10-06 — Pilot-ready product first, and the core reset"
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
  - "[[Distributor-OS-Build-State-Register-v0.1]]"
  - "[[P-2026-10-06-core-reset-and-pricing-unit]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q4/D-2026-10-06-pilot-ready-product-first.md
tags: [decision-log, scope, distributor-os, pilot-ready]
---

# D-2026-10-06 — Pilot-ready product first, and the core reset

## Status

**decided** by AG (core, policies, scope) on 2026-10-06; plan and process by ctopod. These are working assumptions until Strategy ratifies the matching canon changes (see the proposal).

## Context

Development began about 15 days earlier on an expectation of roughly 5 days to a demoable product. On 2026-10-06 the build was well short of that. The inherited code failed at every core-loop step when first run end to end, and the scope had grown (three price models, GST and non-GST, an AI tier with token metering, OpenAPI, governance, automated onboarding). AG then described the actual core of the product in his own words, and nine documents written in January and February 2026 were reviewed against it. They disagree with each other and with that description on customer size, price, the staff's access to money, and the headline value.

## Decision

1. **The product core is AG's description**: B2B distributors of milk and curd; the 15 to 20 day territory-learning pain; Excel in, on-site location capture, cadences from existing counts, staff seeing locations, SKUs and dues; cash and UPI; and the system's job is to record activity and make it available. Everything else is additional benefit.
2. **Goal: a pilot-ready product first**: demonstrable, able to onboard a pilot with real data, with staff running a day from their phones and a hosted deployment. Governance depth, intelligence, ROI tooling, plan limits and similar work are deferred, not dropped.
3. **Staff see dues for their assigned shops and record collections** (CASH or UPI with a reference) as *unconfirmed* until a manager confirms the handover. Every step is event-logged. This overrides the staff's "no financial access" in the product specification.
4. **Inventory tracking is off by default.** Plans run from standing quantities; FIFO is an add-on.
5. **Pricing is validated with real distributor data before any pilot quote.** The billable unit is for Strategy to decide.
6. **No pilot customer exists** and MYLK is no longer a client. Clients are approached when the product is ready.

## Alternatives

- **Continue the full governed build first** — rejected: it would reach a demo no earlier than late October and would not exercise the riskiest assumptions (onboarding and the staff experience).
- **A clickable prototype shown to distributors first** — set aside: no pilot or friendly distributor exists to show it to.

## Consequences

- The backlog is re-ordered around work packages WP0 to WP8 (see the plan). Debts outside them wait.
- A mobile staff app and a manager console enter scope; the earlier hold on frontend work is assumed lifted (open item).
- Staff-handled cash needs a handover confirmation to keep the governance story intact.
- Pricing in the January and February documents (three different versions) cannot be quoted to a customer.

## Open

- Pilot UI v1: built to be kept (assumed) or thrown away.
- GST treatment for milk and curd; hosting region; the billable unit and price.

## Evidence

Nine documents (technical specification, canonical product specification v2.0, board summary, business architecture, economic architecture, Phase II addendum, routing, frontend specification, contract test harness) read against AG's description; build state at `89e29c6` (live suite 355 checks, billing suite 271 assertions).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-06 | Birth. Core reset, pilot-ready-first goal and the three agreed policies. | ctopod (Engineering) |
