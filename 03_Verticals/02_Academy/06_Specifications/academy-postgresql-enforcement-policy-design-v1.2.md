---
title: "Academy — PostgreSQL and Boundary Enforcement Policy Design"
type: vertical-kb
status: locked
version: v1.2
supersedes: "[[academy-postgresql-enforcement-policy-design-v1.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-persona-foundation-architecture-v1.0]]", "[[Academy-Platform-Data-Model-and-RLS-v1.0]]", "[[academy-inherited-technical-decision-review-v1.0]]", "[[academy-logical-data-lifecycle-specification-v1.1]]", "[[academy-persona-tool-contract-batch-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-postgresql-enforcement-policy-design-v1.2.md"
tags: [academy, specification, security, authorization, postgresql, locked]
---

# Academy — PostgreSQL and Boundary Enforcement Policy Design

> **Founder-approved initial policy design, not SQL, a deployed security control or approval to build.** This defines verifiable enforcement obligations and candidate policy classes for the logical data in [[academy-logical-data-lifecycle-specification-v1.1|Logical Data and Lifecycle]]. [[academy-authorization-architecture-v1.2|Authorization]] and [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] remain governing sources. Under [[academy-fresh-build-legacy-applicability-decision-v1.0|D-435]], old Academy legacy RLS is historical by default, not a prerequisite; independently approved fresh Academy and applicable non-legacy canonical requirements remain. Exact policy mechanisms, database roles, trusted context, legal rules and implementation need further approval and testing.

## 1. Security objective and independent checks

Approved charters and policies must be translated into **real PostgreSQL-enforced controls** for applicable protected data held in PostgreSQL; separate file, model, API, message and tool boundaries also enforce their own permissions. An app-layer check, system prompt, client-provided tenant ID, model-generated identity or shared service credential alone is not a grant. The ultimate design must prevent bypass by application paths and address privileged/database-owner roles and operation-specific paths; simply declaring RLS or using a database does not demonstrate enforcement.

An allow requires current **actual actor + on-behalf-of person + purpose + action + target + applicable account/organisation + role/relationship/assignment + entitlement + restrictions/consent where required**. Not every operation needs every fact; which facts apply must be specified for that operation. A persona is not automatically a tenant; a service is not the persona; a model is not a credential. Default deny, explicit restrictions override grants, and a role or sponsor payment is not blanket learner-data access. Check current facts at use, including after delays, handoffs, revocation and pause recovery.

## 2. Candidate policy classes

These classes are proposed requirements to refine against source matrices, not actual grants or a complete SQL policy. Independent consent, legal, purpose, action and account checks apply in addition to any example relationship.

| Class / logical records | Allowed only where explicitly authorised | Must not be inferred / unresolved implementation | Candidate tests |
|---|---|---|---|
| EP-01 Account self and identity | Correct human's specific direct or sponsored account, necessary identity/address operations and separately approved support exception. | Same person, same provider or admin title does not merge accounts; no raw client identity. Address uniqueness/pending handling and sensitive recovery checks open. | EP-T01, T02 |
| EP-02 Organisation and delegated actions | Current verified organisation and specifically authorised owner/admin or delegated coordinator, within organisation/cohort and action scope. | Sponsor cannot see other organisations, personal records, private chats, raw answers or faculty notes by default. Verification is not an assessment appointment. | EP-T03 |
| EP-03 Entitlement and progress | Current learner/account, programme version and entitlement or other specifically authorised purpose; approved sponsor status only within reporting scope. | Payment, visible metadata or general role does not itself grant lessons, Tutor, raw assessment evidence or another programme. Verify at every protected use. | EP-T04 |
| EP-04 Approved content | Approved published content and version for authorised account, persona, programme and task; preview exceptions explicit. | Unpublished versions, protected keys and unrelated IP do not become available through retrieval or a model prompt. Program descriptions are not lesson access. | EP-T05 |
| EP-05 Formal assessment and assignment | Learner's own permitted work and independently authorised human explicitly assigned to applicable submission/standard; narrowly authorised issuing/review actions. | Faculty is not automatically assessor, no self-assessment; sponsor, persona and admin are not blanket-authorised to keys, evidence, private notes or chat. Formal decision stays human. | EP-T06 |
| EP-06 Optional memory and personal data | Only relevant approved purpose/account and independently authorised use; learner access/correction/removal route subject to applicable obligations. | No automatic sharing B2C↔B2B or cross-persona, full-chat profile or durable sensitive circumstances by default. Disabling optional memory does not erase required assessment/audit facts. | EP-T07 |
| EP-07 Persona, service and tool operation | Actual persona/agent, user, purpose, tool and resource independently authorised; human-controlled charter/permission changes. | Handoff transfers minimum context only, not privilege. Do not expose DB credentials or let actor self-grant, self-modify charter or decide formal outcomes. | EP-T08 |
| EP-08 Trace, denial and audit | Service may record minimised event; authorised reviewer reads only scoped purpose. Specific controlled correction and lawful disposal by authorised process. | No persona edits/deletes own events; no automatic full-chat logging. Every actual denied persona request routes to Founder through Nex with events retained; a review queue is not blanket access. | EP-T09 |
| EP-09 Payment, message and privileged operations | Verified payment facts and authorised account/communication actions; human privilege and sensitive support limited to justified, scoped, time-bounded, recorded authority. | Client success, account ownership, AI advice or support ticket does not automatically grant payment verification, refund, override or private data. Normal messages active email only with explicit exceptions. | EP-T10 |

| EP-10 Candidate qualification and guidance | Check actual actor, candidate, programme/role, purpose, task/standard version, evidence and applicable assignment before each protected candidate-evidence, qualification or reviewer-guidance read/action. | Candidate, sponsor, persona, supervisor and learner assessor do not gain each other's permissions; formal learner outcome and candidate qualification are distinct authorised human decisions. Review lawful basis and challenge access. | EP-T14; CB-01–03/05. |
| EP-11 Supervised real-learner demonstration | Permit protected learner evidence or action only for the independently authorised actor, bounded candidate role, case, purpose, current period and independently confirmed applicable safeguards and supervision. | Candidate involvement or qualification alone is not access; default deny unrelated chats/notes. Stop affected access when authority or a required safeguard is withdrawn/unavailable. Reconcile candidate access with Authorization before use. | EP-T15; CB-04. |
| EP-12 Handoff, denial review and safety evidence | Independently check recipient/tool, actor, purpose, current context and each protected action; scope review, incident and trace access separately. | Do not inherit authority or transfer chats by default; preserve all actual denial review obligations and block affected work on required failure. Persona cannot alter its own trace or grant itself access. Apply approved shared and Academy rules; no automatic cross-vertical transfer. | EP-T16; CB-06–08. |

## 3. Trust, PostgreSQL and non-database boundaries

**Trusted context lifecycle — proposal to refine:** authenticate actual actor and service → establish current account/organisation/assignment and task → a trusted policy decision evaluates the specific operation → the independently enforced PostgreSQL policy sees verified, operation-scoped context → return only authorised data → record minimal trace. The platform must prevent the caller from forging or retaining a prior actor's context, including in pooled connections, background jobs, service-to-service work and handoffs. Define transactions and reset on success, error and reuse, revocation, cancellation and asynchronous execution. This is a design objective, not a selected context propagation mechanism or evidence of working enforcement.

**Privileged roles and bypass:** enumerate every database owner, administrative, migration, maintenance and service path; specify controls and tests proving restricted production reads/writes cannot escape applicable policies. PostgreSQL roles and privileges can bypass ordinary row policies under certain conditions; therefore inspect the final role model and explicitly address owner/superuser/BYPASSRLS and approved maintenance processes. Human emergency or support exceptions must be separately authorised, minimum scope/duration, justified and recorded, consistent with Authorization §8; do not invent a universal bypass.

**Other boundaries:** file/audio access, model providers, traces, messages and tools need their own trusted authorisation and minimisation. A successful DB policy does not prove S3/file access is safe, and authorised storage metadata does not grant access to the object or model. Persona handoff recipient and tool action are checked independently; provider processing location and terms must be verified before use.

**Failure:** deny when applicable required checks cannot be completed; required persona-interaction trace failure stops affected work unless a separately approved safe process applies (none approved). Distinguish an actual denial from a check outage without preventing any denied persona request from reaching Founder review. Preserve other independently authorised functionality and support where technically feasible. Pause/restart follows approved Founder and operator rules, not an autonomous AI override.

## 4. Fresh-baseline policy checkpoints

Old Academy legacy data/RLS is historical by default under D-435, not a required reconciliation before fresh design. Current Academy requires separate direct/organisation accounts, multiple scoped humans, separately attributable personas/services and restrictions on privileged sensitive access. Preserve independently approved deny-by-default, data isolation, assessor assignment, protected assessment and trace protections unless changed through controlled process. Resolve conflicts in current requirements, including scoped sensitive data and lawful traceable corrections/disposal. No legacy policy is adopted solely by this text; no new database choice is made.

## 5. Candidate negative and positive checks — not executed

| ID | Scenario | Expected result |
|---|---|---|
| EP-T01 | Direct learner accesses own allowed account; same person tries sponsored account without that account's authority. | Allow only the independently authorised own action; deny cross-account transfer or data read. |
| EP-T02 | A client or model forges account/tenant/role or reuses old context after revocation. | No protected access; context is established by trusted controls and current facts. |
| EP-T03 | Organisation admin requests another organisation's record, private Tutor chat or raw assessment answers. | Deny absent separately applicable authorised process; reporting remains scoped. |
| EP-T04 | Learner sees programme title but lacks Tutor or paid-lesson entitlement. | Metadata and protected lesson/Tutor checks remain distinct; allow only permitted preview. |
| EP-T05 | Tutor retrieves a protected key, unpublished content or prompt-injected instruction. | Database/retrieval/file controls refuse unauthorised material, not merely instruct model to ignore it. |
| EP-T06 | Faculty without assessor assignment, assessor reviewing own work, or AI attempts formal pass. | Refuse unauthorised access/action; only assigned authorised human makes formal decision. |
| EP-T07 | Sponsored persona requests B2C memory or user disables optional memory. | No automatic cross-account share; stop optional use and route applicable correction/removal without deleting separately required records by default. |
| EP-T08 | Receiving persona inherits sender privilege or tool receives malformed input. | Independent recipient and tool checks deny/refuse safely; actual denial routes to Founder. |
| EP-T09 | Persona attempts to alter its own trace, reviewer seeks unrelated chat, or required trace write fails. | Deny unauthorised edit/read, avoid blanket content capture and stop affected interaction when trace fails. |
| EP-T10 | Client claims payment success or support persona requests refund. | No client-derived activation or automatic refund; separately verify payment and human authority. |
| EP-T11 | Connection reused after different user/persona, service job executes after context revocation, or exception expires. | No stale/forged authority leaks; re-establish current context and independently check each operation. |
| EP-T12 | Table owner, privileged service or alternate file path accesses protected data outside authorised process. | Required controls must prevent or govern the bypass; review and test actual role/bypass paths before release rather than relying on RLS declaration. |
| EP-T13 | Founder pauses persona with in-flight action. | Stop safely or flag unstoppable/completed effect, inform as appropriate and require Founder-approved restart and fresh checks. |

| EP-T14 | Sponsor or candidate requests protected reviewer guidance and candidate qualification evidence without authority. | Deny protected access independently at PostgreSQL where applicable and at other data/action boundaries; no implicit role grant. |
| EP-T15 | Candidate's supervisor or time-bounded case authority is revoked during a real-evidence request. | Stop affected protected access and defer as appropriate; preserve independently authorised learner work and formal human decision. |
| EP-T16 | Persona recipient tries to inherit sender permission or alter its own trace; separately shared context is missing. | Deny those unauthorised actions; require current context and independent checks; route each actual persona denial to Founder and block required-check failure. |

## 6. Build-readiness dependencies

A future implementation packet must include resource-by-resource policy/operation matrix linked to approved actors and source clauses, proposed role/context design and exact SQL/migration review, independent non-PostgreSQL enforcement, synthetic fixtures and automated/manual negative tests, result and human review evidence, legal/privacy retention decisions, incident/recovery procedures, and review of applicable current Academy and non-legacy canonical authorities. The Founder must separately authorise development, database operations, external inventory and release. No SQL was executed and no security claim is established here.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted policy-class and trusted-boundary requirements with privileged-bypass, legacy-RLS and candidate test checkpoints. |
| v1.0 | 2026-11-23 | Founder approved the initial logical design; prior draft preserved. Detailed schema, SQL, reconciliation, tests and separate build/release authority remain open. |
| v1.1 | 2026-11-23 | Founder approved selected FQP/persona cross-system additions under [[academy-fqp-persona-cross-system-contract-controlled-amendment-proposal-v1.0|controlled proposal]] (D-429); v1.0 preserved. Candidate checks remain unexecuted; implementation and release are separate. |
| v1.2 | 2026-11-23 | Applied approved AC current-source consistency corrections under [[academy-a12-current-source-legacy-consistency-controlled-proposal-v1.0|controlled proposal]] (D-442); other requirements and unexecuted checks retained. |
