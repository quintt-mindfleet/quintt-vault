---
title: FDE-F5.3.2 — Demonstration and Executive Narrative — Tutor Script
lesson_id: FDE-F5.3.2
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 2
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 12, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.3.2_Demonstration-and-Executive-Narrative.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F5.3.2: Demonstration and Executive Narrative

> **What this script does:** Voice tutor teaching F D E Strand F5, Unit 12, Lesson 2 — Demonstration and Executive Narrative. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Perfect Demo That Decided Nothing

Two demonstrations, in the same week, to two similar customers.

**The first was flawless.** Every feature worked: dashboards, filters, exports, permissions, the mobile view. Nothing hesitated, nothing errored, and the twenty-five minutes were dense with capability. At the end the sponsor said it looked very impressive, asked a question about integration that was answered well, and thanked the team. No decision followed. Six weeks later the initiative was still "being considered", and the team could not say what had gone wrong, because nothing had.

**The second broke.** Four minutes in, the system returned an error on the second step. The presenter stopped, said what had happened, showed the recording of the same path working, explained what the error indicated and what it did not, and then asked whether the room would prefer to continue on the recording or retry once. They continued on the recording. At the end, the sponsor asked a sharper question than either had prepared for — and a decision was made in the room.

The difference was not luck and it was not charm. The second demonstration had been **built as an argument**: it showed the customer's own problem, the moment at which the work changed, and the evidence that the change was real. Its failure was survivable because the argument did not depend on every frame working. The first had been built as a **tour**, and a tour has nothing to say when its exhibits are not the point.

> **The question is not "what can this do". It is "what should this room decide, and what does it need to see in order to decide it".**

[BRANCH: "What's the difference between a demonstration and a tour?"]
→ Alternative 1: Analogy

### A Demonstration Is an Argument

A demonstration that produces a decision has five parts, in this order, and the first is not the software:

| Move | Content | Typical length |
|---|---|---|
| **1. Their problem, in their words** | The measured pain, quoted from discovery, stated before anything is shown | 2 minutes |
| **2. The moment it changes** | One path, one task, before and after, performed | 5 minutes |
| **3. The evidence that it is real** | The measurement, the version, the check — not an assertion that it works | 3 minutes |
| **4. The boundary** | What is not done, what is unverified, what was deferred | 3 minutes |
| **5. The decision** | The specific thing you are asking the room to decide, and by when | 2 minutes |

Move four is the one that most presenters omit, and omitting it is what makes move five impossible. A room that has not been told what does not work cannot weigh the decision, and will protect itself by postponing it. **The boundary is what makes the ask answerable.**

Move five is the one most often left implicit, and an implicit ask is not an ask. "We'd love your thoughts" produces thoughts. "We are asking you to approve a second team for eight weeks, decided by Friday, so the pilot can cover two territories in the same window" produces a decision or a reason.

### The path, chosen for the argument

The demonstration path is chosen for what it proves, not for what it contains. Three rules:

| Rule | Reason |
|---|---|
| **One path, one task, one person** | A tour of five features shows five things and argues nothing; one task done end to end is an argument |
| **The exception included** | The happy path alone says nothing about whether it survives real work; one exception, handled, is worth ten features |
| **Their data, or the closest lawful approximation** | The room recognises their own values; synthetic data reads as a prototype, because it is one |

The second rule deserves emphasis because it is counter-intuitive under pressure. The instinct is to show only what works smoothly. But a sponsor's real question is not "does the good case work" — they assume it does — but **"what happens when it does not"**. An exception demonstrated, with its path and its message, answers the question that would otherwise be asked as an objection and left unresolved.

The third rule has a constraint that this programme treats as absolute: **demonstrate only on data you are permitted to use.** Where the platform is not cleared for real personal data, the demonstration uses synthetic data and says so in the first sentence. Presenting synthetic data as though it were real is not a demonstration technique; it is a false statement about what has been validated, and it is the one error in this chapter that cannot be recovered from.

### The demonstration is not the validation

A distinction worth stating explicitly, because conflating them causes the most common overclaim in this work. F5.3.1 established what is verified. The demonstration shows a subset of that, chosen for the argument. **A demonstration is therefore evidence of a path, not of a system** — and the correct language is "this path is verified on build X" rather than "the system works".

| The room asks | The honest answer |
|---|---|
| "Does it work?" | "This path does, on this build, verified on this date. Two others are on the unverified list, and here they are." |
| "Will it work for us?" | "It has run on data of this shape, at this volume. Your volume is different and that is a measurement we have not taken." |
| "Is it finished?" | "It is ready for the decision in front of you. It is not finished, and here is what is not built." |

Each answer is shorter than the alternative and each one costs the presenter something in the moment. All three earn the room's trust, which is the only currency a second meeting is bought with.

### Rehearse the questions, not the slides

Slides rehearse themselves; questions do not. The preparation that matters is a written list of the eight to twelve questions the room is likely to ask, each with a prepared answer, and a rehearsal in which someone hostile plays the room. The questions cluster, and the clusters are predictable:

| Cluster | The form it takes | What the answer needs |
|---|---|---|
| **Value** | "What is this actually worth to us?" | F5.2.3's forms, with the one you can defend and its bounds |
| **Cost and scale** | "What would it take to do this for the whole organisation?" | A shape, not a price: what changes, what the next increment contains |
| **Risk** | "What happens if it fails / who is accountable?" | The rollback, the unverified list, the named owner |
| **Attribution** | "How do we know this is because of the system?" | The counterfactual, or the honest statement that it is not separable |
| **Commitment** | "What are you asking us for, exactly?" | Move five, said in one sentence |
| **Comparison** | "Why not just buy something?" | The constraint-specific argument, not a feature comparison |

The last is the one teams improvise badly. The answer is not that the product is better; it is that **the constraint being addressed is specific to this customer's process**, and a general product addresses the general case. That argument is only available if F5.1.2's mapping was done.

### The Narrative That Survives a Question

An executive narrative is not a deck. It is a structure so simple that it can be delivered without one, and the structure is five sentences:

| # | Sentence | Its job |
|---|---|---|
| 1 | The cost, measured, in their language | Establishes that this is about them |
| 2 | What we changed, bounded | Establishes the size of the claim |
| 3 | What the change produced, with its evidence | Establishes that the claim is real |
| 4 | What remains open, and what it would take | Establishes that the presenter knows the boundary |
| 5 | The decision, dated | Establishes what happens next |

A deck can carry these five sentences across twenty slides or one. The failure mode is a deck with forty slides and no sentence three, which is the shape of a demonstration that decides nothing: it has content, and no claim.

### The number, and where it sits in the sentence

The measured number belongs in sentence one and sentence three, and it should appear **once in each place, in the same form**. A narrative that opens with "two person-days a month" and closes with "a thirty per cent efficiency gain" has changed units mid-argument, and the audience will notice the change even if they cannot articulate what is wrong with it.

| Weak | Strong |
|---|---|
| "Significant efficiency gains across the process" | "Reconciliation falls from two person-days a month to under half a day" |
| "Improved data quality" | "Records requiring manual correction fell from 11% to 2% over six weeks" |
| "Better visibility for managers" | "The manager's daily count is available at 09:00 instead of the following Monday" |

The strong forms share a property: they can be **checked by someone who was not in the room**, which is the same test F5.1.3 applied to the definition of done.

### The executive's actual question

Sponsors do not ask "does this work". They ask a version of a different question, and answering the wrong one is why so many good demonstrations produce no decision:

| What they are weighing | What the narrative must supply |
|---|---|
| "If I back this and it fails, what happens to me?" | The rollback, the bounded scope, the named risk, and the fact that success is measurable |
| "If I back this and it succeeds, what do I get?" | The outcome criterion, with its window |
| "What am I committing to now, versus later?" | The decision in front of them, and the deferral register |
| "Who else knows about this?" | The stakeholders briefed, and what each has been told |

The first row is the one that decides most initiatives, and it is almost never addressed explicitly. A sponsor who is told, in plain terms, what a failure would look like, what it would cost, and how it would be recovered from, is a sponsor who can say yes — because the downside has been bounded for them.

> **A sponsor does not need to be persuaded that the work is good. They need to be able to defend the decision to someone who was not in the room.**

### Rehearse the hostile version

The most useful preparation is one rehearsal in which a colleague argues the opposite case as hard as they can. Not to be ready with a rebuttal — to discover which parts of the argument are actually load-bearing. Two outcomes are possible and both are useful. **The argument survives.** You now know which sentence to lead with, because it is the one that was attacked and held. **The argument does not survive.** You have found, in a room with a colleague, what a sponsor would have found in a room with a board.

[BRANCH: "Can you show me a real example of a demonstration that broke but won the room?"]
→ Alternative 2: Examples

### When It Breaks in the Room

The single most valuable preparation in this chapter is one sentence, decided in advance, to be said when something breaks:

> **"That isn't working the way I expected. Here is what it means, here is what it does not mean, and here is how I'd like to proceed."**

Three properties make it work, and none of them is available if the sentence is composed at the moment of failure. It names the situation without catastrophising. It bounds the meaning — saying what the failure does *not* mean is what stops the room from generalising it. And it returns agency.

The three prohibitions:

| Prohibition | Why |
|---|---|
| **Do not debug live for more than a minute** | The room is not watching a repair; it is watching a person become unavailable |
| **Do not blame the venue, the network or the demo gods** | It is heard as "I did not prepare", which is the one thing that may also be true |
| **Do not improvise an explanation for behaviour you do not understand** | A wrong explanation, in front of a sponsor, is worse than the failure, and it will be repeated as fact |

The third is the one that damages careers. An invented cause — "that's just the cache warming up" — becomes part of the room's understanding, and it is wrong, and it will be repeated to someone who acts on it.

### The fallback, prepared as part of the demonstration

A fallback is not a backup plan for the presentation; it is part of the presentation's construction:

| Fallback | When it applies | Its cost |
|---|---|---|
| **A recording of the same path** | The environment is unavailable or slow | None, if it was recorded on the build you are demonstrating; a great deal, if it was not |
| **A second environment** | A configuration-specific failure | Setup time; requires the path to have been walked there |
| **A static walkthrough with real artefacts** | The system is unrecoverable in the session | The room sees a description rather than the thing |
| **Reschedule with a reason** | The failure undermines the path's evidence | A date, and a small loss of confidence, honestly earned |

The first is the most valuable and the most frequently done wrong. **A recording is evidence only if it was made on the build being demonstrated, and if that is stated.** A recording of last week's build shown this week, without saying so, is the same category of error as presenting synthetic data as real.

### What the room remembers

A demonstration that breaks and is handled with composure and specificity is remembered **better** than one that runs perfectly, and the memory is of competence rather than of the defect. The room has just watched the presenter respond to a real problem, which is the closest available proxy for how they will respond to one after the contract is signed.

What is remembered is not the error. It is whether the person appeared to know what their own system was doing.

> **A room forgives a break. It does not forgive an uncertainty about whether the presenter understands the system they are selling.**

### The one that matters

> **A sponsor does not need to be persuaded that the work is good. They need to be able to defend the decision to someone who was not in the room.**

The perfect demo in the hook failed at nothing and decided nothing, because it had been built to display rather than to argue. The broken one won the room because the argument did not depend on every frame working, and because the presenter visibly knew what their own system was doing.

### Closing — What to Think About Before F5.3.3

Three questions:

1. A demonstration is an argument, not a tour. What are the five moves, and why is the boundary the one that makes the ask answerable?
2. The path is chosen for what it proves. Why is including one exception worth ten features?
3. What is the pre-decided failure sentence, and why must the fallback recording be made on the build being demonstrated?

**Next: F5.3.3 — Handover and Retrospective**, where the system, its evidence and its open items pass to the people who will run it, and the engagement is closed in a form that makes the next one possible.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "What's the difference between a demonstration and a tour? They sound the same."
> **Purpose:** Explain demonstration vs tour using a museum analogy.
> **duration:** ~2 min

Think of it this way. There are two ways to show someone a museum.

**A tour** is a walk through every gallery. "Here's the Renaissance room. Here's the Impressionist room. Here's the modern wing." The guide knows everything, the paintings are beautiful, the visitor is impressed. But at the end, the visitor asks: "so what does this mean to me?" And the guide has nothing to say, because the exhibits were not the point of anything. The visitor leaves with an impression, not a decision.

**A demonstration** is an argument. It's a guide who says: "You told me you needed to find your way from the entrance to the vault. Here is the path — before, when it took fifteen days, and after, when it takes one." The guide shows you one path, end to end. One task. And then the guide says: "Here is what's unfinished, here is what's unverified, and here is what I'm asking you to decide by Friday." That's a decision, not an impression.

Now the key contrast. In the hook, the first demo was a flawless tour — twenty-five minutes of every feature, nothing errored, everyone impressed, and no decision followed. The second demo broke at minute four — the system returned an error — and the presenter stopped, said what happened, showed a recording, explained what it meant and did not mean, and asked the room whether to continue on the recording or retry. They continued on the recording. And a decision was made in the room.

The difference was not luck. The second demonstration had been built as an argument: the customer's own problem, the moment it changed, and the evidence it was real. Its failure was survivable, because the argument did not depend on every frame working. The first had been built as a tour, and a tour has nothing to say when its exhibits are not the point.

And here's the subtlety: **a demonstration is not the validation.** F5.3.1 established what is verified. The demonstration shows a subset of that, chosen for the argument. So the correct language is "this path is verified on build X" rather than "the system works." A demonstration is evidence of a path, not of a system.

The five moves are: their problem in their words; the moment it changes; the evidence it's real; the boundary; the decision. Move four — the boundary — is the one that makes the ask answerable, because a room that has not been told what does not work cannot weigh the decision.

So: a tour displays. A demonstration argues. And the boundary is what makes the argument answerable.

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "Can you show me a real example of a demonstration that broke but won the room?
> **purpose:** Concrete examples of demonstration disciplines in practice.
> **duration:** ~2 min

Here are three examples of demonstrations, and what each teaches.

**Example 1: The flawless tour that decided nothing.** A delivery team demonstrated a platform: dashboards, filters, exports, permissions, mobile view. Everything worked. Nothing errored. The sponsor said "very impressive", asked about integration, thanked the team. Six weeks later the initiative was still "being considered." The team could not say what went wrong, because nothing had. The lesson: **a tour of five features shows five things and argues nothing.** The demonstration had no boundary and no ask — no move four and no move five. A room that has not been told what does not work cannot weigh the decision, and will protect itself by postponing it.

**Example 2: The broken demo that won the room.** Four minutes in, the system returned an error on the second step. The presenter stopped, said what had happened, showed the recording of the same path working, explained what the error indicated and what it did not, and asked whether the room preferred to continue on the recording or retry once. They continued on the recording. At the end, the sponsor asked a sharper question than either had prepared for — and a decision was made in the room. The lesson: **the failure sentence is prepared in advance.** "That isn't working the way I expected. Here is what it means, here is what it does not mean, and here is how I'd like to proceed." That sentence names the situation without catastrophising, bounds the meaning, and returns agency. And the fallback — a recording — was evidence only because it was recorded on the build being demonstrated, and that was stated.

**Example 3: The number in one form.** A team opened a narrative with "two person-days a month" and closed with "a thirty per cent efficiency gain." The audience noticed the change in units even if they could not articulate what was wrong. The rewrite: "Reconciliation falls from two person-days a month to under half a day" — one number, one form, in sentence one and sentence three. The lesson: **the strong forms can be checked by someone who was not in the room.** A narrative whose claims cannot be checked is a narrative that will be believed until someone tries. And the executive's actual question is not "does this work" — it's "if I back this and it fails, what happens to me?" The first row is the one that decides most initiatives, and it is almost never addressed explicitly.

The pattern in all three: a sponsor does not need to be persuaded that the work is good. They need to be able to defend the decision to someone who was not in the room. The five moves make the argument portable; the numbers in a single form survive being repeated; the boundary prevents a later contradiction; and the failure sentence means the presenter is never the least informed person in the room about their own system.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What's the difference between a demonstration and a tour? They sound the same." | After Opening — before "A Demonstration Is an Argument" | Alt 1: Analogy |
| 2 | "Can you show me a real example of a demonstration that broke but won the room?" | After "Rehearse the hostile version" — before "When It Breaks in the Room" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
