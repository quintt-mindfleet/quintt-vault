---
title: "Academy — assessment and entitlement role matrix amendment batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Assessment-and-Faculty/academy-assessment-and-entitlement-role-matrix-amendment-batch.md"
tags: [academy, level-3, authorisation, assessment, entitlement, locked]
---

# Assessment and entitlement role matrix — approved batch

> **Founder-approved exact batch (D-500), not implemented.** These twelve actions restate approved sources, not new grants or twelve proven gaps. Role alone is not entitlement. Independently check current actor, separately held roles, assignment, scope, purpose and source conditions. A dash means no default grant through that role for that action; it does not deny a separately authorised role. No assessment, certificate, payment, access, operational test, development or release is authorised here.

## Comparison and notation

The six remaining §4.5 assessment/certification actions and first six §4.6 entitlement/payment/seat actions were mechanically compared against [[academy-authorization-architecture|approved Level 1 Authorization]] and the [[academy-l2-authorisation-exact-source-matrix-boundary|approved Level 2 matrix]]: **12 actions, 60 role cells and exact row conditions**. Selected clauses in [[academy-identity-account-access-detailed-specification|Identity v2.2]], [[academy-organisation-programme-entitlement-detailed-specification|Organisation and Entitlement]] and [[academy-assessment-faculty-certificate-detailed-specification|Assessment]] were inspected. This is not exhaustive downstream equivalence, tested enforcement or a legal/privacy review.

FA = Faculty; AS = Assessor; L = Learner; F = Founder; SA = Super Admin; OP = Operations Admin; OO = Organisation Owner; OA = Organisation Admin; OC = Organisation Coordinator. ✓ is allowed within applicable scope; C is conditional; — is no default grant by that role; Assigned is assigned work/scope; Own is the learner's own relevant account or work. Entitlement scope, funding, validity and lifecycle are distinct from roles; an administrative override is a controlled exception, not a permanent tier. AG and FDE retain their programme-specific assessment and eligibility conditions.

## Twelve proposed source-faithful actions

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

## Candidate acceptance checks — not executed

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

## Integration and outstanding work

D-500 integrated the exact rows and checks into [[academy-identity-account-access-detailed-specification|Identity v2.3]], coordinated with assessment, payments, entitlement and organisation specifications; the prior version and original draft remain unchanged. The four remaining §4.6 actions (56–59), including overrides, suspension, restoration and own status, are not in this batch. AUT-12 and AUT-13 remain partial after this approval: compare downstream consumers and source conditions, including separate grants and later decisions. Specific certificate issuing authority, correction/appeal process, payment reconciliation, complimentary policy and operational details remain open. Candidate checks are not executed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared twelve actions and sixty role cells against the two approved source matrices and selected Level 3 clauses; drafted source rows and candidate checks. |
| v1.0 | 2026-11-23 | Founder approved exact batch under D-500; integrated into controlled Identity successor. Checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
