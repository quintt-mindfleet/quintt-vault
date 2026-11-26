---
title: "FDE F2 Practice — Measure a Tiny Retrieval Ranking"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m02-u03-l01-retrieval-quality-and-reranking-v0.1]]"
  - "[[fde-f2-guidance-feature-project-activity-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[fde-f2-lesson-practice-tutor-guidance-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/04_F2-Applied-AI/01_Lesson-Activities/Unit-03/fde-f2-u03-l01-retrieval-quality-practice-v0.1.md"
tags: [academy, fde, f2, lesson-practice, locked]
---

# Measure a Tiny Retrieval Ranking

**Founder-approved and locked.** Earlier draft references record the prior review state. Content approval does not authorise learner release or operational use. Formative companion to [[fde-m02-u03-l01-retrieval-quality-and-reranking-v0.1]] after F2 teaching and tutor explanations. Use the same fictional scenario and project from F1; see [[fde-industry-scenario-review-index-v0.1]] and the [[fde-f2-guidance-feature-project-activity-v0.1|F2 project application]]. Reuse notes and checks rather than starting another project. This is not assessment, a score or a release gate; workload remains unvalidated.

**Safe working rule:** Use only the pack's fictional records and guidance. No actual personal, patient, employer or customer data, credentials, live tools or external calls. Any coding agent, provider, repository or execution requires separately approved access and safeguards. In their absence, write a labelled design and predictions, not claimed observations. Do not run unexplained commands or claim simulated model behaviour as actual model performance.

**Objective:** Calculate retrieval metrics on a declared toy example and explain what reranking can and cannot fix.

### Step 1 — Set up an explicit toy set
For one hypothetical query, suppose four labelled passages exist, `P1`–`P4`, and reviewers have marked P1 and P2 relevant; P3 and P4 irrelevant. These are illustrative labels, not the selected pack's source IDs or observed system behaviour. The mock initial order is P1, P3, P2, P4 and the application uses the first two (`k=2`).

### Step 2 — Calculate the baseline
At k=2, one of two retrieved passages is relevant: precision is `1/2`. One of the two known relevant passages is retrieved: recall is `1/2`. Explain the denominator for each. For a no-answer query with zero known relevant passages, recall has a zero denominator; record it as not defined rather than inventing a zero or perfect score.

### Step 3 — Rerank the same candidates
Suppose the reranker receives all four initial candidates and returns P1, P2, P3, P4. At k=2, precision is `2/2` and recall `2/2`. This illustrates a simulated improvement only. If P2 had never been admitted to the candidate set, reranking that set could not recover it. Note hypothetical added cost and latency as unknown, not measured numbers.

### Step 4 — Apply to the project
Create one supported and one no-answer query from your pack; identify relevant passages and the basis for relevance judgments. Ask a coding agent to calculate a mock ranking with a declared cutoff, inspect its arithmetic and include an unsupported or missing-source case. Any executed mock results must be distinguished from predictions; a tiny set cannot establish real-world performance.

**Self-check:** State the query, relevance judgments, cutoff and candidate set. Precision and recall describe retrieval in the specified set, not answer truth or a provider benchmark.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted F2 lesson-practice companion for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the F2 practice batch as authored; release and operational gates remain separate. |
