---
title: "Academy — Assessment review window and delay notice"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-assessment-review-window-and-delay-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, pmopod]
related: ["[[academy-assessment-and-certification-architecture-v1.2]]", "[[academy-l2-assessment-evidence-rights-and-certificate-review-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-07_Assessment-Faculty-and-Certification/academy-l2-assessment-review-window-and-delay-v1.0.md"
tags: [academy, architecture, level-2, requirements, locked]
---

# Assessment review window and delay notice

> **Founder-approved at stated scope (D-490).** Source-derived architecture only; no implementation, completed tests or release is authorised.

## Source and comparison

[[academy-assessment-and-certification-architecture-v1.2|Approved Level 1 foundation]]; [[academy-l2-assessment-evidence-rights-and-certificate-review-v1.0|existing approved Level 2 boundary]].

Assessment Foundation §8 directs showing an expected human-assessment review window and notifying a learner if it changes; no fixed service deadline is approved. Existing [[academy-l2-payment-status-and-learner-communications-v1.0|communications]] handles authorised review status and delay notices, but the expected-window presentation was not found in the reviewed assessment paths.

| Stage | Logical handling | Boundary |
|---|---|---|
| Establish expectation | SYS-07 relates an applicable human-review expectation to the relevant submitted assessment, programme and actual review capacity under separately approved policy. | No target, clock, deadline or service guarantee is selected here; if no window is established, communicate that honestly and route for human determination. |
| Present | SYS-07 and CMP-26 show the learner the current expected human review window through an authorised account-scoped view; distinguish expectation from a promise or assessment decision. | Identity, entitlement, lawful access and authorised disclosure checks apply. Do not display another learner's assessment or expose private assessor information. |
| Change and notify | When the applicable expectation changes, SYS-07 provides authorised status to SYS-10 to notify the learner; indicate the revised expectation if known and otherwise explain uncertainty. | No fabricated target, outcome, automatic pass, disclosure of sensitive material, or guarantee of delivery. Procedure and communications rules remain open. |
| Copy and review | The learner can request an authorised copy of submitted work and receive the human-reviewed decision through the existing evidence boundary. | Third-party rights, protected keys and private notes remain separately protected; no assessment or notice is performed by this architecture. |

Candidate checks, not executed: known and unavailable window; changed window notice; correct learner/account; no premature outcome; own-copy restriction; communication failure. Duration, channel, capacity, retention and handling of delivery failures remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived clarification for review; open decisions and proposed checks remain. |
| v1.0 | 2026-11-23 | Founder approved this source-derived Level 2 clarification at its stated scope (D-490); open choices and candidate checks remain. |
