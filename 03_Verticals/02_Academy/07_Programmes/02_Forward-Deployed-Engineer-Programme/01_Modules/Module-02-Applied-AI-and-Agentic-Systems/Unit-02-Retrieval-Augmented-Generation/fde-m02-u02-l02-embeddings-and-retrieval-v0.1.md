---
title: "FDE M2 U2 L2 — Embeddings and Retrieval"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m02-module-overview-v0.1]]"
  - "[[fde-m02-source-and-lesson-review-v0.1]]"
  - "[[fde-graduate-capability-map-v0.1]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|F2.2.2_Embeddings-and-Retrieval]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Modules/Module-02-Applied-AI-and-Agentic-Systems/Unit-02-Retrieval-Augmented-Generation/fde-m02-u02-l02-embeddings-and-retrieval-v0.1.md"
tags: [academy, fde, applied-ai, learner-lesson, locked]
---

# Embeddings and Retrieval

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


**Founder-reviewed and approved written lesson.** The Founder approved all FDE lessons as authored. This is not learner-release approval, a tutor script, a provided coding agent or an implemented practice environment. The linked original source and its detailed labs are retained in the FDE archive; technical/source checks and other release gates remain separate.

## Step 01 — Close in space, wrong in fact | Opening hook

A fictional help application searches for “What happens if a case ID is missing?” It returns a passage about valid case IDs but omits the sentence about missing ones. The words are related, yet the passage does not answer the question. Retrieval quality is not the same as a plausible similarity score.

## Step 02 — What you will learn | Learning purpose

Describe embeddings, dense and lexical retrieval, hybrid approaches, ranking and thresholds. Explain why a similarity score does not prove truth or authorisation, how to calibrate an abstention boundary and why changing an embedding model can require re-indexing. The exercise uses toy data, not a real provider.

## Step 03 — Embeddings represent text numerically | Content

An **embedding model** transforms text into a vector: an ordered set of numbers. A retrieval system can compare a query vector with stored chunk vectors to find items whose representations are close according to a chosen measure. **Dense retrieval** can find related wording even when the exact words differ. The meaning of closeness depends on the embedding model, data and measure; a high score is not a guarantee that a passage is correct, current or permitted for the user.

Dense methods can miss exact identifiers, negation or a small but consequential condition. For example, “create a case with an ID” and “do not create a case without an ID” share many words but differ in action. Test the actual task rather than assuming semantic similarity captures every important distinction.

## Step 04 — Lexical, dense and hybrid retrieval | Content

**Lexical retrieval** matches terms in the query and documents, often using a ranking method that accounts for term frequency and rarity. It can be useful for an exact case number or product code but may miss a synonym. Dense retrieval can complement it by finding conceptually similar text. A **hybrid** design combines evidence from both; it is a design option, not an automatic improvement for every corpus.

A fusion method must account for scores from different systems not necessarily being on the same scale. One option is **reciprocal rank fusion**: for each document, add contributions based on its position in each ranking, such as `1 / (k + rank)`, where `k` is a chosen constant. The calculation uses ranks rather than assuming a dense score of 0.8 means the same as a lexical score of 0.8. The constant, participating lists and handling of ties are design decisions to test.

A **reranker** is a later step that reorders an initial candidate set using a different relevance assessment. It can add quality, latency and cost; its decision should be measured rather than assumed. Unit 3 studies this in more detail.

## Step 05 — A fictional ranking comparison | Worked example

Suppose the query is “missing case ID” and there are three fictional chunks:

- A: “If the case ID is missing, ask for the ID before creating a case.”
- B: “A case ID is shown in the case header.”
- C: “The reviewer responds when information is incomplete.”

Lexical search may favour chunks containing the exact words “case ID”; a dense search may also find C because “information is incomplete” is related. A useful result needs A's condition, not merely any related text. Record the ranking of each method and check the text itself. Even if A appears first, verify the source version and whether the learner is authorised to see it.

## Step 06 — Thresholds, count and abstention | Content

A retrieval **threshold** is a decision rule about what scores or evidence are sufficient to return material; `top-k` limits the number of candidates. A stricter threshold may reduce irrelevant results but also exclude a relevant passage. A larger `k` may improve coverage but introduce distracting or duplicated text and increase processing cost. Neither number is inherently correct.

Test queries that should retrieve a clear answer, queries with ambiguous wording, exact identifiers, and queries for which the fictional corpus contains no answer. In the last case, a well-designed application should be able to report insufficient evidence rather than manufacture support. Calibrate using representative cases and record the chosen trade-off; a threshold from a historic system or another model is not portable by assumption.

Changing an embedding model can change vectors and scores. Existing vectors may no longer be comparable to new query vectors, so an authorised change may require a planned rebuild, validation and rollback of derived indexes. This lesson does not authorise a migration or claim any database implementation exists.

## Step 07 — Tutor interaction | Guided thought

Ask the tutor to explain why an exact term search and a semantic search can disagree. Then describe what a score tells you and what it does **not** tell you about truth, currency and access. If the score scale is unfamiliar, do not infer a percentage chance of correctness.

## Step 08 — Calibrate a toy retriever | Formative activity

1. Create a small fictional corpus and a query set with expected relevant chunks and explicit no-answer cases. Keep evaluation queries separate from examples used to design the toy retriever.
2. Ask a coding agent to build or explain a deterministic, simulated lexical ranking and a toy vector ranking. A toy encoder illustrates ordering; it does not measure a real embedding model.
3. Compare rankings with and without a candidate threshold and result limit. Test an exact identifier, a synonym, a negated condition and no relevant result.
4. In an authorised environment, inspect and run the checks; record misses and false matches as well as successes. Do not send real documents to an external service.

## Step 09 — Understanding check and continuation | Check

Why can a nearby vector still be the wrong evidence? What does fusion combine? What can a stricter threshold trade away? What must be considered when an embedding model changes? Next, we examine how to turn retrieved material into a grounded, cited answer.

## Source and release notes

The original chapter, source citations and historical examples are retained in the legacy archive for attribution and comparison. This approved adaptation does not claim word-for-word equivalence or reproduce every original lab detail. Check accuracy, source currency, rights, accessibility and suitability for beginners before learner release. No external AI service, live dataset, coding agent, sandbox, voice or learner access is authorised by this document.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Adapted existing F2 teaching into ordered English-lesson steps, with technical explanation and safe formative practice for review. |
| v0.1 | 2026-11-23 | Founder reviewed and approved the written lesson as authored; source, practice, scripts and release gates remain separate. |

| v0.1 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
