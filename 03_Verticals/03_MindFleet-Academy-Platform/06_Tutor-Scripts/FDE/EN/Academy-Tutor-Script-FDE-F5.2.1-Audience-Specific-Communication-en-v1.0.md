---
title: FDE-F5.2.1 — Audience-Specific Communication — Tutor Script
lesson_id: FDE-F5.2.1
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 1
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 11, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.2.1_Audience-Specific-Communication.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F5.2.1: Audience-Specific Communication

> **What this script does:** Voice tutor teaching F D E Strand F5, Unit 11, Lesson 1 — Audience-Specific Communication. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — One Slide, Three Different Briefings

A single status slide is shown in three rooms in one week. It says: *Core loop working end to end on real data. Two known gaps in reporting. Ready for a pilot team.*

**The sponsor hears "ready".** He has been waiting for a date. He repeats the word in a board conversation, without the sentence about reporting, because the sentence about reporting did not sound like a date.

**The operator hears "it will replace the thing I do".** Nobody said that. But "core loop working" in a room where the operator was not present, relayed by a manager who shortened it, becomes a rumour about redundancy — and the operator's cooperation during onboarding quietly changes.

**The engineer hears "two known gaps, and the pilot is soon".** She assumes the gaps are scheduled. They are not scheduled; they are discovered, listed, and now in nobody's plan, because the slide described a state and not a commitment.

Not one sentence on the slide was false. Each audience completed it with what it needed to hear, and the three completions were incompatible. The reconciliation, when it came, was not an argument about the truth — everyone still agreed on the slide — but about three separate expectations that had hardened in the absence of anything written for the person holding them.

> **The failure mode is not lying to one audience. It is telling one audience a true thing in a form that would be disputed by another, and doing it in three rooms with no record.**

[BRANCH: "What's the difference between telling the truth and telling a lie in communication?"]
→ Alternative 1: Analogy

### Four Audiences and the Question Each Is Asking

Every audience asks a version of "what does this mean for me", and the form differs enough that a single message will answer one and mislead three:

| Audience | The question they are actually asking | What answers it |
|---|---|---|
| **Sponsor** — holds the money and the risk | What will be different, by when, and what could stop it | The measured pain, the bounded change, the outcome criterion, the named risks |
| **Operator** — does the work | What changes in my day, and what happens when it goes wrong | The before-and-after of their own tasks, the exceptions, who to call |
| **Engineer** — builds and runs it | What must be true, what is unverified, what breaks | Contracts, invariants, the unverified list, the rollback |
| **Risk or compliance** — owns the obligation | What data, under which instrument, with what evidence | The data map, the instrument, the control, the record |

The sponsor's question is about **outcomes and confidence**. The operator's is about **their own day**, and it is astonishing how often a briefing about a new system never describes the operator's Tuesday — only the system's features. The engineer's is about **what is true**. The compliance question is about **what is owed, to whom, under what authority**.

A message aimed at the sponsor — outcome, date, risk — is heard by the operator as a statement about their future employment and by the engineer as a promise they did not make. A message aimed at the engineer — contracts and caveats — is heard by the sponsor as an admission that it is not ready.

### One fact set, four framings

The professional form is not four different stories. It is **one fact set, stated once, and four selections from it** — each selection true, each selection complete enough for its audience, none contradicting the others.

| Element of the fact set | Sponsor's selection | Operator's selection | Engineer's selection |
|---|---|---|---|
| The measured pain | The number, and what it costs per month | The task it happens in | The process step and its data source |
| The bounded change | What the pilot will and will not do | What they will do differently, and from when | The delta, with dependencies |
| What is verified | The evidence that exists | What they can rely on | The test that produced it |
| What is not verified | The risk, in consequence terms | "If this happens, do this and call this person" | The unverified list, with the check that would close it |
| What comes next | The decision being asked for | The date of their training | The next milestone and its gate |

The "what is not verified" row is the one that separates a briefing from a pitch. It appears in all three columns, phrased in each audience's consequence language — and the fact that it appears in all three is what makes the other rows credible.

### The three sins of consulting communication

| Sin | Its form | Why it is fatal |
|---|---|---|
| **The omni-message** | One document written to satisfy everyone | It is dense, unread, and answers nobody's actual question |
| **The compatible lie** | A different emphasis per room | The rooms eventually compare notes, and the comparison is unrecoverable |
| **The caveat flood** | Every statement hedged equally | Hedging everything signals that nothing is known, including the things that are |

The second is the one that destroys careers, and it is usually not intended. It arises because each audience's question feels like the important one in the moment. The remedy is structural: **write the fact set first, before knowing who you are briefing**, and then select. A speaker who has prepared the fact set cannot accidentally invent a fourth version in a room, because there is nothing in their head that is not on the page.

### Numbers behave differently in different rooms

A number carries different freight depending on who hears it, and a professional chooses the form deliberately:

| The same fact | Sponsor | Operator | Engineer |
|---|---|---|---|
| Reconciliation takes two person-days monthly | "Two person-days a month, every month, forever" | "The two days before month-end close" | "Two person-days, measured across three cycles, from the ledger export" |
| The system handles 100 requests per minute | "It holds under the load we expect" | "It stays fast even when everyone is on it" | "Bounded at 100 per minute, measured, not derived" |
| One path is unverified | "There is one open item, here is what it would cost if it bites" | "If grants fail, re-run this and call" | "Idempotency unverified; the check is X" |

Note that the engineer's version is the only one that would survive a technical challenge, and it is therefore the one to write first. **Draft for the most sceptical audience and select down.** Drafting for the sponsor and inflating upward is how a claim gets made that nobody can defend when the engineer is finally asked.

### The Cross-Audience Test

One test catches nearly all of this, and it is cheap:

> **No statement may be made to one audience that you would be unwilling to have read aloud in front of the others.**

This is not a rule about honesty in the abstract. It is a rule about a specific failure: the sentence that is defensible in one room and indefensible in another. "Pilot-ready" is defensible to a sponsor who knows what it means and indefensible to an engineer who knows which paths are unverified. "Two known gaps" is defensible in a build stand-up and indefensible in a board meeting without the word "scheduled".

The test's practical form is a single document — **the fact set** — which all four audiences have seen, at least in summary, and which every briefing is demonstrably a selection from. Then the test becomes checkable: any statement in any room that is not traceable to the fact set is either new information, in which case it goes into the fact set, or it is an invention.

What the test does not require: it does not require saying everything to everyone. A sponsor does not need the retry policy. The test concerns **consistency, not completeness**:

| Permitted | Not permitted |
|---|---|
| Selecting a subset of facts for each audience | Adding an emphasis that contradicts the fact set |
| Translating into each audience's consequence language | Translating into a stronger claim |
| Omitting detail that is irrelevant to the audience | Omitting the unverified list because it weakens the ask |
| Saying "I do not have that number here, and I will send it" | Estimating in the room and letting the estimate circulate as fact |

The fourth row is the one worth practising. An estimate offered in a meeting acquires a status it did not have when it left the speaker's mouth. The professional move is to give the number *and* its status in the same breath: "roughly a day, and that is an estimate from one observation, not a measurement."

### The four labels travel

F5.1.1's labels — FACT, READING, HYPOTHESIS, DECISION — are not an artefact of discovery. They are the communication instrument, and the discipline is that **labels travel with the claim wherever it goes**:

| Label | In a sponsor briefing | In an operator note | In an engineer's ticket |
|---|---|---|---|
| FACT | "Measured: two person-days a month" | "Two days before close, as now" | "Measured over three cycles; source: ledger export" |
| READING | "We read this as the approval threshold, and here is why" | "Probably the approval step that causes it" | "Inferred from three interviews; not instrumented" |
| HYPOTHESIS | "Our view, unconfirmed: the batch is unnecessary" | "We think this may go away; not yet established" | "Hypothesis; the check is one week of timestamps" |
| DECISION | "We have decided to pilot one territory" | "You will be doing this for one territory" | "Decided; scope fixed at one territory, this schema" |

A claim that arrives at the sponsor without its label will be repeated as a fact. That is not the sponsor's error; it is the briefer's, because the label was the part that made the claim honest and it was the part that got dropped for fluency.

### Saying We Do Not Know Without Losing the Room

"we do not know" is heard as "this is not under control" in most rooms, and the reason is that the sentence carries no information about the boundary. It does not say what is unknown, whether it matters, who is finding out, or by when. The remedy is not confidence; it is **structure**:

| The weak form | The structured form |
|---|---|
| "We are not sure about the numbers yet" | "The pain is measured at two person-days; the attribution to the approval step is a reading from three interviews, unconfirmed. One week of timestamps settles it, and it starts Monday." |
| "There could be issues with scale" | "We have measured one hundred requests per minute. We have not measured what happens at ten times that, because the path is not exercised yet. It is unverified, not unknown — the check exists." |
| "It should work with their data" | "It has run on real data from one territory. It has not run on data from a second, and the schema differs in one field we have not handled." |

Three properties make the structured form credible, and all three are absent from the weak form: **a boundary** (what exactly is unknown), **an assessment** (whether it matters, and to what), and **a next event** (the check, and when).

### The unverified list is a credential, not a confession

A briefer who brings a short, specific list of what is unverified, with a check for each item, is more trusted at the end of the meeting than one who claims nothing is outstanding. The reason is inferential: everyone in the room knows that a non-trivial delivery has open items, so a presenter with none is either not close enough to the work to know, or concealing.

| The list | What it signals |
|---|---|
| Empty | The presenter does not know their own system |
| Long, undifferentiated | Nothing has been triaged |
| Short, itemised, each with a check and an owner | The presenter knows what could fail and is watching it |
| Short, but missing the item the room already knows about | **Worse than empty** — the omission is now a credibility event |

The fourth row is the one to plan against. If a known gap is not on your list, the audience will conclude either that you do not know it, or that you were hoping they would not raise it. Both conclusions are worse than the gap.

### Two things never to do with a date

**Never give a date the evidence does not support to end a conversation.** The conversation ends, and the date becomes the plan, and the plan becomes the failure.

**Never refuse a date without offering a structure.** "I cannot give you a date" is heard as "there is no plan". The professional form is: what is committed (the milestone with its gate), what is not (the date, because it depends on a check that has not run), and what would make the date available (the check, its duration, its owner).

> **A date you cannot defend is a debt. The interest is paid in the meeting where you cannot explain the delay.**

### The one that matters

> **The sentence that is defensible in one room and indefensible in another is the whole risk, and it is almost always a sentence that got stronger in translation.**

Nothing in the hook was a lie. The slide was accurate, the sponsor's enthusiasm was reasonable, the manager's relay was a shortening, and the rumour was a listener completing a gap. Three incompatible expectations, and no moment at which anyone decided to mislead.

Write the fact set. Select from it. Keep the labels attached. Then the three rooms hold the same picture at different resolutions, which is what communication is for.

### Closing — What to Think About Before F5.2.2

Three questions:

1. Four audiences, four different questions. What are the four questions, and why does a single message answer one and mislead three?
2. The professional form is "one fact set, four selections." Why does writing the fact set first prevent inventing a fourth version in a room?
3. The cross-audience test forbids strengthening. What does it permit, and why is consistency not the same as completeness?

**Next: F5.2.2 — Scope, Objections and Change Control**, where the commitment meets a request to expand it, an objection that may be right, and a change that needs a decision rather than an accommodation.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "What's the difference between telling the truth and telling a lie in communication?"
> **Purpose:** Explain truth vs lie in communication using a restaurant analogy.
> **duration:** ~2 min

Think of it this way. You go to a restaurant with three people. You have one menu. Each person reads it differently.

**The sponsor — your investor — hears "open for business."** He wants a date: "When can I eat here?" He repeats "open for business" at the investor meeting, without the sentence about the kitchen being partially staffed. Why? Because "the kitchen is partially staffed" doesn't sound like a date. It sounds like a delay.

**The operator — the waiter — hears "this restaurant replaces waitstaff."** Nobody said that. But "open for business" in a room where the waiter was not present, relayed by a manager who shortened it, becomes a rumour about redundancy — and the waiter's cooperation during onboarding quietly changes. The waiter starts applying for other jobs.

**The engineer — the chef — hears "the kitchen has two known gaps, and opening is soon."** She assumes the gaps are scheduled — that someone ordered the missing equipment and it's coming. It isn't scheduled; it's discovered, listed, and now in nobody's plan.

Not one sentence on the menu was false. Each person completed it with what they needed to hear, and the three completions were incompatible. The reconciliation — when it comes — is not an argument about the menu. Everyone still agrees on the menu. It's an argument about three separate expectations that hardened in the absence of anything written for the person holding them.

Now here's the key: **the failure mode is not lying to one audience.** You didn't lie. The menu was accurate. **The failure mode is telling one audience a true thing in a form that would be disputed by another, and doing it in three rooms with no record.** "Open for business" is defensible to the investor who knows the menu and indefensible to the chef who knows the kitchen is partially staffed. "Two known gaps" is defensible in a kitchen stand-up and indefensible in an investor meeting without the word "scheduled."

And the three sins of consulting communication are the three ways communication breaks: **the omni-message** (one menu written to satisfy everyone — dense, unread, answers nobody's actual question); **the compatible lie** (a different emphasis per room — the rooms eventually compare notes, and the comparison is unrecoverable); and **the caveat flood** (every statement hedged equally — hedging everything signals that nothing is known, including the things that are).

The remedy is structural: **write the fact set first, before knowing who you are briefing.** Then select. A speaker who has prepared the fact set cannot accidentally invent a fourth version in a room, because there is nothing in their head that is not on the page.

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "Can you show me a real example of a fact set with four selections?
> **purpose:** Concrete examples of audience-specific communication in practice.
> **duration:** ~2 min

Here are three examples of how one fact set produces four selections, and what each teaches.

**Example 1: The throttling setting that was read as a capacity limit.** The platform team measured that a system handled 100 requests per minute. They reported that number to a sponsor, who read it as a capacity limit — "it holds 100 per minute, and that's all it can do." But the 100 was a throttling setting, not a measured capacity. When the same number was reported to the engineer with its measurement — "bounded at 100 per minute, measured, not derived" — the engineer knew it was a configuration choice that could be changed, not a physical limit. The lesson: **numbers behave differently in different rooms.** A number that carries its measurement survives a technical challenge; a number without it gets read as a capacity limit when it was a setting. Always give the number *and* its status.

**Example 2: The operator's Tuesday.** A delivery team briefed a new system at length — features, architecture, contracts, invariants. The operator asked, "What happens when I try to record a visit and the system is down?" The briefer had no answer. Nobody had described the operator's Tuesday. The fact set had a row for the operator: "what changes in my day, and what happens when it goes wrong." But the briefing had omitted it, because the briefing was aimed at the engineer. The operator's cooperation during onboarding quietly changed. The lesson: **the operator's question is about their own day, not the system's features.** A briefing that never describes the operator's Tuesday is answering the wrong question.

**Example 3: The unverified list that became a credential.** A team went to a sponsor with a short, itemised list of what was unverified — each item with a check and an owner. The sponsor later said, "I trusted that team more than any other, because they were the only ones who knew what could fail." Another team went to a sponsor with a longer list, undifferentiated, and the sponsor concluded that nothing had been triaged. The lesson: **the unverified list is a credential, not a confession.** A short, itemised list — each item with a check — signals that the presenter knows what could fail and is watching it. An empty list signals that the presenter does not know their own system. And a list missing the item the room already knows about is worse than empty — the omission becomes a credibility event.

The pattern in all three: the failure mode is not lying. It's telling one audience a true thing in a form that would be disputed by another. The fix is structural — **write the fact set first, select from it, keep the labels attached.** Then the three rooms hold the same picture at different resolutions.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What's the difference between telling the truth and telling a lie in communication?" | After Opening — before "Four Audiences and the Question Each Is Asking" | Alt 1: Analogy |
| 2 | "Can you show me a real example of a fact set with four selections?" | After "Numbers behave differently in different rooms" — before "The Cross-Audience Test" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
