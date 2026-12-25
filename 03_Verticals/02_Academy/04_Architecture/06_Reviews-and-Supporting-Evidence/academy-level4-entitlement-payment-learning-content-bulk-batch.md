---
title: "Academy — Level 4 entitlement, payment, learning and content bulk batch"
version: "1.1"
status: locked
supersedes: "[[academy-level4-entitlement-payment-learning-content-bulk-batch]]"
---

# Level 4 bulk batch: entitlement, payment, learning and content

> **D-541 clock reconciliation:** controlled successor applies the approved clock rules at stated scope. Other source approvals and unresolved options remain; no implementation or test is authorised. [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]] governs.


> **Founder-approved working extraction (D-527), at its stated scope.** Open design questions and proposed structures remain open; approval does not approve SQL, new grants, implementation, tests or release. The earlier draft is preserved.

## Status and source authority

This is a connected extraction and design workpack, not a new approved requirement or a completed physical schema. It follows the [[academy-level4-foundation-and-first-bulk-design-batch|Level 4 working model and identity batch]]. Existing approved rules prevail; older data/contract designs are approved only at their stated scope, with proposed fields, keys, status values and unexecuted tests. Later controlled specifications supplement them. Where an exact mapping or decision is not established, it remains open rather than being invented. Onboarding and its payment-stage experience are deferred to the frontend/product discussion; payment facts below do not prescribe its screens or fields.

**Primary sources:** [[academy-data-dictionary-entitlement-payment|entitlement dictionary]], [[academy-data-design-entitlement-payment|entitlement data proposal]], [[academy-contract-design-organisation-payment|organisation/payment contracts]], [[academy-organisation-programme-entitlement-detailed-specification|current organisation specification]] (including L3AE, L3AH, L3I-17 and L3J-26), [[academy-payments-communications-detailed-specification|payments specification]], [[academy-data-dictionary-content-learning|content dictionary]], [[academy-data-design-content-learning|learning data proposal]], [[academy-contract-design-learning-assessment|learning contracts]], [[academy-content-learning-delivery-detailed-specification|current content and learning specification]], [[academy-postgresql-enforcement-policy-design|enforcement policy]] and [[academy-developer-design-shared-conventions|shared conventions]]. Follow linked approved programme standards and source rules, not this summary alone.

## 1. Connected candidate records and relationships

These are existing proposed records, not approved SQL or an exhaustive list. A reference identifies a relationship; it is not permission to read, write, download or infer the related data. `?` indicates a conditional reference in the existing proposal, not a decision that every case can omit it.

| Existing candidate | Key information and relationship | Design boundary / next detail |
|---|---|---|
| `invitation` | Organisation, issuing actor, address key, issue/expiry and acceptance/cancellation state. | Seven-day rule from Academy issue/queue, not delivery; prevent in-scope pending duplicates and associated-address conflict without enumeration. Exact deadline, pending address reservation and delivery failure handling remain open. |
| `invitation_programme` | Invitation ↔ selected programme, composite candidate key. | Multiple selected AG/FDE entitlements can share a single invitation and seat; this link does not grant study. |
| `seat_allocation` | Organisation, optional invitation and account, state and dates. | Reservation and allocation are proposed lifecycle states. One live reservation per invitation; retain a shared seat while another programme entitlement remains. Races and reconciliation need design. |
| `programme_entitlement` | Account, programme, optional seat, source and start/expiry. | Sponsored access needs the appropriate organisation/seat/account relationship. Payment, allocation, access eligibility and start are separate facts. Programme identity and version linkage require precise reconciliation with `programme_version`. |
| `completion_verification` | Account, programme, status, verifier and evidence reference. | Verified full AG completion is a separately authorised fact for later FDE learner study; evidence access is separately controlled. Formal decision and certificate are different facts. |
| `payment_record` and `payment_attempt` | Purchase/payment fact plus separately traceable attempts and external references; account or organisation references as applicable. | Verify source; an unknown provider outcome is uncertain. A provider event or browser success does not itself create entitlement. Provider-reference uniqueness, financial precision and retention remain open. |
| `credit_event` | Organisation, seat, programme, formal-removal reference, weighted progress, weight version, credit and human decision. | Programme-specific effect at formal removal, not suspension; approved weights and concurrency needed. Value, precision, expiry, adjustments and accounting remain open. |
| `programme_version` and `lesson_version` | Programme identity/version → ordered lesson identity/revision and source. | Approval, publication and access are distinct. Preserve the learner's enrolled version unless a governed transition or approved correction applies. Define current publication and version selection without overwriting history. |
| `script_version` and `audio_revision` | Lesson → script version → audio revision, with QC/approval references and proposed asset key. | An asset key is not proof of uploaded or approved audio, nor permission to access it. Source lineage, authorised publication and storage checks remain independent. |
| `learning_progress` | Account + lesson version + activity, status/position and possible correction reference. | Keep account/version scope; same-account free progress remains after purchase under applicable source. Progress is neither formal pass nor permission to copy another account's history. |
| `learning_preference` and `preference_control` | Account, optional programme scope, purpose and personalisation setting. | Optional authorised context only; turning off use and requesting removal differ from deleting separately required progress, assessment or audit. No automatic personal/sponsored or persona memory sharing. |

## 2. Entitlement and payment: action-to-data trace

This is an extraction of the cited operation contracts and current specifications, not a new policy or transport. All writes require current actor, action, account/organisation and other applicable conditions; retries must not duplicate effects. The details of idempotency storage, transaction and provider integration remain unselected.

| Flow / existing operation | Required inputs and independent checks | Result and failure boundaries |
|---|---|---|
| Organisation verification / `organisation.submit_verification` | Eligible registrant and appropriately scoped evidence; separate human review. | Pending request is not verified organisation; 24 working hours is not automatic approval. Without verification, paid organisation actions and invitations are unavailable. |
| Purchase / `payment.confirm` | Associate purchase with the correct account or organisation and applicable commercial basis. Trusted provider event or authorised manual verification, not browser assertion. Razorpay is the approved payment direction; actual integration is not selected. | Store verified or uncertain payment fact separately from entitlement/activation. Duplicate notifications preserve individually traceable attempts without duplicate effects; unknown outcome requires reconciliation. Invoice-basis custom quote defaults to manual receipt verification before approving invitations. |
| `invitation.issue` | Owner/admin or specifically delegated coordinator; current organisation verification, applicable payment approval, address eligibility, available seat and selected entitlements. | Proposed atomic invitation plus one reservation; safe refusal for address conflict. Independent delivery may fail: issue/reservation is not proof of email delivery. Competing last-seat attempts must not over-allocate. |
| `invitation.accept` / `invitation.cancel_or_expire` | Learner accepts their own valid invitation using an eligible separate sponsored account; authorised cancellation or controlled expiry has its own authority. | Sponsored AG validity begins on the learner’s acceptance; activation/access remain separately checked. Cancellation or expiry before acceptance releases reservation once. A new invitation after expiry requires new checks. Competing acceptance and expiry need a safe single outcome; exact boundary remains open. |
| `programme.start` | Correct account, programme, valid entitlement and applicable prerequisites; sponsored acceptance where required. | Direct AG validity begins at purchase; sponsored AG begins at learner acceptance; FDE in direct or sponsored AG + FDE bundles begins when the learner starts FDE. Each period is one year; preview does not start validity. Exact FDE action, evidence, clock precision and exceptions remain open. |
| Paid activation | Apply the specific source action: Super Admin and Operations conditional; listed Founder, organisation and learner roles have no grant under that action. Verified payment or controlled reconciliation and other required conditions apply. | No activation based on a client success assertion or a general management role. Payment may succeed while access is delayed; show known status and route investigation rather than requesting repeat payment merely because activation is delayed. See Organisation L3AH-05 and PC-01/04. |
| Allocation / `entitlement.remove` | Apply action-specific authority and current organisation scope; verify valid programme entitlements or credits. Formal removal by authorised actor is different from suspension. | Formal removal calculates per-programme credit with approved weighted paid-content progress. At ≤20%: one credit; >20%–50%: half; >50%: none. Combine halves only within the same programme. Retain the seat if another entitlement remains; final removal ends allocation. No credit calculation merely from suspension. |
| Suspension / restoration / expiry | Apply the distinct suspension or revocation action, current scope and conditions, and authorised restoration. | Original validity does not automatically pause on suspension unless Quintuple approves an exception. Expiry does not create an automatic renewal or charge. Certificate access is separately governed. |
| General programme management / reporting | L3I-17 permits Super Admin within scope; Founder and Operations are conditional, Auditor has no grant under that action; Operations is limited by delegation. L3J-26 permits owner/admin scoped report view; coordinator conditional on delegation/scope; learner role has no grant under that organisation action. | Apply the specific downstream action and all other conditions independently. Approved reporting fields/purposes are separate; no implicit access to private chats, raw answers or faculty notes. |

Payment source PC-06 provides AG separately and the AG + FDE learner bundle; a purchase does not prove AG completion or open later FDE study. Programme credit is not a standalone FDE purchase or an entitlement to another programme. Actual prices, taxes, discounts, credit value, refunds, terms and provider mechanics remain separately governed.

## 3. Learning and content: action-to-data trace

| Flow / operation | Inputs and independent checks | Outcome and failure boundary |
|---|---|---|
| `lesson.access` | Actual learner/account, requested lesson/version/delivery, email verification, current applicable entitlement and programme prerequisites. | First two AG/FDE lessons have the verified-email free rules: written text and prepared English audio, without teaching Tutor. Later FDE learner study needs verified full AG completion plus applicable access; purchase alone is insufficient. Recheck current access as needed; session timing and revocation mechanics need design. |
| `content.retrieve` | Authorised learner/persona, purpose, current task, actual content category and approved version. | Return minimum permitted content/provenance; metadata or database access is not permission to fetch an object. Do not expose protected keys, unpublished materials or unrelated context. Actual denial and unavailable checks are distinct. |
| Publication and audio | Approved programme/lesson and script lineage; separate audio QC, approval and actual upload evidence. | Written English is authoritative in the source proposal. A planned asset key is not a published object; do not overwrite approved revisions or silently change scripts. Publication transitions and object access need detailed design. |
| `progress.record` | Current account/lesson version, applicable activity and authorised update; safe retry identity. | Record actual progress, not formal pass. Preserve same-account/version free progress after purchase; do not copy to a sponsored/personal account. A failed save must not be represented as saved. |
| Progress correction | Specifically authorised Quintuple personnel, evidence and reason; independent action/scope and relevant D-513 conditions. | Traceable correction, not silent history rewriting. Assess consequences for credit, assessment and notification under approved current conditions; ordering and actual adjustment authority remain open. See Organisation OE-20 and [[academy-progress-correction-and-removal-credit-boundary-batch-v1.0|D-513 conditions]]. |
| Optional learning context | Applicable account, purpose, learner controls and separately authorised personalisation. | Stop optional use when disabled; correction/removal routes are distinct from deleting independently required records. Do not infer permission to use sensitive circumstances or private chats as general memory. |
| Version change | Approved source version, relevant impact on lessons/scripts/assessment and appropriate authority. | Preserve enrolled version unless governed transition or approved correction is arranged; no silent migration or automatic regeneration of every asset. |

## 4. Cross-domain worked paths and candidate checks

These are **unexecuted design scenarios**, not evidence of control operation. They supplement rather than replace source tests.

| Scenario | Expected boundary to design and later verify |
|---|---|
| B01 — free preview, purchase and later starts | Verified-email learner accesses permitted preview without teaching Tutor. Direct AG validity starts at purchase; FDE bundle validity starts when that learner starts FDE. Payment evidence and activation/access remain independently checked. Preserve same-account free progress where applicable. |
| B02 — FDE purchase before AG completion | Eligible purchase may exist, but later FDE learner study remains blocked until verified full AG completion and other conditions; do not confuse separate experienced-entry FDE FQP pathway with learner completion. |
| B03 — final seat and duplicate invitation | Two concurrent invitations compete for one available seat; only permitted allocation effect occurs, duplicate retry does not reserve twice, and response does not reveal whether an unrelated address has an account. |
| B04 — acceptance races expiry | Check validity and scope at transition; acceptance and expiry cannot both create incompatible outcomes or release an accepted seat. Seven-day edge, clock and race ordering require a controlled design decision. |
| B05 — confirmed payment, delayed access | Verify trusted payment independently; if activation cannot be confirmed, show only known state, retain evidence and route investigation. Do not charge twice or claim access is active. |
| B06 — sponsored/personal boundaries | Same person operates separate accounts; organisation report remains within independently approved fields and scope. Do not transfer progress, private chats, answers or assessment notes through sponsorship. |
| B07 — credit thresholds and shared seat | Test exactly 20%, just above, exactly 50% and just above using approved weights. Removing one programme keeps remaining entitlement and seat; final removal ends allocation. Suspension alone generates no removal credit. Precision remains unresolved. |
| B08 — asset and version safety | Planned audio path without confirmed approved upload cannot be served as completed audio; a revised lesson cannot silently replace the enrolled version or make protected content publicly retrievable. |
| B09 — revoked or missing authority | Recheck action, actor and current account/organisation context; stale or forged scope cannot access protected lesson, mutate entitlement or read reports. Check storage/service paths independently of database controls. |
| B10 — correction and retries | An authorised progress correction retains reason and follows D-513; evaluate any impact on removal/credit under current authority. Repeated payment, progress or removal requests must not duplicate effects; reconciliation and exact ordering require design. |
| B11 — lapse and certificate | Paid term ends or sponsored entitlement is removed; do not infer automatic renewal, sponsor access to all history, or automatic certificate loss. Apply independently authorised certificate and privacy rules. |

## 5. Open design work and decision preparation

| Work item | Why it matters / source boundary |
|---|---|
| Programme identity/version mapping | Existing entitlement uses `programme_id` while learning uses `programme_version_id`; define exact referential mapping, enrolment/version selection and governed migration without inventing a foreign key. |
| Transaction boundaries and retries | Specify last-seat reservation, acceptance/expiry races, duplicate provider events, removal and progress correction with trusted actor, correlation, atomicity and reconciliation across external effects. Exact storage and transport remain open. |
| Clock and state rules | Define invitation expiry edge, actual FDE start action, trustworthy purchase/acceptance evidence, timezone/precision, in-flight revocation and applicable exceptions. Do not choose a new value as if approved. |
| Credit calculation | Obtain approved per-programme weights and decide precision, versioning and correction/reconciliation order; commercial value, expiry, refunds and accounting require authorised financial/legal decisions. |
| Payment and communications | Resolve provider verification, reference scope, uncertain outcomes and status/notice delivery. Existing communications functional specifications and delivery contract remain drafts; do not imply approval, provider delivery or SLA. |
| Content and assets | Define approved version selection, upload/approval proof, storage permission, accessibility and version transitions; object reference cannot itself authorise access. |
| Privacy, lifecycle and reports | Define minimal fields, recipient/purpose, retention/legal basis, correction and disposal. Sponsor reports need separately approved fields; account and organisation isolation applies at each boundary. |
| Exact operation coverage | Existing named contracts are a partial family, not an exhaustive API. Specify missing scoped actions and negative/failure cases only where actual workflows require them; no assumed grants. |

Business/authority decisions should be grouped for the Founder with viable alternatives and implications when the underlying analysis is ready; technical and specialist review items should not be misrepresented as Founder-approved choices. Next bulk batch: assessment/qualification and persona/safety, then cross-domain reconciliation. This work does not establish Level 4 completion, implement controls, execute tests, authorise development or grant release.


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.1 | 2026-11-23 | Apply D-541 clock clarification at stated scope; preserve predecessor and independent design/review gates. |


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier working-tree revisions in this topic family were removed after comparison; their prior contents remain available in Git history. Filename consolidation does not change the recorded decision, approval scope, or authority.
