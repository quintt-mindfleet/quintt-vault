---
title: FDE-F5.1.3 — Success Criteria and Scope — Tutor Script
lesson_id: FDE-F5.1.3
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 3
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 10, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.1.3_Success-Criteria-and-Scope.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F5.1.3: Success Criteria and Scope

> **What this script does:** Voice tutor teaching F D E Strand F5, Unit 10, Lesson 3 — Success Criteria and Scope. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — Everything Measured, Nothing Moved

A pilot concludes. Every acceptance test passes: the screens exist, the data loads, the reports generate, the smoke tests are green, the defect count is within tolerance, and the customer's project manager signs. The delivery is recorded as successful in both organisations.

Six months later nobody uses it.

The post-mortem — held for a different reason — finds that the process it was meant to improve is unchanged. The reconciliation still takes two days, because the new system produces a second export that must be matched by hand against the first. The workaround it was meant to remove has a new member: the old spreadsheet is still maintained, now fed from the new system.

Nothing in the acceptance record was false. The system did what the acceptance tests said it would. What was missing was a criterion of a different kind — one that asked whether the **cost identified in discovery** had moved — and nobody had written one, because the acceptance tests were derived from the specification and the specification was derived from features.

Three causes, and they compound:

| Cause | Mechanism |
|---|---|
| Criteria derived from the build rather than the problem | Acceptance tests mirror the specification, and the specification lists capabilities |
| The problem never stated measurably | F5.1.1's discipline was skipped, so there was nothing to write a success criterion against |
| Sign-off treated as the terminal event | The engagement closes at the moment of evidence, which is the wrong moment |

> **A criterion that the delivery team cannot fail is not a criterion. If every reasonable implementation would pass it, it measures completion, not value.**

[BRANCH: "What's the difference between acceptance and success? They sound the same."]
→ Alternative 1: Analogy

### Three Kinds of Criteria, and Only One Is Success

A professional engagement writes criteria at three tiers, and the mistake in the hook was writing only the first:

| Tier | The question | Written by | Example form |
|---|---|---|---|
| **Acceptance** | Does the capability work as specified? | Delivery, agreed with the customer | "A count captured on a phone appears in the manager's view within the same session" |
| **Adoption** | Is it being used, by the intended people, in the intended way? | Delivery plus operations | "On fifteen consecutive working days, at least 80% of visits are recorded in the system rather than after the fact" |
| **Outcome** | Did the cost identified in discovery move? | Customer, with delivery's help | "The month-end reconciliation falls from two person-days to under half a day" |

The third tier is the one that requires the customer's participation and the one that teams avoid, because it is not fully under their control. That avoidance is the defect. **The outcome criterion can be shared, attributed, and subject to conditions — but it must exist, or the engagement has no way to answer the only question anyone will ask later.**

The second tier is the one most often omitted entirely, and it is diagnostic: a system that passes acceptance and fails adoption has a problem the acceptance tests could never see — a workflow that does not fit, a training gap, a permission that blocks the edge case that matters.

### What makes a criterion usable

Four properties, and a criterion missing any of them will be argued about at close:

| Property | Test | Failing example |
|---|---|---|
| **Observable** | Someone can look and decide | "The process is more efficient" |
| **Attributed** | The data source is named | "Users are happier" |
| **Thresholded** | A number and a comparison | "Reconciliation improves" |
| **Dated** | The window in which it is measured | "Eventually, reconciliation is faster" |

The weak forms in the right column share a feature: they are all statements that nobody can dispute and nobody can verify. That combination is not an accident of phrasing; it is what language does when a speaker is unsure whether the commitment is achievable. **Writing a criterion you can fail is an act of courage, and it is the whole job.**

### The two comparisons every outcome needs

An outcome criterion without a baseline is unmeasurable, and without a counterfactual it is uninterpretable:

| Element | Why | Cheap version |
|---|---|---|
| **Baseline** | The number before | Measure for two weeks before the change, even roughly |
| **Counterfactual** | What would have happened anyway | The trend, a comparable site, or the same process in another team |

The counterfactual is what protects the delivery from the most common challenge at close: "it would have improved anyway". If the process had a worsening trend, an improvement that merely flattens it is a genuine result — and it is only visible if the trend was recorded. If another team ran the same process unchanged, that team is the comparison.

Where neither exists, the honest statement is a limitation on the claim, and writing that limitation down in advance costs nothing and preserves credibility afterwards.

### The definition of done, in the customer's language

A useful discipline at the start of an engagement is to ask the customer to describe the finished state in their own words, and then to write it back to them in one paragraph with numbers.

| Vague | Rewritten |
|---|---|
| "A working system that staff can use" | "On any working day, a field staff member can record a visit from their phone, a manager can see the count within the hour, and month-end reconciliation requires no manual matching, for one territory, for eight weeks" |
| "Pilot-ready" | "Demonstrable to a sponsor, able to onboard a real team with their own data, with the operators running an ordinary day unassisted, on a hosted deployment" |

The right-hand column has a property the left lacks: it can be checked by someone who was not in the meeting. That is what "done" has to mean if it is going to survive contact with a customer's own staff, who will hold it to exactly what it says.

### Scope as Three Zones

Scope is usually written as a list of what is included, which is half a document. The other half is the boundary, and the boundary has three zones:

| Zone | Meaning | The artefact |
|---|---|---|
| **In** | Committed for this engagement | The delta table with acceptance criteria |
| **Deferred** | Agreed as necessary, not now, with a trigger for revisiting | The deferral register |
| **Dropped** | Not being done, and why | One line each, in the same document |

The middle zone is the one that makes scope negotiable without being adversarial, and it does so by converting a refusal into a sequence. "We are not doing that" invites an argument about competence or commitment. "That is deferred until the reconciliation is stable, and here is the trigger" invites an argument about the trigger, which is a much better argument to have.

The third zone is harder and matters more than it looks. A dropped item, recorded with its reason, stops the same conversation recurring in month two. An item dropped and forgotten becomes an omission, which is indistinguishable from neglect and will be discovered at the worst possible time.

### The deferral register

The register is a table with four columns, and the fourth is the one that keeps it honest:

| Item | Why not now | Trigger to revisit | What must be true before it can start |
|---|---|---|---|
| Governance depth, e.g. fine-grained audit views | Not needed to run a day; evidence of the need does not exist yet | First sponsor asking for per-learner activity evidence | A sponsor request, and a defined audit question |
| Bulk onboarding and exports | Pilot size does not require it; the operator can do single enrolments | More than fifty learners, or a second cohort | A capacity constraint measured in operator workflow |
| Erasure and consent-withdrawal paths | Not in the critical path of the pilot's evidence | Before any real learner data is accepted | A retention schedule and a data map |

Two properties make this a professional instrument rather than a parking lot. **Every deferral has an owner-facing reason**, phrased in terms of the work, not in terms of effort or budget. "Not needed to run a day" is a professional statement about the constraint. "We ran out of time" is a statement about the past that invites the customer to wonder what else was cut.

**Every deferral can become a risk, stated as a risk.** A deferred item that the pilot nonetheless depends on is not deferred; it is a hidden prerequisite wearing a deferral's clothes. The test is F5.1.2's reversibility column: if the delta touches something the deferral covers, the deferral is a dependency and must be escalated to the in-zone or the delta must change.

> **Deferred is a decision with a trigger. Forgotten is a decision with a victim.**

### What "ready" means for a pilot

A pilot's scope has a distinctive job: it must be **sufficient to produce evidence**, not sufficient to run the business. That gives a workable definition of ready, expressed as four capabilities rather than a feature list:

| Capability | Test |
|---|---|
| **Demonstrable** | Someone can be shown the core loop in ten minutes, with their own data |
| **Onboardable** | A real team can be signed up, with real data, without the delivery team present |
| **Operable** | The people doing the work can complete an ordinary day unassisted, including one exception |
| **Hosted** | It runs somewhere durable, with a rollback and a backup, not on a laptop |

The third capability is the one that gets skipped, and the omission is fatal to evidence: a pilot in which the operators need to call someone when something goes wrong is measuring the delivery team, not the product.

### Scope creep is usually scope ambiguity wearing a costume

The last structural point. Most scope disputes are not caused by the customer changing their mind; they are caused by the original scope having been written in language that admitted the later request.

| Ambiguous | Why it invites creep | Written instead |
|---|---|---|
| "Reporting" | Ranges from one view to an analytics suite | "Two named views, listed, with the fields specified" |
| "Integration with the accounting system" | Could be an export or a bidirectional sync | "A one-way export at 06:00 daily, in this schema" |
| "Support for the pilot team" | Undefined availability | "A named channel, answered within one working day, for the pilot duration" |

The remedy is not more detail for its own sake — it is **a list of the items where the customer's expectation and yours could reasonably differ, named explicitly.** Ambiguity is not a drafting failure to be eliminated everywhere; it is a risk to be located and priced.

### The one that matters

> **Write what would count as evidence of success before you have a result to be fond of.**

The pilot in the hook failed at nothing it measured, which is the definition of measuring the wrong things. Every criterion was derived from the specification, and the specification from features, and nowhere in that chain was the sentence "the reconciliation takes two days today".

That sentence is the whole apparatus. With it, criteria become checkable, deferrals become sequenced, and sign-off becomes a claim about the customer's world rather than about the delivery team's compliance. Without it, everything downstream is well-formed, verifiable, and aimed at nothing.

### Closing — End of Unit U10

Three questions:

1. Acceptance is not success. What three tiers of criteria exist, and why does the outcome tier require the customer's participation?
2. What four properties make a criterion usable, and why is a criterion you cannot fail not a criterion?
3. Scope has three zones. Which one makes scope negotiable without being adversarial, and how?

**End of Unit U10.** Interview, map, commit — evidence, cost and promise. **Next: F5.2.1 — Audience-Specific Communication**, where the same commitment has to be explained to a sponsor, an operator and an engineer without any of them being told something the others would dispute.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "What's the difference between acceptance and success? They sound the same."
> **Purpose:** Explain acceptance vs success using a car-purchase analogy.
> **duration:** ~2 min

Think of it this way. You buy a car. There are two different questions.

**Acceptance** asks: does the car work? Can you drive it? Do the brakes stop the wheels, does the engine start, do the lights come on? These are the acceptance tests — verifiable, checkable, and the delivery team can confirm each one. "The brakes stop the wheels" — someone can go to the car and push the pedal. That's an acceptance criterion.

**Success** asks: does the car change your life? Did your commute get shorter? Did you stop taking the bus? Did you arrive on time? These are the outcome criteria — and they require *your* participation to measure. You can't check them from the factory floor. You have to ask you.

Now imagine a pilot where every acceptance test passes — the car drives, the brakes work, the lights come on — and the customer signs off, and six months later nobody uses it. Why? Because nobody ever wrote the outcome criterion: "commute time falls from 90 minutes to 30." The acceptance tests were derived from the specification — "a car with four wheels and an engine" — and the specification was derived from features. And nowhere in that chain was the sentence "the commute takes 90 minutes today."

The three tiers are: acceptance (does it work), adoption (are people using it in the intended way — are you actually driving the car, not leaving it in the garage), and outcome (did the commute time fall). The second tier is the one most often omitted, and it's diagnostic: a car that passes acceptance but sits in the garage has a problem the acceptance tests could never see — maybe the seat is too uncomfortable, maybe the parking is impossible, maybe you can't get a licence. Those aren't acceptance failures. They're adoption failures.

And the four properties that make a criterion usable — observable, attributed, thresholded, dated — are the difference between "the process is more efficient" (nobody can dispute it, nobody can verify it, nobody can hold you to it) and "the reconciliation falls from two person-days to under half a day" (everyone can see the number, everyone can agree on the source, everyone can set a threshold, everyone can date the window).

Writing a criterion you can fail is an act of courage. And it's the whole job.

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "Can you show me a real example of a criterion that was written weakly and had to be rewritten?
> **purpose:** Concrete examples of success-criteria disciplines in practice.
> **duration:** ~2 min

Here are three examples of success criteria, and what each teaches.

**Example 1: The criterion that measured completion.** A delivery team wrote an acceptance criterion: "The report generates successfully." This is observable (someone can look), but it is not thresholded (no number, no comparison) and not dated (no window). It is a criterion the delivery team cannot fail — every reasonable implementation would pass it. The customer later said, "the report generates, but I still spend two days matching two exports." The criterion measured completion, not value. The rewrite was: "The month-end reconciliation falls from two person-days to under half a day, measured over the last two working days of each month for eight consecutive weeks, from the exception count in the reconciliation log." Now it is observable, attributed (the log), thresholded (half a day), and dated (eight weeks). And the delivery team can fail it. The lesson: a criterion you cannot fail is not a criterion.

**Example 2: The deferral that became a dependency.** A team deferred "bulk onboarding" with the trigger "more than fifty learners." The pilot ran with ten learners. But the delta — the changes being made — touched the enrolment interface, which the deferred bulk onboarding would also need to use. The deferral was not actually deferred; it was a hidden prerequisite wearing a deferral's clothes. The team realized this when the pilot's operator workflow started to slow down, and the deferred item had to be escalated to the in-zone. The lesson: every deferral can become a risk, stated as a risk. If the delta touches something the deferral covers, the deferral is a dependency and must be escalated.

**Example 3: The outcome criterion that needed a counterfactual.** A team wrote an outcome criterion: "Reconciliation time falls from two days to one." Six months later, the customer said, "it would have improved anyway — we hired a temp and she speeded things up." The team had no counterfactual — no trend recorded, no comparable team. The improvement was real, but it couldn't be attributed. The lesson: every outcome needs a baseline and a counterfactual, or it cannot survive "it would have improved anyway." Where neither exists, the honest move is a stated limitation, recorded in advance.

The pattern in all three: the pilot did not fail at anything it measured. It failed at the thing nobody measured — and the instrument that would have caught it was a criterion written before the build, with a baseline, a counterfactual, and a threshold the delivery team could actually fail.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What's the difference between acceptance and success? They sound the same." | After Opening — before "Three Kinds of Criteria, and Only One Is Success" | Alt 1: Analogy |
| 2 | "Can you show me a real example of a criterion that was written weakly and had to be rewritten?" | After "What makes a criterion usable" — before "The two comparisons every outcome needs" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
