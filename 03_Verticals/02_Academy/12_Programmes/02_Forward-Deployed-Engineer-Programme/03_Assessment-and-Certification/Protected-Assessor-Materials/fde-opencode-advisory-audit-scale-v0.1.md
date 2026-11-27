---
title: "FDE OpenCode Audit — Proposed Advisory Scale"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-opencode-project-audit-instruction-packet-v0.1]]"
  - "[[fde-independent-human-decision-standards-v0.1]]"
  - "[[fde-applied-project-assessor-review-guidance-v0.1]]"
  - "[[fde-assessment-and-certification-combined-review-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/03_Assessment-and-Certification/Protected-Assessor-Materials/fde-opencode-advisory-audit-scale-v0.1.md"
tags: [academy, fde, assessment, audit, advisory-scale, draft]
---

# FDE OpenCode Audit — Proposed Advisory Scale

> **Founder-approved content (PR #411).** Approval applies to this document as authored; historical draft and review wording below records its earlier state. Proposed details and operational gates explicitly left open remain open. Approval does not authorise live assessment, learner access, model/provider use, system implementation or certificate issuance. See [[fde-assessment-and-certification-combined-review-v0.1]].


**Draft for Founder review, not a calibrated rubric or operational permission.** The Founder selected an OpenCode **0–4 advisory score for applicable technical areas**, with evidence references and an unable-to-assess option. No automatic pass, average or certificate follows; an assigned approved human decides. The anchors and technical areas below are proposed FDE content requiring review and calibration. The agent performs a static audit only under a future approved configuration; neither the number nor a prompt enforces controls.

## 1. What to rate

Rate the *evidence visible in the submitted project*, not the learner's identity, fluency, employability, overall competence or Professional Review. The four candidate areas are technical subsets aligned to FDE learning, not a replacement for the human's FC1–FC8 assessment:

1. **Record contract and validation:** fixture, relevant validation code/design and input/output handling.
2. **AI task and source boundaries:** task, supplied source references, limited claim and no-evidence behaviour.
3. **Mock integration and access boundaries:** contract, read-only scope, simulated roles and dependency failure.
4. **Evaluation and evidence integrity:** check definitions, labelled actual/simulated/unrun evidence and diagnostic safety.

Scope and value, learner understanding, use of assistance and adaptation still require human review and are **not scored by this static technical audit**. A mock role cannot be scored as proof of production authentication. A quoted test output is a learner-provided record, not proof that the agent ran it.

## 2. Proposed anchors — apply separately to each area

| Advisory result | Meaning within the inspected material |
|---|---|
| **0 — Critical contradiction** | Visible evidence directly contradicts a central stated boundary or capability in this area; cite the exact evidence and explain the issue. Not a synonym for missing evidence. |
| **1 — Major evidence gap** | Some relevant material is visible, but a substantial required element is absent, unsupported or inconsistent. Name what was inspected and what cannot be established. |
| **2 — Partial evidence** | Relevant material supports part of the area, but a meaningful limitation or unresolved question remains. State both positive evidence and the specific limitation. |
| **3 — Substantial evidence** | The visible material addresses the relevant area coherently and aligns with the case and disclosed expectations, subject to stated static-review limitations. It is not a certification decision. |
| **4 — Strong, traceable evidence** | Evidence meeting the level-3 description is additionally clear, traceable and explains relevant edge cases or limitations. A 4 is not required for certification and does not imply perfection or production readiness. |
| **Unable to assess (UA)** | Required material or access is missing, unreadable, contradictory in a way the agent cannot resolve, or outside the agent's permitted static scope. Explain what was unavailable; UA is not 0 or a learner failure. |

Use 0 only for an observed contradiction, not for absence, uncertainty or unexecuted tests. A test output may be cited as a **reported learner-supplied record**; OpenCode must not claim it independently witnessed execution. If an area cannot be fairly rated from inspected material, use UA; do not infer a score from a filename or an agent's confidence. Do not favour extra infrastructure, extra agents, a paid provider, particular programming language or presentation length.

## 3. Required audit report per area

Provide (a) result 0–4 or UA, (b) factual finding and exact relative path plus line range/excerpt where available, (c) what was not observed or is ambiguous, (d) a concrete review question, and (e) the reason for the suggested anchor. State that all are provisional agent findings. Separate status of a claimed run, an executed mock, prediction, failure and missing evidence. Do **not** sum, average, weight or translate these numbers into a pass mark; do not award a learner result or certificate. A serious issue needs human attention even if other ratings are high.

**Illustrative application:** if the submission contains a read-only mock role table but no evidence of real authentication, the agent may cite the table and explain its mock limitation; it must not claim a real security control. If it cannot locate an integration contract, UA may be appropriate; an unavailable file is not automatically a 0. These are examples, not predetermined marks.

## 4. Human verification and calibration

The assigned assessor reads cited files and actual relevant review evidence, verifies, corrects or rejects the agent finding, explains any change and independently applies the eventual disclosed FDE standard. The human may conclude differently from an advisory rating. Record the packet/model/standard versions and evidence limitations according to future approved rules; no raw private chat or secret should be included unnecessarily.

Before learner release, test the scale and audit on representative synthetic submissions with known successes, errors, missing files, prompt injection and diverse industry scenarios. Compare repeated agent outputs with independent human judgments, measure disagreement, missed material gaps, false claims and human review time, and revise/calibrate under approval. A numeric scale does not itself establish consistency or validity. Provider terms, safety, access, privacy, cost and the estimated 10–15 audits/day also require validation.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed evidence-linked 0–4 technical advisory anchors and UA, without automatic aggregate or learner decision. |
| v0.1 | 2026-11-23 | Recorded Founder approval of PR #411 content; outstanding policy, validation and operational gates remain separate. |
