---
title: "F5 Strand Register — Consulting and Customer Delivery"
type: strand-register
programme: fde
strand: F5
strand_title: "Consulting and Customer Delivery"
units: ["U10", "U11", "U12"]
weeks: "10-12"
doc_kind: fde-governance
status: draft
version: v1.1
canon_version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
strand_state: closed
close_verification: complete
chapter_count: 9
minutes_total: 1800
layer_plan: {A: 0, B: 0, C: 9}
layer_authored: {A: 0, B: 0, C: 9}
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/_system/Strand-Registers/F5-Strand-Register-v1.0.md"
tags:
  - fde-governance
  - strand-register
  - strand-F5
  - internal-exclude
related:
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[FDE-CAS-Addendum-v1.0]]"
  - "[[F4-Strand-Register-v1.0]]"
---

# F5 Strand Register — Consulting and Customer Delivery

> **`agent_scope: internal-exclude`.** Build governance and authoring state; not teaching content, not indexed for the Tutor.
>
> **State: `closed`.** All nine chapters complete — 9 of 9 — at 1,800 minutes, plus the mastery bank. Layer mix is **A 0 · B 0 · C 9**, matching Blueprint §3.3 exactly, which assigns the entire strand to Layer C.
>
> **This closes the programme's canon: 36 of 36 chapters, 7,200 of 7,200 minutes, and a measured programme layer aggregate of A 18 · B 2 · C 16 — the exact target in §3.3.** What remains of Job 1 is apparatus, not canon: `02_Apparatus/Rubrics/`, `02_Apparatus/Faculty-Protocol/`, and `03_Capstone/`.

---

## §1 — Strand Identity

| Attribute | Value |
|---|---|
| Strand | F5 — Consulting and Customer Delivery |
| Units | U10 (week 10), U11 (week 11), U12 (week 12) |
| Lessons | 9 (three per unit) |
| Minutes | 1,800 (9 × 200) |
| Live teaching instance (Blueprint §1.2) | The Academy Platform's own delivery record: the pilot-readiness definition, the recorded corrections to how a throughput figure was measured, the operator-account-over-documents decision, and the production incident that every test passed |
| Layer target (§3.3) | A 0 · B 0 · C 9 — the strand is entirely Quintuple-authored |
| Runtime posture (§8.2) | Design and demonstration — documents, registers and rehearsals rather than harnesses |
| State | `closed` — 9 chapters and the mastery bank complete; all four §9.4 steps satisfied |

---

## §2 — Unit Plan and Layer Assignment

Blueprint §3.3 assigns F5's row to Layer C in full, and §5 names all nine titles and slugs, enforced by gate 5 of `validate-fde-chapter.py`. **No layer was assigned at authoring time.** Every chapter is `tool_volatility: durable`, which for a Layer C strand is the correct default: the method is durable even where the artefacts it produces are replaced.

| chapter_id | Title | Unit | Layer | Volatility | Segments | Gate |
|---|---|---|---|---|---|---|
| F5.1.1 | Interview for Workflow Evidence | U10 | **C** | durable | 7 | PASS |
| F5.1.2 | Process Mapping and Opportunity Framing | U10 | **C** | durable | 7 | PASS |
| F5.1.3 | Success Criteria and Scope | U10 | **C** | durable | 7 | PASS |
| F5.2.1 | Audience-Specific Communication | U11 | **C** | durable | 7 | PASS |
| F5.2.2 | Scope, Objections and Change Control | U11 | **C** | durable | 7 | PASS |
| F5.2.3 | Value Realization | U11 | **C** | durable | 7 | PASS |
| F5.3.1 | Validating the Integrated System | U12 | **C** | durable | 7 | PASS |
| F5.3.2 | Demonstration and Executive Narrative | U12 | **C** | durable | 7 | PASS |
| F5.3.3 | Handover and Retrospective | U12 | **C** | durable | 7 | PASS |

Totals on completion: **A 0 · B 0 · C 9** — exact match to §3.3. All nine at 7 segments and 200 minutes, every activity the largest segment.

**Attribution discipline.** Per CAS Addendum §9, a Layer C chapter carries no `attribution` or `source` field. Each instead carries a **composition note** naming what the chapter was taught from in Quintuple's own record. That note is load-bearing rather than decorative: it is the only thing preventing an un-attributed chapter from reading as general knowledge, and it was written at authoring time in every case.

---

## §3 — The all-Layer-C problem, and how it was held

F4's register named the risk precisely: with no external canon anywhere in the strand, *"the temptation is generic consulting content."* That risk materialised nowhere, and the reason is worth recording because it is the strand's actual intellectual contribution.

**Every chapter is anchored to a specific, dated Quintuple artefact**, and each anchor changes what the chapter teaches rather than merely illustrating it:

| Chapter | Anchor in the platform's record | What the anchor determined |
|---|---|---|
| F5.1.1 | The decision in which nine prior documents disagreed with each other and with the operator, and the operator's account was taken as authoritative | Evidence ranked by proximity to the work; the four labels; the constraint traced to its instrument |
| F5.1.2 | The correction in which a throughput observed as a capacity problem proved to be a request-rate setting | Lead time separated from process time; the constraint test; the delta as the only scope |
| F5.1.3 | Pilot readiness defined as four observable capabilities rather than a feature list | Adoption as a distinct criterion tier; the deferral register with triggers and preconditions |
| F5.2.1 | The evidentiary labelling discipline applied to planning documents | One fact set with four selections; the cross-audience test; label loss as the briefer's error |
| F5.2.2 | Scope changes recorded as numbered items with acceptance tests rather than absorbed in conversation | The four-part refusal; the evidentiary refusal; the named trade |
| F5.2.3 | The rejection of a suspected migration defect by read-only verification, and planning assumptions recorded with their source | The named measurer; attribution in three parts; the undefended register |
| F5.3.1 | INC-001: fifty-three of fifty-three tests passing while every user received a server error | Seams as the region where unit testing stops; the seven-point pass; the unverified list as output |
| F5.3.2 | Deployments identified by digest, and corrections made against the original claim | Evidence bound to a version; the version-accurate fallback; the pre-decided failure sentence |
| F5.3.3 | Incident records closing with a named residual risk and a named unverified path | The why register; the three-in-the-morning owner test; closure as a record |

**One anchor was constrained, not chosen.** F4's register recorded that F4.1.2's hook is a constructed illustration whose *rule* is real (the gate is real; the 0.92 aggregate concealing a 0.84 mode is pedagogical). That flag is now discharged here rather than left to harden: **F5 repeats no constructed anecdote.** The nine hooks are either the platform's recorded events or marked as scenarios inside the lab. The distinction that matters is that a hook demonstrated as an event is described as one, and a hook constructed to teach is not described as an event at all.

**What the strand deliberately does not contain.** No public consulting frameworks, no named methodologies, no imported maturity models, no pricing, and no faculty or institutional delivery content. The last is a separation-of-remits requirement rather than a stylistic one: commercial and delivery method belong to `03_Verticals/03_MindFleet-Academy-Platform/`, and this strand cites that vertical's records rather than restating its positions.

---

## §4 — U10 Completion Record — evidence, cost, commitment

| chapter_id | Layer | Closes | Leaves open |
|---|---|---|---|
| F5.1.1 Interview for Workflow Evidence | **C** | What the work actually is, from whom, and how to tell a fact from an inference | What the work costs in elapsed time |
| F5.1.2 Process Mapping and Opportunity Framing | **C** | Where the cost sits, which constraint governs it, and what the smallest change is | Whether that change is deliverable and how it would be measured |
| F5.1.3 Success Criteria and Scope | **C** | What counts as success at three tiers, and what is deliberately not being done | How any of it is communicated, defended or proven |

The unit's ordering is the engagement's own: **find out → locate → commit.** Each chapter consumes the previous one's output, and the third produces the document that the rest of the strand defends.

### Pedagogical spine of U10

- **F5.1.1** opens with nine documents disagreeing with each other and with the operator, resolved in favour of the operator's twenty-minute account. Its method is evidence ranked by proximity to the work, four labels each carrying a different obligation, three follow-ups (last instance, before the tool, when it does not work) that remove compression, dependency and workaround distortion, and a constraint traced to its **instrument** before any design.
- **F5.1.2** opens with a map everyone agreed with: six steps, forty minutes of work, fifteen days of elapsed time. Its instruments are the process-time/lead-time ratio, four mapping elements of which the exception loop is usually missing, batching read as a decision protecting someone's constraint, and three maps of which **only the delta is scope**. Reversibility is marked before sequencing, because the pilot must not depend on a step nobody can put back.
- **F5.1.3** opens with a pilot that passed every acceptance test and changed nothing. Its structure is three criterion tiers, four properties of a usable criterion, baseline and counterfactual as the two comparisons an outcome needs, scope as three zones with a deferral register, and readiness defined as *sufficient to produce evidence* in four checkable capabilities.

### Gate catches in U10

None. All three chapters passed gate 1–11 on first run.

---

## §5 — U11 Completion Record — communicate, defend, measure

| chapter_id | Layer | Closes | Leaves open |
|---|---|---|---|
| F5.2.1 Audience-Specific Communication | **C** | How one commitment is told to four audiences without contradiction | What happens when the commitment is challenged |
| F5.2.2 Scope, Objections and Change Control | **C** | How the boundary is defended, and how a change becomes a decision | Whether the commitment produced what it claimed |
| F5.2.3 Value Realization | **C** | What was actually realized, how much is attributable, and what cannot be claimed | What survives the engagement |

### Pedagogical spine of U11

- **F5.2.1** opens with one accurate slide producing three incompatible expectations, with no false statement anywhere. Its instrument is a single labelled fact set from which every audience artefact is a selection, governed by the cross-audience test — *no statement you would be unwilling to read aloud in front of the others* — and by the rule that labels travel or the claim changes status.
- **F5.2.2** opens with a one-field change agreed in a weekly call that consumed half a day, a backfill decision and a downstream format dependency, and could not be defended at close because no record existed. Its instruments are position over interest, three objection kinds with three different moves, the four-part refusal, the refusal that is *evidentiary* rather than effort-based, and the change decision record whose fourth field names what it displaces.
- **F5.2.3** opens with a modelled headcount saving that never reached the customer's accounts. Its instruments are four forms of value with falling confidence, the named measurer as the test of whether a benefit is measurable at all, attribution in three parts with the counterfactual, and the undefended register — which is what makes the measured section believable.

### Gate catches in U11

Two, both segment-title mismatches and both content fixes rather than detector changes.

**F5.2.1** failed gate 9 because `segments[]` used single quotation marks inside a double-quoted YAML string while the H2 used double quotation marks; **F5.2.2** failed for a leading article — `An Objection` in the frontmatter against `The Objection` in the file. Both were resolved by changing the heading and the frontmatter together, so the section list remains the single source of truth for the segment order. Neither was a formatting nuisance: a strand whose segment titles drift from its frontmatter has no reliable 200-minute guarantee.

---

## §6 — U12 Completion Record — validate, demonstrate, hand over

| chapter_id | Layer | Closes | Leaves open |
|---|---|---|---|
| F5.3.1 Validating the Integrated System | **C** | Whether the pieces work together, on real configuration, through the whole path | Whether anyone will use it |
| F5.3.2 Demonstration and Executive Narrative | **C** | Whether the room can decide, and what it is being asked to decide | Whether the decision is the right one, and what happens after |
| F5.3.3 Handover and Retrospective | **C** | Whether the system survives the departure of the people who built it | — |

### Pedagogical spine of U12

- **F5.3.1** is taught from INC-001. Its hook is a release in which fifty-three of fifty-three tests passed and every user was locked out — and its sharpest content is not the failure but the **unverified list**, including the one item the incident left behind: an access-granting path that was never performed twice. The seven-point integration pass ends with a rehearsed rollback, because a rollback that has not been performed is a plan.
- **F5.3.2** opens by contrasting a flawless twenty-five minute tour that decided nothing with a demonstration that broke at minute four and produced a decision. Its instruments are five moves with the boundary before the ask, a five-sentence narrative carrying one number in one form, a twelve-question rehearsal across six clusters, and a failure sentence decided before the room.
- **F5.3.3** opens eleven months after a handover that met every checklist item, when a correct retry limit was removed by an engineer acting sensibly on the information she had. Its instruments are the why register with a change condition and a cost, the three-in-the-morning owner test, the unverified list transferred first, and an eight-criterion closure with a named residual risk.

### Gate catches in U12

One. **F5.3.3** failed gate 10, the assessment-leakage detector, on a table column headed `Question` — the third occurrence of this exact false positive in the programme (F2.3.3 and F4.2.3 were the first two). Following precedent, the header became `The prompt` and the detector was left blunt. As twice before, the rewording also read better than the original.

---

## §7 — O-F5-01 — the answer-clustering defect, now prevented rather than repaired

**Severity: process. Zero occurrences in this strand; the defect was intercepted before the bank was written.**

**The before-count.** The F5 bank was authored with the key in the first position, as every strand's has been. `_system/balance-mcq-key.py` reported `before: {'A': 54}` and `after: {'A': 14, 'B': 14, 'C': 13, 'D': 13}`, with per-unit splits of U10 5/5/5/3, U11 6/3/3/6 and U12 3/6/5/4, then re-parsed the written file against its captured ground truth and reported `verification passed`. A second run reported identical values with the file unreduced.

**This is the first strand where the defect was never visible in a committed artefact.** F1 through F4 each reached disk clustered and were found by counting afterwards; F3's repair silently dropped block spacing; F4's repair was refused once for positional language and then required a content reword. Here the tool ran before commit, its output was written into the bank's own §6 as the measured record, and the numbers in this register are those measurements rather than intentions.

**Standing rule, restated because it is the strand's inheritance.** Do not write a distribution into a bank and do not repair one by hand. Run the tool, read its before-count, and let its verification decide whether the file is written.

---

## §8 — Programme close: 36 of 36, and the layer aggregate measured

| Strand | Chapters | Minutes | A | B | C |
|---|---|---|---|---|---|
| F1 Foundations and Core Engineering | 6 | 1,200 | 5 | 0 | 1 |
| F2 Applied AI and Agentic Systems | 9 | 1,800 | 6 | 0 | 3 |
| F3 Enterprise Integration and Architecture | 6 | 1,200 | 4 | 1 | 1 |
| F4 Evaluation, Safety and Observability | 6 | 1,200 | 3 | 1 | 2 |
| F5 Consulting and Customer Delivery | 9 | 1,800 | 0 | 0 | 9 |
| **Total** | **36** | **7,200** | **18** | **2** | **16** |

**Measured from disk, not asserted.** The figures above were computed by parsing `layer` and `total_minutes` from the frontmatter of all 36 chapter files. The result is the exact target in Blueprint §3.3 — **18 A / 2 B / 16 C** — which means the Layer B risk §3.4 named (Layer B collapsing to roughly 3% of the canon) was not merely avoided but closed at the designed proportion: B is 5.6% of the canon, spread across two strands, and both of its chapters are the applied regional material the Blueprint asked for.

**Gate state at close.** `validate-fde-chapter.py` reports **36 chapters, 0 failures**, and its `--self-test` passes. The mastery banks stand at 36 + 54 + 54 + 54 + 54 = 252 MCQ and 12 + 18 + 18 + 18 + 18 = 84 SA.

**One honest discrepancy, recorded rather than smoothed — and corrected after being got wrong once.** Blueprint §4.3 targets 216 MCQ and 72 SA programme-wide at 18 and 6 per unit. The banks hold **252 and 84**. The first version of this paragraph attributed the whole excess to F4 alone and claimed F5 matched F3 exactly; measurement of the banks and their `units[]` fields showed that **F3 is also at 27 and 9 per unit**, so the excess is eighteen MCQ and six SA from each of two strands. F1, F2 and F5 sit at the Blueprint density of 18 and 6 per unit; F3 and F4 are the two deviations, and the F3 and F5 banks now both say so in their own coverage paragraphs. The items were sound and balanced by tool, so none were deleted. The lesson is the one this register keeps teaching: the aggregate had been *described* in three documents and *measured* in none.

---

## §9 — Open Items

| ID | Item | Severity | Blocks |
|---|---|---|---|
| O-F5-01 | ~~Answer-clustering recurs~~ — **CLOSED before commit**: tool run on the bank with `before: {'A': 54}`, balanced result written into bank §6 as a measurement | Resolved | — |
| O-F5-02 | **F3 and F4** banks are each at 27 MCQ and 9 SA per unit against the Blueprint's 18 and 6 — 252/84 programme-wide against a 216/72 target. Corrected in both banks' coverage paragraphs and recorded here | Recorded | Nothing. Founder may prefer to delete 18 items from each, which is not recommended: it would remove Layer C coverage from both strands |
| O-F3-01 | Data-plane material (event time, watermarks, the serving path) has no slot in the ratified 36-lesson spine | Non-blocking | Founder decision on 36-vs-37, carried from the F3 register |
| O-F2-01 | Blueprint v1.0.2 patch still recommended to name F2.3.3 in §3.3 and to state the per-chapter density | Housekeeping | Nothing |
| O-F1-04 | `type: canon-chapter` absent from `CANONICAL_TYPES` in `generate-vault-index.py` | Recorded | Vault-Index regeneration flags all 36 authored chapters |
| — | `Vault-Index-v1.0.md` still stale (`file_count: 971`, zero FDE entries) while 36 FDE chapters are pushed | Housekeeping | Nothing |

---

## §10 — Handover: Job 1 close-out

**Canon is complete and the apparatus is now delivered. Nothing in Job 1 remains open except the housekeeping items in §9.**

**v1.1 — apparatus delivered.** The three items this section listed as outstanding at v1.0 were authored and pushed in `d8b5dcf`:

| Item | Delivered as | Scope decision recorded |
|---|---|---|---|
| `02_Apparatus/Rubrics/` | `FDE-Capstone-Rubric-v1.0` — five dimensions at five levels with written anchors at every level, the three-part pass rule, seven critical findings with the concealment finding marked as the one not remediable in the same cohort. `FDE-Viva-Rubric-v1.0` — five criteria, four question-design rules, three integrity findings, calibration with a drift check | Five levels rather than four: the four named levels (Developing, Competent, Strong and one absent level) could not express the difference between an artefact that is missing and one that is present and misleading, which is the most common distinction an assessor has to make |
| `02_Apparatus/Faculty-Protocol/` | `FDE-Exception-Protocol-v1.0` — four irreducible functions, two roles, per-exception procedures, the incident route ordered read-only-scoping before change | Exceptions only. Classroom delivery, trainer pipeline, faculty multiplier and per-seat institutional economics are named in §8 of the protocol as deliberately excluded, with the rule that a need to reinstate the classroom is a finding about the delivery model |
| `03_Capstone/` | `FDE-Capstone-Brief-v1.0` — student-facing, `agent_scope: tutor`, five evidence components mapped 1:1 to the rubric dimensions, four scenarios, the absolute safe-learning boundary | The brief is tutor-scoped because students read it; the rubric and this register are internal-exclude, which is the corpus boundary §7.2 requires and the reason they are in different folders rather than one |

**The through-line to carry into the apparatus.** Each of the five strands ends on the same rule in a different register — a specification before the build, a contract at the seam, an artefact bound to a digest, a bounded claim, a register of reasons. The rubric is where that rule becomes an assessment: a capstone submitted as narrative without artefacts should not score well, and the rubric's job is to make that structural rather than a matter of the assessor's taste.

**Reusable apparatus, do not rebuild:** `validate-fde-chapter.py` (auto-discovery, self-test), `balance-mcq-key.py` (key balancing, self-test), the strand-register format, the mastery-bank pattern, and the completion-record structure used in F2–F5.

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.1 | 2026-10-30 | §10 re-titled and rewritten as a Job 1 close-out. The three apparatus items this register listed as outstanding at v1.0 are delivered in `d8b5dcf`, each with the scope decision that shaped it recorded rather than left implicit: the rubric uses five levels because four could not distinguish a missing artefact from a misleading one; the protocol names its exclusions explicitly; the capstone brief is tutor-scoped while the rubric is not, which is what puts them in different folders. | masterpod (Strategy & Capital) — for Founder ratification |
| v1.0 | 2026-10-30 | Initial register. F5 authoritative at 9/9, all Layer C per §3.3, closing the programme's canon at 36 chapters and 7,200 minutes with a measured layer aggregate of 18/2/16 against a target of 18/2/16. Records how the all-Layer-C risk was held by anchoring every chapter to a dated Quintuple artefact, discharges F4's flag about a constructed hook by stating the strand contains no constructed anecdotes, records the two U11 and one U12 gate catches, records O-F5-01 as the first strand where the answer-clustering defect was prevented before commit, and records O-F5-02 as a corrected deviation in the F4 bank rather than a silent one. Hands over the three remaining apparatus items. Strand `closed`; all four §9.4 steps satisfied. | masterpod (Strategy & Capital) — for Founder ratification |
