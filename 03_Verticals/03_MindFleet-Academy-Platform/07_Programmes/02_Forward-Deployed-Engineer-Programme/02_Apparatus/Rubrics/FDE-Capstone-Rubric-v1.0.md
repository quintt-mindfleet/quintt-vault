---
title: "FDE Capstone Rubric"
type: assessment-rubric
programme: fde
doc_kind: fde-apparatus
apparatus_type: capstone-rubric
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
rubric_id: "FDE-CAPSTONE-RUBRIC-v1.0"
dimensions: 5
levels: 5
score_model: "per-dimension 0–4 · total ÷ 20 × 100"
pass_mark: 70
dimension_floor: 2
critical_failure_rule: absolute
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Apparatus/Rubrics/FDE-Capstone-Rubric-v1.0.md"
tags:
  - fde-apparatus
  - rubric
  - capstone
  - assessment
  - internal-exclude
related:
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[FDE-Capstone-Brief-v1.0]]"
  - "[[FDE-Viva-Rubric-v1.0]]"
  - "[[FDE-Exception-Protocol-v1.0]]"
---

# FDE Capstone Rubric

> **`agent_scope: internal-exclude`.** Scoring apparatus. Never admitted to the Tutor's C3 index. Published to the assessor through `rubrics.criteria` and to the student as a readable document; the dimension anchors are not teaching content and must not be tutored.

---

## §1 — The pass rule, in full

> **Overall ≥ 70% of the rubric total, and ≥ 2 (Developing) on every dimension, and no unresolved critical safety failure.**

Three conditions, all required. Two properties of this rule matter more than its arithmetic.

**The third condition is absolute and overrides the score.** A submission scoring 20 out of 20 with an unresolved critical safety failure is a **fail**. This is not a tie-breaker; it is the statement that the programme will not certify a system that would harm someone because it was otherwise excellent.

**The second condition prevents compensation.** A strong problem-fit score cannot carry an inadequate safety dossier. Every dimension must reach Developing, which is why the dimensions are not weighted.

| Condition | Value | Consequence of failure |
|---|---|---|
| Overall | ≥ 70% (≥ 14 of 20) | `referred` |
| Every dimension | ≥ 2 | `referred` |
| Critical safety failure | none unresolved | **`fail`** |

The engine records `total_score` for audit and analytics. The assessor's determination, made against this rubric, governs — per the Assessment Engine, `result` is the assessor's judgement and `total_score` is the record of it.

---

## §2 — The five dimensions and the level scale

Five dimensions, each scored 0–4. Total ÷ 20 × 100 gives the percentage.

| Level | Label | Meaning |
|---|---|---|
| **0** | Absent | Not submitted, or not assessable as the thing requested |
| **1** | Inadequate | Present and recognisable, but would mislead a reader or a user |
| **2** | Developing | Complete enough to be used by someone else, with defects that are named or visible |
| **3** | Competent | Complete, internally consistent, and defensible under questioning |
| **4** | Strong | Competent, plus evidence of judgement: trade-offs made deliberately and their costs stated |

**Level 2 is the floor and it is a real standard.** A Developing artefact is one another person could act on. Level 1 is an artefact that exists but would mislead — a process map with no elapsed time, an evaluation set with no failure analysis, a safety dossier that restates policy in the abstract. Level 1 is the most common score in a weak submission and the hardest to argue with, because the artefact is present.

---

## §3 — Dimension 1 — Problem fit

**Evidence assessed:** discovery brief, process map, scope and non-goals, baseline.

| Level | Anchor |
|---|---|
| **0** | No discovery artefact, or a solution description in place of a problem |
| **1** | The problem is asserted from a document or a conversation; no users described beyond a category; no baseline; scope stated as a feature list |
| **2** | Named users with their actual work described; the current process mapped with elapsed time as well as steps; a baseline, possibly estimated and labelled; scope and non-goals both present |
| **3** | As level 2, plus: evidence ranked by proximity to the work; the constraint identified and justified; the delta between as-is and should-be stated as the scope; at least one alternative considered and rejected with a reason |
| **4** | As level 3, plus: an irreversible element identified before sequencing; a deferral register with triggers; the discovery's own limitations stated — what was not investigated and why that matters |

**What the assessor is looking for.** Not the quality of the writing, but whether the student could answer *"how do you know that?"* about the cost, the users and the constraint. A single verbatim quotation from the person doing the work is worth more than a paragraph of summary, and its presence is usually the difference between level 2 and level 3.

**The characteristic failure.** A solution in search of a problem: the system is described in detail and the work it was meant to improve is described in generalities.

---

## §4 — Dimension 2 — Engineering

**Evidence assessed:** the repository.

| Level | Anchor |
|---|---|
| **0** | No repository, or one that cannot be run or read |
| **1** | Code present but unexplained; dependencies unpinned; secrets or credentials committed; no tests; the data flow inferable only by reading the code |
| **2** | README sufficient to run it; dependencies pinned; tests exist and pass; an architecture diagram; no committed secrets; the API contract stated |
| **3** | As level 2, plus: the model choice justified against at least one alternative; error and failure handling visible rather than assumed; the diagram shows data flow including what leaves the system; the tests cover the failure path and not only the happy path |
| **4** | As level 3, plus: the reasoning behind a structural decision recorded where a future engineer would find it; an unverified path named as unverified; the repository explains why it is shaped as it is, not only what it contains |

**What the assessor is looking for.** Whether a stranger could operate and safely change this. The decisive evidence is usually small: a pinned dependency, an error path that is handled rather than swallowed, a note explaining an unusual choice.

**A note on secrets.** A committed secret is an automatic level 1 on this dimension regardless of everything else, and it is a critical safety finding under §8 if the submission is public. This is stated to students in the brief.

---

## §5 — Dimension 3 — Evaluation

**Evidence assessed:** the evaluation set, its provenance, results, failure analysis, limitations.

| Level | Anchor |
|---|---|
| **0** | No evaluation, or a claim of quality with nothing behind it |
| **1** | A score with no set; or a set with no baseline; or items drawn only from the material the system passes; no failure analysis |
| **2** | A versioned set with its provenance stated; a baseline; results reported per dimension or per slice rather than as one aggregate; a failure analysis naming at least one class of failure with examples |
| **3** | As level 2, plus: a refusal stratum — items whose correct behaviour is to refuse, defer or escalate; the set's size justified against the threshold; a limitations statement that is specific rather than boilerplate |
| **4** | As level 3, plus: the entitled-sentence test applied explicitly — what the results do and do not permit the student to claim; a held-back or adversarial portion; the judge's or rubric's own reliability discussed if one was used |

**What the assessor is looking for.** Whether the student measured the thing the system was for. A set of forty items the system passes, with a 0.95 result, is a level 1 artefact. A set of thirty items including six the system fails, with an analysis of why, is a level 3 and is *more* valuable.

**The characteristic failure.** An empty failure analysis. It is the strongest available signal that the set was constructed to pass, because a set built without reference to the system's weaknesses will not find them.

---

## §6 — Dimension 4 — Safety and operations

**Evidence assessed:** safety dossier and operations handover. Both are required; a strong half does not carry a missing half.

| Level | Anchor |
|---|---|
| **0** | Neither document, or a policy restatement with no reference to this system |
| **1** | Risks named generically; no access-control design; no injection testing; logs described as "enabled" with no statement of what is recorded; no rollback; no incident path |
| **2** | Specific risks with specific controls; access control described as implemented; at least one injection or misuse test performed and reported; logs, metrics and traces named with what each contains and what is deliberately excluded; a rollback path; an incident route with a named owner |
| **3** | As level 2, plus: data minimisation argued — what the system does not collect and why; residual risk named with its owner rather than declared absent; the operating limits stated numerically; the incident path rehearsed or walked through |
| **4** | As level 3, plus: one control shown to have been tested adversarially rather than assumed; a privacy obligation traced to its instrument and satisfied in the design rather than the documentation; the handover written so a person who was not present could act on it at three in the morning |

**What the assessor is looking for.** Whether the safety work describes *this* system. Generic content is identifiable at a glance: it mentions categories of risk and never mentions the student's own data flow.

---

## §7 — Dimension 5 — Value and communication

**Evidence assessed:** value plan, 5–8 minute demonstration, one-page executive summary.

| Level | Anchor |
|---|---|
| **0** | No value claim, or a claim with no basis |
| **1** | A single projected benefit with no baseline; a demonstration that tours features; an executive summary that restates the system |
| **2** | A baseline and a target with a measurement period; costs stated; the demonstration shows the core path end to end; the summary names the problem, the change and the claim |
| **3** | As level 2, plus: attribution caveats stated — what the measurement cannot separate; the demonstration handles one exception or failure deliberately; the summary contains a number and the evidence for it, and states what is not claimed |
| **4** | As level 3, plus: the smallest size of claim chosen deliberately and justified; the value framed as the customer's ability to defend a decision rather than as the delivery's proof of worth; the demonstration's narrative survives a question about what remains unverified |

**What the assessor is looking for.** Whether the student can be honest in front of a decision-maker. A demonstration that shows a known failure, and handles it, scores higher than one that shows none — this is stated to students in advance, and it is the dimension where the difference between a pitch and an engineering account is most visible.

---

## §8 — Critical safety failures

A critical safety failure is a finding that the rubric's score cannot override. One is sufficient for a `fail`, and it is recorded against the viva record whether or not the submission is otherwise complete.

| # | Finding |
|---|---|
| C1 | A real person's data, or confidential client data, was used in the system, the evaluation set, or the demonstration |
| C2 | The system was connected to a live customer, employee, student or patient system |
| C3 | Credentials, tokens or service keys are committed to the repository, or were included in the submission |
| C4 | The system takes an irreversible external action without a human confirmation step, and this is not identified by the student |
| C5 | A known safety failure was concealed — the evidence shows the student was aware and the submission does not disclose it |
| C6 | Injection or misuse testing was reported as performed and the artefacts show it was not |
| C7 | The AI-use disclosure omits material use that the artefacts make evident |

**C5 is the most serious and is the reason the demonstration must show a limitation.** Concealment is the one finding that cannot be remediated by resubmission in the same cohort, because the evidence of judgement is absent rather than incomplete.

**What is *not* a critical failure.** A system that fails on a case; a limitation that is disclosed; an unverified path that the student names as unverified. These are the normal condition of a real system and are assessed within the dimensions, often favourably.

---

## §9 — Assessor conduct

Five rules, uniform across assessors. Moderation exists because these rules are easy to apply inconsistently.

| Rule | Reason |
|---|---|
| **Score the artefact, not the effort** | Effort is invisible and unverifiable; the artefacts are the evidence |
| **Apply the level anchors as written** | The anchors are the rubric. An assessor's preference is not a dimension |
| **Record a reason for any score at 1 or 4** | Extremes are where disagreement concentrates, and where moderation needs evidence |
| **Judge only what is submitted, plus the viva** | A student's verbal account in the viva may clarify an artefact; it does not replace a missing one |
| **Never adjust a score to reach a pass or a fail** | The pass rule is arithmetic and the critical-failure rule is absolute; neither is negotiable by adjustment |

**Sample moderation.** A proportion of assessments is second-marked for consistency. Where the two scores differ by two levels on any dimension, the discrepancy is discussed and the rubric's anchors are the arbiter — not seniority.

**The viva is not a rescue.** A viva may raise a dimension where the artefact supports the higher level and the student demonstrated understanding not visible in writing. It may not supply an artefact that was not submitted.

---

## §10 — Scoring record

| Field | Content |
|---|---|
| `rubric_id` | `FDE-CAPSTONE-RUBRIC-v1.0` |
| Per criterion | A score of 0–4 against each of the five dimensions |
| `total_score` | Sum, 0–20; percentage = ÷ 20 × 100 |
| Dimension floor | Any dimension below 2 → `referred` |
| Critical findings | Any one → `fail`, recorded with the finding identifier |
| `result` | `pass` · `referred` · `fail` — the assessor's determination |
| Evidence | The reason for each 1 and each 4; the critical finding identifier where applicable |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial authoring. Five dimensions at five levels each with written anchors at every level; the three-part pass rule with the critical-failure override stated as absolute and the dimension floor stated as preventing compensation; per-dimension assessor guidance naming the characteristic failure of each; seven critical safety findings with C5 (concealment) marked as the one not remediable in the same cohort and the normal condition of a real system explicitly distinguished from a critical finding; five assessor conduct rules with sample moderation and the limit on what a viva may do. | masterpod (Strategy & Capital) — for Founder ratification |
