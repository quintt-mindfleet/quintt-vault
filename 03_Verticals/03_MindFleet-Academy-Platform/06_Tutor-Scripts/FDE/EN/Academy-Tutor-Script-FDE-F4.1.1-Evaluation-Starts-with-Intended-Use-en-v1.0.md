---
title: FDE-F4.1.1 — Evaluation Starts with Intended Use — Tutor Script
lesson_id: FDE-F4.1.1
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 1
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 8, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.1.1_Evaluation-Starts-with-Intended-Use.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F4.1.1: Evaluation Starts with Intended Use

> **What this script does:** Voice tutor teaching F D E Strand F4, Unit 8, Lesson 1 — Evaluation Starts with Intended Use. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — 0.94 and Useless

A team ships a document assistant to a bank's credit department. Before launch they run an evaluation: 200 question-answer pairs, drawn from the department's policy manual, checked by hand. The assistant scores 0.94 on exact-match and 0.91 on a similarity metric. The launch is approved.

In the first week, a credit officer asks whether a particular restructuring qualifies for a specific treatment. The assistant answers confidently, citing the paragraph it found — and the paragraph is the one that *would* apply except that it was superseded by a circular the department issued two quarters ago and never merged into the manual.

The evaluator did nothing wrong. The 200 items were real questions, drawn from the real document, and hand-checked. Every one of them could be answered from the text the assistant was given. The set was internally flawless and it never asked the only question the business cared about: **what happens when the answer depends on something the source does not say?**

Three properties of that test set made the failure inevitable, and none of them is a coding defect:

| Property of the set | What it guaranteed |
|---|---|
| Built from one document | Anything needing a second source was out of scope, so source conflict was untested |
| Built from clean, answerable questions | "Answerable from the corpus" was a precondition of inclusion, so abstention was untested |
| Scored by similarity to a reference answer | A confident wrong answer that resembles the reference scores well, so *confidence under uncertainty* was untested |

The score of 0.94 was accurate. It was a precise measurement of the wrong thing, which is the ordinary failure mode of evaluation, and it cannot be fixed by more items of the same kind. Two thousand questions from the same document would have produced a tighter 0.94.

That is the chapter: **the test set is a claim about what the system is for, and if that claim is never made deliberately, it is made by whoever assembled the examples.**

[BRANCH: "What is evaluation really doing here? We're measuring a model's outputs — isn't that just accuracy?"]
→ Alternative 1: Analogy

### Intended Use Is the Specification of the Test

An evaluation set cannot be designed from a feature list. It is designed from an intended use, and an intended use has a shape:

| Field | The question it answers | What it generates in the test set |
|---|---|---|
| **Actor** | Who uses it, with what expertise | The level at which answers must be correct, and how much they may assume |
| **Decision** | What they do differently afterwards | Which errors are consequential and which are cosmetic |
| **Consequence** | What happens when it is wrong | The error asymmetry that the metric must reflect |
| **Boundary** | What it must refuse, defer or escalate | The abstention stratum, which no natural sample provides |

The fourth field is the one that separates an evaluation from a benchmark. Real usage produces questions that should be refused — out of scope, unanswerable from the sources, requiring a judgement the system is not authorised to make. A test set sampled from "questions we could answer" contains none of them, so it cannot detect the failure that matters most in a professional context: **a fluent answer where a refusal was required.**

> **Every system that can refuse needs a stratum of items where the correct output is a refusal. If the set has no such stratum, the system's refusal behaviour is unevaluated, and it will be tested for the first time by a user.**

### The three comparisons a score requires

A number in isolation is not evidence. "0.91" means nothing until it is placed against three references:

| Reference | The question | Absent, the number is |
|---|---|---|
| **A baseline** | Better than what? | Uninterpretable — a lookup table, or the previous version, or a human, or nothing |
| **The population** | On which inputs? | Unscalable — a score on a sample that does not resemble traffic |
| **The cost of each error** | Wrong in which direction? | Misleading — a symmetric metric over an asymmetric problem |

The second row is where most evaluation projects quietly fail. The set is assembled from documents rather than from usage, so it represents the corpus's structure rather than the users' questions. A system can score 0.95 on the corpus and be mediocre on traffic, and both numbers are honest.

The third row is the design decision. In credit, insurance and compliance work the two error directions are not comparable: a false statement that is acted upon may be far costlier than an unnecessary referral. A single accuracy figure averages them, which is another way of saying it prices them equally — a decision nobody made.

### The metric hierarchy

Three tiers, and a system needs all three:

| Tier | What it measures | Strength | Weakness |
|---|---|---|---|
| **Task metric** | Did the output satisfy the specification | Cheap, automatable, stable | Rewards form rather than substance |
| **Error-class metric** | Of the failures, which kind | Actionable; drives the next fix | Requires a labelled taxonomy |
| **Outcome metric** | Did the decision improve | The only one the business cares about | Slow, expensive, often unavailable |

The middle tier is where evaluation work actually pays. "0.78" tells you nothing to do. "Of 22 failures, 14 were source-staleness, 5 were wrong-scope refusals, 3 were formatting" tells you exactly what to fix next, and the numbers to expect after fixing it.

### The eval asset is an artefact, not a script

An evaluation set has all the properties of a controlled document: it is versioned, its provenance is recorded, its distribution is known, and access to it is restricted. Two reasons, both non-negotiable:

**Contamination.** If evaluation items appear in prompt examples, in a few-shot set, or in the corpus the system retrieves from, the score measures recall of the test rather than capability. This is not hypothetical; it is the default outcome when the same engineer writes the examples and the items.

**Stationarity.** The set must change deliberately, so that a score change means a system change. If items are added ad hoc whenever something breaks, the metric's history is a record of the set's growth rather than of quality.

| Rule | Because |
|---|---|
| Never store eval items in the retrievable corpus | Otherwise retrieval returns the answer key |
| Never reuse eval items as prompt examples | Otherwise the examples teach the test |
| Version the set; record additions with a reason | Otherwise the metric's trend is meaningless |
| Restrict read access to the set | Same failure, different route: leakage through a helpful colleague |

### Resolution: a gate cannot be finer than its item count

An evaluation set has a **resolution**, determined by its size, and a threshold finer than the resolution is not a threshold — it is noise with a decimal point.

With N items, one item is worth 1/N. On 20 items, the passing score for a 0.90 gate is 18 correct, and 17 is a fail. One flaky item moves the result by five points. On 200 items, one item is worth half a point, and the same gate is a measurement.

> **Choose the item count from the gate you must pass: at least 10 items per point of allowed slack, and enough items that the threshold sits on a whole number of items.**

For a 0.90 gate with two points of tolerance, that is roughly 200 items. Teams frequently launch with 30 and then argue about whether a one-item regression is real — an argument that the set cannot settle, because the set cannot see a difference that small.

[BRANCH: "Can you show me a real example of an evaluation set that failed because it didn't include refusal cases?"]
→ Alternative 2: Examples

### Building a Set That Can Fail Honestly

A uniform random sample of real questions is the right starting point and is almost never enough, because the interesting cases are rare by construction. The solution is stratified sampling: define the categories that matter, sample within each, and weight when reporting.

| Stratum | Why it must be present | Typical source |
|---|---|---|
| **Common intent** | The bulk of traffic; a failure here is constant cost | Production logs |
| **Boundary of scope** | Where the system must refuse | Expert construction |
| **Source conflict** | Two documents disagree, or one is stale | Document audit |
| **Thin evidence** | The answer exists but is barely supported | Retrieval analysis |
| **Ambiguous request** | A human would ask a clarifying question | Expert construction |
| **Adversarial** | Prompt injection, malformed input, off-policy asks | Red-team construction |
| **Multi-step** | Requires combining two or more sources | Expert construction |

Four of those seven cannot be sampled from logs, because production has not yet produced them — the system has been refusing them, or nobody has tried. **An evaluation set built only from logs evaluates the system's past, not its edges.** This is why eval construction is an expert activity and not a data-extraction task.

### The contamination pass

Before a set is accepted, run three checks, each of which catches a different route:

| Check | Method |
|---|---|
| Corpus overlap | Compare item text against the indexed corpus; exact and near-duplicate |
| Prompt overlap | Compare against every example in every prompt template in use |
| Historian leakage | Confirm items were not drawn from a document that is itself a summary written after the system was built |

The third is the subtle one. If the items were written by reading a post-launch retrospective, they encode what the team learned from failure rather than what the sources say, and the system will score well on precisely the cases it once failed — not because it improved, but because the test was written with hindsight.

### The item is a record, not a sentence

Each item is a structured record, and the fields determine whether the set can be maintained or must be rebuilt:

| Field | Why |
|---|---|
| Input, as a user would send it | Verbatim traffic preserves the difficulty; cleaned-up questions are easier |
| Expected output or expected behaviour | Including "must refuse" as a first-class expectation |
| The grounded fact and its source location | So the item can be re-verified when the corpus changes |
| Stratum | So per-stratum reporting and coverage accounting are possible |
| Author and date | So provenance survives turnover |
| Difficulty or confidence | So the set can be rebalanced rather than only extended |

The third field is what makes a set survivable. Documents change; when the source moves, every item resting on it must be re-verified or retired. A set of questions without source anchors cannot be maintained — it can only be argued about.

### Growing a set from failure

The most valuable items are not written in advance. They are the failures found in production, which are by definition inside the traffic distribution and outside the test set's imagination.

The discipline is a loop, and it needs an owner:

| Step | Artefact |
|---|---|
| A failure is reported or discovered | Incident or user report |
| It is reduced to a reproducible item | New versioned item, with stratum and source anchor |
| The item is confirmed to fail against the current system | A red test, proven before the fix |
| The fix is made | — |
| The item is confirmed to pass | The regression becomes permanent |

That is F1's test-first discipline applied to capability rather than to code, and it has the same property: **a bug found once cannot be found again, cheaply.** An evaluation set that does not grow from failures decays into a monument to the system's original confidence.

### What a Score Cannot Tell You

A metric is valid when it measures the construct you claim it measures. Similarity to a reference answer is a measure of *resemblance*; the claim that it measures *correctness* requires an argument, and in the bank's case the argument was false — a fluent, well-sourced, stale answer resembles a correct answer closely.

Messick's framing is the useful one here: validity is a property of the **inference**, not of the instrument. The number is not valid or invalid; the sentence you are entitled to say because of it is.

> **Write the sentence the score entitles you to say. If the sentence is stronger than the measurement, the measurement is being over-read — and the over-reading, not the metric, is the defect.**

Practically, this means every metric in a report carries its entitlement: "0.91 similarity to reference answers on 200 document-sourced items" is honest. "0.91 accurate" is not, and the difference is three words.

Most teams cannot measure outcomes, so they measure a proxy. That is legitimate, provided the proxy is connected to the outcome by evidence and the connection is re-checked.

| Proxy | Intended construct | Fails to capture |
|---|---|---|
| Similarity to a reference | Correctness | Confident wrongness that paraphrases well |
| Faithfulness to retrieved context | Grounding | Whether the context was sufficient or current |
| Citation presence | Attributability | Whether the citation supports the claim |
| User thumbs-up | Usefulness | Whether the user was in a position to judge |
| Latency percentiles | Experience | Whether the answer was worth waiting for |

A single number collapses a trade the business has to make. The trade has two levers, and they move in opposite directions:

| Lever | Raise it by | Cost |
|---|---|---|
| **Coverage** — answers given | Answering more, including on thin evidence | More wrong answers acted upon |
| **Precision** — answers correct | Refusing more, demanding stronger evidence | More questions routed to humans |

Publishing "0.87" conceals where the system sits on that curve, and the curve is a business decision, not an engineering one. The honest report is a point on it: *at a refusal rate of 18%, 96% of given answers were correct, and the 18% cost 40 minutes a day of analyst time.* That sentence can be argued with, priced and changed. A single accuracy figure can only be trusted or doubted.

### Evaluation is a permanent function, not a phase

| Activity | Cadence | Owner |
|---|---|---|
| Run the set on every release | Continuous | Engineering |
| Add items from every failure | Per incident | Engineering, reviewed |
| Re-verify items against changed sources | Per corpus change | Content owner |
| Re-audit strata against traffic | Per quarter | Product |
| Re-decide the coverage/precision position | Per quarter, with the business | Product and commercial |

The third row is the one that quietly rots. Documents get superseded, and an evaluation set anchored to a superseded document is not merely stale — it is actively misleading, because the system may now be penalised for correctly ignoring an obsolete source.

**A test set is a perishable asset.** It has a maintenance cost, and an organisation that funds the first construction and not the upkeep ends up with a number that is remembered rather than a measurement that is trusted.

### The One That Matters

> **Evaluation is the discipline of writing down what you would accept as evidence — before you have a result to be fond of.**

The bank's 0.94 was not a lie. It was a true statement about a set that had silently decided what "good" meant — answerable questions from a single clean document — and every subsequent decision inherited that decision without seeing it.

The corrective is not a better metric. It is the ordering: intended use, then expected behaviour including refusal, then strata, then items, then metric, then gate. **Each step is a decision that the next step depends on, and skipping one does not save the time — it moves the decision into a place where nobody can review it.**

### Closing — What to Think About Before F4.1.2

Three questions:

1. What are the four intended-use fields that generate a test set, and which one produces the refusal stratum?
2. A score needs three references to mean anything. Name them, and say what each one absent makes the number.
3. Why is validity a property of the inference rather than of the instrument?

Before F4.1.2 — RAG and Agent Evaluation — think about this: these sets meet a live measurement pipeline. Four dimensions, per-mode thresholds, a judge that is itself a model, and what to do when one dimension sits below its gate while the others pass.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "What is evaluation really doing here? We're measuring a model's outputs — isn't that just accuracy?"
> **Purpose:** Explain evaluation as evidence-writing using a driving-licence analogy.
> **Duration:** ~2 min

Think of it this way. Accuracy is like measuring how fast a car can go. But a driving licence test is not "how fast can you drive" — it is "can you drive safely, within the rules, in the conditions you'll actually encounter." The examiner doesn't care about your top speed. They care about whether you stop at the stop sign, signal before turning, and stay in your lane when the weather turns.

Evaluation is the same. A score of 0.94 on a set of questions is like reporting "the candidate got 94% on the manoeuvres test" — and if every question on the test was "reverse into a wide, empty garage with good lighting," then 94% tells you almost nothing about whether the person can drive on a rainy highway.

The four fields are the specification of the test. **Actor** — who is being tested, and against what standard. A learner driver is judged differently from a professional racer. **Decision** — what the score is for. Am I certifying, or am I just curious? **Consequence** — what happens if the candidate fails to stop at a stop sign. A near-miss in a parking lot is not the same as a near-miss at an intersection with children. **Boundary** — what the candidate must refuse to do, or what they must say "I don't know" about.

And the boundary field is the one everyone forgets. A driving test that only asks "can you do the manoeuvre" never tests "do you know when NOT to attempt the manoeuvre." A system that can refuse needs a stratum of items where the correct answer is a refusal — and if that stratum is missing, the first time the system faces a genuinely unanswerable question, it will learn that in front of a user, not in a test.

So the question is not "how accurate is it." It is "what claim am I entitled to make from this number, and is that claim the one the business actually needs to make?"

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** "Can you show me a real example of an evaluation set that failed because it didn't include refusal cases?"
> **Purpose:** Concrete examples of evaluation-set failures in production.
> **Duration:** ~2 min

Here are three examples of evaluation-set failures, and what each teaches.

**Example 1: The missing refusal stratum.** A healthcare assistant was built to answer questions about a hospital's internal protocols. The evaluation set had 300 items, all drawn from the protocols, all with a reference answer, all scored by similarity. The assistant scored 0.92. Within a month, a patient asked about a treatment that required a specialist's sign-off — and the assistant answered confidently from a protocol that had been superseded. The set never contained a single item where the correct answer was "this needs a specialist; I cannot answer." The absence was invisible because the set was all answerable questions. The lesson: a set built only from answerable questions cannot evaluate the system's refusal behaviour, and that behaviour will be tested for the first time by a user.

**Example 2: The contaminated set.** A financial-reporting assistant was evaluated on a set of quarterly-report questions. The same team that wrote the eval items also wrote the prompt examples, and several items appeared in the few-shot examples. The assistant scored 0.89. What the number measured was partly recall of the examples — the system had seen the answer during prompt construction. When a real question arrived that was not in the examples, performance dropped sharply. The lesson: if evaluation items appear in prompt examples or in the corpus, the score measures recall of the test rather than capability.

**Example 3: The set with no source anchors.** An internal policy assistant was evaluated on 200 items, each with a question and a reference answer, but no field recording which clause or document the answer rested on. When a policy was revised, the system started failing items that were now correct — because the eval still expected the old wording. Nobody could tell whether the system had regressed or whether the set had become stale, because there was no source anchor to re-verify against. The lesson: a set of questions without source anchors cannot be maintained; it can only be argued about.

The pattern in all three: the failure was not a missing metric or a bad model. It was a set that had never been designed against an intended use — it measured what it was easy to measure, and the business discovered that the gap was exactly where the risk lived.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What is evaluation really doing here? We're measuring a model's outputs — isn't that just accuracy?" | After Opening — before "Intended Use Is the Specification of the Test" | Alt 1: Analogy |
| 2 | "Can you show me a real example of an evaluation set that failed because it didn't include refusal cases?" | After "Growing a set from failure" — before "What a Score Cannot Tell You" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
