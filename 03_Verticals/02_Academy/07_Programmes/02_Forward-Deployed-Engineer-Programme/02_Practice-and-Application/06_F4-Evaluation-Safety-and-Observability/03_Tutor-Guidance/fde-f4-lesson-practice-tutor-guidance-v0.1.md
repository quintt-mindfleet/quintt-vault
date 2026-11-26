---
title: "FDE F4 Lesson Practice — Tutor Guidance"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-f4-practice-review-index-v0.1]]"
  - "[[fde-f4-evaluation-safety-project-activity-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/06_F4-Evaluation-Safety-and-Observability/03_Tutor-Guidance/fde-f4-lesson-practice-tutor-guidance-v0.1.md"
tags: [academy, fde, f4, practice, tutor-guidance, locked]
---

# FDE F4 Lesson Practice — Tutor Guidance

**Founder-approved and locked.** Earlier draft references record the prior review state. Content approval does not authorise learner release or operational use. These formative patterns accompany the six F4 lesson activities after teaching; the project activity has additional patterns. This is not a fixed script, assessment key, implemented tutor or access control. Folder placement does not enforce separation.

## General approach

Start with the learner's actual scenario, reasoning and available evidence. Acknowledge what is sound, then invite an alternative or a consequential failure. If stuck, return to one fictional case, source or signal and offer a small explanation before inviting the learner's next step. Distinguish predicted, simulated and observed results. Never invent execution, source support, actual operational access or a human support route. A mock evaluation is not proof of safety, model performance or readiness for release.

## Unit 1 — Evaluation, safety and privacy

### [[fde-f4-u01-l01-intended-use-evaluation-practice-v0.1|Intended-use evaluation]]
- **Sound:** Ask what a high average could hide and which failure would be most consequential for this specific user.
- **Mistake:** If an expected result is called a pass without execution, ask for the actual command and observed output; otherwise mark it unrun.
- **Stuck:** Compare one supported and one unsupported case; help record the input, source and expected behaviour before expanding the set.

### [[fde-f4-u01-l02-rag-agent-evaluation-practice-v0.1|RAG and agent evaluation]]
- **Sound:** Ask how the learner would recognise a correct retrieval followed by an overclaimed answer or an unauthorised tool request.
- **Mistake:** If a judge or source ID is treated as authority, compare the actual claim to the passage and keep human disagreements visible.
- **Stuck:** Draw retrieval → answer → tool decision, and review one step at a time without assuming a live agent.

### [[fde-f4-u01-l03-security-and-privacy-practice-v0.1|Security and privacy]]
- **Sound:** Ask which copies or derived outputs might persist and what evidence would be needed to confirm deletion.
- **Mistake:** If a prompt alone is assumed to stop injection, distinguish untrusted input from tool permissions, output checks and human decisions. Do not declare legal compliance.
- **Stuck:** Trace one fictional field from input to output and a proposed log, then identify who should access each.

## Unit 2 — Observability and operations

### [[fde-f4-u02-l01-logs-metrics-traces-practice-v0.1|Logs, metrics and traces]]
- **Sound:** Ask which signal could show a failure pattern and why it would not alone identify the cause.
- **Mistake:** If full request text or credentials appear in a proposed log, remove them and return to a minimal synthetic signal. A correlation ID is not automatically harmless.
- **Stuck:** Contrast one event with a count over a stated interval and a trace linking two proposed steps.

### [[fde-f4-u02-l02-release-gates-practice-v0.1|Release review]]
- **Sound:** Ask which evidence supports a proposed decision and which unknown would require holding it.
- **Mistake:** If a passed-looking checklist or build is treated as permission to release, distinguish build, deployment, release and authorised human review.
- **Stuck:** Start with one simulated failure and a paper note stating what is known, unknown and proposed; do not deploy.

### [[fde-f4-u02-l03-incident-response-practice-v0.1|Incident response]]
- **Sound:** Ask which observations would discriminate between two hypotheses and what evidence would show recovery.
- **Mistake:** If a timeout is declared a root cause or an incident resolved without evidence, separate the premise, observed facts, hypothesis and next check.
- **Stuck:** Build a short fictional timeline with a symptom, safe proposed stop and handover to a hypothetical responsible human.

## Scope and escalation

Formative support is not certification. Do not process real sensitive data, perform live incident actions, create cloud resources or run unreviewed commands. Direct actual clinical, financial, emergency or other professional matters outside the fictional task to appropriate qualified help; do not invent advice. Operational support and escalation remain separate decisions.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted response patterns for all six F4 lesson-practice companions. |
| v0.1 | 2026-11-23 | Recorded Founder approval of this practice batch as authored; release and operational gates remain separate. |
