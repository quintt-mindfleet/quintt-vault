---
title: FDE-F5.1.1 — Interview for Workflow Evidence — Tutor Script
lesson_id: FDE-F5.1.1
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 1
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 10, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.1.1_Interview-for-Workflow-Evidence.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F5.1.1: Interview for Workflow Evidence

> **What this script does:** Voice tutor teaching F D E Strand F5, Unit 10, Lesson 1 — Interview for Workflow Evidence. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — Nine Documents, One Description

A product has been under construction for two weeks on the strength of nine documents written over several months. The build is behind. Someone asks the person who owns the business to describe the product's core — not to specify it, not to approve a document, just to say what it is.

The description takes a few minutes. It names the customer, the pain, the inputs, the actions, the things the staff must be able to see, and the job the system exists to do. It is concrete, it has no adjectives, and it conflicts with the documents on four points: how large the customer is, what the price is, whether front-line staff are permitted to see money at all, and what the headline value actually is.

That conflict is the finding. Nine documents, written by capable people, disagreed **with each other** as well as with the owner — on the customer's size, the price, the staff's access to financial data, and the value proposition. Nobody had noticed, because each document was true of the conversation that produced it, and no one had ever compared them against the work.

Two things follow, and they organise this chapter.

**First, the disagreement is normal, not scandalous.** Documents freeze intent at a moment. The business moves. A specification written in January describes a January business, and if it is read in October without knowing that, it becomes an instrument of fiction that everyone consults and nobody believes.

**Second, the owner's spoken description was more accurate than nine written documents.** That is not because spoken accounts are reliable — they are frequently wrong in their own ways — but because this one was **about the work**, in the language of the work, from the person accountable for it. The documents were about the work too, at one remove, in the language of requirements.

> **The purpose of discovery is not to collect requirements. It is to find out what actually happens, and requirements are what you write afterwards.**

[BRANCH: "What counts as evidence here? We're talking to people — how do we know what they say is real?"]
→ Alternative 1: Analogy

### What Counts as Evidence

Discovery gathers four kinds of evidence, and they are not interchangeable. Ranking them by proximity to the work is the single most useful discipline in the chapter:

| Source | Tells you | Fails because |
|---|---|---|
| **Observed work** | What actually happens, including the workarounds | Slow; people behave differently when watched |
| **Documents and systems** | What was intended, and what the tool enforces | Frozen at a date; describes the norm, not the exception |
| **Spoken accounts** | How the work is understood by the person doing it | Reconstructed from memory; smooths over the boring steps |
| **Stated requirements** | What someone wants built | Often a solution in search of a problem |

The order matters because the fourth is what teams reach for first. "What do you need?" produces a list of features, and a feature list is a hypothesis about the work written by someone who may not do it.

The third row is the one this chapter's method addresses, because interviews are spoken accounts and spoken accounts have known distortions. They compress: the twenty-minute version of a four-hour process omits the four hours, which are frequently where the cost is. They rationalise: people describe what they are supposed to do, then correct themselves later. They are retrospective: memory selects the memorable.

**The correction is not to distrust the account but to anchor it.** Ask for a specific instance, not the general case, and the compression stops.

### The four labels

Every claim collected in discovery carries an evidentiary status, and writing the status down next to the claim is what turns notes into evidence. The programme's own discovery practice uses four:

| Label | Means | Test before use |
|---|---|---|
| **FACT** | Verified in a running system or an authoritative artefact | Someone could re-check it and get the same answer |
| **READING** | An interpretation of facts, with confidence stated | The interpretation is separable from the facts it rests on |
| **HYPOTHESIS** | Plausible and unverified, with the check named | You can say what would settle it |
| **DECISION** | A choice taken, with the authority named | You can say who is entitled to make it |

Two properties make the labelling worth the effort. **It separates disagreement about facts from disagreement about meaning.** When two people argue about a conclusion, the argument is usually resolvable by checking which label the contested claim carries. **It makes a correction possible without a loss of face.** A note that says "this was a READING at 75% confidence, and the check came back negative" is a professional document. A note that says "the cause is X" and is later wrong is a document that makes its author defensive, and defensive authors stop looking.

> **An unlabelled claim is a claim at 100% confidence, and nobody writes 100% on purpose.**

### The three questions that convert opinion into evidence

Three follow-ups do most of the work in a discovery conversation, and each has a specific target:

| Follow-up | Target | What it drags out |
|---|---|---|
| "Show me the last time you did it." | Compression | The actual sequence, with its real step count |
| "What did you do before you had the tool?" | Dependency | Which parts the tool owns and which it merely observes |
| "What do you do when it doesn't work?" | Workaround | The real process, which lives outside the specification |

The third is the most valuable and the least asked. A workaround is a design document written by the person who has to live with the system — it tells you exactly which constraint is wrong, expressed as the thing they built to survive it. A spreadsheet kept alongside the platform, a WhatsApp group that carries the real approvals, a notebook with the numbers nobody trusts — each is a requirement, stated in the only language the work has.

### The customer's stated requirement is not always the constraint

One pattern recurs in enterprise discovery, and it costs weeks when missed: **a constraint attributed to regulation that actually comes from the customer's own contract or preference.**

The observable form is a team about to spend a week re-architecting for a compliance requirement that nobody can cite. The check is a single question, asked exactly once and recorded:

> **Which instrument imposes this — a statute, a regulator's direction, or your own internal policy?**

The answer changes the work entirely. A statute is immovable and needs an engineering response. A regulator's direction applies within a sector and needs to be read precisely. A customer's internal policy is a negotiation, and it is frequently satisfiable by a documented exception, a configuration, or a conversation — at a fraction of the cost of a re-architecture.

The professional discipline is not to argue about whether the requirement is real. It is to find out **whose** requirement it is before designing for it, and to record the answer, because the next team will ask the same question.

[BRANCH: "Can you show me a real example of a discovery interview that produced a workaround nobody documented?"]
→ Alternative 2: Examples

### How to Ask

A discovery interview has a shape, and the shape is not a requirements-gathering session:

| Phase | Question form | Purpose |
|---|---|---|
| **Frame** | "I want to understand how this works today, not what you'd like built." | Removes the pressure to specify |
| **Walk one instance** | "Take me through the last one, from the beginning." | Replaces the norm with a case |
| **Follow the exception** | "What was different about that one?" | Finds the branch logic nobody documented |
| **Find the workaround** | "Where do you keep the version you actually use?" | Surfaces the real process |
| **Test the boundary** | "What do you do when you're not sure?" | Finds the escalation path and its cost |
| **Close the loop** | "If this were solved tomorrow, what would be different on Thursday?" | Tests whether the pain is the stated pain |

The last question is the diagnostic. If the answer describes an outcome — a report that arrives on time, a reconciliation that takes an hour instead of a day — the pain is real and measurable. If the answer describes a feature, the person has been asked for requirements too often and is giving you one.

### The four ways to get a useless answer

| Error | Why it fails |
|---|---|
| **Asking about the future** — "would you use a tool that…" | People answer generously about hypotheticals and behave differently in practice |
| **Asking for requirements** — "what do you need?" | Produces solutions before the problem is established, and anchors the discussion on the first plausible one |
| **Asking a manager about a worker's workflow** | Produces the intended process, which is the document's version, not the work |
| **Accepting a summary** — "so basically it's a three-step process" | The summary is where the cost hides; the twenty-minute story omits the four hours |

The third is the most common in enterprise settings, because the manager is usually the person who arranged the meeting. The remedy is structural rather than tactical: **interview the person who does the work, separately, and treat the manager's account as a document** — useful, dated, describing intent.

### Where the pain lives

A pain worth building for has a shape, and it is almost never an adjective. Three forms are worth recognising:

| Form | Example | Why it is usable |
|---|---|---|
| **A duration and a consequence** | "Territory learning takes 15–20 days, and during that time nobody knows who sold what" | Both halves are measurable; the second is the one that matters |
| **A reconciliation that recurs** | "Every month someone spends two days matching two exports" | The cost is countable in person-days |
| **A decision made blind** | "We approve credit without knowing the shop's actual dues" | The risk is statable in money |

Against these, the unusable forms are recognisable: "it's inefficient", "we need visibility", "the process is manual". Each is a feeling with a plausible system attached, and none can be verified after delivery because none states what would change.

> **If you cannot write the sentence "today this takes X and costs Y, and afterwards it will take X′ and cost Y′", you have not yet found the pain — you have found a topic.**

### Recording: the quote is the artefact

Two recording habits separate a discovery that survives scrutiny from one that becomes contested.

**Keep the verbatim quote.** A paraphrase is an interpretation wearing a fact's clothes. When the requirement is disputed in three months — and it will be — the sentence the operator actually said is the only evidence that settles it. Store it with attribution and date.

**Separate observation from inference, physically.** Two columns, or two sections: what was said and seen, then what it means. The moment the two are mixed, every later reader inherits the interviewer's interpretation as though it were fact, and the interview's value collapses to the interviewer's opinion.

| Mixed | Separated |
|---|---|
| "Staff can't see dues, so they over-collect in cash" | Said: "I can't see the dues, so I collect and settle later." Inferred (READING): cash handling is compensating for missing information. |
| "The approval step is unnecessary" | Observed: three approvals for a ₹4,000 credit note. Inferred (HYPOTHESIS): the threshold is wrong; check against the policy. |

The second column is where the consulting value is created — and it is only credible because it is visibly distinguishable from the first.

### From Utterance to Opportunity

An opportunity statement converts an interview into a claim that can be tested and priced. Its form is narrow on purpose:

> **For** [who], **the cost today is** [measurable], **because** [the specific mechanism]. **If** [bounded change], **then** [measurable outcome], **which we would know from** [evidence].

Each part is doing work. The "because" names a mechanism, not a feeling — and a mechanism can be wrong, which is what makes the statement testable. The "if" is bounded, so it can be scoped. The "which we would know from" is the part teams skip and later regret, because it is the sentence that decides whether delivery succeeded.

The opportunity is not the solution. The most common failure at this boundary is writing the opportunity as the thing you want to build. "We should add a dashboard" is a solution; the opportunity is the decision that is currently blind.

> **Discovery ends when further interviews would change the plan, not when the calendar says so.**

### The one that matters

> **Discovery is not the collection of requirements. It is the construction of a defensible account of what is happening, with every claim's status visible.**

The nine documents were not wrong when they were written. They were insufficient, and their insufficiency was invisible because nothing had ever compared them with the work. The interview did not produce better documents; it produced a reference point against which the documents could be judged — which is why the operator's few minutes outweighed them.

That is the transferable move, and it is the same one this programme has made in every strand: **make the claim checkable, then check it.** In a technical chapter the check is a test; here it is a question asked of the person doing the job, recorded in their words, labelled with what it is.

### Closing — What to Think About Before F5.1.2

Three questions:

1. The four evidence sources ranked by proximity to the work. Which one do teams reach for first, and why does that produce a feature list?
2. An unlabelled claim is a claim at 100% confidence. Why does labelling make correction possible without defensiveness?
3. The customer's stated requirement is not always the constraint. What single question resolves it, and why does the answer change the work entirely?

Before F5.1.2 — Process Mapping and Opportunity Framing — think about this: these records become a map of the work — with its branches, its handoffs and its waiting — and the opportunity is chosen rather than assumed.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "What counts as evidence here? We're talking to people — how do we know what they say is real?"
> **Purpose:** Explain evidence sources using a crime-scene analogy.
> **Duration:** ~2 min

Think of it this way. A detective arrives at a crime scene. There are four kinds of information, and they are not equal.

**Observed work** is walking the scene yourself — the physical evidence. You see the blood spatter pattern, the door that was jimmied, the missing item. This is the closest to what actually happened, but it's slow: you have to be there, and the people who were there may behave differently once they know they're being watched.

**Documents and systems** are the CCTV recordings and the burglar-alarm logs. They show what was *intended* to happen — the camera was supposed to cover the door, the alarm was supposed to sound at 2am. But they're frozen at a moment in time. The camera recorded the norm; it doesn't show the exception when someone propped the door with a chair because the alarm was faulty.

**Spoken accounts** are the witness statements. "I was working the night shift, and around 2:30 I heard a noise, I went to check, and the back door was open." This is valuable because it's the person's understanding of the event, but it has known distortions: memory compresses — "around 2:30" might actually be 2:15 or 2:45; people describe what they're *supposed* to have done, not what they actually did; and memory selects the memorable, smoothing over the boring steps that are often where the cost is.

**Stated requirements** are the witness saying "I need a security system that alerts me immediately." This is what someone *wants* built. It's the answer to "what do you need?" — and it's usually a solution before the problem is established.

The detective's discipline is to rank these by proximity to what actually happened: observed work first, then documents, then spoken accounts, then stated requirements. The last is what everyone reaches for first — "what do you need?" — but a feature list from someone who may not do the job is just a hypothesis wearing authority.

And the four labels — FACT, READING, HYPOTHESIS, DECISION — are how the detective records what they've learned. "The door was jimmied" is a FACT — someone could go to the scene and re-check. "The door was propped from the inside" is a READING — an interpretation, stated with confidence. "The intruder was the night-shift guard" is a HYPOTHESIS — plausible, with a check that would settle it. "We will not prosecute until the guard's alibi is verified" is a DECISION — a choice, with the authority named.

The point is this: an unlabelled claim is a claim at 100% confidence. And nobody writes 100% on purpose.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** "Can you show me a real example of a discovery interview that produced a workaround nobody documented?
> **Purpose:** Concrete examples of discovery failures and disciplines.
> **Duration:** ~2 min

Here are three examples of discovery interviews, and what each teaches.

**Example 1: The workaround nobody mentioned.** A retail platform team interviewed a store manager about a daily inventory process. The manager described the official five-step process from the platform's own documentation. The interviewer asked the third follow-up — "What do you do when it doesn't work?" — and the manager paused, then said, "Oh, I don't use the platform for that. I keep a notebook in the drawer with the numbers the platform gets wrong, and I reconcile against that at end of day." The notebook — the workaround — was the design document. It named the wrong constraint precisely: the platform's stock counts were stale by a day, so the manager compensated with a manual notebook. Nobody had documented the notebook; it existed because the official process didn't serve the work. The lesson: a workaround is a requirement stated in the only language the work has.

**Example 2: The requirement that was the customer's own policy.** A fintech team was told a data-residency requirement required re-architecting their pipeline. The discovery interviewer asked the single question: "Which instrument imposes this — a statute, a regulator's direction, or your own internal policy?" The customer paused, then said, "Actually, our compliance team set that rule internally two years ago, before the new regulation came in. I don't know if it's still required." The requirement was the customer's own policy, not a statute. It was satisfiable by a documented exception — at a fraction of the cost of a re-architecture. The lesson: name the instrument before designing for the constraint; a customer's internal policy is a negotiation, and a statute is not.

**Example 3: The interview that produced a measurable pain.** A logistics team interviewed a territory manager about onboarding new distributors. The manager's initial answer was the unusable form: "it's inefficient, we need visibility." The interviewer used the six-phase shape, and the close-the-loop question — "If this were solved tomorrow, what would be different on Thursday?" — produced the diagnostic: "I'd know who sold what." The pain was reframed into the measurable form: "Territory learning takes 15–20 days, and during that time nobody knows who sold what." Both halves measurable; the second is the one that matters. The lesson: if you cannot write the sentence "today this takes X and costs Y, and afterwards it will take X′ and cost Y′", you have found a topic, not a pain.

The pattern in all three: the discovery did not produce better documents. It produced a reference point against which the documents could be judged — and the operator's few minutes, asked the right questions, outweighed nine months of written requirements.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What counts as evidence here? We're talking to people — how do we know what they say is real?" | After Opening — before "What Counts as Evidence" | Alt 1: Analogy |
| 2 | "Can you show me a real example of a discovery interview that produced a workaround nobody documented?" | After "The customer's stated requirement is not always the constraint" — before "How to Ask" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
