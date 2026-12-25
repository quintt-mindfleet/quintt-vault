---
title: "Enablement Kit"
type: operating-pack
status: living
version: v1.0
last_updated: 2026-12-24
review_cycle: 180d
review_owner: cmopod
last_reviewed: 2026-12-24
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-24
review_triggers: [price-change, product-release]
owner: Anand Ganesan (Founder & MD)
function: 06_Business-Sales-and-GTM
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - salespod
  - cmopod
  - ethicspod
related:
  - "[[institutional-playbook-v1.0]]"
  - "[[brand-and-marketing-strategy-v1.0]]"
  - "[[crm-and-deal-desk-discipline-v1.0]]"
  - "[[college-outreach-copy-v1.0]]"
cadence: "assets reviewed monthly; five-day onboarding per new operator"
measure: "days from start to first qualified meeting; asset staleness"
vault_path: "Quintuple-KB/02_Functions/06_Business-Sales-and-GTM/04_Sales/enablement-kit-v1.0.md"
tags: [sales, enablement, onboarding, salespod, operating-doc]
---

# Enablement Kit

**The test of this kit is a single sentence.** A person who has never spoken to a college in Chennai sits down on Monday morning, opens this folder, and by Friday has a qualified meeting booked without inventing a word, a price, or a claim.

Everything below serves that sentence. An asset that does not shorten that path is not in the kit.

> **Operating Card.** **Owner:** cmopod for assets, salespod for their use. **Trigger:** a new operator, a new asset, a claim that needs checking, a revision of price or product. **Inputs:** message house, pricing register, playbook, proof library. **Output:** an operator who can run a conversation unsupervised in five days. **Cadence:** monthly asset review; five-day onboarding per person. **Measure:** days to first qualified meeting; number of stale assets.

---

## §1 — The asset register

Nine assets. Each has one owner and a staleness date, because an enablement kit fails quietly: the deck survives the price change, the operator quotes the old number, and nobody notices until a buyer does.

| Asset | Status | Where it lives | Owner | Re-checked by |
|---|---|---|---|---|
| College one-pager | **MISSING** | — | cmopod | Every price change |
| Organisation one-pager | **MISSING** | — | cmopod | Every price change |
| B2C enrolment flow and payment link | **MISSING** | — | Founder (T3) | Every price change |
| Proposal and quote template | Exists | [[proposal-and-quote-template-v1.0]] | Founder (T3 fields) | Quarterly |
| MoU / contract outline | **MISSING** | — | legalpod | Quarterly, or on any DPDP development |
| Six-slide story deck | **MISSING** | — | cmopod | Monthly |
| The thirty-second demonstration | Exists | §3 of this document | Founder | On any product change |
| Claim ceiling card | Exists | §4 of this document | ethicspod | Monthly |
| Objection library | Exists | [[institutional-playbook-v1.0]] §6 and §6 below | salespod | Weekly, on a new objection |
| FQP recruitment pack | Exists | [[fqp-recruitment-copy-v1.0]] | cmopod | Monthly |

**Four assets do not exist, and three of them block Stage 0.** The college and organisation one-pagers, the MoU outline, and the B2C enrolment flow are listed here because an operator needs to know what they are waiting for; they are not listed as though they were available. The archived College MoU template dated 13 November 2026 is **not** a substitute — it is superseded and must not be sent. The enrolment flow is the Stage 0 exit instrument: a learner must be able to pay and be invoiced.

**Staleness rule.** An asset past its re-check date is marked `stale` at the top and is not used in a live conversation. A stale one-pager with last quarter's price is worse than no one-pager, because it is quotable.

---

## §2 — The five-day start

Not a reading list. A sequence with a deliverable at the end of each day, because reading the vault is not the job.

**Day 5 belongs to the incharge.** Reportees stop at Day 4: they work accounts and the register, and the account-opening and pipeline targets are the incharge's to set. A reportee who skips to Day 5 without a target list is being asked to improvise, which is the incharge's failure, not theirs.

| Day | Read | Then do | Deliverable |
|---|---|---|---|
| **1** | [[START-HERE]] §2–§5 · [[business-sales-and-gtm-blueprint-v2.0]] §2, §2a, §3, §5 | Write, in your own words, what we sell and to whom, in four sentences | Four sentences, checked against §2a by the Founder |
| **2** | [[pricing-and-packaging-register-v1.0]] · [[proposal-and-quote-template-v1.0]] | Price three fictional deals: 40 college seats, 120 college seats, a 20-seat organisation pilot | Three quotes, all matching the register to the rupee |
| **3** | [[institutional-playbook-v1.0]] · [[pipeline-and-forecast-standard-v1.0]] | Score five real Chennai institutions against the qualification scorecard | Five scored accounts, three above the line |
| **4** | [[crm-and-deal-desk-discipline-v1.0]] §4–§5 · §3 and §4 of this document | Sit in on one live call. Log it the same day, in the buyer's words | One activity record the Founder cannot improve |
| **5** | [[college-outreach-copy-v1.0]] | Enter ten accounts, send five touches, book one conversation | One meeting in the calendar |

**The Day 4 test is the real one.** If the activity record reads like a diary of our activity, the person has not yet understood that the register is about the buyer. Fix that before they touch a real account, because an operator who writes about themselves will also present about themselves.

---

## §3 — The thirty-second demonstration

This is the most valuable asset in the function, and the only one that replaces a claim with an observation. It comes directly from [[01-governance-first-ai-infrastructure]].

**Setup, spoken:** *"This is one institution's account. I'm going to ask it for records that belong to another institution. Watch what the database does."*

**Action:** issue the query exactly as written in the demo runbook, on a screen the buyer can see. Do not narrate over it.

**What happens:** the query fails. Not a filtered result, not a permission warning layered on the response — a refusal, returned by the storage engine.

**The line, delivered after a beat of silence:** *"Every other control you've seen this week would have logged that. This one couldn't do it."*

**Four rules.**

1. **Never improvise a live demonstration.** No environment, no demo: use the recording and say so plainly. An improvised demonstration that half-works converts a technical buyer into a sceptic in one minute.
2. **Never describe the result before it appears.** The silence is the argument.
3. **Never claim it is unique.** Credo AI, OneTrust, IBM and ServiceNow are in this market; the claim is not that nobody else exists, it is that they attest and this enforces.
4. **Do not run it for a buyer who has not described their own data problem.** A demonstration in front of an uninterested room teaches the buyer that we demo on request, which is how we end up demoing for a living.

---

## §4 — The claim ceiling card

Print this. Keep it next to the phone. Every line is drawn from the brand strategy's proof ceiling, and the right-hand column is not negotiable.

| May say | Must not say |
|---|---|
| "Governance first means the limit is enforced by the infrastructure." | "To our knowledge no one else does this." |
| "We are building for Indian institutions, starting in Chennai." | "India's first", "market leader", "world-class" |
| "We have run cohorts with N students" — only if N is evidenced | Any completion or placement statistic without a dated artefact |
| "A pilot is under way with [institution]" — with written permission | Any customer name without ethicspod clearance |
| "We work with colleges and organisations." | Any reference to a school curriculum platform |
| "Our FDE programme is designed for institutional delivery." | Any promise of placement, salary, or hiring outcome |
| "Curriculum onboarding is done with you by our team." | Any suggestion that the platform ingests curriculum automatically |
| "The DPDP obligations become enforceable on 13 May 2027." | Any claim that we make an institution DPDP-compliant |
| "Compare us with a bootcamp on hours and price." | Any competitive comparison naming a vendor we cannot evidence |

**The one-line test before any claim leaves the building:** *What dated artefact would I show if the buyer asked "prove it"?* If the answer is a document that does not exist, the sentence does not exist either.

---

## §5 — The six-slide deck

The playbook's fourth anti-pattern is a deck longer than six slides. Six, in this order, and the buyer's situation appears before our product.

1. **What we heard** — their words, three bullets, from the meeting that has already happened.
2. **The obligation** — the date and the requirement, in their sector's language.
3. **Where a limit can live** — prompt, application, data. The argument, not the product.
4. **The demonstration** — one screenshot of a refusal, with the caption from §3.
5. **What a cohort looks like** — seats, hours, modules, faculty basis, dates.
6. **The number and the next step** — one price, ladder applied, and one date.

**What is banned from the deck:** a logo wall (we have none), an awards slide, a leadership-biography slide, a "vision" slide, and any architecture diagram with more than five boxes. Each of these occupies a slide that should be answering a question the buyer actually asked.

---

## §6 — Objection handling, beyond the playbook

[[institutional-playbook-v1.0]] §6 holds the library for both lanes. Three rules govern how it grows, and four objections that the playbook does not yet answer are recorded here.

**The rules.** An objection is added the week it is first heard, in the buyer's words. An objection with no honest answer is recorded as unanswered, and stays that way until it has one — an invented answer is how a sales function teaches itself to lie. The library is reviewed in the Monday revenue review when it grew.

| Objection | The honest response |
|---|---|
| *"We already have a policy and an audit log."* | "Then you have the first two layers, and you should keep them. The question is what happens when an application has a bug: does the policy stop it, or does the log record it afterwards?" |
| *"Our AI vendor handles governance."* | "Ask them where the limit is enforced. If the answer is a model instruction or a dashboard, you have attestation. That is fine — it is just a different thing, and you should know which one you have bought." |
| *"Let's wait for the DPDP rules to be finalised."* | "The enforcement date is 13 May 2027. Waiting is a reasonable strategy if your systems are already built so that data cannot cross contexts. If they are not, waiting decides the architecture by default." |
| *"Can you give us a free pilot?"* | "No. A pilot at list price is the only evidence either of us can trust. What I can do is scope it to five seats so the number is small enough to be a decision rather than a project." |

**The three questions we answer with "we do not know."** Cross-institution benchmarking economics; the exact shape of the DPDP rules as they are notified; and how our price compares at volumes above 500 seats. Naming ignorance in three places makes the other forty answers credible.

---

## §7 — What the kit deliberately excludes

No ROI calculator, because there are no outcomes yet to put in it, and a calculator built on assumptions is a claim wearing a spreadsheet.

No case studies, until an institution signs a reference letter saying we may.

No government discovery script, until the government lane has a discovery conversation worth documenting.

No competitor battlecards. The brand strategy's position is that we do not compete with attestation platforms on their terms; a battlecard invites exactly that competition.

No discount guidance beyond the register, because the register already contains the only permitted answer.

---

## §8 — Agent specification

**Authority tier:** T1 for drafting and checking, T2 for asset assembly, T3 never for claims.

| Element | Definition |
|---|---|
| **Trigger** | New operator · price or product change · a new objection · a claim check · monthly asset review |
| **Inputs** | Message house, pricing register, playbook, proof library, claim register, this kit |
| **Output** | Stale-marked asset list · drafted one-pager or deck section · objection library entry · claim-ceiling check on any drafted sentence · five-day onboarding checklist |
| **Refusal conditions** | Will not draft a claim with no dated artefact behind it · will not name a customer or a pilot without ethicspod clearance · will not produce a deck longer than six slides · will not write a placement or salary promise · will not reference a school curriculum product · will not produce an ROI figure |
| **Escalation** | Any request for a comparative claim · any buyer-supplied statistic we are asked to repeat · any asset revision that changes a price or a scope · any onboarding where Day 4 fails twice |

---

## §9 — Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-24 | Created. Nine-asset register with staleness dates, five-day onboarding with daily deliverables, the thirty-second demonstration with four rules, claim ceiling card, six-slide deck spec, four new objection answers, deliberate exclusions, agent specification. |

---

**Ratified 24 December 2026** by Anand Ganesan, Founder and MD, on review. Amendments follow the review cycle and the merge gate.
