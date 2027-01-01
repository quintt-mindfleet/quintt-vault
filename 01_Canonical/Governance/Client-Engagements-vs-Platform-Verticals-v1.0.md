---
title: "Client Engagements vs. Platform Verticals — Taxonomy"
type: canonical-governance-document
status: locked
version: v1.0
last_updated: 2026-09-19
owner: Anand Ganesan (Founder & MD)
decision_maker: "Founder (Anand Ganesan) — sole approver"
classification: Hybrid IP
persona_routing: [masterpod, ctopod]
related:
  - "[[Vertical-Activation-Framework-v1.0]]"
  - "[[Vertical-Build-Methodology-v1.0]]"
  - "[[Ways-of-Working-v0.1]]"
vault_path: "Quintuple-KB/01_Canonical/Governance/Client-Engagements-vs-Platform-Verticals-v1.0.md"
tags: [taxonomy, governance, client-engagements, platform-verticals, canonical]
---

# Client Engagements vs. Platform Verticals — Taxonomy

> **Status: locked. Type: canonical-governance-document.** This document is the canonical taxonomy for
> the Vault. It draws the line that the vault had not yet drawn explicitly: when is a build a **platform
> vertical** (a reusable, capitalised, resellable product configuration) versus a **client engagement**
> (a bespoke, single-client build under engagement terms)? V-Farm is the first live test and the
> document that triggers this taxonomy's creation.

## §1 — The Distinction

- **A platform vertical is a build the Founder would sell to a second, unrelated client as-is.**
  It is a product configuration of the Quintuple platform, gated by the
  [[Vertical-Activation-Framework-v1.0]], capitalised as an asset, and tracked in `03_Verticals/`.
- **A client engagement is a build done for a named client under engagement/statement-of-work terms.**
  It is bespoke; it is not resold wholesale as-is; it is not (or not yet) a candidate for the
  Vertical-Activation-Framework. It lives under `10_Client-Engagements/` (this Vault).
- **The line is the sale, not the code.** Two builds can share most code. What decides the class is
  whether the Founder would offer the finished build to a second unrelated client as a product. If
  yes → platform vertical candidate, run the Vertical-Activation-Framework. If no → client engagement.

## §2 — Folder Taxonomy

| Class | Folder | PMO home | Status lifecycle |
|---|---|---|---|
| Platform vertical | `03_Verticals/{v}` | `07_Operations/Vertical-Operations/{v}/` | VAF-gated activation |
| Client engagement | `10_Client-Engagements/{client}/` | `07_Operations/Client-Operations/{client}/` | Engagement/SoW lifecycle |

`01_Canonical/Governance/` holds cross-cutting governance docs (this taxonomy; future canonical doctrine).
`01_Canonical/Architecture/` holds the VMA & structural law. Both are canonical; `Governance` is where
doctrine that spans every vertical lives.

## §3 — Historical note: V-Farm

V-Farm was migrated from `03_Verticals/` to `10_Client-Engagements/` in September 2026 because it was a
**bespoke build for a single client**, not a resellable product vertical. The taxonomy was applied correctly.

**The engagement was discontinued in January 2027 and the folder deleted** (`D-2027-01-03`). The principle
it illustrated stands and is the reason this document exists:

> **A build is a vertical only if the Founder would sell it to a second, unrelated client as-is.** If not,
> it is a client engagement, and when the client leaves the folder leaves with them.

## §4 — Application

Apply this taxonomy at **authoring time** for every new build:
1. Ask: "Would the Founder sell this finished build to a second unrelated client as-is?"
2. Yes → draft a vertical-activation case under `03_Verticals/{v}/`.
3. No → file under `10_Client-Engagements/{client}/` and record the engagement decision in
   `07_Operations/Decision-Log/`.

## Status Legend

`status` values across the Vault are the closed five-state vocabulary per the VMA: `draft | living |
locked | superseded | archived`. This document is **locked** — it is canonical and amendable only by
Founder-ratified supersession.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-09-19 | Initial taxonomy. Draws the platform-vertical vs client-engagement line (the sale test). Reclassifies V-Farm from `03_Verticals/09_V-Farm` to `10_Client-Engagements/V-Farm` (and its PMO to `07_Operations/Client-Operations/V-Farm`), matching its own engagement terms. Locks the folder taxonomy (§2) and the authoring-time application rule (§4). Type/status sanctioned: `canonical-governance-document` (VMA §6.2) / `locked` (five-state). | Founder (Anand Ganesan) |
