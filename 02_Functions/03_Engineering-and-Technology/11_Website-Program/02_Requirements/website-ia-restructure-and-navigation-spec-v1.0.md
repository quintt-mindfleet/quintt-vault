---
title: "Website IA Restructure and Navigation Spec"
type: system-document
status: draft
version: v1.3
last_updated: 2026-12-14
owner: "Anand Ganesan (Founder & MD)"
classification: Hybrid IP
access: full-read-all-team
persona_routing: [ctopod, designpod, cmopod]
related:
  - "[[website-site-architecture-and-page-specs-v1.1]]"
  - "[[website-content-narrative-plan-v1.0]]"
  - "[[website-narrative-strategy-v0.1]]"
  - "[[website-content-and-claim-register-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/02_Requirements/website-ia-restructure-and-navigation-spec-v1.0.md"
tags: [website, ia, redirects, navigation, restructure, draft]
---

# Website IA Restructure and Navigation Spec

**Status: draft for Founder review.** Deliverable ② of the website program plan. Governs the single-release restructure of the live quintt.co.in (18 sitemap URLs, verified 2026-12-10) to the Founder-decided page inventory, with redirects live before cutover (S5). This spec supersedes §1 (site map) and §3 (redirect map) of [[website-site-architecture-and-page-specs-v1.1]]; everything else in v1.1 — page specifications, global chrome, copy requirements — **carries forward unchanged except where §7 below names a conflict.**

**Amended 2026-12-11 (strategy D-W19, fresh-design pivot):** the visual/carry dispositions in §1 ("Carry + restyle", "Refresh") are **superseded** — the design layer restarts from zero under a new art direction. Structural decisions in this spec — URLs, redirect map, nav model, anchor IDs, S5 checklist — **stand unchanged.**

## 1. Disposition master table

Every live URL plus every URL the release creates. "State" to be confirmed by Work Order #0 (repo audit + live crawl).

| # | URL | State | Disposition | Target / notes |
|---|---|---|---|---|
| 1 | `/` | live | **Rebuild** | New home spine (vision-led hero → why now → method → products as proof → evidence and limits → one action). FDE band removed (D-W6); ₹ evidence rail kept |
| 2 | `/about` | live | **Rebuild** | Canonical `#architecture` anchor = the method's home (platform pages now 301 → `/mindfleet`, v1.2); perspective + set-of-five + hierarchy diagram + stack |
| 3 | `/academy` | live | **Rebuild** | Flagship platform page; real screenshots only (D-W9); pricing NOT on this page (v1.1 §4.2 carries) |
| 4 | `/academy/programme` | live | **Rebuild** | Revenue page; two-stage spine; FDE evidence (H-1…H-6, W-4 pending); pricing per W-11 |
| 5 | `/campus` | live | **Carry + restyle** | v1.1 §4.3 page spec carries; C16–C19 refresh under W-1 |
| 6 | `/distribution` | live | **Carry + restyle** | v1.1 §4.4 carries; status chip mandatory |
| 7 | `/studio` | live | **Carry + restyle** | v1.1 §4.5 carries; not in primary nav |
| 8 | `/careers` | live | **Carry + refresh** | Team-growth claim refresh under W-1 |
| 9 | `/security` | live | **Refresh** | v1.1 §4.8 carries; QUINT named here; C20 conditional (register) |
| 10 | `/contact` | live | **Refresh** | Intent params (`?intent=demo`) preserved |
| 11 | `/platform/mindfleet` | live | **Retire → 301** | → `/mindfleet` (Founder 2026-12-14: fold into moonshot page) |
| 12 | `/platform/architecture` | live | **Retire → 301** | → `/mindfleet` (architecture content absorbed by MindFleet §8) |
| 13 | `/privacy` | live | **Refresh** | Legal set unchanged URLs; DPDP date check (W-1) |
| 14 | `/terms` | live | **Refresh** | Legal |
| 15 | `/refunds` | live | **Refresh** | Legal |
| 16 | `/cookies` | live | **Refresh** | Legal; consent banner per v1.1 §5 |
| 17 | `/grievance` | live | **Refresh** | Legal |
| 18 | `/accessibility` | live | **Refresh** | Legal; must match shipped a11y reality |
| 19 | `/proof` | to confirm | **Restore / create** | Closes W-3. Must exist at cutover (home CTA + nav point here). Contents per narratives §5 |
| 20 | `/kaniyan` | to confirm (audit) | **Do not create — global chatbox instead** | Founder decision 2026-12-14: Kaniyan = chatbox launcher on every page; scope copy lives in the widget (narratives §9a). If the audit finds a live `/kaniyan`, 301 → `/` |
| 21 | `/status` | not live | **Deferred — excluded** | Decision parked (D-W… S5); URL behaves as 404 until decided |
| 22 | `404` / `500` | — | **Keep, no dead end** | Routes to Home · Academy · Contact (v1.1 §5) |

**Net:** 18 live → 19 published (−2 platform, +1 proof, +1 mindfleet; `/kaniyan` = no page, global chatbox), single release. `learn.quintt.co.in` unchanged (Enrol destination).

**Deliberately absent (carried from v1.1):** `/mindfleet`, standalone `/pricing`, roadmap pages, five-item products mega-menu.

## 2. Redirect map (all live before DNS cutover)

| Retired URL | Target | Code | Notes |
|---|---|---|---|
| `/platform/mindfleet` | `/mindfleet` | 301 | Founder 2026-12-14: fold into moonshot page (supersedes /about#architecture target) |
| `/platform/architecture` | `/mindfleet` | 301 | Founder 2026-12-14: architecture content absorbed by the moonshot page |
| `/edu-os` | `/campus` | 301 | Carried from v1.1 §3 (historical URLs — cheap insurance) |
| `/distributor-os` | `/distribution` | 301 | Carried from v1.1 §3 |
| `/status` | — | 404 | Deferred page: normal not-found behaviour until decided |

Implementation method (next.config redirects vs edge/host level) = Work Order #0's finding; the map is binding regardless of method. Verification = §6 checklist.

## 3. Navigation model (v1.3 — mega-menu taxonomy, Founder-approved 2026-12-14)

**Rule (Founder):** 10 pages including Home never sit flat in the menu — **3–4 top-level max**, categories expand via mega menu / dropdown.

**Primary nav — 4 top-level (all 10 pages covered):**

| Top-level | Contents | Pattern |
|---|---|---|
| **Home** | — (direct) | no dropdown |
| **Academy** | Academy overview · Programme | simple dropdown |
| **Products** | Campus · Distribution · Studio · **MindFleet** (labeled *moonshot · FY27*) | **mega menu** — 4 cards, each with the footer one-liner |
| **Company** | About · Security · Contact | simple dropdown |

**Right cluster:** **Enrol (primary) + Brochure (secondary)** — fixed topbar pair (narrative §3b) · ghost "Sign in" → learn.quintt.co.in (utility, not a nav item).
**CTA rules:** topbar = fixed pair; in-page CTAs remain page-class aware (v1.1 §5: consumer → Enrol, institutional → Book a demo).
**Mobile:** hamburger → same 4 categories as accordions (mega = expanded section).
**Supersedes (v1.2 §3):** flat "Primary nav (5) + right-cluster" model · the Proof entry (page skipped, plan v2.7) · "Studio stays out of primary nav" · "MindFleet stays out of primary nav" — Studio and MindFleet now appear inside the Products mega (Founder 2026-12-14), MindFleet labeled moonshot. No `/platform/*` links anywhere — every reference resolves to `/mindfleet` (method home remains About `#architecture`).
**Footer:** category one-liner · Academy · Campus · Distribution · Studio · **MindFleet (moonshot)** · **About → `#architecture` (method home; with MindFleet, replaces all platform links)** · legal set (6) · `legal@quintt.co.in` · registered office · copyright

**Kaniyan (amended 2026-12-14):** global chatbox launcher on every page (click to chat); no `/kaniyan` URL, no nav/footer entry, no home text-link. Launcher must never cover the primary CTA on mobile (v1.1 §5). Scope copy = narratives §9a, rendered inside the widget.

## 4. Home in-page anchors (stable IDs for internal links)

`#why-now` · `#method` · `#products` · `#limits` · `#action` — one per spine section (narratives §1). Deep links from footer/Proof/About use these; IDs are contract, not implementation detail (rename = redirect work).

**Entry links (superseded 2026-12-14):** the planned `/kaniyan` text-link from home `#limits` is withdrawn — Kaniyan ships as a global chatbox (§3), no standalone page (Founder decision 2026-12-14). The five home anchors above are unchanged.

## 5. Page-level deltas against v1.1 (the conflicts, named)

| v1.1 says | Now governs | Source |
|---|---|---|
| Home §4.1 section 2 = FDE band (D-PAGE-02) | **FDE band removed from home**; relationship lives on `/academy/programme`; home keeps ₹ evidence rail | D-W6, strategy §10 |
| Home sections (8-band order) | **New six-section spine** (vision-led hero → why now → method → products as proof → evidence and limits → one action) | D-W6, narratives §1 |
| Home products = three cards | **Four cards, Academy flagship band + three equal cards with status chips** | narratives §1 §4 |
| `/kaniyan` = interactive P1 | **Static scope page this release**; interactive demo remains P1 | Founder inventory decision |
| `/status` in site map | **Excluded from release; decision deferred** | Founder inventory decision |
| `/proof` planned | **Restored as a live page** (was absent from live sitemap) | Founder inventory decision; closes W-3 |
| Programme pricing ₹10,000 / ₹17,500 "two numbers only" | **Still the register position (C15)** — but live site shows three rows; W-11 open, spec follows register until Founder rules | W-11 |

Everything not named here — page specs §4.1–4.10, chrome §5, copy requirements §6 (HV-1 binding, answer-first, asymmetry, density, D-SEO-01) — carries as written.

## 6. Release checklist (S5, pre-cutover)

1. All five 301s live and tested (curl each: single hop, correct target — both `/platform/*` rows now → `/mindfleet`).
2. Crawl the 18 old sitemap URLs + `/proof`: every one resolves (200 or 301) — no soft-404s; `/kaniyan` only if the audit found one live (then 301 → `/`).
3. `sitemap.xml` regenerated = exactly the final published URL list (§1, rows without deferred); no `/platform/*`, no `/status`.
4. Nav reachability: every published page reachable ≤2 clicks from home; Proof reachable from home CTA and primary nav.
5. Anchor integrity: `#architecture` and the five home anchors resolve; no link to a retired URL anywhere in copy or footer.
6. 404 + 500 render the no-dead-end block (Home · Academy · Contact).
7. Schema per page per v1.1 §4 assignments; canonical tags on all pages; staging noindexed until launch gate (Academy live).
8. Consent banner present, consent-first (D-SEO-02); Kaniyan launcher never covers primary CTA on mobile (v1.1 §5).

## 7. Relationship to other documents

| Document | Relationship |
|---|---|
| [[website-site-architecture-and-page-specs-v1.1]] | §1 and §3 superseded by this spec; §2 nav carried with §3 amendments; §4 page specs, §5 chrome, §6 copy carry in full |
| [[website-content-narrative-plan-v1.0]] | Section content for rebuilt pages; this spec owns URLs/nav/redirects, that document owns words |
| [[website-narrative-strategy-v0.1]] | Inventory (D-W3, D-W6) and launch gates (D-W14) are inputs here |
| [[website-content-and-claim-register-v1.0]] | Unchanged authority on every claim rendered on any URL here |
| Work Order #0 (repo audit) | Confirms state column, redirect implementation method, routing map — findings do not override this spec |

## 8. Open items

| ID | Item | Owner |
|---|---|---|
| W-11 | Pricing presentation on `/academy/programme` (register two-price vs live three-row) | Founder |
| IA-1 | `/proof` live state confirmed by Work Order #0; `/kaniyan` only to check whether a live URL exists (then 301 → `/`) | Arena 2 via audit |
| IA-2 | Redirect implementation method — per Work Order #0 | Arena 2 via audit |
| IA-3 | `/status` deferral — revisit post-launch | Founder |

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-10 | Initial issue. Disposition table for the18 live URLs (+ proof, kaniyan, status), binding redirect map (two `/platform/*` retires + two historical carried rows), navigation model with page-class CTA rule, five stable home anchors, named conflicts against site-architecture v1.1 (FDE band out, four-card products, kaniyan static, status deferred, proof restored, pricing per W-11), S5 release checklist, document relationship table, open items IA-1…IA-3. |
| v1.1 | 2026-12-14 | **Kaniyan surface decision (Founder):** no standalone `/kaniyan` page — global chatbox launcher on every page instead (row 20 disposition → do-not-create, conditional 301 if audit finds a live URL); §4 entry-link note superseded; §3 chatbox rules added; S5 crawl list adjusted; IA-1 reworded. |
| v1.2 | 2026-12-14 | **MindFleet moonshot page (Founder):** both `/platform/*` retargeted 301 → **`/mindfleet`** (supersedes `/about#architecture` redirect target; architecture content absorbed by narrative-plan §8, method content queues to About); MindFleet added to footer, out of primary nav (footer + home `#method` pinch); net = 19 published (−2 platform, +1 proof, +1 mindfleet; kaniyan = no page); S5 checklist retargeted; stale `narratives §5a` refs → §9a. |
| v1.3 | 2026-12-14 | **Mega-menu taxonomy (Founder):** 3–4 top-level max for the 10 pages — Home · Academy (dropdown) · **Products** (mega: Campus, Distribution, Studio, MindFleet-moonshot) · Company (dropdown: About, Security, Contact); right cluster = Enrol + Brochure (§3b topbar pair) + sign-in utility; mobile = accordion categories. Supersedes v1.2 flat nav + Proof entry (page skipped) + "Studio/MindFleet out of primary nav" rulings; in-page page-class CTA rule, Kaniyan and footer rules unchanged. |
