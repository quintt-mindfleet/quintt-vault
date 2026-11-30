---
title: "Academy — Platform Expansion Discussion Batch"
version: "0.1"
status: draft
---

# Platform expansion: first connected discussion batch

**Discussion material, not approved detailed build design.** This batch expands the approved [[academy-pre-product-experience-and-quint-oversight-decision-v1.0|pre-product experience]] into linked platform design questions. It addresses the whole approved scope, not a narrowed first-release replacement. Maintain the locked requirements, latest clock amendments, identity, authorisation, content, assessment, privacy and human-decision boundaries. The proposed technical models do not alter them.

## 1. Context and access across every app and module

**Need:** determine the human, active account, role and relationship, organisation, programme, purpose and task before exposing information or actions. Multiple roles do not merge separate B2C/B2B records; switching context must be explicit and re-evaluated. An independently enforced policy must govern humans, personas and service/tool access. Founder-only authority cannot be inferred from Platform Super Admin alone. Attributes and skills can inform checks but cannot by themselves confer authority. Distinguish no permission, missing input and unavailable check; a technical failure is not an allow.

**Design questions:** how is active context presented and switched? Which attributes are authoritative, how current are they and who changes them? How are task-specific approvals and revoked/expired access rechecked at action time? Which events and user notices are necessary without exposing sensitive internal information? Explore sensible designs before proposing schemas or provider choices.

## 2. Conversation-to-work and controlled agent handoffs

**Need:** personas receive human requests and return understandable status and evidence; leads and specialists may coordinate or perform tasks where justified. Separate intent, authorisation, planning, data retrieval, action and outcome confirmation. An agent can prepare a request, not self-authorise; each recipient and tool is checked independently with minimum necessary context. The denial pathway for actual persona access denials remains Nex → Founder under the existing foundation. Avoid treating an unavailable product feature, missing context or technical failure as the same event without a separately agreed classification.

**Design questions:** when is a separate lead or specialist justified versus a deterministic function? Which work can run asynchronously and how does a user see pending, failed or partial results? What information can pass to another persona? How are retries and repeated requests distinguished from distinct denials? No arbitrary agent count, persona handoff or external model is chosen.

## 3. Curriculum, knowledge and learning

**Need:** reviewed/published curriculum content lives in the database; users receive the correct authorised programme/version and progress context. Keep private learner material, assessment evidence and protected corpus distinct. Same-account/version free progress remains, free first-two AG/FDE lessons exclude teaching AI, and later FDE study retains verified AG completion gate. Personas obtain permitted context through independently authorised access, never unrestricted database access. S3 is the direction for suitable cloud files.

**Design questions:** how are versions published, corrected, withdrawn and referenced by progress? What exact content may be indexed for each purpose? Whether pgvector, embedding provider, indexing readiness and approved fallback apply remains open; do not presume any provider can receive all data or a single index authorises access. How should learners continue access if a search index fails, subject to the relevant protected access rules?

## 4. Transactions, evidence and human decisions

**Need:** organisations, seats, invitations, payment, entitlements, expiry, credits and assessment each retain their own authorities and clocks. An order is not proof of access; a practice completion is not a pass; a persona's recommendation is not independent human assessment. Preserve separate eligible FQP deliberate-start rules, invitation edge, individual credit expiry and role pathways. Show confirmed, pending, denied and uncertain outcomes without asking for another payment merely because activation is delayed.

**Design questions:** define operation ownership, trusted evidence, transaction boundaries, duplicate prevention, asynchronous reconciliation and correction. How does the UI represent partial outcomes and user-initiated retries? What minimum information is recorded and accessible to each authorised actor? External payment, communication and file effects cannot be made atomic merely by a local database transaction.

## 5. Founder oversight, safety and operations

**Need:** QUINT is the intended governed technology/Founder-controlled oversight environment, not a human approver. Nex prepares relevant issues; reserved decisions remain with the Founder. Existing scoped pause and Founder-approved restart, privacy, audit, escalation and independently authorised support protections continue. The Founder is also a Super Admin, but another administrator or organisation owner does not automatically receive Founder authority.

**Design questions:** which Academy-specific oversight capabilities must be specified for the complete Academy scope? Which are clearly future broader MindFleet capabilities? What evidence is needed for Founder review without exposing unnecessary learner information? How should unavailable controls, stopped work, recovery and repeated failures appear? These are scope and design questions, not permission to omit required Academy safeguards.

## 6. Dependencies to carry into infrastructure and Tech PMO

Once platform choices are defined, derive resource and service requirements for local Intel/16 GB environment and AWS, data/location, object storage, private access, secrets, observability, resilience, backup/recovery, cost and performance. No infrastructure provider beyond the existing AWS/S3 directions, managed PostgreSQL service, framework, model or package version is decided here. Tech PMO must convert approved designs into one full dependency-aware implementation and verification sequence, include role/ownership, parallel work and cross-repository integration, and remain unapproved until the Founder approves the completed PMO.
