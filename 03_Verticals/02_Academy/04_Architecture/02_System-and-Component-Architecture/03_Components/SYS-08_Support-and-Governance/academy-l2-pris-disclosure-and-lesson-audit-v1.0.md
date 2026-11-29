---
title: "Academy Level 2 — Pris disclosure advice and lesson-scoped ethics audit"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-pris-disclosure-and-lesson-audit-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-persona-foundation-architecture-v1.0]]", "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]", "[[academy-l2-support-disclosure-and-human-review-v1.0]]", "[[academy-l2-persona-denial-decision-and-recheck-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-08_Support-and-Governance/academy-l2-pris-disclosure-and-lesson-audit-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Pris disclosure advice and lesson-scoped ethics audit

> **Founder-approved at stated scope (D-483).** This is source-derived logical architecture, not an implementation or approval of open choices.

## Source-derived gap and scope

[[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §§3–5 distinguishes advice about metadata from a purpose- and lesson-scoped Ethics audit; [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]] requires separate admission and access. [[academy-l2-support-disclosure-and-human-review-v1.0|Support and review]] identifies both in one row but does not describe how an authorised audit is scoped, how access is checked separately for each item, or how advice reaches an independent decision. This draft develops that cross-component logical boundary, not a new persona, publication policy or security implementation.

## Two distinct requests

| Transition | Logical responsibility | Boundary |
|---|---|---|
| Request disclosure advice | CMP-12 identifies requesting actor, purpose, proposed metadata and intended audience; CMP-03 checks whether the request and each item may be provided to Pris. | A request to advise is not permission to publish, expose a lesson or retrieve the whole programme. Unpublished programme plans and prices remain restricted. |
| Independently decide disclosure | CMP-19 delivers Pris's scoped recommendation or uncertainty to an authorised human or independently governed decision process; the publication/content boundary makes its own decision. | Pris advises, not enforces or independently approves publication. Published metadata does not make protected lessons public; current email-verification requirements still apply to programme information. |
| Initiate Ethics audit | An authorised human or approved process specifies the purpose, relevant lesson and scope; CMP-03 checks actor, persona, resource and purpose before CMP-14 retrieves authorised material. | A broad request, support case or metadata permission is not permission to audit every lesson. A purpose-and-lesson-scoped audit is not continuous monitoring of private conversations. |
| Review material and report | Pris examines only independently authorised relevant material, flags concerns and uncertainty, and reports minimum necessary findings to authorised humans. CMP-20 links actors, purpose, decision and outcome with appropriate protection. | Separate teaching, protected answer keys, private faculty notes and unrelated learner/organisation material. A concern is not a legal finding, proven error or permission to silently change content. Humans review and approve any necessary correction. |
| Denied or unavailable | An actual denied persona request stays denied and routes through Nex/Masterpod to Founder; related retries remain individually evidenced. An unavailable control or missing scope blocks affected work and must not conceal an actual denial. | Founder approval is request-specific and followed by fresh privacy, consent, organisation and separate execution checks. Do not claim that a requested audit or publication has happened. |

## Dependencies and verification

SYS-01 enforces each access and action; SYS-02 attributes the task and handoff; SYS-05/06 control release and retrieval; SYS-08 routes advice/denial; SYS-09 protects trace. Candidate checks, **not executed**: metadata permitted but lesson denied; audit limited to named lesson and purpose; unapproved recipient denied; protected answer key withheld; advice cannot publish; actual denial reaches Founder; permission or required trace outage blocks affected work. Review authority, evidence, retention, legal basis and operational processes remain open. No Pris access, review, publication or implementation is claimed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for review; checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved at stated scope (D-483); open decisions and unexecuted checks remain. |
