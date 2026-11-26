---
title: "FDE M02-U02-L02 — English Master Voice Script"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m02-u02-l02-embeddings-and-retrieval-v0.1]]"
  - "[[fde-m02-u02-l02-english-master-script-register-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Tutor-Scripts/FDE/EN/Approved-Scripts/Module-02-Applied-AI-and-Agentic-Systems/fde-m02-u02-l02-english-master-script-v0.1.md"
tags: [academy, fde, tutor, english, locked]
---

# FDE M02-U02-L02 — English Master Voice Script

**Founder-approved English master text.** Copy only the spoken words under a selected segment or branch heading. Audio generation, pronunciation checks and learner release remain separate.


## Segment 01

A fictional help application searches for “What happens if a case identifier is missing?” It returns a passage about valid case identifiers but omits the sentence about missing ones. The words are related, yet the passage does not answer the question. Retrieval quality is not the same as a plausible similarity score.

## Segment 02

Describe embeddings, dense and lexical retrieval, hybrid approaches, ranking and thresholds. Explain why a similarity score does not prove truth or authorisation, how to calibrate an abstention boundary and why changing an embedding model can require re-indexing. The exercise uses toy data, not a real provider.

## Segment 03

An embedding model transforms text into a vector: an ordered set of numbers. A retrieval system can compare a query vector with stored chunk vectors to find items whose representations are close according to a chosen measure. Dense retrieval can find related wording even when the exact words differ. The meaning of closeness depends on the embedding model, data and measure; a high score is not a guarantee that a passage is correct, current or permitted for the user.

Dense methods can miss exact identifiers, negation or a small but consequential condition. For example, “create a case with an identifier” and “do not create a case without an identifier” share many words but differ in action. Test the actual task rather than assuming semantic similarity captures every important distinction.

## Segment 04

Lexical retrieval matches terms in the query and documents, often using a ranking method that accounts for term frequency and rarity. It can be useful for an exact case number or product code but may miss a synonym. Dense retrieval can complement it by finding conceptually similar text. A hybrid design combines evidence from both; it is a design option, not an automatic improvement for every corpus.

A fusion method must account for scores from different systems not necessarily being on the same scale. One option is reciprocal rank fusion: for each document, add contributions based on its position in each ranking, such as one divided by the sum of a chosen constant and the rank, where the constant is selected in advance. The calculation uses ranks rather than assuming a dense score of zero point eight means the same as a lexical score of zero point eight. The constant, participating lists and handling of ties are design decisions to test.

A reranker is a later step that reorders an initial candidate set using a different relevance assessment. It can add quality, latency and cost; its decision should be measured rather than assumed. Unit three studies this in more detail.

## Segment 05

Suppose the query is “missing case identifier” and there are three fictional chunks:
The first passage says: “If the case identifier is missing, ask for the identifier before creating a case.”
The second passage says: “A case identifier is shown in the case header.”
The third passage says: “The reviewer responds when information is incomplete.”

Lexical search may favour chunks containing the exact words “case identifier”; a dense search may also find the third passage because “information is incomplete” is related. A useful result needs the first passage’s condition, not merely any related text. Record the ranking of each method and check the text itself. Even if the first passage appears first, verify the source version and whether the learner is authorised to see it.

## Segment 06

A retrieval threshold is a decision rule about what scores or evidence are sufficient to return material; the top number of candidates limits the number of candidates. A stricter threshold may reduce irrelevant results but also exclude a relevant passage. A larger chosen number may improve coverage but introduce distracting or duplicated text and increase processing cost. Neither number is inherently correct.

Test queries that should retrieve a clear answer, queries with ambiguous wording, exact identifiers, and queries for which the fictional corpus contains no answer. In the last case, a well-designed application should be able to report insufficient evidence rather than manufacture support. Calibrate using representative cases and record the chosen trade-off; a threshold from a historic system or another model is not portable by assumption.

Changing an embedding model can change vectors and scores. Existing vectors may no longer be comparable to new query vectors, so an authorised change may require a planned rebuild, validation and rollback of derived indexes. This lesson does not authorise a migration or claim any database implementation exists.

## Segment 07

Ask the tutor to explain why an exact term search and a semantic search can disagree. Then describe what a score tells you and what it does not tell you about truth, currency and access. If the score scale is unfamiliar, do not infer a percentage chance of correctness.

## Segment 08

Create a small fictional corpus and a query set with expected relevant chunks and explicit no-answer cases. Keep evaluation queries separate from examples used to design the toy retriever.
Ask a coding agent to build or explain a deterministic, simulated lexical ranking and a toy vector ranking. A toy encoder illustrates ordering; it does not measure a real embedding model.
Compare rankings with and without a candidate threshold and result limit. Test an exact identifier, a synonym, a negated condition and no relevant result.
In an authorised environment, inspect and run the checks; record misses and false matches as well as successes. Do not send real documents to an external service.

## Segment 09

Why can a nearby vector still be the wrong evidence? What does fusion combine? What can a stricter threshold trade away? What must be considered when an embedding model changes? Next, we examine how to turn retrieved material into a grounded, cited answer.

## Branch 01 — Alternative explanation

Dense and lexical searches find candidates differently. Neither a high similarity score nor an exact match establishes truth or permission.

A lexical search may find the exact identifier while a dense search may find related wording. Compare what each retrieves against the task, and check source access and currentness before using a result.

## Branch 02 — Different analogy

A library catalogue can help locate likely shelves; finding a book near the right topic does not prove every sentence answers your question.

The catalogue points to a candidate; you still need to open it, check the relevant passage and confirm you are allowed to use it. A numerical similarity score is not a probability that the answer is correct.

## Branch 03 — Additional example

An exact case identifier may be important even when a semantically similar passage discusses another case.

A passage about another case may share many words with the query but describe the wrong identifier. Inspect the returned text and test exact identifiers alongside synonyms and no-answer cases.

## CHANGELOG

Version zero point one, 2026-11-23: Drafted from approved lesson for review; no audio or learner release.

Version zero point one, 2026-11-23: Founder approved the scripts and authorised quality improvements; branch teaching expanded. Audio and learner release remain separate.
