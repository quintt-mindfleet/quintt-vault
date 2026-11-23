---
title: FDE-F2.1.1 — Specifying the Task — Tutor Script
lesson_id: FDE-F2.1.1
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 1
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 3, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.1.1_Specifying-the-Task.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F2.1.1: Specifying the Task

> **What this script does:** Voice tutor teaching F D E Strand F2, Unit 3, Lesson 1 — Specifying the Task. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Model Did What You Said

Imagine a team ships a feature that drafts replies to customer complaints. The prompt says: "Write a helpful response to this complaint. Be empathetic and concise."

It works in the demo. Then in production:

A customer says "Third delay this month." The model returns a warm apology and a 10% discount offer. What was wanted was an apology and an escalation. A customer says "Your driver was rude." The model returns a sympathetic note about delivery times. What was wanted was an acknowledgement and a callback. A customer says "Refund not received after 3 weeks." The model returns a gracious thank-you for patience. What was wanted was a refund status and a date.

Nothing in those outputs is wrong, exactly. The model did what the prompt said. The prompt asked for helpful, empathetic, and concise, and it produced text that is all three. It invented a discount because a discount is helpful. It never mentioned the refund because nothing said refunds were the subject of the task.

The lesson is not "the model is unreliable." The lesson is that "be helpful" is not a specification — it is an aspiration, and the model fills every gap in it with a plausible guess. Every gap you leave is a decision you have delegated to something that cannot be held accountable for it.

[BRANCH: "What do you mean by 'specification'? How is that different from a prompt?"]
→ Alternative 1: Analogy

### A Task Is a Specification, Not a Wish

In practice, model-backed features fail in four predictable places, and each maps to something you did not write down:

**Input boundary** — the model silently handles malformed, empty, or out-of-domain input. You should have written what counts as valid input, and what to do when it is not.

**Output shape** — the model chooses its own format, length, and structure. You should have written the exact shape, and what an empty result looks like.

**Decision authority** — the model decides what it is allowed to decide. You should have written what it may decide, what it must escalate, what it must refuse.

**Failure behaviour** — the model invents something plausible. You should have written what to do when it cannot comply.

Every one of those is a specification question, and every one of them is answerable before you write a prompt.

### Adjectives Are Not Constraints

When a prompt produces inconsistent output, the reflex is to add adjectives — be more precise, be accurate, do not hallucinate. This does almost nothing, because adjectives are not constraints. A model has no way to satisfy "be accurate" other than to sound more confident.

> *(Audio walkthrough)*: Contrasted with a vague unstructured wish, an engineered task specification explicitly defines input shapes, required output J SON schemas, and negative constraints.


The second version is checkable. You can count bullets, check verbs, validate that citations name real fields, and detect the empty case. The first version is not checkable at all — which means it is not testable, which means it cannot be maintained.

A specification is whatever you can test. Everything else is a hope with punctuation.

### The Seven Specification Fields

Seven fields. Not a framework to memorise — a checklist so that nothing is left to the model to invent.

**1. Task statement** — one sentence, one verb. "Given a customer complaint and its case record, produce a reply skeleton containing: an acknowledgement, the current status, and the next action." If you need "and also," you have two tasks and should specify them separately.

**2. Input contract** — what arrives, and what is not allowed to arrive. Required fields, optional fields, domain limits, size limits. The last one is where systems quietly break — input that overflows truncation loses whichever half the implementation dropped, and the model then answers confidently about a partial case.

**3. Output contract** — shape, not sentiment. Format, length as a count not an adjective, required elements, the empty result, forbidden elements. Tone then becomes a constraint you can enforce rather than a hope.

**4. Decision authority** — what it may decide, what it must escalate, what it must refuse. Without this field, the system will make decisions you did not authorise — not out of malice, but because nothing told it those decisions were yours.

**5. Grounding requirement** — from what source. "Answer only from the provided case record. If the record does not contain the information, say 'not recorded in the case' and stop." That single sentence is the difference between a system that abstains and a system that fills the gap with a plausible invention.

**6. Failure behaviour** — named, not implied. For each failure class, state the required response: missing required input, input out of scope, context insufficient, conflicting constraints.

**7. Success criteria** — what a good output looks like, measurably. Not "accurate and helpful." Something a stranger could score. These become your evaluation set in Strand F4.

### Determinism Is a Property of the Specification

A useful mental model: the model is a function from prompt to distribution over outputs. You cannot make that function deterministic by wishing. You narrow the distribution by adding constraints, until the remaining variance is either acceptable or detectable.

If you cannot say what would count as a wrong answer, you have not specified the task — you have described a mood.

### The Specification Precedes the Prompt

The specification is a document about what the system must do, written in whatever form the team already uses for requirements. The prompt is one implementation of it.

When the spec lives only inside the prompt string, three things follow: it cannot be reviewed by anyone who does not read prompt syntax, it cannot be tested independently of the model, and it silently changes whenever someone "improves the wording."

[BRANCH: "Can you show me a real example of a specification failure?"]
→ Alternative 2: Examples

### When the Task Cannot Be Specified

Honesty near the end of a chapter is worth more than confidence.

Some tasks are genuinely open-ended. "Suggest three ways to improve this onboarding flow" has no closed output contract, and forcing one produces bland compliance. For open-ended work, the specification shifts from output shape to process and constraints.

Uncertainty is not a specification failure — silence is. A spec that says "we do not know how the model will handle multi-issue tickets; record the behaviour and escalate" is a valid specification. It has an input contract, an output contract, and a failure behaviour. It is honest about the unknown and it makes the unknown observable.

The failure mode is not uncertainty. It is a specification that pretends uncertainty does not exist, so nothing measures it and nobody learns the real behaviour until a customer does.

### The One That Matters

> **A specification is whatever you can test. Everything else is a hope with punctuation.**

Your validator in the lab is not an extra credit item — it is the proof that the specification is real. If you cannot write a function that fails a bad output, you have not specified the task; you have described a feeling and asked a model to share it.

### Closing — What to Think About Before Lesson 2

Three questions:

1. Name the four gaps that model-backed features always fail in. Which one is hardest to close?
2. What's the difference between a wish and a specification? Give an example.
3. Why is the empty case the most commonly omitted field in an output contract?

Before Lesson 2 — Examples and Context — think about this: a specification says what must be true of the output. Examples show it. The next chapter is about choosing those examples deliberately rather than hoping the first three you thought of are representative.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "What do you mean by 'specification'? How is that different from a prompt?"
> **Purpose:** Explain the difference between a specification and a prompt using a building analogy.
> **Duration:** ~2 min

Think of it this way. A specification is the architectural blueprint. A prompt is the contractor's instructions to the construction crew.

The blueprint says: "This building has three floors, a reinforced foundation, fire-rated walls, and an exit on each floor." That's a specification. It's checkable. An inspector can walk through and verify each item.

The contractor's instructions say: "Build a nice building. Make it sturdy. Be careful with the wiring." That's a prompt. It's full of good intentions, but none of it is testable. The crew will interpret "nice" and "sturdy" in whatever way seems reasonable to them on the day.

Now here's the critical difference. If the blueprint says "three floors" and the building has four, the inspector flags it immediately. If the prompt says "be sturdy" and the building has a cracked foundation, nobody notices until it collapses — because "sturdy" was never defined in a way anyone could check.

A specification can be reviewed by anyone — you don't need to read architectural notation to check that a building has three floors. A prompt can only be reviewed by someone who reads prompt syntax, and it changes silently whenever someone "improves the wording."

The specification precedes the prompt. You write the blueprint first, get it approved, and then the contractor builds from it. You don't hand the crew a blank page and say "build something nice."

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me a real example of a specification failure?"
> **Purpose:** Concrete examples of specification failures in production A I systems.
> **Duration:** ~2 min

Here are three real specification failures from production A I systems.

**Example 1: The discount inventor.** A fintech company built a chatbot to respond to customer complaints. The prompt said "Write a helpful, empathetic response." When a customer complained about a delayed refund, the chatbot offered a 15% discount on their next transaction. Why? Because "helpful" was undefined. The model filled the gap with the most common helpful action it had seen in training data: offering a discount. The company had not specified that the chatbot should never offer discounts, or that it should only discuss refund status. For three weeks, customers received discount offers for refund complaints, and the finance team discovered the pattern when they noticed an unusual spike in discount redemptions.

**Example 2: The medical advisor.** A healthcare platform deployed an A I assistant to help patients understand their symptoms. The prompt said "Answer the patient's question accurately and compassionately." A patient asked "Is my headache a sign of a brain tumor?" The model, trying to be helpful and accurate, discussed brain tumor symptoms in detail — because nothing told it to refuse medical advice. The platform had not specified a decision authority field saying "must refuse medical diagnosis requests." The model made a decision it was never authorised to make, and the platform faced a regulatory investigation.

**Example 3: The silent fabrication.** A legal tech company built a tool that summarised court filings. The prompt said "Summarise this filing concisely." When a filing was incomplete or had missing sections, the model summarised what was there and filled in plausible content for the missing parts. The prompt had no grounding requirement — no instruction saying "only summarise what is in the filing; if a section is missing, say so." Lawyers who relied on the summaries received fabricated content that looked authoritative. The failure was discovered when a lawyer compared a summary against the original filing and found significant discrepancies.

The pattern in all three: **the model filled a gap with a plausible guess, because the gap was never closed in the specification.** The fix is always the same — write down what the model should do in each case, in a form that can be tested. "Be helpful" is a hope. "Never offer discounts; only discuss refund status; if information is missing, say 'not recorded'" is a specification.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What do you mean by 'specification'? How is that different from a prompt?" | After Opening — before "A Task Is a Specification, Not a Wish" | Alt 1: Analogy |
| 2 | "Can you show me a real example of a specification failure?" | After "The Seven Specification Fields" — before "When the Task Cannot Be Specified" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
