---
title: "Academy — Identity, Accounts and Access Detailed Specification"
type: vertical-kb
status: locked
version: v2.7
supersedes: "Prior v2.6 revision removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
related: ["[[academy-authorization-architecture]]", "[[academy-sys-01-identity-access-architecture]]", "[[academy-sys-03-learner-organisation-architecture]]", "[[academy-sys-01-identity-access-specification]]", "[[academy-pmo-decision-register]]", "[[academy-authoring-completeness-and-readiness-register-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Identity-and-Access/academy-identity-account-access-detailed-specification.md"
tags: [academy, specification, identity, authorization, traceability, locked]
---

# Academy — Identity, Accounts and Access Detailed Specification

> **Founder-approved initial detailed specification; not build-ready and not an amendment to locked sources.** This is the first detailed authoring group: SYS-01/CMP-01–03, with the SYS-03 account, organisation and invitation interfaces (CMP-04–05). Later groups will own full organisation operations, seats and entitlement accounting, payments, personas and support. Locked [[academy-authorization-architecture|Authorization Architecture]] and later controlled amendments govern over this synthesis. Numbered requirements are approved as the initial detailed expression of source rules; candidate tests remain unexecuted and no implementation is claimed. Trace covers the selected rows cited below, not the entire decision register.

## 1. Purpose, scope and vocabulary

The system must establish who or what is acting, which account and organisation context applies, and whether the requested operation is allowed **now**. Identity is not permission. A grant is never assumed from payment, a title, a browser claim, a persona instruction or an AI model response. See Authorization §§2–4, 6, 8 and [[academy-persona-foundation-architecture|Persona Foundation]] §§2–6.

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
| IA-22 | Provide clear notice and a route for users to request access, correction or deletion, subject to applicable identity checks, rights and retention obligations. **D-077**, OG-12. | CMP-04/18/23; IA-T25 | Qualified review determines applicable rights and timing; no unconditional immediate deletion or indefinite retention. Preserve separate accounts, sponsored boundaries, independently retainable certificates and applicable audit/assessment records. |
| IA-23 | Founder or a specifically authorised authority decides platform-administrator suspension, with recorded reason and review; a Super Admin cannot suspend the Founder. **D-107**, IG-02. | CMP-03/04/20; IA-T26 | Define verified decision authority, safeguards, notice, review and recovery; no additional authority is appointed. Preserve IA-14 owner control of organisation administrators and the default prohibition on peer appointment. |
| IA-24 | High-risk authorisation policy changes require Founder approval, a documented change and separately authorised execution. **D-108**, IG-03. | CMP-03/20/21; IA-T27 | Define high-risk classification, independent approval and execution workflow, review and trace. Approval does not bypass applicable privacy or access controls; personas cannot self-grant or self-modify policy. |
| IA-25 | Onboarding recommendations and any self-assessment are revisable support context, not permanent judgments or automatic entry barriers. **D-116**, IG-06. | CMP-04/13/26; IA-T28 | Define purpose, optionality, correction, lawful handling and applicable programme eligibility after wider requirements are captured. No self-assessment or onboarding field is mandated; recommendations do not bypass eligibility or fixed programme sequence. |
| IA-26 | When entitlement or organisation access ends during a session, stop further access that depends on it while preserving independently authorised access. **D-219**, PD-04. | CMP-03/04/06; IA-T29 | Define timely propagation, user notice and in-flight handling without claiming completed effects can be undone. Preserve independently retainable earned certificates and separately authorised post-expiry assessment processes; no automatic deletion or failure. |
| IA-27 | Design identity, permission checks, handoffs and trace with potential reuse by future MindFleet verticals, while keeping Academy programme, learner and assessment rules identifiable. **D-351**, **D-353**, ST-03. | CMP-01/03/12/20; IA-T30 | Logical reuse is a direction, not a selected deployment structure, future vertical release, repository creation or permission to build. Source and data boundaries remain distinct. |
| IA-28 | Academy persona approval does not automatically authorise use or access in another vertical. Each vertical and persona use requires approved purpose, information scope and permissions; shared platform membership does not automatically allow transfer of Academy learner data. **D-352**, **D-360**, ST-04. | CMP-03/04/12; IA-T31 | Any sharing requires authorised purpose, applicable privacy/legal and consent checks and separately authorised execution. No cross-vertical transfer or additional vertical is approved. |
| IA-29 | For an Academy persona request, both shared-platform safeguards and applicable Academy rules must be satisfied. If they appear to conflict, do not assume broader permission wins; block affected access and refer the conflict to an authorised human for reconciliation. **D-356–357**, ST-06. | CMP-03/12/19; IA-T32 | Every actual denied persona request still goes via Nex/Masterpod to Founder. Resolve conflicts in locked sources through controlled amendment, not persona override; no universal conflict hierarchy invented. |
| IA-30 | If required vertical or organisation context is absent, establish it before allowing dependent access; do not assume Academy or an organisation. **D-358**, ST-07. | CMP-03/04/12; IA-T33 | Distinguish missing context or check outage from an actual denial without suppressing any Founder review. Define trusted context, safe notice, scope and trace. |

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
| IA-T25 | A user requests access, correction or deletion of information. | Provide notice and route the request for applicable identity, rights and retention review; do not promise unconditional deletion or expose another account. |
| IA-T26 | Organisation administrator tries to appoint a peer; Super Admin tries to suspend Founder; platform administrator is suspended. | Deny the first two absent applicable authority for peer appointment and always deny Super Admin suspension of Founder; only Founder or specifically authorised authority decides platform-admin suspension with reason and review. |
| IA-T27 | Persona attempts a high-risk authorisation policy change. | Do not permit self-grant/self-modification; require Founder approval, documented change and separately authorised execution with current applicable checks. |
| IA-T28 | Learner asks to correct an onboarding inference or any self-assessment. | Provide the applicable correction route; do not treat support context as a permanent judgment or automatic entry barrier, or bypass actual eligibility. |
| IA-T29 | Sponsored entitlement ends mid-session. | Stop further entitlement-dependent access while retaining independently authorised certificate access and applicable assessment process; do not automatically erase history or fail the learner. |
| IA-T30 | A common handoff design is reused in concept. | Academy-specific assessment and privacy rules remain identifiable; no service or future vertical is automatically created. |
| IA-T31 | Future vertical requests Academy learner data because it shares persona identity. | No automatic transfer; require separate purpose, applicable privacy/consent, permission and execution approvals. |
| IA-T32 | Shared rule appears permissive but Academy rule appears restrictive. | Block affected access and refer conflict for human reconciliation; every actual persona denial goes to Founder. |
| IA-T33 | Request lacks required organisation context. | Do not infer a tenant or allow dependent access; communicate safely and distinguish missing context from a real denial. |

Actual acceptance requires defined fixtures, expected/actual results, human review, technical enforcement and evidence. Synthetic data is preferred; using real learner data needs separate authority.

## 6. Open questions and sequencing

1. Specify clocks and operational security: definition of qualifying email use, expiry/timezone, 15-day boundary, code lifetime/rate limits and secure-session requirements. **Recommendation:** document and test exact boundary cases before implementation; do not silently select values as previously approved.
2. Specify pending address reservations, normalisation and simultaneous invitations/additions. **Recommendation:** protect one-email-one-account and avoid privacy leaks, while using an atomic reservation design subject to review.
3. Specify B2B approval withdrawal when an address is active or the only accessible address; organisation ownership replacement and controlled email release. **Recommendation:** preserve the prohibition and learner notice while developing a secure, fair human-reviewed route; do not create an unauthorised recovery override.
4. Define denial classification, reliable Founder review, queue outage/recovery and independently checked execution; audit retention and sensitive support/legal basis require qualified review. Do not treat a platform check outage as permission or quietly discard an actual denial.
5. Old Academy legacy identity/data/RLS and technical ADRs are historical by default (D-435); preserve independently approved fresh Academy and applicable non-legacy canonical requirements. Inspect existing resources only with separately authorised read-only access. Product/provider choices and production architecture remain open.

No choice above needs to stop other authoring, but the relevant implementation must not begin until its requirements, affected decisions and readiness gates are resolved and authorised. Follow-on groups must trace the remaining decisions and complete organisation, entitlement, persona, support, data, contracts, tests and operational specifications.

## D-496 platform governance action and role conditions

The following source-faithful action rows and candidate checks supplement existing requirements at approved documentation scope. See [[academy-platform-governance-role-action-matrix-amendment-batch-v1.0|approved D-496 batch]] for the matrix meanings, independent-role interpretation, conditions and comparison to the pre-amendment specification. The comparison column describes v1.8 at review, not a claim the corresponding text is still absent in this successor. The source [[academy-authorization-architecture|Authorization]] and [[academy-l2-authorisation-exact-source-matrix-boundary|Level 2 matrix]] remain authoritative; separately apply current purpose, scope, privacy, consent and trace conditions. No policy, appointment, test, implementation or release is authorised.

| ID / source action | Source role cells | Source condition | Prior Level 3 comparison |
|---|---|---|---|
| L3H-01 / Appoint or revoke Super Admin | F=✓; SA=—; OP=—; AU=— | Strong authentication, reason and audit. | IA-15/17: Current general scope, stronger authentication and reason are expressed; Founder-only appointment of Super Admin not explicitly restated in these rows. |
| L3H-02 / Appoint or revoke Operations Admin | F=✓; SA=✓; OP=—; AU=— | Super Admin operates within approved delegation; audited. | IA-15: Current default-deny and scoped authority are general; Founder and delegated Super Admin appointment cells are not explicit here. |
| L3H-03 / Appoint or revoke Auditor | F=✓; SA=—; OP=—; AU=— | Founder appointment supports independence. | IA-15: General controls do not themselves restate Founder-only appointment of the Auditor. |
| L3H-04 / Change platform authorization policy | F=A; SA=C; OP=—; AU=— | High-risk changes require Founder approval; execution must be separately authorised. | IA-24: High-risk Founder approval and independently authorised execution are explicit; exact matrix role cells and general policy-change distinctions need the source. |
| L3H-05 / View platform operational reporting | F=C; SA=✓; OP=C; AU=✓ | Operations is duty-limited; Auditor is read-only and limited to approved surfaces. | IA-03/15: Scoped roles and purpose are general; individual reporting role cells and duty/read-only limitations need explicit source application. |
| L3H-06 / View audit records | F=C; SA=C; OP=—; AU=✓ | Access limited to purpose; audit access itself is recorded. | SG-09, L3B-07: Independent access, purpose, recorded audit access, Operations denial under the row and scoped Auditor reading are explicit; Founder/Super Admin conditionality still needs source application. |
| L3H-07 / Modify or delete audit history | F=—; SA=—; OP=—; AU=— | No ordinary role may alter audit history. Retention and lawful handling remain to be defined. | L3B-08/09: No ordinary role edits/deletes history; traceable correction and separately authorised lawful disposal are already explicit. Included for the complete action set, not a newly discovered gap. |
| L3H-08 / Suspend a platform administrator | F=✓; SA=C; OP=—; AU=— | Founder or specifically authorised authority decides with recorded reason and review; Super Admin cannot suspend Founder. Delegation and safeguards remain to be defined. | IA-23: Founder or specifically authorised suspension, reason/review and no Super Admin suspension of Founder are explicit; exact row cells and delegation need source application. |
| L3H-09 / Activate emergency access | F=C; SA=—; OP=—; AU=— | Founder only by default; time-limited, reason recorded and reviewed. | IA-17: Founder emergency access is limited, documented and reviewed where feasible; exact source role exclusions and time-limit wording require source application. |
| L3H-10 / Access learner-private content | F=C; SA=C; OP=C; AU=— | No blanket access; controlled, case-specific process in §8. | IA-17, SG-09: Sensitive access is independently checked and no blanket access implied; exact role cells and the separate learner-private case-specific process require source application. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3H-T01 | Super Admin attempts to appoint another Super Admin using only that role. | No default grant under this row; apply separate actual roles and required Founder authority, strong authentication, reason and audit. |
| L3H-T02 | Super Admin attempts to appoint Operations Admin without required approved delegation. | Do not grant from the role alone; require applicable delegation and audit. |
| L3H-T03 | Operations Admin attempts to appoint an Auditor. | No default grant under this row; Founder appointment and independent checks apply. |
| L3H-T04 | Founder approves a high-risk policy change but no actor has separate execution authority. | Approval is not execution; block action until all independent checks and authority are satisfied. |
| L3H-T05 | Operations Admin requests reporting beyond their duties, or Auditor requests an unapproved surface. | Restrict to allowed purpose and approved surfaces; Auditor remains read-only. |
| L3H-T06 | Operations Admin requests audit records solely by this row. | No default grant under this row; assess separately held roles independently and record authorised audit access. |
| L3H-T07 | An ordinary role tries to edit/delete audit history; a factual error needs correction. | Deny ordinary alteration; use a traceable authorised correction and separately controlled lawful disposal. |
| L3H-T08 | Super Admin tries to suspend the Founder. | Deny; any permitted administrator suspension requires source conditions, reason and review. |
| L3H-T09 | Operations Admin invokes Founder emergency access by default. | Deny under this row; Founder use remains conditional, time-limited, reasoned and reviewed. |
| L3H-T10 | A platform role requests learner-private material without a case-specific approved basis. | Block blanket access and route through the separately governed sensitive-access process. |

## D-497 platform support and organisation role conditions

These source-faithful action rows and unexecuted checks supplement existing requirements at approved documentation scope. See [[academy-platform-support-and-organisation-role-matrix-amendment-batch-v1.0|approved D-497 batch]] for role notation, separate-platform/organisation interpretation and pre-amendment comparisons. The approved [[academy-authorization-architecture|Authorization]] and [[academy-l2-authorisation-exact-source-matrix-boundary|Level 2 matrix]] continue to govern. Independently evaluate actual roles, source conditions, purpose, privacy, learner approval where required and trace. No actual access, appointment, exception, transfer, test, deployment or release is authorised.

| ID / source section and action | Source role cells | Source condition | Prior Level 3 comparison |
|---|---|---|---|
| L3I-11 / §4.2: Search user or organisation and view account status | F=C; SA=✓; OP=C; AU=C | Minimum information needed for operational or audit purpose. | IA-03/15: Current purpose and role scope are general; exact F/SA/OP/AU action cells and minimised status search require the source. |
| L3I-12 / §4.2: Assist with account access | F=C; SA=✓; OP=C; AU=— | Verified support process; no credential disclosure. | IA-08/17: Account recovery and independently scoped sensitive support are covered; exact support action cells and no credential disclosure need source application. |
| L3I-13 / §4.2: View private tutor conversation | F=C; SA=C; OP=C; AU=— | Case-specific need and controlled approval/basis; not a standing permission. | IA-17, SG-03: Sensitive case-specific support and minimum necessary sharing are covered; source role cells, privacy and approved basis must be applied separately. |
| L3I-14 / §4.2: Correct learner progress | F=—; SA=C; OP=C; AU=— | Evidence, reason and audit required; not a routine privilege. | OE-20: Evidence-backed correction, reason and audit are covered; Founder role is not a default correction grant and SA/OP are conditional under the exact source row. |
| L3I-15 / §4.2: Grant temporary support exception | F=C; SA=C; OP=—; AU=— | Scoped, time-bound, justified and audited. | IA-17: Sensitive exceptions need independent scope checks and recorded reasons; source F/SA conditionality, OP/AU exclusions, time limits and audit need explicit application. |
| L3I-16 / §4.2: View support-access history | F=C; SA=C; OP=—; AU=✓ | Approved evidence only; event visibility does not imply content access. | SG-09, L3B-07: Scoped audit access and independent protection of underlying evidence are covered; support-history role cells remain separately governed by this action. |
| L3I-17 / §4.2: Manage platform programme entitlements | F=C; SA=✓; OP=C; AU=— | Operations only within delegated limits; see §4.6. | IA-15, OE-04/09: Current entitlement and authority checks are covered; platform action cells and more specific §4.6 entitlement rules must both be checked. |
| L3I-18 / §4.3: View organisation profile | OO=✓; OA=✓; OC=C; L=— | Coordinator requires relevant delegation. | IA-03/15: Current organisation and role scopes are general; owner/admin/coordinator/learner profile-view cells require explicit source application. |
| L3I-19 / §4.3: Update organisation profile | OO=✓; OA=✓; OC=—; L=— | Sensitive legal and billing changes may require separate authority. | IA-03/15: General scoped authority applies; owner/admin versus coordinator/learner distinction and sensitive billing/legal checks must be applied from source. |
| L3I-20 / §4.3: Transfer organisation ownership | OO=✓; OA=—; OC=—; L=— | Verification, recipient acceptance and audit. Owner can delegate access without transferring ownership; if truly unavailable, Quintuple verifies before a replacement decision. Recovery procedure remains open. | IA-14: Owner authority, bounded delegation and Quintuple verification before an unavailable-owner replacement decision are covered; source transfer/recipient acceptance/audit and exact role cells apply. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3I-T11 | Operations Admin searches users beyond their operational purpose. | Restrict to minimum authorised information under current duty scope; a role does not provide blanket search. |
| L3I-T12 | Auditor seeks to assist with account recovery using only the audit role. | No default grant under this row; follow independently authorised verified support process without credential disclosure. |
| L3I-T13 | Support ticket requests a full private Tutor conversation. | Do not infer standing permission; apply case-specific authority, approved basis and learner approval where applicable. |
| L3I-T14 | Founder acting only under the Founder role requests a progress correction. | This row gives no default grant to that role; check any separately held applicable role and require evidence, reason and audit. |
| L3I-T15 | Operations Admin seeks to grant a temporary support exception solely by that role. | No default grant under this row; separately authorised exception must be scoped, time-bound, justified and audited. |
| L3I-T16 | Auditor reads approved support-access history and asks for the underlying conversation. | Authorise history only within purpose and scope; history visibility does not grant content access. |
| L3I-T17 | Operations Admin changes a programme entitlement outside delegation. | Block the unapproved operation; additionally apply the specific §4.6 action and applicable conditions. |
| L3I-T18 | Organisation Coordinator views a profile without relevant delegation. | Do not allow under the conditional row until required delegated scope is established. |
| L3I-T19 | Organisation Coordinator attempts to update the organisation profile using only that role. | No default grant under this row; sensitive legal/billing changes need any separate required authority. |
| L3I-T20 | Organisation Admin tries to transfer ownership, or the owner is unavailable. | No default transfer grant to admin; normal transfer requires owner and verification, acceptance and audit. Quintuple verifies before any separately governed replacement decision. |

## D-498 organisation administration role conditions

The following exact Founder-approved source action rows and unexecuted checks supplement the existing specification. See [[academy-organisation-administration-role-matrix-amendment-batch-v1.0|approved D-498 batch]] for notation, source context and prior comparison. Approved [[academy-authorization-architecture|Authorization]] and [[academy-l2-authorisation-exact-source-matrix-boundary|Level 2 matrix]] govern. Independently assess current authority and source conditions; a separate role is not automatically granted. This documentation approval authorises no actual access, operational action, implementation or release.

| ID / source action | Source role cells | Source condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3J-21 / Appoint or remove Organisation Admin | OO=✓; OA=—; OC=—; L=— | Owner only initially; no self-escalation. | IA-14: Owner appoints/removes organisation admins and peers are not appointed by default; preserve initial owner-only and no self-escalation. |
| L3J-22 / Appoint or remove Coordinator | OO=✓; OA=✓; OC=—; L=— | Delegated capabilities must be bounded. | IA-14/15: Bounded delegated authority is required; apply the source owner/admin coordinator-appointment row independently. |
| L3J-23 / Invite sponsored learners | OO=✓; OA=✓; OC=C; L=— | Verified organisation and applicable payment approval; coordinator requires specific delegation. Invitation reserves an available learner seat with selected entitlements. | OE-04/05: Verified organisation, payment, seat reservation, selection and coordinator delegation are explicit; no learner grant under the source action. |
| L3J-24 / Create/manage cohorts and assign learners | OO=✓; OA=✓; OC=C; L=— | Coordinator restricted to delegated scope. | IA-03/15: Current role and scope are enforced generally; exact owner/admin/coordinator/learner cohort action cells require source application. |
| L3J-25 / Remove a learner from a programme | OO=✓; OA=✓; OC=—; L=— | Credit is determined under §5; access ends under programme terms. | OE-13/14: Programme-specific removal and credit conditions are covered; source action roles and no automatic additional entitlement apply. |
| L3J-26 / View approved organisation reports | OO=✓; OA=✓; OC=C; L=— | Coordinator is limited to delegated reporting and scope. | OE-03: Only authorised sponsor status is provided; source report-view roles and scoped coordinator delegation apply. |
| L3J-27 / Export approved reports | OO=✓; OA=C; OC=C; L=— | Authorised approved fields and scope only; record the export. Delegation, retention and contract rules apply. | OE-24: Approved fields, independent scope and audit are explicit; conditional admin/coordinator and other role cells require source application. |
| L3J-28 / Approve organisation secondary-email policy | OO=✓; OA=—; OC=—; L=— | Verified owner; any later delegation is controlled. Individual additions need authorised organisation approval. | IA-09: Verified owner controls secondary-email policy and controlled delegation; apply per-addition organisation approval separately. |
| L3J-29 / Close organisation account | OO=C; OA=—; OC=—; L=— | Subject to contract, retention and learner-access rules. | IA-15/18: Default-deny and lawful retention/access checks are general; owner-conditional closure and other role cells need source application. |
| L3J-30 / Appoint, approve or assign Quintuple faculty/assessors for AI Governance or FDE | OO=—; OA=—; OC=—; L=— | Quintuple retains programme and assessment control. | SPEC-07-R01, AF-03: Quintuple controls appointment; organisation roles confer no authority to appoint, approve or assign its assessors. |
| L3J-31 / Access any B2C account or other organisation's learners | OO=—; OA=—; OC=—; L=— | Prohibited through organisation authority. | IA-01, OE-03: Separate direct/sponsored histories and scoped reporting are covered; no organisation-role default authority over B2C or another organisation. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3J-T21 | Organisation Admin tries to appoint a peer using only admin authority. | No default grant under the source row; owner-only initially and no self-escalation. |
| L3J-T22 | Coordinator attempts to appoint another Coordinator with only coordinator authority. | No default grant by that role; any authorised owner/admin appointment uses bounded delegation. |
| L3J-T23 | Coordinator invites a learner without specific delegation, available seat or payment approval. | Block until all applicable conditions are met; no learner-role grant is inferred. |
| L3J-T24 | Coordinator assigns a learner to a cohort outside delegated scope. | Deny or limit to the currently delegated organisation/cohort scope. |
| L3J-T25 | Coordinator tries to remove a learner from a programme using only coordinator authority. | No default grant under this row; authorised removal applies source programme and credit rules. |
| L3J-T26 | Coordinator requests a report outside delegated reporting scope. | Do not expose the out-of-scope report or underlying private evidence. |
| L3J-T27 | Admin requests an export containing unapproved fields. | Require current conditional authority and approved fields/scope; record authorised export and apply retention rules. |
| L3J-T28 | Admin changes secondary-email policy without separately controlled delegated authority. | No default approval grant under this row; individual additions retain applicable organisation approval and verification. |
| L3J-T29 | Owner requests closure without satisfying retention or learner-access obligations. | Treat closure as conditional and route for authorised review; do not automatically remove earned certificates. |
| L3J-T30 | Organisation Owner attempts to appoint a Quintuple assessor using only organisation authority. | Deny under the organisation action row; Quintuple controls assessment appointments. |
| L3J-T31 | Sponsor requests a personal B2C account or another organisation’s learners through organisation authority. | Deny under this role boundary; independently assessed separate authority is not inferred. |

## D-499 learner information and teaching role conditions

These exact Founder-approved source rows and unexecuted candidate checks supplement the existing specification. See [[academy-learner-information-and-teaching-role-matrix-amendment-batch-v1.0|approved D-499 batch]] for notation, source context and selected prior comparison. Approved [[academy-authorization-architecture|Authorization]] and [[academy-l2-authorisation-exact-source-matrix-boundary|Level 2 matrix]] govern. Independently assess roles, scope, assignment, source conditions and privacy; a separately held role is not automatically granted. Approval authorises no actual access, operational action, implementation or release.

| ID / source action | Source role cells | Source condition | Selected Level 3 comparison |
|---|---|---|---|
| L3K-32 / Invitation and enrolment status | OO=✓; OA=✓; OC=C; FA=Assigned; AS=—; L=Own | Coordinator and faculty are scope-limited. | OE-03 covers scoped sponsor status; AF-21 limits faculty work to current authorised assignments. Individual cells still need downstream comparison. |
| L3K-33 / Progress percentage, completed and pending modules | OO=✓; OA=✓; OC=C; FA=Assigned; AS=—; L=Own | Sponsored programme only; approved reporting fields. | OE-03 covers appropriately scoped sponsored progress; exact approved fields and recipient cells remain to be traced. |
| L3K-34 / Assessment status and final outcome | OO=✓; OA=✓; OC=C; FA=C; AS=Assigned; L=Own | Faculty access only as required by assigned duties. | OE-03 limits sponsor reporting; AF-19/21 require current assessor assignment. Faculty duty and exact outcome fields still need tracing. |
| L3K-35 / Certificate and completion status | OO=✓; OA=✓; OC=C; FA=C; AS=C; L=Own | Subject to approved reporting and relevant assignment. | OE-17 protects earned certificate access; AF-26 limits verification disclosure. Reporting and assignment cells need independent checks. |
| L3K-36 / Raw assessment answers | OO=—; OA=—; OC=—; FA=C; AS=Assigned; L=Own | Faculty only if specifically required and authorised. | OE-03 excludes sponsor raw answers by default; AF-19 requires assigned assessor work scope. Specific faculty authorisation remains to be traced. |
| L3K-37 / Private tutor conversations | OO=—; OA=—; OC=—; FA=C; AS=—; L=Own | Faculty access only under approved escalation/sharing process. | OE-03 and SG-15 protect private Tutor chats and limited, approved escalation; learner approval applies where required. |
| L3K-38 / Private faculty assessment notes or detailed tutor inferences | OO=—; OA=—; OC=—; FA=C; AS=C; L=C | No sponsor access by default; access for a documented need only. Learner access and correction rights require policy review. | OE-03 excludes sponsor faculty notes by default; rights and correction policy and documented need are not settled. |
| L3K-39 / Personal B2C or another organisation's learning | OO=—; OA=—; OC=—; FA=—; AS=—; L=C | A person may access their own separate account; no transfer or organisational access. | IA-01 and OE-07 distinguish B2C and sponsored histories; separate own-account access is not a transfer or sponsor grant. |
| L3K-40 / Access learning as a learner | FA=C; AS=C; L=Own | Faculty and assessors need separate learner access and entitlement. | OE-09 requires current learner entitlement; AF-21 separates faculty qualification and assignment. Separate learner access must be checked. |
| L3K-41 / View teaching content and cohort roster | FA=Assigned; AS=—; L=— | Minimum necessary for assigned teaching. | AF-19/21 restrict work areas to assigned approved personnel; minimum necessary teaching roster and exact cells need tracing. |
| L3K-42 / Respond to learner escalation | FA=Assigned; AS=—; L=Own | Only the approved escalation context. | SG-15 limits sharing to necessary authorised escalation context and learner approval where required; assignment still requires checking. |
| L3K-43 / Submit a learner assessment | FA=C; AS=C; L=Own | A faculty member or assessor must have a separate learner grant. | AF-21 separates faculty and assessor assignments from learner role; a separate learner grant and programme eligibility are required. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3K-T32 | Coordinator requests enrolment status outside delegated organisation scope. | Block out-of-scope status; faculty only within assignment and learner only own status. |
| L3K-T33 | Sponsor requests another organisation’s progress or fields outside approved reporting. | Do not disclose; limit to the sponsored programme and approved fields. |
| L3K-T34 | Faculty requests an assessment outcome unrelated to assigned duties. | Do not grant under the faculty cell; assigned assessor and learner own access are independently checked. |
| L3K-T35 | An unassigned assessor requests completion status. | Do not infer access; apply approved reporting and relevant assignment to conditional roles. |
| L3K-T36 | Sponsor requests raw assessment answers. | No sponsor default grant; assigned assessor and specifically authorised faculty are separately scoped. |
| L3K-T37 | Faculty requests a private Tutor conversation without approved escalation or sharing. | Block the faculty request; only the approved process can authorise necessary sharing, with learner approval where required. |
| L3K-T38 | Sponsor requests private faculty notes; learner requests correction. | No sponsor default access; assess documented need, and route learner rights and correction under reviewed policy without predetermining the outcome. |
| L3K-T39 | Organisation requests a learner’s separate B2C history. | Deny organisation access and transfer; separately authorised own-account access remains distinct. |
| L3K-T40 | Assessor tries to study solely on assessor assignment. | Require separate learner access and entitlement. |
| L3K-T41 | Faculty requests a roster for an unassigned cohort. | Deny under assigned-teaching authority; limit authorised access to minimum necessary. |
| L3K-T42 | Assessor tries to respond to an escalation solely as assessor. | No default grant under this action; evaluate any separate applicable role and approved context. |
| L3K-T43 | Faculty submits an assessment without a separate learner grant. | Block submission until separately authorised and eligible as learner; faculty role alone is insufficient. |

## D-500 assessment and entitlement role conditions

These exact Founder-approved source rows and unexecuted candidate checks supplement the existing specification. See [[academy-assessment-and-entitlement-role-matrix-amendment-batch-v1.0|approved D-500 batch]] for notation, source context and selected prior comparison. Approved [[academy-authorization-architecture|Authorization]] and [[academy-l2-authorisation-exact-source-matrix-boundary|Level 2 matrix]] govern. Independently assess roles, assignment, scope, entitlement, source conditions and privacy; separately held roles are not automatically granted. Approval authorises no actual assessment, certificate, payment, access, operational action, implementation or release.

| ID / source action | Source role cells | Source condition | Selected Level 3 comparison |
|---|---|---|---|
| L3L-44 / View a submission and assess Applied Project / Professional Review | FA=C; AS=Assigned; L=Own | Faculty requires a separate approved assessor grant and assignment. | AF-03/04 require approved assigned human assessor and scoped evidence; faculty designation alone does not confer assessor authority. |
| L3L-45 / Record an assessment outcome | FA=C; AS=Assigned; L=— | Assigned work and approved rubric only. | AF-03/05 require assigned independent human assessment; the applicable approved programme standard governs. Exact role cells and rubric trace need downstream comparison. |
| L3L-46 / Assess own submission | FA=—; AS=—; L=— | Prohibited even when multiple roles are held. | AF-03 explicitly prohibits self-assessment and requires conflict review, including when a person holds multiple roles. |
| L3L-47 / Correct an assessment outcome | FA=—; AS=C; L=— | Controlled correction or appeal; retain original evidence. Procedure remains open. | AF-08/10 preserve challenge and correction records and relevant evidence; authorised correction procedure and role conditions remain open. |
| L3L-48 / Issue or revoke a certificate | FA=—; AS=—; L=— | Quintuple-authorised process issues after human assessment and all programme requirements; correction or revocation requires controlled human review, recorded reason and appropriate notice. Specific issuing authority and procedures remain open. | AF-13 requires a human decision and all programme requirements before issuance; controlled correction/revocation authority and procedure require further design. |
| L3L-49 / View/retain an earned completion certificate | FA=C; AS=C; L=Own | Entitled learner or separately authorised role; B2B learner may retain it after removal. | OE-17 and AF-26 preserve independently accessible earned certificates under applicable rules; no continuing sponsor-record access is inferred. |
| L3L-50 / Access preview | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Subject to published preview policy. | OE-09 permits verified-email preview of the first two lessons under programme rules without teaching Tutor; separately check actual learner scope. |
| L3L-51 / Start B2C purchase | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Individual programme purchase, currently intended through Razorpay. | OE-08/10 permit appropriate individual purchase before preview completion; FDE bundle and later FDE study gate still apply; provider implementation remains open. |
| L3L-52 / Activate paid access | F=—; SA=C; OP=C; OO=—; OA=—; OC=—; L=— | Verified payment event or controlled reconciliation; never a client assertion alone. | OE-12 requires manual verification by default for invoice-basis custom quotes; the precise payment event/reconciliation and platform role cells need downstream comparison. |
| L3L-53 / Allocate available learner seat and programme entitlements | F=—; SA=C; OP=C; OO=✓; OA=✓; OC=C; L=— | Within organisation and delegated scope, with valid programme entitlements or credits; platform staff only by controlled authority. | OE-04/15 address scoped seat reservation and valid programme entitlement/credit; exact platform staff authority and action cells require independent tracing. |
| L3L-54 / Accept sponsored invitation | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Separate B2B account and email; no transfer of B2C history. | OE-07 requires a separate sponsored account and email with no automatic transfer; acceptance is distinct from paid start and activation. |
| L3L-55 / Grant complimentary access | F=C; SA=✓; OP=C; OO=—; OA=—; OC=—; L=— | Delegated policy limits, reason and validity. | OE-18 describes nominated faculty allowance after Quintuple acceptance, not automatic role qualification. General complimentary grant role, validity and policy conditions require further comparison. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3L-T44 | Faculty member without a separate assessor grant and assignment requests a formal submission for assessment. | Do not grant faculty assessment authority; check assigned assessor and learner-own access independently. |
| L3L-T45 | Assessor records an outcome for unassigned work or outside the approved rubric. | Block the unauthorised action; use assigned work and applicable approved rubric. |
| L3L-T46 | An assigned assessor also submits their own project. | Do not allow that person to assess their own submission even with multiple roles; arrange authorised conflict-managed assessment. |
| L3L-T47 | Assessor tries to silently overwrite an outcome or delete original evidence. | Use a controlled correction or appeal with original evidence retained; detailed procedure remains open. |
| L3L-T48 | Faculty or assessor issues a certificate solely because of that role, or revokes it without review. | No default authority in this row; use the Quintuple-authorised process and controlled human review, reason and appropriate notice for correction or revocation. |
| L3L-T49 | A sponsored learner leaves after earning a certificate. | Retain learner certificate access under applicable rules; do not infer sponsor access to learning records. |
| L3L-T50 | A person requests learner preview with only an administrative role. | That role does not provide learner-own access under this row; check separate learner access and published preview rules. |
| L3L-T51 | Learner buys the FDE learner programme alone or before completing preview. | Apply the AG + FDE learner bundle rule; purchase may precede preview completion and does not bypass the later FDE study gate. |
| L3L-T52 | A browser claims payment succeeded without verified evidence. | Do not activate on a client assertion; require verified payment event or controlled reconciliation under authorised scope. |
| L3L-T53 | Coordinator allocates a seat beyond delegated scope or without valid programme entitlements or credits. | Do not allocate until the relevant conditions and delegated authority are met; platform staff need controlled authority. |
| L3L-T54 | Learner accepts a sponsored invitation while holding a personal B2C account. | Use the required separate B2B account and email; do not transfer personal history or conflate acceptance with paid start. |
| L3L-T55 | Organisation owner grants complimentary access solely using organisation authority. | No default grant by that role; separately authorised grant must comply with policy limits, reason and validity. |

## D-501 entitlement override and suspension role conditions

These exact Founder-approved source rows and unexecuted candidate checks supplement the existing specification. See [[academy-entitlement-override-suspension-role-matrix-amendment-batch-v1.0|approved D-501 batch]] for notation, source context and selected prior comparison. Approved [[academy-authorization-architecture|Authorization]] and [[academy-l2-authorisation-exact-source-matrix-boundary|Level 2 matrix]] govern. Independently assess actual actor, role, scope, entitlement and source conditions; separately held roles are not automatically granted. No actual override, suspension, restoration, access, testing, implementation or release is authorised.

| ID / source action | Source role cells | Source condition | Selected Level 3 comparison |
|---|---|---|---|
| L3M-56 / Grant administrative override | F=C; SA=C; OP=—; OO=—; OA=—; OC=—; L=— | Scoped, justified, time-bound and audited. | IA-17/24 cover privileged access and policy change controls; the exact override cells and exception-specific details require further downstream comparison. |
| L3M-57 / Suspend or revoke programme access | F=C; SA=✓; OP=C; OO=C; OA=C; OC=—; L=— | Platform authority and organisation seat withdrawal are distinct processes; suspension is not removal or a credit event. | OE-14/16 distinguish removal, credit and suspension; IA-26 stops access dependent on ended entitlement. Platform authority and seat withdrawal are separate processes. |
| L3M-58 / Restore suspended access | F=C; SA=C; OP=C; OO=C; OA=C; OC=—; L=— | Authorised organisation owner/admin or Quintuple through controlled support, within scope and with recorded action. | OE-16 describes authorised owner/admin or Quintuple restoration within scope and no automatic validity pause; exact role cells and recorded action need downstream tracing. |
| L3M-59 / View own entitlement status | F=—; SA=—; OP=—; OO=—; OA=—; OC=—; L=Own | Programme and access status. | IA-15 requires current actor, resource and scope; own entitlement status details and exact role cells need independent downstream comparison. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3M-T56 | Operations Admin requests a permanent override solely through that role. | No default grant in this row; a separately authorised override is scoped, justified, time-bound and audited, not a permanent entitlement tier. |
| L3M-T57 | An organisation administrator suspends a sponsored learner and a credit is automatically calculated. | Distinguish authorised organisation seat action from platform authority; suspension alone is not formal removal or a credit event. |
| L3M-T58 | Coordinator attempts to restore access without another authorised role, or an authorised owner restores it. | No default coordinator grant in this row; an authorised owner/admin or Quintuple controlled support restores within scope and records the action. Validity does not automatically pause. |
| L3M-T59 | Organisation staff try to view learner-own entitlement status solely under this row. | No default grant through the listed non-learner roles in this action; check any separately authorised reporting action independently. |

## D-508 scoped access and shared isolation conditions

These exact Founder-approved source conditions and unexecuted candidate checks supplement the existing specification. See [[academy-scoped-access-and-shared-isolation-boundary-batch-v1.0|approved D-508 batch]] for comparison and open boundaries. [[academy-authorization-architecture|Authorization]] and applicable [[academy-l2-current-context-and-revocation|current-context]] and [[academy-l2-data-service-and-operational-boundaries|data/service]] boundaries govern. No access grant, infrastructure change, testing, implementation or release is authorised.

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3T-01 | Platform scope | Platform scope concerns Quintuple-wide administration, subject to applicable sensitive-data restrictions; a platform role does not confer access to every resource. | IA-03/15 already require current role, action and scope; the source explicitly names platform scope. |
| L3T-02 | Organisation scope | Organisation scope concerns one B2B organisation and its authorised resources; a sponsor does not obtain another organisation or personal B2C records by that role. | IA-01/03 and approved organisation role matrix already protect separate accounts and sponsor boundaries. |
| L3T-03 | Cohort scope | Cohort scope concerns an explicitly delegated group of learners; verify the current delegation and action before access. | IA-03/15 require current scope; the source names cohort as a distinct boundary. |
| L3T-04 | Assignment scope | Assignment scope concerns specific teaching, support or assessment work; qualification or a faculty title alone does not confer assessor assignment. | IA-03 and AF-03/19 already require appropriate current role and assignment. |
| L3T-05 | Own scope | Own scope concerns an individual’s own account, learning or support request, subject to applicable action and evidence restrictions. | IA-01/03 and the approved role matrix distinguish accounts and learner-own actions; own scope is not unrestricted access. |
| L3T-06 | Separately held roles | Assess each actual role grant independently for the requested action and its scope; faculty is not automatically assessor or learner, and an administrator is not automatically entitled to study. | IA-03/15 and L3K/L3L matrix rows already require separate learner and assessor authority. |
| L3T-07 | Revocation and current context | A revoked, expired or invalid grant or assignment does not authorise subsequent dependent actions. Recheck current conditions; preserve independently authorised work where applicable. | IA-15/26 and L3I/L3M cover current role/access and selected revocation actions; session propagation and races remain open. |
| L3T-08 | Separate account relationships | A person has separate direct B2C and each sponsored B2B account, with different associated emails. Records are not merged or transferred across those accounts; no inherited organisation authority follows. | IA-01 already preserves distinct accounts, addresses and histories; programme/account-specific privacy rules remain separate. |
| L3T-09 | Shared content is not shared records | Shared programme content does not make learners’ records shared, and shared infrastructure does not itself share authority or prove organisation isolation. | IA-01/15 and IO-02 protect current context and independent controls; explicit pooled/shared-content qualification supplements them. |
| L3T-10 | Pooled direction and no extra mandate | Pooled infrastructure with logical organisation isolation is the recommended starting direction. Dedicated infrastructure and hierarchical sub-tenancy are not approved launch requirements; tenant representation and isolation mechanisms remain open. | IO-01 leaves topology open; no new deployment, hierarchy or product is selected. |
| L3T-11 | Independent access boundaries | Check relevant protected data, file, tool, API and action boundaries independently using trusted actor, purpose, relationship and scope; a client claim, prompt, title or pool is not an access grant. | IA-15 and IO-02 already require trusted independently enforced access; mechanism and assurance require later design. |
| L3T-12 | Storage directions are not deployment | Fresh local PostgreSQL and AWS-first/S3 directions do not select a production database, exclusive store, live resource, migration or cutover. Any production choice and external operation require separate review and authority. | IO-01/05/07 and CD-01 already separate local direction, S3 intention, governed content and production decisions. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3T-T01 | A platform administrator requests private learner content solely because of the platform title. | Check the specific action, sensitive-data restriction and separately held authority; the title alone is not blanket access. |
| L3T-T02 | An organisation owner requests another organisation’s learner record. | Deny access through the owner role; assess any independently held authority separately. |
| L3T-T03 | A coordinator requests learners outside the delegated cohort. | Do not grant through that delegation; require current action and cohort scope. |
| L3T-T04 | Qualified faculty without assessor assignment attempts to review a formal submission as assessor. | Do not infer an assessor assignment; check separately approved role, current assignment and purpose. |
| L3T-T05 | A learner requests a different account’s support case as their own. | Do not treat another account as own scope; establish actual account and independently authorised resource. |
| L3T-T06 | A faculty member attempts learning or formal assessment using faculty role alone. | Require separate learner entitlement or authorised assessor grant and assignment as applicable. |
| L3T-T07 | An assignment is revoked mid-session while separately authorised work continues. | Stop affected dependent access and independently evaluate permitted unrelated work; do not assume all actions are undone. |
| L3T-T08 | A person has a direct account and two sponsored accounts. | Maintain distinct applicable account and email associations; no automatic transfer of histories or authority. |
| L3T-T09 | Two organisations use the same lesson on pooled infrastructure. | Do not share learner records or infer isolation from shared content or pooling; independently enforce boundaries. |
| L3T-T10 | A proposal says the source mandates dedicated infrastructure or hierarchical sub-tenancy at launch. | Do not infer either requirement; pooled logical isolation is a direction and exact design remains open. |
| L3T-T11 | A client or prompt asserts a grant to a protected file or database row. | Apply independently enforced trusted checks at the actual boundary; do not accept the assertion as authority. |
| L3T-T12 | A team assumes a local PostgreSQL direction or intended S3 means a production deployment is approved. | Do not infer an exclusive store, live resource, migration or cutover; require separately authorised design and decisions. |

## D-514 sensitive support and emergency access conditions

These exact Founder-approved source conditions and unexecuted candidate checks supplement the existing specification. Related conditions are integrated in [[academy-support-governance-trace-safety-detailed-specification|Support v2.0]]; see the [[academy-sensitive-support-and-emergency-access-boundary-batch-v1.0|approved D-514 batch]] for the complete set and open boundaries. [[academy-authorization-architecture|Authorization]] and [[academy-l2-platform-administration-and-sensitive-access|approved Level 2 administration boundary]] govern, including distinct action cells, restrictions and independently held roles. No private access, exception, emergency use, data processing, testing, implementation or release is authorised.

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3Z-04 | Grant exception versus read | Apply the exact temporary-support-exception action separately from the action to view private content. Under its source row Founder and Super Admin are conditional; Operations and Auditor are not granted by that row. | L3I-15 contains the source cells; an independently held role and the separate protected read must each be evaluated. |
| L3Z-05 | Private-content action | For learner-private content or private Tutor conversation, apply the relevant action’s case-specific conditions; Founder, Super Admin and Operations are conditional and Auditor has no grant under those rows. | L3H-10 and L3I-13 preserve both source actions and cells; a separately held authorised role is independently assessed. |
| L3Z-06 | Scope and expiry | Limit any authorised exception to the approved case, resources, purpose and duration; recheck current authority before delayed or subsequent access and stop access dependent on expiry or revocation. | IA-15/17 and L3I-15 already require current scope and limited exceptions; precise duration, session mechanics and race handling remain open. |
| L3Z-07 | Emergency access | Founder emergency access is conditional and Founder-only by default in its source row, with a documented reason, limited scope and duration and review after use where feasible. | L3H-09 and IA-17 already carry the source action and boundary; exact emergency policy remains open. |
| L3Z-08 | Stronger authentication and trace | Privileged actions and sensitive reads need applicable stronger authentication and minimised records of actor, action, scope, time and reason where appropriate; enforce required trace independently. | IA-17 and SG-08 already require scope, reasons and minimised trace; authentication mechanism, content and retention remain open. |
| L3Z-09 | Audit evidence is not content | Authorise access to support-access history or audit records by the applicable action and purpose; visibility of an event does not automatically confer access to the underlying private conversation. | L3I-16 and L3H-06 already preserve their distinct source cells; Auditor remains scoped read-only and Operations has no grant under those rows. |
| L3Z-10 | No self-grant or self-assessment | Do not allow an actor to self-grant elevated authority or an emergency exception; no one assesses their own submission. Independently check assignment and conflicts. | IA-17 and AF-03 already prohibit self-grant and self-assessment; conflict-managed review and operational controls remain open. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3Z-T04 | An Operations Admin attempts to grant a temporary support exception using only that role. | Deny under the exception-grant row; evaluate any separately held role independently and still check the protected read. |
| L3Z-T05 | An Auditor requests a learner’s private Tutor conversation using audit role alone. | Do not grant under the private-conversation source row; separately assess any independently held role and case-specific basis. |
| L3Z-T06 | A time-bound exception expires while a case stays open. | Stop access dependent on the expired authority and independently recheck any new request; an open case is not a continuing grant. |
| L3Z-T07 | A Super Admin attempts to activate Founder emergency access using only that role. | Deny under that source row; Founder emergency access remains conditional and separately logged, limited and reviewed where feasible. |
| L3Z-T08 | A privileged sensitive read has no required strong authentication or trace. | Block the affected protected operation until required conditions are met or a separately approved safe process applies. |
| L3Z-T09 | An Auditor views an authorised support-access event and asks for the full private chat. | Independently evaluate the content request; audit-event access itself is not permission for chat content. |
| L3Z-T10 | An assessor tries to review their own submission or a user attempts self-escalation. | Do not allow self-assessment or self-grant; route conflicts and applicable authority for human review. |

## D-520 platform governance role and action handoffs

These exact Founder-approved conditions and unexecuted candidate checks supplement the prior specification. Apply the [[academy-platform-governance-role-action-handoffs-batch-v1.0|approved batch]] with [[academy-support-governance-trace-safety-detailed-specification|Support]] and [[academy-infrastructure-operations-detailed-specification|Infrastructure]]. Preserve the source matrix, approved L3Z and audit-correction boundaries and separately held roles; no appointment, access, operation, testing, implementation or release is authorised.

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3AF-01 | Super Admin appointment | Under the source appointment action only the Founder role may appoint or revoke a Super Admin; require strong authentication, a recorded reason and audit. Super Admin, Operations and Auditor roles have no grant under this action. | L3H-01 preserves exact source cells; IA-15/17 already require scoped authority, stronger authentication and reasons. |
| L3AF-02 | Operations Admin appointment | The Founder or Super Admin may appoint or revoke an Operations Admin; Super Admin acts only within approved delegation. Audit the action; Operations and Auditor roles have no grant under this action. | L3H-02 preserves exact cells; IA-15 checks current role, scope and delegation independently. |
| L3AF-03 | Auditor appointment | Under the source appointment action only the Founder role may appoint or revoke an Auditor; Super Admin, Operations and Auditor roles have no grant under this action. Preserve the stated independence boundary. | L3H-03 records the exact source cells; appointment is distinct from subsequent scoped read authority. |
| L3AF-04 | Authorization policy change | High-risk authorisation policy changes need Founder approval and separately authorised execution. Super Admin participation is conditional; Operations and Auditor roles have no grant under this action. Do not treat approval as execution authority. | L3H-04 and IA-24 distinguish approval from independently authorised execution; policy risk classification and delegation remain open. |
| L3AF-05 | Operational reporting | Super Admin and Auditor may view authorised platform operational reporting within their source scope; Founder and Operations are conditional. Limit Operations to its duties and Auditor to approved read-only surfaces. | L3H-05 records exact cells; IA-03/15 independently check purpose and current scope, and no view confers underlying private-content access. |
| L3AF-06 | Audit record viewing | Auditor may view approved audit records within authorised purpose and scope; Founder and Super Admin are conditional, while Operations has no grant under this action. Record access to audit records. | L3H-06, SG-09 and L3Z-09 preserve scoped audit access and independently protected underlying content. |
| L3AF-07 | Audit history protection | No ordinary Founder, Super Admin, Operations or Auditor role may modify or delete audit history under this action. Preserve authorised human-controlled traceable correction and separately lawful disposal without treating either as routine role permission. | L3H-07 and approved L3B-08/09 already distinguish correction and lawful retention/disposal from ordinary audit-history alteration. |
| L3AF-08 | Administrator suspension | Founder may suspend a platform administrator; Super Admin is conditional, Operations and Auditor have no grant under this action. Require an authorised decision, recorded reason and review; Super Admin cannot suspend Founder. | L3H-08 and IA-23 already preserve the authority and Founder protection; safeguards, delegation and recovery remain open. |
| L3AF-09 | Emergency access | Founder emergency access is conditional and Founder-only by default under its source action; limit scope and time, record the reason and provide review after use where feasible. Super Admin, Operations and Auditor have no grant under that action. | L3H-09 and approved L3Z-07 preserve the exact role boundary; duration, lawful basis, exception grounds and review policy are not selected. |
| L3AF-10 | Learner-private content | Founder, Super Admin and Operations may access learner-private content only conditionally through a controlled case-specific process; Auditor has no grant under this action. Default to explicit learner approval and apply only separately approved exceptions and lawful basis. | L3H-10 and L3Z-01/05 already preserve conditional access and learner-approval default; a role or support case is not blanket permission. |
| L3AF-11 | Separate grants and actions | Evaluate each separately held role and its current applicable conditions independently for the actual protected action. An approval, appointment or reporting access under one action does not automatically confer a different action or underlying-content access. | IA-03/15, IA-24 and L3Z-09 already distinguish separate grants, approval and protected evidence; a dash under one role is not a denial of a separate valid role. |
| L3AF-12 | Missing authority and trace | When current authority, required authentication, scope, reason or required trace is missing or unavailable, block the affected privileged action and route uncertainty for authorised human resolution. Recheck authority before later execution. | IA-15/17 and IO-10 already require current boundary and affected-operation protection; actual systems, review capacity and audit design remain open. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3AF-T01 | A Super Admin attempts to appoint a second Super Admin under their Super Admin role. | No grant under that source action; require the independently authorised Founder action and applicable strong authentication, reason and audit. |
| L3AF-T02 | A Super Admin attempts to revoke an Operations Admin outside approved delegation. | Do not execute outside current approved delegation; retain required audit and independently check any other role. |
| L3AF-T03 | An Operations Admin nominates and directly appoints an Auditor under Operations authority. | No appointment grant under that role; use the Founder appointment action and preserve independence. |
| L3AF-T04 | Founder approves a high-risk authorisation change and an unauthorised actor deploys it. | Approval does not itself confer execution authority; require separately authorised execution and applicable safeguards. |
| L3AF-T05 | An Auditor tries to change data through an operational-reporting surface. | Auditor reporting access is scoped read-only; no write authority follows from viewing. |
| L3AF-T06 | An Operations Admin requests audit records solely using the Operations role. | No grant under that action; independently evaluate any separate role and authorised purpose; record allowed audit access. |
| L3AF-T07 | An administrator attempts to erase an inconvenient audit event as ordinary cleanup. | No ordinary role may alter or delete audit history; authorised traceable correction and separately lawful disposal are distinct governed processes. |
| L3AF-T08 | A Super Admin attempts to suspend the Founder or an administrator without conditional authority. | Super Admin cannot suspend Founder; independently check any administrator suspension authority, reason and review. |
| L3AF-T09 | An Operations Admin invokes Founder emergency access merely because an issue is urgent. | No grant under the emergency action; any independently authorised process is separate and cannot bypass its own safeguards. |
| L3AF-T10 | An Auditor requests a learner’s private conversation because an audit event exists. | Audit event visibility does not grant the underlying private content; independently check the relevant source role/action and lawful case-specific basis. |
| L3AF-T11 | A person holding two independently granted roles requests a privileged action. | Evaluate the role and conditions that actually authorise that action; do not combine unrelated grants or treat one role’s dash as a blanket ban on the other. |
| L3AF-T12 | Required audit trace is unavailable during a privileged role change. | Block the affected action when required trace cannot be recorded; route the issue for authorised resolution and recheck before later execution. |

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted first detailed identity/accounts/access group, tracing selected decisions to requirements, boundary responsibilities, candidate checks and open questions. |
| v1.0 | 2026-11-23 | Founder approved the detailed identity/account/access specification; prior draft preserved. Unresolved details, later design and readiness gates remain open. |
| v1.1 | 2026-11-23 | Founder approved scoped OG-01–06 integration under [[academy-onboarding-role-home-support-controlled-amendment-proposal|controlled proposal]]; v1.0 preserved. Candidate checks unexecuted; detailed design, development and release remain separate. |
| v1.2 | 2026-11-23 | Founder approved scoped OG-07–10 integration under [[academy-governance-privacy-verification-controlled-amendment-proposal|controlled proposal]]; v1.1 preserved. Checks unexecuted; implementation and release remain separate. |
| v1.3 | 2026-11-23 | Founder approved scoped OG-11–13 integration under [[academy-privacy-rights-improvement-review-controlled-amendment-proposal|controlled proposal]]; v1.2 preserved. Candidate checks unexecuted; development and release remain separate. |
| v1.4 | 2026-11-23 | Founder approved scoped IG-01–03 integration under [[academy-organisation-email-administration-export-controlled-amendment-proposal|controlled proposal]]; v1.3 preserved. Candidate checks unexecuted; development and release remain separate. |
| v1.5 | 2026-11-23 | Founder approved scoped IG-05–09 integration under [[academy-milestone-sessions-learning-context-controlled-amendment-proposal|controlled proposal]]; v1.4 preserved. Candidate checks unexecuted; development and release remain separate. |
| v1.6 | 2026-11-23 | Founder approved scoped PD-01–05 integration under [[academy-persona-disclosure-handoff-continuity-controlled-amendment-proposal|controlled proposal]]; v1.5 preserved. Candidate checks unexecuted; development and release remain separate. |
| v1.7 | 2026-11-23 | Founder approved scoped ST-01–08 integration under [[academy-shared-persona-governance-controlled-amendment-proposal|controlled proposal]]; v1.6 preserved. Candidate checks unexecuted; development and release remain separate. |
| v1.8 | 2026-11-23 | Applied approved LC2 current-source corrections under [[academy-a11-fresh-baseline-legacy-reference-correction-batch-2|controlled proposal]] (D-441); remaining requirements and unexecuted checks retained. |
| v1.9 | 2026-11-23 | D-496 integrated ten approved governance actions and unexecuted checks; prior v1.8 is preserved unchanged. |
| v2.0 | 2026-11-23 | D-497 integrated ten approved support/organisation actions and unexecuted checks; prior v1.9 remains unchanged. |
| v2.1 | 2026-11-23 | D-498 integrated eleven approved organisation actions and unexecuted checks; v2.0 remains unchanged. |
| v2.2 | 2026-11-23 | D-499 integrated twelve approved learner-information and teaching actions and unexecuted checks; v2.1 remains unchanged. |
| v2.3 | 2026-11-23 | D-500 integrated twelve approved assessment and entitlement actions and unexecuted checks; v2.2 remains unchanged. |
| v2.4 | 2026-11-23 | D-501 integrated four approved entitlement role actions and unexecuted checks; v2.3 remains unchanged. |
| v2.5 | 2026-11-23 | D-508 integrated twelve approved scoped access and shared isolation conditions and unexecuted checks; v2.4 remains unchanged. |
| v2.6 | 2026-11-23 | D-514 integrated approved sensitive support and emergency conditions and unexecuted checks allocated to this specification; prior version remains unchanged. |
| v2.7 | 2026-11-23 | D-520 integrated twelve approved platform governance role/action handoffs and unexecuted checks; v2.6 preserved. |


## Filename consolidation record

This canonical file retains the latest locked revision (v2.7) and its approved in-file version metadata. The preceding linear revisions were compared and removed from the working tree; their original contents remain available in Git history. This filename consolidation does not change any requirement, decision, or approval scope.
