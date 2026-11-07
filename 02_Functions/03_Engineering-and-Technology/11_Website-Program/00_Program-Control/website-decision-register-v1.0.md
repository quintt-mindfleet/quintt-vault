---
title: "Website Program — Decision Register"
type: decision-log
status: living
version: v1.0
last_updated: 2026-11-07
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing: [masterpod, ctopod, pmopod]
related:
  - "[[website-program-lead-and-conflict-register-v0.1]]"
  - "[[Strategy-Blueprint-v1.0]]"
vault_path: Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/00_Program-Control/website-decision-register-v1.0.md
tags: [website-program, decision-register, single-source-of-truth]
---

# 10 — Decision Register

**Quintuple Technology Private Limited — Corporate Website Programme**
Version v1.0 · 7 November 2026 · Authority: single source of truth for *why*

> Any requirement, copy line or build ticket that contradicts this register is wrong.
> Anything not in this register is not decided. **Do not infer.**

Status key: **LOCKED** = Founder-ratified · **RECOMMENDED** = proposed, needs ratification · **OPEN** = blocking input required

---

## A. Commerce and portfolio

| ID | Decision | Status | Source |
|---|---|---|---|
| D-BR-01 | Commerce ranking: **Academy → Distribution → Campus → Studio**. MindFleet is a layer, never a product until FY27 | LOCKED | Founder, 7 Nov |
| D-BR-02 | Public category frame = **"governed AI infrastructure"** (plain language). IaaGS retained beneath it as the named method | LOCKED | Founder, 7 Nov |
| D-BR-03 | **EKOS retired from all external surfaces.** Internal name for the vault only | RECOMMENDED | Derived from D-BR-02 |
| D-BR-04 | **CTA hierarchy.** Consumer pages (`/`, `/academy`, `/academy/programme`): primary = **Enrol** → `learn.quintt.co.in`; secondary = institutional demo. Institutional pages (`/campus`, `/security`, `/contact`): primary = institutional demo. Sign-in is a ghost header link, never a primary CTA | **AMENDED 2026-11-07** | Founder ruling; supersedes "site-wide primary = demo". Campus still does not consume the consumer primary slot |
| D-PAGE-01 | `/academy` is a **platform page** — capabilities and features. The programme, pricing and FDE move to `/academy/programme` | **RATIFIED 2026-11-07** | Founder ruling |
| D-PAGE-02 | Home hero is **company-only**. FDE appears once on home, inside the "one programme, two stages" band, as stage two — never in the hero, never standalone | **RATIFIED 2026-11-07** | Founder ruling |
| D-PAGE-03 | Every archetype has exactly one primary CTA; **sign-in never occupies a primary slot** | **RATIFIED 2026-11-07** | Founder ruling |
| D-TERM-01 | **"Stage" replaces "semester"** across all website programme material and legal drafts. Stage 1 = AI Governance, Stage 2 = Forward Deployed Engineer. Banned from public copy: "semester" — it positions the buyer as an enrolled student rather than a working professional or an institution | **RATIFIED 2026-11-07** | Founder ruling. Scope: website programme + legal drafts. Annexure A carries the change at its v2 |
| D-COPY-01 | **HV-1 is binding on all website copy.** The standard is **ratified and locked** (Founder confirmation 7 Nov 2026 — the vault had it as a draft, in error). R1–R7 govern every page. Structural asymmetry (R6) is a design-system rule: uniform section weight is a defect. "Compound" is banned as a verb, permitted as a proper noun in our own principle names | **RATIFIED 2026-11-07** | Founder instruction || D-VIS-04 | **Two surfaces, two palettes, one type system.** Site = S-67 teal; Academy application = Daylight & Phosphor (violet/lime/gold). Shared: Hanken Grotesk, IBM Plex Mono, hairline geometry. Revisit only if a marketing CTA ever lands a visitor directly inside the application | **RATIFIED 2026-11-07** | Reconciled with [[Design-Direction-Academy-Daylight-and-Phosphor-v1.0]] |
| D-BUILD-01 | **The build target is the existing live repository `quintt-ai/quintt`, amended in place.** Not a greenfield build. Development happens in a separate Arena account with repo access; that account reads build packets, not the vault. The Founder relays packets and returns output | **RATIFIED 2026-11-07** | Founder instruction |
| D-BUILD-02 | **Recon before build.** AUDIT-FE-003 is run against the live repo first; BUILD-FE-033 is then reissued as v1.1 substituting measured structure for the assumed `public/`+`src/` convention | **RATIFIED 2026-11-07** | Since the repo is live, guessing its structure risks a production outage |
| D-LEGAL-05 | **Pro-rata is a manual Legal review, and no formula or timing is published.** The policy may say refunds after cohort start are pro-rata against undelivered sessions and are reviewed by Legal. It may not state a unit, a formula, a worked example, or a review period | **RATIFIED 2026-11-07** | Founder instruction; L4 §11 |
| D-BUILD-03 | **Amend in place: keep the skeleton, replace the visual layer.** Reuse routing, SSR, config-driven nav/footer, JSON-LD, content JSON, legal template and the Supabase edge function. Replace `index.css` and `tailwind.config.ts` in full; retire ~25 bespoke diagram components | **RATIFIED 2026-11-07** | AUDIT-FE-003 results |
| D-INFRA-01 | **Hosting = AWS `ap-south-1` (Mumbai).** New site deploys to AWS, not Fly.io `sin`. Nitro preset stays `node-server` (container), so the 308/301/header middleware in `src/server.ts` survives unchanged. Compute target is the engineering team's call; §14.7 of BUILD-FE-033 carries the recommendation and cost | **RESOLVED 2026-11-07 (AG)** | AUDIT-FE-003 conflict C-1; Founder ruling |
| D-DATA-10 | **Website DB = `zhjwxamqeypgtvbvwcpd` (`Quintt-website`, `ap-south-1`).** Verified 2026-11-07: this project has **no `public` schema** — no `enquiries` table, no `create_contact_submission` RPC. It is a clean target and everything must be built. Live enquiries currently go to `adbmjmkguhzcaxjeldxq`, which returns **403 from the programme's Supabase account** — it is in a different organisation and cannot be read, exported or migrated from here. Existing leads must be exported by whoever owns that project | **RESOLVED 2026-11-07 (AG) — target.** *Migration of historic leads still open (RELAY-FE-002)* | AUDIT-FE-003 conflict C-2; live Supabase inspection |
| D-PRC-01 | **Programme duration: 180+ hours total.** Stage 1 (AI Governance) = 25 sessions / 75 hours / 3 blocks / 3 capstones. Stage 2 (FDE) = 5 modules. **"25 sessions, 75 hours" describes Stage 1 only** — pages that present it as the whole programme are wrong | **RATIFIED 2026-11-08 (AG)** | Founder correction; `home-page-narrative-v1.0` |
| D-PRC-02 | **Pricing: Stage 1 ₹10,000 · Stage 2 FDE ₹15,000 · both ₹17,500 against ₹25,000.** ₹7,500 is the **saving**, never the price of Stage 2. Institutional cohorts quoted on request | **RATIFIED 2026-11-08 (AG)** | Founder correction; supersedes the "₹7,500 incremental" framing in BUILD-FE-035/036 |
| D-VIS-05 | **Visual direction moves to "rich"** — depth, imagery and layered composition permitted. Overrides the no-photography / no-depth austerity of `visual-identity-and-art-direction-v0.1`. Surviving constraints: no cliché effects, no GSAP/Lottie/three.js, no scroll-jacking, motion budget, WCAG 2.2 AA, mobile p75 CWV | **RATIFIED 2026-11-08 (AG)** | Founder decision after reviewing the rendered austere build |

| D-BR-06 | **No public pricing** except B2C Academy. Institutional pricing on request only | LOCKED | Founder, 7 Nov |
| D-BR-07 | Distributor OS revenue (₹1.5L, Jan–Mar 2026, one customer) **is cleared for public use**, with NDA-safe phrasing | LOCKED | Founder, 7 Nov |

## B. Naming

| ID | Decision | Status |
|---|---|---|
| D-NAME-01 | Vertical: **Quintuple Education** | LOCKED |
| D-NAME-02 | Programme product: **Quintuple Academy** (was MindFleet Academy / MAP) | LOCKED |
| D-NAME-03 | Institution product: **Quintuple Campus** (was Edu OS) | LOCKED |
| D-NAME-04 | Distribution product: **Quintuple Distribution** (was Distributor OS) | LOCKED |
| D-NAME-05 | Service arm: **Quintuple Studio** (was IaaGS Studio / IaaGS Core) | LOCKED |
| D-NAME-06 | **MindFleet held to FY27.** No product page, no pricing, no purchase path. Nameable as the architecture only | LOCKED |
| D-NAME-07 | **"OS" is reserved for MindFleet.** No product may use it. No named roadmap of future products | RECOMMENDED |
| D-NAME-08 | Academy and Campus are **editions of one system** (2 of 6 personas vs 6 of 6), not parent and child | LOCKED |
| D-NAME-09 | Academy rename adopted on the website **before launch**; government-facing Edu OS naming decays quietly in existing decks | LOCKED |

## C. Product and curriculum

| ID | Decision | Status |
|---|---|---|
| D-PROD-01 | **FDE goes live Monday 9 November 2026**, before the site launches 10–11 Nov | LOCKED |
| D-PROD-02 | **FDE is purchasable only with AI Governance.** No standalone FDE SKU | LOCKED |
| D-PROD-03 | **One programme, two stages.** Public prices: Stage 1 **₹10,000**; full programme **₹17,500**. FDE's ₹15,000 is a component value, never a saleable price | LOCKED |
| D-PROD-04 | Programme duration = **75 hours** (25 sessions × 3h) = `duration_minutes` **4,500**. Database currently says 3,747 and must be corrected | LOCKED |
| D-PROD-05 | **Autonomous Enterprise renamed** in the curriculum (T1-S09, T2-S09) to IaaGS vocabulary | LOCKED |
| D-PROD-06 | Annexure A issued in **two editions**: public download + confidential proposal | LOCKED |
| D-PROD-07 | The 13-persona / 107-lead / 615-specialist estate is shown **as architecture only — never as counts** | LOCKED |

## D. Data and infrastructure

| ID | Decision | Status |
|---|---|---|
| D-DATA-01 | Website DB = **new, dedicated Supabase project**. No learner data, ever | LOCKED |
| D-DATA-02 | All **product** databases on AWS. Migration owned by the engineering team — out of scope here | LOCKED |
| D-DATA-03 | Website is hosted on **AWS**; database on **Supabase** | LOCKED |
| D-DATA-04 | **No end-user authentication** on the website. B2C signup happens in the product | LOCKED |
| D-DATA-05 | Funnel modelled as an **append-only event log**, not mutable lead rows | RECOMMENDED |
| D-DATA-06 | Cross-project linkage by **`person_key = HMAC-SHA256(email)`**, never raw email movement | RECOMMENDED |
| D-DATA-07 | Academy → website data flows by **pull only** (scheduled job reads Academy). Academy is never modified | LOCKED |
| D-DATA-08 | Website project = **`Quintt-website`**, ref `zhjwxamqeypgtvbvwcpd`, region `ap-south-1` | LOCKED |
| D-DATA-09 | Analytics = **Umami, self-hosted on AWS `ap-south-1`**. No new third-party processor; cookieless by default | LOCKED |

## E. Funnel and operations

| ID | Decision | Status |
|---|---|---|
| D-FUNNEL-01 | **Two lanes with different time constants.** B2C = fast/self-serve (minutes–days). B2B/B2G = long/cadenced (weeks–months) | LOCKED |
| D-FUNNEL-02 | Lead ownership is **Vimal Christopher (CBO)** today, moving to a multi-user console | LOCKED |
| D-FUNNEL-03 | Every enquiry is **timestamped, owned, SLA-stamped and source-attributed** at capture | RECOMMENDED |
| D-FUNNEL-04 | Console is built **after** launch; the schema is built **before** it | RECOMMENDED |
| D-OPS-01 | Monitoring, WAF, alerting via **AWS** (CloudWatch, GuardDuty, Route 53) | LOCKED |
| D-OPS-02 | Accessibility target **WCAG 2.2 AA** | LOCKED |
| D-OPS-03 | WhatsApp Business + Meta agent configured as a contact channel | LOCKED |
| D-SEO-01 | A **Claim Register** governs every public claim. No claim ships without a source and an approver | LOCKED |
| D-SEO-02 | **Privacy-first analytics** (Plausible or Umami) | LOCKED |
| D-BOT-01 | Website assistant named **Kaniyan** — advisory in tone, computational in discipline | LOCKED |
| D-BOT-02 | Kaniyan's corpus = **published pages + a Founder-signed answer register only**. The vault is explicitly excluded | LOCKED |
| D-BOT-03 | Kaniyan ships with a **public scope-and-limits page** | LOCKED |

## F. Legal

| ID | Decision | Status |
|---|---|---|
| D-LEGAL-01 | Legal pack L1–L6 required; **drafts by programme, review and execution by Indian counsel** | LOCKED |
| D-LEGAL-02 | Grievance channel = **legal@quintt.co.in**, held by the Legal Council team | LOCKED |
| D-LEGAL-03 | **Seller identity must be published** on a site that sells courses — legal name, address, contact, grievance route | LOCKED |
| D-LEGAL-04 | GSTIN may remain unpublished | RECOMMENDED |

---

## G. Open items — blocking

> **Status as of 7 November 2026.** The Founder has formally approved this set — see [[website-program-ratification-record-v1.0]]. O-01, O-02 and O-09 are resolved; O-03 is the only remaining hard blocker on design and build.

| ID | Item | Blocks | Status 7 Nov |
|---|---|---|---|
| **O-01** | **Registered office address** to publish as seller identity | L1, L2, L5, footer, Razorpay | **RESOLVED 7 Nov — published as `4/608, V.O.C. Street, Ground Floor, Perungudi, Chennai, Tamil Nadu 600041, India`.** Founder ruled Chennai correct; the contradictory "Chennai City Corporation / Kanchipuram" GST-form string is not used. Applied in L1, L2, L5. See [[website-program-ratification-record-v1.0]] |
| **O-02** | **Named grievance officer** (person + designation) | L5, L1 | **RESOLVED 7 Nov — Karthick Saravanan, Legal Officer, `legal@quintt.co.in`.** Applied in L1 and L5. Consent to be publicly named confirmed by the Founder sign-off; confirm with the individual before publication |
| **O-03** | **Visual register ratification** | All design/build | **RESOLVED 7 Nov** — S-67 white base, `--inverse` punctuation, `Brand-Color-System-v2.0` superseded. Radii 2/3/0 and mono-as-evidence settled. Nothing open |
| **O-04** | `/mindfleet` page retirement confirmed (redirect to `/about#architecture`) | IA, redirects | OPEN |
| **O-05** | Analytics tool | Consent, L7 | **RESOLVED — Umami, self-hosted on AWS `ap-south-1`.** No new sub-processor; data stays in India; cookieless by default |
| **O-06** | GST / invoicing details for B2B | L3, B2B sales | OPEN |
| **O-07** | WhatsApp Business number and configured flow | Tier C contact | OPEN |
| **O-08** | Website Supabase project | Funnel build | **RESOLVED — `Quintt-website`, ref `zhjwxamqeypgtvbvwcpd`, `ap-south-1`, ACTIVE_HEALTHY, `public` schema empty (clean slate)** |
| **O-09** | **Refund policy decisions** (cooling-off, post-start, gateway fees, institutional) | L4 | **RESOLVED 7 Nov — ratified**: 15-day cooling-off through cohort start · pro-rata after start · Quintuple absorbs gateway fees · institutional deferred to L3. **The pro-rata *unit* is under human counsel review, ruling due ~22 Nov 2026**; L4 §4 holds the proposed default (scheduled session) meanwhile |

---

## H. Superseded by this register

| Document | Superseded on |
|---|---|
| `Website-Narrative-and-Funnel-Release` (2026-08-20) | "Academy = Edu OS student-learning persona" — contradicted by D-NAME-08 |
| `Website-Canonical-Facts-Layer-S-63` §"Category name & hierarchy" | IaaGS-only chrome — superseded by D-BR-02 |
| `Brand-Color-System-v2.0` | Superseded by O-03, whichever way it is ruled |
| `Quintuple-Moat-v1.0` §8 ("234 live shops") | Factual error — corrected by D-BR-07 phrasing |
| `Canonical-Facts-v1.1.5` §2 (AE / 8-Layer / LCM) and §7 (Sharmila; DOS "Live") | Pending vault correction |
