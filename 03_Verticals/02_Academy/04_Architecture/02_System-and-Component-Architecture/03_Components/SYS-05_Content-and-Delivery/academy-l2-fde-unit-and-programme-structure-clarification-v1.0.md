---
title: "Academy — FDE units and programme structure clarification"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-fde-unit-and-programme-structure-clarification-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, pmopod]
related: ["[[academy-programme-and-content-architecture-v1.3]]", "[[academy-l2-ordered-lesson-content-boundaries-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-05_Content-and-Delivery/academy-l2-fde-unit-and-programme-structure-clarification-v1.0.md"
tags: [academy, architecture, level-2, requirements, locked]
---

# FDE units and programme structure clarification

> **Founder-approved at stated scope (D-490).** Source-derived architecture only; no implementation, completed tests or release is authorised.

## Source and comparison

[[academy-programme-and-content-architecture-v1.3|Approved Level 1 foundation]]; [[academy-l2-ordered-lesson-content-boundaries-v1.0|existing approved Level 2 boundary]].

Programme Foundation §3 and Blueprint §3 state that FDE uses units within modules. The approved ordered-lesson boundary says FDE “may” also have units; that wording can be read as making the approved FDE structure optional. This approved clarification preserves the source without changing any programme or file.

| Stage | Logical handling | Boundary |
|---|---|---|
| Relate programme structure | CMP-09 relates the approved programme's capabilities, modules, lessons and dependencies. For FDE preserve units within modules as defined by the approved FDE programme sources. | The shared platform need not impose FDE units on AG or other programmes. Do not infer a common legacy semester structure or invent a unit in a module where programme sources do not define one. |
| Connect learning and evidence | Represent authorised lesson order and programme-defined unit relationships; relate project and formal evidence across lessons or modules where the programme specifies them. | Capability can span lessons; assessment need not be contained in one lesson or unit. No new sequencing gate, table structure, naming or migration follows. |
| Changes and disputes | Resolve a source/version mismatch through authorised programme-content review before changing content or learner presentation. | Existing sources take precedence; proposed change is not itself approval to rename or reorganise files. |

Candidate checks, not executed: approved FDE unit relationship retained; AG not forced into FDE units; cross-module project evidence; ambiguity in source version held for human review. Identifiers, contracts, migration and implementation remain separate decisions.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived clarification for review; open decisions and proposed checks remain. |
| v1.0 | 2026-11-23 | Founder approved this source-derived Level 2 clarification at its stated scope (D-490); open choices and candidate checks remain. |
