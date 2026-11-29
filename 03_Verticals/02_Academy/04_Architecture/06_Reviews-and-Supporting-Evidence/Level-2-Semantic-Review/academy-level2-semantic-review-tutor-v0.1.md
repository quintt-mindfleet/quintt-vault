---
title: "Academy — Level 2 substantive review: tutor"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-tutor-architecture-v1.2]]", "[[academy-system-and-component-architecture-v1.1]]", "[[academy-level2-semantic-review-batch-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-semantic-review-tutor-v0.1.md"
tags: [academy, architecture, level-2, review, draft]
---

# Tutor — Level 2 responsibility review

**Source:** [[academy-tutor-architecture-v1.2]]. The existing approved [[academy-system-and-component-architecture-v1.1|integrated architecture §6]] supplies logical system/component ownership. Linked detailed specification IDs are existing supporting evidence only; no Level 3 authoring, implementation or approval is implied. Each row describes a specific checked source concern; the matrix is selected grouped coverage, **not an exhaustive clause-by-clause proof**.

| Foundation section | Foundation concern | Existing Level 2 responsibility | Existing approved requirement evidence | Finding and open boundary |
|---|---|---|---|---|
| §3–6 | Tutor supports seven behaviour families and 16 styles as relevant, under approved content and programme rules. | SYS-06 CMP-13; SYS-05 CMP-26 | [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-04]], [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-15]] | Tutor interaction and experience ownership exist; candidate evaluations are not executed or proof of quality. |
| §7 | Use approved teaching and permitted general knowledge, distinguish learner facts and inference, surface uncertainty. | SYS-06 CMP-13/14; SYS-08 CMP-18 | [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-02]], [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-03]], [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-05]] | Tutor/retrieval/support responsibilities exist; model suitability and escalation thresholds need further review. |
| §8 | Private tutoring, milestone review and formal assessment remain separate and independently authorised. | SYS-06 CMP-13; SYS-07 CMP-15/16 | [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-09]], [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-19]], [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-20]] | Separate teaching and human assessment responsibilities exist; no automated formal decision. |
| §9 | Learning memory is optional, relevant, correctable/removable and not a full profile or automatic chat sharing. | SYS-06 CMP-13; SYS-09 CMP-20 | [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-06]], [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-07]], [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-22]] | Current approved detailed rules constrain broad historical profile language; progress, audit and assessment remain separate. |
| §10 | Learner can control optional prompts, without suppressing essential notices or required milestone sessions. | SYS-06 CMP-13; SYS-10 CMP-23; SYS-05 CMP-26 | [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-08]], [[academy-payments-communications-detailed-specification-v1.1|PC-10]] | Tutor, notice and experience responsibilities exist; category-specific delivery and consent rules require further review. |
| §11–12 | Evaluate teaching, privacy and safety using appropriate candidate tests and human review. | SYS-06 CMP-13/14; SYS-09 CMP-20/21 | [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-12]], [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-15]], [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-13]] | Provider, exact evaluation scope and human review are open; no tests or release gate have passed. |

**Disposition:** the cited responsibilities cover the stated logical topics at their existing scope; this does not establish that every action, section or failure path is assigned, or prove an additional Level 2 file is needed. Do not change locked programme or Tutor scripts. Any confirmed material conflict requires a separate controlled decision.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Added substantive source-linked Level 2 responsibility and existing-requirement checks; no source amendment or test. |
