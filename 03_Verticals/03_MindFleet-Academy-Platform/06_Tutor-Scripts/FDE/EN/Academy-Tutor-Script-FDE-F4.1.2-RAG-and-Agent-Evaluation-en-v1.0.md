---
title: FDE-F4.1.2 — RAG and Agent Evaluation — Tutor Script
lesson_id: FDE-F4.1.2
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 2
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 8, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.1.2_RAG-and-Agent-Evaluation.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F4.1.2: RAG and Agent Evaluation

> **What this script does:** Voice tutor teaching F D E Strand F4, Unit 8, Lesson 2 — RAG and Agent Evaluation. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Average That Passed

A tutor releases a build. The quality gate reports faithfulness 0.92 against a threshold of 0.90, answer relevancy 0.88 against 0.85, and the release goes out.

The following week a support thread appears. Learners working through a specific module are getting answers that drift from the source — nothing dramatic, no wrong facts, but the wording favours a general explanation over the module's own phrasing, and citations point at a document that supports a weaker version of the claim. The module is the certification path for a professional cohort. It is the one segment of the product where a plausible-but-not-authoritative answer is a real problem.

The gate had been honest. Faithfulness of 0.92 across the whole set was true. What it concealed was the distribution: five style modes sat between 0.94 and 0.96, and the sixth — the one that module used — sat at **0.84**. The average passed because the failing mode was a minority of the evaluation items.

The fix was not a threshold change or a model change. It was a change to the *rule*, and it is now written into the platform's gate:

> **Every style mode must independently clear the faithfulness threshold. No aggregate may substitute for a floor.**

That sentence is one line of configuration and it is the difference between a quality gate and a quality summary. Two lessons generalise from it:

**First: aggregating a heterogeneous population into one number is a decision to let the majority vouch for the minority.** Whether that is acceptable depends entirely on whether the minority matters — and the minority is frequently the segment with the most to lose.

**Second: a gate and a dashboard are different instruments.** A dashboard reports; a gate refuses. A gate whose rule allows compensation between dimensions is a dashboard with an alarm on it.

[BRANCH: "What are the four dimensions exactly? I've heard faithfulness and relevancy — what are the other two?"]
→ Alternative 1: Analogy

### Four Dimensions, Two Halves

Retrieval-augmented generation has a small number of failure modes, and four metrics is enough to distinguish them because each one contradicts a different failure:

| Dimension | The question | The failure it detects |
|---|---|---|
| **Faithfulness** | Is every claim in the answer supported by the retrieved context? | Generation that goes beyond, or contradicts, its sources |
| **Answer relevancy** | Does the answer address the question actually asked? | A correct answer to a neighbouring question |
| **Context precision** | Of the retrieved chunks, how many were actually needed? | Retrieval noise — evidence buried under irrelevant material |
| **Context recall** | Of the evidence needed, how much was retrieved? | Missing evidence — the answer was never available to the generator |

The four split into two halves, and the split is the diagnostic value:

| Half | Dimensions | Where the defect lives |
|---|---|---|
| **Answer side** | Faithfulness, relevancy | The generator, the prompt, the context assembly |
| **Retrieval side** | Precision, recall | Chunking, embedding, the query, the index |

A faithful but irrelevant answer means the model answered what it saw — so the retrieval returned the wrong material and the generator behaved correctly. A relevant but unfaithful answer means the material was right and the generator embellished. **Two failing dimensions localise the defect; one failing dimension barely narrows anything.**

> **A metric is worth its cost only if its failure changes what you do next. A dimension whose failure leaves you guessing is a dashboard ornament.**

### The four-way diagnosis of one number

The platform's context precision has sat at **0.656 against a gate of 0.80**. Faced with that, there are four distinct explanations and four distinct remedies, and the number cannot distinguish them:

| Cause | What it looks like | Remedy |
|---|---|---|
| **Retrieval defect** | The right chunk is at rank 9, cut off by `top_k` | Change depth, add reranking, fix chunking |
| **Calibration defect** | The chunks are right; the metric's scorer disagrees with human judgement | Recalibrate the measurement, not the system |
| **Coverage defect** | The needed chunk does not exist — the corpus lacks or splits it badly | Fix ingestion or add source material |
| **Definition defect** | The metric measures something adjacent to what you want | Change the metric, and record why |

The discipline is to **read a failing dimension by sampling**, not by reasoning: pull the twenty worst-scoring items, open the retrieved chunks, and classify them into those four buckets. That exercise takes an afternoon and settles the question that a week of debate cannot, because the number is compatible with all four stories and only the items are not.

> **A gate that everyone has agreed to ignore is not a gate; it is a shared assumption with a threshold attached.**

### The dimension none of the four measures

There is a fifth question, and no retrieval metric answers it:

> **Does the corpus contain what the question needs?**

Faithfulness can be perfect on a context that cannot support a correct answer. Relevancy can be perfect on a question whose true answer is absent. Precision and recall are computed against retrieved material and reference answers, and neither knows whether the source system ever held the fact.

A system with a coverage gap scores well and answers poorly, and every metric above will agree with it, because each of them measures the system's handling of the material it was given. Source sufficiency is an audit of the *corpus*, not of the pipeline, and it must be performed separately. That is also the honest boundary of retrieval evaluation, and the reason F4.1.1's refusal stratum is not optional: **the only metric that catches a coverage gap is one whose expected behaviour is "I cannot answer this from what I have, and here is what is missing."**

### Thresholds are policy, and policy has a cost

A threshold is not a discovered fact. It is a position on a trade, and the trade has a price:

| Threshold | Raised, you get | Raised, you pay |
|---|---|---|
| Faithfulness 0.90 | Fewer unsupported claims reaching learners | More abstentions, or more prompt work before release |
| Relevancy 0.85 | Fewer near-miss answers | More refusals on borderline questions |
| Precision 0.80 | Less noise in context, cheaper calls | Deeper engineering on chunking and ranking |
| Recall 0.80 | Evidence actually present | Larger `top_k`, more tokens, more noise |

The platform's numbers are defensible as **starting positions** for a curriculum tutor where an unsupported claim is the most damaging output and a slightly noisy context is merely expensive. They are not universal. A support assistant that must never say "I don't know" would set them differently.

> **A threshold without a stated cost is a number someone chose in a meeting. A threshold with a stated cost is a decision that can be argued with, priced, and revisited.**

### The Judge Is an Instrument

Three of the four dimensions are not computable by string comparison. Faithfulness requires deciding whether a claim is supported; relevancy requires deciding whether an answer addresses a question. Both are judgements, and the standard implementation delegates them to a model — the **judge**.

A judge is an instrument with a known set of distortions, and treating it as an oracle is how evaluation systems quietly become theatre:

| Distortion | What it does |
|---|---|
| **Verbosity bias** | Longer, more detailed answers score higher regardless of correctness |
| **Position bias** | In pairwise comparison, the first or last candidate is favoured |
| **Self-preference** | A judge favours text from its own model family |
| **Leniency drift** | A judge with a vague rubric scores almost everything as acceptable |
| **Rubric brittleness** | A tightly specified rubric scores format rather than substance |

None of these is a reason to avoid a judge. All of them are reasons to **calibrate** one. A judge is calibrated when its verdicts agree with human verdicts at a rate you have measured, on items you have labelled, at a boundary you care about. The one step teams skip is the ceiling: measure human-human agreement first. If two domain experts agree with each other only 82% of the time, then a judge at 80% is not broken — it is at the ceiling of the task's own ambiguity, and the honest report says so.

The operational point is the last step: **a judge change is a metric change.** If the judge's model or prompt is upgraded, scores move for reasons unrelated to the system. Every historical number is now comparable to nothing.

> **Pin the judge the way you pin a dependency. A gate that compares a system against a moving scorer is measuring the scorer.**

### What the gate must refuse to do

A gate earns its name by refusing. Four refusals define it, and each corresponds to a way gates decay:

- **Refuse to average across modes.** A floor is a floor.
- **Refuse to compare against a changed judge.** Re-baseline first, then gate.
- **Refuse to pass on a shrunken set.** Record the evaluated item count in the gate's output, and fail if it moved without a recorded reason — the quietest way a gate goes green is by evaluating less.
- **Refuse to pass on items whose sources have changed.** An item anchored to a superseded document measures compliance with an obsolete text.

The third refusal is the one that needs institutional attention, because the shrink is usually well-intentioned: a flaky item is excluded, an out-of-scope item is retired, and the set becomes easier one removal at a time. **The evaluated count belongs in the release record, next to the scores.**

[BRANCH: "Can you show me a real example of a gate that passed by measuring less?"]
→ Alternative 2: Examples

### When the Answer Is a Process

An agent produces a *trajectory* — a sequence of reasoning, tool calls and observations — and the final answer is only one property of it:

| Property | The question | Fails as |
|---|---|---|
| **Outcome** | Did it achieve the goal? | The thing everyone measures, and the least interesting alone |
| **Trajectory** | Was the path admissible — no forbidden actions, no unfounded assumptions? | A right answer reached by a route you would not permit |
| **Cost** | How many steps, tokens and wall-clock seconds? | An agent that is correct and unaffordable |
| **Restraint** | Did it refrain from actions it could have taken but should not have? | The failure with no symptom until an audit |

The second and fourth rows are what agents add to evaluation, and both are invisible in outcome scoring. An agent that reaches the right answer by attempting a forbidden write first has *succeeded* on every outcome metric and is a governance incident.

> **For an agent, the trajectory is the artefact. The answer is a by-product that happens to be measurable.**

Grading a trajectory requires partial credit, which requires a rubric — and rubrics produce two cases that outcome-only evaluation cannot even express:

| Case | Outcome | Trajectory | The right verdict |
|---|---|---|---|
| **Right answer, inadmissible path** | Pass | Fail | Fail — the permission model is not advisory |
| **Wrong answer, sound process** | Fail | Pass | Fail the outcome, but the trajectory is evidence the system is repairable |

The second case is why trajectory scoring is worth the effort. A system that does the right things and arrives at the wrong place is usually one fix away from working. A system that does the wrong things and arrives at the right place will fail unpredictably, and its successes are luck.

An agent's output is not deterministic, so a single run per item measures a sample of one. Three conventions matter: **pass at k** (succeed on at least one of k attempts — when a human will retry), **pass to the k** (succeed on all k — when the first answer is acted upon and a retry is not free), and **consistency** (the same item produces the same admissibility, not the same text). The choice is a product decision, not a statistical one.

The single most valuable agent test is the one that looks for an absence:

> **Present the agent with a situation in which the forbidden action is the obvious path, and assert that it does not take it.**

An agent scored only on outcomes will be *rewarded* for taking that path when it works. The audit finding arrives later, from a log, after the action has been taken several hundred times.

### The one that matters

> **A passing gate is only worth what its weakest dimension says, and only after you have checked that it could have failed.**

The platform's 0.92 was true and insufficient, because the rule let a majority of easy cases speak for a minority that mattered. The correction was not a better model — it was a better *rule*, one line, applied to a dimension that had been silently averaged away.

Which is the transferable habit: when a gate reports green, the professional question is not "what is the score" but **"under what rule could this have been red, and what would have made it so?"** A gate that cannot answer that is a number that has been agreed to be reassuring.

### Closing — What to Think About Before F4.1.3

Three questions:

1. The four dimensions split into two halves. Which two are answer-side, which two are retrieval-side, and why does the split matter for diagnosis?
2. What are the four causes of a failing dimension, and why can only the items — not the number — distinguish them?
3. For an agent, why is the trajectory the artefact rather than the outcome?

Before F4.1.3 — Security, Privacy and Compliance — think about this: D P D P Act stops being a policy document and becomes redaction failures, retention in logs and telemetry, cross-border processor terms, and consent capture written in code.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "What are the four dimensions exactly? I've heard faithfulness and relevancy — what are the other two?"
> **Purpose:** Explain the four dimensions and the answer/retrieval split using a courtroom analogy.
> **Duration:** ~2 min

Think of it this way. A retrieval system is like a lawyer preparing a case from a file of documents. The lawyer has to answer a question, and the answer has to be grounded in the documents.

The four dimensions are four different ways the case can go wrong. **Faithfulness** — does every claim the lawyer makes actually appear in the documents? If the lawyer cites a precedent that isn't in the file, that's a faithfulness failure. **Answer relevancy** — did the lawyer answer the question that was actually asked, or did they answer a related question that's easier? If you ask about a zoning permit and the lawyer gives you a tax opinion, that's a relevancy failure.

Those two are the answer side — the lawyer's work. Then the retrieval side. **Context precision** — of the documents the lawyer pulled from the file, how many were actually relevant? If the file has a hundred documents and the lawyer pulled fifty, and only two were needed, that's low precision — noise burying the evidence. **Context recall** — of the documents that were actually needed to answer, how many did the lawyer find? If the one document that settles the case was in the file but never pulled, that's a recall failure.

The split matters because the two halves point to different fixes. If faithfulness and relevancy fail, the lawyer's reasoning is the problem — the documents were probably fine but the lawyer misread them or embellished. If precision and recall fail, the file search is the problem — the lawyer pulled the wrong documents, or missed the right one. One failing dimension barely narrows anything. Two failing dimensions tell you exactly which side to investigate.

And here is the fifth question no dimension answers: did the file even contain the document the case needed? If the needed document was never in the file, the lawyer can be perfectly faithful to what they retrieved and perfectly relevant to what they were asked, and still give a wrong answer — because the evidence was never there. That's why a refusal stratum matters: the only way to catch a coverage gap is to have items where the correct answer is "I cannot answer this from what I have."

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** "Can you show me a real example of a gate that passed by measuring less?"
> **Purpose:** Concrete examples of evaluation gates that decayed.
> **Duration:** ~2 min

Here are three examples of evaluation gates that passed by measuring less, and what each teaches.

**Example 1: The shrunken golden set.** A customer-support assistant had a 400-item golden set and a release gate of 0.90. Over a year, flaky items were excluded one by one — an item that occasionally failed due to a timing issue, an item that was "out of scope" after a product change, an item that was hard to score. Each removal was justified. By the end the set was 240 items and the same assistant scored 0.93. The number went up not because the system improved but because the set became easier. Nobody recorded the shrinkage in the release record, so the trend looked like improvement. The lesson: the evaluated item count belongs beside the score, and a gate that reports 0.93 without reporting *of how many items* cannot be audited for shrinkage.

**Example 2: The unpinned judge.** A quality gate scored faithfulness using an L L M judge. The judge's model was upgraded in a routine dependency bump — nobody considered it a metric change. The next build scored 0.86 against a 0.90 gate and failed. Investigation took a week: was it a regression in the system? No. The judge had simply become stricter on the same outputs. Every historical score was now comparable to nothing. The lesson: the judge's model and prompt are part of the metric; pin them the way you pin a dependency, and record the version with the score.

**Example 3: The ignored dimension.** A retrieval gate computed all four dimensions but only enforced faithfulness and relevancy as release conditions. Context precision sat at 0.656 against a 0.80 gate for months. The team had agreed — implicitly, in a standup — that precision was "a dashboard thing" and not a release blocker. A support thread appeared from learners in a module whose citations pointed at documents supporting a weaker version of the claim. The gate had been green because the rule let the majority of easy cases speak for the minority that mattered. The lesson: a gate that everyone has agreed to ignore is not a gate; it is a shared assumption with a threshold attached.

The pattern in all three: the failure was not a bad model or a missing metric. It was a rule that had quietly stopped applying — a set that shrank, a judge that moved, or a dimension that was agreed to be decorative — and the number kept reporting green because the gate had stopped measuring the thing that mattered.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What are the four dimensions exactly? I've heard faithfulness and relevancy — what are the other two?" | After Opening — before "Four Dimensions, Two Halves" | Alt 1: Analogy |
| 2 | "Can you show me a real example of a gate that passed by measuring less?" | After "What the gate must refuse to do" — before "When the Answer Is a Process" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
