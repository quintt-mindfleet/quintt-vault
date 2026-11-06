---
title: "Distributor OS — Pilot-Ready Plan v1.0"
type: plan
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
  - "[[D-2026-10-06-pilot-ready-product-first]]"
  - "[[D-2026-10-06-right-sized-gates]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/08_Products/Distributor-OS/Distributor-OS-Pilot-Ready-Plan-v0.1.md
tags: [plan, distributor-os, pilot-ready]
---

# Distributor OS — Pilot-Ready Plan v1.0

Scope and policies in this plan are decided by AG (2026-10-06). Work packages, order and estimates are ctopod's. **Estimates are hypotheses**: the first estimate on this project (5 days) ran about three times over, because the inherited code did not work end to end and the scope grew. Treat every range below as plus or minus 40%.

## 1. Goal

A **pilot-ready product**: (1) AG can demonstrate it to a new distributor; (2) that distributor can onboard itself with real data; (3) delivery staff can run a day from their phones; (4) it runs hosted, not on a laptop. No pilot customer exists today and MYLK is no longer a client, so clients are approached when this is true.

## 2. The product core (decided by AG)

- Customer: B2B distributors of milk and curd supplying kirana and other local shops, typically about 140 shops.
- Core pain: a new delivery staff member takes 15 to 20 days to learn the territory, with the manager or owner riding along; staff juggle routes, per-shop SKU needs, dues and payments, and new-shop acquisition on Excel, paper and WhatsApp.
- Core flow: upload the existing shop list from Excel; capture each shop's location by physically visiting; set cadences from existing per-shop SKU counts; staff see shop locations, SKUs and financials (dues, payment details); about 99% of payments are cash or UPI.
- The system's core job is to **record activity and make it systematically available**. Governance, AI and hardening are additional benefit, not the core.
- Headline metric: **days to independent route** for a new delivery hire (baseline 15 to 20 days).

## 3. Definition of done

| # | Criterion | How it is verified |
|---|---|---|
| A1 | A distributor loads up to 300 shops, SKUs, prices, cadences and standing quantities from one Excel file without our help. Every row error is explained in plain language. Nothing money-related (prices, balances, tax settings) is committed without a confirmation. | Rehearsal on Quintuple's own geo-tagged shop dataset; time recorded (target under 60 minutes; a target, not a measurement) |
| A2 | Staff or a manager at the shop captures its location with the phone's GPS; accuracy is recorded; the shop becomes plannable. Target under one minute per shop. | Live check plus a field rehearsal |
| A3 | A manager previews tomorrow's plan and approves it in under three minutes. | Timed rehearsal |
| A4 | Staff see ordered stops, per-stop SKUs and quantities, the shop owner's phone, dues and a landmark note; mark delivered, skipped or failed; collect cash or UPI. Works on a low-end Android phone in Tamil and English; today's route is cached and actions retry when the connection returns. | Device test plus live checks |
| A5 | Staff collections are recorded as unconfirmed; a manager confirms the handover; dues per shop and per staff are visible; every step is in the event journal; invoices exist for delivered stops. GST or non-GST mode follows the WP8 decision. | Billing block and live checks |
| A6 | A manager sees live progress of today's run, skipped and failed stops with reasons, unconfirmed cash and the dues list. | Live checks |
| A7 | Hosted on Fly.io against a real Supabase project; backups with one restore rehearsal; secrets out of the repository; a health check; a seeded demo tenant can be reset in minutes. | Hosted golden path |
| A8 | The end-to-end live scenario passes against the hosted deployment (local-green is not hosted-green). | Hosted live run |
| A9 | The system records when a manager accompanies a run and when a staff member first completes a run alone, so days to independent route can be read per staff member. | Live check |

## 4. Work packages

| WP | What | Gate tier | Estimate (working days) | Depends on |
|---|---|---|---|---|
| WP0 | Contract and gaps (read-only discovery): what each app can already call (staff route read, stop updates, shop detail, dues, payments) and what is missing | 3 | 1 | none |
| WP1 | Planner inputs: location setter with provenance (device GPS with an accuracy limit may reach ROOFTOP, an operator pin is at best APPROX, a geocoder never verifies; landmark note now, photo later), standing orders, vehicles. Closes C94 and the coordinate half of C119 | 2 | 3 to 4 | WP0 |
| WP2 | Inventory-off mode: a per-tenant setting; plan, approve, start, deliver, complete and invoice run from standing quantities with no batch allocation; FIFO stays available as an add-on; a golden-path variant | 1 | 2 to 3 | WP0 |
| WP3 | Collections and handover: staff-scoped dues read; staff-recorded collection (CASH or UPI plus reference) as unconfirmed; manager handover confirmation; journal; this overrides spec sections 4.3 and 5.4 ("no financial access") | 1 | 3 to 4 | WP0, WP2 for invoices |
| WP4 | Excel import: template, row validation, preview, confirm; money columns held for human confirmation; replaces the legacy `bulkUpsert` (C120) | 1 for money columns, otherwise 2 | 4 to 5 | WP1 |
| WP5 | Staff phone app (PWA, Tamil and English): route, stop card, deliver/skip/fail, collect, on-site location capture, propose a new shop, cached route, retry | 3 | 5 to 6 | builds as WP1 to WP3 land |
| WP6 | Manager console (web): import, shops with location status, staff and vehicles, plan preview and approve, live run view, dues, handover confirmation, accompanied-run flag | 3 | 5 to 6 | builds as WP1 to WP4 land |
| WP7 | Hosting and operations: Fly.io, real Supabase project, secrets, backups and a restore rehearsal, health check, seeded demo tenant, hosted golden path, legacy TypeScript planner routes disabled (C107) | 1 for the hosted run | 3 to 4 | WP2, WP3 |
| WP8 | Pilot kit (mostly AG, with ctopod support): GST or non-GST decision with a chartered accountant (milk and curd are treated differently); pricing validated with real distributor data; onboarding runbook; demo script ("a new delivery hire's first day"); support procedure | n/a | 3 to 4 | parallel |

## 5. Order and critical path

Backend track: WP0, then WP1, WP2, WP3, WP4, WP7: about 16 to 21 working days. UI track: WP5 and WP6, about 10 to 12 days, overlapping as endpoints land. WP8 runs in parallel. Critical path is the backend track plus a 20% integration buffer: **about 19 to 25 working days**, which is roughly 3 to 11 November at five working days a week. Re-estimate at every work-package boundary using measured velocity and report any slip at once.

## 6. Later (deferred, not forgotten)

Override governance with rollback and confidence adjustment; the intelligence layer; the ROI engine; the AI command center; plan-limit and token enforcement (usage metering stays); multi-warehouse; FIFO surfaces and inventory receive; async dispatch queue; OpenAPI polish; hosted staging beyond WP7; credit holds (C104); priority-tier allocation (C108); remaining governed-write conversions (C88, C83b); the frontend redesign beyond Pilot UI v1.

With inventory off there are no reservations, so C101 and C102 do not affect a pilot.

## 7. Scope rule

Nothing outside WP0 to WP8 enters this plan unless AG approves it and removes something of equal size, or accepts the slip explicitly.

## 8. Open items (assumptions pending AG)

- **Pilot UI v1** is assumed to be built to be kept and replaced module by module, not thrown away. The earlier hold on frontend work is assumed lifted for this goal.
- GST treatment, hosting region and pricing are open (WP7 and WP8).

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-06 | Birth. Goal, definition of done, work packages WP0 to WP8, critical path and deferred list. | ctopod (Engineering) |
