---
title: FDE-F5.1.2 — Process Mapping and Opportunity Framing — Tutor Script
lesson_id: FDE-F5.1.2
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 2
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 10, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.1.2_Process-Mapping-and-Opportunity-Framing.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F5.1.2: Process Mapping and Opportunity Framing

> **What this script does:** Voice tutor teaching F D E Strand F5, Unit 10, Lesson 2 — Process Mapping and Opportunity Framing. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Map Everyone Agreed With

A process map is presented to a customer's operations team. It has six boxes, tidy arrows, two decision diamonds, and the names of the roles that perform each step. It is correct. Everyone in the room agrees with it.

It is also useless, and the reason is visible in one number that is not on it. The six steps take **forty minutes of human work** in total. The process, from the moment it begins to the moment the customer has an answer, takes **fifteen days**. The map showed all of the work and none of the time.

The fifteen days are composed of things a step diagram does not draw: a queue while a document waits for someone to return, a batch that is only processed at month end, a handoff where an email sits in an inbox, a query that goes back to an earlier stage and restarts the sequence. None of those is a step. All of them are where the customer's pain lives, because **the customer experiences the whole elapsed interval, not the touch time**.

Once the waiting is drawn, the conversation changes character. The question stops being "how do we speed up the six steps" — a framing that would have justified automating forty minutes and saving almost nothing — and becomes "which of the waiting intervals is worth removing", which is a question about batching, handoffs and authority, and usually costs less than the automation.

> **Map the elapsed interval first. If you map only the steps, you will propose optimising the only part of the process that was never the problem.**

[BRANCH: "What's the difference between process time and lead time? They sound the same."]
→ Alternative 1: Analogy

### Where the Time Actually Lives

Every process has two measurable durations, and the ratio between them is the most diagnostic single number available:

| Measure | Definition | Who feels it |
|---|---|---|
| **Process time** | The minutes of actual work performed | The people doing the work |
| **Lead time** | Elapsed time from trigger to outcome | The customer, the manager, the money |

In service processes, the ratio is regularly extreme — a handful of minutes of work inside days of elapsed time. The consequence is a systematic misallocation: **improvement effort follows the work, because the work is what people can see and describe, while the cost sits in the waiting, which nobody experiences as activity.**

The corollary is worth stating as a rule, because it changes what gets proposed:

> **A change that halves process time and leaves lead time untouched is a change the customer will not notice.**

### The four things a map must show

A map that supports decisions carries four elements, and only the first is conventional:

| Element | Drawn as | What it reveals |
|---|---|---|
| **Steps** | A verb and the system used | Where work happens, and how many systems it crosses |
| **Handoffs** | The interface between two roles | Where information degrades and ownership is lost |
| **Waits** | Elapsed time between steps, in units | Where the lead time is spent |
| **Exceptions** | A loop back to an earlier step | The costliest path, and the one described as "not normal" |

The fourth is the one that turns a map from a description into an instrument. Every process has a rework loop — a query, a correction, a rejection that sends work back — and the loop is usually triggered by a handoff three steps earlier. A map without loops describes the happy path, which is the path the process was designed for and the one that happens least.

**Handoffs deserve their own rule**, because they are the most reliably underestimated element:

> **Every handoff is a translation, and every translation loses something. The defect is usually introduced at the handoff and discovered at the end.**

That single sentence explains a class of problem that otherwise looks like carelessness: the wrong number in the final report, traced back to a value re-keyed by a third party two days earlier; the approval that should have been refused, because the approver saw a summary rather than the case.

### Batching is a decision, usually an unrecorded one

Much of the waiting in any process is batching: work accumulates until a threshold is met. The threshold is usually a batch size — all invoices every Friday, all counts at month end, all approvals in a daily meeting.

| Batch trigger | What it buys | What it costs |
|---|---|---|
| **Time** — weekly, monthly | Predictability for the person doing it | Lead time equal to the period, for every item |
| **Quantity** — a full truck, fifty tickets | Efficiency per unit | Queueing; the item that arrives just after the batch waits a full cycle |
| **Authority** — a manager approves in one sitting | Consistency of decision | Delay that is a function of one person's calendar |

Batching is not a mistake. It is a rational response to someone's constraint — usually the constraint of the person who has to do the work. The mapping question is not "why do they batch", which invites defensiveness, but **"whose constraint is this batch protecting, and what would they need for a smaller batch to be acceptable?"** That reframing is the difference between a recommendation that lands and one that is quietly ignored.

### Where the map stops: the system boundary

One more distinction prevents an embarrassing category of error. A map describes the human work; a system intercepts part of it. Where a step is performed inside a platform, the map should say so — because the improvement options differ completely:

| Step is | Improvement options |
|---|---|
| Manual, outside any system | Automate, or remove the need |
| Manual, inside a system | Reduce the interaction cost; the system already holds the data |
| Automatic, but the output is re-keyed elsewhere | Fix the integration; the re-keying is the cost |
| Automatic, and trusted | Leave it alone — this is not where the money is |

The third row is the most common hidden cost in enterprise processes: a system produces a report, a human copies numbers from it into another system, and the map draws one arrow where there are two translations. It is also the row that survives the longest, because everyone involved considers the copying normal.

[BRANCH: "Can you show me a real example of a process map that located the constraint nobody else saw?"]
→ Alternative 2: Examples

### The Constraint, and the Delta

Where a process has a queue that never empties, or a stage that everything waits behind, that stage governs how much the process can deliver. Improving any other stage produces no increase in output — only more inventory in front of the constraint.

The practical procedure is short:

| Step | Question |
|---|---|
| 1 | Where does work queue and not drain? |
| 2 | What is that stage's capacity per period, and what is demand? |
| 3 | If we raised capacity everywhere else, would anything change? |
| 4 | What would raise *this* stage's capacity, or reduce what has to pass through it? |

The fourth question is where A I work usually belongs, and the answer is frequently not "process it faster" but **"stop sending it there"** — fewer items needing that decision, a different decision rule, or an exemption for the cases that do not need the authority. That is a design change to the process, not to the software, and it is routinely cheaper.

The reason this matters commercially is that a proposal which improves a non-constraint is unfalsifiable in the worst way: it will appear to work, because nothing gets worse, and the customer's throughput will not move. The engagement then ends with the consultant puzzled and the customer polite.

### Three maps, and only one is scope

A delivery that changes a process needs three versions on paper, and conflating them is why scope arguments happen:

| Map | Content | Its purpose |
|---|---|---|
| **As-is** | What happens today, with times, handoffs, exceptions | Establishes the cost, credibly |
| **Should-be** | The smallest version that removes the constraint | Defines the target |
| **Delta** | The differences between them | **Is the scope** |

The discipline is that **the delta is the only thing you build**. Everything in the should-be that already exists is not work; everything in the as-is that does not change is not work. A scope statement that lists the should-be map invites the customer to believe every box is a deliverable, and the first status meeting discovers that half of them are already running.

The "smallest version" phrase is doing real work too. A should-be map that redesigns the whole process produces a delta nobody can deliver in a pilot, and it defers the moment of evidence — which F5.1.1 ranked as a criterion for a reason.

### Reversibility as a mapping output

The delta has one property that belongs on the map itself: **which parts of it can be undone.** Some changes are configurations that can be switched back. Others are irreversible — a retired process, a redeployed team, a decommissioned spreadsheet that held the only copy of something.

| Delta element | Reversibility | Consequence for sequencing |
|---|---|---|
| A new field, capture or step | Reversible | Safe to trial |
| A changed approval threshold | Reversible with an instruction | Trial needs a written fallback |
| A retired system or spreadsheet | **Not reversible** | Must not be in the pilot's critical path until the data is migrated and verified |
| A changed reporting line | Not reversible in practice | Belongs after the pilot, not in it |

Marking this on the map costs one column and prevents the failure mode where a pilot's success depends on a step nobody can put back.

### The map is a communication instrument, not an analysis artefact

A final note on form. The map is shown to the people whose work it describes, and two conventions make that conversation productive rather than defensive:

**Draw the work, not the people.** A box that says "Approval (Manager)" invites a discussion about a person; a box that says "Approval step, 1.5 days average wait, 4% rework" invites a discussion about the process. The second is answerable.

**Put the time on the arrows, and the work in the boxes.** Then the map's most visible feature is the waiting, which is nobody's fault and everybody's cost. A map that visibly blames a step gets defended; a map that visibly shows elapsed time gets questioned.

### From Constraint to Opportunity

Given a constraint and a delta, the opportunity can be framed at three sizes, and choosing deliberately is part of the craft:

| Size | What it claims | When it is right |
|---|---|---|
| **Relieve** | Remove the waiting or the rework, keeping the process | The constraint is an artefact of batching or handoff |
| **Reroute** | Send fewer items through the constraint | The decision rule is over-applied |
| **Replace** | Change what the process is for | The constraint is a consequence of the process's purpose |

The temptation is always to frame at the third size, because it is the most impressive. The discipline is to frame at the smallest size that moves the measurable outcome, and to say why the larger one is not necessary yet. A customer who is offered relief and gets it will accept a second conversation about rerouting. A customer who is offered replacement, and receives a reorganisation they did not ask for, will not.

> **Frame the smallest change that moves the number. Ambition that cannot be delivered in a first engagement is spent on the second one, which will not happen.**

### The one that matters

> **The map exists to locate the cost, and the cost is almost always in the gaps between the boxes.**

Six tidy steps and forty minutes of work inside fifteen days is the ordinary shape of an enterprise process, and it is invisible to a diagram of activity. Once the gaps are drawn, the conversation stops being about effort — which belongs to the people doing the work and is therefore defended — and becomes about elapsed time, which belongs to the customer and is therefore negotiable.

That is the same move this programme has made throughout: **put the number where the argument is, and let the argument change.** In F4 it was a percentile instead of a mean; here it is a duration on an arrow instead of a box.

### Closing — What to Think About Before F5.1.3

Three questions:

1. Process time and lead time are two clocks. Why does the ratio between them matter more than either one alone?
2. Every handoff is a translation and every translation loses something. How does that single sentence explain most "carelessness" in enterprise processes?
3. Three maps exist: as-is, should-be, and delta. Which one is the scope, and why does listing the should-be map as scope invite scope arguments?

Before F5.1.3 — Success Criteria and Scope — think about this: the delta becomes a scoped commitment with written success criteria, a deferral register, and a definition of "done" that the customer agreed to before anything was built.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "What's the difference between process time and lead time? They sound the same."
> **Purpose:** Explain process time vs lead time using a restaurant analogy.
> **Duration:** ~2 min

Think of it this way. You order a meal at a restaurant. There are two clocks running.

**Process time** is the time the kitchen spends actually cooking. The chef starts the sauce at 6:10, the waiter delivers at 6:35. That's 25 minutes of human work — chopping, sautéing, plating. This is what the kitchen staff feel: they're working, they're busy, they can describe every step.

**Lead time** is the time from when you placed the order to when you're eating it. You ordered at 6:02, you're eating at 6:37. That's 35 minutes — but only 25 of those were cooking. The other 10 minutes are: waiting for the waiter to take your order, waiting for the ticket to reach the kitchen, waiting for the server to pick it up, waiting for it to come to your table. This is what you feel as the customer: you don't care about the chopping. You care about the whole elapsed interval from "I'm hungry" to "I'm eating."

Now imagine a restaurant that proudly reports "we reduced our cooking time from 30 minutes to 15!" — and the customer still waits 45 minutes because the order tickets pile up in a queue before the kitchen, or the waiter takes 10 minutes to deliver the plate. The customer won't notice the improvement. The process time halved, but the lead time stayed the same. That's the corollary rule: **a change that halves process time and leaves lead time untouched is a change the customer will not notice.**

And the four things a process map must show — steps, handoffs, waits, exceptions — are the restaurant version: steps are the cooking actions; handoffs are where the ticket passes from waiter to chef to server; waits are the queue time and the delivery time; exceptions are the "the sauce is broken, we're starting over" loop that sends the dish back to the stove. The exception loop is the one everyone describes as "not normal" but which costs the most — because when the sauce breaks, you're not just redoing one thing, you're redoing the whole 25 minutes of work, and the customer's lead time doubles.

So: process time is what the people doing the work feel. Lead time is what the customer, the manager, and the money feel. The ratio between them is the diagnosis. And most process maps show the steps — the cooking — and draw the arrows, but never put the waiting on the arrows. The map looks correct. Everyone agrees with it. And it's useless, because the cost was never in the boxes.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** "Can you show me a real example of a process map that located the constraint nobody else saw?
> **Purpose:** Concrete examples of process-mapping disciplines in practice.
> **duration:** ~2 min

Here are three examples of process mapping, and what each teaches.

**Example 1: The constraint that was a request-rate limit.** A platform team observed that throughput was capped and assumed it was a machine capacity problem. They mapped the process and found the work itself took only a few minutes. The queue never drained. Following the four-step procedure, they asked question 4 — "what would raise this stage's capacity?" — and found the answer was not "process faster" but "stop sending this there." The constraint was a request-rate limit imposed by an upstream system, not machine capacity. The fix was to send fewer items through the constraint by changing a decision rule, not to process each item faster. The lesson: the useful answer is often "stop sending it there" rather than "process it faster," and that is a design change to the process, not to the software.

**Example 2: The batch nobody could explain.** A logistics team mapped a monthly reconciliation process. The waits on the map showed 3 days between two handoffs. The team asked whose constraint that batch protected. The manager said it was "to ensure consistency." But following the mapping question — "what would they need for a smaller batch to be acceptable?" — the answer was a daily automated summary, which was already possible with existing data. The batch was protecting the manager's preference for a single sitting, not any real constraint. The fix was a daily smaller batch with the same consistency, cutting the lead time by 80%. The lesson: a wait you cannot attribute is a finding, not a gap in the map. Batching is a rational response to someone's constraint — find whose constraint it is.

**Example 3: The map that showed the re-keying.** A financial services team mapped a report-generation process. The map showed a system producing a report, then a human copying numbers into another system for further processing. The map drew one arrow, but the improvement options differ completely for each: the first step (system produces report) was automatic and trusted — "leave it alone"; the second step (human copies numbers) was manual inside a system — "reduce the interaction cost." The team discovered that the copying was the real cost, introduced at the handoff between the two systems. Fixing the integration — having the second system read directly from the first — removed the re-keying entirely. The lesson: every handoff is a translation, and every translation loses something. The defect is introduced at the interface and discovered at the end.

The pattern in all three: the map did not produce better documents. It produced a reference point against which the process could be judged — and once the gaps were drawn, the conversation stopped being about effort (defended by the people doing the work) and became about elapsed time (owned by the customer and therefore negotiable).

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What's the difference between process time and lead time? They sound the same." | After Opening — before "Where the Time Actually Lives" | Alt 1: Analogy |
| 2 | "Can you show me a real example of a process map that located the constraint nobody else saw?" | After "Where the map stops: the system boundary" — before "The Constraint, and the Delta" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
