---
title: "F5 Mastery Bank — Consulting and Customer Delivery"
type: assessment-bank
programme: fde
strand: F5
strand_title: "Consulting and Customer Delivery"
units: ["U10", "U11", "U12"]
doc_kind: fde-apparatus
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
apparatus_type: mastery-bank
item_counts:
  mcq: 54
  sa: 18
  per_unit: {mcq: 18, sa: 6}
  per_chapter: {mcq: 6, sa: 2}
mastery_gate: 0.95
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Apparatus/Assessment-Bank/F5-Mastery-Bank-v1.0.md"
tags:
  - fde-apparatus
  - assessment-bank
  - strand-F5
  - mcq
  - short-answer
  - internal-exclude
related:
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[FDE-CAS-Addendum-v1.0]]"
  - "[[F5-Strand-Register-v1.0]]"
---

# F5 Mastery Bank — Consulting and Customer Delivery

> **`agent_scope: internal-exclude`.** This document contains answer keys and must never enter the Tutor's C3 index. The Assessment Engine strips `correct_option` and `canonical_answer` before delivery.
>
> **Coverage:** Strand F5, Units U10, U11 and U12 — 54 MCQ (18 per unit, 6 per chapter) and 18 SA (6 per unit, 2 per chapter), per Blueprint §4.3 (18 items and 6 items per unit, giving 216 and 72 programme-wide). Mastery gate 95% per unit, best-attempt-per-item, unlimited retries.

---

## §1 — Item Convention

| Field | Rule |
|---|---|
| `item_id` | `F5-U{unit}-{MCQ\|SA}-{nn}` — zero-padded, stable, never reused |
| Distractors | Each must be a plausible misreading of the chapter, not filler |
| Answer distribution | Balanced at authoring by `_system/balance-mcq-key.py`, not asserted afterwards |
| SA | Formative only; `canonical_answer` revealed post-submit (AE-D4) |
| Positional language | Never used in a rationale — the balancing tool scans for it |

**Authoring note.** The answer-clustering defect occurred in Strand F1 (31 of 36 on option B), F2 (51 of 54), F3 (47 of 54) and F4 (46 of 54). No instance was visible by reading; each was found by counting after the file was written, and two of the three manual repairs introduced a second defect. This bank is written with the key in the first position and balanced by `_system/balance-mcq-key.py`, which captures each item's correct answer text before moving it, restores block spacing as part of the permutation, and verifies by re-parsing the written file. §6 states the measured result.

**Density note.** F5 is three units of three chapters at six MCQ and two SA per chapter, which is 18 and 6 per unit — the density of F1 and F2 and the Blueprint §4.3 target, and the density to which F3 and F4 do not conform. The strand's content is procedural rather than definitional, so items test whether a student can apply a named method (which phase of a discovery, which part of a refusal, which column of a register) rather than whether they can recall its label. Distractors are therefore drawn from the neighbouring step or the adjacent instrument, because that is where an unpractised student actually goes wrong.

---

## §2 — Unit U10 — Evidence, Cost, Commitment

*F5.1.1 Interview for Workflow Evidence · F5.1.2 Process Mapping and Opportunity Framing · F5.1.3 Success Criteria and Scope*

### §2.1 MCQ — 18 items

**F5-U10-MCQ-01** — Nine written documents disagreed with each other and with the operator about the same business. What made the operator's twenty-minute account authoritative?

- A. Spoken accounts are inherently more reliable than written ones
- B. It described the work in the language of the work, from the person accountable for it
- C. The documents had been written by less capable people
- D. The operator was the most senior person available

`correct_option: B` — The documents were about the work at one remove, in the language of requirements, and each was true of the conversation that produced it. The account carried the work itself, and the accountability for it.

**F5-U10-MCQ-02** — A workaround kept alongside the system — a spreadsheet, a private message group carrying the real approvals — is best read as which of the following?

- A. Evidence that the operator does not trust new technology
- B. A training gap that onboarding will close
- C. A design document written by the person who has to live with the system
- D. A shadow process that should be prohibited

`correct_option: C` — It names which constraint is wrong, expressed as the thing the person built in order to survive it. That is a requirement stated in the only language the work has.

**F5-U10-MCQ-03** — When an operator is asked what happens before the tool is used, which distortion is being removed?

- A. The step's dependency on something the person no longer notices
- B. Narrative compression, in which the story omits the four hours
- C. The tendency to describe the future generously
- D. The manager's summary replacing the operator's account

`correct_option: A` — Tools absorb preparatory and remedial work invisibly; asking what happens before the tool exposes the dependency that the tool has made invisible.

**F5-U10-MCQ-04** — A constraint is traced to its instrument before any design work. Why does that ordering matter?

- A. Because the instrument determines who signs the change request
- B. A statute needs an engineering response, a regulator's direction needs precise reading, and an internal policy is frequently satisfiable by a documented exception at a fraction of the cost
- C. Because a statute always overrides a regulator's direction
- D. Because only a statute creates a genuine requirement

`correct_option: B` — The same sentence — "the data cannot leave the country" — implies three entirely different pieces of work depending on which instrument imposed it. Designing before asking is how a re-architecture gets proposed for a policy.

**F5-U10-MCQ-05** — An operator describes the pain as "we need a dashboard where I can see all the territories". What does that answer tell you?

- A. That the pain is real and the dashboard is the correct scope
- B. That the person has been asked for requirements too often and is supplying one, because the answer names a feature rather than an outcome
- C. That the operator is not competent to describe the process
- D. That the engagement should be re-scoped around reporting

`correct_option: B` — The diagnostic is whether the answer describes a consequence with a duration and a cost. A feature answer means the problem has not yet been reached.

**F5-U10-MCQ-06** — Which of the following is a reason to keep a verbatim quotation from the operator rather than a paraphrase?

- A. Quotations read better in a final report
- B. Paraphrasing is a breach of research ethics
- C. The platform stores quotations more compactly than summaries
- D. A paraphrase is an interpretation wearing a fact's clothes, and the quotation is the only evidence that settles a disputed requirement later

`correct_option: D` — When the requirement is disputed in three months, the sentence the operator actually said is the only artefact that can be checked against both parties' memories.

**F5-U10-MCQ-07** — A process map shows six tidy steps that take forty minutes of human work, inside a fifteen-day elapsed interval. What is the map's defect?

- A. It shows all of the work and none of the time, and the customer experiences the whole elapsed interval
- B. It contains too many steps for a decision
- C. It omits the cost of the six steps
- D. It was drawn by someone who does not perform the process

`correct_option: A` — The fifteen days are queues, batches, handoffs and rework loops — none of which is a step, all of which are where the cost lives.

**F5-U10-MCQ-08** — Which change will the customer almost certainly not notice?

- A. One that halves process time and leaves lead time untouched
- B. One that removes a batch window at month end
- C. One that eliminates a handoff between two roles
- D. One that shortens an approval queue

`correct_option: A` — Improvement effort follows the visible work, and the customer's experience is elapsed time. Optimising the part that was never the problem is the characteristic misallocation.

**F5-U10-MCQ-09** — A defect is introduced when a case passes from one team to another and is discovered at the end of the process. Which statement explains this pattern?

- A. The receiving team is less careful than the sending team
- B. Defects accumulate randomly and appear to cluster at handoffs
- C. Every handoff is a translation, and every translation loses something
- D. End-stage checks are always more rigorous than intermediate ones

`correct_option: C` — This is why handoffs deserve their own line on the map and their own rule, and why the defect's location and its discovery point are usually several steps apart.

**F5-U10-MCQ-10** — Work accumulates until Friday, or until a batch is full, or until a manager sits down to approve. What is the useful mapping response?

- A. Recommend removing the batch, since batching always adds lead time
- B. Escalate the batching decision to the sponsor
- C. Ask whose constraint the batch protects, and what that person would need for a smaller batch to be acceptable
- D. Model the queue mathematically before any discussion

`correct_option: C` — Batching is a rational response to someone's constraint. Asking "why do they batch" invites defensiveness; asking whose constraint it protects invites a design conversation.

**F5-U10-MCQ-11** — A team improves four stages of a process and throughput does not move. What was wrong with the analysis?

- A. The improvements were too small to measure
- B. It improved stages other than the governing constraint, so the benefit accumulated as inventory in front of that constraint
- C. Throughput cannot be improved by process change
- D. The baseline was measured incorrectly

`correct_option: B` — The test that precedes any proposal is: if everything else improved, would output change? Where the answer is no, the work will appear to succeed and the customer's volume will not move.

**F5-U10-MCQ-12** — Three process maps are drawn: as-is, should-be, and the delta between them. Which one is the scope?

- A. The should-be, because it states the target
- B. The as-is, because it establishes the current cost
- C. The delta, because everything that already exists is not work and everything unchanged is not work
- D. All three together, because scope must be complete

`correct_option: C` — A scope statement written as the should-be map invites the customer to believe every box is a deliverable, and the first status meeting discovers that half of them are already running.

**F5-U10-MCQ-13** — What distinguishes a criterion the delivery could fail from one it could not?

- A. A fail-able criterion constrains what the delivery may do; an unfailable one measures completion rather than value
- B. A fail-able criterion is written by the customer rather than the delivery
- C. A fail-able criterion must contain a currency figure
- D. A fail-able criterion is one that has a deadline

`correct_option: A` — If every reasonable implementation would pass, the criterion describes whether the thing was built, not whether the problem moved — which is how a delivery gets signed off and achieves nothing.

**F5-U10-MCQ-14** — A system passes every acceptance test and the intended team barely uses it. Which criterion tier would have detected this, and why?

- A. Adoption, because acceptance tests are derived from the specification and cannot see a workflow that does not fit or a permission that blocks the edge case that matters
- B. Outcome, because usage is an outcome measure
- C. Acceptance, if the tests had been written more thoroughly
- D. None; low usage after acceptance is an operational matter

`correct_option: A` — The adoption tier exists to catch exactly the delivery that is built correctly and used wrongly, or not at all.

**F5-U10-MCQ-15** — What is the job of the counterfactual in an outcome criterion?

- A. To establish that the baseline was measured correctly
- B. To answer "it would have improved anyway" with a trend, a comparable team, or a stated limitation
- C. To convert the outcome into a currency figure
- D. To identify who is accountable for the result

`correct_option: B` — Where no counterfactual exists, the honest move is to state the limitation in advance, which costs nothing and preserves the claim when it is challenged.

**F5-U10-MCQ-16** — Why does "deferred" work where "later" does not?

- A. "Deferred" sounds more professional in a written document
- B. "Later" implies a date that cannot be met
- C. A deferral names a trigger and a precondition, so it is a decision that can be reviewed rather than a grievance waiting to happen
- D. A deferral transfers the work to the customer's roadmap

`correct_option: C` — The trigger names the evidence the engagement is trying to produce, which is what makes the deferral a sequencing decision and, later, the basis of the next engagement.

**F5-U10-MCQ-17** — A pilot is demonstrable, onboardable and hosted. Which of the four readiness capabilities is most often missing, and what does its absence cause?

- A. Demonstrable, without which the sponsor cannot see the value
- B. Hosted, without which the pilot cannot be shown to anyone
- C. Onboardable, without which no real data enters the system
- D. Operable unassisted, without which the pilot measures the delivery team rather than the product

`correct_option: D` — A pilot in which the operators must call someone when something goes wrong is testing the availability of the delivery team, not the system.

**F5-U10-MCQ-18** — A scope document says the engagement includes "reporting". What is the specific risk, and the specific remedy?

- A. The word is too technical; the remedy is plain language
- B. The word is too vague to estimate; the remedy is a longer specification
- C. The word is standard practice; no remedy is required
- D. The word admits anything from one view to an analytics suite; the remedy is to locate the items where expectations could reasonably differ and name the boundary for each

`correct_option: D` — Ambiguity is not a drafting failure to be eliminated everywhere. It is a risk to be located and priced, and "two named views, listed, with the fields specified" is the boundary that removes it.

### §2.2 SA — 6 items

**F5-U10-SA-01**
*Stem:* Explain why a paraphrase is described as an interpretation wearing a fact's clothes, and state what a discovery record must keep in consequence.
*canonical_answer:* A paraphrase has already performed the interpretive work: it has decided which part of what was said was the substance, and it has removed the hesitations, the qualifications and the phrasing that carried the operator's actual meaning. It therefore cannot be checked against the original when the requirement is disputed, because the original no longer exists in the record. The record must keep the verbatim sentence, with its date and its speaker, alongside the inference drawn from it — and the inference must be labelled as an inference, with a confidence or with the check that would settle it.
*Marking note:* The interpretive work already performed, plus the requirement to keep the quotation with date and attribution.

**F5-U10-SA-02**
*Stem:* Name the four evidentiary labels used in discovery and state what each one requires of the person applying it.
*canonical_answer:* FACT requires a source and a date, because a fact without provenance cannot be distinguished from a recollection. READING requires a stated confidence, because an interpretation presented without one is treated as a fact by whoever reads it next. HYPOTHESIS requires the named check that would settle it, because a hypothesis with no test is an opinion. DECISION requires that it be recorded as a decision with who made it, because a decision recorded as an observation will be re-litigated as though it were still open.
*Marking note:* All four labels, each with its specific obligation, and the reason a missing label promotes a claim in transit.

**F5-U10-SA-03**
*Stem:* A process takes forty minutes of work inside fifteen elapsed days. Explain what each clock measures, who experiences it, and why improvement effort is systematically misallocated.
*canonical_answer:* Process time is the minutes of work actually performed, and it is what the people doing the work experience as their activity. Lead time is the elapsed interval from trigger to outcome, and it is what the customer, the manager and the money experience. Improvement effort follows the work because the work is visible, describable and attributable, while the waiting is invisible in any step diagram and belongs to nobody — so a programme will optimise the forty minutes and leave the fifteen days, and the customer will notice nothing.
*Marking note:* Both clocks with their experiencers, plus the visibility asymmetry that produces the misallocation.

**F5-U10-SA-04**
*Stem:* Explain why the delta is the only map that constitutes scope, and why reversibility must be marked on it before the work is sequenced.
*canonical_answer:* The as-is map establishes the cost credibly, the should-be map defines the smallest target that lifts the constraint, and the delta between them is the set of differences — which is the only work. Everything that already exists is not work, and everything unchanged is not work; a scope written as the should-be invites the customer to believe each box is a deliverable. Reversibility must be marked because some changes cannot be put back — a retired spreadsheet that held the only copy, a migrated source, a decommissioned queue — and a pilot whose success depends on an irreversible step has no way back if the step is wrong.
*Marking note:* Three maps with their distinct purposes, and at least one example of an irreversible delta element.

**F5-U10-SA-05**
*Stem:* State the three tiers of success criteria, name the tier that teams most often avoid, and explain both why it is avoided and why it must exist.
*canonical_answer:* Acceptance asks whether the capability works as specified; adoption asks whether the intended people use it, in the intended way, over a stated window; outcome asks whether the cost identified in discovery moved. The outcome tier is the one avoided, because it depends on the customer's data and on influences the delivery does not control. It must exist anyway, because without it the engagement has no way to answer the only question anyone will ask later — whether the problem moved — and a delivery can then be signed off completely while achieving nothing.
*Marking note:* Three tiers distinguished, the outcome tier named, and the avoidance explained as a control problem rather than a drafting one.

**F5-U10-SA-06**
*Stem:* Give the four columns of a deferral register, and state the test for whether an apparently deferred item is really a dependency.
*canonical_answer:* The columns are the item, why it is not being done now phrased in terms of the work, the trigger that would make it relevant again, and what must be true before it can start. The test is whether the pilot's delta touches anything the deferral covers: if the work depends on a capability that has been postponed, the item is not deferred but a hidden prerequisite, and it must either move into the committed zone or the delta must change.
*Marking note:* All four columns, a work-phrased reason, and the dependency test stated as a check against the delta.

---

## §3 — Unit U11 — Communicate, Defend, Measure

*F5.2.1 Audience-Specific Communication · F5.2.2 Scope, Objections and Change Control · F5.2.3 Value Realization*

### §3.1 MCQ — 18 items

**F5-U11-MCQ-19** — One accurate status slide produced three incompatible expectations in three rooms. What is the mechanism?

- A. The slide contained an error that only one audience noticed
- B. The manager deliberately misrepresented the status
- C. Each audience completed the message with what it needed to hear, so no statement had to be false for the three understandings to diverge
- D. The audiences had not been given enough detail

`correct_option: C` — A message that describes a state rather than answering a question is completed by the listener, and three completions can be mutually exclusive.

**F5-U11-MCQ-20** — What is the executive sponsor actually weighing when deciding whether to back a pilot?

- A. Whether they can defend the decision to someone who was not in the room
- B. Whether the technology is the best available
- C. Whether the price is competitive
- D. Whether the delivery team is sufficiently large

`correct_option: A` — That framing makes the downside the thing to bound: the rollback, the bounded scope, the named risk and the fact that success is measurable.

**F5-U11-MCQ-21** — What does the cross-audience test permit, and what does it forbid?

- A. It permits different facts per audience but not different emphases
- B. It permits selecting a subset of the fact set and translating it into each audience's consequence language; it forbids translating it into a stronger claim
- C. It forbids omitting any fact from any audience
- D. It permits strengthening a claim where the audience is less technical

`correct_option: B` — The test concerns consistency, not completeness. The prohibited move is the one that changes the claim's strength rather than its vocabulary.

**F5-U11-MCQ-22** — A reading is presented to a sponsor without its label and is later repeated as established fact. Whose error is that?

- A. The sponsor's, for not asking how it was established
- B. The briefer's, because the label was the part that made the claim honest and it was the part dropped for fluency
- C. Nobody's, since the underlying reading was reasonable
- D. The engineer's, for not objecting at the time

`correct_option: B` — Labels are not discovery artefacts; they are the communication instrument, and they must travel with the claim wherever it goes.

**F5-U11-MCQ-23** — A sponsor asks for a number you do not have. What is the professional response?

- A. Give a rough figure, since an approximation is more useful than nothing
- B. Decline to answer and change the subject
- C. Give the figure with no qualification so the meeting can proceed
- D. State that you do not have it here and will send it, rather than estimating, because an estimate offered in a meeting acquires a status it did not have when it left your mouth

`correct_option: D` — If a number must be given, it goes with its status in the same breath: the estimate, and the fact that it is an estimate from one observation rather than a measurement.

**F5-U11-MCQ-24** — A briefing presents an unverified list that is empty. What does that signal to an experienced audience?

- A. That the system has no open items and is ready
- B. That the presenter is unusually rigorous
- C. That the audience has been given a summary rather than the full record
- D. That the presenter does not know their own system, or has decided the list would be read as a confession

`correct_option: D` — Everyone in the room knows a non-trivial delivery has open items, so the empty list is evidence about the presenter rather than about the system.

**F5-U11-MCQ-25** — A customer says the system "will never work with our data quality". What is the useful first move?

- A. Produce data-quality statistics to settle the factual claim
- B. Escalate to the sponsor, since the objection blocks delivery
- C. Accept the objection and re-scope the engagement
- D. Treat it as a position standing over an interest, and ask what would have to be true for the approach to be acceptable

`correct_option: D` — The stated position is about data; the interest is frequently about being blamed for a failure they cannot prevent once the system is live.

**F5-U11-MCQ-26** — An objector raises the same concern for the fourth meeting in a row, having heard it addressed three times. What does this indicate?

- A. An unanswered worry, regardless of how many times the topic has been addressed
- B. That the objector is not listening
- C. That the concern is factually wrong
- D. That the objection should be escalated and closed

`correct_option: A` — What has been said addressed the question rather than the worry, and the repetition is the signal that the two are different.

**F5-U11-MCQ-27** — An objection cites an audit requirement that would constrain the design. Which classification and move apply?

- A. An interest objection: find the smallest accommodation
- B. A factual objection: produce the evidence that contradicts it
- C. A positional objection: negotiate the timing
- D. An authority objection: trace it to its instrument, then treat it as a requirement rather than an opinion

`correct_option: D` — Authority objections are frequently correct and are heard as obstruction; tracing the instrument is what converts an apparent obstacle into a specification.

**F5-U11-MCQ-28** — What are the four parts of a refusal that is usually accepted?

- A. Apology, reason, timeline, escalation
- B. Boundary, cost, owner, decision date
- C. Position, interest, evidence, trade
- D. Acknowledgement, boundary, alternative, condition

`correct_option: D` — The requester leaves with their interest served and a named path to the full request, rather than with a wall.

**F5-U11-MCQ-29** — A change is accepted and nothing is recorded as having been given up. What follows?

- A. Nothing: some changes genuinely consume no capacity
- B. The cost will be discovered by someone else, later, without context
- C. The schedule will absorb it automatically through slack
- D. The customer will assume the change was free and ask for more

`correct_option: B` — Occasionally a change is genuinely free — a configuration or a copy change — but that must be justified in one sentence, not assumed.

**F5-U11-MCQ-30** — A sponsor proposes dropping the baseline measurement to save two weeks. On what ground is this refused?

- A. Evidentiary: without a baseline the outcome criterion becomes unfalsifiable and the close becomes an assertion
- B. Commercial: the change was not in the agreed scope
- C. Technical: the measurement is automated and costs nothing
- D. Contractual: the criteria were signed before the build

`correct_option: A` — Refusals on effort invite negotiation about effort. A refusal on the ground that the change would make it impossible to know whether the engagement worked, including for the customer, is almost always accepted.

**F5-U11-MCQ-31** — A process runs with two people instead of four after the change, and the two released people were reallocated. Why is this not a saving?

- A. Because headcount reductions are never genuine savings
- B. Because the fully loaded rate was used in the calculation
- C. Because the baseline was measured at peak
- D. Capacity released becomes a saving only when something observable happens to the released time, and the statement of value belongs to the customer

`correct_option: D` — Until an account changes — a hire not made, a contract not renewed, an overtime line falling — the delivery has created a capability, and the conversion to money is the customer's to make.

**F5-U11-MCQ-32** — Which test most reliably distinguishes a benefit that can be reported from one that cannot?

- A. Whether the figure is large enough to matter
- B. Whether the customer has already agreed the number
- C. Whether there is a named measurer, a data source and a date
- D. Whether the benefit appears in the business case

`correct_option: C` — If no measurer can be named, the benefit is not measured; it is remembered. A benefit whose measurement the delivery cannot obtain is a claim to be bounded.

**F5-U11-MCQ-33** — A saving is calculated at a fully loaded cost per person, including premises, licences and management. What error does this introduce?

- A. The rate is usually too low, understating the saving
- B. Nothing: fully loaded is the conservative choice
- C. Overheads that do not vary with headcount are included, so even a genuine reduction would not remove the full amount
- D. It double-counts the implementation cost

`correct_option: C` — The question to ask of any rate is which line items would actually change if the headcount changed.

**F5-U11-MCQ-34** — A team reports value net of the implementation cost, and the figure is negative in year one so it is not shown. What should have been done instead?

- A. Reported the value created and the cost of creating it as two separate figures, leaving the reader to do their own arithmetic
- B. Amortised the implementation cost over three years
- C. Reported the benefit gross and mentioned the cost in an appendix
- D. Deferred the report until the figure turned positive

`correct_option: A` — Netting makes a genuine improvement invisible in the first period, which is where honest teams most often undersell themselves.

**F5-U11-MCQ-35** — A measure moved from X to Y over a period in which two other changes also occurred. What is the defensible claim?

- A. The movement, the other changes in the period, and an explicit statement that the portion attributable is not separable
- B. The movement, attributed to the change because it was the largest of the three
- C. No claim at all, since attribution is impossible
- D. A percentage split, estimated from the relative sizes of the changes

`correct_option: A` — The bounded statement survives a finance review in a way that a confident percentage does not.

**F5-U11-MCQ-36** — A control now prevents an exposure that previously existed. How should this be reported?

- A. As a control statement: what can now be prevented or detected, with what evidence, and what the exposure was before
- B. As a currency figure based on the expected value of the avoided loss
- C. As a benefit with no number, omitted from the report
- D. As an operational cost avoidance, netted against the implementation cost

`correct_option: A` — The absence of an event is compatible with any amount of avoided harm, so a currency figure for risk avoided is a number chosen for its size.

### §3.2 SA — 6 items

**F5-U11-SA-07**
*Stem:* Name the four audiences of a delivery briefing and state what each is actually asking, and what kind of answer satisfies it.
*canonical_answer:* The sponsor holding money and risk is asking what will be different, by when, and what could stop it, and is satisfied by the measured pain, the bounded change, the outcome criterion and the named risks. The operator who does the work is asking what changes in their own day and what happens when something goes wrong, and is satisfied by a before-and-after of their tasks, the exception path and a named person to call. The engineer building and running it is asking what must be true and what is unverified, and is satisfied by contracts, invariants, the unverified list and the rollback. Risk or compliance is asking what data, under which instrument, with what evidence, and is satisfied by a data map, the instrument, the control and the record.
*Marking note:* All four audiences, each with its own question, and the specific content that answers it rather than a generic claim about tailoring.

**F5-U11-SA-08**
*Stem:* State the three properties that make a statement of uncertainty credible, and explain why confidence is a less reliable substitute.
*canonical_answer:* A credible statement of uncertainty carries a boundary — exactly what is unknown; an assessment — whether it matters and to what; and a next event — the check that will settle it and when. Confidence is a less reliable substitute because it informs the audience about the speaker's state rather than about the system's state, and it cannot be acted on by anyone in the room; the structured form gives each listener something they can do, and it is believed because it is bounded rather than because it is assured.
*Marking note:* All three properties, plus the argument that the structured form is actionable rather than merely reassuring.

**F5-U11-SA-09**
*Stem:* Distinguish an objection's position from its interest, name the three kinds of objection, and give the diagnostic question that separates them.
*canonical_answer:* The position is what the objector says they want; the interest is what that statement is protecting, and it is frequently unstated and about the objector's own exposure. An objection is factual when it is a claim about the world that can be tested, interest-based when it is a concern for something being protected, and an authority constraint when it is imposed on the objector from elsewhere. The diagnostic question is what would have to be true for the approach to be acceptable: a factual objection answers with a test, an interest objection answers with a condition usually smaller than the stated position, and an authority objection answers by naming who imposed it.
*Marking note:* Position and interest distinguished, three kinds named, and the diagnostic question with the three characteristic answers.

**F5-U11-SA-10**
*Stem:* Explain why an informal accommodation is more destructive than a recorded change, and give the convention that prevents it.
*canonical_answer:* An informal accommodation is invisible to planning, so its cost surfaces as slippage elsewhere and is attributed to whatever was in that week; it makes the boundary unfalsifiable, because once one request is granted outside the process every later refusal is a preference rather than a rule; and it cannot be defended at close, because the record shows the original scope and a missed date while the change exists in nobody's document. The convention that prevents it is that the answer to a change request is never "yes" in the moment but "yes, and here is the record" — a one-line entry written in front of the requester, which costs ninety seconds and converts an accommodation into a decision.
*Marking note:* At least two of the three destructive properties, plus the specific convention rather than a general instruction to keep records.

**F5-U11-SA-11**
*Stem:* Name the four forms of value in descending order of evidentiary confidence, and state how each is proven.
*canonical_answer:* Cost removed, proven from the account before and after, because the payment is observable and auditable. Capacity released, proven by time measurement plus evidence of what the freed time was used for; the release is measurable but its value is not, so it must be stated by the customer. Revenue enabled, proven by tracing the revenue event to the capability, with attribution being the difficulty. Risk avoided, proven by a control statement — what can now be prevented or detected, with what evidence, and what the exposure was — rather than by a currency figure, because the absence of an event is compatible with any amount of avoided harm.
*Marking note:* Four forms in order, each with its proof, and capacity distinguished from cost.

**F5-U11-SA-12**
*Stem:* State the three components of a defensible attribution, and what should be done when the counterfactual is unavailable.
*canonical_answer:* The before measure, from the discovery baseline with its date and source; the after measure, using the same method and source; and the counterfactual — the trend, a comparable team or site, or a seasonal pattern that would have moved the measure anyway. When no counterfactual exists, the claim is bounded rather than estimated: the movement is stated, the other changes in the period are named, and the statement says explicitly that the portion attributable to this change is not separable. Where the movement is not separately measurable, that sentence survives a finance review, and a confident percentage does not.
*Marking note:* All three components, plus the bounded form as the correct response to an absent counterfactual rather than an invented split.

---

## §4 — Unit U12 — Validate, Demonstrate, Hand Over

*F5.3.1 Validating the Integrated System · F5.3.2 Demonstration and Executive Narrative · F5.3.3 Handover and Retrospective*

### §4.1 MCQ — 18 items

**F5-U12-MCQ-37** — Fifty-three of fifty-three tests passed and every user received a server error. What does this establish about the test suite?

- A. The tests were badly written and should be rewritten
- B. The release process ignored a failing test
- C. The dependency changed without notice and no suite could have caught it
- D. The defect lived at a seam, which unit tests replace with a stand-in, so no component was at fault

`correct_option: D` — The suite tested what a unit test can test, thoroughly, and the boundary was by construction the one place it could not see.

**F5-U12-MCQ-38** — Why is a seam that degrades to a plausible wrong answer more dangerous than one that raises an error?

- A. An error is a signal, whereas a wrong answer is a system that works on the wrong data and is discovered by a user who trusted the number
- B. Because errors are easier to log
- C. Because the wrong answer is harder to reproduce
- D. Because the dependency cannot be retried after an error

`correct_option: A` — The check that follows is to test what the consumer does when the producer misbehaves, not only whether it handles the expected shape.

**F5-U12-MCQ-39** — A validation result is recorded as "verified" with no environment and no version. What is lost?

- A. Nothing, if the person recording it remembers the deploy
- B. Only the identity of the tester
- C. Only the date, which the audit trail reconstructs
- D. Attribution to what shipped, and reproducibility, so the result cannot be evidence for any particular build

`correct_option: D` — The artefact bound to a digest is evidence; a message saying "verified" is a claim about the past by someone who may not remember which build they were looking at.

**F5-U12-MCQ-40** — A rollback is rehearsed. Which of its outputs most often surprises the team?

- A. The elapsed duration of the rollback
- B. Whether the data written since the release is compatible with the earlier version
- C. The identity of the person with authority to invoke it
- D. The number of steps in the procedure

`correct_option: B` — Discovering incompatibility while rolling back under pressure is the failure the rehearsal exists to prevent, and it is the reason the rehearsal is a performance rather than a plan.

**F5-U12-MCQ-41** — Why is "not run" a permitted and valuable result in a validation report?

- A. Because it protects the team from being blamed for a failure
- B. Because every report must contain a concession
- C. Because it defers the check to the receiving team
- D. Because it distinguishes a pass from an omission, so a reader can tell an untested path from a verified one

`correct_option: D` — A report in which everything either passed or is unmentioned hides the boundary of testing, which is the most important thing it could disclose.

**F5-U12-MCQ-42** — A validation report has no unverified list. What should a reader conclude?

- A. That the author did not look hard enough, or decided the list would read as a confession
- B. That the system is complete and ready for scale
- C. That the reporting template did not include one
- D. That the checks were unusually thorough

`correct_option: A` — The list is the part of the report that grows more precise as the work improves, because each entry is a question someone had the discipline to leave open.

**F5-U12-MCQ-43** — A flawless twenty-five-minute demonstration produced no decision. What was wrong with its construction?

- A. It was too short to establish credibility
- B. It was a tour that showed capability and argued nothing, so the room had no claim to weigh
- C. It omitted the technical architecture
- D. The sponsor had already decided against the work

`correct_option: B` — A decision requires their problem, the moment it changes, the evidence it is real, the boundary, and a specific ask; a tour has none of those and is praised instead.

**F5-U12-MCQ-44** — Why does the boundary move precede the ask?

- A. Because it demonstrates humility, which builds trust
- B. Because the boundary reduces the price
- C. A room not told what does not work cannot weigh the decision, and will protect itself by postponing it
- D. Because the sponsor will ask about it anyway

`correct_option: C` — The boundary is what makes the ask answerable, which is why omitting it is what makes the ask impossible.

**F5-U12-MCQ-45** — Why should a demonstration path include one exception, handled, even though the smooth path is more impressive?

- A. Because exceptions are easier to demonstrate than main paths
- B. Because the sponsor's real question is what happens when it does not work, and an exception demonstrated answers it before it becomes an unresolved objection
- C. Because the happy path is usually already known to the customer
- D. Because it shows the system is unfinished, which builds credibility

`correct_option: B` — The instinct to show only what runs smoothly leaves the sponsor's actual question unanswered, and unanswered questions become the reason to wait.

**F5-U12-MCQ-46** — Under what condition is a recording a legitimate fallback in a demonstration?

- A. When it is recent enough that nothing material has changed
- B. When the room agrees to accept it
- C. When it was made on the build being demonstrated, and that is stated
- D. When the live environment is unavailable for reasons outside the team's control

`correct_option: C` — A recording of a different build presented as evidence of this one is the same category of error as presenting synthetic data as real.

**F5-U12-MCQ-47** — A narrative opens with "two person-days a month" and closes with "a thirty per cent efficiency gain". What is the problem?

- A. Thirty per cent is too small to be persuasive
- B. Two person-days is not a measurable quantity
- C. The number has changed form mid-argument, and the audience notices the change even if they cannot articulate what is wrong with it
- D. The two figures contradict each other arithmetically

`correct_option: C` — The same number should appear once in each place, in the same form, so that the claim can be checked by someone who was not in the room.

**F5-U12-MCQ-48** — A demonstration breaks at minute four. Which three properties make the pre-decided sentence work?

- A. It apologises, explains the cause, and offers a discount
- B. It attributes the failure to the environment, restates the value, and asks for patience
- C. It states the cause, the fix time, and the person responsible
- D. It names the situation without catastrophising, bounds what the failure does not mean, and returns agency by proposing the next step

`correct_option: D` — None of the three properties is available if the sentence is composed at the moment of failure, which is why it is prepared in advance.

**F5-U12-MCQ-49** — A retry limit is removed eleven months after a handover by an engineer acting sensibly, and duplicates appear. What is the actual failure?

- A. The constraint was correct, and the reasoning behind it was never transferred, so it was invisible to someone competent
- B. The engineer should have checked the commit history
- C. The retry limit should have been documented in code comments only
- D. The handover checklist was incomplete on access provisioning

`correct_option: A` — Every checklist item had been ticked. The information that mattered existed as an incident and a constraint, and neither had been written down as a reason.

**F5-U12-MCQ-50** — What does the "what would change it" column of a why register provide?

- A. A record of who approved the decision originally
- B. A legitimate route for a future engineer to make the change, and what to do first
- C. A date by which the decision expires
- D. An estimate of the effort required to reverse it

`correct_option: B` — A decision recorded with no condition for revisiting is folklore and will be treated as such, in either direction.

**F5-U12-MCQ-51** — Why does the why register also record what it costs to keep each decision?

- A. So the cost can be included in the engagement invoice
- B. So a future engineer can decide the trade is no longer worth paying, rather than not knowing there was one
- C. So the customer can be shown the price of each constraint
- D. So that cheap decisions can be deprioritised

`correct_option: B` — Recording the cost prevents the mirror-image failure: a constraint preserved long after its price stopped being worth it.

**F5-U12-MCQ-52** — A component's failure routes to a shared inbox monitored by the delivery team. What is the correct description?

- A. Handed over, since a named channel exists
- B. Handed over, provided the receiving team has access to the inbox
- C. Loaned rather than handed over, because the system's failure still belongs to the departing team
- D. Neither, until the support contract is signed

`correct_option: C` — The standard is who is woken at three in the morning; the purpose of a handover is to make the delivery team removable.

**F5-U12-MCQ-53** — Which retrospective prompt produces information that cannot be obtained from the other two?

- A. What would we do again, identically?
- B. What did we decide without noticing we were deciding?
- C. What would we refuse to do again?
- D. What did the customer complain about most?

`correct_option: B` — Most of what determines an engagement's outcome was never explicitly chosen — the order of work, the audience of a document, whose question got answered first — and defaults are invisible until someone asks what they were.

**F5-U12-MCQ-54** — A closure record names one residual risk, with an owner and a consequence. What is the effect?

- A. It creates a liability that should have been omitted
- B. It signals that the delivery did not finish
- C. It is more credible than a closure that names none, because the reader knows nothing closes cleanly
- D. It is required only where the risk is material

`correct_option: C` — A closure with no residue is either a very small engagement or a document that has stopped describing reality.

### §4.2 SA — 6 items

**F5-U12-SA-13**
*Stem:* Explain why defects concentrate at seams, and give four properties of a seam that each imply a specific check.
*canonical_answer:* A seam is a boundary at which one system's output becomes another's input, and its behaviour belongs to neither side's unit tests, so it is the region where testing stops by construction. The shape of the payload is assumed rather than observed, which implies asserting against a real payload captured from the real dependency. Ownership is split, which implies naming an owner per seam with a contract test. Configuration differs between environments, which implies an item-by-item comparison with each difference explained or eliminated. And failure is silent, which implies testing what the consumer does when the producer is slow, absent or malformed — because an error is a signal and a plausible wrong answer is not.
*Marking note:* The construction argument plus all four properties with their checks, including the silent-failure case.

**F5-U12-SA-14**
*Stem:* Give the seven checks of an integration pass in order, and explain why the first one comes first and the last one comes last.
*canonical_answer:* The whole path walked as a user end to end; the seam inventory with owners and captured payload shapes; configuration parity between environments; the first-run and empty state; the failure paths — slow, unavailable and malformed; one repeat of the most consequential mutation to test idempotency; and a rehearsed rollback. The first comes first because it is the only check that resembles the customer's experience, and a non-author walking it without assistance finds in twenty minutes what component testing did not. The last comes last because a rollback that has not been performed is a plan, and its rehearsal produces the duration, the data compatibility and the authority to invoke it — all of which are needed before anyone relies on the others.
*Marking note:* All seven in order, the non-author rule, and the reason the rehearsal must be a performance.

**F5-U12-SA-15**
*Stem:* State the four questions validation cannot answer, and where each is answered instead.
*canonical_answer:* Whether people will use it — answered by the adoption criterion measured over weeks, because adoption is a behaviour rather than a property. Whether the outcome moved — answered by the realization review, because it requires the baseline and the counterfactual. Whether it holds at ten times the volume — answered by instrumented measurement under real load over time, because peak testing is a sample of one condition. And whether it resists an adversary — answered by a separate assessment with a different discipline, because a validation pass tests behaviour rather than resistance. The distinction that keeps the report honest is between "it worked when we tried it" and "it works".
*Marking note:* All four questions with their answering instrument, and the occasion-versus-population distinction.

**F5-U12-SA-16**
*Stem:* Give the five moves of a demonstration argument, and explain why the boundary and the ask cannot be separated.
*canonical_answer:* Their problem in their own words; the moment it changes, performed on one path with one person; the evidence that it is real, bound to a version and a date; the boundary — what is unfinished, unverified or deferred; and the decision being asked for, with its owner and its date. They cannot be separated because a room that has not been told what does not work cannot weigh the decision, and an audience without the information to weigh a decision will protect itself by postponing it — so omitting the boundary is what makes the ask impossible rather than merely incomplete.
*Marking note:* Five moves in order, plus the causal link between the boundary and the possibility of an answer.

**F5-U12-SA-17**
*Stem:* Name the four things a handover must transfer, identify the one that usually does not, and give the instrument and the test for it.
*canonical_answer:* Access, procedure, evidence and reasoning. Reasoning is the one that usually does not transfer, because it lived in conversations and in the heads of people who are leaving, while the first three exist as artefacts. The instrument is the why register: one row per decision a future engineer could reverse, carrying the decision, the reason, the evidence, what would change it, and what it costs to keep. The test is who is woken at three in the morning if the component breaks — a shared inbox, a vendor or the departing team means the system was loaned rather than handed over.
*Marking note:* Four components, reasoning identified, the register's columns, and the owner test.

**F5-U12-SA-18**
*Stem:* Give the eight criteria of a closure record, and explain why the residual-risk criterion determines whether the closure is believed.
*canonical_answer:* The agreed criteria restated verbatim from the original commitment; the evidence for each, bound to a version and a date; every deviation with its reason; the benefits realized with their bounds and attribution; the cost; the residual risk named; the accountable owner after the handover date; and the date with the signatory. The residual risk determines belief because the reader has been in this business and knows that nothing closes cleanly, so a closure naming none reads as a document written to conclude rather than to describe — whereas one named risk, with its owner and consequence, is evidence that the author examined the residue rather than omitting it.
*Marking note:* Eight criteria, and the credibility argument rather than a general claim about honesty.

---

## §5 — Coverage Map

| Chapter | MCQ items | SA items | Layer |
|---|---|---|---|
| F5.1.1 Interview for Workflow Evidence | U10-01 to U10-06 | U10-01 to U10-02 | **C** |
| F5.1.2 Process Mapping and Opportunity Framing | U10-07 to U10-12 | U10-03 to U10-04 | **C** |
| F5.1.3 Success Criteria and Scope | U10-13 to U10-18 | U10-05 to U10-06 | **C** |
| F5.2.1 Audience-Specific Communication | U11-01 to U11-06 | U11-01 to U11-02 | **C** |
| F5.2.2 Scope, Objections and Change Control | U11-07 to U11-12 | U11-03 to U11-04 | **C** |
| F5.2.3 Value Realization | U11-13 to U11-18 | U11-05 to U11-06 | **C** |
| F5.3.1 Validating the Integrated System | U12-01 to U12-06 | U12-01 to U12-02 | **C** |
| F5.3.2 Demonstration and Executive Narrative | U12-07 to U12-12 | U12-03 to U12-04 | **C** |
| F5.3.3 Handover and Retrospective | U12-13 to U12-18 | U12-05 to U12-06 | **C** |

**Blueprint §4.3 arithmetic.** 54 MCQ and 18 SA across three units of three chapters is 18 and 6 per unit and 6 and 2 per chapter, matching F1 and F2. **F3 and F4 both deviate at 27 and 9 per unit** — each is six chapters across two units carrying 54 MCQ and 18 SA, so each is one and a half times the target. An earlier version of this paragraph named F4 as the programme's only deviation and claimed to match F3 exactly; that was wrong and is corrected here, having been measured from the banks on disk rather than from the strand register's summary. F5 returns to the Blueprint density. The programme total at that density is 216 MCQ and 72 SA; the banks in fact hold 252 and 84, and the difference is attributable to F3 and F4 in equal parts.

---

## §6 — Answer-Key Distribution (measured)

| Unit | A | B | C | D | Total |
|---|---|---|---|---|---|
| U10 | 5 | 5 | 5 | 3 | 18 |
| U11 | 6 | 3 | 3 | 6 | 18 |
| U12 | 3 | 6 | 5 | 4 | 18 |
| **Total** | **14** | **14** | **13** | **13** | **54** |

**Measured, not intended.** The figures above are the output of `_system/balance-mcq-key.py` on this file, which reported `before: {'A': 54}` — the authoring state, key written in the first position as in every strand — and `after: {'A': 14, 'B': 14, 'C': 13, 'D': 13}`, with the per-unit split shown above, then re-parsed the written file against its captured ground truth and reported `verification passed`. The maximum deviation within a unit is three items, which is the range a deterministic permutation of a balanced sequence produces at this volume; the unit totals are equal, so no unit is easier to pass than another.

**Why the defect is counted rather than asserted.** Answer clustering has occurred four times in this programme — F1 at 31 of 36 on option B, F2 at 51 of 54, F3 at 47 of 54, F4 at 46 of 54 — and no instance was visible by reading. Two of the three manual repairs introduced a second defect. The tool is therefore the record: it captures each item's correct answer text before moving it, restores block spacing as part of the permutation, refuses positional language in rationales, and verifies by re-parsing the file it wrote. A bank whose distribution is described but not measured is a bank whose distribution is unknown.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial authoring. 54 MCQ and 18 SA across three units of three chapters, at 18 and 6 per unit, covering all nine F5 chapters. Balanced by `_system/balance-mcq-key.py` before commit; §6 states the measured distribution. | masterpod (Strategy & Capital) — for Founder ratification |
