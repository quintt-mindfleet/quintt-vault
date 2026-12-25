---
title: "FDE Professional Review and Human Decision — Combined Review Index"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior locked v0.1 revision deleted after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-assessment-and-certification-blueprint]]"
  - "[[fde-applied-project-review-index]]"
  - "[[fde-professional-review-learner-brief]]"
  - "[[fde-professional-review-ai-conversation-guide]]"
  - "[[fde-independent-human-decision-standards]]"
  - "[[fde-assessment-feedback-and-reassessment]]"
  - "[[fde-human-assessor-decision-record]]"
  - "[[fde-opencode-project-audit-instruction-packet]]"
  - "[[fde-opencode-advisory-audit-scale]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/03_Assessment-and-Certification/fde-professional-review-and-decision-index.md"
tags: [academy, fde, assessment, professional-review, human-decision, review-index, draft]
---

# FDE Professional Review and Human Decision — Combined Review Index

> **D-526 current standard:** [[fde-independent-human-decision-standards|Initial FDE written formal standard]] and [[fde-professional-review-learner-brief|updated learner brief]] supersede the linked earlier versions for the approved standard. The decision principle and FC1–FC8 indicators are approved; other proposed rules, calibration, privacy, operational and release gates remain open. Earlier wording below calling that specific standard unapproved is historical.

> **Founder-approved content (PR #411).** Approval applies to this document as authored; historical draft and review wording below records its earlier state. Proposed details and operational gates explicitly left open remain open. Approval does not authorise live assessment, learner access, model/provider use, system implementation or certificate issuance. See [[fde-assessment-and-certification-combined-review]].


**Draft for Founder review.** This package develops the two requested parts while the [[fde-applied-project-review-index|Applied Project submission package]] and [[fde-assessment-and-certification-blueprint|assessment blueprint]] remain under review. It does not imply approval of those documents or of the contents below. No formal learner assessment, uploads, code execution, external processing, product implementation or certificate issuance is authorised.

## 1. Professional Review

- [[fde-professional-review-learner-brief|Learner brief]] — proposed disclosure, what the learner will explain, permitted-assistance question, recording, interruption and human-review boundaries.
- [[fde-professional-review-ai-conversation-guide|AI conversation guide]] — neutral question areas, follow-ups, scenario-sensitive changed-fact examples and failure/fallback guidance.

The Founder selected an asynchronous, recorded AI-conducted initial conversation, followed by independent human assessment. No live application demonstration is required initially. The review is distinct from ordinary private tutor support. The content does not assume the AI can see the learner's ZIP or that an interface, recording or access control already exists.

## 2. Independent human decision

- [[fde-independent-human-decision-standards|Initial FDE standard and decision]] — approved §1 and FC1–FC8 evidence indicators, illustrative gaps and both-component non-numeric decision model; other proposed outcomes and certificate boundaries remain governed separately. No AG standard is imported.
- [[fde-assessment-feedback-and-reassessment|Feedback, challenge and reassessment]] — proposed learner-facing explanation and fair next steps.
- [[fde-human-assessor-decision-record|Human assessor decision record]] — internal evidence-and-reasoning template; not an operational form.
- [[fde-opencode-project-audit-instruction-packet|OpenCode audit instruction packet]] — internal draft for a future faculty tutor to provide to the assessor; static review, evidence-linked findings and human verification. The Founder selected evidence-linked 0–4 technical ratings and unable-to-assess as advisory; the proposed anchors require calibration and the human decides.

Learner-facing and internal materials are grouped in `Professional-Review/`, `Independent-Human-Decision/` and `Protected-Assessor-Materials/`. **Folder names do not enforce access.** Appropriate human, AI and sponsor permissions require separate design.

## 3. Decisions for review

1. **Actual execution evidence:** The Founder selected a reviewable record of at least one relevant actual application run or test for certification, without a live demonstration. The safe accessible method, verification and accommodations need approval.
2. **Standard and outcomes:** Consider the proposed non-numeric, both-component FC1–FC8 model and material-gap examples. Confirm or change its indicators, decision rule and feedback approach before disclosure.
3. **Score:** The Founder selected 0–4 technical advisory ratings with cited evidence and unable-to-assess. Review and calibrate [[fde-opencode-advisory-audit-scale|the proposed anchors]]; do not average them or automate the human decision.
4. **Review assistance and access:** Decide what learners may consult or use during the formal conversation, accommodation, whether/how any submitted ZIP content reaches the AI reviewer and handling of interruptions. AG's rules are a reference, not automatically FDE rules.
5. **Cases and fairness:** Approve assessment use, changed-fact mappings, workload, accessibility and equivalence across industry scenarios. Different cases and reasonable alternative designs must be judged on common capabilities, not assumed identical.
6. **ZIP, OpenCode and model processing:** ZIP submission and locally installed VS Code/OpenCode are the later Founder direction; the draft blueprint has been reconciled to this direction. The Founder considers US/EU-hosted model processing acceptable in principle for fictional project work, not as a blanket change to Academy learner-record storage or Professional Review processing. Approve the actual provider/configuration, ZIP safety, data handling, tool permissions, review report and retention before use.
7. **Capacity and operations:** The estimate of 10–15 audits/day is untested. Validate model cost/usage, accuracy and human verification time; define assessor qualification/assignment, conflicts, feedback, challenge, certificate verification, B2B departure and human support separately.

The locked shared [[academy-assessment-and-certification-architecture]] describes a structured discussion and review by an authorised assessor; AG has already flagged reconciliation with an AI-conducted initial conversation and independent human review. FDE requires the same separately authorised reconciliation before operational use. No architecture, system, database, cloud or external-service changes are authorised by these drafts.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Indexed the draft FDE Professional Review, audit support, independent human decision and learner feedback package for Founder review. |
| v0.1 | 2026-11-23 | Updated the draft for the Founder’s actual-run evidence and 0–4 advisory audit decisions; content and release approval remain separate. |
| v0.1 | 2026-11-23 | Recorded Founder approval of PR #411 content; outstanding policy, validation and operational gates remain separate. |
| v1.0 | 2026-11-23 | D-526 updated current standard and learner-brief navigation; operational and other policy gates remain open. |


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. The prior file was deleted after comparison; no duplicate or archive copy remains in the Vault. This filename cleanup does not change the recorded standard or approval scope.
