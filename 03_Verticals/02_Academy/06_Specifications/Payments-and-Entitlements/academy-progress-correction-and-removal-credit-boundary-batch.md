---
title: "Academy — progress correction and removal credit boundary batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Payments-and-Entitlements/academy-progress-correction-and-removal-credit-boundary-batch.md"
tags: [academy, level-3, progress, credit, identity, locked]
---

# Progress correction and removal credit — approved batch

> **Founder-approved exact batch (D-513), not implemented.** Twelve source-derived conditions connect progress disclosure, evidence-backed correction and B2B programme-removal credit. Existing Level 3 already specifies the credit bands and correction authority; the selected clauses do not join every uncertainty and financial handoff explicitly. These are not twelve missing documents or new grants. No access, data correction, financial adjustment, operational test, implementation or release is authorised.

## Source comparison

Compared [[academy-authorization-architecture|Authorization §§4.2, 4.4, 5 and 7]], [[academy-l2-progress-disclosure-and-correction|approved Level 2 progress/correction path]] and [[academy-l2-support-disclosure-and-human-review|support and dispute boundary]] against [[academy-identity-account-access-detailed-specification|Identity v2.5]], [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.3]], [[academy-content-learning-delivery-detailed-specification|Content v1.8]], [[academy-assessment-faculty-certificate-detailed-specification|Assessment v2.1]] and [[academy-payments-communications-detailed-specification|Payments and Communications v1.2]]. Identity L3I-14 carries the exact conditional correction cells; OE-20 requires evidence, reason and audit; OE-13–16 give the credit and suspension rules; CD-05 gives verified-user disclosure; PC-13 reserves disputed financial remedies for human review. The selected clauses do not explicitly connect missing evidence or weights to uncertainty and human review of the affected calculation, or distinguish correction from an automatically authorised retrospective credit adjustment.

The source matrix, separate roles, current scope, privacy and lawful retention remain authoritative. No new calculation, rounding, weights, credit value, expiry, refund, appeal or retroactive adjustment policy is selected. Required permission or trace failure blocks the affected protected operation absent a separately approved safe process.

## Twelve proposed conditions

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3Y-01 | Pre-purchase disclosure | For verified users and buyers, present approved programme weighting and a clear module- or lesson-level breakdown before purchase; set programme paid-content weights before seat sale. | CD-05 and OE-13 already cover disclosure and timing; exact approved weights and display granularity remain open. |
| L3Y-02 | Information is not access | Show authorised lesson names and descriptions without treating programme metadata, payment, a sponsor role or the breakdown as permission to access protected lessons. | CD-05 and IA-15 already independently protect access; applicable free-preview rules remain separate. |
| L3Y-03 | Account and version | Associate recorded progress with the relevant learner account, programme and enrolled version, and check the requesting actor and purpose before exposing status. | IA-01 and CD-08 already separate accounts and preserve enrolled version; actual status and contract design remain open. |
| L3Y-04 | Progress is not competence | Apply the approved programme rule for recorded content completion and distinguish it from practice, demonstrated competence, formal outcome and certification. | CD-06/07 and AF-01 already distinguish activity and formal results; page opening, audio playback or Continue alone is not a formal assessment. |
| L3Y-05 | Correction request | Route an evidence-backed dispute about recorded progress to specifically authorised Quintuple personnel for review, rather than allowing a learner or organisation to alter completion directly by default. | OE-20 already requires evidence and authorised correction; request handling, accessible review route and capacity remain open. |
| L3Y-06 | Exact role authority | Evaluate the actual source correction action and separately held role, current scope and conditions. The Founder role alone is not a correction grant in that source row; Super Admin and Operations Admin are conditional. | Identity L3I-14 preserves the exact source cells, evidence, reason and audit; other independent role grants must be evaluated on their own terms. |
| L3Y-07 | Evidence, reason and trace | For an authorised correction preserve appropriate evidence and the reason and record the corrected result and required audit trace; do not silently rewrite the past. | OE-20 and L3I-14 already require evidence, reason and audit; exact record, retention, access and correction ordering remain open. |
| L3Y-08 | Minimise disclosure | Share only authorised, necessary status and information for the correction and any notice; do not expose private answers or faculty notes merely to explain a progress correction. | IA-15 and AF-04 independently protect sensitive evidence; notice, lawful basis and scope need review. |
| L3Y-09 | Formal removal and credit | On authorised formal B2B programme removal, use that programme’s applicable completed paid-content weighting and recorded completion to determine the approved credit band and show programme, band and credit returned. | OE-13 already defines 0–20% inclusive full, >20–50% inclusive half and >50% none; actual weights and calculation precision remain open. |
| L3Y-10 | Separate accounts and suspension | Do not derive B2B removal credit from B2C progress or from temporary suspension alone. Two half credits combine only within the same programme under approved rules. | IA-01 and OE-15/16 already protect separate accounts, programme-specific credits and distinction between suspension and removal. |
| L3Y-11 | Uncertain inputs | When relevant eligible evidence or applicable weight is missing or inconsistent, show the uncertainty and route for authorised human investigation; do not fabricate progress, credit band or financial result. | OE-13/20 leave weights and corrections open; this connects the source uncertainty boundary to the credit handoff. |
| L3Y-12 | No automatic financial remedy | Progress correction or dispute is not itself a refund or automatic retrospective credit adjustment. Route financial implications to separately authorised human review under applicable rules. | PC-13 already requires human review of disputes and refunds; retrospective credit effects, concurrency and financial terms remain open. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3Y-T01 | A verified buyer is offered a seat before applicable paid-content weights are set. | Do not treat an undisclosed or unset weighting as a completed pre-sale requirement; route for authorised resolution. |
| L3Y-T02 | A programme description is visible to a verified user without paid lesson entitlement. | Show only authorised information and applicable preview; do not grant paid lesson content from metadata. |
| L3Y-T03 | A person has one direct account and two sponsored accounts on different programme versions. | Keep progress associated with the actual account, programme and version; check actor and purpose before disclosure. |
| L3Y-T04 | A learner opens a page or finishes audio and is marked formally competent. | Apply approved programme progress rules and keep formal assessment and certification distinct. |
| L3Y-T05 | An organisation coordinator attempts to directly alter a learner’s completed progress. | Do not grant correction by default; route evidence-backed request to specifically authorised Quintuple personnel. |
| L3Y-T06 | Founder acting only in the Founder role requests progress correction; an independently held role is also presented. | Do not grant from Founder title under this row; evaluate any separately held role, scope and source conditions independently. |
| L3Y-T07 | A correction is proposed without a reason, supporting evidence or required trace. | Do not complete the affected correction without required authority, reason, evidence and trace; no silent rewrite. |
| L3Y-T08 | A sponsor asks for private learner answers to explain a correction. | Disclose only separately authorised necessary information; sponsor status is not blanket access. |
| L3Y-T09 | Formal removal occurs at 20%, 50% and above 50% completed paid-content weight. | Apply respectively full, half and no programme credit under the approved bands; do not invent weights or rounding. |
| L3Y-T10 | A learner is suspended but not removed, or B2C progress is offered for sponsored credit. | Do not create removal credit from suspension or cross-account progress; separately assess any authorised formal removal. |
| L3Y-T11 | The evidence or version-specific weighting is inconsistent at removal. | Communicate uncertainty and route for authorised review rather than inventing a percentage, band or outcome. |
| L3Y-T12 | A corrected progress record leads to a demand for an automatic refund or backdated credit. | Refer the disputed financial consequence to authorised human review; no automatic refund or retrospective adjustment follows. |

## Integration and limits

D-513 integrated the exact conditions and checks into [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.4]] and [[academy-content-learning-delivery-detailed-specification|Content v1.9]], with cross-references to Identity and Payments, without duplicating or changing the role matrix or credit bands. Actual approved programme weights, correction workflow, permitted evidence, human capacity, privacy/retention, notices, credit precision, concurrency, retrospective effects and commercial terms remain open. Candidate checks have not been executed; no credit, refund, correction, data access, service or release follows.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared approved progress and correction handoffs with selected Level 3; drafted twelve conditions and unexecuted checks. |
| v1.0 | 2026-11-23 | Founder approved exact batch under D-513; integrated into controlled Organisation and Content successors. Checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
