---
title: FDE-F2.1.2 — Examples and Context — Tutor Script
lesson_id: FDE-F2.1.2
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 2
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 3, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.1.2_Examples-and-Context.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F2.1.2: Examples and Context

> **What this script does:** Voice tutor teaching F D E Strand F2, Unit 3, Lesson 2 — Examples and Context. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — Three Examples You Chose in a Hurry

Imagine a team builds a classifier for product-feedback tickets. They write the specification from the last lesson — clean, seven fields, closed vocabulary. Then they add examples, because examples improve accuracy. They pick three from memory, from the week's inbox:

"App crashes on launch after the update" → bug. "Please add dark mode" → feature_request. "Charged twice for the same order" → billing.

It works. Accuracy on their spot check is high. Three weeks later, complaints arrive. "The export button does nothing on Safari" — the model says feature_request. It should be bug. "Why is there no dark mode on mobile?" — the model says feature_request. It should be question. "Invoice for March never arrived" — the model says billing. It should be question.

Look at the second example. It taught the model that a request in the shape of a request is a request — including when it is a question wearing that shape. And nothing in the three examples demonstrated the difference between a question and a request, because the team chose examples that confirmed the categories rather than separating them.

The set was not small. It was unrepresentative, and it was unrepresentative in a specific direction: every example was clean, single-issue, and unambiguous. Real tickets are not.

[BRANCH: "What do you mean by 'unrepresentative'? How do you know your examples are biased?"]
→ Alternative 1: Analogy

### What an Example Actually Teaches

When you supply a demonstration, the model learns from all of it — not only the input-to-label mapping you intended.

You meant to teach the category. The example also teaches the length of a typical input — "all our tickets are two lines." You meant to teach the vocabulary. The example also teaches the tone — "always formal." You meant to teach the mapping. The example also teaches the output format, including any incidental phrasing. And you meant to teach the task. The example also teaches the distribution of inputs — what a normal ticket looks like.

That last one is the dangerous one. If every example is short, the model will handle long inputs badly and will not tell you. If every example is in English, a Hindi ticket is out-of-distribution and gets whatever behaviour out-of-distribution produces.

An example set teaches the model what "normal" means. If your set is not representative of production, you have taught it the wrong normal.

### Representation Beats Quantity

The intuitive fix is more examples. It helps, but only if the additions reduce bias rather than confirm it. Twenty unambiguous billing tickets do not teach the model what an ambiguous ticket is; they teach it that ambiguity does not occur.

The useful axis is coverage of the decision boundary, not count. Five categories of example:

**Typical** — establishes the normal case and the vocabulary. **Boundary** — the pair that differs in exactly one respect; this is where the model learns the rule, not the surface. **Negative** — an input that looks like category A but is B, because of one specific feature. **Edge** — empty, malformed, multi-issue, wrong language, adversarial. **Abstain** — the input on which the correct output is "cannot determine."

Boundary pairs do more work than typical examples per token spent. If you can only afford four demonstrations, make two of them a boundary pair.

### Negative Examples Are the Ones People Skip

A positive example says "this is a bug." A negative example says "this is not a bug, even though it resembles one."

> *(Audio walkthrough)*: In in-context examples: we supply the model with positive and negative few-shot examples so it learns to differentiate between bugs and feature requests.


The second carries the discriminating feature — an explicit request for different behaviour — that the first cannot express. Without negatives, the model generalises from surface form, because surface form is all it has been shown.

[BRANCH: "Can you show me a real example of bad examples causing a production failure?"]
→ Alternative 2: Examples

### Ordering and Recency Effects

Models exhibit position effects. Demonstrations near the end of the prompt tend to weigh more, and label distributions in the example set leak into predictions — a set that is 70% bug biases predictions toward bug regardless of content.

Three practical rules. Balance the class distribution in the examples, or accept a prior you did not intend. Test order sensitivity by shuffling your examples and re-running the evaluation — if accuracy moves materially, your set is doing something other than teaching the rule. Put the most instructive example last if you must choose one position, not the most common one.

And do not shuffle examples at inference time in the hope of robustness. Random ordering means non-reproducible behaviour, and a test suite that cannot be reproduced cannot protect you.

### The Context Budget and the Middle

Every token of example and context competes for the same window. When the window overflows, something is truncated — and the truncation is often invisible to the caller.

Three consequences: cost scales with prompt tokens on every call forever. Latency grows, and the user feels the time-to-first-token. And quality does not improve monotonically with more context — it can degrade.

That last point is counter-intuitive and well documented. Models attend unevenly across a long context. Information at the beginning and end of a long prompt is used more reliably than information in the middle. The effect is not a small calibration error — on retrieval-style tasks it can be the difference between a correct and incorrect answer.

The engineering implication is direct: placement is part of your design, not an accident of assembly order.

### The One That Matters

> **An example set teaches the model what "normal" means. If your set is not representative of production, you have taught it the wrong normal.**

The examples you supply are a specification written in demonstration. Your set is the curriculum you did not mean to teach. Choosing examples is not a afterthought — it is a specification decision, and it deserves the same discipline you applied to the seven specification fields in the last lesson.

### Closing — What to Think About Before Lesson 3

Three questions:

1. Name the five categories of example that earn their place. Which one do people most often skip?
2. Why does an example set teach the model more than just the input-to-label mapping you intended?
3. What's the difference between more examples and better examples? When does quantity not help?

Before Lesson 3 — Structured Outputs and Rationale — think about this: a specification says what must be true of the output. Examples show it. But what if the output needs to be machine-checkable, not just readable? That's the question the next lesson answers.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "What do you mean by 'unrepresentative'? How do you know your examples are biased?"
> **Purpose:** Explain example bias using a training data analogy.
> **Duration:** ~2 min

Think of it this way. Imagine you are teaching someone to identify fruits by showing them pictures. You show three pictures: a red apple, a green apple, and a red apple again. The person learns that fruits are round, red or green, and about the size of an apple.

Now you show them a banana. They might call it a fruit — it is elongated, yellow, and about the right size. But they might also call it an apple, because everything you taught them said fruits are round and red or green. They have been taught the wrong "normal."

Your example set was unrepresentative — it did not include any elongated fruits, any yellow fruits, or any fruits that are not roughly spherical. The person learned a definition of "fruit" that was narrower than the real definition, and they will apply that narrow definition to everything they see.

Now imagine you are the model. Your examples are your training data on the task. If every example is short, clean, and unambiguous, you have learned that "normal" means short, clean, and unambiguous. When a long, messy, ambiguous input arrives, you have no framework for handling it — so you guess based on the closest thing to "normal" you have seen, which is the clean examples. And your guess will be confidently wrong, because nothing in your training told you that real inputs are messy.

The fix is not more apples. It is a banana, a watermelon, a kiwi, and a fruit that is rotten and hard to identify. Coverage of the decision boundary — not count — is what makes an example set useful.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me a real example of bad examples causing a production failure?"
> **Purpose:** Concrete examples of example bias causing production failures.
> **Duration:** ~2 min

Here are three real failures caused by unrepresentative example sets.

**Example 1: The language bias.** A customer support platform deployed a chatbot that classified incoming messages into categories: billing, technical, complaint, and general. The team wrote examples in English — all of them. The chatbot was deployed in India, where many customers wrote in Hindi and Tamil. The chatbot classified Hindi messages as "general" because it had never seen Hindi in its examples. For two months, Hindi-speaking customers' billing complaints were routed to general queues instead of billing, and the billing team never saw them. The fix was not more English examples — it was adding Hindi and Tamil examples to the set.

**Example 2: The format bias.** A document classification system classified legal documents into types: contract, agreement, policy, and procedure. The team wrote examples using formal, structured legal language — "This Agreement is entered into as of the Effective Date." The system worked well on formal documents. But when it received informal internal memos — "Quick reminder about the new holiday schedule" — it classified them as "policy" because they were short and used the word "policy" in passing. The team had never shown the model an informal document, so it had no concept of informal format. The fix was adding edge-case examples: informal memos, emails, and chat messages.

**Example 3: The single-issue bias.** A ticket triage system classified customer support tickets. Every example the team wrote was a single-issue ticket: "App crashes on launch." "Please add dark mode." "Charged twice." The system worked well on single-issue tickets. But real tickets are often multi-issue: "My app crashes AND I was charged twice." The system classified these as the first category it recognized, ignoring the second issue. For three weeks, customers with multiple issues had one issue addressed and the other ignored. The fix was adding multi-issue examples and specifying in the output contract how to handle them — "return all categories that apply, not just the first."

The pattern in all three: **the example set taught the model a definition of "normal" that was narrower than production reality.** The fix is always the same — identify the dimension of bias, add examples that cover that dimension, and verify with a test set that mirrors production. Twenty unambiguous examples do not help if they all share the same bias.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What do you mean by 'unrepresentative'? How do you know your examples are biased?" | After Opening — before "What an Example Actually Teaches" | Alt 1: Analogy |
| 2 | "Can you show me a real example of bad examples causing a production failure?" | After "Negative Examples Are the Ones People Skip" — before "Ordering and Recency Effects" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
