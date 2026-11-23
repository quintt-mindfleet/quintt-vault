---
title: FDE-F1.2.3 — Model Internals and Selection — Tutor Script
lesson_id: FDE-F1.2.3
strand: F1
strand_title: "Foundations and Core Engineering"
sequence: 6
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F1, Unit 2, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F1-Foundations-and-Core-Engineering/F1.2.3_Model-Internals-and-Selection.md
estimated_audio_duration: 14 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F1.2.3: Model Internals and Selection

> **What this script does:** Voice tutor teaching F D E Strand F1, Unit 2, Lesson 3 — Model Internals and Selection. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Model Is a Component, Not the Product

There's a conversation that recurs in every A I product team, and it's almost always the wrong conversation:

> "Which model should we use?"

It sounds like an engineering question. It's actually five questions wearing a coat. And the team that picks a model without answering those five has not made a decision. It has made a default — and it will discover the trade-offs one invoice or one incident at a time.

The model is a component. It has a price, a latency, and a failure mode. It is not the product. Engineers who confuse the two build something that cannot be changed and cannot be costed.

This is the last lesson in Strand F1, and it's the one where everything so far comes together. F1.2.1 said the endpoint is a promise under failure. F1.2.2 said throughput is a promise under load. This chapter says model choice is a promise you can revise — provided you wrote down why you made it.

[BRANCH: "Why is picking a model five questions? What are they?"]
→ Alternative 1: Analogy

### The Five Questions

Let me answer the question properly. "Which model?" is actually five questions:

**1. Which task?** Classification, extraction, reasoning, generation, summarisation — these have different quality ceilings. A model that's excellent at classification might be terrible at extraction. You're not asking "which is smartest." You're asking "which fails less often on the twenty examples I care about."

**2. What does the task cost to get wrong?** A mis-labelled support ticket and a mis-stated compliance obligation are not the same error. If a wrong answer in your system costs a regulatory fine, you need a more expensive model than if a wrong answer just means a customer gets a slightly confused email.

**3. What latency does the user tolerate?** Streaming to a human reading a paragraph is different from a synchronous call inside an A P I that another system waits on. Time to first token dominates perceived speed for streaming. Total completion time dominates for synchronous callers.

**4. What is a turn worth?** A tutor turn priced at ₹3 has a different ceiling than an internal batch job. Price per million tokens is the vendor's unit. Your unit is cost per completed turn — which includes prompt tokens, output tokens, retries, and the share of failed turns you paid for and threw away.

**5. What are you allowed to do with the data?** Residency, retention, training use, processor terms. These are constraints, not preferences. For an Indian enterprise deployment, this is often the deciding axis, and it's not an engineering preference you can negotiate after the fact.

### Benchmarks Shortlist. Your Set Decides.

Leaderboards rank models on benchmarks you don't run, on data you don't have, for tasks you may not be building. They're a starting point for a shortlist and nothing more.

What actually differs, and what you must measure yourself:

**Task accuracy.** Two models can be within a point of each other on a benchmark and differ by 30 percentage points on your extraction task, because your task has a specific structure — long documents, domain vocabulary, a fixed output schema. Score on your own 20-50 item evaluation set, with answers you know are correct.

**Output validity.** A model that reliably returns valid J SON saves you an entire repair layer. A model that occasionally wraps J SON in prose forces you to build one — and that repair layer is now a component you must test and maintain. Count invalid outputs as incorrect, not as a near miss.

**Latency.** Measure your own p50 and p95 end-to-end, on your actual payload sizes. Not vendor claims.

**Cost per successful turn.** A cheap model that fails one turn in five and needs a retry is frequently more expensive than the pricier model that succeeds. Compute cost per *successful* outcome before comparing.

**Determinism.** If your tests assert on generated content and the model is non-deterministic, your test suite has a hidden input: the model's mood. Pin determinism where the provider allows it, or assert on properties rather than exact strings.

### Tiers and Routing

One model is almost always the wrong answer. Real systems use several models for different jobs, because most requests in a product are easy and a minority are hard.

| Job | Characteristics | Appropriate tier |
|---|---|---|
| Classify, route, tag | Short input, fixed output set, high volume | Smallest capable model |
| Extract into a schema | Medium input, strict output shape | Small-to-mid, evaluated on schema validity |
| Generate over retrieved context | Long input, quality visible to user | Mid-to-large |
| Multi-step reasoning, planning | Long input, errors expensive | Largest you can justify, with evaluation proving it |

The arithmetic: consider 10,000 turns a day. Model A costs ₹0.20 per turn and gets 82% accuracy. Model B costs ₹2.00 per turn and gets 94% accuracy. A tenfold cost increase for twelve points. Whether that's worth it depends entirely on what a wrong answer costs.

But the genuinely useful move is the third option: **route by difficulty.** Send the 80% of turns that are simple to Model A, and the 20% that are hard to Model B. If routing is accurate, you get most of B's quality at roughly a fifth of its cost.

The catch: the router is itself a model call and can be wrong. A cheap classifier that misroutes a hard question to the small tier produces a confidently bad answer — which is worse than a slow good one. Routers must be evaluated as components, with their own accuracy measurement.

### Where the Routing Decision Lives

This is the design decision that separates a changeable system from a locked one.

> *(Audio walkthrough)*: In gateway routing: the application request hits the gateway, which routes dynamically to provider A, provider B, or a self-hosted model based on routing table policies.


If routing lives in application code, a tier adjustment is a code change, a review, a test cycle, and a deploy. If routing lives in the gateway's configuration, it's a configuration change with an audit trail.

The MindFleet Academy Platform took the second position deliberately. A swap is a config change, so the exit from any single provider is always available and never requires re-architecture. Per-model rate limits and budgets are enforced at one choke point. Every call passes through the same place, so model, latency, and cost are logged uniformly.

The cost of this design is real: the gateway is a dependency on the critical path for every model call. Centralisation buys control and sells a single point of failure — which is precisely why it needs a health check, a fallback route, and a timeout.

[BRANCH: "Can you show me what a model swap without a gate looks like?"]
→ Alternative 2: Examples

### The Swap Gate: Eval-Equivalence Before Migration

Models change underneath your decision — new versions, deprecations, better prices, a provider's outage, a sovereignty requirement. You will eventually swap, and the question is whether the swap is a decision or an accident.

A swap without measurement is an uncontrolled experiment performed on your users, with your quality metrics as the dependent variable and no control group.

The gate has three components:

**1. A fixed evaluation set.** A golden question-and-answer set, stable over time, so scores are comparable across candidates. The stability is the point — a set that changes with the product measures nothing over time.

**2. A quality threshold that must be met on the candidate, not on the incumbent.** The platform's threshold is a faithfulness score of ≥ 0.9 on the golden set. A candidate that scores below the threshold does not migrate, regardless of cost or speed advantage.

**3. Explicit approval.** A human accepts the evidence. The gate is not automatic, because a threshold can be met on the set and still be the wrong decision for reasons the set does not capture.

**Why faithfulness and not accuracy?** Retrieval-grounded systems can fail in a way plain accuracy misses: the answer is fluent, plausible, and not supported by the retrieved context. A hallucination is not merely wrong — it is unsupported. Faithfulness measures whether the generated answer is grounded in what was retrieved. For a governance platform, this is the primary quality axis, because an ungrounded answer is a liability in a way an imperfectly worded grounded answer is not.

### How to Run a Swap Safely

Six steps:

1. Score the **incumbent** on the golden set now. Without a baseline, you cannot interpret the candidate's score.
2. Score the **candidate** on the identical set, identical prompts, identical retrieval.
3. Compare not just the mean but the **distribution** — a candidate can match the average while failing a category entirely.
4. **Shadow** the candidate on real traffic if the system allows, comparing outputs offline before any user sees them.
5. Log `model_version` on every call from the day the system launches, so after a swap you can attribute any change in quality, latency, or cost.
6. Change the routing configuration — not application code — and keep the old route available for rollback.

Step 5 is the one teams most often skip and most often regret. If model version is not recorded per call, then after a swap every metric moves and you cannot tell whether the cause was the model, a deploy, a traffic shift, or the season.

### The One That Matters

> **The model is a component with a price, a latency and a failure mode — not the product.**

The engineers who get this wrong build something defensible only by staying exactly as it is. The ones who get it right can answer "why this model?" with a measured table, and can answer "what happens when it is retired?" with a configuration change.

This is the same discipline as the rest of the strand, applied to a different object. F1.2.1 said the endpoint is a promise under failure. F1.2.2 said throughput is a promise under load. This chapter says model choice is a promise you can revise — provided you wrote down why you made it.

### Closing — What to Think About Before Strand F2

Three questions:

1. "Which model?" is five questions. Name them. Why is picking a default without answering them dangerous?
2. What's the difference between cost per turn and cost per successful turn? Why does the second matter more?
3. What's the swap gate? Why must it test the candidate on the same set as the incumbent?

Before Strand F2 — Applied A I and Agentic Systems — think about this: Strand F1 gave you the engineering foundations. You can validate at the boundary, keep promises under load, and document a model decision. But now the question stops being "is the service correct" and becomes "was the task even specified well enough to be correct about." Strand F2 is about specifying the task, building A I systems that work, and evaluating whether they actually work.

**End of Strand F1.** You have built a validated boundary, a service that keeps its promise under load, and a documented model decision with a gate on changing it.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "Why is picking a model five questions? What are they?"
> **Purpose:** Explain the five axes of model selection using a car-buying analogy.
> **Duration:** ~2 min

Think of picking an A I model like buying a vehicle for a specific job.

"Which vehicle should I buy?" sounds like one question. It's actually five:

**1. Which task?** Are you transporting people, hauling cargo, driving off-road, or racing? A school bus and a sports car are both "vehicles," but they're built for completely different jobs. Asking "which is the best vehicle?" without knowing the task is meaningless. Asking "which model fails less often on my extraction task?" — not "which is smartest?" — is the right question.

**2. What does it cost to get wrong?** If you're driving a school bus and you get it wrong, children are injured. If you're driving a go-kart on a private track and you get it wrong, you bruise your pride. The cost of error determines how much you should spend on safety features — on model quality.

**3. What does the user tolerate?** A delivery van can take ten minutes to reach its destination. A Formula 1 car must respond in seconds. If your user is waiting for a streaming response, time to first token matters. If your user is an A P I caller, total completion time matters. Latency tolerance is a user-experience constraint, not a technical preference.

**4. What is each trip worth?** A taxi charges per kilometre. But what matters is cost per successful trip — including the trips that went to the wrong address and the fuel wasted getting there. A cheap car that breaks down often is more expensive per successful trip than a pricier car that doesn't. Cost per successful turn, not price per token.

**5. What are you allowed to do?** Can you drive on public roads? Do you need a commercial licence? Are there emission restrictions? These are legal constraints, not preferences. In model selection, data residency, retention policies, and processor terms are legal constraints that can eliminate an otherwise ideal model.

The team that picks a model without answering those five has not made a decision. It has made a default. And defaults have consequences — on invoices, on incident reports, and on regulatory findings.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me what a model swap without a gate looks like?"
> **Purpose:** Concrete examples of ungated model swaps and how they fail.
> **Duration:** ~2 min

Here are two real model swaps that went wrong, and how a gate would have prevented each one.

**Example 1: The silent quality regression.** A customer support platform was using Model A for generating responses to customer queries. Model A cost ₹0.50 per turn and achieved 88% accuracy on their evaluation set. The provider announced a new version — Model B — with better benchmark scores and lower pricing (₹0.40 per turn). The team swapped without testing on their own set, assuming the benchmark improvement meant quality improvement. For the first two weeks, nothing seemed wrong. But their evaluation set included 30 questions drawn from actual customer queries — long, multi-part, with domain-specific vocabulary. Model B's benchmark improvement was on general knowledge tasks, not on structured extraction over long documents. On the team's set, Model B scored 79% — a 9-point drop. For a month, customer responses were subtly worse. No one noticed because the responses were fluent — they just weren't quite right. A gate would have required Model B to score ≥ 88% on the golden set before migrating. The swap would not have proceeded.

**Example 2: The embedding invalidation.** A knowledge management platform used an embedding model to convert documents into vectors for retrieval. After a year, a new embedding model with better benchmark scores became available. The team swapped it without considering the consequences. The new model produced vectors in a different dimensional space. Every previously stored vector was now in the wrong space — similarity scores between documents were meaningless. Retrieval quality collapsed overnight. The platform returned irrelevant documents. The fix wasn't just swapping the model — it was re-embedding the entire corpus, a migration that took two weeks of downtime and cost significant compute. The lesson: **changing a generation model is a configuration change. Changing an embedding model invalidates every vector you've stored.** Embedding models are stickier — choose deliberately and early, and keep one model across related corpora.

The pattern: **a swap without measurement is an uncontrolled experiment on your users.** The gate — fixed set, quality threshold, human approval — is what turns a swap from an accident into a decision. Log the model version on every call, so after a swap you can attribute what changed. And keep the old route available for rollback, because even a gated swap can be wrong for reasons the evaluation set didn't capture.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Why is picking a model five questions? What are they?" | After Opening — before "The Five Questions" | Alt 1: Analogy |
| 2 | "Can you show me what a model swap without a gate looks like?" | After "Where the Routing Decision Lives" — before "The Swap Gate" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
