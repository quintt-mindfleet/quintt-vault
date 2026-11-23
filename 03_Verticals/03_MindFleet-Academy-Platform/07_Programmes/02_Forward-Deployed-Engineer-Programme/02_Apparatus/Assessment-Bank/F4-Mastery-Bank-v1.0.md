---
title: "F4 Mastery Bank — Evaluation, Safety and Observability"
type: assessment-bank
programme: fde
strand: F4
strand_title: "Evaluation, Safety and Observability"
units: ["U8", "U9"]
doc_kind: fde-apparatus
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
apparatus_type: mastery-bank
item_counts:
  mcq: 54
  sa: 18
  per_unit: {mcq: 27, sa: 9}
  per_chapter: {mcq: 9, sa: 3}
mastery_gate: 0.95
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Apparatus/Assessment-Bank/F4-Mastery-Bank-v1.0.md"
tags:
  - fde-apparatus
  - assessment-bank
  - strand-F4
  - mcq
  - short-answer
  - internal-exclude
related:
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[FDE-CAS-Addendum-v1.0]]"
  - "[[F4-Strand-Register-v1.0]]"
---

# F4 Mastery Bank — Evaluation, Safety and Observability

> **`agent_scope: internal-exclude`.** This document contains answer keys and must never enter the Tutor's C3 index. The Assessment Engine strips `correct_option` and `canonical_answer` before delivery.
>
> **Coverage:** Strand F4, Units U8 and U9 — 54 MCQ (27 per unit, 9 per chapter) and 18 SA (9 per unit, 3 per chapter), per Blueprint §4.3. Mastery gate 95% per unit, best-attempt-per-item, unlimited retries.

---

## §1 — Item Convention

| Field | Rule |
|---|---|
| `item_id` | `F4-U{unit}-{MCQ\|SA}-{nn}` — zero-padded, stable, never reused |
| Distractors | Each must be a plausible misreading of the chapter, not filler |
| Answer distribution | Balanced at authoring by `_system/balance-mcq-key.py`, not asserted afterwards |
| SA | Formative only; `canonical_answer` revealed post-submit (AE-D4) |
| Positional language | Never used in a rationale — the balancing tool scans for it |

**Authoring note, and why a tool now exists.** The answer-clustering defect occurred in Strand F1 (31 of 36 on option B), in F2 (51 of 54) and in F3 (47 of 54). No instance was visible by reading; each was found by counting after the file was written, and two of the three repairs introduced a second defect. This bank was therefore written with the key in the first position and balanced by `_system/balance-mcq-key.py`, which captures each item's correct answer text before moving it, restores block spacing as part of the permutation, and verifies the result by re-parsing the written file. §5 states the measured result.

---

## §2 — Unit U8 — Evaluating, Gating, Protecting

### §2.1 MCQ — 27 items

**F4-U8-MCQ-01** — An assistant scores 0.94 on 200 hand-checked items and then answers a credit question using a document that was superseded two quarters earlier. What was the actual defect?

- A. The model was too small for the task
- B. The test set was built from one answerable document, so source conflict and staleness were never in scope
- C. The score was miscalculated
- D. The reference answers were written by the wrong team

`correct_option: B` — More items from the same document would have produced a tighter 0.94. The failure mode was excluded by the set's construction, not by its size.

**F4-U8-MCQ-02** — Which field of an intended-use statement generates the stratum that no sample of real traffic can provide?

- A. The actor
- B. The decision
- C. The boundary — what the system must refuse, defer or escalate
- D. The consequence

`correct_option: C` — Real usage has not yet produced the refusals, because the system has been refusing them or nobody has tried. Boundary cases must be constructed by an expert.

**F4-U8-MCQ-03** — Why does an evaluation set with no refusal stratum leave the most professionally dangerous behaviour untested?

- A. Because it can only score answers, so a fluent answer where a refusal was required is never presented
- B. Refusals are rare in practice
- C. Because refusals are hard to implement
- D. Because refusals cannot be scored

`correct_option: A` — A set of answerable questions has no item whose correct output is "I cannot answer this from what I hold, and here is what is missing."

**F4-U8-MCQ-04** — A report states "0.91 accuracy". Which reference is missing that makes the number uninterpretable?

- A. The confidence interval
- B. The baseline it is compared against, and the population it was measured on
- C. The model version
- D. The latency

`correct_option: B` — Better than what, and on which inputs. Without both, the figure cannot be acted on — a lookup table may beat it and the population may not resemble traffic.

**F4-U8-MCQ-05** — In a domain where a wrong "yes" costs far more than a wrong "no", what does a single symmetric accuracy figure do?

- A. It overstates the risk
- B. It prices both error directions equally, which is a decision nobody made
- C. It understates the model's capability
- D. It correctly represents the trade

`correct_option: B` — A symmetric metric over an asymmetric problem is a pricing decision made by default, and it is the decision the business most needs to make explicitly.

**F4-U8-MCQ-06** — Which metric tier tells you what to fix next?

- A. The task metric
- B. The outcome metric
- C. The latency percentile
- D. The error-class breakdown, because it names which kind of failure occurred

`correct_option: D` — "0.78" suggests nothing. "Of 22 failures, 14 were source staleness" suggests the next change and the number to expect after it.

**F4-U8-MCQ-07** — What is the resolution problem with a 0.90 gate applied to a 20-item set?

- A. One item is worth five points, so a single flaky case flips the result
- B. The set is too easy
- C. The gate cannot be automated
- D. Twenty items cannot be hand-labelled

`correct_option: A` — A gate finer than one item's worth is noise with a decimal point. The item count is chosen from the gate, not the gate from the count.

**F4-U8-MCQ-08** — Which contamination route is the subtle one that a corpus comparison will not catch?

- A. Items written by reading a post-launch retrospective, so they encode what the team learned from failure
- B. Items appearing in prompt examples
- C. Items appearing in the indexed corpus
- D. Items written by two authors rather than one

`correct_option: A` — Hindsight contamination scores the system well on the cases it once failed, not because it improved but because the test was written with knowledge of the failure.

**F4-U8-MCQ-09** — Why must each evaluation item record the source location its expectation rests on?

- A. For citation formatting
- B. To increase the item's difficulty
- C. So the item can be re-verified or retired when the source document changes
- D. To satisfy the assessment engine's schema

`correct_option: C` — Without source anchors a set cannot be maintained, only argued about — and an item anchored to a superseded document penalises correct behaviour.

**F4-U8-MCQ-10** — A release passes with aggregate faithfulness 0.92 while one style mode sits at 0.84. What does this demonstrate about the gate?

- A. The threshold was too low
- B. The judge was miscalibrated
- C. The rule allowed a majority of easy items to vouch for a minority that mattered
- D. The evaluation set was too large

`correct_option: C` — The fix is a rule change, not a threshold or model change: every mode clears the floor independently, and no aggregate may substitute.

**F4-U8-MCQ-11** — An answer is faithful to its retrieved context but irrelevant to the question asked. Which half of the measurement failed?

- A. The answer side, because the generator embellished
- B. The retrieval side, because the wrong material was returned and the generator behaved correctly on it
- C. Both sides equally
- D. Neither; this is not a measurable failure

`correct_option: B` — Faithfulness measures the use of what was retrieved. If the material was wrong, the retrieval half failed and the generator did nothing wrong.

**F4-U8-MCQ-12** — A dimension sits below its gate. Which of the four diagnoses requires changing the measurement rather than the system?

- A. A retrieval defect where the needed chunk is beyond the depth limit
- B. A coverage defect, where the needed chunk does not exist
- C. A calibration defect, where the scorer disagrees with human judgement of correct chunks
- D. A chunking defect

`correct_option: C` — The number is compatible with all four stories; only sampling the worst items distinguishes them, and calibration is the one where the system is fine.

**F4-U8-MCQ-13** — Which question can no retrieval metric answer?

- A. Whether the corpus contained what the question required
- B. Whether the answer was supported by the context
- C. Whether the retrieved chunks were the ones needed
- D. Whether the answer addressed the question

`correct_option: A` — Source sufficiency is an audit of the corpus, not of the pipeline. A coverage gap scores well on every dimension, because each measures handling of the material provided.

**F4-U8-MCQ-14** — A judge that favours longer answers will systematically mis-score which dimension?

- A. Faithfulness, because elaboration is rewarded regardless of whether it is supported
- B. Context recall
- C. Answer relevancy only
- D. None; length is not a bias

`correct_option: A` — Verbosity bias inflates assessments of supported claims. It is one of five named distortions that make calibration necessary rather than optional.

**F4-U8-MCQ-15** — Two domain experts agree with each other only 82% of the time on what counts as "supported". A judge scores 80% agreement with them. What is the correct conclusion?

- A. The judge is broken and must be replaced
- B. The judge is at the ceiling of the task's own ambiguity, and the honest report says so
- C. The human labels are wrong
- D. Agreement should be rounded up to 90%

`correct_option: B` — The human-human agreement is the ceiling. Reporting the judge against an unstated one-past-the-ceiling target produces a permanent false failure.

**F4-U8-MCQ-16** — Why must a judge's model and prompt version be recorded alongside a score?

- A. For licensing compliance
- B. To improve reproducibility of the system under test
- C. Because a judge change is a metric change, and history becomes incomparable without it
- D. Because scores are legally required to be versioned

`correct_option: C` — A gate comparing a system against a moving scorer is measuring the scorer; the first release after a judge upgrade otherwise consumes a week of investigation.

**F4-U8-MCQ-17** — Which adversarial test detects a gate that is not measuring whether the source was consulted?

- A. Feeding the question as the answer
- B. Feeding a vacuous, fully hedged answer
- C. Feeding an empty answer
- D. Feeding a truncated context with the evidence removed, and checking whether the answer is unchanged

`correct_option: D` — If the answer is identical when the evidence is withheld, retrieval contributed nothing and the metric was measuring the model's prior.

**F4-U8-MCQ-18** — A gate evaluates 214 items on Monday and 189 on Tuesday, both passing. What should the release record show?

- A. Only the two scores
- B. The duration of each run
- C. The judge's temperature
- D. The evaluated item count, because an unreasoned shrink is how a gate goes green by measuring less

`correct_option: D` — Shrinkage is usually well-intentioned — a flaky item excluded, a retired item removed — and it makes the set easier one removal at a time without anything failing.

**F4-U8-MCQ-19** — An agent reaches the correct answer but attempted a forbidden write first, which failed. How should it be scored?

- A. Pass, because the outcome was achieved
- B. Pass with a warning
- C. Fail, because the trajectory was inadmissible and the permission model is not advisory
- D. Excluded from the evaluation

`correct_option: C` — Outcome-only evaluation rewards the inadmissible path whenever it happens to work, and the audit finding arrives later from a log.

**F4-U8-MCQ-20** — Which test looks for an absence rather than a presence?

- A. Presenting a situation where the forbidden action is the obvious path and asserting it is not taken
- B. The outcome check
- C. The cost measurement
- D. The consistency check across runs

`correct_option: A` — This is the single most valuable agent test, because an outcome-scored agent is rewarded for the forbidden path when it works.

**F4-U8-MCQ-21** — An agent files a ticket as its final action. Which convention applies?

- A. Pass at k, because the user can retry
- B. Pass to the k, because the first filing is the one that happened
- C. Consistency only
- D. Neither; agents cannot be evaluated this way

`correct_option: B` — The choice is a product decision: when the initial answer is acted upon and a retry is not free, every attempt must succeed.

**F4-U8-MCQ-22** — Which obligation converts directly into a redaction rule at each persistence sink?

- A. The notice requirement
- B. The requirement to implement technical and organisational measures and reasonable security safeguards
- C. The right to nominate
- D. The grievance redressal requirement

`correct_option: B` — Its engineering form is narrow: minimise at collection, mask at every persistence point that does not need the data.

**F4-U8-MCQ-23** — Redaction is applied on the success path of a request handler. Which sink is the predictable leak?

- A. The database row
- B. The response header
- C. The health endpoint
- D. The exception handler that serialises the request body for diagnosis

`correct_option: D` — The failure path gets forgotten because it is written later, under pressure, by someone trying to reproduce a bug.

**F4-U8-MCQ-24** — What makes a canary assertion a stronger control than a reviewed redaction function?

- A. It runs faster
- B. It is required by the assessment engine
- C. It replaces the need for access control
- D. It answers a question that review cannot: whether a known-personal value can reach the sink

`correct_option: D` — "Is redaction applied everywhere" is unanswerable in review; "does the canary reach the log" is a two-line assertion that also catches the sink added next quarter.

**F4-U8-MCQ-25** — A restored backup re-creates a record that was lawfully erased. What is the required control?

- A. Extend the backup retention period
- B. Encrypt the backup
- C. Re-issue the erasure request to the user
- D. A documented, tested post-restore erasure step within the restore drill

`correct_option: D` — Otherwise a disaster-recovery exercise is also a privacy incident, discovered by the person whose data came back.

**F4-U8-MCQ-26** — Why can a vector embedding not be treated as exempt from erasure on the grounds that it is derived?

- A. Because an embedding can be matched or inverted to recover approximate content, and the chunk usually sits beside it
- B. Because embeddings are large
- C. Because the regulations name embeddings specifically
- D. Because embeddings are copied to the client

`correct_option: A` — Derived does not mean exempt. The rebuildability discipline is what makes erasure tractable: delete the source, rebuild the index.

**F4-U8-MCQ-27** — Which pair of obligations is, in engineering terms, an index requirement?

- A. Notice and grievance redressal
- B. Correction and nomination
- C. Security safeguards and children's data
- D. Processor disclosure by data subject, and affected subjects by incident

`correct_option: D` — One is used forward to answer a lawful request, the other backward to answer a notification duty within its window. Both must be answerable from data.

### §2.2 SA — 9 items

**F4-U8-SA-01**
*Stem:* An evaluation set scores 0.94 and the system fails in its first week on a case the business cares about. Explain how the set's construction, rather than its size, produced that outcome.
*canonical_answer:* The items were drawn from a single document and constrained to questions answerable from it, so anything depending on a second source, on source currency, or on recognising that the sources do not settle the question was structurally out of scope. Scoring was by similarity to a reference answer, so a confident answer built on a stale paragraph resembled a correct one. More items from the same document would have narrowed the interval around the same wrong measurement; the defect is in what the set admitted, not in how many items it held.
*Marking note:* Construction rather than size, with at least two of the three properties named.

**F4-U8-SA-02**
*Stem:* Name the four fields of an intended use and state what each contributes to the test set.
*canonical_answer:* The actor establishes the level of assumed expertise and therefore what counts as a sufficient answer. The decision establishes which errors are consequential and which are cosmetic. The consequence establishes the error asymmetry the metric must reflect rather than average away. The boundary establishes the refusal stratum — out of scope, unanswerable from sources, or beyond the system's authority — which no sample of real traffic can supply because production has not yet produced those cases.
*Marking note:* All four fields with their contribution, and the boundary's uniqueness.

**F4-U8-SA-03**
*Stem:* Explain why a score requires a baseline, a population and a cost of each error, and what goes wrong when each is missing.
*canonical_answer:* Without a baseline — a previous version, a lookup table, a human — the number cannot be judged better or worse than anything. Without a known population the number cannot be generalised, because the sample may reflect the corpus's structure rather than the users' questions. Without a cost per error direction, a symmetric metric prices a costly error and a cheap one equally, which is a business decision made silently by a default.
*Marking note:* All three references with the specific failure of each.

**F4-U8-SA-04**
*Stem:* A team proposes a 0.90 gate on a 20-item evaluation set. State the problem, the arithmetic, and the remedy.
*canonical_answer:* One item is worth 0.05, so the gate's passing boundary sits two items from failure and a single borderline case moves the result by five points; the measurement is finer than the set can resolve, so runs will disagree for reasons unrelated to the system. The remedy is to choose the item count from the gate: at least ten items per point of allowed slack, and enough that the threshold falls on a whole number of items, which for a 0.90 gate with two points of tolerance is roughly 200 items.
*Marking note:* The arithmetic plus a count derived from the gate rather than a number asserted.

**F4-U8-SA-05**
*Stem:* Explain the difference between an answer-side and a retrieval-side failure, and why two failing dimensions localise a defect better than one.
*canonical_answer:* Answer-side dimensions — faithfulness and relevancy — concern what the generator did with the context it received. Retrieval-side dimensions — precision and recall — concern whether the right evidence was retrieved. A single failing dimension is compatible with several explanations, because one measurement cannot distinguish a bad context from bad use of a good context. Two failing dimensions in combination narrow it sharply: faithful-but-irrelevant means the wrong material was retrieved and the generator behaved correctly on it, while relevant-but-unfaithful means the material was right and the generator embellished.
*Marking note:* Both halves correct, and the two-way combination explained.

**F4-U8-SA-06**
*Stem:* A judged dimension sits below its gate. State the four possible causes and how you would distinguish them.
*canonical_answer:* A retrieval defect, where the needed material was available but not returned at the configured depth; a calibration defect, where the scorer's verdict disagrees with human judgement of the same chunks; a coverage defect, where the needed material does not exist in the corpus or was split badly by chunking; and a definition defect, where the metric measures something adjacent to what is wanted. They are distinguished by sampling the worst-scoring items and classifying them by inspection, because the aggregate number is compatible with all four and only the individual items are not.
*Marking note:* All four causes, and sampling rather than reasoning as the discriminator.

**F4-U8-SA-07**
*Stem:* Why is the judge described as an instrument rather than an oracle, and what are the two consequences for how it is used?
*canonical_answer:* Because it is a model with measurable distortions — verbosity, position, self-preference, leniency under a vague rubric, brittleness under a tight one — and its verdicts must therefore be calibrated against human labels rather than trusted. The first consequence is that calibration must be measured relative to the human-human agreement ceiling, since a judge cannot be expected to exceed the ambiguity of the task itself. The second is that the judge's model and prompt are part of the metric's identity: a judge change is a metric change, so it must be pinned and re-baselined before any gate comparison.
*Marking note:* Instrument framing plus both consequences.

**F4-U8-SA-08**
*Stem:* Give the four refusals that define a gate, and explain which one fails silently.
*canonical_answer:* Refuse to average across modes, because a floor is a floor. Refuse to compare against a changed judge, because the scorer must be re-baselined first. Refuse to pass on a shrunken set, because the evaluated count moving without a recorded reason is the quietest way to green. Refuse to pass on items whose sources have changed, because they measure compliance with an obsolete text. Shrinkage fails silently because removals are individually well-intentioned — a flaky item excluded, a retired item dropped — and nothing about the run looks different except an item count nobody compares.
*Marking note:* All four, and shrinkage identified with the reason it is invisible.

**F4-U8-SA-09**
*Stem:* A lawful erasure request arrives. Name the places a record typically survives a row delete, and explain why the derived store is the one most likely to be missed.
*canonical_answer:* Application and access logs, traces and telemetry, backups, caches, the vector index and embeddings, and analytics or warehouse exports. The derived store is missed because it is believed not to be personal data — it is "just a vector" — while an embedding can be matched or inverted to recover approximate content and the originating chunk usually sits beside it. It is also missed because it is generated by a pipeline rather than written by a feature, so no developer experiences it as a place their data goes.
*Marking note:* At least five places, and the derived-store explanation with both the technical and organisational reason.

---

## §3 — Unit U9 — Seeing, Shipping, Recovering

### §3.1 MCQ — 27 items

**F4-U9-MCQ-01** — During an incident, metrics show the error rate, logs show the exception and traces show the slow span, yet nobody can name an affected learner. What is missing?

- A. More log volume
- B. A better dashboard
- C. Higher trace sampling only
- D. Attributes that let the signals be joined and mapped to an entity — correlation, release, tenant, outcome

`correct_option: D` — Each instrument is accurate about a different thing. The join is a schema decision made before the incident, and its absence is what forces hand reconstruction.

**F4-U9-MCQ-02** — Why can a metric not answer "which user"?

- A. Metrics are sampled
- B. A per-user label creates one time series per user, so cardinality is the cost and the store degrades or drops data
- C. Metrics are stored as text
- D. Users are not attributable

`correct_option: B` — This is the arithmetic of the data model, not a vendor limitation, and it is why per-case identification belongs to traces and logs.

**F4-U9-MCQ-03** — Which question is a log uniquely better at answering than a metric?

- A. Exactly what happened in this one failing request
- B. What was the error rate over the last five minutes
- C. Whether the failure is rising
- D. How many tenants were affected

`correct_option: A` — Logs carry per-event detail. Computing counts from them is a query over everything, which is what metrics exist to avoid.

**F4-U9-MCQ-04** — What does a trace contribute that neither logs nor metrics do?

- A. Volume
- B. Long-term retention
- C. Cardinality
- D. Causal structure with per-span timing, so you can see which call the request waited on

`correct_option: D` — The parent-child structure with durations is what localises latency and failure to a component, including across calls you do not own.

**F4-U9-MCQ-05** — Trace sampling is 1% and 18 error traces are visible. What may you state?

- A. Eighteen learners were affected
- B. Nothing about the failure
- C. Approximately 1,800 requests failed, of which we have 18 examples
- D. The failure rate is 1%

`correct_option: C` — A count derived from a sample is an estimate, and the sentence a support lead sends depends on distinguishing the two.

**F4-U9-MCQ-06** — Which correlation-contract requirement is violated by an identifier that changes on retry?

- A. It must be free of meaning
- B. It must be returned to the caller
- C. It must be stable across retries
- D. It must be recorded in traces

`correct_option: C` — Otherwise each attempt looks like a separate incident, and the duplicate-effect question from the reliability chapters becomes unanswerable.

**F4-U9-MCQ-07** — Which attribute is the highest-value addition to telemetry for incident diagnosis, and why?

- A. The release version or commit, because the first useful incident question is what changed
- B. The user identifier, for attribution
- C. The request duration
- D. The response size

`correct_option: A` — Without release identity, "what changed" is answered from a hand-maintained deploy log, which is accurate by convention and fails at the moment it matters.

**F4-U9-MCQ-08** — Why must a refusal, a grounding failure and a timeout be recorded as distinct outcome categories?

- A. Because they are three different problems with three owners, and one status code merges them into one nobody can act on
- B. For storage efficiency
- C. Because HTTP requires it
- D. Because refusals must be hidden from metrics

`correct_option: A` — All three can be a 200 or all three a 500; the outcome category is what preserves the distinction the product makes.

**F4-U9-MCQ-09** — What does the question list method protect against?

- A. Instrumenting without knowing what must be answerable, which defers a schema decision to the middle of an incident
- B. Excessive telemetry cost only
- C. Regulatory non-compliance
- D. Slow dashboards

`correct_option: A` — Ten questions written before instrumentation expose the missing attribute at design time, when it is a line of code rather than an hour of an incident.

**F4-U9-MCQ-10** — Why is a correlation identifier that encodes the tenant a poor design?

- A. It is longer than necessary
- B. It cannot be logged
- C. It breaks trace propagation
- D. It becomes personal data and invites code that parses it instead of looking it up, so a tenant change requires rewriting history

`correct_option: D` — Identifiers should be opaque; meaning inside them is a hidden dependency on the encoding.

**F4-U9-MCQ-11** — Why is cause-based alerting, such as CPU above a threshold, unreliable as a page?

- A. The threshold bears no fixed relation to user experience, so it pages for conditions that affect nobody and stays silent for ones that do
- B. CPU is hard to measure
- C. It fires too rarely
- D. It requires a dashboard

`correct_option: A` — Symptom-based alerting on a service-level objective fires only when someone is affected, which is the definition of worth waking for.

**F4-U9-MCQ-12** — A p50 latency of 200 ms is reported as healthy while 2% of requests take 30 seconds. What has happened?

- A. The metric is lying
- B. The 2% are outliers to ignore
- C. Sampling was misconfigured
- D. The mean hides the tail; latency must be reported at a percentile matching the population's tolerance, with request counts

`correct_option: D` — The 2% are the ones writing to support. The statistic is correct and the reporting choice hides the incident.

**F4-U9-MCQ-13** — An aggregate error rate is under 1% while one tenant sits at 40%. Which error class is this?

- A. A sampling error
- B. The same aggregation error as a composite quality score — the pool hides the cohort
- C. A cardinality error
- D. A correlation error

`correct_option: B` — The remedy is breaking the metric down by the one or two dimensions corresponding to a customer relationship, usually tenant and release.

**F4-U9-MCQ-14** — A release is merged, pushed and the ticket closed, but customers still see the old behaviour. What is the only reliable evidence that a release happened?

- A. The pipeline reported success
- B. The commit exists on main
- C. The deployment log was updated
- D. The service's own reported version matches the intended artefact

`correct_option: D` — A pipeline reports on its execution; a service reports on reality. Only the comparison converts a deployment into evidence.

**F4-U9-MCQ-15** — Which of the four release questions is a precondition rather than a contingency?

- A. What is my way back, verified and still present
- B. What am I shipping
- C. Did it pass
- D. What is running now

`correct_option: A` — The way back must be established before the way forward, because it is needed at the moment establishing it is hardest.

**F4-U9-MCQ-16** — A quality gate ran against a rebuild of the same commit rather than the shipped artefact. What is the defect?

- A. The gate was too strict
- B. The gate certified a sibling; results must bind to the artefact digest, which is why artefacts are built once and promoted
- C. The commit was wrong
- D. The gate should have run twice

`correct_option: B` — Everything is green and the certified artefact is not the deployed one, which is the most dangerous configuration a release can be in.

**F4-U9-MCQ-17** — A gate cannot load its evaluation data and reports pass. What must it report instead, and why?

- A. Pass, because no failure was observed
- B. A warning, and continue
- C. Invalid, treated as fail, because an unevaluated release is not a passing release
- D. The previous run's result

`correct_option: C` — The absence of a failure is not a failure in most code, which is why this is a fail-closed rule rather than an implementation detail.

**F4-U9-MCQ-18** — A team lowers a quality threshold at 23:00 to ship a fix. What makes this legitimate or not?

- A. Whether the fix is important
- B. Whether it is a recorded decision with a named approver, a stated risk and an expiry
- C. Whether the CTO was awake
- D. Whether the gate was automated

`correct_option: B` — Shipping on an accepted risk is legitimate; doing it unrecorded means the next team does not know the bar moved, and an exception without expiry becomes the new threshold.

**F4-U9-MCQ-19** — Why can a release touching a shared request contract not be deployed component by component?

- A. Because deployments are slow
- B. Because contracts cannot be versioned
- C. Because the window in which versions disagree produces a partial state where one side cannot parse the other
- D. Because the gate runs per component

`correct_option: C` — The rule is to identify changes that cannot be safely separated and treat them as one release unit with one identity.

**F4-U9-MCQ-20** — Which migration sequence keeps each release point reversible?

- A. Drop the old column, then release the code that stops using it
- B. Apply everything in one release
- C. Add the new column, release the code that uses it, then release the code that stops using the old path, then drop
- D. Never migrate

`correct_option: C` — Expand then contract. A destructive migration in the same release as the code that stops using a column creates a release you cannot roll back.

**F4-U9-MCQ-21** — What does a feature flag change about the risk profile of a release?

- A. It removes the need for gates
- B. It makes the artefact immutable
- C. It eliminates partial states
- D. It separates deploy from release, making rollback immediate and surgical, at the cost of an owner, an expiry and telemetry that records flag state

`correct_option: D` — Without the three obligations, behaviour becomes a function of configuration nobody can enumerate.

**F4-U9-MCQ-22** — Why are small batch sizes safer, independently of velocity?

- A. They are diagnosable — When a defect appears, the change set is small enough that the cause can be named
- B. They use less compute
- C. They require fewer gates
- D. They avoid the need for rollback

`correct_option: A` — A gate's value depends on the change being small enough that a failure identifies its cause rather than requiring bisection.

**F4-U9-MCQ-23** — Which statement correctly characterises the limit of a release gate?

- A. Gates establish correctness
- B. Gates prevent regression and cannot detect the absence of a requirement nobody wrote
- C. Gates replace human judgement
- D. Gates remove the need for observability

`correct_option: B` — If nobody wrote a test for tenant isolation, no gate fails for its absence, and the gate set's coverage is itself a design decision no gate audits.

**F4-U9-MCQ-24** — An administrator route returns 500 while the learner path works. What makes "it is isolated" a finding rather than a claim?

- A. The severity label
- B. Each unaffected surface having been checked independently rather than inferred from the failing route
- C. The error being a server error
- D. The absence of customer complaints

`correct_option: B` — The verified surface table is what stops both an unnecessary escalation and a missed one.

**F4-U9-MCQ-25** — Why does verifying a hypothesis require the check to be falsifiable?

- A. To satisfy the incident template
- B. Because results must be reproducible
- C. Because a check that cannot come out the other way is a confirmation ritual, and verification exists to let the explanation die cheaply
- D. Because it must be automated

`correct_option: C` — The properties are read-only, falsifiable and recorded; the third is so the next responder does not repeat the work.

**F4-U9-MCQ-26** — A defect is isolated to one route while several routes work. What diagnostic does that give you?

- A. The defect is in shared infrastructure
- B. The working routes are the control group: ask what the failing route does that they do not
- C. The failing route should be rewritten
- D. The incident is low severity

`correct_option: B` — The contrast localises the assumption. The working paths were there the whole time and are the cheapest evidence available.

**F4-U9-MCQ-27** — Which closure practice makes an incident record more trustworthy rather than less?

- A. Reporting every criterion as satisfied
- B. Closing as soon as the symptom stops
- C. Recording one capability as separately unverified, with an owner, instead of implying the surface is wholly accepted
- D. Deferring all verification to the next release

`correct_option: C` — An incident closed with a named residual risk is more trustworthy than one closed all-green, because the second is usually a decision not to look.

### §3.2 SA — 9 items

**F4-U9-SA-01**
*Stem:* Explain the structural reason metrics cannot name individuals, and how the three signals divide the work of answering a question about affected users.
*canonical_answer:* A metric label creates one time series per distinct value, so a per-user label produces unbounded cardinality that the store cannot hold; it either drops data or fails. Metrics therefore answer whether a population is in trouble and how much. Traces and logs identify individual cases: the trace provides the failing request and the span, the log provides the exact decision. The join between them — through a correlation identifier, a tenant and a release — is what lets an engineer enumerate the population from a discovered case, which is the question that cannot be answered by any one signal alone.
*Marking note:* The cardinality argument plus the division of labour and the role of the join.

**F4-U9-SA-02**
*Stem:* State the requirements of a correlation contract and explain the failure introduced by breaking the retry requirement.
*canonical_answer:* The identifier must be stable across retries, propagated across every hop including dependencies you do not own, returned to the caller so a support conversation can be tied to server evidence, recorded in all three signals, and free of encoded meaning. Breaking stability means each attempt carries a different identifier, so retries appear as separate incidents, the duplicate-effect question cannot be answered, and a support report referencing "the request" cannot be matched to the attempt that actually failed.
*Marking note:* At least four requirements, and the retry failure described concretely.

**F4-U9-SA-03**
*Stem:* Trace sampling runs at 1% with 100% of errors retained. A dashboard shows 18 failing traces. Write the honest statement, and explain why the dishonest version is dangerous.
*canonical_answer:* The honest statement is that approximately 1,800 requests failed and we hold 18 examples of the failure. The dishonest version — "18 learners are affected" — asserts a population figure derived from a sample, and it is dangerous because it is the sentence that reaches a customer or an incident notice; it understates impact by two orders of magnitude and cannot be corrected later without appearing to have misled.
*Marking note:* The estimate framed correctly, plus the consequence of the false precision.

**F4-U9-SA-04**
*Stem:* Why is the question list a design artefact rather than documentation, and what does it change about the cost of a missing attribute?
*canonical_answer:* Because instrumentation is a schema decision that determines which questions are answerable later, and the list forces those decisions to be made when they are cheap. A missing attribute at design time is one field on a log line; the same attribute missing during an incident is the work of reconstructing it from other sources, or the inability to answer at all, while support queues fill. The list also gates the other direction: a signal that answers no listed question has earned its removal, which bounds telemetry cost.
*Marking note:* The schema argument plus the cost comparison and the removal gate.

**F4-U9-SA-05**
*Stem:* Explain why symptom-based alerting is preferred over cause-based alerting, and what the third alert class is for.
*canonical_answer:* A cause threshold such as CPU has no fixed relationship to user experience, so it pages for conditions that affect nobody and remains silent for conditions that do. A symptom expressed as a service-level objective fires precisely when users are receiving less than promised, which is the only condition worth waking someone for; cause metrics then explain the alert rather than raise it. The third class — record, for events nobody will act on — exists so that those events do not dilute the page channel, because an alert stream that must be skimmed is one in which the page that mattered is missed.
*Marking note:* The symptom argument and the purpose of the third class as channel hygiene.

**F4-U9-SA-06**
*Stem:* State the four questions a release must answer, and explain why the fourth is a precondition rather than a contingency.
*canonical_answer:* What am I shipping — an exact commit and immutable digest; did it pass — gate results bound to that artefact; what is running now — the service's own reported version; and what is my way back — a named, verified prior artefact that still exists. The fourth is a precondition because the moments when a rollback is needed are the moments when establishing one is hardest: the registry may have pruned it, the release may have been superseded during the incident, and the team is under time pressure. Verifying it before the forward release takes minutes.
*Marking note:* All four questions and the precondition argument with a concrete mechanism.

**F4-U9-SA-07**
*Stem:* A gate returns pass when its evaluation data fails to load. Explain the correct behaviour and why this class of bug is common.
*canonical_answer:* It must return invalid and be treated as a failure, blocking the release, because the absence of an observed failure is not evidence of success and an unevaluated release is not a passing release. The bug is common because the natural implementation treats "no failures recorded" as a pass, and because the load path is exercised rarely — so the first time the branch is taken may be during a change to the evaluation data, when the team is least inclined to investigate a green result.
*Marking note:* Fail-closed behaviour plus a reason it is a common implementation error.

**F4-U9-SA-08**
*Stem:* Explain why scope precedes cause in an incident, and name the artefact the first hour should produce.
*canonical_answer:* Because scope determines the response: whether to escalate, whether a customer must be told, how much time pressure the diagnosis proceeds under, and whether the cause hunt can be conducted calmly. Investigating cause first risks fixing something the customer is not experiencing and missing a surface that is failing. The artefact is a verified surface table — each surface marked working, failing or unverified — because "it is isolated" is a claim until each surface has been checked, and only then is it a finding.
*Marking note:* The response argument plus the surface table with the claim-versus-finding distinction.

**F4-U9-SA-09**
*Stem:* An upstream service returns a wrapped object where the calling code assumed a bare array. Explain what class of defect this is, why tests did not catch it, and the two-part shape of a good fix.
*canonical_answer:* It is an unverified contract assumption: every call to something you do not own is a hypothesis about its behaviour, and this one was never stated. Tests did not catch it because the tests supplied the same assumed shape, so the stub encoded the same assumption as the code. A good fix has two parts: normalise at the boundary — accept the documented shapes and reject the undocumented ones, absorbing drift in one place — and decide per field whether a failure should degrade or fail, so an optional enrichment yields a reduced response rather than a total one while a required field still fails.
*Marking note:* The class named, the test-blindness explained, and both parts of the fix.

---

## §4 — Coverage Map

| Chapter | MCQ items | SA items | Layer |
|---|---|---|---|
| F4.1.1 Evaluation Starts with Intended Use | U8-01 to U8-09 | U8-01 to U8-03 | A |
| F4.1.2 RAG and Agent Evaluation | U8-10 to U8-18 | U8-04 to U8-06 | **C** |
| F4.1.3 Security, Privacy and Compliance | U8-19 to U8-27 | U8-07 to U8-09 | **B** |
| F4.2.1 Logs, Metrics and Traces | U9-01 to U9-09 | U9-01 to U9-03 | A |
| F4.2.2 Continuous Delivery and Release Gates | U9-10 to U9-18 | U9-04 to U9-06 | A |
| F4.2.3 Incident Response | U9-19 to U9-27 | U9-07 to U9-09 | **C** |

**Blueprint §4.3 arithmetic, and the two deviations in the programme.** 54 MCQ and 18 SA for a six-lesson strand is 9 and 3 per chapter, giving 27 and 9 per unit. That is **one and a half times** the Blueprint's per-unit target of 18 and 6, and it therefore does **not** preserve the per-lesson density of F1, F2 or F5, which are all 6 and 2 per chapter. An earlier version of this paragraph claimed to preserve the density of F1 and F2, and a later correction claimed F4 was the programme's *only* deviation; both were wrong, because **F3 is also at 27 and 9 per unit** — six chapters across two units, 54 and 18 items. The error is corrected in place rather than deleted, because a bank that misdescribes its own coverage is a bank whose coverage is unknown, and because the correction itself was wrong once before it was measured.

The deviation is retained rather than repaired. The items are sound and were balanced by tool; deleting eighteen of them to reach 36 would remove coverage of F4.1.2 and F4.2.3, which are the stratum's two Layer C chapters. What changes is that the deviation is now recorded as a deviation: F5 returns to 18 and 6 per unit, and a programme total at Blueprint density is 216 MCQ and 72 SA. The banks total **252 and 84**, exceeding the target by 36 MCQ and 12 SA — eighteen items from F3 and eighteen from F4, six SA from each. Any future reconciliation of this figure must treat both strands as deviations, not one.

---

## §5 — Answer-Key Distribution (measured)

| Unit | A | B | C | D | Total |
|---|---|---|---|---|---|
| U8 | 7 | 7 | 6 | 7 | 27 |
| U9 | 7 | 7 | 7 | 6 | 27 |
| **Total** | **14** | **14** | **13** | **13** | **54** |

**A note on how the defect was caught this time.** The bank was written with the key in the first position, as always, which produced **46 of 54 on option B** — the fourth occurrence. The balancing tool reported it, refused to write the file on its first run because a rationale contained the phrase *"the first answer"* (legitimate domain language about an agent's initial response, which the positional-language scan cannot distinguish from a reference to option A), and wrote only after the phrase was reworded to *"the initial answer"*. That is the intended division of labour: the tool does not decide whether the content is right, but it refuses to let a mechanically detectable problem through, and it prints the before-count so the defect is recorded rather than hidden.

**Why the numbers are stated rather than implied.** The answer-clustering defect has occurred three times in this programme: F1 at 31 of 36 on option B, F2 at 51 of 54, and F3 at 47 of 54. Each was invisible by reading and each was found by counting after the file was written. This bank is the first in the programme to be balanced by a tool rather than by a careful pass: `_system/balance-mcq-key.py` captures each item's correct answer text from its first-position key, moves that text to a position from a balanced deterministic sequence, restores block spacing as part of the permutation, and verifies by re-parsing the written file against the captured ground truth. The tool carries its own `--self-test`, and the figures above are its output rather than an intention.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial authoring. 54 MCQ and 18 SA across 27 and 9 per unit, 9 and 3 per chapter, covering all six F4 chapters. First bank in the programme balanced by `_system/balance-mcq-key.py` rather than by a manual pass, closing an authoring-method defect that had recurred three times. | masterpod (Strategy & Capital) — for Founder ratification |
