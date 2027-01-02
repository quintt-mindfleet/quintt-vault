---
title: "Investor Deck v0.1 — Slide Copy and Source Map"
type: narrative
status: draft
version: v0.1
last_updated: 2027-01-04
review_cycle: 30d
review_owner: masterpod
last_reviewed: 2027-01-04
review_triggers: [round-open, comp-set-change, first-mou, category-evidence, ask-decided]
owner: Anand Ganesan (Founder & MD)
function: 01_Strategy-and-Capital
classification: Closed IP
access: founder-only
persona_routing: [masterpod, cfopod, salespod]
related:
  - "[[Category-and-Buyer-Definition-v1.0]]"
  - "[[Comparable-Transactions-v1.1]]"
  - "[[Three-Year-Projection-CY2027-29-v1.0]]"
  - "[[Fundraising-Strategy-Framework-v1.0]]"
  - "[[pricing-and-packaging-register-v1.0]]"
cadence: "revised on any number change; frozen before an investor meeting"
measure: "every figure on a slide traces to a document, and every gap is marked as a gap"
vault_path: "Quintuple-KB/02_Functions/01_Strategy-and-Capital/Strategic-Narratives/Investor-Deck-v0.1.md"
tags: [capital, fundraising, deck, narrative, pitch]
---

# Investor Deck v0.1

**This is slide copy and its source map, not a designed deck.** Every figure below appears with the document it came from. **A figure that cannot be traced does not go on a slide** — that rule is the whole reason the vault exists, and the first place it gets broken is a pitch.

**Gaps are marked `[GAP]` in the copy itself.** Not quietly omitted, not filled with a plausible number. Four slides cannot be finished from the vault today: market size, team, proof, and the ask. **The deck can be built around them and shown without them; it cannot be shown with them invented.**

---

## Operating Card

| | |
|---|---|
| **Owner** | masterpod |
| **Trigger** | Any investor conversation; any raise |
| **Inputs** | Category definition, comp set, projection, pricing register |
| **Output** | 14 slides and the source line for each number |
| **Cadence** | Frozen before a meeting; changed only between meetings |
| **Measure** | Zero untraceable numbers; zero gaps silently filled |

---

## §1 — The one-line position

> **Quintt builds governance-first AI infrastructure for education — the delivery layer in which every AI interaction is logged, every consequential output is human-reviewed, and every outcome is auditable. We sell to the institution that carries the liability, not to the student who takes the course.**

**§1.1 The alternative line, for a first meeting with a generalist.**
> *"Every college in India is about to put AI in front of students, and none of them can prove what it said. From 13 May 2027 that is a legal problem. We are the layer that answers it."*

**§1.2 What the deck does not open with.** It does not open with "we are creating a new category." **That is the least-believed sentence in a pre-seed deck** — it is believed only when followed immediately by a named buyer, a named incumbent, and an artifact nobody else has. Those are slides 5, 6 and 10, in that order.

**§1.3 The company is four lanes, and the deck says so from slide 2.** Academy is the revenue engine; **Campus is the category**; Distribution is proof; Studio produces the first dataset. **An Academy-only deck is a training-company deck with an infrastructure adjective stapled to it**, and it will be priced accordingly.

| Lane | What it is | CY2027 | CY2027 funding need |
|---|---|---|---|
| **Academy** | The learning experience — individual, college, organisation | **₹100.23 Cr** | ₹4.00 Cr |
| **Campus** | **Governance infrastructure for institutions** | **nil** | **₹2.60 Cr** |
| **Distribution** | Partner channel — proof, not volume | ₹0.48 Cr | ~₹0.40 Cr |
| **Studio** | 25–35 learners at ₹1.2 L — margin and the proof cohort | ₹0.36 Cr | ~₹0.15 Cr |

**Source:** `Pre-Seed-Requirement-and-Round-Size-v1.0` §3 and the projection §2.

---

## §2 — Slide copy

### Slide 1 — Title

**Quintt** · *Quintuple Technology Private Limited*
**Governance-first AI infrastructure for education.**

**Speaker line:** "We make the AI a college deploys provable — and we're the only ones selling that."

`[GAP]` — logo and the one-line strapline are not yet ratified in `09/Brand`. Use type only until they are.

---

### Slide 2 — The problem

> **Institutions are deploying AI over student data faster than they can account for it.**
>
> An AI tutor answers a student at 11pm. An AI grades a submission. An AI recommends a placement. **In each case, nobody can tell you afterwards what model answered, what it said, or who checked it.**
>
> The institution is accountable for all of it and holds none of the evidence.

**Speaker line:** "Ask a dean what their AI told a specific student in March. There is no answer, and there is no system in the building that could produce one."

---

### Slide 3 — Why now: a date, not a trend

> **13 May 2027.** The final tranche of India's data protection rules takes effect.
>
> From that date an institution must answer three questions it does not have to answer today:

| # | Question | Answered by anyone today? |
|---|---|---|
| 1 | **Who is liable** when the AI is wrong? | No |
| 2 | **Where does the data sit**, and can it be produced on demand? | Rarely |
| 3 | **Can you audit what the AI told a specific student?** | No |

**Speaker line:** "A trend is arguable. A date is a procurement calendar. This is a date."

---

### Slide 4 — What we built

> **A delivery layer where the governance is the product, not a feature attached to it.**

| # | Component | What it does |
|---|---|---|
| 1 | **Interaction logging** | Every learner–AI interaction: model, version, timestamp, output |
| 2 | **Human review gate** | Consequential outputs are **withheld** until a named reviewer releases them |
| 3 | **Audit trail** | Immutable, exportable, tamper-evident |
| 4 | **Evidence Pack** | Audit trail plus residency, incident and method attestations signed by a director |

**§4.1 The ordering is the design.** Human review designed in can **refuse** to release an assessment. Human review added later can only **annotate** one.

**§4.2 What exists today.** Curriculum: **8 modules, 25 lessons, ~60 hours**, authored by the Founder. **Campus is a pilot with no institution in production** (`Campus-Definition-and-Boundary-v1.0` §1.1) and **the governance layer is specified and not yet built** — `[GAP]` for a build date, and this is stated rather than implied away. **A deck that implies working software it does not have is discarded in the technical meeting, and so is the company.**

---

### Slide 5 — The artifact nobody else has

> **No Indian FDE or AI-governance programme publishes verified cohort outcomes.** Scaler launched FDE in July 2026. GUVI, the IITs and the IIMs all run programmes. **Not one publishes completion, placement or salary outcomes per cohort.**

**The category is unclaimed because the evidence does not exist — not because nobody thought of the name.**

**The mechanism:** governance logging produces an audit trail → the audit trail produces a verified cohort dataset → **the dataset is the category definition.**

| Step | Who else can do it |
|---|---|
| Log every interaction | Anyone, if they build it in first |
| Publish verified outcomes | **Nobody has** |
| Define the category | Whoever publishes first |

**Speaker line:** "We're not claiming a category. We're claiming the dataset, and the dataset names the category."

---

### Slide 6 — The buyer

| | **Today — the dean** | **In intent — the institution** |
|---|---|---|
| Title | Dean, HoD, placement officer | Registrar, CIO, compliance owner |
| Buys | **Seats** at ₹17,500 | **A governed platform**, per institution |
| Question | "Will my students get placed?" | **"Who is liable when the AI is wrong?"** |
| Budget | Departmental | Institutional |
| Comp set | **Set B — edtech** | **Set A — infrastructure and GRC** |

**The conversion triggers** — a college asks "who is liable" unprompted; the rules bite in May 2027; a cohort completes with a publishable dataset. **Seat contracts are how we arrive. Platform licences are what we become.**

---

### Slide 7 — Market

`[GAP — NO SOURCED NUMBER EXISTS IN THE VAULT]`

**What is needed, and what it must not be:**
1. **Number of Indian higher-education institutions** and **students enrolled**, from AISHE or UGC — a primary source, cited on the slide.
2. **The addressable slice**: institutions running or procuring AI, not all institutions.
3. **Bottom-up, not top-down.** 46,000 learners at ₹17,500 is a number from our own plan; a TAM must come from outside it.

**Do not put a top-down TAM on this slide.** "India's education market is $X billion" is the single most ignored slide in every Indian deck, and it invites the question the company cannot yet answer — *what share do you need?*

---

### Slide 8 — Business model

> **Per seat today. Per institution tomorrow. Priced on the obligation, not the headcount.**

| Product | Price | Source |
|---|---|---|
| **Bundle — list** | ₹25,000 | Pricing register |
| **Bundle — floor (100+ seats)** | **₹17,500** | Pricing register |
| AI Governance programme | ₹10,000 | Pricing register |
| Organisation | ₹45,000 — 15-seat minimum | Pricing register |
| FDE qualification | ₹2,500 | Pricing register |
| **Campus** — per institution subscription | **₹3,00,000 / year** | Projection §3 — 56 institutions = ₹16.80 Cr |
| **Distribution** — per partner | ₹2,40,000 | Projection §2 — 20 partners = ₹0.48 Cr |
| **Studio** — per engagement | ₹1,20,000 | Projection §2 — 30 engagements = ₹0.36 Cr |

**§8.1 The platform licence is priced at or above the seat route** for an equivalent cohort — 300 learners at the 100+ tier is **₹52,50,000** under a seat MoU. **It is not a discount; the premium is the liability transfer.** (`institutional-platform-licence-v1.0` §5.2.)

**§8.2 Never say "SaaS" on this slide.** The revenue is programme fees recognised over delivery, not subscriptions. **Collections are not recognised revenue and GST is never revenue.** An investor who catches the deck conflating them stops believing the rest.

---

### Slide 9 — Four lanes, one platform

> **We are not one business with four prices. We are four businesses on one governance layer, and each one does a different job.**

| Lane | What it does | What it returns | CY2027 | CY2029 |
|---|---|---|---|---|
| **Academy** | Teaches — individual, college and organisation cohorts | **Cash inside the year** | ₹100.23 Cr | ₹141.13 Cr |
| **Campus** | **Governs** — institutional infrastructure, per institution | **The category, and the contract shape** | **nil** | ₹36.30 Cr |
| **Distribution** | Proves — 20 partners, then 180 | **Distribution's job is proof, not volume** | ₹0.48 Cr | ₹7.56 Cr |
| **Studio** | Measures — 25–35 learners at ₹1.2 L | **The first verifiable outcome dataset** | ₹0.36 Cr | ₹0.75 Cr |

**§9.1 The institutional channel is the shape of the company by 2029 — 42% of revenue rising to 72.6%.** Academy's college lane, Campus and Distribution together: ₹42.48 Cr → ₹134.86 Cr. **Seven rupees in ten arrive from an institution rather than an individual.**

**§9.2 Campus earns nothing in year one and is 24% of the raise.** That is the claim being funded, stated in money rather than adjectives. **A deck that hides this slide is asking for money to build a course business.**

`[GAP]` — no pipeline, no MoU, no Campus pilot institution. **This slide currently asserts four lanes, not four demand signals.** One signed MoU or a named pilot goes on it before a live meeting.

### Slide 10 — Competition

**Three incumbents, and they fail differently.**

| Incumbent | Sells | Why it loses |
|---|---|---|
| **Course vendors** — Scaler, GUVI, IIT/IIM programmes | FDE curriculum | They deliver outcomes and **cannot evidence them** |
| **LMS and content platforms** | Hosting, content | They govern the *content*, not the **AI's behaviour** |
| **AI tutors without governance** | Capability | They **shift liability** to the institution, silently |

**§10.1 And the peer set that is not competition — it is proof the category prices.** Portkey ($15M Series A, Feb 2026 — guardrails, observability, cost control across 1,600+ models), TrueFoundry, Atomicwork, Sprinto (~$20M ARR at ~$180M). **Legal, compliance and GRC software prices at 5.0× median revenue — the highest of any private software segment.** We are not asking for a new pricing paradigm; we are asking to be recognised inside one that already exists.

---

### Slide 11 — Traction, stated honestly

| Fact | Value |
|---|---|
| Incorporated | **17 September 2025** · CIN U62011TN2025PTC184587 |
| Commencement of business | **INC-20A filed** |
| Revenue | **Nil** |
| Signed institutional contracts | **Nil** |
| Curriculum | **8 modules, 25 lessons, ~60 hours** |
| Team | **8 people** `[GAP — no roster exists]` |

**§11.1 Why the honesty slide is a weapon.** Every pre-seed deck has this slide and most inflate it. **"Nil revenue, eight people, a curriculum and a specified governance layer" is a stronger opening than a padded one**, because the next forty minutes are then spent on the plan instead of on defence.

---

### Slide 12 — The plan

| | **CY2027** | **CY2028** | **CY2029** |
|---|---|---|---|
| **Confidence** | High — approved baselines | Medium | Low — extrapolated |
| Collections | **₹101.07 Cr** | **₹140.46 Cr** | **₹185.74 Cr** |
| Contribution | 77.8% | 72.0% | 68.0% |
| Opex | ₹11.44 Cr | ₹15.45 Cr | ₹19.50 Cr |
| **Planning EBITDA** | **58.6%** | 46.8% | 38.1% |
| Headcount, year end | 60 | 85 | 110 |

**§12.1 The margin falls on purpose.** The projection carries a **cost-of-scale line — ₹8 Cr, ₹20 Cr, ₹36 Cr — that appears in no approved baseline.** It is the difference between a plan and a forecast, and it is on the slide because an investor will otherwise find a 66% EBITDA in year one and conclude the author has never operated anything.

**§12.2 ₹0 to ₹101 Cr in twelve months is the least believable thing in this deck.** It is defensible only as 46,000 learners, 60 people and ₹11.44 Cr of opex, itemised. **Do not lead with ₹100 Cr. Lead with 46,000 and let the number arrive.**

---

### Slide 13 — The ask

> **₹11 crore. Twelve months. Four lanes.**

**The number is derived, not chosen.** Peak cash requirement by lane, from the four baselines:

| Line | Amount | Note |
|---|---|---|
| Academy — peak cash gap | **₹4.00 Cr** | Pays back inside the year |
| **Campus** — cost, revenue nil | **₹2.60 Cr** | **The category, funded first** |
| MindFleet — 2 engineers | **₹1.50 Cr** | The platform all four run on |
| Distribution | ~₹0.40 Cr | Near self-funding |
| Studio | ~₹0.15 Cr | Break-even by design |
| Compliance — CA, CS, insurance, DPDP | ₹0.40 Cr | Diligence, not operations |
| Buffer | ₹1.08 Cr | Three weeks. That is all it is |
| Governance layer build | **₹0.87 Cr** | **The residual — the test** |
| **Round** | **₹11.00 Cr** | |

**§13.1 The sentence that must not be said.** The projection says the business does not need equity to operate after Q1 2027. So the ask is **not runway**:

> **"We are raising a seed round on pre-revenue evidence, because the requirement is a seed-sized number and shrinking it to fit a label would under-fund the plan by a third."**

**§13.2 It is called a seed round, not a pre-seed one, and the deck says so.** The 2026 median Indian seed was ₹8.0 Cr across 890 deals. **₹11 Cr is above that.** Asking for above-median seed money while calling it pre-seed is a mismatch an analyst spots before the partner does.

**§13.3 And the size is small for the plan it funds** — 11% of one year's collections. **That is the strongest fact in the pitch, or the least credible, depending entirely on whether the first cohort lands.**

**§13.4 Dilution, stated before it is asked:**

| Pre-money | Investor stake | Read |
|---|---|---|
| ₹15 Cr | 42.3% | Not viable — loses ordinary control |
| ₹25 Cr | 30.6% | Heavy but survivable |
| **₹40 Cr** | **21.6%** | **Coherent if the plan is believed** |
| ₹60 Cr | 15.5% | Needs a signed MoU first |

**Source:** `Pre-Seed-Requirement-and-Round-Size-v1.0`.

### Slide 14 — Team

`[GAP — NO ROSTER EXISTS IN THE VAULT]`

**What goes here, and why it has to be specific:** name, role, what each person did before, and **who is accountable for the governance claim**. **The Founder is the only one who can authorise the curriculum** — that is a constraint, and on a team slide it reads as conviction rather than bottleneck.

**What must not go here:** advisers with no agreement, logos of companies nobody worked at, or an "AI Chief Architect" who is a model.

---

## §3 — The five numbers an investor will check in the room

| # | Number | Slide | Where it must reconcile |
|---|---|---|---|
| 1 | **₹101.07 Cr** CY2027 collections | 12 | Projection §1 and the three baselines |
| 2 | **46,000 learners** | 9, 12 | Baseline arithmetic — learners × seat price |
| 3 | **₹17,500** floor | 8 | Pricing register, 100+ tier |
| 4 | **58.6%** planning EBITDA | 12 | Projection §1, **including** the cost-of-scale line |
| 5 | **₹52,50,000** — 300 learners at the 100+ tier | 8 | Arithmetic from the register |

**§3.1 If any of these five moves, the deck is reissued the same day.** A deck that lags the model by one revision is how a founder ends up defending a number they no longer believe.

---

## §4 — What this deck must never say

| Never | Why |
|---|---|
| "We are creating a new category" | Unbelievable without the buyer, the incumbent and the artifact — all three are on other slides |
| "The edtech market is X billion" | Top-down TAM invites the one question the company cannot answer |
| "We're like Scaler, but…" | **Compares into the floor and stays there** |
| "Placement guaranteed / assisted" | A warranty the company cannot price, and the licence refuses to give it |
| "Powered by AI" as a differentiator | Every competitor says it; the differentiator is **the record**, not the model |
| "Revenue" for anything not yet earned | **Collections ≠ recognised revenue. GST is never revenue.** |
| Any customer name | **There are no customers.** MYLK Factory ceased to be a client — see `D-2026-10-06` |

---

## §5 — The second-meeting pack

**What to have ready when they ask — because they will, and "I'll send it" ends momentum.**

| # | Item | State |
|---|---|---|
| 1 | Three-year projection | **Exists** |
| 2 | Cap table with 1,000 issued of 10,000 | **Exists** — register of members **not opened** `[BLOCKER]` |
| 3 | Comparable set, two labelled sets | **Exists** |
| 4 | Platform licence draft | **Exists** |
| 5 | DPA with the publication clause | **Exists** |
| 6 | Curriculum overview, 8 modules | **Exists** |
| 7 | **Financial statements** | **None. No closed month.** `[BLOCKER]` |
| 8 | **Signed contracts** | **None.** |
| 9 | **Register of members and share certificates** | **Never created.** `[BLOCKER]` |

**§5.1 Items 7 to 9 are the CA and CS engagement.** They cannot be written by the Founder, by a persona, or by this vault. **They are the difference between a meeting and a diligence file**, and they should start now because they take weeks, not because a term sheet demands them.

---

## Open items

| # | Item | Urgency |
|---|---|---|
| 1 | **Source the market-size numbers** — AISHE/UGC primary sources, bottom-up | **Blocking slide 7** |
| 2 | **Write the team roster** — 8 people, roles, prior work | **Blocking slide 14** |
| ~~3~~ | ~~Decide the ask~~ — **₹11 Cr derived, 4 January 2027** | Closed |
| 3a | **Cost the governance-layer build** — ₹0.87 Cr is a residual, not an estimate | **Blocking** |
| 3b | **Founder draw** — absent from every baseline | **Blocking** |
| 4 | Build the governance layer or state the build date | Blocking slide 4's credibility |
| 5 | Obtain one signed MoU or a named pipeline | Slide 9 is currently an assertion |
| 6 | Commence the CA and CS engagement | Structural — items 7–9 of §5 |
| 7 | Have 05/Brand ratify the wordmark, or run type-only | Cosmetic |

## Change log

| Version | Date | Change |
|---|---|---|
| v0.1 | 2027-01-04 | Created. 14 slides of copy with a source line per figure, four marked gaps, five checkable numbers, the never-say list, and the second-meeting pack. Ask slide built to hold any of three routes because the decision is open. |
| v0.1 (rev. 2) | 2027-01-04 | **Founder's correction: the deck was Academy-only.** Restructured to four lanes — Academy, Campus, Distribution, Studio — with Campus carrying the category and funding need. Slide 9 rebuilt; slide 13 replaced the three-route menu with the **derived ₹11 Cr** and its dilution table; the round is now called **seed, not pre-seed**. No version bump: same slide count, corrected premise. |
