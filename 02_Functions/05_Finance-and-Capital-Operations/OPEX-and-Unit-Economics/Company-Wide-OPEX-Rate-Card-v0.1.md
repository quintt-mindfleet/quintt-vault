---
title: "Company-Wide OPEX & Third-Party Cost Blueprint — Master Reference"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-08-11
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
narrative_register: A (internal)
agent_scope: internal-exclude
persona_routing: [cfopod, masterpod, ctopod, pmopod]
related:
  - "[[Edu-OS-Unit-Economics-and-COGS-Model-v0.1]]"
vault_path: Quintuple-KB/02_Functions/05_Finance-and-Capital-Operations/OPEX-and-Unit-Economics/Company-Wide-OPEX-Rate-Card-v0.1.md
tags: [finance, opex, unit-economics, cost-blueprint, lifecycle, cross-vertical, cfopod]
---

# Company-Wide OPEX & Third-Party Cost Blueprint — Master Reference

> **Single origin of every third-party cost cited anywhere in the vault**, across the full
> lifecycle — architecture through live operation — not production infra alone. A
> vertical-specific COGS model may cite this document; it may not re-derive a rate
> independently. **This blueprint is deliberately incomplete where the underlying cost is
> unknown — a populated-looking placeholder is a worse failure mode than a visible gap.**
> Every line below is either a real number with a source, or explicitly marked unconfirmed.

## §0 — Confidence Discipline (adopted from Edu-OS R42)

`High` — measured from an actual bill/invoice. `Medium` — public vendor rate card, not yet
reconciled to our invoice. `Low` — modelled/estimated, directional only. **`Unconfirmed` —
vendor/tool is confirmed in use somewhere in the vault, but no cost figure has been gathered.
Not zero. Not estimated. Genuinely unknown until someone pulls the bill.**

## §1 — Architecture & Design

| Vendor/tool | Use | Cost | Confidence | Note |
|---|---|---|---|---|
| Figma | Design system, component library | — | `Unconfirmed` | Referenced in CX Blueprint P2 roadmap item |
| Emergent | Frontend visual build pass, credit-metered | — | `Unconfirmed` | "Emergent credit-budget discipline" is a locked design invariant (Edu-OS Frontend Experiential Design Invariants §1) — credits are a real, tracked cost internally; ₹ figure not yet pulled into this blueprint |

## §2 — Development

| Vendor/tool | Use | Cost | Confidence | Note |
|---|---|---|---|---|
| GitHub | Repo hosting (8 repos: frontend, api, routing, ai, platform, staff, infra, qa) + Actions CI | — | `Unconfirmed` | Org-level plan tier not recorded here |
| AWS Bedrock | LLM inference — Mistral, Claude, Nova model access | — | `Unconfirmed` (usage-based; no bill pulled) | Edu-OS's R42 modelled this at public rate cards, not an actual invoice — same gap applies here |
| Vercel | Prior hosting layer | — | N/A — being migrated away from (Vercel→Fly, per PMO tail items) | Historical; confirm fully retired before removing this row |
| Cloudflare | Edge routing / Workers (recommended stack component) | — | `Unconfirmed` | Not confirmed as deployed vs. only recommended |
| Codespaces | Dev environment | — | `Unconfirmed` | Referenced in a commit message ("prep for Codespaces") |

## §3 — Testing & QA

| Vendor/tool | Use | Cost | Confidence | Note |
|---|---|---|---|---|
| QA/Contract/E2E tooling | Testing infra | — | **Not yet built** | Repo status shown as "Placeholder (1/1)" as of the March 2026 programme-state snapshot — likely $0 currently because it doesn't exist yet, not because it's free |
| Langfuse / Helicone / RAGAS (evaluation tooling) | LLM output evaluation, tracing | — | `Unconfirmed` | Listed as options in Academy Platform's own research report — adoption status not confirmed |

## §4 — PMO & Operations

| Vendor/tool | Use | Cost | Confidence | Note |
|---|---|---|---|---|
| Notion | Prior Tech KB / PMO KB (vault migrated from it) | — | `Unconfirmed` | May still be active for some workflows post-migration — confirm |
| Asana | Task/epic/portfolio tracking | — | `Unconfirmed` | Named as current tooling in Distributor OS Master KB |
| Google Workspace (Drive/Calendar/Gmail) | General ops | — | `Unconfirmed` | Live-connected tooling; personal-tier Gmail vs. paid Workspace not confirmed |

## §5 — Production / Live Infrastructure

*(Carried forward from the previous draft of this document — the only section with real
measured data so far.)*

### 5.1 Fixed infrastructure

| Vendor | Line | Amount | Confidence | Source |
|---|---|---|---|---|
| Fly.io | Jun 2026 total | $7.25 (≈₹638) | `High` | Invoice VE1XMGMS-0001 |
| Fly.io | Jul 2026 total | $54.72 (≈₹4,815) | `High` | Invoice VE1XMGMS-0002 |
| Fly.io | Aug 2026 (partial, 14 Jul–11 Aug) | $51.78 (≈₹4,557) | `High` | Cost Explorer live pull |
| Supabase | Current plan | Free tier, $0 | `High` | Live dashboard, 2026-08-11 |

**Trend flag:** Fly.io spend grew ~7.5× month-over-month while machine count grew only 42% —
treat the latest figure as a rising floor, not a stable baseline.

**Open — attribution unconfirmed:** shared across Academy/Edu-OS on one account, or exclusive
to one? Unresolved.

FX assumption: ₹88/USD, `Medium`.

### 5.2 AI model rate card

| Model | Provider | Input ₹/1M | Cached ₹/1M | Output ₹/1M | Confidence | Status |
|---|---|---|---|---|---|---|
| Sarvam 105B | Sarvam | 29.28 | 10.98 | 73.20 | `High` (published) | Active — current cheapest chat option |
| Sarvam 105B Conversations | Sarvam | 29.28 | 10.98 | 73.20 | `High` | Active |
| Gemma-4 31B | Sarvam (hosted) | 36.60 | 13.73 | 91.50 | `High` | Active |
| GLM 5.2 | Sarvam (hosted) | 128.10 | 23.79 | 402.60 | `High` | Active — most expensive Sarvam-hosted option |
| Sarvam-30B | Sarvam | — | — | — | — | **RETIRED** — previously ₹2.5/₹1.5/₹10 (Edu-OS R42, closed 2026-07-10); not on current published price list |
| Claude Haiku 4.5 | Anthropic (Bedrock) | 88 (=$1×88) | — | 440 (=$5×88) | `Low` — FX-derived estimate | Reference only |
| Claude Sonnet 4.x | Anthropic (Bedrock) | 264 (=$3×88) | — | 1,320 (=$15×88) | `Low` — same caveat | Reference only |

## §6 — Cross-Cutting / Support

| Vendor/tool | Use | Cost | Confidence | Note |
|---|---|---|---|---|
| Payment processing | Customer checkout (Academy enrollment) | — | **Possibly $0 currently** | Academy B2C sprint plan's own Day-0 gate (G1) specifies "manual UPI works end-to-end" for checkout — suggests no payment-gateway fee yet, a manual process. Confirm whether this has since moved to Razorpay/Stripe/similar. |
| Meta Ads (Pixel/paid acquisition) | Academy B2C acquisition | Budgeted ₹7.5L over ~90-105 days (M1-M3) per the B2C Blueprint | `Medium` — budget figure, not actual spend-to-date | This is marketing spend, not infra — flagging because it's a real recurring third-party cost the earlier OPEX conversation didn't touch |
| Grafana Cloud | Observability (remote_write target found in repo config) | — | `Unconfirmed` | `prometheus.remote_write.grafana_cloud` present in infra config — confirms a paid Grafana Cloud target exists; cost not pulled |
| WhatsApp Business / Channel | Academy community + support | — | `Unconfirmed` | Referenced as a launch-gate deliverable (G5) in the B2C sprint plan |
| Domain/DNS (quintt.co.in) | Company domain | — | `Unconfirmed` | No registrar bill traced yet |
| Sarvam DPA | Data processing agreement for real student traffic | **Absent** | — | Edu-OS R42's own OI-7 — flagged as blocking **all real-student traffic**, not just a cost line. This is a compliance gap, not a pricing one, but it belongs here because it's a precondition for AI-vendor usage at all. |

## §7 — Per-Vertical Model & Stack Attribution

| Vertical | Production AI model | Confirmed? | Shares Fly.io/Supabase account? |
|---|---|---|---|
| Edu-OS | Bedrock, Mistral-Large-class default (R42 §1); Sarvam-30B evaluated, untested | Partial | — |
| MindFleet Academy | Unconfirmed | **Open** | Unconfirmed |
| MindFleet Distributor OS | Unconfirmed | Open | Unconfirmed |

## §8 — Open Items (blocking, not masked)

1. Every row marked `Unconfirmed` above — this blueprint's value grows as each gets a real number, not by guessing one now.
2. Which model each vertical's tutor actually calls in production.
3. Fly.io/Supabase cost attribution across verticals.
4. Whether customer payment processing has moved past manual UPI, and at what fee.
5. Sarvam DPA status — compliance blocker for real-student AI usage, independent of cost.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-08-11 | Full lifecycle restructure — architecture, development, testing/QA, PMO, production (carried from prior draft), cross-cutting support. Every vendor traceable in the vault surfaced with a confidence tag; no cost invented where unconfirmed. Per-vertical attribution table. | Chief Product Architect (AI) |
