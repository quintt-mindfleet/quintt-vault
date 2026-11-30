---
title: "Academy — Real-case verification and approval"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, pmopod]
related: ["[[academy-programme-and-content-architecture-v1.3]]", "[[academy-l2-content-release-dependency-and-withdrawal-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-05_Content-and-Delivery/academy-l2-real-case-verification-and-approval-v0.1.md"
tags: [academy, architecture, level-2, requirements, draft]
---

# Real-case verification and approval

> **Draft for Founder review.** This is a source-derived proposed Level 2 clarification, not Founder approval, implementation authority, completed testing or release.

## Source and comparison

[[academy-programme-and-content-architecture-v1.3|Approved Level 1 foundation]]; [[academy-l2-content-release-dependency-and-withdrawal-v1.0|existing approved Level 2 boundary]].

Programme Foundation §2 requires verification of facts, measurement, permissions, confidentiality and appropriate anonymisation before public or teaching use of a real case. Existing content-release architecture checks source and rights and authorised human approval, but does not explicitly enumerate the real-case verification sequence and restrictions.

| Stage | Proposed logical handling | Boundary |
|---|---|---|
| Identify case | CMP-09 records the proposed case, intended audience and whether it is fictional, sanitised or presented as real, with relevant source/version lineage. | A fictional or sanitised example is not evidence of actual operating facts; a Founder-provided reported result is not independently established. |
| Verify before use | An authorised human checks actual facts and measurement, permission/rights, confidentiality and appropriate anonymisation for the proposed public or teaching use. Record the scoped outcome and any unresolved item. | Anonymisation does not itself establish permission, factual accuracy or legal basis. Obtain appropriate privacy and legal review where needed. |
| Decide and publish | CMP-09 links the reviewed case to its authorised lesson or other public material; authorised content authority decides within existing approval rules. | If required verification or permission is missing, withhold the affected real-case use until resolved; do not silently replace a case with invented claims. Separate admission, access and release checks remain applicable. |
| Revisit | If a correction, withdrawal, rights or confidentiality concern arises, route to authorised human impact review of dependent scripts, media, assessment and learner materials. | Do not imply automatic release, withdrawal, learner transition or deletion. |

Candidate checks, not executed: unverified measurement; missing permission; confidentiality concern; fictional example falsely presented as real; change impacts a dependent script. Review roles, records, procedures and legal basis remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived clarification for review; open decisions and proposed checks remain. |
