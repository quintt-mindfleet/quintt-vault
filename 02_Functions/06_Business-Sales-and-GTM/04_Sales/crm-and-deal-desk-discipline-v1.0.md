---
title: "CRM and Deal Desk Discipline"
type: standard
status: living
version: v1.0
last_updated: 2026-12-24
review_cycle: 180d
review_owner: salespod
last_reviewed: 2026-12-24
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-24
review_triggers: [tool-decision, dpdp-rules]
owner: Anand Ganesan (Founder & MD)
function: 06_Business-Sales-and-GTM
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - salespod
  - cfopod
  - legalpod
related:
  - "[[pipeline-and-forecast-standard-v1.0]]"
  - "[[pricing-and-packaging-register-v1.0]]"
  - "[[proposal-and-quote-template-v1.0]]"
  - "[[institutional-playbook-v1.0]]"
cadence: "continuous write, Friday hygiene 20 minutes"
measure: "records with a dated next action; quotes issued outside the register"
vault_path: "Quintuple-KB/02_Functions/06_Business-Sales-and-GTM/04_Sales/crm-and-deal-desk-discipline-v1.0.md"
tags: [sales, crm, deal-desk, salespod, operating-doc]
---

# CRM and Deal Desk Discipline

**This document decides two things.** What we record about a deal, and who is allowed to change the number. Everything else about the CRM — the tool, the fields, the views — follows from those two answers.

> **Operating Card.** **Owner:** salespod (agent) for the record; Founder for the number. **Trigger:** every activity, every quote, every signature. **Inputs:** stage evidence, pricing register, proposal template. **Output:** a register that survives a handover and a quote that cannot be argued with. **Cadence:** written the day it happens; audited Friday. **Measure:** share of records with a dated next action; count of quotes issued outside the register, which should be zero.

---

## §1 — Why a twenty-four-hour rule exists

The register has one vulnerability that no tool fixes: it is written by whoever was in the conversation, after the conversation, from memory. Everything valuable about a deal — the actual objection, the position of the curriculum owner, the sentence that made the buyer lean forward — decays within a day.

**Rule: an activity is logged the day it happens, in the buyer's words wherever possible, or it is treated as not having happened.**

This is not administrative tidiness. A register written from memory is a register of impressions, and the pipeline standard's entire structure of staged evidence collapses if the evidence is reconstructed.

The second purpose is handover. Accountability sits with one incharge, and the work is done by a team of two or three, which means the register is read by people who were not in the room. When a second person, an agent, or a delivery pod picks up an account, the register is the only continuity that exists. A record that only makes sense to its author is a record that has already been lost.

---

## §2 — The six objects

Model the business, not the software's default template. Six objects, each with a job.

| Object | What it is | The fields that matter |
|---|---|---|
| **Account** | An institution, a company, a department, or one individual buyer | Name · city · lane · segment · source · owner · status |
| **Person** | A human at that account | Name · role · why they matter (buyer / champion / curriculum / engineering / blocker) · how we reached them |
| **Deal** | One commercial opportunity | Seats · list price · discount · instrument type · stage · next action + date · forecast class |
| **Stage event** | The record of an advance | From → to · date · evidence link · who advanced it |
| **Activity** | Anything that happened | Date · type · summary in their words · attendees · what they asked for |
| **Instrument** | The paper | Type (MoU / PO / contract / engagement letter) · value · GST treatment · payment schedule · signed date · countersignatory |

**Stage events are append-only.** A deal's history is never edited to look tidier. If a record was advanced in error, it is reversed by a new event with a reason. The trail is the product.

**One deal per opportunity, not per conversation.** When a college asks about a second cohort, that is a new deal on the same account, not a new account. This is the difference between counting revenue and counting activity.

---

## §3 — The tool decision

**This is a Tier 3 decision and it is recorded here as open, with a recommendation.** The function has no budget for software and will not acquire any. Three compliant options exist; all six objects and every rule in this document can be implemented in any of them.

| Option | Cost | Time to live | Fails at |
|---|---|---|---|
| **A — Single spreadsheet, one tab per object** | nil | hours | ~40 open accounts, or the first handover, whichever comes first |
| **B — Supabase Postgres, purpose-built tables** | nil at this scale | about one working day | nothing at this volume; needs someone to maintain it |
| **C — Free tier of an Indian CRM** | nil up to its user cap | half a day | data residency questions at institutional audit |

**Recommendation: A now, B at the trigger.** Start in a spreadsheet because the first forty records teach you which fields you actually use, and a schema designed before that knowledge is a schema rebuilt in month three. Move to B when any one of three triggers fires: more than forty open accounts, a second person writing to the register, or an institutional buyer asking how their data is stored.

**The rule underneath the recommendation: do not build software to manage twelve deals.** Building a CRM is the most respectable form of procrastination available to a sales function, and it produces no cash. Option B is a one-day build at the trigger, not a project.

Whichever is chosen, the decision is recorded in this section with a date and a name. An undocumented tool choice becomes three tools and no truth.

---

## §4 — Ten write rules

1. **One account, one record.** Duplicate detection on institution name plus city. Two records for one college means two half-forecasts and one confused buyer.
2. **One owner per record.** Two owners means none.
3. **A stage change requires its artefact, linked.** The pipeline standard §2 defines the artefact; this rule enforces it.
4. **Seat counts and prices change only with a source document** — a proposal, an email, or an instrument. Never from recollection.
5. **Every open deal carries a next action with a date.** A record without one appears on the Watch list automatically.
6. **Write the buyer's words.** "They said the vice-principal signs anything over ₹5 lakh" is data. "Positive call" is not.
7. **No student or minor data in the register, ever.** Business contacts only: name, role, institution email, institution phone.
8. **No shadow registers.** One spreadsheet, one tool, one truth. A personal list maintained beside the register is a resignation letter written in advance.
9. **Append, do not overwrite.** Corrections are new events.
10. **Deletion is Tier 3.** Records with history are archived, never deleted, for the same reason the vault archives rather than erases.

---

## §5 — The Friday hygiene cycle, twenty minutes

Six steps, in order. It is the only maintenance this document requires.

1. **Every open record:** does it have a dated next action? If no, set one or move it to Watch.
2. **Every record touched this week:** is the activity logged with the buyer's words?
3. **Every quote issued:** does it match the register, seat for seat and rupee for rupee?
4. **Every advance this week:** is there an evidence link, or was it optimism?
5. **Duplicates:** merge, per rule 1, with the older record surviving.
6. **One row added to the objection library** if a new objection appeared this week. If none appeared, write nothing — do not manufacture an entry.

The output is one line in the Monday review: *"Register clean, n open, m watch, k stalled."* If k is above zero two weeks running, the problem is not hygiene.

---

## §6 — The deal desk

The deal desk has exactly one decision to make: **is this quote compliant with the pricing register?** It is not a negotiation body, and it does not have opinions about strategy.

| What is being decided | Who | Evidence required |
|---|---|---|
| Quote at list price, standard terms | salespod, T1 | Proposal template, seat count |
| Volume ladder applied (college 50–99 at ₹8,500/₹21,250; 100+ at ₹7,000/₹17,500; organisation tiers ₹45,000 to ₹31,500) | salespod, T2 | Documented seat count from the buyer |
| Launch pricing on the bundle (₹17,500, first 500 paid or 31 March 2027) | salespod, T2 | Date and running count of paid bundles |
| Any deviation from the ladder · any discount beyond the published floor · any payment schedule other than 100% upfront (individual) or 50/50 (college, organisation) | **Founder, T3** | Written case, one page, with the reason |
| Government quote of any size | **Founder, T3** | Discovery notes; never delegated |
| Any customer-referencing claim in the quote or covering note | **ethicspod gate** | Claim register entry |

**Four rules the desk cannot break.**

- No discount above 30%, ever, on any lane.
- A quote is valid **15 days** and carries that date on its face.
- All prices exclude GST at 18%; the quote states the treatment explicitly.
- The Founder signs. The desk prepares; it does not execute.

**The re-sizing move.** When a buyer refuses the price, the correct response is almost never a discount. It is a smaller cohort at list, or a lower rung of the ladder that the seat count already earns. The playbook's second anti-pattern exists because the alternative — cutting price to win a small deal — teaches the market that our number is soft.

---

## §7 — Handover at signature

Two handovers, both triggered by the instrument, neither negotiable.

**On signature → chropod (delivery).** Moves: account, people, seats, programme, start window, instrument, payment schedule, curriculum contact, and every commitment made during the sale, in the buyer's words. Delivery accepts the handover; it does not re-negotiate it. Any commitment the delivery pod cannot honour is escalated to the Founder the same day, not absorbed quietly.

**On payment → cfopod (finance).** Moves: instrument, value, GST treatment, tranche dates, invoice address, and the lane for revenue attribution. Finance owns recognition; sales does not mark a deal won until cash lands or the instrument is signed, and even then attribution follows the register, not the memory of the person who closed it.

---

## §8 — Data protection, in one page

The register holds business contact data about adults acting in a professional capacity. That is the entire scope, and it stays that way.

- **No student data.** Not in notes, not in attachments, not in a screenshot pasted into an activity. Institutional buyers will offer it; the answer is no.
- **No personal email or personal phone** unless the buyer gave it for this purpose; a work address is the default.
- **Access is by role**, not by seniority. Founder full; salespod full; delivery and finance read-only on their accounts.
- **Retention:** records for accounts with no activity for 24 months are archived, not deleted.
- **The DPDP framing** is one line, and it is true: we hold the minimum business contact data needed to conduct a procurement conversation, we can produce it on request, and we do not process personal data of data subjects in the register.

---

## §9 — Agent specification

**Authority tier:** T1 for reading and drafting, T2 for compliant writes, T3 never.

| Element | Definition |
|---|---|
| **Trigger** | Activity logged · inbound reply · quote requested · signature · Friday hygiene · Monday review |
| **Inputs** | Activity notes, stage evidence, pricing register, proposal template, lane rules |
| **Output** | Written activity in the buyer's words · next action with date · draft quote at register price · hygiene report · handover pack |
| **Refusal conditions** | Will not write a stage without evidence · will not create a second record for an account · will not store student data · will not draft a quote outside the register without a Tier 3 exception on file · will not mark a pilot as a customer · will not delete a record with history |
| **Escalation** | Any deviation request · any quote above ₹5,00,000 · any request for data about students or minors · any instrument arriving without legalpod review · any buyer asking for a claim we hold no artefact for |

---

## §10 — Change log

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-12-24 | Created. Six-object model, tool decision recorded as open with a recommendation and a migration trigger, ten write rules, Friday hygiene cycle, deal-desk approval matrix, two handovers, data-protection scope, agent specification. |

---

**Ratified 24 December 2026** by Anand Ganesan, Founder and MD, on review. Amendments follow the review cycle and the merge gate.
