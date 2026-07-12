---
title: "Website Site IA & PMO — S-63"
type: website-site-pmo
status: locked
stage: "Website Development / Stage-3 SITE-IA-PMO"
session_id: S-63
authority: "THE WEBSITE PLAN (execution register). Living; advances at gates; not re-litigated mid-build. Obeys the Canonical-Facts layer (v1.2) as law."
obeys: "[[Website-Canonical-Facts-Layer-S-63]] v1.2 — every public claim traces to its §1 MAY-SAY. A copy need beyond §1 → Register-B gap → author into R51/canon FIRST."
depends_on: "[[Website-AS-IS-Audit-S-62]] (fae3cbe) — excision targets and infra tail."
last_updated: 2026-07-11
owner: Anand Ganesan
---

# Website Site IA & PMO — S-63

## 0. Ratified decisions (S-63)
- D3 HOMEPAGE: **company-led** — homepage leads with the Quintuple moat ("intelligence as a governed system," I=MC²); Edu OS is the flagship one level down; Distributor OS appears only as production-ready proof.
- D1 SURFACE SPLIT: marketing site (quintt.co.in) LINKS TO the app; it does not contain it. /edu-os marketing page → CTA to academy.quintt.co.in (Edu OS app).
- D2 DEPLOY: unify on `quintt-main` (origin) as single deploy source; retire vercel-origin; **keep Vercel for now, DEFER Fly migration** (separate infra job, not this build).
- DISTRIBUTOR OS: completed, production-ready 2nd product, NO customer. "production-ready" permitted; "live/in-production/customers" forbidden (canon §2.6, §3-H1 v1.2).

## 1. Subdomain & surface map (binding)
| Surface | Is | New-site treatment |
|---|---|---|
| quintt.co.in | Company marketing site (this build) | The build. Company-led home; Edu OS flagship; Distributor OS as proof |
| academy.quintt.co.in | Edu OS app (deployed) | PRIMARY CTA target — "Enter / Request Access" from /edu-os |
| app.quintt.co.in | Distributor OS production tenant | NOT a public CTA. Direct-hand URL only |
| try.quintt.co.in | Distributor OS demo tenant | Optional low-prominence "see it running" proof link; never a headline CTA |

## 2. Page tree (TO-BE)
KEEP+RE-AUTHOR / NEW / CUT, mapped against AS-IS routes.

- `/` — **RE-AUTHOR (company-led home).** Sections: (a) moat hero "intelligence as a governed system"; (b) I=MC² / models-commoditize-context-compounds; (c) five principles as philosophy; (d) governance sets the sign / closed loop; (e) hierarchy: Quintuple→MindFleet→[Edu OS flagship | Distributor OS production-ready proof]; (f) "the database makes it impossible" (RLS + append-only + live cross-tenant refusal) as the proof strip; (g) Edu OS flagship teaser → /edu-os; (h) frontier-widens-moat close. NO ROI CTA. NO pricing.
- `/edu-os` — **NEW (replaces /mindfleet/edu-os).** The flagship marketing page. Sections map to canon §1 Edu-OS block: TN gov-schools framing; preparation-layer beneath unchanged board exam; five stakeholders; core shift clearing→learning; adaptive tutor (state-of-knowledge never state-of-mind); the database makes it impossible; what the state gets and never gets; comprehension-vs-behavioural line; fiduciary boundary; in-region residency (REGION not vendor); evidence base (Bloom/Harvard RCT). PRIMARY CTA → academy.quintt.co.in. NO penalty crore figures, NO build-counts, NO "survives DD."
- `/mindfleet` — **RE-AUTHOR (thin).** Platform/governance-substrate layer between company and verticals. Governed substrate, five principles operationalised. Distributor OS + Edu OS as the two instantiations. CUT: LCM/8-Layer as headline, fabricated benchmarks (12,847 etc.), Distributor-as-flagship framing.
- `/distributor-os` (from /mindfleet/distributor-os) — **RE-AUTHOR → PROOF page, demoted.** Framing: completed, production-ready second product; proof the method generalises to a commercial domain; built-first, gave-birth-to-Edu-OS. Optional link → try.quintt.co.in (low prominence). CUT: all supply-chain ROI, +400%/100% benchmarks, pricing, "live/customers."
- `/security` — **RE-AUTHOR (salvage doctrine).** Re-vertical from supply-chain to education/DPDP: immutable ledger, tenant isolation, RLS, no-train-on-your-data, fiduciary boundary. Strong asset; keep spine, swap domain.
- `/about` — **RE-AUTHOR.** Company = builder of the governed-intelligence method (not "enterprise AI"). Hierarchy + trajectory including Edu OS. Team retained. AG bio → MF-2 verify-or-cut ("100+ deployments/20+ countries/Six Sigma/coined Autonomous Enterprise" — verify each or cut; "coined Autonomous Enterprise" awkward under retirement).
- `/careers` — **KEEP.** Light re-vertical only; no numbers, no leak.
- `/contact` `/privacy` `/terms` `/accessibility` — **KEEP.** Utility; fix © 2024→2026 where present.
- **CUT entirely:** `/pricing`, `/mindfleet/roi-economics`, `/mindfleet/tharai`*, `/mindfleet/dic`, `/mindfleet/pharma-os`, `/mindfleet/logistics-os`, `/mindfleet/collections-os`, `/mindfleet/clinic-os`. (*Tharai: cut as a standalone marketing page; may survive as a one-line mention inside /distributor-os or /mindfleet — copy-track decision, not a route.)

## 3. Navigation (TO-BE)
- Primary nav: Home · Edu OS · Platform (MindFleet) · Company · Contact. NO "Solutions" six-tile menu. NO "Pricing". NO "ROI & Economics".
- Company submenu: About · Careers · Security · Contact.
- Global CTA: single primary "Enter Edu OS" → academy.quintt.co.in. Remove "Calculate ROI" everywhere. Remove "Access"→app. and "Try Live Demo"→try. from headline nav (try. allowed only as low-prom link on /distributor-os).
- Footer: prune to real pages; kill the six-vertical product column; fix social (LinkedIn brand), verify Crunchbase sameAs or remove.

## 4. COPY sub-track (Register-B; derive-from-canon → firewall-check → apply)
- Source = canon §1 only. Each page's copy is authored by pulling its mapped §1 claims (per §2 above), never invented.
- Every page gets a firewall check before "done": (1) no internal number; (2) every claim traces to canon §1; (3) MF-2 build-vs-arm; (4) unshipped drafts stay internal.
- Content files to re-author: src/content/{home,mindfleet,distributor-os,security,about}.json; new edu-os content (page currently claims live in-component — author a content source). Delete: pricing.json, roi-economics.json, tharai.json (unless Tharai-as-mention retained), + the stub-vertical content.
- Length-ladder (canon R51 §5 posture): home = scannable/short blocks; /edu-os = the long-form flagship; /distributor-os,/mindfleet,/security = medium; utility = minimal.

## 5. INFRA sub-track (Stage-3 code discipline; STEP-0 → assert-gated → one commit → verify)
Ordered:
- I1 (BLOCKER, do first): **Deploy-repo unification.** Collapse to quintt-main/origin as sole deploy source; retire vercel-origin. Until done, nothing built ships. Verify prod serves from origin.
- I2: **Excise the ROI apparatus.** Delete src/features/roi/**, src/config/roi-assumptions.ts, src/data/commercial/*, roi_* renderer sections, /pricing + /mindfleet/roi-economics routes, "Calculate ROI" CTAs. Delete feature, not just route (client-bundle leak). Verify no ₹/INR literal remains in src.
- I3: **Delete stub-vertical routes** (dic/pharma/logistics/collections/clinic-os) + their nav/footer entries.
- I4: **CTA/subdomain re-point.** cta.ts + navigation.ts: primary → academy.quintt.co.in; remove app./ROI; try. only low-prom on /distributor-os.
- I5: **Org schema + OG.** __root.tsx knowsAbout → new moat vocabulary; replace Lovable lovable.app OG image with a real asset; verify/repair Crunchbase sameAs; canonical/sitemap rebuild for the new (smaller) route set.
- I6 (DEFERRED, logged not done): Fly migration (D2 — separate job).
- INFRA-TAIL correction: academy.quintt.co.in = Edu OS deployment (NOT teardown); supersedes R33 academy/B2C-teardown line. Reconcile in R33 at next PMO gate.

## 6. Build order (next session)
1. I1 deploy-repo unification (blocker).
2. I2/I3 excision (delete ROI + stubs) — clean the tree before adding.
3. Nav/CTA re-point (I4) + schema/OG (I5).
4. Copy re-author page-by-page against §4, home + /edu-os first (the two that carry the flagship), each firewall-checked before commit.
5. /mindfleet, /distributor-os, /security, /about; utility fixes.
Per-repo isolation, one atomic commit per logical step, verify-then-push each.

## 7. Open / carried (not blockers to build)
- AG bio claims MF-2 verify-or-cut (copy-track, at /about authoring).
- Crunchbase sameAs existence (verify or remove).
- Real OG image asset needed (AG to supply or Brain to spec).
- Fly migration deferred (I6).
- R51-in-vault reconciliation to the four decks (canon reconciliation_debt) — next vault gate.
- Deck-accuracy exposure (moat deck "234 live shops") — founder's call, outside this stage.

## 8. Gate
Stage 3 locks on founder push. Next session = BUILD only, executing §6 against this register. No re-litigation of IA/copy-source mid-build; a genuine gap → PMO amendment (infra) or canon/R51 authoring (copy), never improvised in a file.
