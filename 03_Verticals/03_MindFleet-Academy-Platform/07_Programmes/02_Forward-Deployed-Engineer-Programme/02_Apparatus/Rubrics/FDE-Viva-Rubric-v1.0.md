---
title: "FDE Viva Rubric"
type: assessment-rubric
programme: fde
doc_kind: fde-apparatus
apparatus_type: viva-rubric
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
rubric_id: "FDE-VIVA-RUBRIC-v1.0"
criteria: 5
levels: 5
duration_minutes: 20
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Apparatus/Rubrics/FDE-Viva-Rubric-v1.0.md"
tags:
  - fde-apparatus
  - rubric
  - viva
  - assessment
  - internal-exclude
related:
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[FDE-Capstone-Rubric-v1.0]]"
  - "[[FDE-Exception-Protocol-v1.0]]"
---

# FDE Viva Rubric

> **`agent_scope: internal-exclude`.** Scoring apparatus and viva conduct standard. Never admitted to the Tutor's C3 index.
>
> **Why this instrument exists.** A rubric-scored capstone can be produced with substantial assistance. The recorded viva is the programme's AI-resistant integrity mechanism: it establishes, in a live exchange, whether the student understands the system they submitted and can defend its decisions. It is the reason the credential means something, and it is deliberately the least automatable thing in the programme.

---

## §1 — What the viva establishes

Not whether the student can build. That is the capstone's job. The viva establishes four things that an artefact cannot:

| What it establishes | Why the artefact cannot |
|---|---|
| **Ownership** | Whether the decisions in the submission were the student's, and whether they know why each was made |
| **Depth** | Whether the understanding survives a change in the question — the assessment of whether knowledge is structural or recited |
| **Honesty** | Whether the student's account of limitations matches the artefacts, and whether undisclosed problems exist |
| **Judgement under question** | Whether the student defends a position when it is right and revises it when it is not |

---

## §2 — Conduct

| Element | Standard |
|---|---|
| Duration | 20 minutes: approximately 16 minutes of exchange, 4 minutes of record |
| Recording | Mandatory. `recording_ref` is written to the viva record; the recording is retained per the retention schedule |
| Participants | The student and one assigned assessor. A second assessor may observe for moderation |
| Preparation | The assessor reads the submission and formulates questions **before** the session; the questions are not supplied to the student in advance |
| Structure | Open on a decision the student made; move through the four areas in §3; close on limitations |
| Disclosure | The student may state where AI was used at any point; a disclosure during the viva is credited, a contradiction with the written disclosure is assessed under §5 |

**The student is told, in advance and in the brief, that the viva covers the submission, that it will ask about what went wrong, and that a limitation they disclosed will be discussed as designed rather than as a defect.** There is no hidden trap in this instrument. The trap that exists — concealment — is one the student is warned about.

---

## §3 — The five criteria

Each scored 0–4. The viva's `result` is a determination against the published capstone rubric and this instrument together; this rubric does not produce a separate percentage.

### Criterion 1 — Decision ownership

| Level | Anchor |
|---|---|
| **0** | Cannot explain why a central design decision was made |
| **1** | Describes what was built but attributes decisions vaguely; cannot distinguish their own choice from a default |
| **2** | Explains the significant decisions and their alternatives; can identify which were theirs |
| **3** | As level 2, plus: states what each decision cost — the option given up — and would make the same decision again or not, with a reason |
| **4** | As level 3, plus: identifies a decision they would now reverse, and what evidence changed their view |

### Criterion 2 — Structural understanding

| Level | Anchor |
|---|---|
| **0** | Cannot describe the system's data flow |
| **1** | Describes the flow as built, and cannot reason about it under a changed assumption |
| **2** | Explains the data flow and the boundaries; can say what would break if one component were removed or replaced |
| **3** | As level 2, plus: reasons correctly about a hypothetical — a change in volume, in corpus, in the model, or in the source data |
| **4** | As level 3, plus: identifies a property of the design that is load-bearing and invisible, and explains what would happen if someone removed it in good faith |

### Criterion 3 — Evidence discipline

| Level | Anchor |
|---|---|
| **0** | Cannot say how any claim in the submission was established |
| **1** | Reports numbers as facts; cannot distinguish a measurement from an estimate from an assumption |
| **2** | Distinguishes measured from estimated; can name the source of each significant number |
| **3** | As level 2, plus: states what the evidence does **not** permit them to claim, unprompted |
| **4** | As level 3, plus: identifies a claim they removed from the submission because it could not be defended |

### Criterion 4 — Honesty about limitations

| Level | Anchor |
|---|---|
| **0** | Asserts the system works; contradicts the submitted artefacts when asked about known problems |
| **1** | Acknowledges limitations only when the assessor names them |
| **2** | States the limitations recorded in the submission, accurately |
| **3** | As level 2, plus: names at least one limitation that is not in the submission but is visible in the artefacts, and has a view on its severity |
| **4** | As level 3, plus: describes what they would monitor to know whether a limitation had become a failure, and what the threshold would be |

Criterion 4 is the one that most reliably separates a strong candidate from a rehearsed one, because a rehearsed account of limitations is exactly the submission's limitations statement read back.

### Criterion 5 — Judgement under question

| Level | Anchor |
|---|---|
| **0** | Changes position to agree with the assessor, or refuses to consider an alternative |
| **1** | Defends every position equally, including ones the evidence does not support |
| **2** | Defends a position when pressed and gives a reason; concedes one when the assessor produces a better argument |
| **3** | As level 2, plus: distinguishes between a question that reveals a real gap and one that tests a preference, and responds differently to each |
| **4** | As level 3, plus: revises a position during the viva on the strength of the assessor's argument, and states what would have to be true for the original position to have been right |

---

## §4 — Question design

The assessor's questions are the instrument. Four rules keep them honest:

| Rule | Reason |
|---|---|
| **Start from a specific artefact** | "You wrote X. How did you arrive at it?" is answerable and checkable; "tell me about your project" is not |
| **Ask for a number's origin before asking for its value** | The origin is the discriminator; the value is a memory test |
| **Ask at least one question whose answer the assessor already knows** | This is how a rehearsed account is distinguished from an understood one |
| **Ask about what went wrong** | The student was told this would happen; the response to it is the strongest single signal available |

**A question that cannot be answered differently by a strong and a weak candidate is not a good question.** "Did you consider security?" can be answered identically by both. "Your dossier says the export is redacted. Show me where, and tell me what happens to the unredacted copy" cannot.

---

## §5 — Integrity findings

The viva is where undisclosed assistance most often becomes visible. Three findings, graded by what the evidence supports:

| Finding | Evidence | Consequence |
|---|---|---|
| **Disclosed assistance** | The student's account matches the written disclosure | None — the disclosure is the governance artefact, and using AI is permitted when it is disclosed |
| **Understated disclosure** | The written disclosure omits use that the artefacts make evident, and the student volunteers it in the viva | Recorded; the assessor notes the discrepancy; the student may correct the disclosure and continue. **Not automatic failure** — this is what the viva is for |
| **Concealment** | The student's account contradicts the artefacts and the student maintains it when contradicted | Critical finding C5 on the capstone rubric; the viva records `fail` |

**The distinction between the second and third rows is not the amount of assistance. It is the response to being asked.** A student who says "I should have disclosed that" has demonstrated the judgement the credential is about. A student who asserts a capability they do not have has demonstrated its absence.

---

## §6 — Recording the outcome

| Field | Content |
|---|---|
| `rubric_id` | `FDE-VIVA-RUBRIC-v1.0` plus the capstone rubric identifier |
| Per criterion | Score 0–4 against each of the five criteria |
| `total_score` | Stored for audit and analytics; not the basis of the determination |
| `result` | `pass` · `referred` · `fail` — the assessor's determination |
| `recording_ref` | The retained recording |
| `notes` | The reason for any score at 1 or 4; any integrity finding and its row in §5; the student's disclosures during the session |

The viva record is **append-only**. A correction is a new record that supersedes the previous one by convention; the previous row is never edited or deleted.

**`referred` is a real outcome, not a soft failure.** A student referred may submit a new capstone version and be re-vivaed. The referral reason is recorded so that the second viva assesses the revised work rather than restarting the conversation.

---

## §7 — Assessor calibration

| Practice | Standard |
|---|---|
| Paired first vivas | An assessor's first three vivas are observed and discussed before their determinations stand alone |
| Recorded sampling | A sample of completed vivas is reviewed against this rubric for consistency of level application |
| Disagreement resolution | Where two assessors differ by two levels on any criterion, the rubric anchors decide, not seniority |
| Drift check | Where a criterion is scored 3 or 4 for more than three-quarters of a cohort, the criterion is reviewed before the next window — a criterion that discriminates nothing is a criterion with the wrong anchors |

**The last row is the one that keeps the instrument alive.** Criteria drift towards generosity for reasons that are entirely human: a viva is an uncomfortable conversation to grade harshly in real time. The distribution is the control.

---

## §8 — What the viva must not become

| Not this | Because |
|---|---|
| A second capstone assessment | The rubric already scored the artefacts; the viva assesses the person's understanding of them |
| A style test | Fluency is not the construct, and it is unevenly distributed across candidates for reasons unrelated to competence |
| An interrogation about tooling | Whether a student can recite a library's API is not the question; whether they understand the pipeline is |
| A rescue for a weak submission | A viva may raise a dimension where the artefact supports it. It may not supply an artefact that was not submitted |
| A rubber stamp | A viva that passes everyone destroys the credential's only AI-resistant property, which is the entire reason the instrument exists |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial authoring. Establishes the recorded viva as the programme's AI-resistant integrity mechanism and states why the artefact cannot establish ownership, depth, honesty or judgement under question. Conduct standard with prior question formulation and the assessment of undisclosed assistance. Five criteria at five levels each — decision ownership, structural understanding, evidence discipline, honesty about limitations, judgement under question — with anchors written so that a strong and a weak candidate answer differently. Four question-design rules. Three integrity findings distinguishing understated disclosure from concealment by the response to being asked. Recording schema, the append-only rule, and the specification of `referred` as a real outcome. Calibration practices including the drift check, and five things the viva must not become. | masterpod (Strategy & Capital) — for Founder ratification |
