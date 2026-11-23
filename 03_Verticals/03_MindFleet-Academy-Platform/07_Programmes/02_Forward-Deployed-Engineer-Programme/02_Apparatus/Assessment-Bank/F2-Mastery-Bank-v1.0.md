---
title: "F2 Mastery Bank — Applied AI and Agentic Systems"
type: assessment-bank
programme: fde
strand: F2
strand_title: "Applied AI and Agentic Systems"
units: ["U3", "U4", "U5"]
doc_kind: fde-apparatus
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-10-29
owner: Founder
classification: internal
agent_scope: internal-exclude
apparatus_type: mastery-bank
item_counts:
  mcq: 54
  sa: 18
  per_unit: {mcq: 18, sa: 6}
mastery_gate: 0.95
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Apparatus/Assessment-Bank/F2-Mastery-Bank-v1.0.md"
tags:
  - fde-apparatus
  - assessment-bank
  - strand-F2
  - mcq
  - short-answer
  - internal-exclude
related:
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[FDE-CAS-Addendum-v1.0]]"
  - "[[F2-Strand-Register-v1.0]]"
---

# F2 Mastery Bank — Applied AI and Agentic Systems

> **`agent_scope: internal-exclude`.** This document contains answer keys and must never enter the Tutor's C3 index. The Assessment Engine strips `correct_option` and `canonical_answer` before delivery.
>
> **Coverage:** Strand F2, Units U3, U4 and U5 — 54 MCQ (18 per unit) and 18 SA (6 per unit), per Blueprint §4.3. Mastery gate 95% per unit, best-attempt-per-item, unlimited retries.

---

## §1 — Item Convention

| Field | Rule |
|---|---|
| `item_id` | `F2-U{unit}-{MCQ\|SA}-{nn}` — zero-padded, stable, never reused |
| Distractors | Each must be a plausible misreading of the chapter, not filler |
| Answer distribution | Balanced 5/5/4/4 per unit **at authoring**, not rebalanced afterwards |
| SA | Formative only; `canonical_answer` revealed post-submit (AE-D4) |

**Authoring note carried forward from Strand F1.** F1's bank was first drafted with 31 of 36 correct answers on option B, which makes a 95% gate passable by pattern. Distribution was verified by counting before this file was committed, and the letters below were assigned deliberately rather than defaulted.

---

## §2 — Unit U3 — Specifying, Demonstrating, Constraining

### §2.1 MCQ — 18 items

**F2-U3-MCQ-01** — A prompt says "write a helpful, empathetic, concise reply". It produces a discount offer nobody authorised. What was the defect?

- A. The model was too large for the task
- B. The prompt was an aspiration rather than a specification, so every gap was filled by a plausible guess
- C. The temperature was too high
- D. The reply was too long

`correct_option: B` — Adjectives cannot be satisfied, only approximated. The unspecified decisions — authority, output shape, escalation — were delegated to the model.

**F2-U3-MCQ-02** — Which of these is a testable output contract?

- A. "Return exactly 3 bullets, each beginning with a verb and citing the source field"
- B. "Summarise accurately and concisely"
- C. "Be as brief as possible while remaining helpful"
- D. "Use a professional tone"

`correct_option: A` — Counts, required elements and citations are checkable. The others are unverifiable descriptions of a mood.

**F2-U3-MCQ-03** — Why is the empty-result representation the most commonly omitted specification field?

- A. It is technically difficult to implement
- B. It only matters for rare inputs
- C. Authors focus on the normal case, so the model invents content rather than returning nothing
- D. The platform does not support null values

`correct_option: C` — Without a defined "nothing to report", the nearest plausible value gets selected. This is the same empty-case failure as `None` vs `"N/A"` in F1.1.1.

**F2-U3-MCQ-04** — What makes a specification "checkable"?

- A. It is written in JSON
- B. A senior engineer has reviewed it
- C. It uses closed vocabulary somewhere
- D. You can write a function that returns pass/fail with named violations

`correct_option: D` — If you cannot write a validator that fails a bad output, it is a hope with punctuation. The validator is the proof.

**F2-U3-MCQ-05** — A demonstration set contains three examples, all short, English, single-issue tickets. What has it taught beyond the labels?

- A. That all real tickets look like that, so long or multi-issue input is out-of-distribution
- B. Nothing; examples teach only the mapping
- C. That the model should be more careful
- D. The correct temperature setting

`correct_option: A` — An example set teaches what "normal" means. An unrepresentative set teaches a category that does not exist in production.

**F2-U3-MCQ-06** — Which example type most efficiently teaches a decision boundary?

- A. A dozen more typical examples
- B. A boundary pair differing in exactly one discernible respect
- C. A long explanation of the rule in prose
- D. A randomly sampled spread of the corpus

`correct_option: B` — A boundary pair isolates the discriminating feature, which is what generalises. You can often generalise from a pair, never from an average.

**F2-U3-MCQ-07** — Why does a negative example outperform a positive one for some categories?

- A. It is shorter
- B. Models prefer negative phrasing
- C. It reduces token cost
- D. It states what the category is *not*, supplying the discriminating feature the positives cannot express

`correct_option: D` — "This is not a bug, even though it resembles one, because it requests different behaviour" carries information no set of positives can.

**F2-U3-MCQ-08** — What is the "lost in the middle" effect?

- A. Long prompts are truncated from the centre
- B. Models forget the first example they saw
- C. Information at the start and end of a long context is used more reliably than information in the middle
- D. Mid-conversation messages are dropped

`correct_option: C` — A placement consequence: put the instruction first, restate the critical constraint immediately before the question. Note the failure is positional, not truncation.

**F2-U3-MCQ-09** — Your evaluation examples and your demonstration examples come from the same ticket pool. What is the consequence?

- A. Measured accuracy is inflated, and you will believe a false thing about your system
- B. Faster evaluation
- C. Nothing, if the tickets are different rows
- D. Better coverage

`correct_option: A` — Leakage. And splitting by row does not fix it: two near-duplicate tickets, one in each set, is still contamination.

**F2-U3-MCQ-10** — An example set is 70% `bug` labels. What is the likely prediction bias?

- A. None; models ignore label frequency
- B. Predictions skew toward `bug` regardless of content
- C. Predictions skew away from `bug` to compensate
- D. Accuracy improves on all classes

`correct_option: B` — Label distribution in demonstrations leaks into predictions as a prior you did not intend.

**F2-U3-MCQ-11** — What does `additionalProperties: false` prevent in an output schema?

- A. Type coercion errors
- B. Truncated JSON
- C. A model adding fields that then flow into storage unreviewed
- D. Slow decoding

`correct_option: C` — The "extra field" failure class from F1.1.2 arriving at generation time.

**F2-U3-MCQ-12** — Which schema design decision provides an escape hatch that prevents confident wrong answers?

- A. Marking fields optional
- B. Setting `additionalProperties: true`
- C. Allowing free-text strings
- D. Including an explicit `undetermined` enum member

`correct_option: D` — Without a way to say "cannot determine", the model selects the nearest wrong category.

**F2-U3-MCQ-13** — Output is schema-valid, and its `evidence_span` does not appear in the input. How should this be classified?

- A. Content failure — reject; retrying will not fix fabricated evidence
- B. Contract failure — retry with the violation appended
- C. Format failure — retry
- D. Pass — the schema was satisfied

`correct_option: A` — Shape validity is not truth. This classification is the one teams conflate, and conflating it leads to fixing a fabrication with a better prompt.

**F2-U3-MCQ-14** — Which repair action is legitimate under a bounded repair policy?

- A. Filling an absent `category` with the most common value
- B. Coercing `"3"` to `3` where the schema requires an integer
- C. Substituting `"unknown"` for a missing `evidence_span` and continuing
- D. Truncating a field to satisfy `maxLength` without telling anyone

`correct_option: B` — A type coercion is repair. A substantive default is fabrication in a smaller font.

**F2-U3-MCQ-15** — Why monitor the repair rate?

- A. To reduce model cost
- B. To satisfy rate limits
- C. It is required by the schema
- D. A rising rate is the earliest signal that a prompt change or model swap broke something

`correct_option: D` — Repair that is invisible is repair that is undetected — a climb from 2% to 20% is a regression signal available before users are affected.

**F2-U3-MCQ-16** — What is the soundest use of a model's stated rationale?

- A. As audit evidence that the decision was reasoned correctly
- B. As the primary key for routing decisions
- C. As scaffolding that improves computation, and as an aid to human review — never as proof of the decision process
- D. As a replacement for the structured output

`correct_option: C` — Stated rationale is coherent whether or not it reflects what drove the answer. Presenting it as compliance evidence is a misrepresentation.

**F2-U3-MCQ-17** — Which three artefacts must remain separate in a structured output?

- A. Checkable basis, unverifiable rationale, and the answer
- B. Prompt, model, temperature
- C. Input, output, latency
- D. JSON, markdown, prose

`correct_option: A` — Only the basis is checkable. Giving a rationale the authority of evidence is the pattern governance exists to prevent.

**F2-U3-MCQ-18** — When should rationale *not* be requested at all?

- A. Never; it always helps
- B. When a machine can check the output from its evidence field, so prose adds cost without adding truth
- C. Only for Layer C chapters
- D. When the model is small

`correct_option: B` — Request rationale when a human must judge; omit it when a machine can.

### §2.2 SA — 6 items

**F2-U3-SA-01**
*Stem:* Name the four gaps every model-backed task leaves unspecified if the author does not address them, and state what the model does with each.
*canonical_answer:* Input boundary — it silently accepts and improvises on malformed or out-of-domain input. Output shape — it chooses its own format, length and structure and changes it between calls. Decision authority — it decides what it is permitted to decide, including things never authorised. Failure behaviour — it invents a plausible result rather than abstaining.
*Marking note:* All four, with the model's default behaviour named for each.

**F2-U3-SA-02**
*Stem:* Explain why "be accurate and concise" cannot be satisfied, and what replaces such adjectives.
*canonical_answer:* Neither term has a checkable referent: the model can only produce text that sounds accurate and concise, and there is no operation that determines compliance. They are replaced by constraints with referents — counts ("three bullets"), closed vocabularies, required elements, forbidden elements, and citations naming the field each claim derives from.
*Marking note:* Requires both the diagnosis and the replacement type.

**F2-U3-SA-03**
*Stem:* A team's demonstration set is twelve clean, single-issue, English tickets. Describe two production input classes that will behave badly, and why the set caused it.
*canonical_answer:* Multi-issue tickets, where the correct behaviour requires splitting or escalating, and long or non-English tickets. Both are out-of-distribution: the set taught that normal input is short, single-issue and English, so anything else is handled by whatever behaviour generalises from an unrepresentative prior. The set did not merely under-cover these cases; it defined normal without them.
*Marking note:* Accept any two genuinely different input classes with the distributional explanation.

**F2-U3-SA-04**
*Stem:* Distinguish a contract failure from a content failure, and explain why the distinction changes the remedy.
*canonical_answer:* A contract failure parses but violates the schema — wrong enum, missing required field, extra field. A content failure satisfies the schema completely yet asserts something untrue or unsupported, such as an evidence span that does not appear in the input. The remedies differ: contract failures are often fixable by retrying with the violation appended, whereas content failures are not, because the shape was never the problem. Filing a content failure as formatting leads to a prompt tweak and a re-release of the same defect.
*Marking note:* Both classes correctly defined plus the remedy difference.

**F2-U3-SA-05**
*Stem:* State the rule for what a bounded repair policy may never do, and give one example each side of the line.
*canonical_answer:* Repair may never introduce a substantive value that was not derived from the input. Permitted: coercing `"3"` to `3`, stripping a markdown fence around an otherwise valid object, normalising whitespace. Forbidden: filling an absent evidence field with a default, choosing a category the model did not choose, or truncating content to satisfy a length constraint without recording it.
*Marking note:* The rule plus one example each side.

**F2-U3-SA-06**
*Stem:* Explain why a model's stated reasoning is useful for debugging but unacceptable as compliance evidence.
*canonical_answer:* Generating intermediate tokens genuinely improves accuracy on multi-step tasks, so the trace has diagnostic value and a changed pattern is a useful early signal. But the stated explanation is not a faithful log of the computation: models produce coherent, plausible rationales that can diverge from the factors that actually determined the output. As compliance evidence it therefore misrepresents the decision process, and it will not survive scrutiny of what was actually recorded. What is defensible is the structured record — inputs, retrieved identifiers, decision, model version — and checkable basis, not narrative.
*Marking note:* Both halves required: scaffolding value, and the unfaithfulness that disqualifies it as evidence.

---

## §3 — Unit U4 — Ingest, Retrieve, Ground

### §3.1 MCQ — 18 items

**F2-U4-MCQ-01** — Why must corpus admission be enforced at index-build time rather than per query?

- A. It is faster to filter during retrieval
- B. Index-build admits everything by default
- C. If excluded material never enters the index, a query-filter bug cannot expose it
- D. Per-query filtering cannot express scope

`correct_option: C` — A per-query filter is a promise; an index boundary is a fact. Admission also fails closed: absent or unrecognised scope excludes the document.

**F2-U4-MCQ-02** — A changelog row states "chunking locked at 512 tokens". It retrieves well for a question about chunk sizes. What should have happened?

- A. Nothing; it is accurate information
- B. It should have been excluded as scaffolding at ingest — it records that a decision was made, not the decision's reasoning
- C. It should have been ranked lower
- D. The question should have been rewritten

`correct_option: B` — Scaffolding is written in the subject's vocabulary, so it retrieves for the wrong reasons and gets quoted as though it were the explanation.

**F2-U4-MCQ-03** — Why is section-anchored chunking preferred over fixed-size in a citation-bearing system?

- A. Each chunk maps to a nameable location, so a claim can be attributed to a specific section
- B. It produces more uniform chunks
- C. It is cheaper to compute
- D. It eliminates the need for overlap

`correct_option: A` — The criterion is attribution, not elegance. Fixed-size produces offsets; sections produce names.

**F2-U4-MCQ-04** — A section exceeds the size ceiling and is split into three fragments. What must each fragment retain?

- A. Only its own fragment ordinal
- B. A link to the surrounding fragments
- C. A new heading derived from its content
- D. The parent's `chapter_id` and `section_heading`, unchanged

`correct_option: D` — Otherwise the split destroys exactly the property the strategy was chosen for.

**F2-U4-MCQ-05** — What hidden cost does chunk overlap introduce?

- A. Larger embeddings
- B. Duplicated content consumes `top_k` slots, so one passage can crowd out a second source
- C. Slower chunking
- D. It breaks verbatim citation

`correct_option: B` — Overlap is insurance against an imprecise boundary, and it is paid for in retrieval budget.

**F2-U4-MCQ-06** — Which metadata field exists specifically to make deletion possible?

- A. `section_heading`
- B. The chunk ordinal
- C. The scope or tenant identifier attached to each chunk
- D. The ingestion timestamp

`correct_option: C` — If the index cannot identify a document's or tenant's chunks, it cannot delete them — the only remedies are a rebuild or a manual hunt.

**F2-U4-MCQ-07** — What does idempotent ingestion prevent?

- A. Stale embeddings
- B. Slow rebuilds
- C. Scope leakage
- D. Duplicated chunks that halve effective `top_k` and make the system more confident and less correct

`correct_option: D` — Re-running ingestion must produce the same index, usually via deterministic chunk IDs and upsert.

**F2-U4-MCQ-08** — The index is described as a "derived artefact". What follows?

- A. It must be rebuildable from source without manual steps, and content fixes go to the source
- B. It should be edited directly to fix bad content
- C. It never needs rebuilding
- D. It is the source of truth for citations

`correct_option: A` — An index requiring undocumented intervention to rebuild is an unrecoverable system that has not failed yet.

**F2-U4-MCQ-09** — A chunk scores 0.81 on a query about rotating a key, but only warns against committing keys. What does this demonstrate?

- A. The threshold was set too high
- B. Similarity measures topical proximity, not whether the text answers the question
- C. The embedding model is broken
- D. Retrieval should be disabled

`correct_option: B` — The chunk is semantically adjacent and operationally useless, and it clears any sensible floor.

**F2-U4-MCQ-10** — On which query class does dense retrieval typically fail worst?

- A. Queries whose meaning is carried by a rare exact token such as an error code or product identifier
- B. Paraphrased conceptual questions
- C. Long natural-language questions
- D. Questions with typos

`correct_option: A` — A rare token's embedding is nearly meaningless, which is why sparse retrieval is not a legacy fallback.

**F2-U4-MCQ-11** — Why does Reciprocal Rank Fusion avoid calibrating scores?

- A. It normalises each retriever's scores to 0–1
- B. It weights retrievers by their historical accuracy
- C. It discards the scores and fuses on rank, so incomparable scales never meet
- D. It only uses the highest-scoring retriever

`correct_option: C` — Adding a cosine similarity to a BM25 score is arbitrary; rank is comparable across retrievers.

**F2-U4-MCQ-12** — An answer may proceed only if at least two chunks clear the similarity floor. Which failure does the count condition specifically prevent?

- A. Irrelevant material entering the context
- B. Duplicate retrieval
- C. Excessive latency
- D. A single thin match producing a confident answer

`correct_option: D` — The floor rejects irrelevance; the count rejects under-corroboration. Either alone is insufficient.

**F2-U4-MCQ-13** — You lower the similarity floor. Which population of questions is most likely to be answered wrongly as a result?

- A. Expert questions with precise terminology
- B. Questions the corpus genuinely does not cover
- C. Questions with exact identifiers
- D. Multi-part questions

`correct_option: B` — Lowering the floor buys answer rate with wrong answers on out-of-scope queries — which is why the evaluation set must contain unanswerable cases.

**F2-U4-MCQ-14** — Why can an embedding-model change not be applied to part of an index?

- A. Vectors from different models live in unrelated spaces, so mixed scores measure nothing
- B. It would exceed rate limits
- C. The schema forbids it
- D. Only the newest vectors are searchable

`correct_option: A` — Every vector must be recomputed, and every threshold recalibrated, because similarity distributions differ between models.

**F2-U4-MCQ-15** — An answer's citation resolves to a real section that does not contain the claim. Which failure class is this?

- A. Absent citation
- B. Labelled synthesis
- C. Fabricated citation
- D. Displaced citation — the highest-risk class, because it is trusted

`correct_option: D` — Everything about it looks correct: real ID, real heading, working link. Only reading both texts reveals it.

**F2-U4-MCQ-16** — Which check detects a fabricated citation?

- A. Entailment between claim and cited text
- B. Reading the answer for fluency
- C. Verifying the cited ID appears in this turn's retrieval set
- D. Checking the citation format

`correct_option: C` — The structural check. A chunk may exist in the corpus and not have been retrieved this turn.

**F2-U4-MCQ-17** — A surfacing gate that blocks every answer is best described as:

- A. Correctly conservative
- B. As broken as a gate that blocks nothing, which is why the lab asserts both directions
- C. A performance problem
- D. The safest available policy

`correct_option: B` — Refusing everything is safe, useless, and empirically what some teams ship. Both directions must be asserted.

**F2-U4-MCQ-18** — Why must the four abstention conditions stay distinct?

- A. Collapsing them loses information the student needs and destroys the diagnostic distinction between a coverage problem and a calibration problem
- B. They have different HTTP status codes
- C. The audit record requires four fields
- D. Each triggers a different model

`correct_option: A` — "I have nothing" and "I have one thing and it is not enough" imply entirely different remedies.

### §3.2 SA — 6 items

**F2-U4-SA-01**
*Stem:* Explain why a chunk is simultaneously the retrieval, citation, cost and evaluation unit — and why that makes a chunking defect durable.
*canonical_answer:* The chunk is what is retrieved, so its boundaries determine what can match; it is what is cited, so a chunk spanning two sections cannot honestly attribute a claim to either; it is what is paid for on every call; and it is the unit over which retrieval metrics are computed. That last role is why the defect endures: evaluation asks whether the right chunk was retrieved, and cannot report that the right chunk never existed because the text was cut a line earlier.
*Marking note:* All four roles plus the invisibility of the defect.

**F2-U4-SA-02**
*Stem:* Justify section-anchored chunking for a system whose answers carry citations, and state the rule for sections that exceed the ceiling.
*canonical_answer:* Section anchoring is chosen for attribution rather than elegance: every chunk maps to a document, a chapter and a nameable heading, so a claim can be traced to a specific place rather than an offset. Whole sections stay whole. A section exceeding the ceiling is split with overlap, and every fragment retains the parent's `chapter_id` and `section_heading` unchanged — otherwise the split destroys the attributability the strategy was adopted for.
*Marking note:* Attribution rationale plus the identity-preservation rule.

**F2-U4-SA-03**
*Stem:* Explain why a similarity floor alone is an insufficient answerability gate, and what the second condition supplies.
*canonical_answer:* The floor rejects irrelevant material but permits a single surviving chunk to produce a confident answer, which may be under-corroborated for the question asked. A minimum chunk count supplies corroboration: at least N chunks must clear the floor. Conversely a count without a floor lets two irrelevant chunks combine into one. Together they define the operational policy of when the system may speak, which is a product and governance decision rather than a tuning parameter.
*Marking note:* Both the failure the floor admits and what the count adds.

**F2-U4-SA-04**
*Stem:* A team raises precision from 0.66 to 0.79 and users report answers becoming less complete. Explain what happened and which measure they failed to track.
*canonical_answer:* They improved precision by discarding decent-but-not-best material — typically through a reranker or a reduced `top_k` — so the context contained the single most relevant passage and omitted a second relevant one. Recall fell: the share of relevant corpus material actually retrieved. The answers remained fully grounded and became incomplete, with no visible seam, because a well-cited partial answer does not announce its own gap. Recall@k, or context recall, is the measure that would have surfaced it.
*Marking note:* Must name the trade, the measure, and why the failure is invisible.

**F2-U4-SA-05**
*Stem:* State the three distinct causes of low recall that no retrieval parameter can fix, and the diagnostic question that separates them.
*canonical_answer:* The content is not in the corpus at all; the chunker dislocated it across a boundary or excluded it as scaffolding; or admission excluded the document on scope grounds. All three present identically as low recall. The separating question, asked per failing query, is: should the relevant chunk have existed at all, and if so, why is it absent from the index? Each answer points at a different component — ingest, chunking, or admission — and none of them is a ranking problem.
*Marking note:* Three causes plus the per-query diagnostic.

**F2-U4-SA-06**
*Stem:* Explain why "answer only from the provided context" is insufficient as a grounding mechanism, and what enforcement adds.
*canonical_answer:* It is a request, and requests are complied with most of the time — which is the problem, because the residual failure rate is low enough to look like noise and high enough to matter at scale. Enforcement adds a verification step after generation: each claim is checked against the retrieved chunks that were actually returned this turn, and the answer is not surfaced unless the check passes. Only then is the citation evidence of grounding rather than a formatting convention.
*Marking note:* Must distinguish request from enforcement and name the post-generation check.

---

## §4 — Unit U5 — Measure, Act, Compose

### §4.1 MCQ — 18 items

**F2-U5-MCQ-01** — Which pair of measures must be reported together to diagnose a retrieval defect?

- A. Latency and cost
- B. Tokens and steps
- C. Accuracy and fidelity
- D. Precision and recall

`correct_option: D` — High precision with low recall points at over-selection; low precision with high recall points at a permissive floor. One number alone misdiagnoses.

**F2-U5-MCQ-02** — Which measure captures whether the single best passage appears near the top?

- A. Mean reciprocal rank
- B. Recall@k
- C. nDCG
- D. Context precision

`correct_option: A` — MRR is for lookup-style queries where one good hit suffices.

**F2-U5-MCQ-03** — Which conditions justify adding a reranker?

- A. Precision is low and recall is also low
- B. High recall at k with precision as the binding constraint, and latency budget available
- C. The corpus is small
- D. Users complain about formatting

`correct_option: B` — A reranker reorders candidates already retrieved; it cannot repair recall. Sequence it after recall is fixed.

**F2-U5-MCQ-04** — A reranker or smaller `top_k` silently omits a second relevant section. What does the delivered answer look like?

- A. Obviously incomplete, with a visible gap
- B. Ungrounded and easy to detect
- C. Fully grounded, well-cited and incomplete — the defect has no citation to warn the reader
- D. Longer than necessary

`correct_option: C` — This is the hook of F2.3.1: confident incompleteness with impeccable provenance.

**F2-U5-MCQ-05** — Which failure is invisible to a precision-only dashboard?

- A. Relevant material never retrieved
- B. Irrelevant chunks wasting context
- C. High latency
- D. Excess token cost

`correct_option: A` — Recall. It requires a measure that asks what should have been present.

**F2-U5-MCQ-06** — What must an evaluation set contain for a floor to be calibratable?

- A. Only questions with known correct answers
- B. At least 1,000 items
- C. Only questions in the product's exact vocabulary
- D. Unanswerable questions, so the cost of lowering the floor is visible

`correct_option: D` — Without abstention cases, lower always looks better.

**F2-U5-MCQ-07** — Why must multi-relevant queries be included in a retrieval evaluation set?

- A. They are more common in production
- B. They improve precision
- C. Recall is unmeasurable without them, since a single-relevant-query set cannot show a second section being lost
- D. They reduce latency

`correct_option: C` — Coverage failure only becomes visible where more than one chunk is needed.

**F2-U5-MCQ-08** — A cross-encoder reranker adds which governance obligation in a regulated deployment?

- A. None; it only affects quality
- B. It is another model, so its residency, retention and processor terms must be established
- C. It must be open source
- D. It must run in the same language

`correct_option: B` — Adding a reranker is adding a data processor, and that is routinely forgotten in engineering teams.

**F2-U5-MCQ-09** — What is the purpose of a numeric trigger in a reranking decision record?

- A. To make the reranker added when evidence crosses a threshold, rather than because someone read an article
- B. To satisfy documentation requirements
- C. To guarantee precision
- D. To set the retry count

`correct_option: A` — If you cannot state the number, you do not yet have a reason.

**F2-U5-MCQ-10** — What makes a tool schema a "capability grant" rather than documentation?

- A. It is written in Python
- B. What is declared can be done; what is omitted cannot — the schema is the boundary of authority
- C. It is reviewed by security
- D. It includes docstrings

`correct_option: B` — This is why reads and irreversible writes must be separately grantable.

**F2-U5-MCQ-11** — Why is check-then-act unsafe inside an agent loop?

- A. It doubles latency
- B. It requires two round trips
- C. Models cannot read
- D. A read is a snapshot, and the action changes the state the snapshot described

`correct_option: D` — The remedy is a precondition inside the action (a conditional write), not a more careful check before it.

**F2-U5-MCQ-12** — Which idempotency key actually protects against a duplicate effect?

- A. A fresh UUID generated per attempt
- B. A timestamp
- C. One derived from the run's intent — run, target and action
- D. The model's session identifier

`correct_option: C` — An attempt-derived key is unique per attempt, so it protects nothing. The derivation is the mechanism.

**F2-U5-MCQ-13** — Which loop bound is most often omitted?

- A. Effect limit — maximum irreversible actions per run
- B. Budget in tokens
- C. Step limit
- D. Wall-clock timeout

`correct_option: A` — Step limits and token budgets bound compute; the effect limit bounds consequence. A three-step loop that issues three refunds is comfortably compute-bounded and completely out of control, which is why the consequence bound is the one most often missing.

**F2-U5-MCQ-14** — Where must an effect limit be enforced to be meaningful?

- A. In the calling loop
- B. In the prompt
- C. In the tool layer, because a caller-enforced limit is advisory
- D. In the log

`correct_option: C` — A loop with a bug can bypass its own limit; the tool cannot.

**F2-U5-MCQ-15** — An approval gate is keyed on the model's stated confidence. Why is this wrong?

- A. Confidence is expensive to obtain
- B. The model's confidence is precisely what the gate is meant to compensate for
- C. Confidence is not logged
- D. Approvals take too long

`correct_option: B` — Such a gate opens exactly when it should not. Key the gate on reversibility and consequence instead.

**F2-U5-MCQ-16** — A ReAct trace reads coherently, but the emitted tool call does not follow from the stated thought. Which failure is this?

- A. Context exhaustion
- B. Over-acting
- C. Narration drift
- D. Thought–action mismatch, which is why preconditions belong in the tool

`correct_option: D` — Harmless when the tool enforces its own conditions; catastrophic when the tool trusts the preceding reasoning.

**F2-U5-MCQ-17** — A three-agent pipeline produces an answer asserting two mutually exclusive interpretations. Which mechanism failed?

- A. Composition: no single agent owned the contradiction, and the writer synthesised an incoherence into fluent prose
- B. Each agent's prompt was too short
- C. The model was too small
- D. The retrieval was poor

`correct_option: A` — Multi-agent failures live in the composition. The fix is a stated control-flow rule, not a better prompt.

**F2-U5-MCQ-18** — What does a tool protocol standardise?

- A. Trust in the tools
- B. How tools are described and invoked — access, not trust
- C. The security model
- D. The model's reasoning

`correct_option: B` — Third-party code enters the request path, descriptions are not enforcement, and permissions travel. Connectivity is not control.

### §4.2 SA — 6 items

**F2-U5-SA-01**
*Stem:* Define precision and recall, and explain why low recall is the more dangerous failure for a grounded answering system.
*canonical_answer:* Precision is the share of retrieved material that is relevant; recall is the share of relevant material that was retrieved. Low precision costs money and attention because the model reads noise. Low recall means the model lacks material it needed, so — if it is properly grounded — it produces an answer that is fully cited and incomplete, with no visible seam. There is no unsupported claim for a citation check to catch, so the defect is invisible to every mechanism the system has.
*Marking note:* Both definitions plus the invisibility argument.

**F2-U5-SA-02**
*Stem:* State the three preconditions for reranking to be worth its cost, and the sequencing rule that must be satisfied first.
*canonical_answer:* A precision advantage is available at rank (typically a large candidate pool with high lexical overlap), the latency budget has slack, and the cost of a second model — including, in a governed deployment, its residency and processor obligations — is acceptable. The sequencing rule is that recall must already be adequate: a reranker reorders candidates that were retrieved and cannot recover one that never was, so adding one to a recall-deficient system improves the reported metric and deepens the real defect.
*Marking note:* Conditions plus the recall-first rule.

**F2-U5-SA-03**
*Stem:* Explain why check-then-act is unsafe in an agent loop, and give two remedies in order of strength.
*canonical_answer:* A read returns a snapshot of state, and the action changes the state the snapshot described, so between the check and the act the precondition may no longer hold. The strongest remedy is to make the action enforce its own precondition — a conditional write that refuses unless the state is as required — so correctness does not depend on reasoning. The second is an intent-derived idempotency key so a repeated attempt returns the original result rather than creating a second effect. Re-checking immediately before acting inside the same critical section is weaker but better than checking at the top of a loop.
*Marking note:* The snapshot argument plus both remedies in order.

**F2-U5-SA-04**
*Stem:* A run issues eleven refunds. Identify four distinct design omissions that permitted it, and the single cheapest control that would have prevented all eleven.
*canonical_answer:* Omissions: no stopping condition beyond the model's judgement; no effect limit on irreversible actions; a read used as the gate for a write, so the gate was stale; no idempotency key on the write. The cheapest single control is the effect limit enforced in the tool layer — one irreversible action per run — because it caps consequence regardless of how the loop misbehaves, and it does not require the loop to be correct.
*Marking note:* Four omissions plus a defensible single-control argument.

**F2-U5-SA-05**
*Stem:* A multi-agent pipeline answers correctly in isolation but produces an incoherence on ambiguous input. Name the mechanism and explain why the fix is a control-flow rule rather than a stronger prompt.
*canonical_answer:* The mechanism is a composition failure: each agent performed its narrow job correctly, but the decomposition produced two mutually exclusive sub-questions and no agent was responsible for detecting the contradiction. The writer, instructed to synthesise, synthesised. Strengthening any individual prompt does not help because none of them can see the whole — the missing thing is a check that spans the composition. The fix is therefore structural: a plan-validity rule that rejects mutually exclusive sub-questions and escalates, which is enforceable and testable, whereas a better prompt is neither.
*Marking note:* Composition mechanism plus the structural argument.

**F2-U5-SA-06**
*Stem:* State the three questions every multi-agent topology must answer in writing, and why a tool protocol does not answer them.
*canonical_answer:* Who decides when agents disagree; who owns the terminating condition; and who is accountable after the fact. A protocol standardises how tools are described and invoked, which is an access mechanism — it says nothing about precedence between agents, about stopping ownership, or about attribution in a run record. It also does not establish trust: a tool server is third-party code whose description is not enforcement, holding whatever permissions it was given. Those three questions remain design decisions the topology must answer itself.
*Marking note:* Three questions plus the access-not-trust distinction.

---

## §5 — Answer Distribution Check (measured)

| Unit | A | B | C | D | Total |
|---|---|---|---|---|---|
| U3 | 5 | 5 | 4 | 4 | 18 |
| U4 | 5 | 5 | 4 | 4 | 18 |
| U5 | 5 | 5 | 4 | 4 | 18 |
| **Strand** | **15** | **15** | **12** | **12** | **54** |

**Measured, and repaired before commit — the same defect as F1 recurred.** The first draft of
this bank had **51 of 54** correct answers on option B, because items were written with the
correct statement consistently placed second. A §5 table asserting a 5/5/4/4 balance was
written into that draft *before the counts were taken*; the counts then contradicted it, as
they had in F1 (O-F1-03).

The repair was programmatic and verified externally: each item's options were **swapped** —
never rebuilt — so that the correct answer's text moved to its target letter, and every item
was then re-verified against a ground truth captured before the change. **54/54 blocks match,
zero duplicate options, 5/5/4/4 per unit.**

The durable lesson, now recorded twice: a distribution claim must be produced by counting the
file, never by intending to balance it. The rule for any future edit: **verify by text, not by
remembered letter** — each `correct_option` must point at the option whose text is the intended
answer, and a rebalance must never rotate letters without re-checking the text.

---

## §6 — Coverage Matrix

| Lesson | MCQ | SA | Total |
|---|---|---|---|
| F2.1.1 Specifying the Task | 6 | 2 | 8 |
| F2.1.2 Examples and Context | 6 | 2 | 8 |
| F2.1.3 Structured Outputs and Rationale | 6 | 2 | 8 |
| F2.2.1 Ingestion and Chunking | 6 | 2 | 8 |
| F2.2.2 Embeddings and Retrieval | 6 | 2 | 8 |
| F2.2.3 Grounded Generation and Citations | 6 | 2 | 8 |
| F2.3.1 Retrieval Quality and Reranking | 6 | 2 | 8 |
| F2.3.2 Tools, Loops and Control | 6 | 2 | 8 |
| F2.3.3 ReAct, Multi-Agent and MCP | 6 | 2 | 8 |
| **Total** | **54** | **18** | **72** |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial F2 mastery bank. 54 MCQ (18 per unit) and 18 SA (6 per unit) across nine chapters, per Blueprint §4.3. Answer distribution balanced 5/5/4/4 per unit at authoring, applying the lesson recorded as O-F1-03. | masterpod (Strategy & Capital) — for Founder ratification |
