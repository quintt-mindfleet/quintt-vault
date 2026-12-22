---
title: "Quintuple Academy — Authorization Architecture Amendment Proposal"
type: vertical-kb
status: archived
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, legalpod, ethicspod, pmopod]
related:
  - "[[academy-authorization-architecture-v1.0-superseded-2026-11-23]]"
  - "[[academy-architecture-reconciliation-register-v0.1]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.1-superseded-2026-11-23]]"
  - "[[academy-user-experience-and-journeys-v0.1-superseded-2026-11-23]]"
  - "[[academy-governance-ethics-privacy-security-requirements-v0.1-superseded-2026-11-23]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/05_Decisions-and-Proposals/academy-authorization-amendment-proposal.md"
tags: [academy, authorization, architecture, amendment, draft]
---

# Academy — Authorization Architecture Amendment Proposal

> **Founder-approved proposal, archived after incorporation.** Incorporated into [[academy-authorization-architecture-v1.1-superseded-2026-11-23|Authorization Architecture v1.1]]; the original source is preserved as [[academy-authorization-architecture-v1.0-superseded-2026-11-23|Authorization Architecture v1.0]]. Approval does not settle explicitly open decisions or authorise development, implementation or external-system changes.

## 1. Purpose and preserved boundaries

The existing architecture is already Founder-approved and locked. Its governing model remains: default deny; authorisation requires valid identity, permission, scope, relationship, entitlement and relevant conditions; explicit restrictions override grants. Enforce on trusted paths. Keep separate B2C and B2B accounts and records, organisation isolation, assignment-limited faculty and assessor access, controlled sensitive support and no automatic AI grants or certification.

This proposal records **reviewed business directions and target amendments**, not a completed implementation or complete legal/security review. The [[academy-architecture-reconciliation-register-v0.1|approved starting register]] tracks known seat and credit conflicts. Decisions are recorded in [[academy-pmo-master-index-v0.1|PMO master index]] D-005–D-113. A later controlled amendment must reconcile the permission matrices and open-decisions list as well as narrative text; do not leave conflicting rules in place.

## 2. Proposed amendment map

| Existing source | Proposed change | Preserve / unresolved |
|---|---|---|
| §2.2 identity and isolation; §9 B2B lifecycle | Replace open cross-organisation account question with separate accounts for each sponsoring organisation and one Academy account per email. Add the approved primary/secondary email lifecycle in §3 below. | B2C and each B2B account stay separate; no account merge, personal-record transfer or sponsor access to private records. Define secure implementation, exception and privacy details before build. |
| §4.3 organisation permissions and §8 safeguards | Add owner-controlled secondary-email policy and approval; permit scoped delegation. Record organisation-owner access delegation and Quintuple verification if owner is truly unavailable. Owner appoints/removes organisation admins; coordinator invites only under specific delegated authority. | Delegation is not an automatic ownership transfer. Define exact delegated powers, identity evidence, recipient acceptance and audit. Organisation cannot appoint Quintuple faculty or assessors. |
| §4.1–4.2 privileged roles and §8 | Confirm Founder or specifically authorised authority may decide platform-admin suspension, with reason and review; high-risk policy change requires Founder approval, documented change and separate execution authorisation. Confirm learner approval is default for sensitive support, with specifically authorised, scoped, time-limited and recorded exceptions. | Existing rule: Super Admin cannot suspend Founder. Founder-only emergency access by default remains; no blanket content access or self-grant. Define exceptional grounds, notifications, legal basis, delegation and peer-admin safeguards. |
| §4.4 reports | Explicitly show approved programme information and scoped sponsor reports and exports; record authorised exports. | No raw assessment answers, ordinary private tutor chats or faculty notes to sponsors by default. Define fields, audit, retention, contracts and legal rights. General learner progress and B2B credit eligibility are different concepts. |
| §4.5 certificates and §9 | Certificate issuance uses Quintuple's authorised process after approved human assessor decision and confirmation of all programme requirements. Correction/revocation requires controlled Quintuple human review, a recorded reason and appropriate notice. | Define issuing/revocation authority, grounds, challenges, independent verification and delivery, including after sponsorship ends. Faculty qualification or assessor assignment does not itself grant issuing authority; no AI-issued qualification. |
| §4.6 entitlements and §5 | Replace programme-specific **seat allocation** model with one learner-seat allocation carrying one or more programme entitlements; preserve **programme-specific credits**. Incorporate §4 below and update all affected matrix labels. | Price, credit valuation and transaction mechanics stay open; no allocation alone confers entitlement. The 25-seat threshold counts learner seats per new request. |
| §5 invitation and removal | Set invitations to expire after seven days and release reservations on cancellation/expiry before acceptance; integrate duplicate and resend rules. Separate temporary suspension from removal and credit. | Exact timestamp, concurrent reservation, notices, legal and commercial details need specification. Reassignment needs valid programme entitlements/credits. |
| §9 open decisions | Mark decisions resolved only to the extent explicitly agreed; keep unresolved details listed in §5. | Do not turn open legal, operational, engineering or commercial matters into approved facts. Review all cross-references when a controlled revision is prepared. |

## 3. Proposed account, email and recovery rules

### 3.1 Account separation

- One email may belong to only one Academy account, including B2C and B2B. A person sponsored by different organisations uses separate B2B accounts and different emails; no B2C/B2B or cross-organisation records are merged. Define the uniqueness enforcement for associated addresses, including pending or never-verified additions, without weakening these boundaries.
- An account can have up to two associated email addresses and one active/default at a time. Both may be verified; users can freely toggle between verified addresses while securely signed in without a new code for every ordinary switch. Define secure session and inactivity timing. Normal Academy messages go only to the active email.
- Organisation-controlled B2B policy decides whether a personal or secondary email can be added; the organisation must approve the addition. A personal email domain alone is not proof of personal or organisation ownership. The verified organisation owner approves policy and can delegate defined access. Routine re-verification of an already-approved secondary needs no new approval while that approval remains valid.
- An organisation may withdraw approval through an authorised process: notify the learner and prevent future use of that address for the sponsored account. Define how to handle withdrawal of an active or only accessible address fairly and securely. Do not retain sponsored-record access after removal merely to preserve certificates.

### 3.2 Addition, verification and expiry

1. To add B, send a code to active A; after the user enters A's code, the user may add B and B receives its own verification code. B2B organisation approval also applies. Record both proofs and define how long pending additions reserve an address; do not assume a never-verified address is eligible for invitations.
2. A secondary unused for 30 days loses verification. Qualifying use includes sign-in, recovery or another defined verification action; establish precise events, clocks and boundaries during specification. On switching from A to B, A becomes inactive and its 30-day period runs from its last qualifying use.
3. Show an in-app reminder five days before expiry and keep it active until re-verification. On expiry show a clear in-app notice and email the active address. An expired secondary cannot recover the account until re-verified.
4. During the **15-day post-expiry renewal period**, an already-verified B can receive a verification message directly at B for renewal. After the period, verify through active A first before B can be re-verified. The grace period is for renewal, not an extension of verified status. Define exact timing, re-verification initiation and approval handling.

### 3.3 Recovery and email replacement

- If active A is inaccessible and B is already verified and unexpired, a recovery code may be sent to inactive B; the user can recover and make B active. This is a narrow exception to normal active-only delivery. If no eligible verified email is accessible, the Founder directs the user to the relevant email provider or organisation; no alternative support override is assumed.
- After recovery through B, a secure session and additional verification through B are required to remove A; add and verify C under the appropriate rules, with organisation approval for B2B where applicable. Removing an address may allow its later use only after controlled release, and then only for a **new account** with no access to or transfer of the old account's information. Define privacy, retention and release controls.
- A person who loses B2B sponsorship keeps an independently retainable and verifiable earned certificate, without organisation learning-record access. Design identity verification and delivery independently of continued access to an organisation email.

## 4. Proposed seats, invitations, entitlement and progress rules

1. **Learner seats and entitlements:** one organisation learner-seat allocation may carry AG alone or AG + FDE programme entitlements. Show seat counts separately from programme entitlements. AG may be sold separately; FDE learner access is sold through the AG + FDE learner bundle, not standalone. For verified organisations each new request of up to 25 learner seats uses standard Razorpay rates, while more than 25 requires a custom quote; prior requests do not accumulate into the threshold. Prices remain undecided.
2. **Invitations:** an authorised organisation owner/admin or specifically delegated coordinator can invite after verification and applicable payment approval. One invitation reserves one seat with selected entitlements; it expires after seven days. Cancellation or expiry before acceptance releases the reservation. Reject invitation addresses already associated with an Academy account, including an inactive verified secondary and an expired-but-still-associated secondary; notify the organisation that a new email is needed without exposing private account details. Prevent duplicate pending invitations. Resend after expiry is a new invitation and reservation, subject to fresh availability, entitlement and email-eligibility checks, and has a new seven-day expiry.
3. **Removal:** if AG alone is removed, assess AG credit while the learner retains the same seat and FDE remains active. On removal of the last entitlement, end that learner's allocation and assess the removed programme's credit. An available allocation can be reassigned only with the required valid entitlements or credits. Organisation removal ends B2B account access under the source architecture, subject to independent earned-certificate retention and applicable legal rules.
4. **Credits:** programme-specific completed paid-content weights must be set before seat sale. On formal programme removal, 0–20% inclusive returns one full programme credit; >20–50% inclusive returns half; >50% returns none. Two half credits of the same programme can combine. An AG or FDE credit may contribute to its eligible component of an AG + FDE learner bundle, but no credit by itself grants the other component or standalone FDE learner purchase/access. Value, validity, accounting and purchase of fractional credits remain open. Show the organisation the programme, progress band and returned credit.
5. **Suspension:** an authorised organisation owner/admin, or Quintuple through controlled support, may restore a temporarily suspended learner. Show a suitable suspension status and next step. Suspension/restoration is not formal removal and alone does not trigger credit calculation. The one-year programme period does not automatically pause; original expiry remains unless Quintuple approves an exception. Disclose the policy before purchase.
6. **Progress and certificates:** specifically authorised Quintuple personnel may correct recorded progress on evidence, with reason and audit. Learners and organisations cannot directly change completion by default. All users, including B2C, should see programme weight and lesson names/short descriptions; define precisely what weight detail to display. Email verification remains required for programme information, and the first two lessons of each AG and FDE are free in text and prepared audio without an AI tutor. Formal completion and certificate status remain distinct from progress.
7. **Disputes:** payment or entitlement disputes go to Quintuple for documented review and an authorised decision, not automatic AI action. Refunds and related commercial terms remain open. Trusted payment confirmation remains necessary; a client claim is not enough.

## 5. Remaining open decisions and dependencies

The following need later specification or qualified review and are **not** resolved merely by approving this proposal:

- Exact 30-day inactivity events, the 15-day renewal boundary/time zone, code expiry, security controls, concurrent changes and pending/never-verified email reservation.
- B2B approval permissions, withdrawal and loss of the only reachable address; owner verification and transfer; privacy-safe duplicate-invitation notices and race conditions.
- Certificate issue/revocation authorities, grounds, challenge, independent delivery and verification after loss of organisation email; formal assessment controls and retention.
- Programme-credit monetary valuation, validity and bundle accounting; renewal, refund and other commercial terms; relevant programme weights before sale.
- Sensitive support legal basis, approval grounds and notice; privileged access and emergency policies; exact reporting fields, retention and privacy/legal review.
- Underlying identity, enforcement, isolation, payment and audit designs and tests. Source architectures and fresh specifications must be reconciled before development. The separate AG FQP study-gate amendment is outside this proposal.

## 6. Review and controlled next step

Founder review should confirm whether the **proposed direction and source changes** above are suitable, or request corrections. Any approval must be recorded before preparing and applying the corresponding controlled revision to the locked architecture; preserve historical evidence and update affected matrices, open decisions, cross-references and PMO status. The amendment is not itself a decision to open development or deploy. After authorization is reconciled and approved, revisit the other locked Academy architectures before inventorying new fresh-build architectures.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-specific authorization amendment proposal from Founder-directed seat, email, role, access and assessment decisions. |
| v0.1 | 2026-11-23 | Founder approved proposal; archived after incorporation in Authorization Architecture v1.1. |
