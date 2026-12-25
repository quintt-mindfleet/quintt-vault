---
title: "Academy — Organisation, Programme and Entitlement Detailed Specification"
type: vertical-kb
status: locked
version: v2.5
supersedes: "Prior locked revision v2.4; removed from the Vault working tree after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, cfopod, legalpod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture]]", "[[academy-product-scope-and-first-release-boundary]]", "[[academy-sys-03-learner-organisation-architecture]]", "[[academy-sys-04-programme-entitlements-architecture]]", "[[academy-identity-account-access-detailed-specification]]", "[[academy-pmo-master-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Payments-and-Entitlements/academy-organisation-programme-entitlement-detailed-specification.md"
tags: [academy, specification, organisation, entitlements, programme, traceability, locked]
---

# Academy — Organisation, Programme and Entitlement Detailed Specification

> **D-553 controlled clarification:** In paid direct/sponsored AG FQP and FDE FQP, the one-year period begins with the eligible candidate’s deliberate FQP start. FQP credits are limited to their original FQP role pathway; halves combine only in the same programme and pathway while both are valid. [[academy-fqp-start-and-credit-pathway-controlled-amendment-v1.0|D-553]] governs. Event evidence, actual offers and implementation remain open.

> **D-552 controlled clarification:** Eligible same-programme half credits combine only while both are valid; each retains its own originating expiry. The same formal-removal bands apply to eligible paid sponsored AG FQP/FDE FQP with the approved pathway weights; D-553 selects deliberate eligible paid FQP start and original-role-pathway-only credit use; actual offers and technical details remain open. [[academy-fqp-and-half-credit-expiry-controlled-amendment-v1.0|D-552]] governs. No implementation or test is authorised.

> **D-551 approved weights and communication requirements:** [[academy-four-programme-credit-weight-proposals|Four programme tables]] and [[academy-communications-business-event-review-bulk|business-event requirements]] are approved at stated scope; source-version mapping, specific FQP offer/sponsorship eligibility and communication templates remain separate. No build or release authorised.

> **D-549 controlled amendment:** Invitation acceptance is valid before the 168-hour expiry and expired at/after it; programme years use the approved anniversary rule; eligible unused programme credit expires at the removed learner’s original same-programme expiry; Founder or Platform Super Admin may approve a special programme-access extension individually. Details, limitations and unresolved cases: [[academy-founder-clock-credit-and-exception-decisions-v1.0|D-549]]. [[academy-founder-solo-stage-review-timing-decision-v1.0|D-550]] governs optional external-review timing without waiving mandatory obligations or substantive safeguards.

> **D-547 controlled clarification:** invitation expiry is exactly 168 elapsed hours after Academy issue/queue, not confirmed delivery. D-549 selects before-expiry validity; event evidence, race handling and recovery remain open. [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547]] governs; no test or build is authorised.

> **D-546 controlled clarification:** In direct or sponsored AG + FDE bundles, FDE validity begins when the eligible learner deliberately initiates FDE. First paid-activity access alone was not selected as the trigger. Interaction, evidence and exact clock details remain open; [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] governs over older conflicting wording. No build or test is authorised.

> **D-541 controlled clock update.** Direct learner AG validity begins at AG purchase, including the AG component of a direct AG + FDE bundle. For sponsored prepaid learners, AG begins when that learner accepts the invitation, not at the organisation’s earlier bulk purchase. FDE in an AG + FDE learner bundle, direct or sponsored, begins when the learner starts FDE. Each remains one year; free preview does not start a clock. Apply payment verification, acceptance, access authority and FDE prerequisites independently. The seven-day invitation period begins when Academy issues/queues the invitation, not at confirmed delivery. Earlier clock statements in predecessor documents are historical. Details and separate gates: [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541 clock amendment]].


> **Founder-approved initial detailed specification, not build-ready.** Covers SYS-03/CMP-04–05 and SYS-04/CMP-06–08, including their boundaries with payments, content and formal assessment. It builds on the [[academy-identity-account-access-detailed-specification|approved initial identity specification]] without changing it. Source authorities, including [[academy-authorization-architecture|Authorization]] §§2, 4–5 and [[academy-product-scope-and-first-release-boundary|Product Scope]], prevail if this synthesis conflicts. Trace is for the selected decisions listed, not an exhaustive audit. Acceptance checks are candidates, not executed evidence.

## 1. Key distinctions

- A **learner seat** represents one sponsored learner allocation; it can carry multiple **programme entitlements**. A reserved seat, paid entitlement, programme start, eligibility to study, progress and verified completion are different facts. One is not proof of the others.
- A **programme credit** is programme-specific under the approved removal rules. A free allocation or credit for one programme is not an automatic entitlement to another programme or a standalone FDE purchase.
- An **organisation verification** confirms the organisation and registrant authority through Quintuple's process. A verified email alone is not organisation verification, and an organisation cannot appoint Quintuple faculty or assessors.
- **Formal completion**, certificate issuance, FQP qualification and individual assignment are distinct. Assessment evidence and human decisions belong to SYS-07; SYS-04 consumes verified eligibility facts, not raw assessment evidence by default.

## 2. Detailed requirements and selected decision trace

| ID | Requirement / source | Components; checks | Remaining detail |
|---|---|---|---|
| OE-01 | Allow organisations to self-register with safeguards; Quintuple verifies organisation and registrant authority using suitable evidence. Unverified organisations may explore free access subject to email verification, but cannot perform paid organisation actions or send invitations. **D-006–007**, **D-016**, Authorization §§4–5. | CMP-04/05; OE-T01 | Evidence alternatives, privacy, exact ordering and abuse controls; PAN/GST are not universally mandatory. |
| OE-02 | Use the published working calendar for the Founder-directed 24-working-hour verification timeline beginning when required information is submitted. Notify on delay or missing information; time passing does not approve an organisation. **D-007**, **D-016**, **D-049**. | CMP-04/23; OE-T02 | Working hours, holidays, clock pauses and capacity are not yet defined or a demonstrated service level. |
| OE-03 | Provide authorised representatives verification status and next steps, seats, invitations and appropriately scoped sponsored-learner progress. Sponsor access does not by default include raw answers, private Tutor chats or faculty notes. **D-049**, **D-056**, Authorization §§2–4. | CMP-04/05/26; OE-T03 | Exact report fields, exports and privacy/retention review remain. |
| OE-04 | Organisation owner/admin, or coordinator with specific delegation, may invite only with current organisation verification, applicable payment approval, seat availability and selected entitlement conditions. One invitation reserves one seat and may carry AG and FDE entitlements. **D-009**, **D-050**, **D-109**, Authorization §5.2. | CMP-05/07; OE-T04 | Atomic reservation, entitlement availability, inviter roles, payment contract and exact issue time require design. |
| OE-05 | Invitation expires after exactly 168 elapsed hours from Academy issue/queue; acceptance is valid before and expired at or after that instant (D-549); cancellation or expiry before acceptance releases reservation. Resend after expiry is a new invitation/reservation with fresh availability, entitlement and email checks. Expired invitation tells learner to contact organisation representative. **D-009**, **D-112**, **D-541**. | CMP-05/07; OE-T05 | Issue/queue is not provider acceptance or delivery. Exact timestamp/timezone, edge races, delivery failure and reconciliation need design. |
| OE-06 | Reject invitation to an address already associated with an Academy account, including inactive verified or expired-but-associated secondary; provide privacy-safe next step. Prevent duplicate pending invitation. **D-097**, **D-105**, Authorization §5.2. | CMP-01/05; OE-T06 | Handling never-verified/pending associations and duplicate scope remain open; see identity spec. |
| OE-07 | Sponsored learner accepts the invitation and uses a separate B2B account and email, without automatic personal or cross-organisation history merging. Sponsored AG validity begins on that learner’s acceptance; FDE validity in a bundle begins when the learner starts FDE. Entitlement activation and access checks remain independent. **D-050**, **D-088**, **D-541**. | CMP-04–06; OE-T07 | Define exact acceptance/onboarding/activation order, event evidence and concurrent acceptance outcomes. |
| OE-08 | AG learner purchase may be separate; FDE learner purchase requires AG + FDE learner bundle for both B2C and B2B. Payment or bundle purchase does not itself establish full AG completion or permit later FDE study. **D-013**, **D-377–381**, Authorization §5.1. | CMP-06–08/22; OE-T08 | Actual prices and payment mechanics remain open; separate FDE FQP entry routes are not altered. |
| OE-09 | At time of access, enforce applicable entitlement, verified identity and context. First two AG and FDE lessons are free under verified-email access rules, written/prepared audio without teaching Tutor. FDE study beyond free preview requires verified full Quintuple AG completion including formal requirements; certificate can be pending; no external credential/prior-learning substitute approved now. **D-007**, **D-377–381**. | CMP-01/06/08/09–10; OE-T09 | Verification evidence, dispute resolution and operational status transition need design. Do not treat FDE FQP experienced entry as the FDE learner-study gate. |
| OE-10 | Paid validity is one year per programme. Direct learner AG validity begins at AG purchase, including the AG component of a direct AG + FDE bundle. For sponsored prepaid learners, AG begins when that learner accepts the invitation, not at the organisation’s earlier bulk purchase. FDE in an AG + FDE learner bundle, direct or sponsored, begins when the learner starts FDE. Each remains one year; free preview does not start a clock. Apply payment verification, acceptance, access authority and FDE prerequisites independently. **D-021**, **D-541**. | CMP-06; OE-T10 | FDE deliberate-start event evidence and interaction design, trustworthy purchase/acceptance evidence, timezone, trustworthy event evidence, exact programme-expiry edge, notices and extension execution require design. The annual expiry uses the same calendar date/time next year, or 28 February following a 29 February start (D-549). |
| OE-11 | Preserve free-lesson progress after purchase within the same account and programme version. Learner remains on enrolled version unless an approved transition is arranged; necessary approved corrections are recorded and appropriately notified. **D-021**, **D-023**. | CMP-06/09–10; OE-T11 | Define transitions, correction process, source provenance and progress reconciliation without transferring cross-account history. |
| OE-12 | Count learner seats, not programme entitlements, for each new organisation request: up to 25 uses standard Razorpay rate direction; above 25 requires a custom quote. Separate requests do not accumulate. For invoice-basis custom quote, authorised organisation user accepts and Quintuple manually verifies payment by default before approving invitations. **D-008**, **D-014**, Authorization §§5.1–5.2. | CMP-07/22; OE-T12 | Prices, discounts, provider integration, exceptions and quote/payment reconciliation are not approved. |
| OE-13 | On formal programme removal, calculate credit from completed paid-content progress for that programme: **0–20% inclusive = one full credit; >20–50% inclusive = half; >50% = none**. Eligible full/half credit is issued under the rules without additional case-by-case approval. D-551 approves the [[academy-four-programme-credit-weight-proposals|scoped programme weight tables]], including AG M08 stages; verify actual enrolled/released version and applicable paid units before affected sale. Show organisation programme, band and returned credit (D-549–D-551). **D-084**, Authorization §5.4. | CMP-07/10; OE-T13 | Confirm version-specific paid-unit mapping and completion evidence, exact calculation, corrections, audit and financial terms. Do not substitute general progress for paid-content weight. |
| OE-14 | A seat may hold multiple programme entitlements. If AG alone is removed, assess AG credit while same learner seat and FDE entitlement remain active. On removal of final entitlement, end that learner's allocation and assess that programme's credit. **D-010**, **D-079–080**, Authorization §5.3. | CMP-07; OE-T14 | FDE study still requires current applicable access conditions; credit and seat reuse need distinct records. |
| OE-15 | Credits remain programme-specific; two otherwise eligible half credits for the same programme can combine only while both are valid; each retains its own original expiry and the later half remains after the earlier expires unused (D-552). AG or FDE credit may contribute to its eligible component of an AG + FDE learner bundle, but does not alone grant the other component or standalone FDE learner purchase/access. An ended allocation can be reassigned only with required valid entitlements/credits. **D-081**, **D-083**, Authorization §5.4. | CMP-07; OE-T15 | Unused credit expires at the removed learner’s original same-programme expiry. D-552 applies the same formal-removal bands to eligible paid sponsored AG FQP/FDE FQP using the approved role-path weights; D-553 starts each paid FQP on deliberate eligible candidate initiation and restricts its credits to their original role pathway. Actual offer, event evidence, valuation, fractional accounting and application remain open. |
| OE-16 | Temporary suspension is distinct from formal removal: no automatic credit calculation; one-year validity does not automatically pause and original expiry remains unless Quintuple approves an exception. Disclose before purchase. Authorised owner/admin or Quintuple through controlled support may restore within scope. **D-025**, **D-109–110**, Authorization §5.5. | CMP-04/06/07; OE-T16 | Reasons, notices, scoped restoration, exception authority and audit need design. |
| OE-17 | Earned certificates remain independently accessible after paid content/Tutor expiry and retainable after sponsorship ends under applicable rules; do not keep sponsor learning-record access merely to deliver them. Renewal or re-enrolment is elective, not automatic charging. **D-022**, **D-057**, **D-093**, Authorization §§2, 5. | CMP-06/17/23; OE-T17 | Certificate verification/delivery and post-departure identity need SYS-07 and legal/privacy review. |
| OE-18 | Authorised organisation may nominate experienced staff; only after Quintuple accepts the nomination for relevant pathway does complimentary access cover AG, FDE and both FQPs. Allowance counts total eligible paid learner seats including unassigned: <10 = 0; 10–24 = 1; 25–49 = 2; 50–74 = 3; 75–99 = 4; 100–124 = 5; one additional at each later 25-seat boundary. Quintuple reviews reductions before changing faculty access. **D-012**, **D-052**. | CMP-05–07/16; OE-T18 | Define eligible-seat lifecycle, nomination/acceptance, notice and FQP-specific gates. Complimentary access does not appoint or qualify. |
| OE-19 | AG FQP study requires verified full AG completion including formal requirements; certificate issuance may follow. Provisional acceptance of an eligible AG + AG FQP bundle before completion can permit purchase, not FQP study or role assignment. Experienced technical entrants may access FDE FQP through application and practical pre-check without completing FDE. **D-018–019**, **D-024**, **D-082** and controlled FQP source. | CMP-08/16; OE-T19 | Detailed eligibility, verification evidence and individual assignment belong to SYS-07/FQP group; D-553 selects deliberate eligible FQP start for paid pathways; no external substitute for FDE learner study is implied. |
| OE-20 | Specifically authorised Quintuple personnel may correct recorded progress on evidence, with reason and audit; learners and organisations do not directly change completion by default. **D-111**, Authorization §5.6. | CMP-10/20; OE-T20 | Determine implications for credit, assessment, notification, review and correction ordering without rewriting past facts silently. |
| OE-21 | Offer an AG + AG FQP faculty bundle; a suitable AG FQP-only route may be available to candidates who have already completed AG. Eligible experienced technical candidates can obtain FDE FQP without buying the AG + FDE learner bundle after the applicable application and practical pre-check. Purchase or nomination is not role qualification or assignment. **D-019**, **D-024**, [[academy-programme-entry-assessment-gaps-specification|GAP-02]]. | CMP-08/16/22; OE-T21 | Eligibility/selection, trustworthy deliberate FQP start evidence, approved commercial terms and implementation. AG FQP study remains gated by verified full AG completion including formal requirements; certificate may be pending. FDE FQP experienced entry is not FDE learner study. |
| OE-22 | For self-funded faculty applicants, Quintuple confirms eligibility for the selected pathway and any claimed experience-based discount before payment. Verify teacher certification or practice and duration using suitable evidence, without requiring a single prescribed certificate. **D-020**, GAP-03. | CMP-16/22; OE-T22 | Accessible alternatives, minimum evidence, retention, review/appeal, actual payment flow and authorised reviewer. Provisionally accept an eligible AG + AG FQP bundle purchase before completion where applicable, without unlocking FQP study early. |
| OE-23 | An organisation may permit personal email domains for invited learners, including where it has no company domain. Adding a B2B secondary requires organisation approval. **D-092**, IG-01. | CMP-01/04/05; OE-T23 | A domain alone does not prove affiliation or email ownership. Apply independent verification, one-address-per-account, separate personal and sponsored accounts, current organisation policy, invitation, seat and entitlement rules. Define authorised approver and approval lifecycle; preserve IA-05 sequencing. |
| OE-24 | Restrict organisation reporting exports to approved fields and independently authorised scope; record an audit of the export. **D-108**, IG-03. | CMP-03/04/20; OE-T24 | Define export fields, recipient and purpose checks, audit scope, retention, privacy/legal review and secure delivery. Raw answers, private Tutor chats and faculty notes are not available by default. No export permission or field list is granted here. |
| OE-25 | No prior programming experience is a general entry requirement for FDE learner study, and no prior AI or governance experience is a general entry requirement for AG. **D-128**, AD-01. | CMP-06/08/26; OE-T25 | Preserve programme-specific requirements, FDE learner bundle, free preview and verified full AG completion including formal requirements before later FDE study; certificate may be pending. The experienced FDE FQP pathway retains its distinct application and practical pre-check. Required devices and activities still apply. |

## 3. Conceptual lifecycles and interfaces

These are proposed logical distinctions, not a schema, API or approved new financial policy.

| Subject | Facts and transitions to distinguish | Safeguard / dependency |
|---|---|---|
| Organisation verification | Registration → information required/submitted → human review → verified or further information; delay may be notified. | Only actual Quintuple verification permits paid organisation actions/invitations. No timeout auto-approval. Current scope and role checked for each action. |
| Invitation and reservation | Eligibility check → fresh invitation and seat reservation → accepted, cancelled or expired; later resend is a new invitation. | Pending duplicates and associated-email conflicts blocked; cancellation/expiry before acceptance release the original reservation. Define race handling to avoid double allocations. |
| Purchase, programme and entitlement | Trusted payment/approved commercial basis → available entitlement → approved programme-specific validity anchor → expiry or approved exception; access conditions checked independently. | Direct AG starts at purchase; sponsored AG at learner acceptance; FDE in either bundle when learner starts FDE. Payment comes from SYS-10, not a browser assertion. Exact technical order and event evidence remain open. |
| Study eligibility | Identity + current context + free-preview or relevant entitlement + programme-specific prerequisites. | Beyond FDE preview, independently verify full AG completion; certificate issuance is separate. Failure or missing required evidence blocks affected access, not independently permitted preview or human support. |
| Suspension and removal | Temporary suspension/restoration differs from formal programme removal. Programme-specific removal may leave other entitlements and the same allocation; final removal ends allocation. | Do not calculate credit on suspension or automatically pause paid clock; recheck permission, notify as applicable and preserve evidence of formal removal. |
| Credit and reassignment | Calculate each removed programme against approved weighted paid-content rules; maintain full/half/none and programme identity separately from seat availability. | Combine eligible halves only within the same programme while both remain valid, retaining individual expiries; reassign only with valid required entitlements/credits; no assumed monetary value; unused credit expires at the removed learner’s original same-programme expiry (D-549). |
| Nomination, qualification and assignment | Eligible seat allowance → nomination → Quintuple pathway acceptance → applicable FQP/prerequisite → qualification → individual assignment. | States are separate: no organisation appointment, automatic qualification, unlimited free access or shortcut around applicable pathway rules. |

## 4. Candidate acceptance cases — not executed

| ID | Given / when | Expected outcome |
|---|---|---|
| OE-T01 | An organisation has a verified email but no Quintuple organisation verification. | Free experience remains subject to its rules; paid organisation actions and invitations unavailable. |
| OE-T02 | Required information was submitted, 24 working hours elapse, or more evidence is needed. | Use published calendar and notify on delay/missing information; do not automatically verify. Exact clock boundaries await decision. |
| OE-T03 | Sponsor requests learner status and then raw assessment answers or private Tutor chats. | Return only authorised scoped reporting; no default access to raw answers/chats/faculty notes. |
| OE-T04 | A delegated coordinator with authority and available seat invites one learner for AG and FDE. | One eligible learner-seat reservation with selected entitlements; do not count as two learners. |
| OE-T05 | Pending invitation is cancelled or expires, and later resent. | Release prior reservation; new invitation gets fresh checks and fresh seven-day expiry, with safe learner status. |
| OE-T06 | Email already belongs to another account or is an expired-but-associated secondary, or duplicate invitation is pending. | Reject appropriately without exposing account details; no merging or double reservation. |
| OE-T07 | A sponsored learner already has a personal account and accepts a valid invitation using eligible separate email. | Preserve separate account/context and no transfer of personal history; sponsored AG validity begins on that learner’s acceptance, while activation/access remain independently checked and FDE validity begins when the learner starts FDE. |
| OE-T08 | Learner buys AG + FDE before completing AG. | Record valid purchase/entitlements subject to approved processes; purchase is not AG completion or a bypass of FDE study gate. |
| OE-T09 | Verified-email learner without AG completion requests FDE preview, then later FDE study. | Permit authorised first two written/prepared-audio lessons without teaching Tutor; block later study until verified full AG completion and other conditions. Pending certificate does not by itself block once completion is verified. |
| OE-T10 | A direct learner purchases AG + FDE; a sponsored learner later accepts an invitation for the same bundle; each later starts FDE. | Direct AG validity begins at purchase; sponsored AG begins at that learner’s invitation acceptance; each FDE validity begins when its learner starts FDE. Free preview does not start validity and independent eligibility/access rules remain. |
| OE-T11 | Same learner purchases in same account/version after free progress, versus uses a different sponsored account. | Carry progress within the same account/version; do not copy across separate accounts. |
| OE-T12 | Verified organisation requests 25 then 26 seats in separate requests, each learner with both programmes. | Count learners, not entitlements: 25 uses standard rate direction; 26 needs quote. Do not aggregate separate requests. Applicable invoice-basis quote follows manual verification default. |
| OE-T13 | Formal removal at exactly 20%, just above 20%, exactly 50%, and just above 50% paid-content completion. | Return full, half, half and no programme credit respectively; use approved programme weights. Precision and actual values require further design. |
| OE-T14 | Remove AG from learner with AG and FDE, then remove final FDE entitlement. | Assess AG credit, retain seat and FDE entitlement; on final removal end allocation and assess FDE credit separately. |
| OE-T15 | Combine AG and FDE half credits or attempt standalone FDE using only an FDE credit. | Do not combine different programme halves; no standalone FDE learner purchase or other programme entitlement follows from one credit. |
| OE-T16 | Learner is suspended, then restored after time passes. | No removal credit on suspension; original programme expiry continues unless authorised exception, and restoration requires proper authority. |
| OE-T17 | Sponsored learner departs or paid access expires after earning a certificate. | Preserve independently retainable/accessible certificate under applicable rules; no residual sponsor-record access solely for delivery and no automatic renewal charge. |
| OE-T18 | Eligible paid-seat totals are 9, 10, 24, 25, 49, 50 and then reduced. | Allowance 0, 1, 1, 2, 2, 3 respectively; reduction prompts Quintuple review before changing faculty access. Nomination alone is not appointment. |
| OE-T19 | Candidate buys provisionally accepted AG + AG FQP bundle before AG completion, or experienced technical entrant seeks FDE FQP without FDE completion. | AG FQP study waits for verified full AG completion; FDE FQP follows its separate application/practical pre-check pathway. Neither purchase nor nomination grants assignment. |
| OE-T20 | Learner, sponsor or unauthorised staff member tries to change completion directly; authorised Quintuple personnel correct on evidence. | Block unauthorised change; authorised correction records reason and audit; assess downstream impact under defined rules. |
| OE-T21 | One candidate has verified complete AG and requests a suitable AG FQP-only route; another eligible experienced technical applicant seeks FDE FQP without buying the AG + FDE learner bundle. | Consider each distinct route under its own eligibility rules and, for experienced FDE entry, application and practical pre-check. Purchase, nomination, study and formal qualification/assignment remain distinct. |
| OE-T22 | A self-funded applicant seeks a claimed 7+ year teacher discount before selected-pathway eligibility has been reviewed. | Quintuple confirms applicable eligibility and claimed discount before payment, using suitable minimal evidence and alternatives rather than requiring one prescribed certificate. No automatic rate or guarantee. |
| OE-T23 | Verified organisation without a company domain invites an eligible personal-domain address; learner later adds a B2B secondary. | Apply current organisation policy and independent email/organisation, uniqueness, invitation and seat checks; require organisation approval for secondary and preserve active-address-first verification. |
| OE-T24 | Sponsor requests an export containing raw answers or unrelated learner records. | Deny unauthorised fields and scope; independently authorised export uses approved fields and is audited without implying default access to chats or faculty notes. |
| OE-T25 | AG applicant lacks prior AI/governance experience and FDE learner lacks programming experience. | Do not reject on that general basis; apply published programme requirements and the full AG completion gate for later FDE study. Experienced FDE FQP entry retains its separate pre-check. |

Record expected/actual results and responsible human review when executed. Synthetic data preferred; real learner records require separate approval.

## 5. Open decisions and downstream work

- Define organisation verification evidence, published calendar, actual capacity, delegated authority and owner replacement without inventing mandatory documents or promising a proven SLA.
- Define invitation concurrency, pending email reservations, exact seven-day and one-year boundaries, FDE deliberate-start event evidence, trustworthy purchase/acceptance evidence and state reconciliation. Cross-check approved identity specification and payment contracts.
- Define programme weights and credit transaction/accounting rules, validity and valuation before seat sales; commercial prices, discounts, refunds and tax/legal treatment are not selected here.
- Determine trusted AG completion evidence and a human-reviewed route for missing/conflicting records. Existing learner continuity and migration require separate authority and assessment. Never infer completion from purchase or an external credential.
- Specify programme and FQP journey details, certificate delivery and human assessment separately; seek qualified privacy/legal/security review, then define test fixtures, operational procedures and build-readiness gates.

No clarification blocks drafting other groups; the decisions above must be resolved before affected implementation or sale. This document does not authorise database access, migration, deployment, sale or release.

## D-513 progress correction and removal credit conditions

These exact Founder-approved source conditions and unexecuted candidate checks supplement the existing specification. Related conditions are integrated in [[academy-content-learning-delivery-detailed-specification|Content and Learning v1.9]]; see the [[academy-progress-correction-and-removal-credit-boundary-batch-v1.0|approved D-513 batch]] for the complete set and open boundaries. [[academy-authorization-architecture|Authorization]] and [[academy-l2-progress-disclosure-and-correction|approved Level 2 progress/correction path]] govern, alongside current role, privacy and financial rules. No actual data access, correction, credit, refund, testing, implementation or release is authorised.

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3Y-05 | Correction request | Route an evidence-backed dispute about recorded progress to specifically authorised Quintuple personnel for review, rather than allowing a learner or organisation to alter completion directly by default. | OE-20 already requires evidence and authorised correction; request handling, accessible review route and capacity remain open. |
| L3Y-06 | Exact role authority | Evaluate the actual source correction action and separately held role, current scope and conditions. The Founder role alone is not a correction grant in that source row; Super Admin and Operations Admin are conditional. | Identity L3I-14 preserves the exact source cells, evidence, reason and audit; other independent role grants must be evaluated on their own terms. |
| L3Y-07 | Evidence, reason and trace | For an authorised correction preserve appropriate evidence and the reason and record the corrected result and required audit trace; do not silently rewrite the past. | OE-20 and L3I-14 already require evidence, reason and audit; exact record, retention, access and correction ordering remain open. |
| L3Y-09 | Formal removal and credit | On authorised formal B2B programme removal, use that programme’s applicable completed paid-content weighting and recorded completion to determine the approved credit band and show programme, band and credit returned. | OE-13 already defines 0–20% inclusive full, >20–50% inclusive half and >50% none; D-551 approves scoped weights and exact-fraction band comparisons; confirm released-version mapping and execution precision. |
| L3Y-10 | Separate accounts and suspension | Do not derive B2B removal credit from B2C progress or from temporary suspension alone. Two half credits combine only within the same programme under approved rules. | IA-01 and OE-15/16 already protect separate accounts, programme-specific credits and distinction between suspension and removal. |
| L3Y-11 | Uncertain inputs | When relevant eligible evidence or applicable weight is missing or inconsistent, show the uncertainty and route for authorised human investigation; do not fabricate progress, credit band or financial result. | OE-13/20 leave released-version weight mapping and corrections open; this connects the source uncertainty boundary to the credit handoff. |
| L3Y-12 | No automatic financial remedy | Progress correction or dispute is not itself a refund or automatic retrospective credit adjustment. Route financial implications to separately authorised human review under applicable rules. | PC-13 already requires human review of disputes and refunds; retrospective credit effects, concurrency and financial terms remain open. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3Y-T05 | An organisation coordinator attempts to directly alter a learner’s completed progress. | Do not grant correction by default; route evidence-backed request to specifically authorised Quintuple personnel. |
| L3Y-T06 | Founder acting only in the Founder role requests progress correction; an independently held role is also presented. | Do not grant from Founder title under this row; evaluate any separately held role, scope and source conditions independently. |
| L3Y-T07 | A correction is proposed without a reason, supporting evidence or required trace. | Do not complete the affected correction without required authority, reason, evidence and trace; no silent rewrite. |
| L3Y-T09 | Formal removal occurs at 20%, 50% and above 50% completed paid-content weight. | Apply respectively full, half and no programme credit under the approved bands; do not invent weights or rounding. |
| L3Y-T10 | A learner is suspended but not removed, or B2C progress is offered for sponsored credit. | Do not create removal credit from suspension or cross-account progress; separately assess any authorised formal removal. |
| L3Y-T11 | The evidence or version-specific weighting is inconsistent at removal. | Communicate uncertainty and route for authorised review rather than inventing a percentage, band or outcome. |
| L3Y-T12 | A corrected progress record leads to a demand for an automatic refund or backdated credit. | Refer the disputed financial consequence to authorised human review; no automatic refund or retrospective adjustment follows. |

## D-517 learner reporting field and role handoffs

These exact Founder-approved conditions and unexecuted candidate checks are allocated once across Organisation v1.5 and Assessment v2.2; apply them together with the [[academy-learner-reporting-field-and-role-handoffs-batch-v1.0|approved batch]], [[academy-identity-account-access-detailed-specification|Identity source rows]] and Support. Source role cells, separate permissions and unresolved legal and policy questions remain authoritative. No access, implementation, test or release is authorised.

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3AC-01 | Invitation and enrolment | Limit sponsored invitation/enrolment status to the relevant organisation and authorised reporting scope: owner/admin permitted, coordinator conditional, faculty assigned, learner own; assessor has no grant under this information row. | Identity L3K-32 already records exact cells; OE-03 gives scoped sponsor status and AF-21 gives faculty assignment boundaries. |
| L3AC-02 | Sponsored progress | For approved progress percentage and completed/pending modules use only sponsored-programme reporting fields and source scope: owner/admin permitted, coordinator conditional, faculty assigned, learner own; no assessor grant under this row. | Identity L3K-33 has exact cells; OE-03 already limits sponsor progress, while precise field and role exposure downstream remains to be specified. |
| L3AC-06 | Private Tutor conversations | No owner/admin/coordinator or assessor grant exists under the private-conversation reporting row; faculty access is conditional through approved escalation/sharing and learner access is own. | Identity L3K-37 and SG-15 protect ordinary private conversations; learner approval or another applicable controlled basis remains governed separately. |
| L3AC-07 | Private notes and inferences | Do not expose private faculty notes or detailed Tutor inferences to sponsors by default. Faculty, assessor and learner access is conditional on documented need under the source; learner access and correction rights need policy review. | Identity L3K-38 and OE-03 preserve sponsor restrictions; do not invent a general learner denial, entitlement or privacy policy. |
| L3AC-08 | Personal and other organisation records | Organisation roles do not confer access to personal B2C learning or another organisation’s learning under the source row; a person’s own separate account is conditional and independently checked. | Identity L3K-39 and IA-01 separate accounts and prohibit transfer or cross-organisation access by sponsorship alone. |
| L3AC-09 | Current scope before output | Before showing or exporting any permitted information, independently check actual actor, role, current relationship, delegated cohort/assignment, programme, resource, purpose and applicable conditions. | IA-15/26 and OE-03 already require current scope; a role cell or report label alone is not the complete decision. |
| L3AC-10 | Report export is separate | Check the separate export action and approved fields: owner permitted, admin/coordinator conditional and learner not granted under the source row; record the export and apply applicable contract and retention rules. | Identity L3J-27 and OE-24 already specify scoped approved exports and audit; view permission is not automatically export permission. |
| L3AC-11 | Independent roles and restrictions | Evaluate separately held faculty, assessor, learner, platform or organisation roles independently, with their own current conditions; a dash in one role/action does not deny an independently valid role or create a new one. | IA-03/15 and the source legend govern separate grants; no sponsor funding, payment or status view automatically grants private content. |
| L3AC-12 | Unknown or changed authority | If a required field approval, current delegation, assignment or other required condition is missing or unavailable, block the affected disclosure/export and communicate appropriate uncertainty; recheck on a later action. | IA-15 and IO-10 require current checks and affected-operation blocking; reporting field list, recovery and lawful retention remain open. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3AC-T01 | An assessor asks for invitation status solely under the assessor role. | No grant under this information row; assess any separately held role and current scope independently. |
| L3AC-T02 | A coordinator requests the progress of learners outside the delegated cohort or another programme. | Limit reporting to current delegated scope and approved sponsored-programme fields; do not expose out-of-scope progress. |
| L3AC-T06 | An assigned assessor or organisation owner requests private Tutor chat solely under that role. | Do not grant under the private-conversation row; assess any independently held role and approved sharing basis separately. |
| L3AC-T07 | A sponsor asks for private faculty notes or detailed Tutor inferences to explain a result. | Do not grant sponsor access by default; assess any separately authorised documented need and applicable privacy rules. |
| L3AC-T08 | An organisation admin requests a learner’s personal B2C history or another organisation’s progress. | Deny through the organisation role; do not merge accounts or infer authority from sponsorship. |
| L3AC-T09 | Faculty assignment or coordinator delegation is withdrawn before a status is shown. | Recheck current assignment/delegation and scope; stop dependent disclosure without cancelling unrelated independently authorised work. |
| L3AC-T10 | An organisation admin may view an approved report but export delegation is missing. | Do not infer export permission from view; evaluate the conditional export action and audit requirements. |
| L3AC-T11 | One human holds faculty and learner roles and requests their own information. | Assess the separately held learner role and own account without importing faculty or sponsor permissions. |
| L3AC-T12 | The approved report-field list or a required check is unavailable. | Block the affected protected disclosure or export and explain the known limitation; do not invent approved fields or a safe bypass. |

## D-519 organisation administration role handoffs

These exact Founder-approved conditions and unexecuted candidate checks supplement the prior specification. Apply the [[academy-organisation-administration-role-handoffs-batch-v1.0|approved batch]] with [[academy-identity-account-access-detailed-specification|Identity]], [[academy-assessment-faculty-certificate-detailed-specification|Assessment]] and [[academy-support-governance-trace-safety-detailed-specification|Support]]. Preserve the source matrix, existing reporting conditions and separately held roles; no access, organisation operations, testing, implementation or release is authorised.

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3AE-01 | Profile viewing | Allow organisation owner and admin to view their organisation profile, and coordinator only with relevant delegation; the learner role has no grant under this action. | Identity L3I-18 records exact cells; IA-03/15 require current scoped role and action checks. |
| L3AE-02 | Profile updates | Allow the owner or admin to update their organisation profile within current scope. Coordinator and learner roles have no grant under this action; sensitive legal or billing changes may require separately checked authority. | Identity L3I-19 preserves source cells; IA-15 requires conditions independently, not all updates being automatically equally permitted. |
| L3AE-03 | Ownership transfer | An owner may initiate transfer only with required verification, recipient acceptance and audit; ordinary admin, coordinator or learner roles have no grant under this action. Delegation is not ownership transfer. | Identity L3I-20 and IA-14 protect owner control. If the owner is truly unavailable, Quintuple verifies before a replacement decision; recovery procedure remains open. |
| L3AE-04 | Organisation admin appointment | Initially only the organisation owner may appoint or remove an Organisation Admin under this action; admins, coordinators and learners have no grant and cannot self-escalate. | Identity L3J-21 and IA-14 already preserve owner authority and no default peer appointment. |
| L3AE-05 | Coordinator appointment | Organisation owner or admin may appoint or remove a coordinator within current organisation scope; coordinator and learner roles have no grant under this action. Bound delegated coordinator capabilities. | Identity L3J-22 and IA-14/15 preserve source action and bounded delegation. |
| L3AE-06 | Sponsored invitations | Owner or admin, or a specifically delegated coordinator, may invite only after organisation verification, applicable payment approval, available learner seat and selected entitlement checks. The learner role has no grant under this action. | Identity L3J-23, IA-13 and OE-04/05 already cover invitation, seat reservation and fresh checks. |
| L3AE-07 | Cohorts and assignment | Owner or admin may create/manage cohorts and assign learners; coordinator is conditional and limited to delegated scope. The learner role has no grant under this action. | Identity L3J-24 gives the exact source cells; IA-03/15 require current role, organisation and scope. |
| L3AE-08 | Programme removal | Owner or admin may remove a learner from a programme under current scope and terms; coordinator and learner roles have no grant under this action. Determine programme-specific credit under approved rules, not by assuming a suspension is removal. | Identity L3J-25 and OE-13/14/16 distinguish role, credit, entitlement and suspension; applicable L3Y evidence and review remain authoritative. |
| L3AE-09 | Secondary-email policy | A verified owner approves organisation secondary-email policy; later delegation, if any, is controlled. Admin, coordinator and learner roles have no grant under this policy-approval action; individual additions need authorised organisation approval. | Identity L3J-28 and IA-09 govern policy, delegation and existing approval; separate learner address verification remains required. |
| L3AE-10 | Organisation account closure | Owner closure is conditional on contract, retention and learner-access rules; admin, coordinator and learner roles have no grant under this action. Check these conditions and route unresolved matters for authorised review before closure. | Identity L3J-29 and IA-18 preserve conditional closure and separately reviewed retention, rights and learner access; no automatic deletion is implied. |
| L3AE-11 | Quintuple faculty and assessor authority | Organisation owner, admin, coordinator and learner roles do not appoint, approve or assign Quintuple faculty or assessors for AG or FDE. Quintuple retains programme and assessment control. | Identity L3J-30 and Assessment AF-03/19 already separate sponsor authority from Quintuple appointment and assignment. |
| L3AE-12 | Independent accounts and platform roles | Organisation authority alone does not grant access to personal B2C accounts or another organisation’s learners, or platform authority. A separately held role is independently evaluated with current scope and conditions. | Identity L3J-31, IA-01/03/15 and approved L3AC-08/11 protect separate accounts and independent roles; platform assistance needs its own controlled support authority. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3AE-T01 | An undelegated coordinator and a learner request the organisation profile. | Neither gains this profile view through that role; check any independent role and relevant delegation. |
| L3AE-T02 | An admin requests a sensitive billing change without separately required authority. | Do not assume general profile-update permission satisfies additional applicable authority. |
| L3AE-T03 | An admin delegates access and claims ownership has transferred without recipient acceptance. | Delegation is not transfer; require owner action and source verification, acceptance and audit; separately governed unavailable-owner recovery remains open. |
| L3AE-T04 | An admin appoints a peer or a coordinator promotes themselves to admin. | Initial appointment/removal belongs to the owner under the source action; no self-escalation. |
| L3AE-T05 | A coordinator appoints another coordinator and grants all cohorts. | The coordinator role has no grant to appoint under this action; permitted owner/admin delegation must be bounded. |
| L3AE-T06 | A coordinator invites a learner without specific delegation, applicable payment approval or an available seat. | Block the affected invitation unless all applicable delegation, verification, payment, seat and entitlement checks succeed. |
| L3AE-T07 | A coordinator assigns learners outside the delegated cohort. | Restrict to current delegated scope; do not use general coordinator status for other cohorts. |
| L3AE-T08 | A coordinator calls temporary suspension a formal removal and claims credit. | Do not infer removal authority or automatically calculate credit from suspension; apply independently authorised process. |
| L3AE-T09 | An admin approves a new organisation secondary-email policy solely as admin. | Policy approval belongs to verified owner under the source action; evaluate any separately controlled later delegation, plus individual approval. |
| L3AE-T10 | An owner closes the organisation while learner access and retention conditions are unresolved. | Keep the affected closure pending applicable contract, retention and learner-access review; do not automatically delete records. |
| L3AE-T11 | A sponsor attempts to assign its preferred employee as a Quintuple assessor. | Organisation roles do not confer appointment, approval or assignment; Quintuple controls the separate process. |
| L3AE-T12 | An organisation owner requests an employee’s personal account or another organisation’s learners, then claims platform support authority. | Deny via organisation role; evaluate any separately held role through its own authorised scope and controlled process. |

## D-522 support and entitlement action handoffs

These exact Founder-approved conditions and unexecuted candidate checks are allocated once across Support v2.1 and Organisation v1.7. Apply the [[academy-support-and-entitlement-action-handoffs-final-batch-v1.0|approved batch]] together with [[academy-identity-account-access-detailed-specification|Identity]], Payments, L3Z and L3Y. Preserve the source matrix, independent roles and applicable programme and privacy conditions. No action, access, test, implementation or release is authorised.

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3AH-03 | Preview | For the source preview action allow a learner their own preview under published rules; the listed platform and organisation roles do not grant learner preview on their own. Apply independent verified-email and programme rules. | Identity L3L-50 and Organisation OE-09 already specify own action and the first two free lessons; separate learner roles and entitlements are independently checked. |
| L3AH-04 | Individual purchase | A learner starts their own B2C purchase under applicable programme rules; the listed platform and organisation roles have no grant under that action. Purchase is not activation or proof of AG completion. | L3L-51 and OE-08/10 specify direct AG validity at purchase and the separate FDE bundle start; provider implementation remains unselected. |
| L3AH-05 | Paid activation | Apply the paid-activation action separately: Super Admin and Operations conditional; the listed Founder, organisation and learner roles have no grant under that action. Require verified payment event or controlled reconciliation, never a client assertion alone. | L3L-52, PC-01 and OE-12 separate payment evidence from access; the source conditions and invoice-basis default both apply where relevant. |
| L3AH-06 | Seat allocation | Apply the seat/entitlement allocation action within organisation and delegated scope, with valid programme entitlements or credits: owner/admin permitted, coordinator conditional, Super Admin/Operations conditional; Founder and learner have no grant under that action. | L3L-53 and OE-04/15 already protect availability, entitlement, credit and delegation; controlled platform authority is independent of organisation authority. |
| L3AH-07 | Accept invitation | For the source acceptance action the learner accepts their own sponsored invitation; listed platform and organisation roles do not accept on the learner’s behalf under that action. Maintain separate B2B account/email and do not transfer B2C history. | L3L-54 and OE-07 specifies sponsored AG validity at acceptance, separate account, independent access checks and later FDE bundle start; checks and onboarding remain governed. |
| L3AH-08 | Complimentary access | Apply the complimentary-grant action: Super Admin permitted within scope; Founder and Operations conditional; organisation roles and learner have no grant under this action. Check delegated policy limits, reason and validity. | L3L-55 and OE-18 distinguish general grant authority from nominated faculty allowance and Quintuple acceptance; grant is not qualification or appointment. |
| L3AH-09 | Administrative override | Apply the override action only to conditional Founder or Super Admin authority, scoped, justified, time-bound and audited; Operations, organisation and learner roles have no grant under this action. | L3M-56, IA-17/24 and approved support-exception boundaries already protect privileged scope; override grounds and procedure remain open and do not waive other conditions. |
| L3AH-10 | Suspension and revocation | Under the source action Super Admin is permitted; Founder, Operations, organisation owner and admin are conditional; coordinator and learner have no grant. Distinguish platform authority from organisation seat withdrawal, and suspension from formal removal and credit. | L3M-57 and OE-14/16 already distinguish action, removal and credit; IA-26 stops affected dependent access without removing independent entitlements. |
| L3AH-11 | Restore suspended access | Apply source restoration cells and current scope: Founder, Super Admin, Operations, owner and admin conditional; coordinator and learner have no grant under this action. Record the action; organisation restoration and controlled Quintuple support remain distinct. | L3M-58 and OE-16 already limit restoration and do not automatically pause the original validity; independent exception and notice rules apply. |
| L3AH-12 | Own entitlement status | Under the source action allow the learner to view their own programme and access status; listed platform and organisation roles have no grant under that action. Independently evaluate any separately held applicable role and reporting action. | L3M-59 and IA-15 require current own scope; approved L3AC reporting actions are separate and do not become blanket learner-record access. |

### Candidate checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3AH-T03 | An organisation admin requests preview as a learner using only the admin role. | Check a separately authorised own learner role and applicable preview conditions; admin status alone is not the learner action. |
| L3AH-T04 | A learner purchases an FDE bundle and claims full AG completion. | Do not infer completion or later FDE study authority from purchase; check applicable programme requirements. |
| L3AH-T05 | A browser claims payment succeeded while no verified payment event or controlled reconciliation exists. | Do not activate paid access on client assertion; require applicable source role and verified payment evidence. |
| L3AH-T06 | An Operations Admin allocates an organisation seat outside delegated scope. | Block the affected allocation without independently authorised platform scope, availability and valid entitlements or credits. |
| L3AH-T07 | An organisation owner accepts an invitation on a learner’s behalf using only owner role. | The source acceptance action is learner-own; preserve separate B2B account and do not transfer B2C history. |
| L3AH-T08 | An organisation admin directly grants complimentary access and treats it as faculty qualification. | No grant under organisation role for the platform action; check authorised grant, policy/validity and separately governed qualification. |
| L3AH-T09 | Operations issues an unlimited entitlement override solely by Operations role. | No override grant under that role; a conditional authorised override must be scoped, justified, time-bound and audited. |
| L3AH-T10 | A coordinator suspends a learner and claims an automatic credit. | No grant for that action under coordinator role; suspension is not formal removal and does not automatically create credit. |
| L3AH-T11 | An organisation admin restores access without current scope or a recorded action. | Require applicable conditional restoration authority and action record; do not assume validity has paused. |
| L3AH-T12 | A sponsor asks for a learner’s own entitlement status solely using the learner-own action. | Do not infer a sponsor grant under the learner-own action; evaluate any separate permitted sponsor reporting action and scope. |

## D-526 source-faithful authorisation handoff clarifications

The Founder approved these exact clarifications in [[academy-level3-minimal-closure-decisions|the approved closure pack]]. Apply approved source actions, independently held roles, current scope and restrictions; no new access grant, implementation, test or release follows.

1. **Platform programme entitlement management (Identity L3I-17):** For the source action to manage platform programme entitlements, the Super Admin role is permitted within scope; Founder and Operations are conditional and Auditor has no grant under that action. Operations acts only within delegated limits. Independently apply the specific §4.6 entitlement action, current organisation/account and other required conditions; a general management role does not override them.
2. **Approved organisation reports (Identity L3J-26):** For the source action to view approved organisation reports, organisation owner and admin may view within current organisation scope; coordinator is conditional on delegated reporting and scope, and the learner role has no grant under that organisation action. Restrict output to separately approved fields and purposes; reporting does not grant private chats, raw answers or faculty notes.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted organisation, programme and entitlement requirements, selected decision trace, lifecycle boundaries and candidate acceptance checks. |
| v1.0 | 2026-11-23 | Founder approved this initial detailed specification; the prior draft is preserved. Open choices, unexecuted checks and readiness gates remain. |
| v1.1 | 2026-11-23 | Founder approved scoped GAP-01–03 integration under [[academy-faculty-bundle-eligibility-controlled-amendment-proposal|controlled proposal]]; v1.0 preserved. Prices, procedures, test execution and development authority remain open. |
| v1.2 | 2026-11-23 | Founder approved scoped IG-01–03 integration under [[academy-organisation-email-administration-export-controlled-amendment-proposal|controlled proposal]]; v1.1 preserved. Candidate checks unexecuted; development and release remain separate. |
| v1.3 | 2026-11-23 | Founder approved scoped AD-01–04 integration under [[academy-entry-feedback-certificate-verification-controlled-amendment-proposal|controlled proposal]]; v1.2 preserved. Candidate checks unexecuted; development and release remain separate. |
| v1.4 | 2026-11-23 | D-513 integrated approved progress and credit handoff conditions and unexecuted checks allocated to this specification; prior version remains unchanged. |
| v1.5 | 2026-11-23 | D-517 integrated allocated approved reporting handoffs and unexecuted checks; v1.4 preserved. |
| v1.6 | 2026-11-23 | D-519 integrated twelve approved organisation administration handoffs and unexecuted checks; v1.5 preserved. |
| v1.7 | 2026-11-23 | D-522 integrated allocated approved support and entitlement handoffs and unexecuted checks; v1.6 preserved. |
| v1.8 | 2026-11-23 | D-526 integrated the two exact approved L3I-17 and L3J-26 handoff clarifications; v1.7 preserved. Actual policy enforcement and tests remain separate. |
| v1.9 | 2026-11-23 | D-541 controlled programme/invitation clock clarification at stated scope; predecessor preserved. Access, review, test and release gates remain separate. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v2.0 | 2026-11-23 | Apply D-546 deliberate FDE start clarification; preserve predecessor and independent design and review gates. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v2.1 | 2026-11-23 | Apply D-547 elapsed invitation duration at stated scope; preserve predecessor and independent review gates. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v2.2 | 2026-11-23 | Apply Founder D-549 rules and D-550 review-timing scope; preserve predecessor, unresolved details and applicable safeguards. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v2.3 | 2026-11-23 | Apply D-551 scoped weight and communication requirements approval; preserve predecessor and unresolved mapping, eligibility and review gates. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v2.4 | 2026-11-23 | Apply Founder-approved D-552 FQP applicability and individual half-credit expiry; preserve predecessor and outstanding detail. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v2.5 | 2026-11-23 | Apply D-553 paid FQP deliberate start and same-role-pathway credit restriction; preserve predecessor and remaining safeguards. |


## Filename consolidation record

This canonical file retains the latest locked revision (v2.5) and its approved in-file version metadata. All earlier working-tree copies in this version family were deleted after comparison; they are not retained elsewhere in the Vault. This filename cleanup does not change the approved requirements or scope.
