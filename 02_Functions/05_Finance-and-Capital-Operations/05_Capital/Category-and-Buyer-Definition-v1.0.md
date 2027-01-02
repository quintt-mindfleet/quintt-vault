---
title: "Category and Buyer Definition v1.0"
type: strategy-document
status: draft
version: v1.0
last_updated: 2027-01-04
review_cycle: 90d
review_owner: cfopod
last_reviewed: 2027-01-04
review_triggers: [first-institutional-contract, category-evidence, round-close]
owner: Anand Ganesan (Founder & MD)
function: 05_Finance-and-Capital-Operations
classification: Closed IP
access: founder-only
persona_routing: [cfopod, masterpod]
related:
  - "[[Comparable-Transactions-v1.1]]"
  - "[[Cap-Table-and-Capital-Plan-v3.0]]"
  - "[[Three-Year-Projection-CY2027-29-v1.0]]"
cadence: "reviewed quarterly"
measure: "every claim here names the evidence that would prove or break it"
vault_path: "Quintuple-KB/02_Functions/05_Finance-and-Capital-Operations/05_Capital/Category-and-Buyer-Definition-v1.0.md"
tags: [strategy, category, positioning, governance, buyer]
---

# Category and Buyer Definition v1.0

**A category claim is worth what its evidence is worth.** Every founder at this stage says they are creating a category; almost none can name the buyer, the incumbent being displaced, or the artifact that would prove the claim.

**This document names all three, and names what would prove it wrong.**

## Operating Card

| | |
|---|---|
| **Owner** | cfopod |
| **Trigger** | Every positioning decision; every enterprise conversation |
| **Inputs** | Buyer identity, contract shape, evidence produced per cohort |
| **Output** | A category claim with a named buyer, a named incumbent and a falsifiable test |
| **Cadence** | Quarterly |
| **Measure** | Every claim names the evidence that would prove or break it |

---

## §1 — The claim

> **Quintt builds governance-first AI infrastructure for education: an AI delivery layer in which every learner interaction is logged, every consequential output is human-reviewed, and every outcome is auditable — sold to institutions that carry the liability for the AI they deploy.**

**§1.1 What "governance-first" is not.** It is not a compliance module bolted onto an AI tutor. It is not a policy document. It is not a dashboard. **It is the ordering: the instrument that records what the AI did, before the AI is allowed to do anything that matters.**

**§1.2 Why that ordering is a product decision, not a slogan.** A governance layer built afterwards can only describe what the system does; it cannot constrain it. **Human review that is designed in can refuse to release an assessment. Human review added later can only annotate one.**

## §2 — The buyer

**There are two possible buyers. The founder ruled on 4 January 2027: *Buyer A now, Buyer B in intent* — sell seats to the dean today, and build toward the institution that signs a platform licence. The category claim is not deferred; the contract shape is.**

| | **Buyer A — the dean** | **Buyer B — the accountable institution** |
|---|---|---|
| Title | Dean, HoD, placement officer | Registrar, CIO, compliance owner, academic council |
| Buying | **Seats** at ₹17,500 | **A governed platform**, priced per institution |
| Question they ask | "Will my students get placed?" | **"Who is liable when the AI is wrong, and can we prove what it said?"** |
| Budget | Departmental, discretionary | Institutional, non-discretionary |
| Cycle | Admissions calendar | Procurement and legal |
| Renewal | Price-sensitive | Switching cost |
| Comp set | **Set B — edtech** | **Set A — infrastructure and GRC** |

**§2.1 The plan today describes Buyer A.** 46,000 learners, ₹17,500 a seat, college bundles, admissions-calendar selling. **That is not a criticism — it is the only route to first revenue, and first revenue is what buys the right to be Buyer B's supplier.**

**§2.2 But the category claim requires Buyer B, and Buyer B requires a different contract.** A seat bundle with a governance feature is a training product. **A platform licence with an audit obligation attached is infrastructure.** Same code, different legal instrument, different multiple.

**§2.3 What converts A into B, and the date it has to happen.** The conversion is not a marketing decision made later; it is a sequence with a trigger.

| Trigger | What it means | Consequence |
|---|---|---|
| **A college asks "who is liable"** unprompted, in a sales conversation | The liability question has arrived at the buyer before the statute forces it | Move that conversation to the registrar, not the dean |
| **The DPDP rules bite on 13 May 2027** | Every institution in the pipeline now has a compliance deadline | The platform licence is no longer a premium — it is the answer to a dated obligation |
| **A cohort completes with a publishable dataset** | The evidence exists to justify a platform price | Quote per institution, not per seat, on the next renewal |

**§2.4 The honest downside of A-today.** Every month spent selling seats deepens the Set B identity: the deck, the price list, the case studies and the sales motion all point at the dean. **A company that sells seats for three years does not convert to infrastructure at the first platform enquiry — it converts only if the platform contract was written before the pipeline was built.** That is why §2A exists.

## §2A — Hosted, not deployed: what "infrastructure" commits Quintt to

**The founder ruled on 4 January 2027: Quintt runs the platform; the institution's data sits in Quintt's tenancy under governance controls.** It is a hosted service, not on-premise or air-gapped deployment.

**§2A.1 Say plainly what that is and is not.** It is **not** deployment control — Quintt does not install inside the college, does not run on the college's hardware, and cannot promise that data never leaves its own environment. **Infrastructure here is defined by what the platform guarantees, not by where the servers sit:** every interaction logged, every consequential output reviewed before release, every record exportable and tamper-evident. **A sceptical investor will ask why a hosted SaaS product calls itself infrastructure. The answer is that infrastructure is the layer other systems are obliged to trust — and a platform whose audit trail a registrar relies on to answer a statutory question is exactly that.** Building on-premise capability is not required to make the claim, and promising it would be the wrong promise to break.

**§2A.2 The consequence that matters most: Quintt becomes a Data Processor, and a processor cannot publish its own dataset.**

| Role | When | Under DPDP |
|---|---|---|
| **Data Fiduciary** | Direct-to-student seat sales today — Quintt decides purpose and means | Quintt carries the compliance obligation |
| **Data Processor** | Platform licence to an institution — the college decides, Quintt executes | The college is Fiduciary (s.8(2)); Quintt processes only on its instructions under a valid contract (s.8(3)) and is liable for breaching those instructions |

**So the company will hold both roles at once, and §5's mechanism runs straight into a legal wall:** a processor may not repurpose the fiduciary's data for its own purposes — **and "publishing the category-defining dataset" is a purpose.** Left unaddressed, the thing that names the category is the thing the company is not permitted to do.

**§2A.3 The fix is contractual, and it belongs in the platform licence.** The licence must contain an **outcome-publication clause**: the institution authorises the publication of de-identified, aggregate cohort outcomes as a condition of the platform. Three effects, all of them good:

| Effect | Why it matters |
|---|---|
| **It makes the dataset lawful** | Quintt publishes under a named fiduciary's authority, not on its own account |
| **It makes the dataset verifiable** | The institution that teaches the cohort stands behind the numbers — the exact thing no Indian provider can currently offer |
| **It makes the claim a contract term** | Competitors cannot copy the dataset without persuading institutions to sign the same clause |

**§2A.4 What the platform licence therefore has to contain, before the first institution signs.**

1. **Outcome-publication clause** — de-identified aggregate outcomes, publication timing, review of the draft by the institution.
2. **Data-processing terms** — purpose limitation, sub-processor list and prior notice of change, security safeguards, breach notification to the institution and the Data Protection Board, deletion or return on termination.
3. **Export and exit** — the institution's audit trail is exportable in a usable format, and remains theirs on exit. **A governance platform the customer cannot leave is not trusted, it is hostage-taking.**
4. **The children question answered** — DPDP's children's provisions require verifiable parental consent and bar behavioural monitoring. **If any learner is under 18 the platform must not admit them without that consent being recorded**, and the published dataset must contain no student-level records at all.

**§2A.5 The sub-processor register starts today, and it is short.** Hosting and database (Supabase — **currently off; the Founder must enable it before any use**), payments (Razorpay), and whatever the model inference runs on. **Each one is a disclosure obligation to every institution on the platform**, and an institution's legal team will ask for the list in the first procurement meeting.

## §3 — The deadline that creates the buyer

**India's data protection law becomes enforceable on 13 May 2027.**

From that date, every institution running an AI system over student data faces three questions it did not have to answer in 2026:

| # | Question | Who currently answers it |
|---|---|---|
| 1 | **Who is liable** when the model produces a wrong assessment or a harmful answer? | Nobody, in most deployments |
| 2 | **Where does the data sit**, and can it be produced on demand? | Vendor's cloud, unstated |
| 3 | **Can anyone audit** what the AI told a specific student in March? | No |

**§3.1 Almost nobody selling AI into Indian colleges can answer those three.** The vendors sell capability; the institution carries the liability. **That gap is the product.**

**§3.2 And it is a dated gap.** A claim that the market will need this is speculative; **a statutory obligation with a date is a procurement calendar.** That is why the deadline belongs in the pitch, next to the product, not as a risk-factor footnote.

## §4 — What is being displaced

**A category claim requires an incumbent.** Three, and they fail differently:

| Incumbent | What they sell | Why governance-first displaces them |
|---|---|---|
| **Course vendors** — Scaler, GUVI, the IIT and IIM programmes | FDE curriculum | They deliver outcomes and **cannot evidence them**. No published cohort data exists from any Indian provider |
| **LMS and content platforms** | Hosting and content | They govern the *content*, not the **AI's behaviour** |
| **AI tutors without governance** | Capability | They shift liability to the institution, silently |

**§4.1 The displacement is not "we teach better."** It is *"we are the only one who can tell you what your AI did, and show you."* **That is a defensible position because it is an artifact, not an adjective.**

## §5 — The mechanism: governance manufactures the evidence

**This is the part that makes the claim more than a rebrand.**

- To sell on governance, every AI interaction must be logged.
- Every consequential output must be human-reviewed and the review recorded.
- Every outcome — completion, assessment, placement — must be attributable to a named learner and a named delivery.

**That logging layer is the FDE outcome dataset.** Not a by-product assembled later for a marketing page — **the operating record of the product.**

| Step | What it produces |
|---|---|
| Governance layer | Audit trail, review record, data residency |
| Audit trail at cohort scale | **Verified completion and placement data** |
| Published dataset | **The category definition** |

**§5.1 No Indian provider publishes verified FDE cohort outcomes.** The category is unclaimed **because the evidence does not exist** — not because the name was taken.

**§5.2 So the strategy is one move, not two.** Build the governance layer to sell to institutions; the layer produces the proof; the proof names the category. **Governance-first is the instrument, and the category is what the instrument earns.**

**§5.3 Which is why the dataset cannot be a side-project.** Under §2A it is only lawful as an authorised publication, so **the clause that permits it must be negotiated into the first platform contract — before there is any data to publish.** A company that builds the logging layer and then discovers it may not publish has built the instrument and forfeited the proof.

## §6 — What would prove the claim

**A claim that cannot fail is not a strategy.** Five tests:

| # | Test | By when | If it fails |
|---|---|---|---|
| 1 | **One institution signs a platform contract**, not a seat bundle | CY2027 | The company is a training provider with good intentions |
| 2 | **The governance evidence pack is accepted in procurement** — audit trail, residency, review record | First contract | Governance is a feature, not a product |
| 3 | **A cohort completes with a verifiable outcome dataset** published | **Q1 CY2027 — committed by the founder** | The category stays unclaimed and someone else takes it |
| 4 | **Renewal at a higher value per institution** than the original contract | First renewal | The recurring-revenue story is theory |
| 5 | **An incumbent responds** — copies governance or claims it | Within 18 months of publication | Either the claim was not valuable, or it was not visible |

**§6.2 Test 3 is dated Q1 CY2027, and the date creates two obligations that are cheaper to meet now than later.**

| Obligation | Why | Cost if skipped |
|---|---|---|
| **Pre-register the method before the cohort finishes** | Publish what will be measured, and how, while the outcome is still unknown | A dataset published after the fact is dismissed as cherry-picked, and it is unanswerable — the numbers were chosen once the results were in |
| **Publish aggregates only — no student-level records, ever** | DPDP children's provisions, and basic decency about learner data | A single identifiable record in a published file ends the claim and starts an inquiry |

**§6.2.1 And one cohort is a small sample.** Q1 CY2027 will produce one cohort, not a statistical population. **Publish it as a measured cohort with its method and its limits stated, not as a performance claim.** A small honest dataset is the asset; an overstated one is the liability.

**§6.1 Test 1 is the whole thing.** Everything else follows from one contract of the right shape. **A hundred seat bundles do not produce it; one platform licence does.**

## §7 — What this changes in the vault

| Document | Change |
|---|---|
| `Comparable-Transactions-v1.1` | Two sets — A as the case, B as the floor — with the rule that neither is shown unlabelled |
| `Three-Year-Projection` | **Unchanged.** The projection is revenue, not positioning, and it stays honest |
| `Academy-Baseline-CY2027` | **Unchanged.** The seat model is how first revenue arrives |
| `Cap-Table-and-Capital-Plan` | Unchanged |
| **The pitch** | Set A on top, Set B as the floor, §3 as the reason the buyer exists |

**§7.1 The projection does not move, and that is deliberate.** A category claim that requires the financial plan to be restated is a fantasy. **This one requires only that the contract shape change as the company earns the right to change it.**

## §8 — The risks, stated as plainly as the case

| Risk | Why it is real | Mitigation |
|---|---|---|
| **"New category" is what every deck says** | It is believed only when paired with an artifact nobody else has | §6 test 2 — the evidence pack, accepted in procurement |
| **Vertical AI funding fell 87% in 2026** | The money is in compute and models, not vertical applications | Position as infrastructure with a vertical wedge; never as a vertical AI app |
| **The buyer may not exist yet** | Institutions may keep buying seats and accepting the liability | §6 test 1 — find out with one conversation, not a strategy |
| **Governance is expensive to build and slow to sell** | Procurement cycles punish small companies | Sell the seat contract now; attach governance to the renewal |
| **Quintt is a processor and cannot publish its own dataset** | Under DPDP a processor may not repurpose the fiduciary's data. §5's whole mechanism depends on doing exactly that | §2A.3 — the outcome-publication clause, negotiated into the first platform licence |
| **A large vendor copies it** | Google and Microsoft already sell governance tooling | Their tooling is horizontal; the education-specific audit trail is not |

**§8.1 The risk I would weigh heaviest is the third.** The entire claim rests on a buyer who currently signs seat contracts. **If no institution will sign a platform contract in CY2027, the claim is premature — and it is better to learn that from one procurement conversation in Q1 than from a deck in Q4.**

## §9 — What the company says, in one paragraph

> *Every college in India is about to deploy AI over student data, and none of them can prove what it did. On 13 May 2027 that becomes a legal problem. We build the delivery layer that makes every AI interaction auditable and every outcome evidenced — sold to the institution that carries the liability, not to the student who takes the course. The same instrumentation that protects the institution produces the outcome data nobody in Indian skilling has ever published. The governance layer is the product; the category is what it earns.*

**§9.1 Read it against the P&L.** Nothing in that paragraph contradicts ₹100 Cr of collections from 46,000 learners. **The seats are how the company arrives; the platform is what it becomes.** A pitch that cannot hold both is a pitch that will be picked apart in the second meeting.

---

## Open items

| # | Item | Urgency |
|---|---|---|
| ~~1~~ | ~~Decide: seat bundle or platform licence?~~ — **resolved 4 January 2027: seat bundles today, platform licence in intent** | Closed |
| ~~4~~ | ~~Set the publication date for the first cohort dataset~~ — **resolved: Q1 CY2027** | Closed |
| 2 | **Draft the outcome-publication clause** — the permission without which §5 cannot happen | **Blocking** |
| ~~3~~ | ~~Draft the platform licence shape~~ — **drafted: `institutional-platform-licence-v1.0`**, per-institution pricing, audit obligation, Evidence Pack in Schedule B | Closed |
| 4 | **Draft the data-processing terms and open the sub-processor register** — hosting, payments, inference | High |
| 5 | Begin the DPDP notice and consent set — Quintt is a Fiduciary direct-to-student *and* a Processor for institutions | High |
| 6 | Define the governance evidence pack — what it contains and who accepts it | High |
| 7 | Test the buyer hypothesis in five procurement conversations — ask the liability question first | High |
| 8 | Pre-register the Q1 CY2027 measurement method before the cohort completes | **Time-bound** |
| 9 | **Insurance** — technology E&O / cyber covering the governance-failure cap. No insurer will quote meaningfully pre-revenue, so §7.5 of the licence is an open gap until the second contract | **Structural** |
| 10 | **Confirm the registered office against MCA master data** — three vault documents disagree | High |

## Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2027-01-04 | Created. Category claim, two buyers, the DPDP deadline, three incumbents, the governance-produces-evidence mechanism, five falsifiable tests, five risks. |
| v1.0 (rev. 2) | 2027-01-04 | **Three founder rulings recorded, same day:** §2 Buyer A now / Buyer B in intent, with conversion triggers · §2A hosted, not deployed — and the processor restriction it creates · §6 test 3 dated Q1 CY2027, with pre-registration and aggregate-only publication. No version bump: the claim is unchanged, three blanks were filled. |
