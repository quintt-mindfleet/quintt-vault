---
title: "Quintuple Academy Authorization Architecture"
type: vertical-kb
status: superseded
superseded_by: "[[academy-authorization-architecture-v1.1]]"
version: v1.0
canon_version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing:
  - masterpod
  - ctopod
  - legalpod
  - ethicspod
related:
  - "[[Academy-Platform-System-Architecture-v1.0]]"
  - "[[Academy-Platform-Data-Model-and-RLS-v1.0]]"
  - "[[vault-renaming-and-organisation-plan-v1.0]]"
  - "[[AI-Governance-Framework-v1.0]]"
vault_path: "Quintuple-KB/09_Archive/Superseded-Versions/2026/academy-authorization-architecture-v1.0-superseded-2026-11-23.md"
tags: [academy, authorization, governance, access-control, roles, entitlements]
---

# Quintuple Academy Authorization Architecture

> **Superseded historical version:** replaced by [[academy-authorization-architecture-v1.1]] following Founder approval. Content below is preserved as historical evidence.

## 1. Purpose, status and boundary

This Founder-approved document records Academy authorization direction and its permission matrices for later engineering design. The approved content is locked; explicitly listed open decisions remain unresolved, and implementation has not been independently validated. It is not authorization to build, deploy, change databases or modify external systems. Academy development and infrastructure work remain paused.

Quintuple Academy is an AI-native learning experience platform built as **Intelligence as a Governed System (IaaGS)**. It is not defined as a conventional SaaS, LMS or ERP product. AI assists learning within governed limits; it does not become the authority that decides access, assessment or certification.

AI Governance and Forward Deployed Engineer (FDE) are the first two programmes, not the limits of the platform. Quintuple owns their programme IP and controls their curriculum, faculty and assessment. Other programmes may be introduced later; their ownership and governance are not assumed here.

### Relationship to existing material

The Founder has directed an Academy-first strategic redesign, as contextualised by [[vault-renaming-and-organisation-plan-v1.0]]. Existing Academy documents remain historical and reference material pending review; this document does not silently amend, retire or supersede them. [[Academy-Platform-Data-Model-and-RLS-v1.0]] describes a single-tenant first phase with tenant/RLS provisions; it must be reconciled with the separate B2C/B2B identity and organisation boundaries here before any implementation decision. [[Academy-Platform-System-Architecture-v1.0]] describes an earlier platform architecture and delivery context; its compatibility remains to be assessed. [[AI-Governance-Framework-v1.0]] is relevant governance context, not evidence that its controls have been implemented here.

## 2. Authorization model

A decision to allow an action requires a valid identity and an applicable permission, within the correct scope, with any required relationship, entitlement and conditions satisfied. Default is **deny**. An explicit restriction overrides a grant. Merely holding a role does not confer access to every resource in its scope.

- **Roles (RBAC):** define categories of responsibility and permitted actions.
- **Scope:** constrains each grant to platform, organisation, cohort, assignment or own account.
- **Relationships (ReBAC):** establish, for example, a faculty-to-cohort or assessor-to-submission assignment.
- **Attributes and conditions (ABAC):** consider relevant facts such as active status, valid assignment, entitlement or exception expiry.
- **Policies (PBAC):** express these business rules and restrictions together. This does not mandate a particular policy product.
- **Conditional access:** stronger authentication and contextual controls protect privileged or high-risk actions; exact mechanisms are deferred.

General owner-controlled sharing (DAC), security-clearance labels (MAC) and universal location or business-hour rules are not starting assumptions. They may be assessed later if justified. Roles, permissions and entitlements must be enforced on trusted access paths, not accepted solely because a client asserts them. Technical design and verification remain later work.

### 2.1 Scopes

| Scope | Boundary |
|---|---|
| Platform | Quintuple-wide administration, subject to sensitive-data restrictions. |
| Organisation | One B2B organisation and its authorised resources. |
| Cohort | An explicitly delegated group of learners. |
| Assignment | Specific teaching, support or assessment work. |
| Own | An individual's own account, learning or support request. |

One person may hold multiple role grants, each evaluated separately in its own scope. Faculty is not automatically assessor; an administrator is not automatically entitled to study a programme. A grant or assignment no longer authorizes action after it is revoked, expires or otherwise becomes invalid.

### 2.2 Identity and isolation

B2C is Quintuple's direct learner relationship; B2B is the organisation-sponsored relationship. The same person uses **separate accounts and different email addresses** for B2C and B2B. If an organisation invites an email already used for B2C, a different email must be provided for B2B. A personal purchase or learning record is not transferred into the organisation account, and an organisation cannot access a B2C account or its learning data.

Each organisation's access is limited to its own invited users and resources, never other organisations. Quintuple-owned programme content may be shared across these contexts without making learner records shared. Whether separate B2B organisations require separate emails/accounts, and identity matching, account recovery and email-change rules, remain open; no cross-organisation identity linkage is assumed.

The recommended starting direction is pooled infrastructure with logical organisation isolation and cohort/assignment scopes. Hierarchical sub-tenancy and dedicated infrastructure are not approved launch requirements. The exact consumer tenant representation and isolation mechanisms are deferred to later architecture and verification. Pooling is not itself evidence of isolation.

## 3. Roles and matrix notation

| Role | Scope and purpose |
|---|---|
| Founder (F) | Platform governance, senior appointments, high-risk approvals and controlled emergency access. |
| Platform Super Admin (SA) | Broad platform operations, without automatic unrestricted access to private learner content. |
| Platform Operations Admin (OP) | Delegated operational work and support. |
| Platform Auditor (AU) | Independent, read-only review of approved governance and reporting evidence. |
| Organisation Owner (OO) | Accountable authority for one organisation; appoints its admins. |
| Organisation Admin (OA) | Delegated organisation administration, learners, seats and reports. |
| Organisation Coordinator (OC) | Delegated operational work, potentially limited to specified cohorts. |
| Faculty (FA) | Quintuple-controlled teaching and escalation support for assigned work. |
| Assessor (AS) | Quintuple-approved assessment of explicitly assigned work. |
| Learner (L) | Own learning, assessments, support and earned certificates, subject to access terms. |

**✓** = allowed within role scope; **C** = conditional as stated; **A** = approval, not automatic execution; **Assigned** = only explicitly assigned work; **Own** = own account or work; **—** = not allowed by that role by default. A dash does not prohibit a separate grant held by the same person. Administrative actions and sensitive reads are subject to the audit and exception rules in §8.

## 4. Permission matrices

### 4.1 Platform governance

| Action | F | SA | OP | AU | Condition or boundary |
|---|---:|---:|---:|---:|---|
| Appoint or revoke Super Admin | ✓ | — | — | — | Strong authentication, reason and audit. |
| Appoint or revoke Operations Admin | ✓ | ✓ | — | — | Super Admin operates within approved delegation; audited. |
| Appoint or revoke Auditor | ✓ | — | — | — | Founder appointment supports independence. |
| Change platform authorization policy | A | C | — | — | High-risk changes require Founder approval; execution must be separately authorised. |
| View platform operational reporting | C | ✓ | C | ✓ | Operations is duty-limited; Auditor is read-only and limited to approved surfaces. |
| View audit records | C | C | — | ✓ | Access limited to purpose; audit access itself is recorded. |
| Modify or delete audit history | — | — | — | — | No ordinary role may alter audit history. Retention and lawful handling remain to be defined. |
| Suspend a platform administrator | ✓ | C | — | — | Super Admin cannot suspend Founder; peer-admin rules remain open. |
| Activate emergency access | C | — | — | — | Founder only by default; time-limited, reason recorded and reviewed. |
| Access learner-private content | C | C | C | — | No blanket access; controlled, case-specific process in §8. |

### 4.2 Platform operations and support

| Action | F | SA | OP | AU | Condition or boundary |
|---|---:|---:|---:|---:|---|
| Search user or organisation and view account status | C | ✓ | C | C | Minimum information needed for operational or audit purpose. |
| Assist with account access | C | ✓ | C | — | Verified support process; no credential disclosure. |
| View private tutor conversation | C | C | C | — | Case-specific need and controlled approval/basis; not a standing permission. |
| Correct learner progress | — | C | C | — | Evidence, reason and audit required; not a routine privilege. |
| Grant temporary support exception | C | C | — | — | Scoped, time-bound, justified and audited. |
| View support-access history | C | C | — | ✓ | Approved evidence only; event visibility does not imply content access. |
| Manage platform programme entitlements | C | ✓ | C | — | Operations only within delegated limits; see §4.6. |

Founder approval of the support-access direction is explicit learner approval by default, with controlled exceptions for emergencies or other approved grounds. Exact grounds, notification, approval and legal basis require policy and privacy review; a support case alone is not blanket access.

### 4.3 Organisation administration

| Action | OO | OA | OC | L | Condition or boundary |
|---|---:|---:|---:|---:|---|
| View organisation profile | ✓ | ✓ | C | — | Coordinator requires relevant delegation. |
| Update organisation profile | ✓ | ✓ | — | — | Sensitive legal and billing changes may require separate authority. |
| Transfer organisation ownership | ✓ | — | — | — | Verification, recipient acceptance and audit; recovery procedure remains open. |
| Appoint or remove Organisation Admin | ✓ | — | — | — | Owner only initially; no self-escalation. |
| Appoint or remove Coordinator | ✓ | ✓ | — | — | Delegated capabilities must be bounded. |
| Invite sponsored learners | ✓ | ✓ | C | — | Coordinator requires delegation; invitation reserves an available programme seat. |
| Create/manage cohorts and assign learners | ✓ | ✓ | C | — | Coordinator restricted to delegated scope. |
| Remove a learner from a programme | ✓ | ✓ | — | — | Credit is determined under §5; access ends under programme terms. |
| View approved organisation reports | ✓ | ✓ | C | — | Coordinator is limited to delegated reporting and scope. |
| Export approved reports | ✓ | C | C | — | Delegation, scope, audit and retention rules apply. |
| Close organisation account | C | — | — | — | Subject to contract, retention and learner-access rules. |
| Appoint, approve or assign Quintuple faculty/assessors for AI Governance or FDE | — | — | — | — | Quintuple retains programme and assessment control. |
| Access any B2C account or other organisation's learners | — | — | — | — | Prohibited through organisation authority. |

Platform staff may assist with organisation operations only through their own scoped platform authority and the controlled support process. An organisation role never grants platform authority.

### 4.4 Learner information and reporting

| Information or action | OO | OA | OC | FA | AS | L | Boundary |
|---|---:|---:|---:|---:|---:|---:|---|
| Invitation and enrolment status | ✓ | ✓ | C | Assigned | — | Own | Coordinator and faculty are scope-limited. |
| Progress percentage, completed and pending modules | ✓ | ✓ | C | Assigned | — | Own | Sponsored programme only; approved reporting fields. |
| Assessment status and final outcome | ✓ | ✓ | C | C | Assigned | Own | Faculty access only as required by assigned duties. |
| Certificate and completion status | ✓ | ✓ | C | C | C | Own | Subject to approved reporting and relevant assignment. |
| Raw assessment answers | — | — | — | C | Assigned | Own | Faculty only if specifically required and authorised. |
| Private tutor conversations | — | — | — | C | — | Own | Faculty access only under approved escalation/sharing process. |
| Private faculty assessment notes or detailed tutor inferences | — | — | — | C | C | C | No sponsor access by default; access for a documented need only. Learner access and correction rights require policy review. |
| Personal B2C or another organisation's learning | — | — | — | — | — | C | A person may access their own separate account; no transfer or organisational access. |

B2C learners keep their learning records under Academy policy. For B2B, sponsored records remain with the organisation under its arrangement, while the learner retains earned completion certificates independently. These business intentions do not settle legal ownership, retention, access, correction or deletion rights; agreements and privacy policy require appropriate review.

### 4.5 Teaching, assessment and certification

| Action | FA | AS | L | Boundary |
|---|---:|---:|---:|---|
| Access learning as a learner | C | C | Own | Faculty and assessors need separate learner access and entitlement. |
| View teaching content and cohort roster | Assigned | — | — | Minimum necessary for assigned teaching. |
| Respond to learner escalation | Assigned | — | Own | Only the approved escalation context. |
| Submit a learner assessment | C | C | Own | A faculty member or assessor must have a separate learner grant. |
| View a submission and assess capstone/viva | C | Assigned | Own | Faculty requires a separate approved assessor grant and assignment. |
| Record an assessment outcome | C | Assigned | — | Assigned work and approved rubric only. |
| Assess own submission | — | — | — | Prohibited even when multiple roles are held. |
| Correct an assessment outcome | — | C | — | Controlled correction or appeal; retain original evidence. Procedure remains open. |
| Issue or revoke a certificate | — | — | — | Not automatic for faculty or assessor; responsible platform authority and process remain open. |
| View/retain an earned completion certificate | C | C | Own | Entitled learner or separately authorised role; B2B learner may retain it after removal. |

Quintuple approves faculty through its faculty development programme for relevant capstone and certification assessment responsibilities and assigns approved assessors to specific work. The Founder currently designs the curriculum and holds faculty and assessment responsibility. No completion certificate is issued for partial completion, including removal at 35%; the programme's completion and certification requirements must be met.

### 4.6 Entitlements, payment and seats

Entitlement is **not a role**. Access level (preview/full), funding source (individual purchase, organisation sponsorship, complimentary), programme scope, validity and lifecycle are distinct concepts. An administrative override is a controlled exception, not a permanent entitlement tier. The exact lifecycle and commercial terms are open.

| Action | F | SA | OP | OO | OA | OC | L | Boundary |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Access preview | — | — | — | — | — | — | Own | Subject to published preview policy. |
| Start B2C purchase | — | — | — | — | — | — | Own | Individual programme purchase, currently intended through Razorpay. |
| Activate paid access | — | C | C | — | — | — | — | Verified payment event or controlled reconciliation; never a client assertion alone. |
| Allocate available programme seat | — | C | C | ✓ | ✓ | C | — | Within organisation and delegated scope; platform staff only by controlled authority. |
| Accept sponsored invitation | — | — | — | — | — | — | Own | Separate B2B account and email; no transfer of B2C history. |
| Grant complimentary access | C | ✓ | C | — | — | — | — | Delegated policy limits, reason and validity. |
| Grant administrative override | C | C | — | — | — | — | — | Scoped, justified, time-bound and audited. |
| Suspend or revoke programme access | C | ✓ | C | C | C | — | — | Platform authority and organisation seat withdrawal are distinct processes. |
| View own entitlement status | — | — | — | — | — | — | Own | Programme and access status. |

Refunds, disputes, payment failure and manual reconciliation require separate policies. Payment integration and its implementation are not authorised by this document.

## 5. Sponsored-seat business rules

1. Seats and credits are **programme-specific**: an AI Governance credit does not automatically apply to FDE or vice versa.
2. An invitation reserves one available seat when sent. If cancelled or expired before acceptance, the seat becomes available again. The expiry period remains open.
3. Quintuple defines the contribution of each required paid learning part to programme progress before selling seats. A part counts when completed according to programme rules, not merely opened.
4. Credit is calculated when the organisation formally removes the learner from the programme, based on the learner's completed paid-content progress at removal:

| Progress at removal | Credit returned | Seat value consumed |
|---|---:|---:|
| 0% through 20% inclusive | 1 full seat | 0 |
| More than 20% through 50% inclusive | 0.5 seat | 0.5 |
| More than 50% | 0 | 1 full seat |

Two half-seat credits for the same programme can combine into a full seat. Purchase of an additional half to complete a seat is a proposed option, subject to commercial terms; it is not a settled price or checkout feature.

The organisation decides whether to remove a learner. Removal ends the learner's access to the relevant sponsored programme under the organisation's terms. When the learner is removed from the organisation, their B2B account access ends; they retain only an independently available earned programme completion certificate, not access to organisation learning records. How removal from one programme affects an account with other sponsored programmes remains open. Certificate delivery and verification must work even if the learner later loses their organisation email; the method remains open.

## 6. AI governance boundary

The AI tutor supports individual learning within approved programme and governance boundaries. It cannot independently appoint roles, grant access, alter entitlements, override governance, assess outside approved processes or issue/revoke certificates merely because it recommends an action. Human responsibility, assessment process, audit evidence, AI data use and operational safeguards require further architecture and policy. No AI capability or control is claimed as implemented by this document.

## 7. Design implications for later verification

Before development resumes, the eventual design must demonstrate: separate B2C/B2B identity boundaries; organisation isolation; deny-by-default decisions across relevant access paths; assignment-limited faculty and assessor access; entitlement and seat controls; trusted payment confirmation; sensitive-data controls; and traceable privileged access and overrides. Tests must include negative and cross-boundary cases. These are desired outcomes, not a claim about existing infrastructure or a selection of products.

## 8. Safeguards and exceptions

- No self-grant of higher authority, entitlement override or emergency access.
- Privileged grants, revocations, policy changes, overrides and sensitive reads are recorded with actor, action, scope, time and reason where appropriate. An Auditor is read-only and can inspect approved access evidence independently.
- Strong authentication protects privileged roles and high-risk actions; implementation remains open.
- Founder emergency access requires a documented reason, limited scope and duration, and post-use review where feasible.
- Sensitive support access defaults to learner approval, with controlled exceptional grounds and minimum necessary scope; precise process and lawful basis need review.
- Faculty and assessor access is explicitly assigned and limited; conflicts beyond self-assessment require further definition.
- Do not infer that sponsor funding, a support ticket, an AI recommendation or an administrator title provides blanket access to private learner content.

## 9. Open decisions and reconciliation

| Item | What remains to be decided |
|---|---|
| Invitation expiry | Duration, reminders and handling of expired invitations. |
| B2B account lifecycle | Email changes/recovery, identities across organisations, and effect of one programme removal when other sponsored programmes remain. |
| Certificates | Issuing and revoking authority, verification, independent delivery after removal and corrections. |
| Assessment | Faculty development details, assessor conflicts, appeals and correction procedures. |
| Reporting and privacy | Exact report fields, retention, transparency, access/correction/deletion rights and contractual terms; obtain appropriate legal review. |
| Entitlement operations | Preview limits, complimentary and override limits, payment disputes/refunds, half-seat purchase terms and programme-credit validity. |
| Privileged governance | Peer-admin suspension, policy-change classification and support exception approval/notification. |
| Legacy and engineering | Review conflicts with earlier Academy documents; choose isolation and enforcement designs and verify them only under a later approved work unit. |

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial draft records Founder-agreed Academy authorization direction, role and permission matrices, identity boundaries, sponsored-seat rules, safeguards and open decisions. |
| v1.0 | 2026-11-23 | Founder reviewed and approved locking the architecture; open decisions remain open. |
