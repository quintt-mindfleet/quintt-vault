---
title: "Platform Inventory Register"
type: register
status: living
version: v1.0
last_updated: 2026-12-24
review_cycle: 90d
review_owner: cmopod
last_reviewed: 2026-12-24
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-24
review_triggers: [platform-change]
owner: Anand Ganesan (Founder & MD)
custodian: cmopod
classification: Hybrid IP
access: full-read-all-team
persona_routing: [cmopod, salespod, masterpod]
related:
  - "[[brand-and-marketing-strategy-v1.0]]"
  - "[[channel-strategy-v1.0]]"
  - "[[content-operations-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/06_Business-Sales-and-GTM/02_Marketing/platform-inventory-register-v1.0.md"
tags: [register, platforms, channels, accounts, discoverability, entity]
---

# Platform Inventory Register

| Operating Card | |
|---|---|
| **Owner pod** | cmopod |
| **Trigger** | Weekly review (Monday); any new platform proposed |
| **Inputs** | This register · channel strategy · audience map |
| **Output** | A maintained status per platform, and a next action with a date |
| **Cadence** | Reviewed weekly; audited monthly |
| **Measure** | Platforms that are **Act** and actually fed. Not platforms owned |

---

## §1 — The rule that keeps this list short

A platform earns its place only if all three are true:

1. **An audience that buys is there** — a named buyer from the six in the brand strategy, not "general visibility".
2. **A weekly owner exists** — a named pod or person who feeds it every week.
3. **An outcome is measurable** — profile views, enquiries, citations, referrals; something that moves.

Fail any one and the platform is **Defer** or **Skip**. An account nobody feeds costs more credibility than an account never created — an abandoned page signals a company that has stopped.

**This register is therefore mostly a record of what we deliberately do not do.** That is the point of it.

---

## §2 — Decision vocabulary

| Decision | Meaning |
|---|---|
| **Act** | Claimed or created, branded, and fed weekly. Has an owner and a measure |
| **Maintain** | Exists and is accurate, updated monthly or on change. No new content commitment |
| **Defer** | Worth doing, wrong time. Has a trigger and a review date |
| **Skip** | Deliberately not doing it. Has a reason, so it is not re-litigated every quarter |

**Status vocabulary:** `Live` · `Exists, unbranded` · `To confirm` · `Not created` · `Parked`

`To confirm` is an honest state, not a placeholder. It means the vault does not record whether the account exists, and somebody must check.

---

## §3 — Tier 1 · Entity records

*The machine-readable answer to "who is this company". These feed search, AI engines, procurement checks and investor diligence. They are cheap, they compound, and they are the most neglected.*

| Platform | Purpose | Serves | Decision | Status | Next action |
|---|---|---|---|---|---|
| **Google Business Profile** | Local entity, maps, reviews | College, organisation | **Act** | Live | Completeness pass: NAP Perungudi, hours, 5+ photos, first post |
| **Bing Places** | Local entity (Bing + Copilot surfaces) | College, organisation | **Maintain** | To confirm | Claim; mirror GBP data |
| **LinkedIn company page** | Entity record + secondary broadcast | All | **Act** | Exists, unbranded | Logo, cover, tagline, About, specialties (B-33 §2) |
| **Crunchbase** | Investor + AI-engine entity data | Capital, partner, AI surfaces | **Act** | To confirm | Create or claim; align to canonical entity data |
| **Tracxn** | India-focused company data | Capital, India market | **Maintain** | To confirm | Claim; verify CIN and address |
| **Startup India / DPIIT** | Recognition, government credibility | Government, college | **Act** | To confirm | File — free, ~2 working days |
| **Udyam registration** | MSME status, procurement eligibility | Government, organisation | **Act** | To confirm | File; keep number in the entity record |
| **MCA / CIN record** | Legal entity of record | Procurement, legal | **Maintain** | Live (CIN `U62011TN2025PTC184587`) | Verify address and directors are current |
| **AmbitionBox** | Employer record, India talent | Talent | **Defer** | Not created | Trigger: first hire |
| **Glassdoor** | Employer record | Talent | **Defer** | Not created | Trigger: fifth hire |

**The five that matter now: GBP, LinkedIn company, Crunchbase, DPIIT, Udyam.** Together they are what an AI engine, a college clerk and a procurement officer each check.

---

## §4 — Tier 2 · Broadcast

*Where Quintuple speaks. Two channels get real cadence; the rest exist so that someone searching for us does not find an empty room.*

| Platform | Purpose | Serves | Decision | Status | Next action |
|---|---|---|---|---|---|
| **LinkedIn — Founder** | Primary channel. Category argument, evidence, offers | Learner, college, organisation, capital | **Act** | Live, dormant since Sep | Cadence 2×/week, image-first (B-34 amendments) |
| **LinkedIn — Company** | Amplifies the founder; entity record | All | **Act** | Exists, unbranded | 1 reshare per founder post; monthly company post |
| **X** | Method-level argument; AI/tech audience | Organisation, capital | **Maintain** | Exists | 2–3 posts/week derived from LinkedIn; no original cadence |
| **Instagram** | Learner audience only | Learner | **Maintain** | Exists | 2 posts/week from the same asset; never company positioning |
| **Facebook** | Learner audience, regional reach | Learner | **Maintain** | Exists | Cross-post Instagram; no original work |
| **YouTube** | Demonstration and lecture material | Organisation, college | **Defer** | Not created | Trigger: first recorded cohort session worth publishing |
| **WhatsApp Business / Channel** | Learner conversion and cohort comms | Learner | **Defer** | To confirm | Trigger: 50 paid learners |
| **Threads / Bluesky** | — | — | **Skip** | — | No audience that buys; effort better spent on the founder channel |
| **Telegram** | — | — | **Skip** | — | Same |

**Rule:** one original channel (LinkedIn founder). Everything else is derived. A second original channel opens only when the first is running at cadence for eight consecutive weeks.

---

## §5 — Tier 3 · Discovery and community

*Where people look for an answer, and where an AI engine learns what we are.*

| Platform | Purpose | Serves | Decision | Status | Next action |
|---|---|---|---|---|---|
| **Google Search Console** | Search truth: what we rank for, what is indexed | All | **Act** | Live | Fix indexation — 11 of 44 pages — and the stale redirects |
| **Bing Webmaster Tools** | Bing + Copilot indexing | All | **Maintain** | Live (imported via GSC) | Monthly check only |
| **Reddit** | Practitioner discussion; AI-engine citation source | Organisation | **Defer** | Not created | Trigger: someone has something genuinely useful to say, not a promo |
| **Hacker News** | Technical credibility | Organisation, capital | **Defer** | Not created | Trigger: the refusal demo is publicly viewable |
| **Product Hunt / Uneed** | Launch discovery | Capital, early adopters | **Defer** | Not created | Trigger: a self-serve product exists. Academy is not one |
| **Quora / Stack Exchange** | Long-tail search | Learner, organisation | **Skip** | — | Low-intent traffic; answered poorly by everyone |
| **Medium / Substack** | Owned writing off-site | Organisation, capital | **Skip** | — | The site and LinkedIn carry this better, and we control them |
| **Dev.to** | Developer audience | Organisation | **Defer** | Not created | Trigger: an engineering post worth syndicating |
| **GitHub** | Open-source artefact, technical credibility | Organisation, capital, talent | **Defer** | Not created | Trigger: the open-source artefact decision is taken |
| **YourStory / Inc42** | Indian startup press | Capital, partner | **Defer** | Not created | Trigger: a funding or deployment story worth telling |

---

## §6 — Tier 4 · Authority and citation

*Being cited by someone else is worth more than saying it yourself. This tier is earned, slow, and never bought.*

| Platform | Purpose | Serves | Decision | Status | Next action |
|---|---|---|---|---|---|
| **AI engine surfaces** (ChatGPT, Perplexity, Gemini, Copilot) | 15.3% of current clicks | All | **Act** | Indirect | Structured data, entity consistency, citable definitions — see the GEO guide |
| **Guest articles / bylines** | Category authority | Organisation, college | **Defer** | — | Trigger: two months of consistent founder cadence |
| **Podcasts** | Founder voice, long-form | Capital, organisation | **Defer** | — | Trigger: a specific show with the right audience |
| **Conference talks** | Institutional credibility | College, government | **Defer** | — | Trigger: a deployment or cohort outcome to present |
| **Business directories** (Clutch, GoodFirms) | Procurement shortlists | Organisation | **Skip** | — | We are not an agency; these list agencies |
| **Awards** | — | — | **Skip** | — | Paid credibility is not credibility |
| **Wikipedia** | — | — | **Skip** | — | Not notable yet; a failed attempt is permanent |

---

## §7 — Tier 5 · Owned assets

*The only surfaces nobody can take away, re-rank, or charge for.*

| Asset | Purpose | Decision | Status | Next action |
|---|---|---|---|---|
| **quintt.co.in** | The company's argument, end to end | **Act** | Live | Claim register consistency; fix indexation |
| **`/proof`** | The refusal demonstration | **Act** | Live | Make it the most-linked page in the vault |
| **Academy site** | Programme, pricing, enrolment | **Act** | Live | Enrolment flow instrumented end-to-end |
| **Brochure PDF** | Institutional leave-behind | **Act** | Live (v2.0) | Version it with pricing changes |
| **Brand asset library** | Cover images, post cards, cutouts | **Act** | Live (`04_Assets/social/`) | Grow with each campaign |
| **Email list** | The one audience we own | **Defer** | Not created | Trigger: 50 paid learners. AWS SES is ready |
| **Docs / method site** | IaaGS published | **Defer** | Not created | Trigger: brand strategy §8 rung 6 |

---

## §8 — The act-set, as it stands today

Everything not on this list is either Defer or Skip, and that is deliberate.

| # | Surface | Weekly effort | Owner |
|---|---|---|---|
| 1 | LinkedIn — founder | 2 posts + 90 min of replies | Founder |
| 2 | LinkedIn — company | 1 reshare | Operator |
| 3 | Google Business Profile | 1 post, review response | Operator |
| 4 | Google Search Console | Indexation and query review | Operator |
| 5 | Website | Copy and claim accuracy | Operator |
| 6 | Entity records (Crunchbase, DPIIT, Udyam, Tracxn) | Complete once, maintain monthly | Operator |
| 7 | Instagram / Facebook / X | Derived from LinkedIn | Operator |

**Six surfaces, roughly four hours a week.** If the function cannot hold that, the answer is to cut a surface — never to run six badly.

---

## §9 — Maintenance

| Cadence | Action |
|---|---|
| **Weekly (Monday)** | Status column checked; each Act platform has a next action with a date |
| **Monthly** | Entity records verified against the canonical entity data — CIN, address, phone, website |
| **Quarterly** | Every Defer reviewed: trigger met? If yes, promote to Act and name an owner. If a Defer has been deferred twice, it becomes Skip |

**Consistency rule:** the name, address, phone, website and description must be byte-identical across every Tier 1 record. Inconsistent NAP data is the single most common reason an entity fails to surface in local and AI results.

---

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-24 | Created. Five tiers, four decision states, forty platforms. Establishes the three-part test for Act, names the six-surface act-set at roughly four hours a week, and records the skip-set with reasons. |

---

**Ratified 24 December 2026** by Anand Ganesan, Founder & MD, on review. Status `draft` → `ratified`. Amendments follow the review cycle and the merge gate: nothing here is edited outside a branch and a Founder-approved merge.
