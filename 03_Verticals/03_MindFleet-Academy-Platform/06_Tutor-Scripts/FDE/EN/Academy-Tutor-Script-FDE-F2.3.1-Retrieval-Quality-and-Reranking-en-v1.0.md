---
title: FDE-F2.3.1 — Retrieval Quality and Reranking — Tutor Script
lesson_id: FDE-F2.3.1
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 7
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 5, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.3.1_Retrieval-Quality-and-Reranking.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F2.3.1: Retrieval Quality and Reranking

> **What this script does:** Voice tutor teaching F D E Strand F2, Unit 5, Lesson 1 — Retrieval Quality and Reranking. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Metric Went Up

A team improves their retrieval. They add a reranker, tune it for a week, and context precision climbs from 0.66 to 0.79 — nearly at the 0.80 gate. The number is real, the harness is honest, and the improvement is genuine.

Then they ship it. And the product gets worse.

The reranker was tuned to optimise precision — the fraction of retrieved chunks that are relevant. But precision rewards returning fewer, more relevant chunks. The reranker learned to return only the chunks it was most confident about, dropping the ones it was unsure about. Recall dropped from 0.82 to 0.61. The system was returning more relevant chunks when it returned chunks — but it was returning fewer chunks overall, and it was missing the ones that mattered.

The team optimised one metric while reporting the other's name. They improved precision and called it "retrieval quality." But retrieval quality is not one metric. It is two, and they answer different questions.

[BRANCH: "What's the difference between precision and recall? Why do they matter separately?"]
→ Alternative 1: Analogy

### Precision and Recall Answer Different Questions

**Precision** asks: of the chunks I retrieved, how many are relevant? It is a measure of accuracy — how few irrelevant results am I returning?

**Recall** asks: of the relevant chunks that exist, how many did I retrieve? It is a measure of completeness — how many relevant results am I missing?

These are not complementary views of the same thing. They are different questions with different failure modes. A system can have high precision and low recall — it returns only the chunks it is certain about, missing many that are relevant. A system can have low precision and high recall — it returns everything relevant, but also returns many irrelevant chunks.

The reranker failure above is a classic precision-recall tradeoff. The reranker improved precision by becoming more selective, but it reduced recall by dropping chunks that were relevant but scored lower.

### The Metric Pair Localises the Fault

This is the useful part. A pair of numbers, read together, tells you where the problem is:

Low precision, low recall: retrieval is not working at all. Check the embedding model, the index, the fusion.

High precision, low recall: over-selection; the reranker or top_k is too aggressive. Check reranking and top_k.

Low precision, high recall: too much is being pulled in; the threshold is too permissive. Check the similarity floor and top_k.

High precision, high recall: retrieval is fine. The problem is generation, not retrieval.

That table is the entire practical value of separating the metrics. "Retrieval is bad" is not actionable. "Precision is 0.79 and recall is 0.51" points directly at over-selection and a top_k that is too small.

### Recall Has a Floor You Cannot Tune Past

A hard constraint worth stating, because it ends a lot of futile tuning: if the relevant chunk does not exist, no parameter setting will retrieve it.

If the chunking was wrong — if the answer was dislocated across a boundary — no amount of reranking, threshold tuning, or hybrid search will find it. The chunk does not exist as a retrievable unit. The answer is in the corpus but not in a chunk, and the retrieval system cannot see it.

This is why ingestion and chunking are the foundation. No reranker can fix a corpus that was cut wrong. The floor is not a tuning problem — it is an ingestion problem.

### Reranking: The Decision That Must Be Justified

A reranker takes the chunks retrieved by the initial search and reorders them. It can improve precision by promoting the chunks most likely to be relevant and demoting the ones that are not.

But reranking is a decision that must be justified. The reranker's accuracy is itself a metric — how often does it correctly identify which chunks are relevant? A reranker that misranks a relevant chunk below an irrelevant one is not just reducing recall; it is creating the false impression of precision.

The right way to evaluate a reranker is to measure its own accuracy — how often it correctly identifies relevant chunks — and to measure the recall of the system after reranking, not just the precision.

[BRANCH: "Can you show me a real example of the precision-recall tradeoff?"]
→ Alternative 2: Examples

### The One That Matters

> **Precision and recall answer different questions, and a team that optimises one while reporting the other's name will spend a quarter improving a number that made the product worse.**

Retrieval quality is not one metric. It is two, and they must be measured together. A system that looks great on precision but terrible on recall is not a good retrieval system — it is a system that returns few, accurate results and misses many relevant ones. The product gets worse because users stop finding the answers they need.

### Closing — What to Think About Before Lesson 8

Three questions:

1. What question does precision answer? What question does recall answer? Why are they different?
2. What happens when you optimise precision without measuring recall? Why does the product get worse?
3. Why can't recall be tuned past a certain floor? What does that tell you about the relationship between chunking and retrieval?

Before Lesson 8 — Tools, Loops and Control — think about this: retrieval quality determines what the system can find. But what happens when the system can do more than just find things? What happens when it can act — call tools, execute actions, change the world? That's the question the next lesson answers, and it is where text becomes action.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "What's the difference between precision and recall? Why do they matter separately?"
> **Purpose:** Explain precision vs recall using a search party analogy.
> **Duration:** ~2 min

Think of it this way. Imagine you are searching for a missing person in a forest. You have a search team that will bring back people it finds.

**Precision** asks: of the people the team brought back, how many were the missing person? If the team brings back 10 people and only 1 is the missing person, precision is 10%. The team is bringing back many irrelevant people.

**Recall** asks: of the missing person's possible locations, how many did the team search? If the person could be in 10 locations and the team searched 8 of them, recall is 80%. The team missed 2 locations.

Now here's the key insight. These are different problems with different fixes:

- If precision is low, the team is bringing back too many irrelevant people. The fix is to make the team more selective — to bring back only the people it is confident are the missing person. But this might reduce recall, because the team might skip locations it is unsure about.

- If recall is low, the team is not searching enough locations. The fix is to search more locations. But this might reduce precision, because the team might bring back more irrelevant people from the additional locations.

A team that only measures precision might think it is doing great — it only brings back the people it is sure about. But if it is only searching 50% of the forest, it is missing half the possible locations. The missing person is in the 50% the team did not search, and no amount of precision in the searched areas will find them.

That is exactly what happened to the retrieval team. They improved precision by being more selective, but they reduced recall by searching fewer areas. The product got worse because users could not find answers in the areas the system was no longer searching.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me a real example of the precision-recall tradeoff?"
> **Purpose:** Concrete examples of precision-recall tradeoffs in production.
> **Duration:** ~2 min

Here are three precision-recall tradeoff failures from production systems.

**Example 1: The aggressive reranker.** A product support platform deployed a retrieval system with a reranker. The reranker was tuned to optimise precision — it promoted the chunks it was most confident about and demoted the rest. After a week, precision climbed from 0.66 to 0.79. But recall dropped from 0.82 to 0.61. The reranker was correctly identifying the most relevant chunks — but it was dropping chunks that were relevant but scored lower. Users asking about niche features, which were covered in lower-scoring chunks, started receiving "no results" because the reranker had demoted those chunks below the return threshold. The product got worse for exactly the users who needed it most.

**Example 2: The permissive threshold.** A regulatory compliance platform deployed retrieval with a low similarity threshold — 0.30. The team wanted high recall, so they set the threshold low to ensure they never missed a relevant chunk. But the low threshold meant the system returned many irrelevant chunks — compliance text from unrelated regulations, boilerplate legal language, general policy statements. Precision dropped to 0.41. Users had to sift through many irrelevant results to find the one relevant chunk. The team had high recall but low precision, and the user experience was terrible. The fix was not to raise the threshold arbitrarily — it was to build an evaluation set, measure the distribution of relevance scores for known-relevant chunks, and set the threshold at a level that balanced both metrics.

**Example 3: The small top_k.** A knowledge management platform deployed retrieval with top_k set to 3 — the system returned only the top 3 chunks. The team thought 3 was enough because the most relevant chunk was usually in the top 3. But for complex questions that required information from multiple chunks, the top 3 were not enough — the system was missing relevant chunks ranked 4, 5, and 6. Recall dropped to 0.58. Users asking complex questions received incomplete answers. The fix was not to increase top_k to 100 — it was to increase it to 8, which captured the additional relevant chunks without overwhelming the context window.

The pattern in all three: **optimising one metric without measuring the other made the product worse.** The fix is always the same — measure both precision and recall, understand what each metric tells you, and tune the system against the combination, not against a single number.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What's the difference between precision and recall? Why do they matter separately?" | After Opening — before "Precision and Recall Answer Different Questions" | Alt 1: Analogy |
| 2 | "Can you show me a real example of the precision-recall tradeoff?" | After "Reranking: The Decision That Must Be Justified" — before "The One That Matters" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
