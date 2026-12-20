# B-04p · About — the nine-section rebuild

**Status:** issued, supersedes the section spine in `B-04-about.md`
**Page:** `/about`
**Source of record:** `website-content-narrative-plan-v1.0.md` **§2a** (About copy — APPROVED, Founder 2026-12-14; doc changelog to v2.9, nothing after 2026-12-14 amends About)

---

## 0. Why this package exists

`B-04-about.md` issued a six-section spine — A1 Vision · A2 Mission · A3 Values · A4 Architecture · A5 Founders · A6 Close.

**That spine appears in no vault document.** It was authored in the build package itself. The approved spine in §2a is nine sections, and five of them were never built:

| §2a | Section | Built under B-04 |
|---|---|---|
| 1 | Hero | **absent** |
| 2 | The vision | A1 + A2 (split across two bands) |
| 3 | Why we exist | **absent** |
| 4 | The name | reduced to values strip only (A3) — set-of-five and five meanings absent |
| 5 | The method | A4 — **built on the six QUINT layer glosses instead of the five principles** |
| 6 | What we build | **absent** |
| 7 | What comes next | **absent** |
| 8 | The people | A5 |
| 9 | Limit + action | A6 |

The three unsourced method paragraphs retracted on 2026-12-19 were written into the gap left by section 5's approved copy — the five principles and the guard line, which were in §2a throughout.

**Rule added:** a build package may not define its own section spine. The spine is quoted from the plan, section by section, before any copy is written.

---

## 1. Sources, by section

| Section | Copy source | Status |
|---|---|---|
| 1 Hero | live `/about` (headline, dek) + §2a anchors | approved |
| 2 Vision | `C30` + supporting line (§2a) + `C29` + status label | approved |
| 3 Why we exist | live `/about`, section "WHY WE EXIST" | live, verbatim |
| 4 The name | §2a five meanings + `C31`; origin line from `corporate-brand-strategy-v0.1` §4.4 | **origin line gated — sign-off** |
| 5 The method | §2a: headline, IaaGS phrase, five principles, stack, guard line | approved |
| 6 What we build | live `/about`, section "WHAT WE BUILD" | live, verbatim |
| 7 What comes next | live `/about`, section "WHAT COMES NEXT" | live, verbatim |
| 8 The people | live `/about` + `C47` + `B-04-about.md` §3.2 third-person bio | approved |
| 9 Limit + action | §2a limit line + live body + `?cta=about_working_talk` | approved |

Live copy was re-fetched from `https://www.quintt.co.in/about` during this session. It is quoted here rather than paraphrased; it is the source of truth for sections 3, 6, 7, 8 and the body of 9.

---

## 2. What the current build must lose

1. **A4's six layer glosses** (01 Identity · 02 Policy · 03 Retrieval · 04 Evaluation · 05 Record · 06 Orchestrator). They are approved, and they belong to Home's method band. About's method is the **five principles**. Do not carry them across.
2. **The headline "Governance built outside the model."** on A4. That is Home's h2. §2a's method headline is **"Governance is a system property."**
3. **The "BUILD WITH CLARITY / Let's make useful technology more responsible."** band and its two CTAs. The spine ends on **one action** (section 9). Two closing action bands is a defect.
4. **A3 Values as its own band.** The values strip lives inside section 4, under the name's headline, per §2a.
5. **Both `/platform/*` links.** Retarget to `/mindfleet`.

---

## 3. The nine sections

| # | Section | Anchor | Display | Text role | Meta | Motion | Image |
|---|---|---|---|---|---|---|---|
| 1 | Hero | — | H1 d1 | dek (lead) | kicker, two CTAs | type rises on enter, reverses on scroll-up | none — type-led |
| 2 | The vision | — | pull-quote, d2 oversized | supporting + mission (one role) | status label | pin; quote drifts against the image | approved band, 1699×926 |
| 3 | Why we exist | `#why` | H2 d2 | two paragraphs + closing line (one role) | kicker, caption | scrub reveal, reverses | live scene asset |
| 4 | The name | — | H2 d2 | five meanings | kicker, values strip | stroke draw on the diagram, reverses | set-of-five line-art |
| 5 | The method | `#architecture` | H2 d2 | IaaGS + five principles + stack | guard line | stagger, rule draws | stack plate |
| 6 | What we build | `#portfolio` | H2 d2 | lead + maturity line | four card labels | card stagger, reversible | none |
| 7 | What comes next | — | H2 d2 | two paragraphs | TODAY / BY FY27 | timeline draws left→right, reverses | none |
| 8 | The people | `#people` | H2 d2 | two paragraphs + quote + bios | kickers, roles, attribution | text rises, portraits still | three portraits |
| 9 | Limit + action | — | H2 d2 | body + limit line | four chips | settle | none |

Type ceiling per `DESIGN.md` §1.3: **3 / 3** in every section. Diagram and card type is component type and is listed separately, never counted.

---

## 4. Copy — verbatim, with provenance

### 1 · Hero

- Kicker (meta): `ABOUT QUINTUPLE`
- H1 (display): **Building technology with purpose, structure and responsibility.** — live, kept (§2a)
- Dek (text): **Quintuple is a technology company working at the intersection of governed AI, practical systems and human responsibility. We bring together a method for thinking and building, products designed for specific contexts, and a team focused on turning ideas into useful work.** — live, kept. The live page splits this across two paragraphs; render as one lead.
- CTA 1: **Explore what we build** → `#portfolio`
- CTA 2: **Meet the people** → `#people`

### 2 · The vision

- Kicker (meta): `OUR VISION`
- Pull-quote (display, `C30`, verbatim): **"To redefine how humans and intelligent systems collaborate, creating a world where autonomy serves purpose and innovation remains accountable."**
- Supporting line (text, §2a): **"Trust should be earned through what a system can demonstrate, with its limitations and conditions made clear — not assumed because of what it promises."**
- Mission line (text, `C29`, verbatim): **"Our mission: To build governed AI infrastructure that institutions can adopt without being asked to trust a vendor."**
- Status label (meta, sentence case): `Company vision — aspirational, not a claim that it already exists.`

Supporting line and mission share one text role; the mission line is separated by 32px and no rule.

### 3 · Why we exist

- Kicker (meta): `WHY WE EXIST`
- H2 (display): **Technology should do more than add capability.**
- Text: **Organisations are being given more powerful tools, more information and more ways to automate. But useful technology must do more than produce an impressive result. It must fit the work people do, respect the context in which decisions are made and make responsibility clear.**
- Text: **Quintuple exists to bring those considerations together—to build technology that is purposeful in its design and practical in its application.**
- Caption (meta, on the image): **Illustrative scene, not a Quintuple team, office or customer.**
- Closing line (text role, after a hairline): **The question is not only what technology can do. It is what it should help people do, and how responsibly.**

### 4 · The name

- Kicker (meta): `THE NAME`
- H2 (display): **Why we named it Quintuple.**
- Origin line (text, **gated**): **"The name, the philosophy and the architecture converged on five irreducible principles — first-principles design, not branding retrofitted to a name."** — `corporate-brand-strategy-v0.1` §4.4. Canonical internal wording, first public use. **Founder sign-off required before publish.** If not signed, delete this line and keep the section on headline + five meanings + values strip.
- Five meanings (text role, ruled rows, numerals in mono 01–05):
  1. **Human purpose**
  2. **Autonomy with boundaries**
  3. **Accountability by evidence**
  4. **Learning and continuity**
  5. **Quality from considered decisions**

  Stated as foundation, not claim. **No glosses, no expansion** — the plan gives the five phrases only; a sentence under each would be invention.
- Values strip (meta, `C31`, names only, title case, no definitions): Governance-First · Architect Mindset · Practitioner-Led · Compounding Intelligence · Built in India

### 5 · The method — `#architecture`

- Kicker (meta): `THE METHOD`
- H2 (display): **Governance is a system property.**
- Text: **Intelligence as a Governed System — IaaGS — is the approach that brings purpose, context, authority and accountability into how technology is conceived and delivered.**
- Five principles (text role, five ruled rows, numerals mono):
  1. **Purpose** — what are we trying to achieve?
  2. **Context** — what do we need to understand?
  3. **Authority** — who can decide and act?
  4. **Accountability** — how can decisions be understood and reviewed?
  5. **Learning** — what should improve next?
- Stack line (text role, three parts): **IaaGS — the system · QUINT — the technology layer that exists today · MindFleet — the system it becomes, by FY27.**
- Guard line (meta): **"A public explanation of the method's principles — not an exposure of its internal operating model."**

### 6 · What we build — `#portfolio`

- Kicker (meta): `WHAT WE BUILD`
- H2 (display): **One company. Different contexts. A shared discipline.**
- Lead (text): **Quintuple's work spans learning, institutional systems, distribution operations and technology delivery. Each offering addresses a different need, while drawing on the company's governed approach.**
- Four cards (component type, not counted):
  - `01 / Learning` · **Quintuple Academy** · A learning experience that brings AI Governance and Forward Deployed Engineering together in a structured programme. → `/academy`
  - `02 / Institutional software` · **Quintuple Campus** · An institutional software product bringing together the people, responsibilities and workflows involved in education. → `/campus`
  - `03 / Distribution operations` · **Quintuple Distribution** · A product focused on the connected operational needs of distribution businesses. → `/distribution`
  - `04 / Technology delivery` · **Quintuple Studio** · Technology support, development and implementation for founders, agencies and organisations looking to build, rescue or extend their systems. → `/studio`
- Maturity line (text): **Each offering has its own purpose, scope and stage of maturity. We aim to be clear about those differences wherever we present them.**

### 7 · What comes next

- Kicker (meta): `WHAT COMES NEXT`
- H2 (display): **A method today. A product ambition for tomorrow.**
- Text: **MindFleet is the governed method informing Quintuple's work today. Its architecture provides a conceptual structure for connecting that method to systems and applications.**
- Text: **Quintuple intends to make MindFleet commercially ready as a product by FY27. It is a future direction—not a product available for purchase today.**
- Timeline (meta labels): **TODAY** — Governed method informing Quintuple's work · **BY FY27** — Intended commercial product readiness
- Links: **Explore the method** → `/mindfleet` · **Explore the architecture** → `/mindfleet` (both dead `/platform/*` targets retargeted)

`FY27` only. "Q2 2027" is never published.

### 8 · The people — `#people`

- Kicker (meta): `THE PEOPLE BEHIND QUINTUPLE`
- H2 (display): **A company is built by the people who carry the work forward.**
- Text: **Quintuple is founder-led and built through the contribution of people across business, engineering, operations and delivery.**
- Text: **The method gives the work a common direction. The people behind it bring judgement, experience and responsibility to the decisions that move it forward.**
- Quote (text role, after 48px and a hairline): **"How do we ensure that intelligence serves the purpose of the people using it?"**
  Attribution (meta): **Anand Ganesan, Founder & Chief Architect**
  This is the **only** first person on the page. The perspective file stays internal beyond it.
- Founder card: `FOUNDER / ARCHITECTURE` · **Anand Ganesan** · **Founder & Chief Architect** · third-person bio approved in `B-04-about.md` §3.2, verbatim:
  > Fifteen years structuring enterprise execution across BPO, banking and distribution — 100+ automation bots deployed across 20+ countries, and a Six Sigma Black Belt. That experience produced one conviction: execution fails less from a lack of effort than from a lack of structure. Quintuple is that structure. Its thesis is I = MC² — Intelligence = Models × Context² — and from it the company builds Intelligence as a Governed System: intelligence designed to operate within clear boundaries.
  Counts are `C47`: personal credentials, never aggregated, never rounded, never restated as a business metric.
- Business card: `BUSINESS / OPERATIONS` · **A. Vimal Christopher** · **Chief Business Officer (CBO)** · live bio verbatim:
  > Vimal leads business growth, sales, and operational execution at Quintuple. He brings broad experience in strategic planning, enterprise operations, organizational leadership, and performance management. His background spans financial services, business transformation, technology-enabled solutions, and process excellence. At Quintuple, he focuses on translating the company's governed technology into durable customer, commercial, and operating outcomes.
- Engineering group: `ENGINEERING TRANSFER` · **The method travels beyond the founder.** · **The engineering group carries the governed method from design through delivery.**
  - **Manoprathaban S** — Engineering Architect — Leads Quintuple's core engineering function and led the team building Quintuple Distribution, applying the governed method to the work of engineering and delivery.
  - **Hemalatha T** — Engineer — Contributed to the engineering of Quintuple Distribution as part of the team applying the governed method to its build.
  - **Hariharan Rajesh** — Engineer — Contributed to the engineering of Quintuple Distribution, working with the team through its build and delivery.
- Portraits: existing files in `public/images/team`. Alt text carries name **and** role, per `B-04o`.

### 9 · Limit + action

- Kicker (meta): `WORK WITH US`
- H2 (display): **How we can help you.** — §2a wording. **Open:** the live page reads "Different challenges call for different conversations." One-word swap if the Founder prefers live.
- Text: **You may be exploring a learning programme, considering an institutional system, looking at distribution operations or seeking technology support.**
- Text: **Start with the work you need to do. We'll help identify the relevant Quintuple offering and the right next conversation.**
- Limit line (text), separated by 32px: **This page describes who we are and where we're going — the vision is a direction, not a claim that the future, or the technology behind it, already exists. What we cannot show you yet, we say so.**
- Chips (meta, not links): Learning · Institutional systems · Distribution · Technology
- **One** action: **Talk to Quintuple** → `/contact?cta=about_working_talk`

---

## 5. Removal of the trailing band

The live page's final band — `BUILD WITH CLARITY` / *Let's make useful technology more responsible.* with CTAs to `/academy` and `?cta=about_closing_contact` — is **not in the nine-section spine** and is removed. The page ends on section 9's single action. Two action bands on one page is a defect, not a flourish.

---

## 6. Acceptance — enumerated

| # | Row | Pass condition |
|---|---|---|
| 1 | Section count | 9, in §2a order: hero → vision → why → name → method → build → next → people → limit+action |
| 2 | Anchors | `#why`, `#portfolio`, `#people`, `#architecture` all resolve; hero CTAs land on `#portfolio` and `#people` |
| 3 | Six glosses absent | 0 occurrences of `Identity` / `Policy` / `Retrieval` / `Evaluation` / `Record` / `Orchestrator` as About section content |
| 4 | Method headline | reads "Governance is a system property."; "Governance built outside the model." absent from `/about` |
| 5 | Five principles | all five present with their exact questions |
| 6 | Guard line | present, verbatim |
| 7 | Stack line | IaaGS · QUINT · MindFleet, FY27; the string "Q2 2027" absent |
| 8 | Values | five names, title case, no definitions, no uppercase tracking |
| 9 | Five meanings | five phrases, no glosses |
| 10 | Dead links | 0 occurrences of `/platform/` in the built page; both section-7 links land on `/mindfleet` |
| 11 | Trailing band | "Let's make useful technology more responsible." absent |
| 12 | One action | exactly one CTA in section 9, `?cta=about_working_talk` |
| 13 | First person | the Anand quote is the only first-person sentence on the page |
| 14 | Type ceiling | every section reports N used / 3 max, components listed separately |
| 15 | Motion | nine sections, nine distinct treatments; every scroll-linked value reverses on scroll-up; no transition exceeds 600ms |
| 16 | No-JS + reduced motion | all nine sections render in SSR; reduced motion leaves a static, complete page |

---

## 7. Open, carried

- **Section 4 origin line** — `corporate-brand-strategy-v0.1` §4.4 is canonical but internal. First public use; needs a sign-off or a delete. The section is complete without it.
- **Section 9 headline** — §2a says "How we can help you."; live says "Different challenges call for different conversations."
- **Section 3 scene asset** — the live `about-purpose.png` with its honest caption is retained. Replace only if the Founder calls it.
- **Team facts** — W-1 refresh outstanding; the bios above stand as the current record.

---

## 8. Section 4 — visual treatment (decided)

### 8.1 What went wrong in the first build

The first nine-section build rendered section 4 as an unlabelled ring: five dots of equal size on a circle, one of them matcha, no numerals, no labels, no relationship to the five rows beneath it.

Three defects, recorded so they are not reintroduced:

1. **Wrong metaphor.** Five evenly spaced points on a circle read as a cycle or a dependency. The five meanings are a set. The numbering 01–05 is editorial, not causal.
2. **No information.** The most prominent object in the section carried zero content — 200px of geometry, no labels, no numerals.
3. **Arbitrary colour.** The single matcha dot pointed at nothing. Colour that marks nothing is decoration.

### 8.2 The decision

Three directions were rendered as art reference (`wireframes/img/`):

| Ref | Direction | Founder |
|---|---|---|
| `name-a-schematic.png` | Labelled ring, drafting grid | selected option 1, not adopted |
| `name-c-plate.png` | Blueprint plate, horizon + five ticks | **adopted** |
| `name-b-specimen.png` | Five specimen panels | selected option 2, not adopted |

**Adopted: the plate's structure, with the ring's drafting detail.**

The panel direction was set aside because five empty boxes are the skeleton of an idea rather than the idea. The ring was set aside because it asserts a cycle; its construction grid was kept because that grid is what separates a drafting sheet from a stock circle.

### 8.3 Two corrections the reference images could not carry

1. **The matcha node becomes state.** In the reference, node 01 is filled for no reason. All five nodes start open. As each row enters view, its node fills matcha and its tick thickens by 0.5px; scrolling up empties it. Colour then means *this one, now*.
2. **The construction grid is adopted from the ring reference.** A 2%-plum grid, visible only inside the plate, behind the horizon.

### 8.4 Not assets

The two selected images are **direction, not artwork for the page.** Section 4 is built in CSS and inline SVG:

- a raster plate goes soft on any 2× display;
- it cannot carry the state change in 8.3;
- it cannot expose the five phrases to assistive technology;
- the numerals must be text, not pixels.

No image file from `wireframes/img/` ships to the site.

### 8.5 Build spec

**1440.** Plate inset 64px, 1px plum border at 30% opacity, ground `#FBF2E6`. Horizon at 40% of the plate's height, 1px solid plum, full plate width minus inset. Five equal columns. Per column: tick rising 14px above the horizon; node 9px centred on the tick top; numeral `01`–`05` in mono 11px, +0.12em, 55% plum, 18px above the node; phrase in Instrument Serif 26px/1.14, `max-width: 12ch`, 16px below the numeral. The longest phrase — *Quality from considered decisions* — must break as *Quality from / considered decisions*; if it orphans "decisions" the column is too narrow.

**Values strip.** Hairline under the plate, inside the inset, aligned to the same five columns, Inter 12px, `#4E3B3A`, names in title case. It reads as a legend for the five above it, not a footnote.

**Type ceiling.** display (h2) + one text role (origin line) + meta (numerals, values) = **3 / 3**. Phrases sit inside a component and are listed separately.

**≤900.** The plate unrolls: five rows stacked, ticks become 16px left-edge leaders into each phrase, numerals inline at the left, horizon retained as the row-divider rule. Nothing shrinks below 22px.

**≤600.** Plate inset drops to 32px; border retained.

### 8.6 Motion

Horizon draws left→right over 480ms on entry; ticks land 60ms apart; each phrase rises 8px behind its tick and the node fills as it settles. Entirely reversing on scroll-up. Reduced motion: plate static and complete, nodes filled per 8.3's resting state (all open). No transition above 600ms.

### 8.7 Acceptance

| # | Row | Pass condition |
|---|---|---|
| 1 | No raster | zero image files from `wireframes/img/` in the built bundle |
| 2 | No ring | zero circular paths in the section |
| 3 | Numerals | five, mono, above their ticks, as text nodes |
| 4 | Node state | nodes empty at rest; fill follows row entry; empties on scroll-up |
| 5 | Longest phrase | breaks 2 lines, no orphan |
| 6 | Values alignment | five values on five column centres, legend under the plate |
| 7 | Type roles | 3 / 3, component type listed separately |
| 8 | Reduced motion | static, complete, no state change |
| 9 | Copy | unchanged from §4 — no glosses, no new strings |

### 8.8 Shipped

Commit `dc6e8ca` (code repo). Ring removed; plate built in CSS and inline SVG; no raster in the bundle.

| Measure | Value |
|---|---|
| Plate height @1440 | 520px |
| Phrase measure | 16ch on the fifth column (spec said 12ch) |
| Phrase line counts @1440 | 1 · 2 · 2 · 2 · 2 |
| Type roles | 3 / 3; five serif phrases reported as component type |

**Deviation accepted, with a correction owed.** The 16ch exception was granted as a width change to stop "decisions" orphaning. It should not survive as an exception: a per-column `max-width` makes five columns of unequal measure, and unequal measure across a set reads as accidental. The measure belongs to the grid track, not to each item.

**Correction:** remove `max-width` from `.phrase`. Let the column track (≈244px at 1440) be the measure, and set `text-wrap: balance` so two-line phrases break evenly. One rule, five equal blocks, no exceptions in the acceptance table.

**Not verified here:** the three screenshots (`about-name-plate/name-1440.jpg`, `-900.jpg`, `-390.jpg`) live in the code repo, which is unreachable from the vault workspace. Acceptance of the rendered result is therefore conditional on the Founder's eye, not on this record.

---

## 9. The three blockers — decided

Founder, 2026-12-20: `/mindfleet` links stand as they are; the origin line and the section 9 headline are decisions delegated to this account.

### 9.1 `/mindfleet` — stands

Both section 7 links keep pointing at `/mindfleet`. That route currently 301s to `/about#architecture`. The redirect is accepted as a temporary connection: when the MindFleet page ships, the links resolve without a page edit. **Not a defect; recorded so it is not "fixed" by rewiring to `/about#architecture` in markup** — the link must name its real destination.

### 9.2 The origin line — deleted

The line was `corporate-brand-strategy-v0.1` §4.4, canonical but internal, standing in for copy that was never written for publication. Deleted for three reasons:

1. **Provenance.** Internal strategy wording is not public copy. It would have been the only string on the page without a public approval behind it.
2. **Term collision.** It says "the philosophy and the architecture converged on five irreducible principles." On this page, *architecture* already means the method — `#architecture` is section 5. Two senses of one word, three sections apart.
3. **It argues about branding on a page about a company.** "Not branding retrofitted to a name" defends the name to a reader who never doubted it.

The section now answers its own headline: the headline asks why the name, the five rows answer. Type roles drop from 3 to **2** (display + meta) — under the ceiling, not at it.

### 9.3 Section 9 headline — live wording kept

`§2a` records the headline as "How we can help you." and annotates it **(live)**. It is not what is live. The live page reads **"Different challenges call for different conversations."**

The annotation is the tell: `§2a` intended to *keep* the live headline and mis-transcribed it. The plan's intent is served by the live wording, which is also the better headline — it sets up the four chips beneath it and the body's four audiences, where "How we can help you." is generic and vendor-voiced. **Keep live.** No copy change ships.

### 9.4 Build delta

1. Delete the origin line from §4. Plate top: h2 spans columns 1–7, right half deliberately empty. Plate `min-height` 448 (from 520); horizon stays at 40% of plate height.
2. `.phrase { max-width: none; text-wrap: balance; }` — removes the 16ch exception (see §8.8).
3. Verify §9's headline reads "Different challenges call for different conversations."; change it if the build shipped "How we can help you."
4. No other change. No `/platform/` rewiring.

### 8.9 Shipped — `1b13704`

| Measure | Value |
|---|---|
| Plate height @1440 | 448px |
| Phrase size @1440 | 26px — unchanged, per the no-shrink rule |
| Line counts @1440 | 1 · 2 · 1 · 1 · 2 |
| Fifth phrase @1440 | "Quality from" / "considered decisions" — no orphan |
| §9 headline as rendered | "Different challenges call for different conversations." |

Removing the per-item `max-width` and letting the track carry the measure changed four of the five line counts — three phrases that were wrapping are now single-line. The ragged bottom (columns 2 and 5 two lines, the rest one) is expected for a set and needs no correction.

**Open defect, 901–1024px.** The five-column grid cannot hold these phrases at those widths: "decisions" drops alone onto a third line. Reported, not patched, as instructed.

**Decision — move the unroll breakpoint to 1024.** A five-column read needs roughly 240px per track to hold a 26px phrase without breaking mid-thought; between 901 and 1024 the tracks are narrower than that. The correction is a format change, not a type change: below 1025 the plate unrolls into the stacked treatment already specified in §8.5 (ticks become left-edge leaders, numerals inline). This removes the defective range entirely rather than fudging a width inside it. Phrases stay at 26px.

### 8.10 Breakpoint settled at 1100 — `2e1637f`

Measured after the move to 1024:

| Phrase | 1025 | 1100 | 1200 |
|---|---|---|---|
| Human purpose | 1 | 1 | 1 |
| Autonomy with boundaries | 2 | 2 | 2 |
| Accountability by evidence | 2 | 2 | 2 |
| Learning and continuity | 2 | 2 | 2 |
| Quality from considered decisions | **3** | 2 | 2 |

Conflict range **1025–1066**. At 1025 the whole grid is degraded (2·2·2·2·3) against 1·2·1·1·2 at 1440 — so the five-up plate was never a real state at that width, it was a squeeze.

**Rule:** a breakpoint is not placed at the measured pixel of failure. Margin is set above the measurement, because font loading, zoom and longer strings all move the edge. **Unroll at ≤1100; the five-up plate runs from 1101.**

This is a format decision, not a type compromise: phrases stay 26px, no width rules, no intermediate sizes. The plate is a wide-viewport component, which is acceptable for a set that reads as a diagram.

Arena 2 declined to relax a constraint to make the acceptance row pass, and reported the conflict instead. That is the behaviour that kept the About rebuild honest.
