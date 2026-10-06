---
title: "P-2026-10-06 — Core reset and pricing unit (proposal to Strategy)"
type: proposal
status: living
version: v1.0
last_updated: 2026-10-06
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
access: full-read-all-team
persona_routing: [ctopod, masterpod]
related:
  - "[[D-2026-10-06-pilot-ready-product-first]]"
  - "[[Distributor-OS-Pilot-Ready-Plan-v0.1]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/Proposals/P-2026-10-06-core-reset-and-pricing-unit.md
tags: [proposal, strategy, canon, pricing, distributor-os]
---

# P-2026-10-06 — Core reset and pricing unit

**To:** Strategy and Capital (masterpod). **From:** Engineering (ctopod). **Status:** proposal; nothing here is canon until Strategy writes it.

## Ask

Ratify or replace five canon positions for Distributor OS so that the January and February documents stop contradicting each other and the build. Engineering is proceeding on them as working assumptions (AG decided them on 2026-10-06; see the decision entry).

## 1. Where the documents disagree

| Topic | What the documents say |
|---|---|
| Customer size | Technical specification: 1,000 shops and 5 to 15 delivery staff. Phase II addendum: 200 to 300 shops, 3 to 6 vehicles. AG's current description: about 140 shops. |
| Price | Business architecture: Starter ₹7,999 per month for up to 300 shops. Economic architecture: ₹8,000 to ₹20,000 per distributor per month, cost per tenant at most ₹1,500. Canonical specification v2.0 and board summary: Foundation ₹19,999 to ₹39,999 for up to 300 shops. |
| Staff and money | Canonical specification (sections 4.3 and 5.4): staff have "no financial access". |
| Headline value | Fuel, productivity, leakage, delay and cashflow levers. The technical specification lists "new staff onboarding time reduced by more than 60%" once, as the third of five success metrics. |
| Posture | An AI-first command center with override, rollback and an intelligence layer. |

## 2. Proposed canon positions

1. **Core promise:** a new delivery hire runs a territory independently in days, not 15 to 20 days, because shops, locations, quantities and dues are in the system and not in the manager's head. Headline metric: days to independent route.
2. **ICP:** owner-operated milk and curd distributors with roughly 100 to 300 shops and 3 to 6 delivery staff, working from Excel, paper and WhatsApp. Larger distributors are a later segment.
3. **Staff and money:** staff see dues for their assigned shops and record cash or UPI collections as unconfirmed; a manager confirms the handover; all of it is event-logged.
4. **Inventory:** tracking is off by default and FIFO is an add-on, because daily batch entry is the data-entry burden that defeated earlier onboarding attempts.
5. **Positioning:** a system of record for last-mile delivery, with governance and intelligence as later layers. The documents' "governed execution infrastructure" framing is the later layer, not the entry point.

## 3. The pricing question (the part Strategy owns)

Pricing in the documents is anchored to savings from fuel, productivity, leakage and collections. For a roughly 140-shop distributor those numbers have never been tested against real data. **The following is a ctopod estimate on placeholder assumptions and is unvalidated:** about 20 litres per shop per day and about ₹1.5 per litre of margin give roughly ₹1.3 lakh per month gross margin; after staff and fuel, perhaps ₹20,000 to ₹40,000 net. At that scale a ₹19,999 subscription would be most of the profit and ₹7,999 would be 20 to 40% of it. The time saved on training a new hire alone is worth, on the same kind of assumptions, perhaps ₹3,000 to ₹6,000 per month.

**Billable unit to decide:** per active shop per month; per delivered stop; or a flat band by shop count. The documents price by band. A per-shop price (for example ₹30 to ₹60 per active shop per month, about ₹4,000 to ₹8,000 for 140 shops) scales with the customer's size and is easier to defend, but the figure is an example, not a recommendation.

**Needed before any pilot quote:** real monthly gross margin, staff count, hires per year and current monthly spend on coordination for at least three distributors. No pilot customer exists yet, so this means interviews, not a pilot.

## 4. Decision needed

Ratify, amend or reject positions 1 to 5, and name the billable unit and a price range to test, before the first pilot quote.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-06 | Birth. | ctopod (Engineering) |
