---
title: "FDE Exception Protocol"
type: operating-protocol
programme: fde
doc_kind: fde-apparatus
apparatus_type: faculty-protocol
status: draft
version: v1.0
canon_version: v1.0
last_updated: 2026-10-30
owner: Founder
classification: internal
agent_scope: internal-exclude
roles: ["Programme Assessor", "Platform Steward"]
functions: ["recorded viva", "capstone assessment", "escalation queue", "lab and security incidents"]
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Apparatus/Faculty-Protocol/FDE-Exception-Protocol-v1.0.md"
tags:
  - fde-apparatus
  - faculty-protocol
  - exception-handling
  - operations
  - internal-exclude
related:
  - "[[FDE-Programme-Blueprint-v1.0]]"
  - "[[FDE-Capstone-Rubric-v1.0]]"
  - "[[FDE-Viva-Rubric-v1.0]]"
  - "[[FDE-Capstone-Brief-v1.0]]"
---

# FDE Exception Protocol

> **`agent_scope: internal-exclude`.** Operating procedure for the four functions the platform cannot automate. Never admitted to the Tutor's C3 index.
>
> **Scope limit, stated first because it is the usual misunderstanding.** This document covers **exceptions** — the situations in which a human must intervene in an otherwise automated programme. It does not describe, and must not be extended to describe, classroom delivery, a trainer pipeline, week-by-week facilitation, or institutional per-seat arrangements. Those belong to a delivery model the platform replaced. The programme is self-paced; this protocol is what happens when self-paced is not enough.

---

## §1 — What the platform does, and what it cannot

### Automated, and not a human responsibility

Lesson rendering · knowledge checks and short-answer reveal · MCQ mastery gating at 95% · progress tracking · Tutor Q&A with citation and abstention · rubric publication · capstone submission with versioned AI-use disclosure · certificate issuance on viva pass · audit logging.

### Irreducible, and the subject of this protocol

| # | Function | Why it cannot be automated | Role |
|---|---|---|---|
| 1 | **Recorded viva** | It is the AI-resistant integrity mechanism; a machine cannot attest to a person's understanding | Programme Assessor |
| 2 | **Capstone assessment** | Judgement against a rubric on a novel artefact | Programme Assessor |
| 3 | **Escalation queue** | An abstained or low-confidence Tutor turn must reach a person, by design | Mentor (Programme Assessor in Phase 1) |
| 4 | **Lab and security incidents** | Containment, credential rotation and disclosure are accountable actions | Platform Steward |

**A fifth thing is *not* on this list and is not a programme function:** teaching. There is no scheduled instruction. If a student needs more explanation than the canon and the Tutor provide, that is an escalation with a documented resolution route (§4), not a class.

---

## §2 — The two roles

| Role | Owns | Does not own |
|---|---|---|
| **Programme Assessor** | Viva conduct and record; capstone assessment against the rubric; sample moderation; escalation resolution in Phase 1 | Platform changes, credentials, environment |
| **Platform Steward** | Sandbox and environment; starter repositories and version pins; quota and cost ceilings; incident route; accessibility conformance | Assessment outcomes, grading policy |

**Institutional functions remain institutional.** Outcome approval, credit alignment and grading policy are the partner institution's responsibility. They are not staffed by Quintuple and are not covered here.

**Planning ratio.** One Programme Assessor per 100 learners in steady state, tightening to 1:50 during viva windows. Below 1:100 the viva becomes a rubber stamp, which destroys the credential's only AI-resistant property; above 1:50 the cost stops being viable. The viva window, not the teaching load, is what sets this ratio — a consequence of the programme having no scheduled instruction.

---

## §3 — Exception 1 — The recorded viva

**Trigger.** A capstone submission has been assigned to an assessor and the student has completed every unit's mastery gate.

**Procedure.** Conduct and scoring follow `FDE-Viva-Rubric-v1.0`. The operating rules that belong here rather than in the rubric:

| Rule | Standard |
|---|---|
| Scheduling | A viva is scheduled within the assessment window; a student is not left unassigned beyond the window without a recorded reason |
| Recording | Mandatory and retained. A viva without a recording did not happen, whatever the notes say |
| Duration | 20 minutes, approximately 16 in exchange and 4 in record |
| Rescheduling | Permitted once without a recorded reason; a second reschedule is recorded with its cause |
| Non-attendance | Recorded as an event, not a result. The student is rescheduled; a third non-attendance is referred to the institution |

**Failure of the recording.** If the recording fails and cannot be recovered, the viva is void and reconducted. The assessment may not stand on notes alone, because the recording is the integrity artefact.

---

## §4 — Exception 2 — Capstone assessment

**Trigger.** A submitted capstone reaches an assessor.

**Procedure.** Scored against `FDE-Capstone-Rubric-v1.0`. The operating rules:

| Rule | Standard |
|---|---|
| Independence | An assessor does not assess a submission they supervised informally or have a personal relationship with; reassignment is automatic and not discretionary |
| Timing | The determination is recorded within the assessment window, with the per-criterion scores and the reason for any score at 1 or 4 |
| Critical findings | Any of C1–C7 in the capstone rubric is recorded as `fail` with the identifier, regardless of total score |
| Feedback | The student receives the per-criterion scores and the reasons for any dimension below 3. Not the assessor's commentary on their ability |
| `referred` | Recorded with a specific reason, so that a resubmission is a revision rather than a restart |

**What an assessor may not do.** Adjust a total to reach a pass or a fail; assess a submission from a different programme against this rubric; or accept an artefact supplied after the submission deadline because the student described it in the viva.

---

## §5 — Exception 3 — The escalation queue

**Trigger.** The Tutor abstains. Abstention is a governance outcome and the system is working correctly when it happens: the corpus does not cover the question, the retrieved evidence is below the floor, the query is out of scope, or the query seeks assessment apparatus, which is excluded from retrieval at index build.

**Why abstention must reach a person.** An abstention is the Tutor's correct refusal to answer from insufficient evidence. If nothing happens next, the student experiences it as a dead end rather than as a governed outcome, and the next thing they do is ask a general-purpose model with no corpus and no governance.

| Element | Standard |
|---|---|
| **State machine** | `open` → `assigned` → `resolved`, with `reopened` available to the student or an administrator |
| **SLA** | 24 business hours for assignment *and* resolution. Overdue rows are flagged, not silently aged |
| **Routing** | Phase 1 is manual claim — first claim wins. There is no auto-routing and this is deliberate: routing by skill is a Phase-2 capability, and pretending to have it would fail quietly |
| **Recording** | The resolution is free text, stored against the escalation and visible to the student who raised it, and to nobody else |
| **Visibility** | A student sees only their own session's escalation. No cross-student or cross-session access |

**What a resolution is for.** Either an answer that the corpus should have contained — in which case the corpus gap is logged as a content finding — or an explanation of why the question is out of scope for the programme. A resolution that answers neither has not resolved the escalation.

**The content feedback loop.** A pattern of escalations on the same topic is a canon defect, not a student defect. It is recorded and routed to the canon owner; this is the only mechanism by which the curriculum learns from its own delivery.

---

## §6 — Exception 4 — Lab and security incidents

**Trigger.** Either a platform incident affecting learners, or a student action that breaches the safe-learning boundary.

### The safe-learning boundary violations

| Violation | Immediate action | Recorded as |
|---|---|---|
| Connecting a course agent to a real customer, student, patient or employee system | Instructed to disconnect immediately; account's external access reviewed | Critical finding C2 if in a capstone context; conduct process otherwise |
| Real personal or confidential data pasted into an unapproved model or tool | Instructed to stop; the affected third party's exposure assessed; retention and deletion of any copies confirmed | Critical finding C1 in a capstone context; conduct process otherwise |
| An external action taken without mocking or approval | Reversed if reversible; escalated to the Platform Steward | Recorded with the action and its reversal |

**The instruction to a student in all three cases is the same and is not negotiable: stop, do not attempt to fix it yourself, and report what you did.** A student who reports a breach immediately is treated differently from one who conceals it, and that difference is stated to them in advance.

### Platform incidents

| Step | Action |
|---|---|
| 1 | Contain — remove affected access, disable the affected path, or roll back to the recorded previous release |
| 2 | Establish scope read-only before changing anything. **A plausible hypothesis is not a cause**; the platform's own incident record shows a database-migration theory that was rejected by read-only verification before it could become a remediation |
| 3 | Fix forward or roll back. The rollback target is recorded at every deployment; an invented image label is not a rollback |
| 4 | Verify in production, not in the report. A release that passed its tests and produced server errors for every user is the standard against which "verified" is measured |
| 5 | Record residual risk and any unverified path explicitly. An incident that closes with no named residual is a record that has stopped describing reality |
| 6 | Notify — the Founder, and any institution whose learners were affected, within the window the institution's own policy sets |

**The Steward's authority is bounded.** The Steward may disable, roll back and rotate credentials without prior approval. The Steward may not change assessment outcomes, publish a rubric, or sign off a certificate.

---

## §7 — Escalation of the protocol itself

Any of the four exceptions may reveal a defect in this document. The route is the same in each case: recorded as a protocol finding against this document's version, with what happened and what would have been different under a corrected procedure. Protocol findings are reviewed at each cohort close.

**Three findings recur and are worth pre-empting:**

| Finding | Typical cause |
|---|---|
| A viva conducted outside the window with no recorded reason | Assessor capacity against the 1:50 viva-window ratio |
| An overdue escalation with no consequence | The SLA is a target with no owner after it lapses |
| An incident closed with an unnamed residual risk | Closure treated as a communications act rather than a record |

---

## §8 — What this protocol deliberately excludes

| Excluded | Why |
|---|---|
| Classroom or cohort delivery | The programme is self-paced; there is no scheduled instruction to facilitate |
| Trainer pipeline, faculty development, faculty multiplier | Recreates the scaling bottleneck the platform exists to remove |
| Institutional per-seat pricing and allocation economics | A commercial matter, and out of remit for an assessment protocol |
| Week-by-week release cadence, architecture clinics, demo rehearsal clinics | Replaced by asynchronous Tutor access and structured peer review |
| Dual marking of every capstone | Retained only as sample moderation (§3, §2) |

**If any of these is required to make a cohort run, that is a finding about the delivery model, not an instruction to reinstate the classroom.** It is raised as a protocol finding under §7.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-30 | Initial authoring. States the scope limit first: exceptions in an otherwise automated, self-paced programme, explicitly not classroom delivery or a trainer pipeline. Four irreducible functions with their roles; two roles with explicit non-ownership; the 1:100 ratio with 1:50 viva windows and the reason the viva window, not teaching load, sets it. Per-exception operating procedures: viva conduct rules including the void-if-unrecorded rule; capstone assessment rules including independence and the prohibition on score adjustment; the escalation queue as a state machine with a 24-business-hour SLA, first-claim routing and a corpus feedback loop; lab and security incidents with the safe-learning violations, a six-step platform incident route built on read-only scoping before change, and the Steward's bounded authority. Protocol-defect route with three recurring findings, and an explicit exclusion list with the rule that a need to reinstate the classroom is a finding about the delivery model. | masterpod (Strategy & Capital) — for Founder ratification |
