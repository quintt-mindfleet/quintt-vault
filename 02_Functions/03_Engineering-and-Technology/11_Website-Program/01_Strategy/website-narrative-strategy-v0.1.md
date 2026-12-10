---
title: "Website Narrative Strategy"
type: framework
status: draft
version: v0.1
last_updated: 2026-12-10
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
vault_path: "Quintuple-KB/02_Functions/03_Engineering-and-Technology/11_Website-Program/01_Strategy/website-narrative-strategy-v0.1.md"
tags: [website, narrative, strategy, minto, vision-led, draft]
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

## 3. The governing thought

Two tiers, because the site must open with the aspiration and answer with the mechanism.

**Roof — the approved public-facing vision, published verbatim** ([[quintuple-company-vision-statement-v1.0]]; the Founder's vision-led decision D-W2 directs its publication, which that document records as a separate action — final wording confirmation happens at content approval):

> To redefine how humans and intelligent systems collaborate, creating a world where autonomy serves purpose and innovation remains accountable.

**Answer — the site's governing thought (draft wording, Founder approval required — W-2):**

> Quintuple builds intelligence as a governed system: AI whose limits are enforced where the data lives, not in documents the system never reads. Every answer cited, every access controlled, every decision reconstructable by someone who was not in the room.

The answer carries the mechanism (governance at the substrate) and the already-live dek. It asserts no proof; every proof statement binds to a claim-register row (§12).

## 4. SCQA — the site's opening argument

| | |
|---|---|
| **Situation** | Every institution is adopting AI; model capability is no longer the constraint. |
| **Complication** | The limits are promises. Rules live in documents the system does not read, so policy is advisory and the system is sovereign — and DPDP, enforceable 13 May 2027, turns every promise into a liability. |
| **Question** | How do you adopt intelligence you can actually defend — to an auditor, a regulator, a board? |
| **Answer** | Quintuple: intelligence as a governed system. The rules live in the substrate; a query that should be refused is refused by the database. |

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
| 2 | **Why now** | The complication | Trust-as-promise, the document-vs-substrate problem, the DPDP date. Market context (FDE postings growth) moves to the programme page where it sells. |
| 3 | **The method** | The mechanism | IaaGS; the refusal as the proof; one stack line: *MindFleet, the platform; QUINT, the technology layer designed to power it* (D-W7). |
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

## 8. "World's first AI-native company" — five feel mechanisms (D-W5)

The phrase never appears. The feel is engineered:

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

On approval of this strategy, the decisions D-W1…D-W10 mirror into [[website-decision-register-v1.0]] (W-6); this document stays the narrative record.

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
2. **New rows:** the public-facing vision line (source: vision v1.0 + D-W2); the QUINT naming relationship (source: D-554, wording constraints per §7).
3. **Re-verify dates** on every row the new home spine and page plans use; rows unverified for six months revert to BLOCKED per the register's own rule.
4. **Carry-over blocks re-checked:** B1 learner counts, B4 outcome claims, B7 MindFleet-as-product, the retired X-list (including "world's first AI-native company" as a claim — D-W5).
5. **Old home open items still live:** H-2 and H-3 (trade-coverage claims) need primary sources before publication.

## 13. Open items

| ID | Item | Owner |
|---|---|---|
| W-1 | Changed status facts list | Founder — blocks content plan and register refresh |
| W-2 | Governing thought wording approval (§3 Answer) | Founder |
| W-3 | Evidence destination shape: restore `/proof` or fold into About — decided in the IA doc | Strategy layer |
| W-4 | Primary sources for H-2 / H-3 before any publication | Programme |
| W-5 | Inciting-incident paragraph for the About story (carried from old N-2) | Founder |
| W-6 | Mirror D-W1…D-W10 into the website decision register on approval | Programme |
| W-7 | Palette selection trial, then QUINT element re-render (D-W8) | Design layer |
| W-8 | Design-layer skills list (D-W9) | Founder, design layer |

## Change log

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-12-10 | Initial draft. Records the 2026-12-10 Founder strategy decisions (D-W1…D-W10), the two-tier governing thought, SCQA, site pyramid, home spine, QUINT two-capacity treatment, AI-native feel mechanisms, audience journeys, page contract, conflicts named against locked sources, claim-register refresh scope and open items. Status: draft for Founder review; no copy, build, deployment or claim approved. |
