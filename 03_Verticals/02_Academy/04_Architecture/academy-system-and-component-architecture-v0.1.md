---
title: "Academy — System and Component Architecture"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related:
  - "[[academy-foundation-closure-and-a11-entry-proposal-v0.1]]"
  - "[[academy-operating-architecture-v1.1]]"
  - "[[academy-persona-foundation-architecture-v1.0]]"
  - "[[academy-authorization-architecture-v1.2]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.4]]"
  - "[[academy-corpus-and-persona-knowledge-boundary-v1.1]]"
  - "[[academy-governance-ethics-privacy-security-requirements-v0.3]]"
  - "[[academy-aws-infrastructure-and-credit-evidence-v0.1]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/academy-system-and-component-architecture-v0.1.md"
tags: [academy, architecture, system, components, a11, draft]
---

# Academy — System and Component Architecture

> **A11 draft for Founder review.** The Founder accepted the foundation gate after the approved status corrections, with individual legacy ADR reconciliation required before finalising conflicting technical choices. This document proposes logical responsibilities and trust boundaries; it does not select products, settle historical ADRs, approve a schema or API, grant permissions, authorise a build or deployment, or establish working security. One logical component is not necessarily one service or database.

## 1. The mental model

Academy is the first bounded proof of MindFleet's governed AI workforce. Humans and separately identified AI personas request work; independent controls determine what each may do for the actual learner, organisation and task. Approved content and records supply the relevant context. AI can perform meaningful teaching and other authorised work; reserved formal decisions remain with independently authorised humans. A linked, minimised trail explains the permission decision and outcome. The vault is an authoring source, not automatically the hosted runtime.

**Conceptual flow:** user or authorised process → identity and context → request and policy decision → approved Academy capability → permitted data, tools or AI model → result and trace → human oversight where required. Each handoff and protected access/action is checked independently. A component diagram describes responsibility, not proof of enforcement.

## 2. Logical component map

| Logical responsibility | What it does | Boundary and unresolved design |
|---|---|---|
| **Experience** | Presents learner, organisation, faculty, support and Founder experiences, written lessons, prepared audio and statuses. | Client claims are not authority; disclose AI and handoffs. Device/accessibility, screens and contracts follow later. |
| **Identity and context** | Establishes human, persona/agent and service identities and the applicable account, organisation, user and task context. | B2C and each B2B organisation use separate accounts/emails; personas are actors, not automatically tenants. Cognito pool arrangement and service identity design are open. Do not pass unrestricted credentials to models. |
| **Authorization and policy** | Evaluates identity, purpose, role, relationship, scope, entitlement and other required conditions before protected reads or actions. | Default deny; independent enforcement at each data, tool and service boundary. Founder-approved charters translate into enforceable rules with human-controlled change. PostgreSQL may provide an important enforcement point, not the only possible control. |
| **Persona workforce and coordination** | Supports Lumi, Orbi, Pris and Nex and controlled, independently authorised delegation. | Model, persona, delegated agent and technical service identity are distinct. Handoffs convey minimum authorised context, never inherited permissions. Wider MindFleet actors and exact hierarchy are future work. |
| **Learner, organisation and programme** | Manages accounts, verified organisations, invitations, assignments, entitlements, seat/credit state and learning progress under approved rules. | No implicit record merging or transfer; sponsor reporting is scoped. Purchase, entitlement, access and qualification are separate. Exact data structures, payment interfaces and recovery rules are later work. |
| **Content and delivery** | Makes approved, versioned structured lessons/scripts and prepared audio available to authorised users; maintains lineage from approved sources. | Vault is not presumed live. First two AG/FDE lessons are free in text/audio without teaching Tutor; paid FDE study beyond preview requires verified full AG completion. No unrestricted ingestion or automatic model training. |
| **Learning and AI assistance** | Coordinates authorised Tutor interactions, approved content retrieval, practice and suitable AI model use. | Models receive minimal permitted context; untrusted material cannot change policy. No production model, retrieval stack, gateway or provider selected. |
| **Assessment and qualification** | Routes disclosed evidence to explicitly assigned Quintuple-approved humans for independent formal decisions and approved certificate processes. | Protect keys, assessor material, evidence and private conversations; AI assistance is advisory and cannot independently certify. AG FQP and experienced-entry FDE FQP remain distinct. |
| **Support, denial review and incident response** | Enables direct human support, routine Orbi assistance, Nex preparation of denied persona requests and authorised incident handling. | Every denied persona request remains blocked and goes to Founder via Nex; retries may group without losing events. Human support exceptions remain distinct. Capacity and denial-versus-outage definitions are open. |
| **Trace, oversight and pause** | Links minimised events, scoped review, human-approved change and pause/recovery responsibilities. | Record actor, relevant purpose, permission and outcome; no automatic full-conversation audit. A Founder-directed pause may cover a capability, persona or all personas; separately authorised operators may pause, Founder approves restart. No operational switch is claimed. |
| **Storage, integration and operations** | Provides governed storage and approved access to files, data, model and external service interfaces, recovery and monitoring. | AWS-first and PostgreSQL-centred direction does not prohibit other justified services. S3 intended for audio/files; fresh local PostgreSQL direction. RDS versus Aurora and other production choices are open. Audit, security, residency and backup must be designed and tested. |

## 3. Trust boundaries and representative flows

1. **FDE preview versus study:** authorised free users can view the first two written/prepared-audio FDE lessons without teaching Tutor. Beyond preview, the platform checks bundle entitlement and verified full AG completion, including applicable formal requirements. A pending certificate does not block verified completion. No external-credential or prior-learning substitute is approved for now. Verification evidence and transition rules remain open.
2. **Lumi teaching:** authenticate the user and establish applicable account and programme; check entitlement, persona purpose and content permission; return only approved needed context; disclose AI; trace the request and outcome. Model output does not independently grant access or alter approved lessons.
3. **Persona handoff:** Orbi, Lumi, Pris or Nex may request another authorised actor's help; the recipient is separately identified and checked for its own purpose, data and action scope. Link minimised events. A denied persona request remains denied and routes to Nex/Founder; approval is request-specific and never waives privacy, consent, organisation boundaries or a fresh execution check.
4. **Formal assessment:** disclose the relevant rules and evidence collection; protect evidence and keys; assign a qualified authorised human who decides independently. AI-assisted input does not independently grant a pass or issue a certificate.
5. **Unavailable check or trace:** block the affected protected access or interaction when a required permission or trace fails; do not invent a bypass. Provide safe status and an available human route. Recheck on recovery; Founder approves restart after a kill-switch pause. Preserve independently available authorised content where technically possible.

These flows are architecture examples, not complete specifications or evidence of running controls. A user's withdrawal stops work based on that request while the established denied-request review and lawful trace remain; urgent support does not grant denied access.

## 4. Existing AWS direction and choices not yet made

The Founder wants to assess existing AWS resources for reuse and use eligible credits where appropriate. The supplied credit report is not a live inventory; see [[academy-aws-infrastructure-and-credit-evidence-v0.1|AWS evidence]]. Candidate options include Cognito for human identity, suitable service identity mechanisms for agents, managed PostgreSQL, S3 and Bedrock accessed through an approved service. A single PostgreSQL foundation is a possible starting design, **not a one-database mandate**. Examine other services or data stores when justified by requirements, risk and cost. No Cognito pool design, RDS/Aurora product, model, API, location configuration or other production choice is approved here.

India learner-data storage and AI processing remain the governing target; the US/EU exception applies only to fictional educational project processing, not automatically to learner records or review conversations. Verify actual model availability, data flow, terms, residency, credit eligibility and cost before use. No AWS resource has been inspected or changed by this architecture.

## 5. Legacy ADRs and next-layer gates

- [[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0|P001]]: individually reconcile gateway/hosting/model requirements and inconsistent status cues with current directions before any conflicting technical decision is finalised.
- [[Academy-Platform-ADR-P002-Vector-Store-v1.0|P002]]: individually reconcile vector-store and corpus rules with current boundaries; preserve data isolation and admission protections.
- [[Academy-Platform-ADR-P003-RAG-Pipeline-v1.0|P003]]: its accepted retrieval/evaluation choices are not silently superseded. Review and seek controlled amendment before finalising any incompatible design.
- [[Academy-Platform-Data-Model-and-RLS-v1.0|Historical data/RLS model]]: reconcile single-tenant first-phase assumptions with account, actor and organisation boundaries before data/schema implementation.

Later A11 iterations should define relationships, authority and failure handling more precisely without prematurely choosing services. Specifications, data models, interface contracts, persona charters, privacy/retention review, cost/region assessment, evidence and implementation follow separately. Founder acceptance of the foundation gate is not approval of this A11 draft or its future technical decisions.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted initial A11 logical system, component and trust-boundary map after Founder-approved foundation closure; technical ADR decisions remain separately controlled. |
