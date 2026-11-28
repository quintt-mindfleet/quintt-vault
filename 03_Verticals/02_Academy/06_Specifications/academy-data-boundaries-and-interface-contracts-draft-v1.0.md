---
title: "Academy — Data Boundaries and Interface Contracts Draft"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-data-boundaries-and-interface-contracts-draft-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-persona-foundation-architecture-v1.0]]", "[[Academy-Platform-Data-Model-and-RLS-v1.0]]", "[[academy-architecture-reconciliation-register-v0.1]]", "[[academy-system-component-tracker-v0.1]]", "[[academy-pmo-master-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-data-boundaries-and-interface-contracts-draft-v1.0.md"
tags: [academy, data, contracts, authorization, traceability, locked]
---

# Academy — Data Boundaries and Interface Contracts Draft

> **Founder-approved conceptual boundary document, not an approved schema, API, RLS policy, migration or build instruction.** This is an approved conceptual cross-system foundation for later D01–D02/C01 authoring. It identifies records and contract obligations from current sources; it does not prescribe table layouts, endpoints, physical services, retention periods or providers. [[academy-authorization-architecture-v1.2|Authorization]] and other locked foundations govern; [[Academy-Platform-Data-Model-and-RLS-v1.0|legacy data/RLS model]] is accepted/locked historical authority requiring individual reconciliation, not automatically superseded. No database or external system was accessed.

## 1. Conceptual records and accountability

The “responsible system” owns the *logical meaning* and change process, not an exclusive database or blanket access. Relationships below are design candidates subject to source, privacy and technical review.

| Record family / responsibility | Minimum relationships / distinct facts | Required boundary and open detail |
|---|---|---|
| Account and address — SYS-01/03 | Account ↔ person, account type and organisation context; associated addresses, one active; verification and approval state. | Separate B2C and each B2B account and email, one email per account, max two associated. Pending-address reservation, secure session, recovery and exact clocks remain open. [[academy-identity-account-access-detailed-specification-v1.1|Identity detail]]. |
| Organisation and authority — SYS-03 | Organisation verification, owner, delegated roles, cohort/assignment and current lifecycle. | Verification and role/relationship do not confer blanket learner-data access. Evidence, owner replacement and time limits remain open. |
| Invitation, seat and entitlement — SYS-03/04 | Invitation → reservation → learner seat; seat → one or more programme entitlements; per-programme activation/expiry; programme-specific credit. | Enforce correct organisation and current authority, reserve/release without duplicate effects; formal removal and suspension are distinct. Monetary valuation, weights and transactional handling remain open. |
| Programme/content — SYS-05 | Programme/version → lesson and activity; approved English lesson → approved script → audio revision and approved asset reference; dependencies and publication state. | Vault is not runtime. Preserve source lineage and versions; titles do not grant lesson access; audio version differs from script version. |
| Learning context/progress — SYS-05/06 | Account + programme version + authorised progress; optional revisable preferences separate from progress and conversation/evidence. | No automatic B2C/B2B transfer; learner controls optional memory; do not make sensitive circumstances lasting memory by default. Save semantics and lawful retention open. |
| Assessment/qualification/certificate — SYS-07 | Submission + standard/version + assigned authorised human + decision/reasons; FQP eligibility/qualification distinct from assignment; certificate and verification facts separate. | Protect keys, evidence and private notes; no AI formal pass. Independently retainable B2B certificates require an individually designed delivery route. |
| Persona/task/tool — SYS-02 and consuming systems | Distinct persona/agent, requester, human reviewer, task/purpose, current approved charter/tool version, intended resource/action and linked handoff. | No inherited privilege or unrestricted model credentials. Individual charters, identity and tool grants not approved by this draft. |
| Trace/denial/incident — SYS-08/09 | Minimised linked event, permission/outcome, denied request, related retries, human decision, incident and correction/disposal records. | Every denial routed to Founder via Nex; every event retained as required; audit content and access separately justified. Retention and durable queue design open. |
| Payment/communication — SYS-10 | Payment attempt and trusted confirmation vs downstream entitlement outcome; notice purpose, account, destination and confirmed/pending/failed status. | No client assertion confers access. Active-address rule with narrow verification/recovery exceptions; idempotency, financial/notification retention and provider contracts open. |
| Operational assets — SYS-11 | Approved provider/tool/data flow, intended region, evidence, access scope, backup/recovery and cost category. | Credentials separate from personas; actual infrastructure and resource inventory unknown; no implementation or data migration authority. |

## 2. Cross-system contract obligations

These are **contract drafts**, not agreed API schemas or executable rules. Each later contract must name owner, permitted human/AI/service actors, purpose, resource, current scope, input/output, independently checked authority, failure/outcome states, idempotency, trace, data classification, version, tests and human change authority (D-346–350).

| Interface / proposed inputs | Expected output and independent control | Failure and duplicate boundary / candidate check |
|---|---|---|
| Account/context → policy: authenticated actor; selected account, role, organisation and task. | Trusted current identity/context facts, not self-asserted grants. Policy checks actor/action/resource/purpose and applicable relationship, entitlement and restrictions. | Missing or contradictory context does not allow protected access. **DC-T01**. |
| Entitlement → lesson/Tutor: account, programme/version, content/action, current time and eligibility facts. | Access decision scoped to the exact operation; preview and Tutor access distinguished; FDE beyond preview requires verified AG completion. | Check unavailability blocks affected action; unauthorised lesson request is not an entitlement update. **DC-T02**. |
| Persona handoff/tool: identifiable sender and recipient, purpose, minimum context, requested resource/action. | Receiver independently authorises its own read/advice/request/action and shares only needed allowed information; user is informed of handoff. | Invalid inputs fail safely; actual persona denial routes to Nex/Founder; no inherited permissions. **DC-T03**. |
| Payment → entitlement: trusted provider or authorised invoice-basis verification, buyer/request reference, relevant payment status. | Verified payment fact only; SYS-04 independently evaluates programme and seat rules. No client assertion grants access. | Duplicate callback/retry must not duplicate effects; unknown outcome remains uncertain pending reconciliation. **DC-T04**. |
| Assessment → eligibility/certificate: programme/version, authorised human assessment decision, verified completion fact and issuing eligibility. | Only necessary verified facts cross boundary; completion is separate from certificate issuance and FQP/role assignment. | Missing, stale or conflicting evidence blocks the relevant gate; human resolves. **DC-T05**. |
| System/persona → trace and review: minimally necessary participants, context, purpose, permission, outcome and correlation. | Scope audit readers independently; actual denied persona requests remain denied and go through Nex to Founder; preserve event-level attempts. | Required trace failure stops affected interaction absent approved safe process; no full-chat default. **DC-T06**. |
| Approved audio/content → delivery: approved source and script version, separate audio revision, segment/branch/cue reference, publication/approval status. | Deliver only approved version under current access checks; script/audio lineage preserved, no overwriting prior audio. | Unapproved or missing asset is not silently substituted; reading may continue if independently allowed and technically available. **DC-T07**. |

## 3. PostgreSQL and legacy reconciliation — findings, not resolution

- **Current accepted requirement:** [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §8 and [[academy-authorization-architecture-v1.2|Authorization]] §§2, 7–8 require real enforcement at protected data/action boundaries. The Founder directed PostgreSQL-enforced policies where relevant, with separately enforced file, tool and service boundaries. The final role, context propagation, bypass and test designs remain open; text or prompts alone are not enforcement.
- **Legacy scope/status:** [[Academy-Platform-Data-Model-and-RLS-v1.0|Legacy model]] frontmatter says Accepted v1.2.1 while §1 describes ACCEPTED v1.0, both claiming locked status. Its §2 uses `auth.uid()`, per-tenant RLS and phase-one single-tenant operation; §4 includes tenant-wide administrator patterns and an assignment-scoped assessor pattern; §5 specifies write-before-respond. These are historical commitments to reconcile, not automatic permission to implement that schema.
- **Material reconciliation:** compare single-tenant operation and human-auth-derived helpers with current separate direct and multiple B2B accounts, independently attributable personas/services, purpose/assignment checks and current privileged/sensitive restrictions. In particular, do not assume tenant-wide administrator access satisfies current sensitive-data rules. Determine how current persona, task and human context is independently verified at database boundaries without inventing an approved identity provider. Compare append-only claims with lawful traceable correction/disposal and privacy obligations; do not silently remove either. Legacy capstone/viva and 95% mastery references are not automatically the redesigned programme rules. Record clause-level decisions and propose controlled amendments if a conflict is confirmed.
- **Next gate:** individual review of P001/P002/P003, legacy RLS and applicable canonical sources is needed before selecting incompatible implementation details. No SQL, RLS execution, migration, production access or bypass permission follows this document.

## 4. Candidate checks — not executed

| ID | Scenario and expected outcome |
|---|---|
| DC-T01 | A client asserts another organisation, role or stale assignment: the trusted boundary refuses protected data/action. |
| DC-T02 | Free-preview learner attempts Tutor or post-preview FDE without verified AG completion: relevant access is denied while permitted preview remains. |
| DC-T03 | A persona handoff is allowed by sender but recipient lacks authority: recipient is denied, no inherited permission, actual denial routed for Founder review. |
| DC-T04 | A payment confirmation is duplicated or delayed: no duplicate entitlement/financial effect; unknown outcome reconciled without a false success message. |
| DC-T05 | AG certificate pending after verified full completion: pending issuance alone does not block eligible FDE/AG FQP study; purchase alone does not establish completion. |
| DC-T06 | Persona trace write fails: stop affected interaction; preserve denial-review obligation, no invented bypass or blanket chat capture. |
| DC-T07 | Revised audio conflicts with script/version mapping or has no approval: do not silently serve it; preserve prior approved output and independently authorised fallback. |
| DC-T08 | Application access path is bypassed to read another organisation's PostgreSQL data or protected file: actual independent data/file controls deny; tests must verify privileged roles and bypass paths. |

## 5. Next authoring work

Create individual, versioned data definitions, PostgreSQL policy and threat-model proposals and concrete per-operation contracts after source reconciliation, privacy/legal review and approval. Specify identifiers, ownership, field-level classifications, permitted views, deletion/retention, lifecycle, transaction boundaries, concurrency, expected errors and contract fixtures. This draft does not prove complete decision-by-decision coverage or resolve existing conflicting authority. No SQL or live changes are approved.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted conceptual data families and cross-system contracts and recorded initial legacy data/RLS reconciliation findings. |
| v1.0 | 2026-11-23 | Founder approved the reviewed initial document; prior draft preserved. Open decisions, detailed contracts, unexecuted tests and readiness gates remain. |
