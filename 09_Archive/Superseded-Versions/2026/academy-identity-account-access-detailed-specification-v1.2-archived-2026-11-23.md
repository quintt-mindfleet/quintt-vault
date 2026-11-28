---
title: "Academy — Identity, Accounts and Access Detailed Specification"
type: vertical-kb
status: locked
version: v1.2
supersedes: "[[academy-identity-account-access-detailed-specification-v1.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-sys-01-identity-access-architecture-v1.0]]", "[[academy-sys-03-learner-organisation-architecture-v1.0]]", "[[academy-sys-01-identity-access-specification-v1.0]]", "[[academy-pmo-decision-register-v0.1]]", "[[academy-authoring-completeness-and-readiness-register-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-identity-account-access-detailed-specification-v1.2.md"
tags: [academy, specification, identity, authorization, traceability, locked]
---

# Academy — Identity, Accounts and Access Detailed Specification

> **Founder-approved initial detailed specification; not build-ready and not an amendment to locked sources.** This is the first detailed authoring group: SYS-01/CMP-01–03, with the SYS-03 account, organisation and invitation interfaces (CMP-04–05). Later groups will own full organisation operations, seats and entitlement accounting, payments, personas and support. Locked [[academy-authorization-architecture-v1.2|Authorization Architecture]] and later controlled amendments govern over this synthesis. Numbered requirements are approved as the initial detailed expression of source rules; candidate tests remain unexecuted and no implementation is claimed. Trace covers the selected rows cited below, not the entire decision register.

## 1. Purpose, scope and vocabulary

The system must establish who or what is acting, which account and organisation context applies, and whether the requested operation is allowed **now**. Identity is not permission. A grant is never assumed from payment, a title, a browser claim, a persona instruction or an AI model response. See Authorization §§2–4, 6, 8 and [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] §§2–6.

- **Person** is a human; an **Academy account** is a distinct direct B2C or organisation-sponsored B2B relationship. A person can have multiple accounts, each with different emails. No account data or history is merged or transferred automatically.
- **Address association** belongs to one Academy account at a time; an account has at most two associated addresses and one active/default. An inactive address can be verified or expired; inactive does not mean automatically available to another account. Handling of pending or never-verified associations needs a precise rule.
- **Actor** can be a human, persona, separately approved delegated agent or technical service. A persona, its model, its credentials, its requesting human and its service are not interchangeable identities.
- **Context** is the verified account, current organisation/cohort/assignment, purpose, resource and action relevant to the request. Context selection is not evidence of permission.
- **Allow**, **deny**, **missing context** and **check unavailable** must be distinguishable. The latter two block the affected protected action but must not conceal an actual persona denial from Founder review. Exact event/queue design is open.

## 2. Detailed requirements and source trace

Requirements reference selected decision IDs in the authoritative [[academy-pmo-master-index-v0.1|Master Index]]; all are additionally subject to Authorization v1.2 and current source documents. D-087, D-093, D-094, D-098 and D-101 include earlier or refined wording: use the later clarification rather than treating both as independent active rules. Candidate tests are in §5.

| ID | Requirement / governing decision | Primary component; candidate checks | Remaining detail / dependency |
|---|---|---|---|
| IA-01 | Maintain separate direct and each sponsored account; different addresses are required. Never merge or transfer direct/sponsored or cross-organisation histories by implication. One associated address belongs to only one account. **D-088**, Authorization §§2.2–2.3. | CMP-01, 04, 03; IA-T01, T02 | Define canonicalisation and concurrency without weakening uniqueness; pending/never-verified reservation unresolved. |
| IA-02 | Email verification is required to view Academy/product and programme information or begin the first two lessons of AG or FDE. Free lessons contain written text and prepared English audio, without teaching Tutor. **D-007**, Authorization §5.6. | CMP-01, 04; IA-T03 | Exact sign-up/onboarding order and accessibility not settled; public information outside the specified Academy boundary requires source review. |
| IA-03 | A person can have separate authorised roles but each active role context is restricted to its current scope. A role alone, or an organisation paying, does not grant unrelated access; assignments and current entitlement also matter. **D-056**, Authorization §§2–4. | CMP-03, 04; IA-T04 | Specify context selection, session freshness and trusted propagation; no automatic role grants. |
| IA-04 | Up to two associated addresses, one active; a securely signed-in user may switch between already verified addresses without a new code for each ordinary toggle. Ordinary email goes only to the active address, except explicitly approved verification and recovery flows. **D-091**, **D-095**, **D-101–102**, Authorization §§2.3–2.5. | CMP-01; IA-T05 | Define secure session and exact qualifying-use/time rules; switching is not new-address addition or recovery. |
| IA-05 | For first addition of secondary B, verify active A first; only after A's code is entered may B be added and receive its own code. B2B organisation approval is required for a new secondary. **D-092**, **D-099**, **D-104**, Authorization §§2.3–2.4. | CMP-01, 04; IA-T06 | Define code lifetime, attempts, reservation, approval order, concurrent changes and protections against address enumeration. |
| IA-06 | An unused secondary loses verification after 30 days; qualifying use includes sign-in, recovery or another defined verification action. Show an in-app reminder five days beforehand until re-verification; on expiry show an in-app notice and notify active address. **D-091**, **D-095–096**, **D-102**, Authorization §2.4. | CMP-01, 23; IA-T07 | Exact event definitions, deadline, timezone and delivery failures remain open. A's clock after a switch runs from A's last qualifying use. |
| IA-07 | During the 15-day post-expiry renewal period, a previously verified secondary may receive a direct verification message. After that period verification must first occur through active A. Expiry is not extended by the renewal period; expired B cannot recover an account until re-verified. **D-096**, **D-098**, **D-100**, Authorization §2.4. | CMP-01, 23; IA-T08 | Define inclusive/exclusive deadline and time basis; do not invent a boundary. |
| IA-08 | If A is inaccessible, an already-verified, unexpired inactive B may receive a recovery code and become active. After B recovery, removing A requires a secure session and additional verification through B; adding C follows the new-secondary flow. If no eligible verified route is accessible, refer to the email provider or organisation; no support override assumed. **D-091**, **D-096**, **D-101**, Authorization §2.5. | CMP-01, 04; IA-T09, T10 | Secure-session and extra-verification methods, B2B approval and safe user messaging need detailed design. |
| IA-09 | A verified organisation owner controls secondary-email policy and controlled delegation. Routine re-verification requires no new organisation approval while existing approval is valid. Authorised withdrawal must notify the learner and prevent future use of that address on the sponsored account. **D-092**, **D-104**, **D-106**, Authorization §2.3. | CMP-04, 01; IA-T11 | Handling of an active or only accessible withdrawn address and ownership/delegation process remain unresolved. |
| IA-10 | A removed address may be used later only after a controlled release and only for a new account; it must not enable access to or transfer the old account's information. **D-103**, Authorization §2.5. | CMP-01, 04; IA-T12 | Define release authority, proof, legal retention and abuse protections. No automatic release period approved. |
| IA-11 | Verify organisation and registrant authority before paid organisation actions and invitations. Before verification, organisation may explore free access, subject to email verification. Review clock begins after required information is submitted; use the published working calendar, notify on delay or missing information, and do not auto-approve. **D-006–007**, **D-016**, **D-049**, Authorization §5. | CMP-04, 05; IA-T13 | 24 working hours is a Founder-directed timeline, not a proven service level; evidence, calendar, pause and capacity remain open. PAN/GST is not universally mandatory. |
| IA-12 | Reject invitation emails already associated with an Academy account, including inactive verified or expired-but-associated secondaries; explain a new email is needed without exposing private account details. Prevent duplicate pending invitations. **D-097**, **D-105**, Authorization §5.2. | CMP-05, 01; IA-T14 | Exact treatment of never-verified pending address association, duplicate scope and atomicity require specification. |
| IA-13 | Only authorised organisation owner/admin or specifically delegated coordinator may invite, subject to verification and applicable payment, seat and entitlement conditions. Invitation reserves one seat for selected entitlements for seven days; cancellation or expiry before acceptance releases it. Resend after expiry is a new invitation/reservation after fresh checks. **D-009**, **D-050**, **D-109**, **D-112**, Authorization §5.2. | CMP-05, 07; IA-T15 | Exact timestamp, concurrency, cancellation and payment verification contracts need SYS-03/04/10 detailed work. |
| IA-14 | Verified organisation owner appoints/removes organisation administrators; admins do not appoint peers by default. Owner may delegate defined access; replacement when owner unavailable requires Quintuple verification and a separate decision, not automatic transfer. **D-106–107**, Authorization §§3–4. | CMP-04, 03; IA-T16 | Define scoped delegation, notice, identity proof, approval and audit. |
| IA-15 | Default deny, explicit restriction overrides a grant; assess actual actor, requested action/resource, purpose, scope, current role, relationship, entitlement and required conditions independently at each protected boundary. Revoke or expiry stops affected authorisation. Persona read/advice/request/action and each handoff require independent authority. **D-068**, **D-335**, **D-344**, **D-357**, Authorization §§2, 6–8; Persona Foundation §§3, 5. | CMP-03, 02, 12; IA-T17, T18 | Data, tool, service, file and policy enforcement designs and system-specific matrices remain to be authored. PostgreSQL must enforce applicable policies on protected data held there. |
| IA-16 | Actual denied persona requests stay denied and go via Nex/Masterpod for Founder decision. Related retries may be grouped without losing events; unrelated requests stay distinct. A request-specific approval does not bypass current privacy, consent, organisation or other conditions; separately authorised execution rechecks them. **D-341**, **D-344**, Authorization §6. | CMP-03, 12, 19, 20; IA-T19 | Define denial vs missing context/check outage, urgency and queue recovery without suppressing actual denials; full queue specification belongs to SYS-02/08/09. |
| IA-17 | Privileged and sensitive access uses independent scope checks, required stronger authentication and recorded reasons where appropriate; sensitive support defaults to learner approval with specifically authorised, limited and recorded exceptions. No self-grant; Founder emergency access is limited, documented and reviewed where feasible. **D-043**, **D-066**, **D-068**, **D-089**, **D-108**, Authorization §8. | CMP-03, 18, 20; IA-T20 | Exact auth strength, lawful basis, exception grounds, notice, time limit, review and audit access require qualified review and detailed policy. |
| IA-18 | Account correction/deletion is requested through Quintuple, with identity verification and review of retention and sponsored-record boundaries before action; no automatic deletion or blanket indefinite retention. **D-028**, **D-041**, **D-063**, Authorization §§2, 8. | CMP-04, 18; IA-T21 | Applicable rights, legal basis, retention, notice and procedures are unresolved; separate accounts and independently retainable earned certificates remain protected. |
| IA-19 | A guided onboarding wizard is the first experience after sign-up for every user; the relevant personalised home follows on sign-in. Guide users towards relevant recommendations and meaningful personalisation. **D-045**, OG-01. | CMP-01/04/26; IA-T22 | Decide information, purpose, necessity and use only after full requirements are captured; define role paths, applicable verification ordering, accessibility and continuation. Do not invent mandatory fields, completion rules or consent. Preserve separate accounts and current verification boundaries. |
| IA-20 | Provide a route to correct onboarding information: straightforward edits where permitted and Quintuple review where identity, verification or records require it. Explain recommendations concisely and allow exploration of other eligible options. **D-060**, OG-02. | CMP-04/18/26; IA-T23 | Define permitted edits, evidence, review and notification after fields are agreed. Recommendations cannot bypass eligibility or alter the fixed programme sequence; correction is not permission to merge accounts. |
| IA-21 | Collect only suitable verification evidence necessary for the relevant decision; restrict access and determine retention and deletion rules before use, including suitable alternatives. **D-070**, OG-10. | CMP-01/04/03; IA-T24 | Qualified privacy/legal review, suitable alternatives, evidence handling and retention remain open; no universal document mandate. Preserve existing email and organisation verification requirements and recovery boundaries. |

## 3. Proposed state and transition model for review

This is a **conceptual model**, not a database schema, exact protocol or approval of extra policy. Approved source rules above prevail.

| Subject | Distinct facts to represent, not necessarily one status field | Transition / guard |
|---|---|---|
| Account | Relationship type and scope; current status; one active address; authorised roles/assignments. | No role or account transition may merge histories; suspend/revoke only by authorised actor. Authentication state and entitlement are distinct. |
| Email association | Linked account; active/inactive; verification state; last qualifying use; validity of B2B approval if relevant; removal/release state. | Addition requires both proofs and applicable organisation approval; toggles require verified address and secure session; expired secondary is not eligible for recovery. Removed address remains unavailable for reuse until controlled release. Pending state reservation is open. |
| Organisation | Registrant identity and evidence; verified/unverified; current owner and delegations. | Required information starts the working-hour review direction; approval requires Quintuple verification, never a timeout. Owner delegation and replacement are distinct. |
| Invitation | Organisation, invited address, selected entitlements, reservation, issued time, acceptance/cancellation/expiry, actor and outcome. | Authorised issuance after checks reserves; acceptance creates/accesses a separate B2B context under approved rules; cancellation/expiry before acceptance releases. Resend is new, not resurrection of an expired invitation. |
| Access decision | Actor and on-behalf-of context, action/resource, purpose, scope, current facts, result, minimal trace correlation. | Allow only when all applicable checks pass; deny or unavailable checks do not become allow. A persona denial creates the required Nex/Founder review, not a self-grant. |

## 4. Interface responsibilities and failures

| Interaction | Input needed conceptually | Result and safety boundary |
|---|---|---|
| Human sign-in → context | Verified sign-in evidence, selected account/role | Establish identity and selected context; never imply entitlement. Prevent unrelated account/organisation access. Session and recovery protocols remain open. |
| SYS-03 → SYS-01 | Current organisation verification, membership, delegation and account context | Treat current facts as inputs to an independent access decision; stale, missing or contradictory facts must not allow protected work. |
| SYS-04 → protected operation | Current programme, entitlement and eligibility facts | Access check is for the relevant operation; expiry affects entitlement-dependent capability, not independently authorised certificates or human support. |
| SYS-02 persona/agent → service, data or tool | Attributable actor, initiating user if relevant, purpose, task, scope, requested operation | Receiver independently checks actor and target action. A handoff does not carry permissions. Models do not receive unrestricted credentials. |
| Identity/permission or required trace unavailable | Affected request and safe status | Block affected protected interaction, communicate safely and offer separately authorised human support; no approved automatic bypass. Distinguish an actual denial and preserve its review route. |
| Address/invitation concurrency | Competing requests or expired reservation | Proposed design goal: prevent duplicate association or seat allocation and avoid false confirmation. Exact transaction and retry contracts need technical design. |

## 5. Candidate acceptance cases — not executed

| ID | Given / when | Expected outcome |
|---|---|---|
| IA-T01 | A person already has B2C and is invited by an organisation using a different eligible address. | Separate B2B account/context; personal learning history is not transferred. |
| IA-T02 | The same associated email is submitted for a second account or invitation, including an expired-but-associated secondary. | No second association/invitation; appropriate privacy-safe next step. |
| IA-T03 | Unverified visitor requests Academy programme information or a free lesson. | Require email verification before the specified access; the free lesson offers authorised text/audio without teaching Tutor. |
| IA-T04 | A faculty member also has a learner role or an organisation admin selects another organisation's context. | Each operation uses current separately authorised role/assignment; unrelated data and actions are denied. |
| IA-T05 | Securely signed-in user toggles between two already-verified addresses. | Switch without an ordinary new code; normal notices use the active address. No additional address is created. |
| IA-T06 | User adds B but A's code or B's code is not completed, or required B2B approval is missing. | Do not treat B as an eligible verified secondary or bypass missing approval. |
| IA-T07 | An inactive secondary approaches and reaches the approved 30-day expiry. | Show five-day reminder as required, expire verification and notify as specified; test boundary after time semantics are decided. |
| IA-T08 | Previously verified B expires; user initiates renewal during the 15-day window, then after it. | Direct B renewal permitted during window; after it, verify via A first. B cannot recover while expired. Test exact boundary after decision. |
| IA-T09 | A inaccessible and verified unexpired B completes recovery. | Recover through B; removing A still requires secure session and additional B verification; new C requires proper addition flow. |
| IA-T10 | A inaccessible and no eligible verified B. | Do not invent a support bypass; direct user to email provider or organisation. |
| IA-T11 | Existing B2B secondary approval is valid during routine re-verification, then withdrawn by an authorised organisation process. | No fresh approval needed for routine re-verification while valid; on withdrawal notify learner and prevent future sponsored-account use. Special active/only-address case remains to be specified. |
| IA-T12 | Address removed and a new account attempts to use it before or after controlled release. | Before release reject; after release permit only the new account under applicable checks, with no old-account access or data transfer. |
| IA-T13 | Organisation is unverified, review time elapses, or more information is requested. | Free access subject to email verification; paid organisation actions/invites unavailable; notify as appropriate, never auto-approve. |
| IA-T14 | Invite targets an associated address or duplicates a pending invitation. | Do not send duplicate; no private account details disclosed; offer appropriate next step. |
| IA-T15 | Valid authorised invitation is cancelled or expires, then resent. | Original reservation released; fresh issuance requires fresh eligibility, availability and reservation and gets a new seven-day expiry. |
| IA-T16 | Admin tries to appoint peer or owner becomes unavailable. | Peer appointment denied by default; replacement follows verified Quintuple process rather than automatic transfer. |
| IA-T17 | Client asserts a privileged role, revoked assignment or entitlement, or an unrelated tenant context. | Protected access is denied using current trusted facts; no inheritance from role, client or sponsor. |
| IA-T18 | Persona hands off to another actor or requests protected database data. | Each actor/action is independently checked; applicable PostgreSQL controls prevent unauthorised data access even if prompts or an application path are bypassed. |
| IA-T19 | Persona request is denied twice as related retries; subsequently Founder approves one request but consent/organisation context changes. | Preserve each denial event and review, optionally group related retries; independently recheck and do not execute if current mandatory conditions fail. |
| IA-T20 | Support or privileged actor asks for sensitive learner records without required authority or for a broad unspecified purpose. | Deny; approved exception requires proper authority, minimisation, reason and trace; no self-grant. |
| IA-T21 | Learner requests account deletion or correction. | Verify identity and route for authorised review of retention and sponsored-record rules; do not promise immediate deletion. |
| IA-T22 | A person signs up for a personal or sponsored account. | Provide guided first experience and relevant home; preserve applicable email/organisation verification and account isolation without invented mandatory information. |
| IA-T23 | User corrects an ordinary onboarding detail and separately requests an identity-sensitive change. | Allow authorised straightforward edit or route to Quintuple review as appropriate; explain recommendations and keep eligibility and fixed sequence intact. |

| ID | Scenario | Expected outcome |
|---|---|---|
| IA-T24 | Alternative suitable verification evidence is available. | Request only necessary evidence, restrict access and apply pre-defined retention/deletion rules; do not require an invented universal document. |

Actual acceptance requires defined fixtures, expected/actual results, human review, technical enforcement and evidence. Synthetic data is preferred; using real learner data needs separate authority.

## 6. Open questions and sequencing

1. Specify clocks and operational security: definition of qualifying email use, expiry/timezone, 15-day boundary, code lifetime/rate limits and secure-session requirements. **Recommendation:** document and test exact boundary cases before implementation; do not silently select values as previously approved.
2. Specify pending address reservations, normalisation and simultaneous invitations/additions. **Recommendation:** protect one-email-one-account and avoid privacy leaks, while using an atomic reservation design subject to review.
3. Specify B2B approval withdrawal when an address is active or the only accessible address; organisation ownership replacement and controlled email release. **Recommendation:** preserve the prohibition and learner notice while developing a secure, fair human-reviewed route; do not create an unauthorised recovery override.
4. Define denial classification, reliable Founder review, queue outage/recovery and independently checked execution; audit retention and sensitive support/legal basis require qualified review. Do not treat a platform check outage as permission or quietly discard an actual denial.
5. Check legacy identity/data/RLS and technical ADRs individually, and inspect existing resources only with separately authorised read-only access. Product/provider choices and production architecture remain open.

No choice above needs to stop other authoring, but the relevant implementation must not begin until its requirements, affected decisions and readiness gates are resolved and authorised. Follow-on groups must trace the remaining decisions and complete organisation, entitlement, persona, support, data, contracts, tests and operational specifications.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted first detailed identity/accounts/access group, tracing selected decisions to requirements, boundary responsibilities, candidate checks and open questions. |
| v1.0 | 2026-11-23 | Founder approved the detailed identity/account/access specification; prior draft preserved. Unresolved details, later design and readiness gates remain open. |
| v1.1 | 2026-11-23 | Founder approved scoped OG-01–06 integration under [[academy-onboarding-role-home-support-controlled-amendment-proposal-v1.0|controlled proposal]]; v1.0 preserved. Candidate checks unexecuted; detailed design, development and release remain separate. |
| v1.2 | 2026-11-23 | Founder approved scoped OG-07–10 integration under [[academy-governance-privacy-verification-controlled-amendment-proposal-v1.0|controlled proposal]]; v1.1 preserved. Checks unexecuted; implementation and release remain separate. |
