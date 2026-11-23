---
title: FDE-F5.2.2 — Scope, Objections and Change Control — Tutor Script
lesson_id: FDE-F5.2.2
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 2
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 11, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.2.2_Scope-Objections-and-Change-Control.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F5.2.2: Scope, Objections and Change Control

> **What this script does:** Voice tutor teaching F D E Strand F5, Unit 11, Lesson 2 — Scope, Objections and Change Control. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Change Nobody Recorded

A customer's operations lead asks, in a weekly call, for one small thing: the export should include the customer's own reference number as well as the system's.

It is a reasonable request. It is small. The engineer on the call says yes, because saying no to a one-field change would be absurd, and because the alternative is a conversation about process that will take longer than the change.

Nothing is written down. The field is added. It takes half a day, which is not the problem.

The problem arrives six weeks later, in three instalments. The field turns out to be populated inconsistently on legacy records, so it needs a backfill, which needs a data decision, which needs the customer's finance team. The export format changes, which breaks a downstream reconciliation the customer never mentioned because nobody asked what consumed the export. And the original schedule, which had slack for exactly nothing, now has a half-day of unplanned work in a week that had none.

At the close, the customer's project manager says the delivery was late. The delivery team says a change was made. The change request does not exist, so the discussion is about memory, and memory favours the person who was not asked to do the work.

> **The size of a change is not the size of the field. It is the size of everything the field touches, and nobody knows that at the moment of the nod.**

[BRANCH: "What's the difference between a position and an interest?"]
→ Alternative 1: Analogy

### An Objection Is a Position Over an Interest

Almost every objection arrives as a **position** — a statement of what the objector wants — and almost every position is a stand-in for an **interest** — the thing they are protecting. Responding to the position produces argument; responding to the interest produces a solution.

| Position, as stated | Interest, often unstated |
|---|---|
| "This will never work with our data quality." | "I will be blamed when it fails, and I have no way to stop it once it is live." |
| "We need this in the existing system, not a new one." | "My team cannot absorb another tool, and I cannot justify the headcount." |
| "The pilot should be the whole organisation, not one team." | "A small pilot will be ignored, and I have staked my credibility on this mattering." |
| "We already have a report that does this." | "This looks like a judgement on the work I have been doing." |
| "It has to be auditable down to the individual action." | "I have an obligation I cannot discharge under the current design, and I am accountable for it." |

The fifth row is the important one to recognise, because it is the objection that **is correct** and is frequently heard as obstruction. A position that names an obligation is usually grounded in an instrument — a statute, a regulator's direction, an internal policy — and F5.1.1's discipline applies: trace it to its instrument before deciding whether it can be accommodated. Frequently it is cheaper than it sounds, and occasionally it is the whole point.

### Three kinds of objection, three different moves

Not all objections are the same kind, and treating one as another wastes the conversation:

| Kind | What it is | The move |
|---|---|---|
| **Factual** | A claim about the world that is wrong, or right | Test it — concede immediately if right, produce the evidence if wrong |
| **Interest** | A concern for something the objector is protecting | Find the smallest accommodation that protects it |
| **Authority** | A constraint imposed on the objector from elsewhere | Trace the instrument; treat as a requirement, not an opinion |

The diagnostic is the follow-up question: **"what would have to be true for this to be acceptable to you?"** A factual objection answers with a test. An interest objection answers with a condition — usually a smaller one than the original position suggested. An authority objection answers by naming who imposed it.

The fourth category is not an objection at all, and confusing it with one is expensive:

| Not an objection | What it actually is |
|---|---|
| Silence in the meeting, then resistance in private | An unstated interest, usually about consequences for the objector |
| A question asked repeatedly | A concern that has not been answered, regardless of how many times it has been addressed |
| Escalation to a sponsor without a conversation | A stake the delivery has not recognised, raised where it will be heard |

Repeated questions are the most common and the most misinterpreted. They are not a sign that the objector did not listen; they are a sign that nothing said so far addressed the thing they are worried about. **Answer the worry, not the question.**

### The tone is not the content

Objections arrive with heat, and the heat is usually about the objector's exposure rather than about the delivery. The professional response separates the two explicitly, in thought before in speech:

| Delivered as | Containing | Response |
|---|---|---|
| A sharp question in a group | A legitimate factual challenge | Answer it fully and in the group; the sharpness does not need addressing |
| A long list of concerns | Two real ones and eight rehearsed | Name the two, and say so: "there are two here that I think are load-bearing" |
| An absolute refusal | A specific condition | "If we did X, would that remove the objection?" |
| A personal criticism of the delivery team | Usually fear about accountability | Take it to the interest: "what happens for you if this fails?" |

That last question is uncomfortable and it is the one that works. It converts a dispute about competence into a conversation about exposure, which is the conversation the objector actually wants and cannot start.

### Concede fast on facts, refuse with a structure

If the objection is factually correct, say so immediately and completely, and then state what it changes. There is no version of this where delay helps.

A concession made early is a credibility deposit. A concession extracted after a defence is a defeat, and it is remembered as one — both by the objector and by everyone watching. What makes the early concession possible is F5.2.1's unverified list: a team that has already itemised what is not verified can concede an item without conceding the delivery.

A refusal that names only the boundary is heard as unwillingness. The professional refusal has four parts:

| Part | Content | Example |
|---|---|---|
| **The acknowledgement** | What the request is for, in the requester's terms | "You need the reference number because finance matches on it." |
| **The boundary** | What cannot be done, stated as a fact about the system rather than about willingness | "The export format is consumed by your reconciliation, so changing it changes that too." |
| **The alternative** | The smallest thing that serves the interest within the boundary | "We can add the field to the screen now, and put the export change in the next window with the format agreed first." |
| **The condition** | What would make the full request possible | "If the backfill can be done on legacy records, the export change fits next week." |

A refusal with all four parts is usually accepted, and the reason is not rhetorical. The requester's interest is served by the alternative, and the condition tells them what to do to get what they asked for. They leave with a path rather than a wall.

### The concession that should not be made

There is one category of request where the correct answer is no and the alternative is not available: **a change that removes the engagement's ability to produce evidence.** A request to skip the baseline measurement, to pilot without a real team, or to demonstrate on synthetic data and call it validated. These look like small accommodations and they empty the pilot of its purpose.

| Request | Why it is refused |
|---|---|
| "Let's skip the baseline, we know roughly what it is" | The outcome criterion becomes unfalsifiable, and the close becomes an assertion |
| "Use demo data for the pilot, it's faster" | The pilot then measures the demo, and adoption is untested |
| "Go live for everyone at once, skip the phased rollout" | No counterfactual, no rollback, and a failure is unrecoverable |
| "We can decide the success criteria at the end" | Every criterion will then be written to fit whatever happened |

The language matters here. These are not refusals on effort grounds, which invite negotiation about effort. They are refusals on **evidentiary** grounds: the change would make it impossible to know whether the engagement worked, including for the customer. That framing is almost always accepted, because no sponsor wants a pilot that proves nothing.

### Every change buys something or owes something

Capacity in a fixed engagement is finite. A change accepted consumes something, and there are only four things it can consume:

| What a change can consume | The symptom of consuming it unknowingly |
|---|---|
| **Time** | A date slips, and the reason is discovered late |
| **A feature already committed** | Something in the delta silently does not arrive |
| **Test coverage or validation** | A path ships unverified and is found by a user |
| **A dependency** | A team outside the engagement is now on the critical path |

The discipline is one sentence in the decision record: **"Accepting this displaces X."** If nothing can be named, either the change is genuinely free — occasionally true, for a configuration or a copy change — or the cost has not been found yet.

> **A change accepted without a named trade is a change whose cost will be discovered by someone else, later, without context.**

### The four fields of a decision

| Field | Why it is required |
|---|---|
| **What is being decided** | One sentence, in terms of behaviour, not of implementation |
| **Why now** | The interest and its urgency — without this, the decision cannot be revisited intelligently |
| **What it displaces** | The trade, named |
| **Who decides, and by when** | A person, a date, and what happens if the date passes |

The fourth field is the one that ends informal accommodation, because it makes the default explicit. A decision with no decider defaults to whoever is most available, which is usually the engineer on the call, who will say yes.

### The informal accommodation, and why it is the worst failure

The change in the hook failed for a reason worth naming precisely: **it was not that the change was wrong.** The reference number may well have been the right thing to build. It failed because it entered the plan through a channel with no record, so it could not be sequenced, resourced, or defended.

Three properties make informal accommodation uniquely destructive. It is invisible to planning — the work appears in no schedule, so its cost appears as slippage somewhere else, attributed to whatever else was in that week. It makes the boundary unfalsifiable — once one request was granted outside the process, every subsequent refusal is a preference rather than a rule. And it cannot be defended at close — the record shows the original scope and a missed date, and the change that caused the miss is in nobody's document.

The remedy is not rigidity. It is a single, cheap convention: **the answer to a change request is never "yes" in the moment — it is "yes, and here is the record".** A one-line entry in a change log, written in front of the requester, converts an accommodation into a decision, and the decision takes ninety seconds.

[BRANCH: "Can you show me a real example of a change that was accepted without a named trade?"]
→ Alternative 2: Examples

### Saying no without spending the relationship

The commercial reality is that a delivery team which refuses everything is not invited back, and one that accepts everything is not invited back in a different way. The sustainable position is a reputation for **a boundary that holds and a path that exists**:

| Practice | Effect |
|---|---|
| Refuse the request, not the interest | The requester leaves with a route, not a wall |
| Always name the trade out loud | The requester participates in the decision rather than receiving it |
| Keep the deferred register visible in every status note | Deferrals are seen as sequencing, not as refusal |
| Deliver one small request per cycle where possible | The relationship has evidence of flexibility, not just evidence of process |

### The boundary is a service to the customer

Scope control is often taught as self-protection — protecting the team from the customer. That framing produces the behaviour it predicts: rigid, adversarial, and eventually circumvented.

The better framing is that the boundary protects the **customer's evidence**. A pilot that absorbed every request would be late, testing too many things, and unable to say which change produced which result. The customer's interest is a bounded engagement that produces a measurement, not an unbounded one that produces activity.

> **You are not protecting your capacity from the customer. You are protecting the customer's ability to know whether it worked.**

### The one that matters

> **The answer to a change request is never "yes" in the moment. It is "yes, and here is the record".**

That convention is ninety seconds long and it converts the single most destructive failure in delivery into an ordinary decision. The hook's change may well have been the right thing to build; it failed because it could not be sequenced, defended, or even remembered — and none of that was a failure of engineering.

### Closing — What to Think About Before F5.2.3

Three questions:

1. An objection is a position over an interest. Why does responding to the position produce argument, while responding to the interest produces a solution?
2. The professional refusal has four parts. What are they, and why is a refusal with all four usually accepted?
3. Every change buys something or owes something. Name the four things a change can consume, and why "Accepting this displaces X" is the discipline.

**Next: F5.2.3 — Value Realization**, where the outcome criterion written in F5.1.3 finally gets measured, and the measurement is reported honestly even when it is inconvenient.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "What's the difference between a position and an interest? They sound the same."
> **Purpose:** Explain position vs interest using a negotiation analogy.
> **duration:** ~2 min

Think of it this way. You walk into a meeting with a customer who wants to add a new field to the export. That's a **position** — "add the reference number." But there's an interest underneath it, which you have to discover.

Now imagine the customer says: "We need the reference number because finance matches on it." That's a position. The interest is: "Finance needs to reconcile this data, and right now they have to do it by hand because we can't match on our own numbers." Respond to the position — "I won't add the field" — and you get an argument. Respond to the interest — "how can we help finance reconcile?" — and you might find a solution that doesn't involve the export at all. Maybe a mapping table, maybe a one-time backfill. The position was a stand-in for the interest.

There are three kinds of objections, and three different moves:

**Factual** — "This will never work with our data quality." That's a claim about the world. The move is to test it. If it's right, concede immediately — there's no version where delay helps. If it's wrong, produce the evidence. But here's the catch: this objection is often a stand-in for a fear. "I will be blamed when it fails, and I have no way to stop it once it's live." That's an interest.

**Interest** — "My team cannot absorb another tool." The move is to find the smallest accommodation that protects that interest — maybe a phased rollout, maybe a training session. Not the position — "we need this in the existing system" — but the interest underneath.

**Authority** — "It has to be auditable down to the individual action." That's an obligation imposed from elsewhere — a statute, a regulator, a policy. The move is to trace the instrument: which specific regulation? Is it a statute that can be satisfied by configuration, or an internal policy that's stricter than the law requires? Treat it as a requirement, not an opinion — because the objection is correct and is frequently heard as obstruction.

And the fourth category — the one that's not an objection at all: **repeated questions.** A customer asks the same question three times. They're not not listening. Nothing said so far addressed the thing they're worried about. Answer the worry, not the question.

The diagnostic question that surfaces all of this is: **"what would have to be true for this to be acceptable to you?"** A factual objection answers with a test. An interest objection answers with a condition — usually a smaller one than the position suggested. An authority objection answers by naming who imposed it.

So: respond to the position and you get an argument. Respond to the interest and you get a solution. And the fifth row — the objection that names an obligation — is the one that is correct and is frequently heard as obstruction. Trace it to its instrument before deciding whether it can be accommodated.

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "Can you show me a real example of a change that was accepted without a named trade?
> **purpose:** Concrete examples of change control disciplines in practice.
> **duration:** ~2 min

Here are three examples of change control, and what each teaches.

**Example 1: The one-field change that cost three weeks.** A customer's operations lead asked for one field on the export — a reference number. The engineer said yes in a weekly call. Nothing was written down. Six weeks later, the field was populated inconsistently on legacy records (needs a backfill), the export format change broke a downstream reconciliation nobody mentioned (needs the finance team), and the schedule had a half-day of unplanned work in a week that had none. The close: the customer says the delivery was late; the delivery team says a change was made; the change request doesn't exist. The lesson: **the size of a change is not the size of the field. It is the size of everything the field touches.** And the remedy is not rigidity — it's a one-line entry in a change log, written in front of the requester: "yes, and here is the record."

**Example 2: The concession that should not have been made.** A sponsor asked, "Let's skip the baseline — we know roughly what it is." The delivery team said yes, to keep the customer happy. The pilot ran. The outcome criterion — "reconciliation falls from two days to one" — became unfalsifiable, because there was no baseline. The customer later said, "it's faster than before, but was it our change or the new temp?" Nobody could answer. The lesson: **a change that removes the engagement's ability to produce evidence is refused on evidentiary grounds.** Skipping the baseline, using demo data, going live for everyone at once — these look like small accommodations, and they empty the pilot of its purpose. These are refusals on evidentiary grounds, not effort grounds. "The change would make it impossible to know whether the engagement worked, including for you." That framing is almost always accepted.

**Example 3: The refusal with four parts.** A finance team asked for a change to the export format. The delivery team refused — but not with a bare "no." They said: (acknowledgement) "You need the reference number because finance matches on it." (boundary) "The export format is consumed by your reconciliation, so changing it changes that too." (alternative) "We can add the field to the screen now, and put the export change in the next window with the format agreed first." (condition) "If the backfill can be done on legacy records, the export change fits next week." The finance lead accepted, because their interest was served by the alternative and they had a path to the full request. The lesson: **a refusal with all four parts is usually accepted**, because the requester's interest is served and the condition tells them what to do to get what they asked for. They leave with a path, not a wall.

The pattern in all three: the answer to a change request is never "yes" in the moment. It's "yes, and here is the record." And every accepted change buys something — time, a committed feature, validation, or a dependency. Name the trade, or the cost will be discovered by someone else, later, without context.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What's the difference between a position and an interest? They sound the same." | After Opening — before "An Objection Is a Position Over an Interest" | Alt 1: Analogy |
| 2 | "Can you show me a real example of a change that was accepted without a named trade?" | After "The informal accommodation, and why it is the worst failure" — before "Saying no without spending the relationship" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
