---
title: "Academy — Level 4 foundation and first bulk design batch"
version: "1.0"
status: locked
supersedes: "[[academy-level4-foundation-and-first-bulk-design-batch]]"
---

# Level 4: working model and first bulk design batch


> **Founder-approved working extraction (D-527), at its stated scope.** Open design questions and proposed structures remain open; approval does not approve SQL, new grants, implementation, tests or release. The earlier draft is preserved.

## Purpose and authority

The Founder approved the proposed Level 4 working model and order: use existing Level 1–3 sources, consolidate and extract the design in connected bulk batches, begin with identity and organisation boundaries, and continue domain by domain. The Founder deferred onboarding to the separate frontend/product-experience discussion: a user-specific experience with a part after sign-up and another when someone makes a payment is their direction for that future discussion, not an approved set of fields, screens, mandatory steps or processing rules. Do not create onboarding requirements or assumptions from this batch.

The 184 covered groups are a working Level 3 baseline, not exhaustive atomic coverage. Communications specifications remain draft; data/contract designs are approved only at their stated scope. Where an action exposes a real missing detail, document it and resolve it at the right level; do not re-audit covered groups or silently change a locked source. ADRs or controlled successors may record appropriate later changes; they do not bypass authorisation or legal and security review. This working extraction is not a decision to approve new schema, policies, contracts, development or release.

Existing Level 4 usage includes cross-cutting safety, governance, privacy, observability, traceability and evaluation; this working model brings those together with data and contract detail without renaming the architecture. See [[academy-foundation-l2-l4-trace-index|foundation trace]] and [[academy-level3-scope-status-report-v0.1|Level 3 status]].

## Delivery model

For each domain use the current approved source, extract candidate records and relationships, operation boundaries, actor/scope checks, failure paths, lifecycle and unexecuted verification scenarios. Identify genuine unresolved choices separately; don't prescribe a new component simply because detail is missing. Work in substantial batches and group consequential Founder questions. Target order: (1) shared identity/organisation; (2) entitlement/payment; (3) content/learning; (4) assessment/qualification; (5) persona/safety; (6) cross-domain reconciliation including communications. Onboarding is outside this batch and deferred, not presumed complete.

## Batch 1 — shared identity and organisation foundations

**Read with:** [[academy-data-dictionary-identity-organisation|identity logical dictionary]], [[academy-data-design-identity-organisation|identity data proposal]], [[academy-contract-design-identity-policy|identity contracts]], [[academy-identity-account-access-detailed-specification|identity specification]], [[academy-organisation-programme-entitlement-detailed-specification|organisation specification]], [[academy-authorization-architecture|authorisation architecture]], [[academy-postgresql-enforcement-policy-design|enforcement policy design]], and [[academy-developer-design-shared-conventions|shared conventions]]. Source rules govern; names and types below are existing candidate designs, not approved executable tables.

### 1. Candidate records and relationships

| Candidate | Purpose and relationship | Boundary / unresolved design |
|---|---|---|
| `account` | Direct account or sponsored account; sponsored account references an organisation, direct account does not. | The same person does not acquire access to one account through another. Candidate account identifier is not itself proof of authority. B2C tenant representation and operational states remain open. |
| `organisation` and `org_verification` | Organisation and its review request/decision; verification references the organisation and an authorised reviewer. | Verification is not an individual's permission. Evidence is restricted and minimum necessary; no automatically required PAN/GST. Verification is not automatic after an elapsed service target. |
| `role_assignment` | Attributed actor, role, applicable account/organisation/scope and effective period. | Independently validate relationship, current scope and delegated authority. Role alone does not grant an entitlement; overlapping roles, ownership and revocation mechanics need design. |
| `address_association` | Associates an address with one account and its active/verification state. | Source proposes globally unique associated address, maximum two associated addresses and one active. Association is not access to historical data on release. Atomic enforcement and canonicalisation are not settled. |
| `address_proof` | Proof phase and state linked to the account and, where applicable, address. | Verify current A first before sending proof to B; organisation approval where applicable. Do not put plaintext codes in traces. Code protection, attempts and expiry are unresolved. |
| `account_request` | A scoped correction, deletion or address-release request and relevant decision. | Authenticate and route for appropriate authorised human review. No automatic erasure of required records or automatic release. Retention and legal basis require review. |

References between these candidates do not grant reading or changing the referenced record. Existing proposals specify candidate types and keys, but no exhaustive field inventory, production schema, SQL or provider choice follows from this table. Actor identity and trusted service identity must be independently established; the proposed references do not determine their final implementation.

### 2. Operations and failure cases

The payloads, results and details are in the cited identity and organisation contract designs. This table connects their requirements; it does not introduce new grants or settle protocol design.

| Flow / existing operation | Required boundary and resulting fact | Failure and candidate verification — not executed |
|---|---|---|
| `context.establish` | Authenticate the actual actor; independently validate account, organisation and current applicable role. Context is not continuing authority for later actions. | Forged account or revoked assignment cannot establish protected access; distinguish a check outage from a denial and never allow because facts are unavailable. |
| `policy.evaluate` | Evaluate the specific action, actual actor, scope, purpose, current restrictions and other applicable conditions. | A role name or client-supplied organisation does not override an action-specific condition; missing required facts fail safely. |
| `address.add.begin` and `address.verify` | Proof of active A precedes sending proof to B; applicable organisation approval and B proof are separate checks. | Wrong/expired/reused proof or association conflict must not create an association; generic responses must avoid account enumeration. Test concurrent claims and the account limit. |
| `address.switch` | Signed-in user selects an already verified eligible associated address; maintain one active address. | Expired, unverified or revoked address cannot become active; concurrent switches cannot leave inconsistent active state. |
| `address.recover` | Verify previously verified, unexpired secondary and applicable conditions. | Expired secondary cannot recover; no support override is assumed. Additional check before removing A remains to be specified. |
| `role.change` | Authorised owner and applicable scope/restrictions checked for grant or revocation; record attribution. | Deny forged scope or unauthorised actor; stale assignments cannot continue granting access. Ownership replacement and concurrency remain open. |
| `organisation.submit_verification` | Eligible registrant submits a request; an authorised human decision is separate from receipt. | Pending evidence or elapsed time must not become verified automatically. Protect evidence from unrelated actors. |
| Correction, deletion and address release | Route a verified, scoped request to authorised handling under current rules. | Do not assume automatic approval, unrestricted support access, transfer of history or erasure of records subject to separate obligations. Define the exact operation and decision routes before build. |

For source-specified address lifecycle and exceptions, use the identity specification and design rather than deriving timings from this summary. In particular, pending address reservation, canonicalisation, boundary clocks, proof expiry/attempt limits and the active/only-address organisation withdrawal case remain unresolved. Avoid inventing values or an exception route.

### 3. Cross-cutting enforcement and lifecycle

- **Current context:** check actual actor, account, organisation, assignment, action and purpose at the relevant boundary; client-claimed identifiers or an earlier decision do not establish current authority. Reset and re-establish context across pooled connections, background jobs and handoffs; design revocation and races explicitly.
- **Independent boundaries:** the PostgreSQL policy design requires independently enforced protections where applicable; file/audio storage, tools, services and provider processing need their own checks. Table owner, administrative and privileged paths need explicit review, not an assumption that ordinary row policies cover them.
- **Failure and trace:** do not grant access when required checks fail or are unavailable. Apply the applicable actual persona-denial routing and required trace-failure rules; do not treat all outages as persona denials. Audit access and corrections remain separately authorised; ordinary roles do not edit history, while traceable authorised correction and separately lawful disposal remain possible.
- **Lifecycle:** map each actual field to purpose, authorised users, correction, retention, legal basis and disposal before implementation. Existing proposals do not settle retention periods or justify collecting extra personal information. Onboarding-specific data is deferred.

**Candidate checks, not results:** EP-T01–03 and EP-T11–12 cover separate accounts, forged/stale context, cross-organisation and privileged paths. The identity specification's IA-T01, IA-T06–12 and IA-T16 cover selected account/address paths. Add operation-specific positive, negative, concurrency, outage and recovery scenarios when the exact design is ready; none have been executed here.

### 4. Items needing further design or decision

| Item | Next design work; not an assumed decision |
|---|---|
| Trusted actor and context | Define trusted actor/service representation, fresh context, revocation, transaction boundaries, privileged/bypass paths and independent non-database enforcement. |
| Address identity and concurrency | Define canonicalisation and pending reservation policy, atomic limits, verification clocks, proof security and non-enumerating behaviour. |
| Ownership and recovery exceptions | Define safe handling for active/only address withdrawal and ownership replacement without inventing a support override. |
| Lifecycle and legal review | Determine purpose, access, lawful basis, retention, correction and disposal for actual data and evidence; engage qualified review. |
| Physical design and contracts | Resolve actual record mapping, constraints, protocol, idempotency, failure semantics and policy implementation only after current source and domain needs are reconciled. |
| Communications | Connect required notices and failure messages to current communications drafts; those drafts are not approved by this batch. |

These are design dependencies, not a request to re-approve the 184 groups. Bundle genuine business/authority decisions for Founder review once alternatives and implications are clear; technical choices and expert reviews should be identified rather than presented as previously approved.

## Parallel extraction — remaining domain handoffs

This is a starting map for the next bulk design work, not a claim of domain completion or exhaustive source review. Each cited record and operation is an existing candidate whose complete conditions remain in its source.

| Domain | Existing candidate records and operations | Essential cross-domain boundary / next extraction |
|---|---|---|
| Entitlement/payment | `invitation`, `seat_allocation`, `programme_entitlement`, `payment_record`, `payment_attempt`; `invitation.issue`, `invitation.accept`, `payment.confirm`, `programme.start`, `entitlement.remove`. [[academy-data-design-entitlement-payment|Data]] · [[academy-contract-design-organisation-payment|contracts]] | Organisation and account authority, payment verification and entitlement are distinct; no client claim alone activates access. Extract reservation, expiry, assignment, concurrency, uncertainty and removal/credit cases. |
| Content/learning | `programme_version`, `lesson_version`, `script_version`, `audio_revision`, `learning_progress`, `learning_preference`; `lesson.access`, `content.retrieve`, `progress.record`. [[academy-data-design-content-learning|Data]] · [[academy-contract-design-learning-assessment|contracts]] | Approved version, published content, scoped access and learner progress are distinct; preserve fixed sequence and applicable preview. Extract asset access, corrections, accessibility and preference boundaries. |
| Assessment/qualification | `assessment_case`, `submission`, `review_assignment`, `assessment_decision`, `certificate`, `challenge`; `assessment.submit`, `assessment.decide`, `certificate.issue_or_challenge`. [[academy-data-design-assessment-qualification|Data]] · [[academy-contract-design-learning-assessment|contracts]] | Formal evidence and human decision are distinct from practice and AI input; check current authorised assignment and conflict. Reconcile AG/FDE standards including [[fde-independent-human-decision-standards|D-526 FDE standard]] and restricted evidence. |
| Persona/safety | `persona_charter`, `task_request`, `handoff`, `trace_event`, `denial_event`, `denial_review`, `support_request`, `safety_pause`; `persona.task`, `persona.handoff`, `denial.capture`, `safety.pause`, `tool.execute`. [[academy-data-design-persona-safety|Data]] · [[academy-contract-design-persona-safety|contracts]] | Charter and sender authority do not grant recipient/tool access; each actual persona denial follows applicable Founder review. Extract scope, evidence minimisation, pause/restart and non-database boundaries. |

## Next batch and acceptance boundary

Continue with entitlement/payment and learning/content in one connected batch, alongside deeper identity operation/resource mapping where needed. Then assessment and persona/safety, followed by cross-domain reconciliation. Use current material and later controlled successors, not just older physical proposals; resolve genuine conflicts rather than implying automatic equivalence. Bring substantive Founder choices together with options and impacts. A complete Level 4 baseline requires review of actual coverage, remaining decisions and dependencies; this starting batch neither declares completion nor authorises implementation, test execution or release.


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier working-tree revisions in this topic family were removed after comparison; their prior contents remain available in Git history. Filename consolidation does not change the recorded decision, approval scope, or authority.
