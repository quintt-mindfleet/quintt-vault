---
title: "Quintt.co.in Rebuild — Build Handoff Packet v1.0"
type: plan
status: draft
version: v1.1
last_updated: 2026-08-14
owner: Anand Ganesan
classification: Internal — Authoritative
persona_routing: [ctopod, pmopod]
authority_note: "Synthesizes Website-Rebuild-Master-Tracker.md into
  build-order form. Tracker remains the source of truth for history and
  reasoning; this file is the working spec for Tech PMO decomposition."
vault_path: Quintuple-KB/02_Functions/06_Business-Sales-and-GTM/Marketing-Discipline/Company-Narrative/Website-Dev/00_Master-Tracker/Build-Handoff-Packet-v1.0.md
tags: [handoff, pmo, website-rebuild, engineering]
---

# Quintt.co.in Rebuild — Build Handoff Packet v1.0

## 1. Build-order dependencies (read this before scoping anything)

**Shared primitives — build first, once, reused everywhere:**
Nav, Footer, Mechanism-hero (2 variants: Manifesto-hero for Home only,
Mechanism-hero for all 8 entity/utility pages), Mechanism block
(identical shape across MindFleet/Edu OS/Distributor OS), Evidence
block (identical shape across Proof hub's 3 non-MAP entities + each
entity page's evidence teaser), CTA block. Full rules in
[[Design-and-Motion-Doctrine-v0.1]] (Content-Standards/).

**Page build-order dependency:** Proof hub should be built alongside or
before the four entity pages, not after — every entity page's evidence-
teaser block links to it. Building entity pages first means shipping
dead links until Proof hub exists.

**Known build-layer defect to fix once, at the source, not per-page:**
verbatim content duplication (a block rendering twice identically) hit
4+ times across 3 pages (About, Security, Contact) during content
drafting. Find the shared component causing duplicate renders before
building new pages on top of it.

## 2. Per-page specs

> Asset production briefs (photography, diagrams, staged mockups, and
> deliberate exceptions) now live in [[Design-Team-Asset-Brief-v1.0]]
> (same folder) — Engineering and Design should both work from it.

For each page: wireframe block count, component map, content status,
asset brief, and open items. Full block-by-block detail lives in the
tracker's §4a-§4l — this table is the PMO-facing summary; drill into
the referenced section for exact copy/component per block.

| Page | Blocks | Content | Assets | Build status | Launch-blocking gaps |
|---|---|---|---|---|---|
| Home | 7 | Done | None pending | Live — proofStrip needs collapse to Proof hub teaser | None |
| Proof hub | — | Built this session (not in original 11-page count) | 2 staged mockups + real MindFleet data | Live | None |
| MindFleet Academy bridge | 6 | Done | a-01/a-02 unwired, page doesn't exist | Not started | Route doesn't exist |
| Edu OS | 8 | Done | e-01 wired, e-02 unwired | Live, needs evidence-teaser + proofStrip collapse | Evidence-teaser missing |
| Distributor OS | 8 | Done | d-01 wired, d-02 unwired | Live, needs evidence-teaser | Evidence-teaser missing |
| MindFleet (platform) | 7 | Done | m-01 wired | Live, needs evidence-teaser | Evidence-teaser missing |
| About | 6 | Done | ab-01 wired (diagram swap) | Live | Hero image still none |
| Security | 7 | Done | s-01/02/03/04 wired (lightboxes) | Live | Hero image still none |
| Careers | 7 | Done, 1 conditional | c-01/02/03/04 unwired | Not started — still legacy page type | Page migration + asset wiring both pending |
| Contact | 8 | Done | path-selector icons deferred-ok | Not started — still legacy page type | Page migration pending |
| Privacy/Terms/Accessibility | 4 each | Placeholder, by design | None | Unchanged | BLOCKING PUBLIC GO-LIVE — Founder + law firm owned |

**Note:** Evidence-teaser requirement (§1: every entity page links to Proof hub) not yet
wired on any of the 3 non-MAP entity pages as of this update — Proof hub itself is live,
teasers are the remaining gap.

## 3. Full open-items ledger (carried from tracker, not re-litigated here)

| Item | Status | Blocking? |
|---|---|---|
| Company-level Privacy/Terms/Refund content | Open, P0, owned by Founder + law firm (pre-existing item, see Legal-and-Governance-Blueprint-v1.0.md §2.2) | Blocking for public go-live only |
| Duplicate-render component bug | Open, flagged for Engineering | Should be fixed before/during build, not after |
| About/Careers pre-existing-voice HV-1 pass | Open, Founder decision not yet made | Not blocking — deferred by choice |
| MindFleet Academy real session/certificate | Deferred by design — staged mockup ships now, swap triggers on first real cohort/certificate | Not blocking launch |
| All hero/section photography (6 briefs across 5 pages) | Deferred by design — generic-to-real upgrade path | Not blocking launch |
| Narrative Hierarchy v0.10 ratification | Still FOUNDER-TIER3-PENDING, treated as operative throughout | Not blocking — provisional status carried forward, not resolved |
| HV-1 ratification | Same as above | Not blocking — provisional status carried forward |

## 4. What Tech PMO should NOT need to ask

- Which components are approved/banned -> Design-and-Motion-Doctrine-v0.1
- Which entity gets what commercial framing -> §2 of the tracker, "Locked decisions"
- Why 3 of 4 entities have identical, unweighted mechanism sections ->
  intentional (uneven real proof depth, visual sameness is the honest
  choice, not an oversight)
- Whether any page contains fabricated claims -> none do; every gap is
  either closed with a real fact or explicitly flagged and staged

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|---|
| v1.1 | 2026-08-14 | Corrected §2 per-page status table: replaced stale content-only statuses with verified build status (added `Build status` column), reflecting the completed primitives/proof-hub/asset-wiring/color-palette work. Proof hub row corrected from "Content: Done" (claimed before it existed) to "Built this session (not in original 11-page count)". Added evidence-teaser note: teasers not yet wired on the 3 non-MAP entity pages. | Vault Agent (Hands) |
| v1.0 | 2026-08-13 | Initial handoff packet, synthesized from Website-Rebuild-Master-Tracker.md after Steps 0-5 of the agreed pipeline reached completion and a QA pass (correctness + build-legibility) caught and closed 2 real gaps (Home's unfinished content, missing HV-1 line-audit) before bundling. Ready for Tech PMO epic/sprint decomposition. Frontmatter mapped to sanctioned values per vault vocab (status: draft, type: plan — the closest §6.2 type; no VMA amendment requested). | Chief Product Architect (AI) |