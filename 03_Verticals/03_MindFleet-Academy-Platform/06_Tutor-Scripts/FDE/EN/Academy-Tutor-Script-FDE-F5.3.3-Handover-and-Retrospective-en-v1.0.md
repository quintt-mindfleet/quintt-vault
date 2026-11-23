---
title: FDE-F5.3.3 — Handover and Retrospective — Tutor Script
lesson_id: FDE-F5.3.3
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 3
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 12, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.3.3_Handover-and-Retrospective.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F5.3.3: Handover and Retrospective

> **What this script does:** Voice tutor teaching F D E Strand F5, Unit 12, Lesson 3 — Handover and Retrospective. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Configuration Nobody Could Explain

Eleven months after a successful handover, an engineer tidying a configuration file finds a setting that looks wrong. A retry limit is set to one on a particular path, where everything else allows three. It is inconsistent, it is undocumented, and it is slowing down a workflow that everyone complains about. She fixes it, sensibly, and the change goes out with the weekly release.

That path handles one operation twice, and it is not idempotent. With a retry limit of three, the timeout case now produces a duplicate record for roughly one in four hundred attempts. Nobody notices for six weeks, until a reconciliation shows more entries than there were transactions.

The setting was correct. It was correct because, during the pilot, someone had watched that exact path duplicate a record and had bounded the retries to prevent it — and had written the fix in a commit message, in a sentence that said what the change did and not why the constraint existed. The engineer who removed it had no way to know. She was not careless; she was **uninformed by a handover that transferred access and not reasoning**.

Three facts about this failure deserve to be kept together. **The handover was complete by its own criteria.** Access was granted, the runbook was delivered, the repository was transferred, the team was trained for two days. Every checklist item was ticked. **The information that mattered was never in a document.** It existed as an incident, a constraint, and a one-line commit. Two of those three had vanished. **The failure has no villain.** The engineer acted correctly on the information available. The gap is structural — and it is the subject of this chapter.

> **Everything that was decided for a reason that is not written down will eventually be undone, by someone competent, in good faith.**

[BRANCH: "What's the difference between a handover and a transfer?"]
→ Alternative 1: Analogy

### Four Things Transfer, and One Usually Does Not

A handover that leaves the receiving team genuinely able to operate has four components, and their transfer difficulty ascends steeply:

| Component | What it is | Difficulty |
|---|---|---|
| **Access** | Credentials, repositories, environments, permissions | Mechanical, verifiable |
| **Procedure** | The runbook: what to do, how to check, how to restore | Moderate; checkable by rehearsal |
| **Evidence** | What was validated, on which build, and what remains unverified | Moderate; exists if F5.3.1 was done |
| **Reasoning** | Why the system is shaped as it is, and what was rejected | Hard; almost never transferred |

The first three are artefacts. The fourth is a **body of decisions with their reasons**, and it is the one that disappears, because it lived in the heads of people who are leaving and in the conversations that produced it.

### The why register

The instrument for the fourth component is a document that is not a runbook. Call it the why register: one row per decision that a future engineer could reasonably reverse.

| Column | Content | Example |
|---|---|---|
| **The decision** | What is the case now | "Retries on the grant path are limited to one" |
| **The reason** | What happens otherwise, specifically | "The operation is not idempotent; retries produce duplicate grants" |
| **The evidence** | How it was established | "Observed during the pilot; duplicate records in the recovery run" |
| **What would change it** | The condition under which to revisit | "Making the operation idempotent, with a test that performs it twice" |
| **What it costs** | The price of keeping it | "Slower recovery on genuine timeouts; one retry only" |

The fourth column is what makes this a professional instrument rather than a set of annotations. A decision recorded with "no reason to revisit" is folklore and will be treated as such. A decision recorded with **what would change it** gives the future engineer a legitimate way to make the change — and, crucially, tells them what to do first.

The fifth column exists because the reverse failure is just as common: a constraint preserved long after its cost stopped being worth paying, because nobody knew it was a trade. **Recording the cost is what allows a future engineer to decide the trade is no longer worth it, rather than simply not knowing there was one.**

### The owner test

The blunt instrument for whether a handover has actually landed is one question per component:

> **Who is woken at three in the morning if this breaks?**

If the answer is anyone on the delivery team, or a shared inbox, or "the vendor", the component has not been handed over — it has been loaned. This is uncomfortable and it is the correct standard, because the entire purpose of the handover is to make the delivery team removable.

Two refinements worth stating, because both are frequently assumed and both are frequently false: "The receiving team knows to escalate to us" — is the escalation written, with the trigger condition and the response time? And "They have the access they need" — has a named person on the receiving team performed each operation, unassisted, once? The second is a rehearsal, not a checklist. Access that has been granted and access that has been exercised are different things, and the second is what the runbook was for.

### The unverified list travels first

Of everything that crosses the boundary, the single most valuable item is F5.3.1's unverified list. It is also the one most likely to be dropped, because it reads like an admission at the moment of closure.

The professional handling is to make it the first section of the handover, and to frame it as what it is: **the list of things the receiving team should know before they trust the system on a quiet afternoon.**

| On the unverified list | Why the receiver needs it |
|---|---|
| A path works but its edges were not exercised | They will be the first to reach an edge, under no supervision |
| A property is believed on reasoning | They may discover the reasoning was wrong at the worst time |
| A check could not be run in the environment | They can run it, and should, before scaling |

An unverified list transferred in writing is a gift to the receiver. The same list discovered later — from an incident, at three in the morning — is a grievance.

> **Hand over what you know, and what you do not know. The second list is worth more, because the first one can be reconstructed by anyone who reads the code.**

### The Retrospective That Changes Something

Most retrospectives produce a list that could have been written before the engagement started: communication could be better, estimates were optimistic, requirements changed, more testing earlier. These are true, which is why they survive, and useless, which is why the next engagement produces them again.

The instrument is not a longer list. It is **a shorter one with teeth**, and three questions produce it:

| The prompt | What it yields |
|---|---|
| **What would we do again, identically?** | The practices that produced value, named specifically enough to repeat |
| **What would we refuse to do again?** | The decisions that felt necessary and were wrong, with the alternative identified |
| **What did we decide without noticing we were deciding?** | The default choices that shaped the outcome and were never deliberated |

The third is the one that produces new information. Most of what determines an engagement's outcome was never explicitly chosen: the order work was done in, the audience a document was written for, the level of detail something was specified at, the person whose question got answered first. These are decisions made by default, and defaults are invisible until someone asks what they were.

### Blameless, and still toothless — the trade-off to avoid

"Blameless" is a real and necessary discipline: a retrospective that assigns fault produces concealment, and concealment is worse than the defect. But blameless is frequently used as a licence to say nothing:

| Blameless and useful | Blameless and useless |
|---|---|
| "The release went out without an integration pass. We did not have one, and we would not have run it." | "There were some challenges with the release process." |
| "We chose the smaller scope for the pilot to hit the date. It was right, and we did not say so out loud." | "Communication could have been better." |
| "The customer changed their mind three times. We should have had a change record from the first one." | "Requirements evolved as expected." |

The difference is not blame; it is **specificity**. A blameless retrospective names the decision, the reasoning at the time, and what the better version would have been — without naming a person as its cause.

### Two outputs, both written

A retrospective has two outputs and stops being a conversation only when both exist:

| Output | Content | Audience |
|---|---|---|
| **The practice record** | Three to five items, each with the practice, what it prevented or produced, and how it would be recognised next time | The delivery team's future engagements |
| **The residue list** | Everything left undone, with its owner and its trigger — carrying forward F5.1.3's deferral register and F5.3.1's unverified list | The receiving team and the customer |

The second is frequently forgotten, and its absence is how a closure document becomes a claim that nothing remains. **A closure with no residue is either a very small engagement or a document that has stopped describing reality.**

### The one question a retrospective should always ask

If only one question can be asked, it should be this one:

> **If we ran this engagement again with the same people and the same constraints, what is the one thing we would change first?**

The singular forces a ranking, and the ranking is the finding. A retrospective that produces eleven equally weighted improvements has produced none, because nobody knows which to do on Monday.

### Closing the Engagement Without Closing the Door

An engagement closes when there is a document that would let a stranger, a year later, understand what was promised, what was delivered, what was not, and why. The eight criteria below are the same structure F4.2.3 applied to an incident, deliberately: **a closure is a claim, and a claim needs its evidence and its exceptions in the same place.**

| # | Criterion | What it prevents |
|---|---|---|
| 1 | The agreed criteria, restated verbatim from F5.1.3 | A closure against criteria written after the fact |
| 2 | The evidence for each, bound to a version and a date | "It was verified" as a substitute for a record |
| 3 | Every deviation, and why | A silent substitution that the customer discovers later |
| 4 | Benefits realized, with their bounds and attribution | An unbounded claim that will be challenged in the finance review |
| 5 | The cost | A benefit reported without the price of achieving it |
| 6 | **The residual risk, named** | The impression that nothing remains |
| 7 | The accountable owner, after the handover date | A system that belongs to nobody |
| 8 | The date, and who is signing | An unsigned document that two organisations remember differently |

The sixth is the one that most closure documents avoid, and it is the one that determines whether the closure is believed. **A closure that names one residual risk, with an owner and a consequence, is more credible than one that names none** — because the reader has been in this business and knows that nothing closes cleanly.

### The relationship is the asset

The strongest predictor of a next engagement is not satisfaction. It is whether the sponsor can **defend the decision they made** — which is F5.2.3's reframing, arriving again at the end. A sponsor who can show their board that the decision produced a measured result will make another decision. A sponsor who cannot will avoid the subject, and avoidance is indistinguishable from dissatisfaction.

The third practice is the one that is quietly decisive. A delivery team whose system keeps working after they leave is a team whose work can be safely repeated. A team whose system degrades without them has proven something about themselves that no case study will record and every future customer will hear.

### The last thing worth saying about this programme

You began this programme by learning to ask an agent for its reasoning. Five strands later, the discipline has not changed; only the subject has. F1 asked what must be written before a model touches anything. F2 asked what a system should be made of. F3 asked where it runs. F4 asked how you would know whether it worked. F5 asks **how you find out what the work actually is, and how you leave behind something a stranger can operate.**

The through-line has been one rule, and it has appeared in every strand in a different costume: **put the number where the argument is, and let the argument change.** An evaluation becomes a percentile instead of a mean. A process becomes a duration on an arrow instead of a box. A scope becomes a dated promise instead of a feature list. A benefit becomes a bounded claim instead of a projected saving. A handover becomes a register of reasons instead of a transfer of access.

That is what makes this work engineering rather than advocacy, and it is what the customer is actually buying.

> **You are not leaving behind a system. You are leaving behind a system that someone else can understand, operate, and safely change — and the understanding is the part that is hard to hand over.**

### The one that matters

> **Everything decided for a reason that is not written down will eventually be undone, by someone competent, in good faith.**

The retry limit in the hook was correct, and it was removed by an engineer acting sensibly on the information she had. There is no culprit in that story, which is exactly why the failure is worth studying: it is not prevented by care, only by a document that did not exist.

That is the same lesson the programme has repeated in five registers — a specification before the build, a contract at the seam, an artefact bound to a digest, a bounded claim, a register of reasons. **Write down the thing that only you know, in the form someone else can act on.** Every strand has been a version of that sentence.

### Closing — End of Strand F5, End of the Programme's Canon

Three questions:

1. Four things transfer in a handover. Which one usually does not, and why does it vanish?
2. The why register has five columns. What is the fourth column, and why does it give the future engineer a legitimate route?
3. What is the one question a retrospective should always ask, and why does the singular force a ranking?

**End of Strand F5. End of the programme's canon.** Six strands of nine chapters on paper, thirty-six in the Blueprint; the work now is the mastery bank, the strand register, and the Capstone — where you take a real system from an unfinished problem to a handover, and are assessed on the artefacts rather than the recollection.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "What's the difference between a handover and a transfer? They sound the same."
> **Purpose:** Explain handover vs transfer using a house-keys analogy.
> **duration:** ~2 min

Think of it this way. You leave a house for two weeks and hand it to someone who will live there.

**A transfer of access** is handing over the keys. The key works, the door opens, the person is inside. That's access — mechanical, verifiable. You've given them what they need to get in.

**A handover of understanding** is telling them: "the front door sticks when it's humid, just lift the handle; the thermostat must be set to 22 at night, because the pipes freeze below 18; don't flush the old toilet, it jams every third time; and the smoke alarm goes off when you cook toast — it's a false alarm, not a fire." That's the reasoning. Why the system is shaped the way it is, what was tried and rejected, and which of its properties are load-bearing.

Now imagine the person who only got the keys. Eleven months later, they're tidying up and find a thermostat set to 18. "That looks wrong," they think. "Everything else is 22." They turn it to 22 — and the pipes freeze, because the reasoning was never written down: the house was being renovated, the heating contractor was coming on Tuesday, and the pipes below 18 were vulnerable during that window. The setting was correct. It was correct because, during the renovation, someone had watched the pipes freeze and had set the thermostat low — and had written the change in a sticky note, in a sentence that said what was done and not why the constraint existed. The person who changed it had no way to know. She was not careless; she was **uninformed by a handover that transferred access and not reasoning**.

So: a transfer of access is giving keys. A handover of understanding is telling people why the house is shaped the way it is. And the four things that transfer are: access (keys), procedure (the runbook — what to do, how to check, how to restore), evidence (what was validated, on which build, what remains unverified), and reasoning (why the system is shaped as it is). The first three are artefacts. The fourth lived in conversations and in the heads of people who are leaving.

The blunt instrument for whether a handover has actually landed is one question: **who is woken at three in the morning if this breaks?** If the answer is anyone on the delivery team, or a shared inbox, or "the vendor," the system was loaned, not handed over. The entire purpose of the handover is to make the delivery team removable.

And the why register is the instrument for the fourth component: one row per decision a future engineer could reasonably reverse — the decision, the reason, the evidence, what would change it, and what it costs to keep. The fourth column is what makes it a professional instrument rather than a set of annotations. A decision recorded with "no reason to revisit" is folklore. A decision recorded with "what would change it" gives the future engineer a legitimate way to make the change.

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "Can you show me a real example of a handover that failed because reasoning was not transferred?
> **purpose:** Concrete examples of handover disciplines in practice.
> **duration:** ~2 min

Here are three examples of handover, and what each teaches.

**Example 1: The retry limit that was removed.** Eleven months after a handover that met every checklist item — access granted, runbook delivered, repository transferred, team trained for two days — an engineer found a retry limit set to one on a path where everything else allowed three. It looked inconsistent and undocumented, so she set it to three. The path was not idempotent; with a retry limit of three, the timeout case produced a duplicate record for one in four hundred attempts. Six weeks later a reconciliation showed more entries than transactions. The setting had been correct — during the pilot, someone had watched that path duplicate a record and had bounded the retries — but the reason was never written down. The lesson: **everything decided for a reason that is not written down will eventually be undone, by someone competent, in good faith.** There was no villain. The engineer acted sensibly on the information she had. It is prevented only by a document that did not exist.

**Example 2: The unverified list that became a grievance.** A team transferred a system with an unverified list — a path that worked but whose edges were not exercised, a property believed on reasoning, a check that could not be run in the environment. The receivers found the list buried in the middle of a long handover document, read it as an admission, and set it aside. Six weeks later, the unexercised edge became an incident at three in the morning, and the receivers found the list and said, "we were told this was open." The lesson: **an unverified list transferred in writing is a gift to the receiver; the same list discovered later, from an incident, is a grievance.** The professional handling is to make it the first section of the handover, framed as what it is: the list of things the receiving team should know before they trust the system on a quiet afternoon.

**Example 3: The closure with a named residual risk.** A team closed an engagement. The closure record restated the criteria, bound the evidence to versions, listed every deviation and why, reported benefits with their bounds and attribution, stated the cost, named the accountable owner, and dated the sign-off. It also named one residual risk: the grant path remained unverified for the second invocation, and the owner was the receiving team's engineer, with the consequence stated — "a duplicate grant on a retry, discovered by a reconciliation." The reader later said, "this is the first closure I've read that I believed." The lesson: **a closure that names one residual risk, with an owner and a consequence, is more credible than one that names none** — because the reader knows that nothing closes cleanly. A closure with no residue is either a very small engagement or a document that has stopped describing reality.

The pattern in all three: a handover transfers access. What the inheriting team needs is understanding. And the why register — one row per decision a future engineer could reasonably reverse — is the instrument for the reasoning, because the reasoning is the part that is hard to hand over. **Write down the thing that only you know, in the form someone else can act on.**

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What's the difference between a handover and a transfer? They sound the same." | After Opening — before "Four Things Transfer, and One Usually Does Not" | Alt 1: Analogy |
| 2 | "Can you show me a real example of a handover that failed because reasoning was not transferred?" | After "The one question a retrospective should always ask" — before "Closing the Engagement Without Closing the Door" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
