---
title: "Quintuple Academy Authorization Architecture"
type: vertical-kb
status: locked
version: v1.7
supersedes: "Prior approved v1.6 revision; earlier versions are retained in Git history."
canon_version: v1.7
last_updated: 2026-12-20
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
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/01_Foundational-Architecture/academy-authorization-architecture.md"
tags: [academy, authorization, governance, access-control, roles, entitlements]
---

# Quintuple Academy Authorization Architecture

> **D-558 controlled clarification:** Approved role templates provide their standard policies and dependencies upon authorised assignment; current context and restrictions remain independently enforced. Reporting does not inherit managers’ private data or full permissions; persona role recommendations require confirmation by an authorised human. See [[academy-role-template-reporting-and-persona-recommendation-decision-v1.0|D-558]]; it does not grant a new role or delegation authority.

> **D-553 controlled clarification:** In paid direct/sponsored AG FQP and FDE FQP, the one-year period begins with the eligible candidate’s deliberate FQP start. FQP credits are limited to their original FQP role pathway; halves combine only in the same programme and pathway while both are valid. [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0|D-553]] governs. Event evidence, actual offers and implementation remain open.

> **D-552 controlled clarification:** Eligible same-programme half credits combine only while both are valid; each retains its own originating expiry. The same formal-removal bands apply to eligible paid sponsored AG FQP/FDE FQP with the approved pathway weights; D-553 selects deliberate eligible paid FQP start and original-role-pathway-only credit use; actual offers and technical details remain open. [[academy-fqp-and-half-credit-expiry-controlled-amendment-v1.0|D-552]] governs. No implementation or test is authorised.

> **D-549 controlled amendment:** Invitation acceptance is valid before the 168-hour expiry and expired at/after it; programme years use the approved anniversary rule; eligible unused programme credit expires at the removed learner’s original same-programme expiry; Founder or Platform Super Admin may approve a special programme-access extension individually. Details, limitations and unresolved cases: [[academy-founder-clock-credit-and-exception-decisions-v1.0|D-549]]. [[academy-founder-solo-stage-review-timing-decision-v1.0|D-550]] governs optional external-review timing without waiving mandatory obligations or substantive safeguards.

## 1. Purpose, status and boundary

This Founder-approved v1.7 document records Academy authorization direction and its permission matrices for later engineering design. It incorporates the [[academy-authorization-amendment-proposal|Founder-approved amendment proposal]]; the prior v1.0 revision is retained in Git history. The approved content is locked; explicitly listed open decisions remain unresolved, and implementation has not been independently validated. It is not authorization to build, deploy, change databases or modify external systems. Academy development and infrastructure work remain paused.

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

### Persona identity and independent authority

Academy personas and any separately approved delegated agents are distinct non-human actors with human-approved purposes, charters and bounded authority. For each protected request, trusted controls independently assess the relevant actor, user, purpose, scope, relationship, entitlement and other required conditions. Reading, advising, requesting and acting are separately authorised. A handoff does not transfer authority; the receiving actor and each subsequent access or action are checked independently. Identity, credential and implementation choices remain subject to later design. These principles do not grant an individual persona access or a human role by implication.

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

B2C is Quintuple's direct learner relationship; B2B is an organisation-sponsored relationship. A person uses separate accounts and different email addresses for B2C and each B2B organisation. An organisation cannot access B2C or another organisation's accounts or records, and records are not merged or transferred. Shared programme content does not make learner records shared.

The recommended starting direction is pooled infrastructure with logical organisation isolation and cohort/assignment scopes. Hierarchical sub-tenancy and dedicated infrastructure are not approved launch requirements. The exact consumer tenant representation and isolation mechanisms are deferred to later architecture and verification. Pooling is not itself evidence of isolation.

### 2.3 Account and email separation

- One email may belong to only one Academy account, including B2C and B2B. A person sponsored by different organisations uses separate B2B accounts and different emails; no B2C/B2B or cross-organisation records are merged. Define the uniqueness enforcement for associated addresses, including pending or never-verified additions, without weakening these boundaries.
- An account can have up to two associated email addresses and one active/default at a time. Both may be verified; users can freely toggle between verified addresses while securely signed in without a new code for every ordinary switch. Define secure session and inactivity timing. Normal Academy messages go only to the active email.
- Organisation-controlled B2B policy decides whether a personal or secondary email can be added; the organisation must approve the addition. A personal email domain alone is not proof of personal or organisation ownership. The verified organisation owner approves policy and can delegate defined access. Routine re-verification of an already-approved secondary needs no new approval while that approval remains valid.
- An organisation may withdraw approval through an authorised process: notify the learner and prevent future use of that address for the sponsored account. Define how to handle withdrawal of an active or only accessible address fairly and securely. Do not retain sponsored-record access after removal merely to preserve certificates.

### 2.4 Addition, verification and expiry

1. To add B, send a code to active A; after the user enters A's code, the user may add B and B receives its own verification code. B2B organisation approval also applies. Record both proofs and define how long pending additions reserve an address; do not assume a never-verified address is eligible for invitations.
2. A secondary unused for 30 days loses verification. Qualifying use includes sign-in, recovery or another defined verification action; establish precise events, clocks and boundaries during specification. On switching from A to B, A becomes inactive and its 30-day period runs from its last qualifying use.
3. Show an in-app reminder five days before expiry and keep it active until re-verification. On expiry show a clear in-app notice and email the active address. An expired secondary cannot recover the account until re-verified.
4. During the **15-day post-expiry renewal period**, an already-verified B can receive a verification message directly at B for renewal. After the period, verify through active A first before B can be re-verified. The grace period is for renewal, not an extension of verified status. Define exact timing, re-verification initiation and approval handling.

### 2.5 Recovery and email replacement

- If active A is inaccessible and B is already verified and unexpired, a recovery code may be sent to inactive B; the user can recover and make B active. This is a narrow exception to normal active-only delivery. If no eligible verified email is accessible, the Founder directs the user to the relevant email provider or organisation; no alternative support override is assumed.
- After recovery through B, a secure session and additional verification through B are required to remove A; add and verify C under the appropriate rules, with organisation approval for B2B where applicable. Removing an address may allow its later use only after controlled release, and then only for a **new account** with no access to or transfer of the old account's information. Define privacy, retention and release controls.
- A person who loses B2B sponsorship keeps an independently retainable and verifiable earned certificate, without organisation learning-record access. Design identity verification and delivery independently of continued access to an organisation email.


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
| Suspend a platform administrator | ✓ | C | — | — | Founder or specifically authorised authority decides with recorded reason and review; Super Admin cannot suspend Founder. Delegation and safeguards remain to be defined. |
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
| Transfer organisation ownership | ✓ | — | — | — | Verification, recipient acceptance and audit. Owner can delegate access without transferring ownership; if truly unavailable, Quintuple verifies before a replacement decision. Recovery procedure remains open. |
| Appoint or remove Organisation Admin | ✓ | — | — | — | Owner only initially; no self-escalation. |
| Appoint or remove Coordinator | ✓ | ✓ | — | — | Delegated capabilities must be bounded. |
| Invite sponsored learners | ✓ | ✓ | C | — | Verified organisation and applicable payment approval; coordinator requires specific delegation. Invitation reserves an available learner seat with selected entitlements. |
| Create/manage cohorts and assign learners | ✓ | ✓ | C | — | Coordinator restricted to delegated scope. |
| Remove a learner from a programme | ✓ | ✓ | — | — | Credit is determined under §5; access ends under programme terms. |
| View approved organisation reports | ✓ | ✓ | C | — | Coordinator is limited to delegated reporting and scope. |
| Export approved reports | ✓ | C | C | — | Authorised approved fields and scope only; record the export. Delegation, retention and contract rules apply. |
| Approve organisation secondary-email policy | ✓ | — | — | — | Verified owner; any later delegation is controlled. Individual additions need authorised organisation approval. |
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
| View a submission and assess Applied Project / Professional Review | C | Assigned | Own | Faculty requires a separate approved assessor grant and assignment. |
| Record an assessment outcome | C | Assigned | — | Assigned work and approved rubric only. |
| Assess own submission | — | — | — | Prohibited even when multiple roles are held. |
| Correct an assessment outcome | — | C | — | Controlled correction or appeal; retain original evidence. Procedure remains open. |
| Issue or revoke a certificate | — | — | — | Quintuple-authorised process issues after human assessment and all programme requirements; correction or revocation requires controlled human review, recorded reason and appropriate notice. Specific issuing authority and procedures remain open. |
| View/retain an earned completion certificate | C | C | Own | Entitled learner or separately authorised role; B2B learner may retain it after removal. |

Quintuple approves faculty through its faculty development programme for relevant Applied Project and certification assessment responsibilities and assigns approved assessors to specific work. The Founder currently designs the curriculum and holds faculty and assessment responsibility. No completion certificate is issued for partial completion, including removal at 35%; the programme's completion and certification requirements must be met.

### 4.6 Entitlements, payment and seats

Entitlement is **not a role**. Access level (preview/full), funding source (individual purchase, organisation sponsorship, complimentary), programme scope, validity and lifecycle are distinct concepts. An administrative override is a controlled exception, not a permanent entitlement tier. The exact lifecycle and commercial terms are open.

| Action | F | SA | OP | OO | OA | OC | L | Boundary |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Access preview | — | — | — | — | — | — | Own | Subject to published preview policy. |
| Start B2C purchase | — | — | — | — | — | — | Own | Individual programme purchase, currently intended through Razorpay. |
| Activate paid access | — | C | C | — | — | — | — | Verified payment event or controlled reconciliation; never a client assertion alone. |
| Allocate available learner seat and programme entitlements | — | C | C | ✓ | ✓ | C | — | Within organisation and delegated scope, with valid programme entitlements or credits; platform staff only by controlled authority. |
| Accept sponsored invitation | — | — | — | — | — | — | Own | Separate B2B account and email; no transfer of B2C history. |
| Grant complimentary access | C | ✓ | C | — | — | — | — | Delegated policy limits, reason and validity. |
| Grant administrative override | C | C | — | — | — | — | — | Scoped, justified, time-bound and audited. |
| Suspend or revoke programme access | C | ✓ | C | C | C | — | — | Platform authority and organisation seat withdrawal are distinct processes; suspension is not removal or a credit event. |
| Restore suspended access | C | C | C | C | C | — | — | Authorised organisation owner/admin or Quintuple through controlled support, within scope and with recorded action. |
| View own entitlement status | — | — | — | — | — | — | Own | Programme and access status. |

Refunds, disputes, payment failure and manual reconciliation require separate policies. Payment integration and its implementation are not authorised by this document.

## 5. Sponsored-seat, invitation and entitlement rules

1. **Learner seats and entitlements:** one organisation learner-seat allocation may carry AG alone or AG + FDE programme entitlements. Show seat counts separately from programme entitlements. AG may be sold separately; FDE learner access is sold through the AG + FDE learner bundle, not standalone. For verified organisations each new request of up to 25 learner seats uses standard Razorpay rates, while more than 25 requires a custom quote; prior requests do not accumulate into the threshold. Prices remain undecided.
2. **Invitations:** an authorised organisation owner/admin or specifically delegated coordinator can invite after verification and applicable payment approval. One invitation reserves one seat with selected entitlements; it expires 168 elapsed hours after Academy issue/queue; acceptance is valid before, and expired at or after, that instant. Cancellation or expiry before acceptance releases the reservation. Reject invitation addresses already associated with an Academy account, including an inactive verified secondary and an expired-but-still-associated secondary; notify the organisation that a new email is needed without exposing private account details. Prevent duplicate pending invitations. Resend after expiry is a new invitation and reservation, subject to fresh availability, entitlement and email-eligibility checks, and has a new seven-day expiry.
3. **Removal:** if AG alone is removed, assess AG credit while the learner retains the same seat and FDE remains active. On removal of the last entitlement, end that learner's allocation and assess the removed programme's credit. An available allocation can be reassigned only with the required valid entitlements or credits. Organisation removal ends B2B account access under the source architecture, subject to independent earned-certificate retention and applicable legal rules.
4. **Credits:** programme-specific completed paid-content weights must be set before seat sale. On formal programme removal, 0–20% inclusive returns one full programme credit; >20–50% inclusive returns half; >50% returns none. Two otherwise eligible half credits of the same programme can combine only while both remain valid; each retains its own originating expiry. If one expires unused, the other remains a half until its own expiry (D-552). An AG or FDE credit may contribute to its eligible component of an AG + FDE learner bundle, but no credit by itself grants the other component or standalone FDE learner purchase/access. Unused credit expires at the removed learner’s original same-programme expiry. The same credit bands apply to eligible paid sponsored AG FQP and FDE FQP using their approved role-pathway weights (D-549/D-552); D-553 starts paid FQP on deliberate eligible candidate initiation and restricts FQP credits to their original role pathway. Specific offers, value, accounting and fractional purchase remain open. Show the organisation the programme, progress band and returned credit.
5. **Suspension:** an authorised organisation owner/admin, or Quintuple through controlled support, may restore a temporarily suspended learner. Show a suitable suspension status and next step. Suspension/restoration is not formal removal and alone does not trigger credit calculation. The one-year programme period does not automatically pause; original expiry remains unless Quintuple approves an exception. Disclose the policy before purchase.
6. **Progress and certificates:** specifically authorised Quintuple personnel may correct recorded progress on evidence, with reason and audit. Learners and organisations cannot directly change completion by default. All users, including B2C, should see programme weight and lesson names/short descriptions; define precisely what weight detail to display. Email verification remains required for programme information, and the first two lessons of each AG and FDE are free in text and prepared audio without an AI tutor. Formal completion and certificate status remain distinct from progress.
7. **Disputes:** payment or entitlement disputes go to Quintuple for documented review and an authorised decision, not automatic AI action. Refunds and related commercial terms remain open. Trusted payment confirmation remains necessary; a client claim is not enough.

## 6. AI governance boundary

The AI tutor supports individual learning within approved programme and governance boundaries. It cannot independently appoint roles, grant access, alter entitlements, override governance, assess outside approved processes or issue/revoke certificates merely because it recommends an action. Human responsibility, assessment process, audit evidence, AI data use and operational safeguards require further architecture and policy. No AI capability or control is claimed as implemented by this document.

Every denied persona request remains denied and is routed through Nex/Masterpod for Founder decision. Related automatic retries of the same request may be grouped while each event is retained; unrelated requests remain distinct. A Founder decision is specific to the request and cannot bypass privacy, learner approval, organisation boundaries or other mandatory controls; current authority and context are checked again before separately authorised execution. Define the distinction between actual denial, missing context and check failure without excluding actual denials from review. The existing controlled **human support exception** process remains separate and does not create a blanket persona grant.

## 7. Design implications for later verification

Before development resumes, the eventual design must demonstrate: separate B2C/B2B identity boundaries; organisation isolation; deny-by-default decisions across relevant access paths; assignment-limited faculty and assessor access; entitlement and seat controls; trusted payment confirmation; sensitive-data controls; and traceable privileged access and overrides. Tests must include negative and cross-boundary cases. These are desired outcomes, not a claim about existing infrastructure or a selection of products.

## 8. Safeguards and exceptions

- No self-grant of higher authority, entitlement override or emergency access.
- Privileged grants, revocations, policy changes, overrides and sensitive reads are recorded with actor, action, scope, time and reason where appropriate. An Auditor is read-only and can inspect approved access evidence independently.
- Strong authentication protects privileged roles and high-risk actions; implementation remains open.
- Founder emergency access requires a documented reason, limited scope and duration, and post-use review where feasible.
- Sensitive support access defaults to learner approval, with controlled exceptional grounds and minimum necessary scope. Specifically authorised Quintuple approval, a reason, limited duration and recording are required; precise grounds, process, notice and lawful basis need review.
- Faculty and assessor access is explicitly assigned and limited; disclose conflicts to Quintuple for review and reassignment where necessary. No one assesses their own submission. Detailed process remains to be defined.
- Do not infer that sponsor funding, a support ticket, an AI recommendation or an administrator title provides blanket access to private learner content.

## 9. Open decisions and reconciliation

The following remain open for later specification, controlled reconciliation or qualified review; approval of v1.1 does not settle them:

- Exact 30-day inactivity events, the 15-day renewal boundary/time zone, code expiry, security controls, concurrent changes and pending/never-verified email reservation.
- B2B approval permissions, withdrawal and loss of the only reachable address; owner verification and transfer; privacy-safe duplicate-invitation notices and race conditions.
- Certificate issue/revocation authorities, grounds, challenge, independent delivery and verification after loss of organisation email; formal assessment controls and retention.
- Programme-credit monetary valuation, different-expiry half-credit handling and bundle accounting; renewal, refund and other commercial terms; relevant programme weights before sale.
- Sensitive support legal basis, approval grounds and notice; privileged access and emergency policies; exact reporting fields, retention and privacy/legal review.
- Underlying identity, enforcement, isolation, payment and audit designs and tests. Source architectures and fresh specifications must be reconciled before development. The separate AG FQP study-gate amendment is outside this proposal.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial draft records Founder-agreed Academy authorization direction, role and permission matrices, identity boundaries, sponsored-seat rules, safeguards and open decisions. |
| v1.0 | 2026-11-23 | Founder reviewed and approved locking the architecture; open decisions remain open. |
| v1.1 | 2026-11-23 | Founder approved controlled amendment: separate multi-entitlement learner seats from programme credits; clarify email identity, verification, recovery and organisation authority; update invitation, suspension, progress, certificate and privileged access rules. Open implementation, commercial and legal details remain open. |
| v1.2 | 2026-11-23 | Incorporated Founder-approved persona identity, independent authority, handoff and denied-request reconciliation; previous v1.1 preserved. |

**D-549 — Special programme-access extension:** Founder or Platform Super Admin may approve an individual requested extension; preserve attributable reason and applicable checks. No automatic approval or other role grant.


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.3 | 2026-11-23 | Apply Founder D-549 rules and D-550 review-timing scope; preserve predecessor, unresolved details and applicable safeguards. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.4 | 2026-11-23 | Apply Founder-approved D-552 FQP applicability and individual half-credit expiry; preserve predecessor and outstanding detail. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.5 | 2026-11-23 | Apply D-553 paid FQP deliberate start and same-role-pathway credit restriction; preserve predecessor and remaining safeguards. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.6 | 2026-11-23 | Apply Founder-approved D-558 role-template, reporting and recommendation direction; preserve predecessor and existing authority boundaries. |
| v1.7 | 2026-12-20 | Consolidated the approved v1.6 content and earlier revision history under a stable unversioned filename. D-549, D-552, D-553 and D-558 amendments remain intact; no authorization decisions changed. |
