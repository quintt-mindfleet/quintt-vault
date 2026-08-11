---
title: "Company-Wide OPEX Rate Card — Master Reference"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-08-11
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
narrative_register: A (internal)
agent_scope: internal-exclude
persona_routing: [cfopod, masterpod, ctopod]
related:
  - "[[Edu-OS-Unit-Economics-and-COGS-Model-v0.1]]"
vault_path: Quintuple-KB/02_Functions/05_Finance-and-Capital-Operations/OPEX-and-Unit-Economics/Company-Wide-OPEX-Rate-Card-v0.1.md
tags: [finance, opex, unit-economics, cost-card, cross-vertical, cfopod]
---

# Company-Wide OPEX Rate Card — Master Reference

> **Single origin of every third-party rate cited anywhere in the vault.** A vertical-specific
> unit-economics document (Edu-OS's R42, Academy's future equivalent, Distributor OS's future
> equivalent) may cite this document for a rate. It may not re-derive or restate a rate
> independently — a rate that appears in a vertical doc and not here does not exist. This is
> the base value layer; vertical documents apply usage/volume assumptions on top of it.

## §0 — Confidence Discipline (adopted verbatim from Edu-OS R42)

Every number below carries `High | Medium | Low`.
- **High** — measured from an actual bill or meter.
- **Medium** — sourced from a public vendor rate card, not yet reconciled to our own invoice.
- **Low** — modelled from a declared assumption. Directional only, not externally citable.

No open input is masked as a fact. Where a rate's precondition is unmet or unconfirmed, that
is stated in the same line as the rate, not in a footnote.

## §1 — Fixed Infrastructure (actual bills)

| Vendor | Line | Amount | Confidence | Source |
|---|---|---|---|---|
| Fly.io | Jun 2026 total | $7.25 (≈₹638) | `High` | Invoice VE1XMGMS-0001 |
| Fly.io | Jul 2026 total | $54.72 (≈₹4,815) | `High` | Invoice VE1XMGMS-0002 |
| Fly.io | Aug 2026 (partial, 14 Jul–11 Aug pace) | $51.78 (≈₹4,557) | `High` | Cost Explorer, live pull |
| Supabase | Current plan | Free tier, $0 | `High` | Live dashboard, 2026-08-11 |
| Supabase | Monthly Active Users (flagged, not a rate) | 5 MAU | `High` | Live dashboard — low enough to warrant confirming this is the production project, not staging |

**Trend flag, not just a snapshot:** Fly.io spend grew ~7.5× month-over-month (Jun→Jul) while
machine count grew only 42% — cost is rising faster than infrastructure footprint. Treat the
latest figure as a floor, not a stable baseline, until a third consecutive month confirms
flattening.

**Open — attribution unconfirmed:** these bills may be shared across Academy and Edu-OS on one
account, or Academy-exclusive. Not resolved as of this writing. Any vertical-specific COGS
model citing these figures must state which assumption it's using.

FX assumption: **₹88/USD**, `Medium`. Update when it moves materially.

## §2 — AI Model Rate Card

Per 1,000,000 tokens, ₹, unless noted.

| Model | Provider | Input | Cached | Output | Confidence | Status |
|---|---|---|---|---|---|---|
| Sarvam 105B | Sarvam | 29.28 | 10.98 | 73.20 | `High` (published rate card) | Active — current cheapest chat-capable option |
| Sarvam 105B Conversations | Sarvam | 29.28 | 10.98 | 73.20 | `High` | Active |
| Gemma-4 31B | Sarvam (hosted) | 36.60 | 13.73 | 91.50 | `High` | Active |
| GLM 5.2 | Sarvam (hosted) | 128.10 | 23.79 | 402.60 | `High` | Active — most expensive Sarvam-hosted option |
| Sarvam-30B | Sarvam | — | — | — | — | **RETIRED.** Previously ₹2.5/₹1.5/₹10 per Edu-OS R42 (closed 2026-07-10). Not on the current published price list as of 2026-08-11. Any prior model output using this rate is stale. |
| Claude Haiku 4.5 | Anthropic (Bedrock) | 88 (=$1×88) | — | 440 (=$5×88) | `Low` — FX-derived estimate, not our invoice | Reference only |
| Claude Sonnet 4.x | Anthropic (Bedrock) | 264 (=$3×88) | — | 1,320 (=$15×88) | `Low` — same caveat | Reference only |

**Voice/non-chat (reference, only relevant if a tutor uses speech):** Saaras (STT) ₹30/hour ·
Bulbul v3 (TTS) ₹3/1,000 characters · Mayura v1 (translation) ₹2/1,000 characters. `High`,
Sarvam published rate card.

## §3 — Per-Vertical Model Attribution

| Vertical | Production model | Confirmed? |
|---|---|---|
| Edu-OS | Bedrock (Mistral-Large-class default per R42 §1); Sarvam-30B evaluated, quality untested (R42 OI-2) | Partially — R42's own finding |
| MindFleet Academy | Unconfirmed | **Open — blocks any Academy-specific margin claim** |
| MindFleet Distributor OS | Unconfirmed | Open |

## §4 — Update Cadence & Ownership

Monthly, minimum. Whoever operates the Fly.io/Supabase/Sarvam billing accounts pulls current
figures into §1–§2 at each billing cycle. Owned by cfopod once formalized; currently
Founder-maintained. **This document, not any vertical's own COGS model, is where a rate
changes first.**

## §5 — Open Items (blocking, not masked)

1. Which model each vertical's tutor actually calls in production — §3 is empty for two of
   three verticals.
2. Fly.io/Supabase attribution split across verticals — unconfirmed (§1).
3. Whether Supabase's 5 MAU reading is the production project or a staging environment.
4. Sarvam-30B's retirement — confirm whether it's genuinely gone or renamed/merged into the
   105B line, since that changes how the "10-12× cost increase" framing should be worded.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-08-11 | Initial rate card. Fly.io actuals (3 months), Supabase free-tier status + MAU flag, full AI model rate card (Sarvam 105B/Gemma-4/GLM 5.2 active, Sarvam-30B retired, Claude reference estimates), per-vertical attribution table (mostly open), confidence-tag discipline adopted from Edu-OS R42. | Chief Product Architect (AI) |
