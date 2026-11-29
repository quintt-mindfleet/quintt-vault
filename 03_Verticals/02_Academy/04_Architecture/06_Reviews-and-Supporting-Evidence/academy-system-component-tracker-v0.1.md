---
title: "Academy — System and Component Architecture Tracker"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[academy-system-and-component-architecture-v1.1]]"
  - "[[academy-operating-architecture-v1.1]]"
  - "[[academy-persona-foundation-architecture-v1.0]]"
  - "[[academy-authoring-tracker-v0.1]]"
  - "[[academy-development-tracker-v0.1]]"
  - "[[academy-executive-pmo-dashboard-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/academy-system-component-tracker-v0.1.md"
tags: [academy, architecture, systems, components, tracker, draft]
---

# Academy — System and Component Architecture Tracker

> **Founder-approved starting system list.** The Founder approved the eleven logical system groups as the working list; they may be merged, split or supplemented through review. Components and individual Academy personas are tracked separately, with future MindFleet in a separate section. The Founder has now approved initial system-level designs and specifications for these groups; this is not approval of distinct deployments, database selections, permissions, build instructions or proof that any service exists. [[academy-system-and-component-architecture-v1.1|A11 initial logical map]] is approved with conditions; detailed coverage and reconciliation remain open. Development is separately gated.

## Reading this tracker

A **system** groups a purpose; a **component** is a logical responsibility within it. A system or component may be combined, divided or implemented using one or multiple services after architecture and cost/security decisions. IDs remain stable when names change; retire rather than reuse IDs, record splits/merges and update the denominator before reporting progress. The first-release column means **candidate requirement for assessment against approved scope**, not an implemented or separately approved service. Status here concerns each system’s architecture authoring only: **Not separately drafted → Design draft → Founder review → Approved**; **Blocked** includes a reason and dependency. All eleven initial system-specific architectures are Founder-approved; detailed design and source validation remain. See [[academy-system-specification-batch-index-v0.1|batch index]] for individual specifications and outstanding questions.

## 1. Founder-approved starting system register

| ID | System / purpose | Scope to assess | System-design status | Key dependencies / evidence |
|---|---|---|---|---|
| SYS-01 | Identity and access | First release | [[academy-sys-01-identity-access-architecture-v1.0|Approved initial design]] | [[academy-authorization-architecture-v1.2|Authorization]]; separate human/agent identity, current context and point-of-use checks. |
| SYS-02 | Persona workforce | First release | [[academy-sys-02-persona-workforce-architecture-v1.0|Approved initial design]] | [[academy-persona-foundation-architecture-v1.0|Persona Foundation]]; distinct charters, independently authorised handoffs. |
| SYS-03 | Learner and organisation management | First release | [[academy-sys-03-learner-organisation-architecture-v1.0|Approved initial design]] | [[academy-product-scope-and-first-release-boundary-v0.4|Product Scope]] §§3, 5; separate accounts, organisation verification and assignments. |
| SYS-04 | Programme and entitlement management | First release | [[academy-sys-04-programme-entitlements-architecture-v1.0|Approved initial design]] | Scope §§4–5; AG/FDE gate, seats, programme-specific credits and validity. |
| SYS-05 | Content and learning delivery | First release | [[academy-sys-05-content-delivery-architecture-v1.0|Approved initial design]] | [[academy-programme-and-content-architecture-v1.3|Programme and Content]]; approved text, scripts, prepared audio and source lineage. |
| SYS-06 | AI teaching and knowledge | First release | [[academy-sys-06-ai-teaching-knowledge-architecture-v1.0|Approved initial design]] | [[academy-tutor-architecture-v1.2|Tutor]] and [[academy-corpus-and-persona-knowledge-boundary-v1.1|Corpus Boundary]]; protected data and content admission. |
| SYS-07 | Assessment, faculty and certification | First release | [[academy-sys-07-assessment-faculty-architecture-v1.0|Approved initial design]] | [[academy-assessment-and-certification-architecture-v1.2|Assessment Architecture]]; independent human decisions and assignment. |
| SYS-08 | Support and governance review | First release | [[academy-sys-08-support-governance-architecture-v1.0|Approved initial design]] | Scope §9.1; human support, denied-persona review and independent permissions. |
| SYS-09 | Trace, safety and oversight | First release | [[academy-sys-09-trace-safety-architecture-v1.0|Approved initial design]] | [[academy-governance-ethics-privacy-security-requirements-v0.3|Governance]]; minimised traces, human pause/restart and incidents. |
| SYS-10 | Payments and communications | First release | [[academy-sys-10-payments-communications-architecture-v1.0|Approved initial design]] | Scope §§3–5; trusted payment confirmation, approved communication and privacy. |
| SYS-11 | Infrastructure and operations | First release | [[academy-sys-11-infrastructure-operations-architecture-v1.0|Approved initial design]] | [[academy-aws-infrastructure-and-credit-evidence-v0.1|AWS evidence]]; existing-resource assessment, geography, recovery and legacy ADR review. |

## 2. Component register

All component rows below are **inventory candidates**, each mapped to an approved initial system architecture; scope and ownership remain to be assessed during A11. Their inclusion does not grant access or establish a complete implementation design. Each row's source is the linked system's approved foundations and the initial approved A11 map; detailed component scope and dependencies still require validation. Components may span boundaries but each listed purpose has one primary owner for tracking, not automatic authority.

| ID | Parent | Logical component(s) / boundary | Key relationship |
|---|---|---|---|
| CMP-01 | SYS-01 | Human sign-in and account identity | SYS-03 accounts; no Cognito configuration selected. |
| CMP-02 | SYS-01 | Persona/agent and service identity and task context | SYS-02; identity is distinct from model, user and tenant. |
| CMP-03 | SYS-01 | Policy decisions and trusted enforcement | Applies independently to each system, handoff and tool. |
| CMP-04 | SYS-03 | Learner and organisation accounts and verification | B2C and each B2B account separated; SYS-01. |
| CMP-05 | SYS-03 | Invitations, cohorts and assignments | SYS-04 entitlements; faculty and assessors assigned separately. |
| CMP-06 | SYS-04 | Programme enrolment, activation and validity | SYS-03; distinct programme clocks and approved FDE gate. |
| CMP-07 | SYS-04 | Seats, entitlements and programme-specific credits | SYS-10 payment status; valuation/implementation open. |
| CMP-08 | SYS-04 | AG completion verification and FDE-study eligibility | Free FDE preview before completion; verified full AG completion beyond preview. Verification process open. |
| CMP-09 | SYS-05 | Approved content and version lineage | Vault authoring separate from production structured records. |
| CMP-10 | SYS-05 | Written lessons, audio assets and progress | SYS-11 files; no audio production implied. |
| CMP-11 | SYS-02 | Persona charter, status and human-review relationships | Human-controlled change; four initial individual charters approved, actual permissions separate. |
| CMP-12 | SYS-02 | Task coordination, handoff and tool request | Independent recipient checks; no inherited authority. |
| CMP-13 | SYS-06 | Tutor interaction and permitted learner context | Lumi; entitlements, privacy and optional revisable memory. |
| CMP-14 | SYS-06 | Authorised content retrieval and grounding | Legacy P001–P003 individually reviewed before conflicting decisions. |
| CMP-15 | SYS-07 | Formal assessment evidence and assessor assignment | Protected keys; independent human decisions. |
| CMP-16 | SYS-07 | Faculty/FQP qualification and assignment | AG FQP gate and FDE FQP experienced-entry remain distinct. |
| CMP-17 | SYS-07 | Certificates and learner challenge | Independently retainable B2B certificates; operational design open. |
| CMP-18 | SYS-08 | Human support and Orbi support requests | Free-support limit open; direct human route preserved. |
| CMP-19 | SYS-08 | Pris advisory review and Nex denial review | Founder decides every denied persona request; Pris is advisory. |
| CMP-20 | SYS-09 | Minimised linked event and scoped review | Trace participants, purpose, decision, outcome; no default full chats. |
| CMP-21 | SYS-09 | Pause/restart and incident response | Founder approves restart; no operational switch assumed. |
| CMP-22 | SYS-10 | Payment confirmation and dispute handling | Razorpay direction; commercial terms and integration open. |
| CMP-23 | SYS-10 | Notices and messaging | Active-email rules and privacy; actual service unselected. |
| CMP-24 | SYS-11 | Structured data, files and approved model interfaces | PostgreSQL-centred and AWS-first; other stores possible; S3 intended for files. |
| CMP-25 | SYS-11 | Monitoring, security, backup and recovery | India data handling, evidence and recovery need design and separate approvals. |
| CMP-26 | SYS-05 | Learner, organisation, faculty and Founder experiences | Logical experience responsibility; screens and delivery topology remain open. |

## 3. Academy persona entries

These are workforce identities to be designed, not separate system deployments. A shared service or model does not remove individual identity or authority.

| ID | Persona / role | Related components | Charter status |
|---|---|---|---|
| PER-01 | Lumitor / Lumi — Tutor | SYS-02, SYS-06 | [[academy-lumi-persona-charter-v1.0|Approved initial charter]]; tools and enforcement remain open. |
| PER-02 | Orbitor / Orbi — Support | SYS-02, SYS-08 | [[academy-orbi-persona-charter-v1.0|Approved initial charter]]; tools and enforcement remain open. |
| PER-03 | Prismor / Pris — Ethics advisory | SYS-02, SYS-08 | [[academy-pris-persona-charter-v1.0|Approved initial charter]]; tools and enforcement remain open. |
| PER-04 | Nexor / Nex — Masterpod coordination and denial review | SYS-02, SYS-08 | [[academy-nex-persona-charter-v1.0|Approved initial charter]]; tools and enforcement remain open. |

## 4. Dependencies and future scope

- **Architecture first:** individually reconcile [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0|P001]], [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002]], [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0|P003]] and the [[Academy-Platform-Data-Model-and-RLS-v1.0|historical data/RLS model]] before finalising conflicting technical choices.
- **Future MindFleet:** shared identity, handoffs, policies and traces may support other verticals and the Founder's larger workforce vision; no extra actor, cross-vertical access, delivery date or first-release commitment is approved by this tracker. Review the 13 legacy persona directories before related design; future relationships and counts are not a delivery plan.
- **Next review:** verify component completeness against each approved architecture and learner/faculty journey, identify omissions and merge/split needs, then define system design batches. No development epic, service, estimate, owner or release claim follows automatically.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Prepared Founder-directed initial system, component and persona inventory, with architecture-only status and future-scope boundary. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the eleven starting system groups; component details and individual system designs remain under review. |
| v0.1 | 2026-11-23 | Registered draft architectures and specifications for all eleven systems and mapped all 26 component IDs; no individual design is approved. |
| v0.1 | 2026-11-23 | Recorded Founder approval of all eleven initial system architectures and specifications; detailed component design remains open. |
| v0.1 | 2026-11-23 | Added four individual Academy persona charter drafts; no persona or tool access is granted. |
| v0.1 | 2026-11-23 | Recorded Founder approval of four initial persona charters; tool permissions and release remain separate. |
| v0.1 | 2026-11-23 | Recorded initial A11 and PMO organisation approval (D-425); detailed source trace, reconciliation and readiness remain open. |
| v0.1 | 2026-11-23 | Recorded D-437: twelve approved corrections applied to three current controlled versions; checks remain unexecuted. |
