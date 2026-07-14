---
title: "Session Recap — 2026-07-14 — S-67 — Website: Kombai Home Live, Contact Firewall Cut, Restyle Rollout Begun"
type: session-recap
status: locked
version: v1.0
session_id: S-67
last_updated: 2026-07-14
owner: Anand Ganesan (Founder & MD)
classification: Internal
related:
  - "[[Session-Recap-2026-07-13-S-66-website-live]]"
  - "[[Kombai-Home-Design-Brief-and-Tokens-S67]]"
  - "[[Website-Canonical-Facts-Layer-S-63]]"
  - "[[Website-Site-IA-and-PMO-S-63]]"
vault_path: Quintuple-KB/00_Vault-System/Session-Recaps/Session-Recap-2026-07-14-S-67-website-kombai-home-live-contact-firewall.md
tags: [session-recap, edu-os, website-development, kombai, design-rollout, firewall, iaags-canon, continuity]
---

# Session Recap — 2026-07-14 — S-67 — Website: Kombai Home Live, Contact Firewall Cut, Restyle Rollout Begun

> Resumed S-66. Swapped design tool Emergent→Kombai (IDE-native, writes to the local repo). Ruled the site identity = "trust infrastructure that shares Superhuman's craft discipline" — NOT a Superhuman clone. Kombai designed + implemented Home; verified live locally. Locked the white background token set (option B). Discovered and cut a LIVE PRODUCTION firewall leak on Contact (ROI + distributor vocabulary — S-66 removal was incomplete). Committed Home's implementation and the irreplaceable Kombai canvas. Four commits landed; tree clean. Contact restyle (Commit B) is mid-flight — STEP-0 captured, B1 not yet authored. NOTHING PUSHED — production still serves the old/leaky site by founder's batch-push ruling.

## 1. RESUME HERE

**Next action (S-68): author Commit B1 — Contact presentational restyle.** All build-inputs are in §7 of this recap (no re-discovery needed). B1 = dark→light theme migration of Contact's 5 presentational sections to the `--gov-` system; B2 (form section) follows with functional wiring preserved. Then page 3 (recommend `/edu-os` — flagship, home CTAs point into it).

**Repo state:** quintt-main `main` HEAD = `7649ee7`. Working tree CLEAN. FOUR commits local-only, unpushed:
- `8fc1122` — white background token system [B]
- `241550c` — Contact firewall cut (ROI + distributor vocabulary)
- `656074a` — Home Kombai design implementation (components, primitives, gov tokens)
- `7649ee7` — Kombai canvas committed as reference-of-record

**Vault HEAD after this recap: TBD (this push).**

## 2. Tool + identity rulings (S-67)

- **Design tool: Emergent → Kombai.** Kombai is IDE-native (VS Code), codebase-aware, writes production code into the LOCAL repo; workflow = local edit → review → push. Credits: **EXHAUSTED** — Kombai cannot generate more. All design already produced and captured in the canvas.
- **Identity ruling (founder):** the site looks like **"trust infrastructure that shares Superhuman's craft discipline"** — NOT a Superhuman clone. KEEP Superhuman's craft (warm→now-white neutrals, flat depth via tint+hairline, one rationed accent, one typeface, whitespace). KILL its consumer DNA (electric-purple voltage, gradient hero, floating product cards, and especially the Cortex/Spline particle-brain animation — it depicts ungoverned black-box AI, the exact opposite of the IaaGS thesis).
- **Locked token system** (`--gov-` namespace, in `src/index.css` + `tailwind.config.ts` `gov` colors): canvas `#FFFFFF`, panel `#F5F5F4`, ink `#292827` (warm-black, deliberate), ink-muted `#6B6A67`, hairline `#E7E5E4`, accent `#0F5F54` (governed teal), inverse `#13182A`, on-inverse `#FFFFFF`. Font: Hanken Grotesk. Accent-alt (institutional indigo `#23406B`) was offered as an A/B but teal was kept.
- **Background = option B (proper white)** chosen from rendered pixels over the original warm-cream (`#FAF8F2`) — canvas/panel/hairline moved together as one coordinated pass (whitening canvas alone would have made warm panels read MORE sandy by contrast).

## 3. Home — DONE, LIVE (local), VERIFIED

Kombai implemented Home as a self-contained component tree under `src/components/home/` (10 sections + 4 primitives + types = 769 lines), replacing the old config-driven `homeConfig`/`home.json` render path. `HomePageRoute()` now returns `<HomePage/>`. Copy was pulled VERBATIM from the live site (firewall-clean — verified by diff against production). Founder eyeball-verified Home renders clean on a running dev server (the true gate, not just structural). Committed at `656074a`.

## 4. Contact firewall — LIVE PRODUCTION LEAK found + cut (`241550c`)

**Finding:** the live Contact page was leaking Register-A/off-canon material — the S-66 "Contact ROI removal" was INCOMPLETE (it cut the roi_assessment form path + 4 distributor fields, but left ROI in title/meta and distributor vocabulary in copy). Kombai's Contact canvas faithfully MIRRORED this leak — the breach was upstream in the source, not manufactured by Kombai. (This corrected an initial mis-attribution: verify-then-assert paid off.)

**Cut (11 assert-gated replacements across 3 files):**
- `src/routes/contact.tsx` + `src/lib/seo/registry.ts`: dropped "ROI" from title/description/og-description (kept identical across both files).
- `src/pages/Contact.tsx`: distributor vocabulary → institution-framed replacements:
  - "Map platform scope against route, dispatch, and collection workflows." → "Understand how the platform maps to your institution's workflows."
  - "Review adoption expectations for managers and field teams." → "Review what adoption looks like for administrators and staff."
  - tool-stack placeholder "…dispatch, route planning, and collections." → "Systems already in use that this would sit alongside."
  - area-of-interest placeholder "Route execution, dispatch control, collections discipline, etc." → "The capability or outcome you want to explore."
  - org-type placeholder "Distributor group, channel partner, platform partner, etc." → "Government body, institution, technology partner, etc."

**Firewall pass stated:** Contact now carries no ROI framing, no distributor vocabulary, no internal number. **CARRY-FORWARD:** these replacement strings are Register-B and must be reconciled into R51/Canonical-Facts at the next VAULT authoring pass (currently live in-component, not yet sourced).

**Context-split preserved (NOT cut):** `src/content/distributor-os.json` keeps dispatch/route/collections (domain-correct — it's the Distributor OS product page). `src/data/careers/open-roles.ts:59` "field teams" is a careers surface — flagged for the careers pass, not this cut.

## 5. Continuity commits (exposure closed)

- `656074a` — Home implementation committed (was untracked on ONE machine; irreplaceable since credits gone). Explicit-path staged; `.kombai/` deliberately excluded from this commit.
- `7649ee7` — `.kombai/canvas/home-kombai.canvas` (376 KB) committed as reference-of-record. It is the ONLY canvas and holds ALL 7 page designs; cannot be regenerated. `.DS_Store` already gitignored (line 24); empty `design-systems/` not staged. Tree now fully clean.

## 6. Founder rulings + decisions (S-67)

- **Chrome fence (binding):** Kombai is fenced OUT of header/footer/nav/routing entirely. These are shared routed components (`MainLayout → components/canonical/Navbar + Footer`), Codify-owned. Kombai supplies visual tokens for chrome, never regenerates it. (Kombai's canvases render flat `#`-linked chrome — a canvas artifact; real routes survive because Codify never adopts canvas chrome.)
- **Contact = cut-and-restyle** (not full re-author): keep the 4-path inquiry taxonomy (generic B2B, clean), strip ROI + distributor vocabulary, restyle body to `--gov-`.
- **Push = BATCH with the redesign** (not hotfix-now). ACCEPTED EXPOSURE: quintt.co.in still serves the old ROI/distributor Contact + old design until the batch deploys via quintt-main → manual FF → vercel-origin. Brain to stop re-flagging; execute the FF when the batch is ready.
- **academy.quintt.co.in serves Edu OS = CONFIRMED WORKING** (founder verified). Closes the S-66 open thread; the flagship "Edu OS"/"Enter Edu OS" CTA target is sound. Stop flagging.
- **`.kombai/` = committed into repo** (founder's browser-open-canvas-for-HTML workflow depends on the file existing; committing protects the only copy).

## 7. Commit B build-inputs — STEP-0 report VERBATIM (so S-68 needs no re-discovery)

**Contact is currently DARK-themed** — B1 is a dark→light migration, not a token swap. Map `bg-deep-1/bg-deep-2`→`gov-canvas`/`gov-panel`, `text-white`→`gov-ink`, `text-white/70`→`gov-ink-muted`, `amethyst`→`gov-accent`, `foreground`/`background`/`border`/`card`/`muted`→`gov-*` equivalents.

**Shared style consts (`src/pages/Contact.tsx` lines 15-24):**
- `fadeUp` (15-18) / `stagger` (19) — framer-motion variants (PRESERVE, functional).
- `fieldBaseClass` (20-21): `"h-11 w-full rounded-md border bg-deep-2 px-3.5 text-sm text-white placeholder:text-deep-muted focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amethyst/40"`
- `inputBaseClass` (22): `` `${fieldBaseClass} border-deep` ``
- `textareaBaseClass` (23-24): `"w-full rounded-md border border-deep bg-deep-2 px-3.5 py-3 text-sm text-white placeholder:text-deep-muted focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amethyst/40"`
- No `labelClass`/`buttonClass` consts. Labels inline: `"mb-1.5 block text-xs font-medium text-white/70"`. Buttons inline per-instance.

**Sections — outer `<section>` + inner container:**
1. Hero (625-652): `"pt-0"` → `"container-narrow flex min-h-[42vh] flex-col items-center justify-center text-center md:min-h-[45vh]"`
2. Inquiry Paths (654-709): `"section-padding bg-card"` → `"container-narrow"`
3. Form (711-1012): `"section-padding bg-deep-1"` (has `id="contact-form"`, `ref={formSectionRef}`) → `"container-narrow"` → `"mx-auto max-w-2xl"`
4. Response Philosophy (1014-1024): `"section-padding bg-card"` → `"container-narrow"` → `"mx-auto max-w-3xl text-center"`
5. Alternative Paths (1026-1056): `"section-padding bg-background"` → `"container-narrow"` → `"mx-auto max-w-4xl rounded-2xl border border-border bg-card p-6 md:p-8"`
6. CTA Band (1058-1079): `"section-padding bg-muted/30"` → `"container-narrow text-center"`

**Inquiry-path card className (687-691):** `` `group relative rounded-xl border p-6 text-left transition-all focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-amethyst/50 md:p-7 ${selectedPathId === path.id ? "border-foreground/25 bg-background shadow-sm ring-1 ring-foreground/10" : "border-border bg-background hover:border-foreground/10 hover:shadow-sm"}` ``

**Buttons:**
- Hero CTA (645): `"inline-flex items-center justify-center rounded-md bg-foreground px-6 py-3 text-sm font-medium text-background transition-colors hover:bg-foreground/90"`
- Form submit (1004): `"inline-flex h-11 w-full items-center justify-center gap-2 rounded-md bg-white px-6 text-sm font-medium text-foreground transition-all hover:bg-white/90 disabled:cursor-not-allowed disabled:opacity-70 sm:w-auto"`
- Alt-paths TrackedCTA (1040): `"inline-flex w-full items-center justify-center rounded-md border border-border px-4 py-2 text-sm font-medium text-foreground transition-colors hover:bg-secondary sm:w-auto"`
- CTA-band TrackedCTA (1073): `"inline-flex w-full items-center justify-center rounded-md border border-border px-5 py-2.5 text-sm font-medium text-foreground transition-colors hover:bg-secondary sm:w-auto"`

**B2 (form section) caution:** lines 711-1012 carry react-hook-form (`register`/`errors`), zod validation, analytics payload, honeypot (`website` field), hidden `inquiryType`, and per-path conditional fields. Restyle presentation ONLY — do not disturb any `register`/`errors`/`aria-*`/analytics attribute. Split B1 (5 presentational sections) from B2 (form) to contain risk.

## 8. Rollout plan + artboard inventory

**Kombai canvas artboards (7):** Home ✓ (done), Contact (B in flight), Edu OS, Distributor OS, Security, About, Careers.
**NO artboard (compose from Home's committed pattern library — the 4 primitives + section patterns; Codify + Brain design execution, zero credits):** MindFleet (NOTE: platform/tier-2 page, not boilerplate — lower fidelity ceiling flagged as a decision), and the 3 legal pages (Privacy / Terms / Accessibility).
**Rollout method:** founder opens each artboard in-browser → pulls HTML → Brain converts to a Codify packet that (a) restyles the EXISTING page to `--gov-` visual, (b) keeps content from the page's canonical source (firewall-checked per page), (c) never adopts canvas chrome.
**Config-driven pages (edu-os, mindfleet, distributor-os, security, about) will migrate to `src/components/<page>/` like Home did** — different pattern from Contact (Contact is already a standalone component, restyled in place).

## 9. HARD LESSON — the source can leak, not just the canvas (promote to R36)

Home's copy was verbatim-clean; Contact's was not — because the LIVE SOURCE page was leaking and Kombai mirrored it. **Rule:** every page's DEPLOYED SOURCE gets a firewall discovery BEFORE restyle — check the source, not just the canvas; the canvas inherits whatever the source carries. Corollary (reaffirmed): "pre-existing / out of scope is never a firewall pass" — the S-66 Contact ROI removal was declared done but incomplete; the leak lived on production until S-67 cut it (still live until the batch push).

## 10. Other R36 candidates (promote at next PMO gate)

- **Verified ≠ committed ≠ pushed** — three distinct states. C1 (home) was committed with the dev server DOWN → "committed, not verified"; founder ran a separate eyeball pass to close the render gate before building on top. Don't build on an un-rendered commit.
- **Chrome is Codify-owned because it carries routing a design tool can't see.** Kombai's flat `#`-link chrome was a canvas artifact; the §0.3 ownership fence (design tool = body visual; Codify = routing/chrome/content/merge) proved itself on first contact.
- **Explicit-path staging held under load** — 16 uncommitted files on the tree throughout; every commit staged only its own paths, never `git add -A`. No cross-contamination.

## 11. State at close

Four commits landed, tree clean at `7649ee7`. Home redesign live+verified locally and safe in git. Contact firewall leak cut locally (still live on production per batch ruling). Canvas (all 7 designs) protected in-repo. Contact restyle B1 is the immediate next build with all inputs in §7. Stage-3 END-bar UNCHANGED (gates proposal emission, not website; no movement this session). Sarvam DPA (CR-9/OI-7) unchanged, still AG-side, still longest lead.

## 12. Memory-promotion candidates (founder to ratify — exception path)

- Design tool is now **Kombai** (Emergent retired); credits exhausted; canvas is the reference-of-record for remaining pages.
- Website identity ruling: **"trust infrastructure sharing Superhuman's craft discipline"**, `--gov-` white token system, Autonomous-Enterprise-style consumer flash rejected.
- The **firewall discovers the deployed SOURCE, not just the design canvas** (durable method principle).

(Most sessions promote nothing; surfaced for awareness, not auto-applied.)
