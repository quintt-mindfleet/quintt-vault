---
title: "Website Narrative Strategy"
type: framework
status: living
version: v0.9
last_updated: 2026-12-10
review_cycle: 180d
review_owner: cmopod
last_reviewed: 2026-12-24
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-24
review_triggers: [product-release]
owner: "Anand Ganesan (Founder & MD)"
classification: Hybrid IP
access: full-read-all-team
persona_routing: [cmopod, masterpod, salespod]
related:
  - "[[corporate-narrative-and-messaging-framework-v0.2]]"
  - "[[website-content-and-claim-register-v1.0]]"
  - "[[home-page-narrative-v1.0]]"
  - "[[website-site-architecture-and-page-specs-v1.1]]"
  - "[[website-copy-standard-hv1-conformance-v1.0]]"
  - "[[quintuple-company-vision-statement-v1.0]]"
  - "[[quint-mindfleet-brand-hierarchy-controlled-decision-v1.0]]"
  - "[[quintuple-brand-identity-start-v0.1]]"
  - "[[academy-authorization-architecture-v1.6]]"
vault_path: "Quintuple-KB/02_Functions/06_Business-Sales-and-GTM/02_Marketing/website-strategy/website-narrative-strategy-v0.1.md"
tags: [website, narrative, strategy, minto, vision-led, governance-first, ai-native, draft]
---

# Website Narrative Strategy

**Status: draft for Founder review.** This is the narrative spine for the complete redesign of quintt.co.in, authored in the strategy-first sequence (strategy → design → build) directed by the Founder on 2026-12-10. It is a new document: it does not amend the locked [[corporate-narrative-and-messaging-framework-v0.2|Corporate Narrative and Messaging Framework v0.2]], the approved [[home-page-narrative-v1.0|Home Page Narrative v1.0]] or any other existing authority. Where they conflict with the decisions recorded below, the conflict is named in §10 rather than silently resolved. It authorises no build, deployment, publication or claim; copy drafts and claim rows follow their own approval gates.

## 1. Purpose

The website programme's existing strategy layer (written 7–8 November 2026) predates the Academy-first vault redesign and the approved company foundation. This document updates the narrative layer for the redesigned site:

1. it records the Founder decisions taken in the 2026-12-10 strategy discussion (§2);
2. it sets the site's governing thought, SCQA and Minto pyramid (§3–§5);
3. it fixes the home-page spine, the QUINT treatment and the AI-native feel mechanisms (§6–§8);
4. it carries forward the audience, page-contract and vocabulary discipline of the old programme (§9, §11);
5. it scopes the claim-register refresh that gates all copy (§12).

The strategy layer deliverables, in order: this narrative strategy; the IA restructure specification; the page-by-page content plan; the claim-register refresh. Design and build follow at their own Founder gates.

## 2. Founder decisions recorded — 2026-12-10

| # | Decision |
|---|---|
| D-W1 | **Sequence:** strategy layer → design layer → build layer, with Founder approval at each gate. |
| D-W2 | **Narrative:** vision-led, with the honesty voice intact ("what we cannot show you yet" survives). |
| D-W3 | **IA:** restructure the page architecture, with redirects; the current 17 URLs are inputs, not constraints. |
| D-W4 | **Non-Academy copy:** carry forward under the new identity; no invented claims for Campus, Distribution, Studio or the company pages. |
| D-W5 | **AI-native:** a felt quality only — never stated as a claim, badge or superlative anywhere on the site. |
| D-W6 | **Home spine:** company method first, products as proof. The FDE band leaves the home page and sells on `/academy/programme`. |
| D-W7 | **QUINT:** two-capacity treatment — one line in the home method section, the full stack story on the architecture section, and the five-loop presence as the site's visual signature (§7). |
| D-W8 | **Colour (design layer):** four palettes to trial — ① Dusky Rose `#EAB4AB` / Oxblood `#3F1114` / Leaf Green `#415512`; ② Night Black `#010A12` / Moon White `#F1F7FB` / Bioluminescent Blue `#1AACEA` (Founder wrote `#1AAACEA`, seven digits — confirm at design time); ③ Cutting-mat green `#243518` / Cream `#F6E4CD` / Vermilion `#EB4418`; ④ Deep plum `#3D1219` / Rice white `#F7E9D7` / Matcha green `#95CA41`. Application rule: **on a dark page go bright, on a bright page go deep.** |
| D-W9 | **Skills:** the Founder will add design-layer skills after the strategy layer; noted, not yet specified. |
| D-W10 | **Facts:** some 7 November 2026 status facts have changed; the Founder will supply which. All proof copy waits on that list (W-1). |
| D-W11 | **Narrative angle (2026-12-10):** Quintuple is **not an AI model company** — the vision is greater than the model race. The site argues from pattern history: general-purpose technology never delivers one-machine-does-everything; tools multiplied inside human systems, and laws — governance external to the person, with power to refuse — is what let societies scale. Inside a model, governance is a suggestion; built **outside** it, as an external system, it is an obligation. MindFleet / IaaGS / QUINT *are* that external system. "Governance first" is what the Founder means by AI-native. The Founder's ENIAC-era story is an **analogy for reasoning, not published fact**; any historical detail that reaches copy must be independently dated and sourced (W-4 discipline). How the words "governance first" / "AI-native" are stated or only felt remains open (W-9; D-W5 stands until then). |
| D-W12 | **AI-native defined (2026-12-10):** the Founder's meaning is architectural, not a feel alone: AI is given an **identity carrying governance** — roles, scope, skills, relationship, context, attributes, conditions — which bounds what personas (Nex / Lumi / Pris / Orbi and future personas) may do; every protected request is checked against that identity, deny by default, and a handoff does not transfer authority. Source: locked [[academy-authorization-architecture-v1.6]] §1–§2. **Quintuple is not building a SaaS, LMS, ERP or SAP** — it is building governance-first AI-native infrastructure: **IaaGS** is the system, **QUINT** the technology that powers it, **MindFleet** what it is named in Quintuple (D-554 remains the locked naming authority). Usable in copy as a sourced mechanism summary; the `internal-exclude` source is never quoted verbatim. Resolves W-9; "world's first" stays unstated (D-W5). The Founder's "Lex" vs the vault's "Nex" — W-10. |
| D-W13 | **Deployment = AWS (2026-12-10):** all deployment happens on AWS — the current quintt.co.in site is already hosted on AWS; **all infrastructure discussion is deferred until development is completed.** Supersedes the Vercel deployment plan in S3 (the repo/domain stay quintt.co.in; hosting is an implementation detail resolved at build completion). |
| D-W14 | **Launch gate (2026-12-10):** the website ships **only when the Academy is live** — the redesign launches alongside the Academy, never before it. Academy development is expected complete in 2–3 days (Founder). Narrative consequence: home/academy copy can speak in present tense about a live platform only after that gate passes; before it, status labels stay honest. |
| D-W15 | **Design assets are shared and persona-led (2026-12-10):** design-stage visual assets follow the approved persona-led direction (study: `academy-persona-home-study.png` — Nex/Lumi/Orbi/Pris, QUINT loop backdrop) and must be usable by **both the website and Academy** — one palette-parameterised asset pipeline, not two. Palettes: four trial studies generated for Founder selection (D-W8 execution, files in `04_Design/Concepts/`), QUINT element re-rendered after the palette locks. Design craft: seven-skill shortlist adopted (apple-design, impeccable, hallmark, unslop, redesign, avoid-ai-writing, unslop-seo) with sources, roles and craft requirements recorded in [[website-design-craft-and-skills-v1.0]]. |
| D-W16 | **K-1 resolved — palette = Trial 4 (2026-12-10):** deep plum `#3D1219` / rice white `#F7E9D7` / matcha green `#95CA41` governs the website, the logo's per-band colours (parametric build) and all shared website↔Academy asset tokens. The plum-matcha logo study (`logo-weave-study-plum-matcha-v0.2.png`) is the interim mark tint; the green-cream study remains as reference only. Persona wardrobe stays identity-locked as generated (green/cream garments) unless the Founder directs a re-render — only code-drawn layers follow the page palette. Note: Trial 4 was recorded as "secondary" in [[quintuple-brand-identity-start-v0.1]]; that document's primary/secondary hierarchy is untouched — the website adopts Trial 4 as its governing palette (Founder may promote it in the brand doc separately). K-2 (blue hex confirmation) moot — Trial 2 not selected. |
| D-W17 | **Handoff model (2026-12-10):** development runs two-account — this vault session = the brain (strategy, design direction, work orders, verification); Arena 2 = coding agent configured on `quintt-ai/quintt` (implements, returns results). Channel = **relay mode, prompts delivered in chat**: self-contained work-order prompts are posted in this chat for the Founder to copy into Arena 2 — **the vault records decisions and deliverables, never prompt packs** (Founder instruction, 2026-12-10); results relayed back for verification before the next unit issues. (Amended same day: an earlier version of this row recorded prompts as vault files under `05_Build/` — retracted and that file removed.) Direct GitHub-app access to the repo was offered and not taken (relay chosen for now; the grant remains available). Build constraint: **rework the live repo, not a fresh build**; deployment stays AWS (D-W13); launch gate Academy-live (D-W14). |
| D-W18 | **Stack ratified in place (2026-12-10):** the repo audit (Arena 2 Work Order #0, verified) shows the live repo is **Vite 7 + TanStack Start/Router + React 18 + Nitro SSR** with framer-motion 11 (which *is* Motion), GSAP/ScrollTrigger and ogl — not Next.js. The earlier "Next.js + Motion" line was a pre-audit proposal; the Founder's proceeding with Work Order #1 (issued conditional on this ratification) without a "stack: next" instruction = **ratified: stay on the current stack.** Springs and immersive motion are fully available; rework-in-place honours D-W17; Nitro's AWS preset remains available later under the D-W13 deferral. |
| D-W19 | **Fresh-design pivot (2026-12-11):** the Founder reviewed the rebuilt result as "horribly unstructured" — old layout and imagery under new type. Decisions: (a) **scope = design layer restarts from zero** — new art direction (the 7-Nov direction is rejected; rewrite ordered), new layouts, new imagery, new motion language; **codebase kept** — routes, redirects, SEO, consent, tests, chrome and tokens stand (D-W17's "rework not scratch" is hereby clarified to mean the codebase only); (b) **launch waits for the full redesign** — Academy and site cut over together when both are ready; (c) direction = **three rendered candidates** built as real scrollable pages from the Founder's taste (not-Apple-but-Apple-ambition, **no left/right content-image split layouts anywhere**, stunning, brand-voicing on locked Trial-4 + Option-E), ratified by the Founder picking one; (d) WO#12 (campus) and WO#14 (kaniyan) **held** until the visual spec lands; (e) narrative structure is final — remaining copy gaps = W-1, W-11, draft headlines, Proof contents. |

## 3. The governing thought

Two tiers, because the site must open with the aspiration and answer with the mechanism.

**Roof — the approved public-facing vision, published verbatim** ([[quintuple-company-vision-statement-v1.0]]; the Founder's vision-led decision D-W2 directs its publication, which that document records as a separate action — final wording confirmation happens at content approval):

> To redefine how humans and intelligent systems collaborate, creating a world where autonomy serves purpose and innovation remains accountable.

**Answer — the site's governing thought (draft v2 from the D-W11 angle; APPROVED 2026-12-11 by the Founder — W-2 resolved, this is the home H1):**

> Quintuple is not an AI model company. One model will not do everything, and governance inside a model is only a suggestion — built outside it, where the data lives, it becomes an obligation no query can route around. That external system is what Quintuple builds.

The answer carries the angle (not-a-model-company, the one-model fallacy, inside-vs-outside governance) and the mechanism (enforced where the data lives). The stack — IaaGS, MindFleet, QUINT — is named in the method section (§6) and on About#architecture, not in the roof. The already-live dek (*every answer cited, every access controlled, every decision reconstructable…*) remains the hero dek beneath it. It asserts no proof; every proof statement binds to a claim-register row (§12).

## 4. SCQA — the site's opening argument

| | |
|---|---|
| **Situation** | Every era of general-purpose technology opens with the same bet: build the biggest machine, and one will do everything. It never does — what happens instead is the tool multiplying inside human systems. |
| **Complication** | The AI era is repeating the bet: heavier infrastructure, smarter models, and governance left as documentation inside or above the system — a suggestion where an obligation is required. DPDP, enforceable 13 May 2027, turns the gap into a liability. |
| **Question** | If one model will not do everything — and governance cannot live inside the model — where does it live? |
| **Answer** | Outside it, in the system around it: rules enforced where the data lives, with the power to refuse. That system is Quintuple. |

### The story ladder — where the D-W11 angle lives (analogy, not published fact)

| Rung | The idea | Site home |
|---|---|---|
| **1 · The pattern** | One machine will do everything — the oldest bet in technology, and it never pays off. What pays: tools multiplied inside human systems (computers did not replace mathematicians; they multiplied them, and code was born). | Home §2 · Why now |
| **2 · The requirement** | Tools put humans on top; laws let societies scale. Governance does not live inside the person — it lives outside, in systems with the power to refuse. Inside a model, governance is a suggestion the model may keep or drop; outside it, where the data lives, it is an obligation no query can route around. | Home §3 · The method |
| **3 · The system** | That external system is what Quintuple builds — IaaGS the system, QUINT the technology that powers it, MindFleet what it is called in Quintuple — and it is proven where it ships: products as proof (§6). | Home §3 → About#architecture |

Publication discipline for this ladder: the pattern is argued, not cited; if any historical detail (dates, machines, market figures) reaches copy it is independently dated and sourced first (W-4 discipline). The Founder's instruction is to think from this angle — it is not itself a claim for the register.

## 5. Site-level pyramid

Minto at site level: one governing thought (§3), then MECE supporting clusters ordered as the visitor's questions arise. Each cluster is a navigation destination; each page inside it answers its share and raises the next question.

```
GOVERNING THOUGHT — vision + answer (§3)
├── Q1  Why should I care?            → /            (home: SCQA, the complication, why now)
├── Q2  What does Quintuple do?       → /about (+ #architecture)  — the method: IaaGS,
│                                        the refusal, the stack: IaaGS → MindFleet → QUINT
├── Q3  What can I use today?         → /academy · /academy/programme · /campus ·
│                                        /distribution · /studio  (products as proof, status attached)
├── Q4  Can I believe it?             → evidence destination (shape decided in the IA doc — W-3)
│                                        + /security
└── Q5  How do we start?              → /contact · enrol (one action, audience-appropriate)
```

- **Horizontal logic:** within each cluster, three supporting arguments, MECE, ordered by the audience's decision order (need → mechanism → evidence → action).
- **Vertical logic:** every page opens by answering the question its predecessor raised; the navigation is the table of contents of one argument. This is the mechanism behind "the website speaks itself": a visitor never holds an unanswered question, and reaches /contact already qualified — the site has already told them if they are a bad fit.
- **Careers** sits in the company cluster (Q2). **Investors** get no site page; the investor narrative stays deck-only, as in the old framework.

## 6. Home-page spine (replaces the approved seven-section order for the redesign)

Vision-led, method first, products as proof (D-W2, D-W6). Section order carries the argument:

| # | Section | Job | Notes |
|---|---|---|---|
| 1 | **Hero** | Roof + answer + one action | Vision line, governing thought, dek, status line, evidence rail (price anchor `₹10,000 Stage 1` retained; full pricing table moves to the programme page), QUINT visual presence. No FDE, no syllabus. |
| 2 | **Why now** | The complication — rung 1 of the story ladder | The pattern: one model will not do everything; the infrastructure bet repeats. Trust-as-promise and the DPDP date land here. Market context (FDE postings growth) moves to the programme page where it sells. |
| 3 | **The method** | The mechanism — rungs 2 and 3 | Inside-vs-outside governance (law outside the person, obligation outside the model); the AI-native identity line (roles, scope, skills, relationship, context, attributes, conditions — mechanism summary, D-W12); IaaGS; the refusal as the proof; one stack line: *IaaGS the system, QUINT the technology that powers it, MindFleet what it is called in Quintuple* (D-W7, D-W12). |
| 4 | **Products as proof** | The applications | Four cards with status labels, deliberately unequal weight — Academy runs long (asymmetry rule), Campus / Distribution / Studio stay short. Cards double as audience routing (learn / institution / distribute / build). |
| 5 | **Evidence and limits** | The honesty signature | "What we cannot show you yet" survives intact (D-W2); wording refreshed against the refreshed register. |
| 6 | **One action** | The invitation | Exactly one CTA, audience-appropriate; the "told in the first conversation" close survives. |

Removed relative to the live home: the FDE band (→ `/academy/programme`), the full pricing table (→ programme page), four competing CTAs (already removed once — stays removed).

## 7. QUINT treatment (D-W7)

**Authorised surface** ([[quint-mindfleet-brand-hierarchy-controlled-decision-v1.0|D-554]], locked): QUINT — Quintuple Unified Intelligence Neural Technology — is the selected technology-layer name, intended to power MindFleet; the Founder describes it as the central governance presence. A name, a relationship, an intent. Not deployed, not a product, not an offer, not a human approver, not one of the personas (Nex / Lumi / Orbi / Pris remain distinct). B7 keeps MindFleet-as-product blocked until FY27, so the stack always reads as architecture.

| Capacity | Where | Rule |
|---|---|---|
| **Narrative** | One line in home §3; full stack paragraph + hierarchy diagram on About#architecture (the full name spelled out exactly once, here); named on the evidence and security pages | Status words: designed, intended, in development. Never: deployed, available, launched. |
| **Visual** | The approved five-loop presence as the site's signature element — hero, section markers, footer — recoloured in the winning palette per D-W8's flip rule | The visual never implies a control has run; re-rendered only after a palette is selected. |

Guardrails: QUINT is never shown adjacent to persona imagery in a way that blurs the identities; no technical capability claims (its detailed design still owes controlled reconciliation with D-554); a new claim-register row carries the naming relationship with wording constraints (§12).

## 8. AI-native — the defined meaning (D-W12), and the feel (D-W5)

**AI-native is defined here architecturally, not as a badge.** Per the Founder (2026-12-10), sourced to the locked [[academy-authorization-architecture-v1.6]] §1–§2: AI is given an **identity carrying governance** — roles, scope, skills, relationship, context, attributes and conditions — and every protected request is independently checked against that identity, deny by default; a handoff does not transfer authority; reading, advising, requesting and acting are separately authorised. That identity-bound structure is what makes an actor AI-native in Quintuple's sense: it is why persona authority is bounded rather than assumed. The system that provides it is IaaGS; QUINT is the technology that powers it; in Quintuple it is named MindFleet. Quintuple is not building a SaaS, LMS, ERP or SAP — it is building governance-first AI-native infrastructure.

**Copy constraint:** the source is locked and `internal-exclude`, and it states implementation is not independently validated — so the site states this as *how Quintuple builds* (method/architecture), never as *what a shipped product does today*, until the fresh build evidences it. Public phrasing is a mechanism summary; no verbatim architecture text; register row per §12.

**"World's first" remains unstated (D-W5).** The superlative never appears; the feel is engineered:

1. **Structure is the feel** — Minto answer-first on every page: the site never makes a visitor hunt.
2. **Every claim visibly sourced** — citation chips, evidence rails, register IDs. "Every answer cited" made literal in the interface.
3. **Real system output as content** — screenshots, tables, the refusal demonstration; the machine is visible instead of stock photography (the "one dense element per page" rule, enforced).
4. **Craft as sophistication** — the winning palette with the dark→bright / light→deep rule, Bricolage Grotesque / Atkinson Hyperlegible Next, restrained motion. World-class is felt through execution.
5. **Limits as signature** — the honesty section reads as the most mature surface any AI company publishes. Confidence about limits is the AI-native posture.

## 9. Audience journeys (carried forward from the old framework)

| Audience | Entry | Path | Action |
|---|---|---|---|
| College leadership (A1) | Home | Academy → Programme | Institutional demo / seats |
| Individual learners (A2) | Home, Programme | Programme | Enrol |
| Government & education departments (A3) | Home | Campus → evidence | Institutional briefing |
| Distributor owners (A4) | Home | Distribution | Pilot conversation |
| Enterprise & agency (A5) | Home | Studio | Send requirement |
| Investors | — | no site page; deck narrative only | — |

Per-audience problem/claim/proof tables and "never say" lists remain as recorded in the old framework; their facts re-bind to the refreshed register (§12).

## 10. Relationship to existing sources — conflicts named, not silently resolved

| Source | Status | Relationship |
|---|---|---|
| [[corporate-narrative-and-messaging-framework-v0.2]] | locked | Remains the authority for manifesto, vocabulary and audience tables. **Conflict:** its "governed AI infrastructure — every page" category-first frame yields the roof position to the approved vision (D-W2). The category claim stays LIVE in the answer layer; the old document is unchanged. |
| [[home-page-narrative-v1.0]] | approved | Remains the record of the live home page until replacement copy ships and is approved. **Conflict:** its seven-section order and FDE band are superseded for the redesign by §6 (D-W6). |
| [[website-site-architecture-and-page-specs-v1.1]] | living | Its page contracts, chrome rules and copy requirements carry forward. **Conflicts:** D-PAGE-02's home FDE band is superseded by D-W6; its deliberately-absent `/mindfleet` rule collides with the live `/platform/mindfleet` and `/platform/architecture` — reconciled in the IA restructure doc. |
| [[visual-identity-and-art-direction-v0.1]] | living | Historical for the redesign. The design baseline is the approved brand identity ([[quintuple-brand-identity-start-v0.1]]): palette trials per D-W8, Option E typography, QUINT presence. |
| [[website-content-and-claim-register-v1.0]] | living | Governs every claim without change; refreshed under §12. |
| Vision v1.0 / Academy definition v0.2 / D-554 | locked | The roof, the flagship product definition and the QUINT naming authority respectively. Nothing here amends them. |

On approval of this strategy, the decisions D-W1…D-W17 mirror into [[website-decision-register-v1.0]] (W-6); this document stays the narrative record.

## 11. Page contract (carried forward, formalised as Minto)

Every page, without exception:

1. **Governing thought** — the page's answer, ≤ 60 words, first (SCQA where the page opens an argument).
2. **Three supporting arguments** — MECE, ordered by the audience's decision order; each = mechanism before adjective, with its register IDs visible in the content plan.
3. **Evidence** — at least one dense element (table, schedule, terms list or real system output); proof rung stated honestly.
4. **The limit** — one genuine concession per page (HV-1), stated early.
5. **One action** — exactly one CTA.

Binding copy rules carried forward: [[website-copy-standard-hv1-conformance-v1.0|HV-1 voice]], structural asymmetry (no page renders every section at equal weight), reading level for a dean except on evidence/security pages, D-SEO-01 (no claim without a register row).

## 12. Claim-register refresh scope (gates all copy)

1. **Founder's changed-facts list (W-1)** updates every affected row — expected candidates: C5 (Academy live/learners, under the fresh-build direction), the colleges-piloting and state-government statements (C17 area), enrolment figures, FDE status, pricing confirmation.
2. **New rows:** the public-facing vision line (source: vision v1.0 + D-W2); the QUINT naming relationship (source: D-554, wording constraints per §7); the AI-native definition (source: [[academy-authorization-architecture-v1.6]] §1–§2 — public phrasing is a mechanism summary, method-level not capability-level, per D-W12); the category negation "not another LMS" / "not a SaaS, LMS or ERP" if used (same source §1). The retired descriptor X4 ("Governance-First AI Operating System") stays retired in all forms; "governance first" as a mechanism statement is claim-safe alongside C1.
3. **Re-verify dates** on every row the new home spine and page plans use; rows unverified for six months revert to BLOCKED per the register's own rule.
4. **Carry-over blocks re-checked:** B1 learner counts, B4 outcome claims, B7 MindFleet-as-product, the retired X-list (including "world's first AI-native company" as a claim — D-W5).
5. **Old home open items still live:** H-2 and H-3 (trade-coverage claims) need primary sources before publication.

## 13. Open items

| ID | Item | Owner |
|---|---|---|
| W-1 | Changed status facts list | Founder — blocks content plan and register refresh |
| W-2 | Governing thought wording approval (§3 Answer) — **RESOLVED 2026-12-11: Answer v2 approved as the home H1** | — |
| W-3 | Evidence destination shape: restore `/proof` or fold into About — decided in the IA doc | Strategy layer |
| W-4 | Primary sources for H-2 / H-3 before any publication | Programme |
| W-5 | Inciting-incident paragraph for the About story (carried from old N-2) | Founder |
| W-6 | Mirror D-W1…D-W10 into the website decision register on approval | Programme |
| W-7 | Palette selection trial, then QUINT element re-render (D-W8) | Design layer |
| W-8 | Design-layer skills list (D-W9) | Founder, design layer |
| W-9 | **Resolved (v0.3):** AI-native carries a stated, source-backed definition (D-W12); method-level phrasing only until implementation evidences it; "world's first" stays out (D-W5) | — |
| W-10 | Persona name: the Founder referenced "Lex"; the vault records **Nex** (857 occurrences; auth-arch v1.6 §6 routes denials through Nex/Masterpod) — rename or typo? | Founder | **Resolved 2026-12-10** — approved persona study `academy-persona-home-study.png` labels the persona **Nex** ("Clarity in decisions"); no rename. |
| W-11 | Pricing presentation: register row C15 states two prices (Stage 1 ₹10,000; bundle ₹17,500) but the live site and home-page-narrative v1.0 show three rows (AG ₹10,000 / FDE ₹15,000 / bundle ₹17,500) — canonical public presentation? | Founder |

## Change log

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-12-10 | Initial draft. Records the 2026-12-10 Founder strategy decisions (D-W1…D-W10), the two-tier governing thought, SCQA, site pyramid, home spine, QUINT two-capacity treatment, AI-native feel mechanisms, audience journeys, page contract, conflicts named against locked sources, claim-register refresh scope and open items. Status: draft for Founder review; no copy, build, deployment or claim approved. |
| v0.2 | 2026-12-10 | Records the Founder's narrative angle (D-W11): not an AI model company; pattern history; governance inside vs outside the model; MindFleet/IaaGS/QUINT as the external system; "governance first" as the meaning of AI-native. Rewrites the Answer (v2) and SCQA from that angle, adds the story ladder with publication discipline, extends the register scope (X4 retired descriptor) and opens W-9. |
| v0.3 | 2026-12-10 | Records D-W12: the Founder's AI-native definition (identity carrying governance — roles, scope, skills, relationship, context, attributes, conditions — sourced to locked auth-arch v1.6), the not-SaaS/LMS/ERP/SAP category negation and the IaaGS/QUINT/MindFleet phrasing. Rewrites §8 as defined-meaning + feel with the method-vs-capability copy constraint, updates the home method section, ladder rung 3 and register scope, resolves W-9, opens W-10 (Lex vs Nex). |
| v0.4 | 2026-12-10 | Records D-W13 (deployment = AWS, infra discussion deferred to post-development), D-W14 (hard launch gate: site ships only when Academy is live), D-W15 (persona-led shared asset pipeline website↔Academy; four palette trial studies generated for Founder selection; seven-skill design shortlist adopted and recorded in website-design-craft-and-skills-v1.0). Resolves W-10 (persona is Nex, per approved study); opens W-11 (pricing presentation: two-price register vs three-row live table). |
| v0.5 | 2026-12-10 | Records D-W16 (K-1 resolved: palette Trial 4 plum/rice/matcha governs website + shared asset tokens + logo per-band; persona wardrobe identity-locked; K-2 moot) and D-W17 (two-account handoff: relay mode, work orders in 05_Build, live-repo rework constraint). Companion deliverables issued same day: IA restructure and navigation spec v1.0 (deliverable ②) and Work Order #0 (read-only repo audit for Arena 2). |
| v0.6 | 2026-12-10 | Amends D-W17 per Founder instruction: Arena 2 prompt packs (work orders) are delivered in chat for copy-paste and are never committed to the vault — the vault records decisions and deliverables only. Removes `05_Build/work-order-00-repo-audit.md` from the vault; its content is reissued in chat. |
| v0.7 | 2026-12-10 | Records D-W18 (stack ratified in place: TanStack Start + Motion — the audit showed the repo is Vite/TanStack, not Next.js; ratified by the Founder proceeding with WO#1). Work Order #1 (design-system foundations) verified and accepted with one accepted deviation — the lockfile acceptance line is corrected for all future work orders: lockfile changes must mirror the intended package.json changes only, nothing else. |
| v0.8 | 2026-12-11 | **W-2 RESOLVED:** the Answer v2 line is approved by the Founder as the home H1 — "Quintuple is not an AI model company. One model will not do everything, and governance inside a model is only a suggestion — built outside it, where the data lives, it becomes an obligation no query can route around. That external system is what Quintuple builds." §3 marker updated; open-items row closed; unlocks the home rebuild work order. |
| v0.9 | 2026-12-11 | **D-W19 fresh-design pivot:** design layer restarts from zero (carry rules ended); codebase kept; launch waits for the full redesign; direction = three rendered candidates (anti-split-layout rule); WO#12/WO#14 held; D-W17 clarified to codebase-only. |

---

**Ratified 24 December 2026** by Anand Ganesan, Founder and MD, on review.
