---
title: "Academy — AG Formal Assessment Controlled Amendment Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-ag-fde-formal-assessment-current-source-trace]]", "[[academy-assessment-faculty-certificate-detailed-specification]]", "[[ag-assessment-complete-content-proposal]]", "[[ag-practice-activity-index]]", "[[fde-independent-human-decision-standards]]", "[[academy-cross-system-service-contracts]]", "[[academy-fresh-build-legacy-applicability-decision]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Assessment-and-Faculty/academy-ag-formal-assessment-controlled-amendment-proposal.md"
tags: [academy, ag, assessment, controlled-amendment, locked]
---

# Academy — AG Formal Assessment Controlled Amendment Proposal

> **Founder-approved exact proposal (D-494), integrated into Assessment v2.0; earlier locked sources remain unchanged.** This selected batch translates already approved AG programme content into three specific proposed Academy assessment requirements and checks, and proposes one current-source correction to implement D-435. It is not a new programme standard, FDE rubric, build, assessment, certificate or release approval. Checks are candidate authoring checks, not executed tests.

## 1. Recommendation in plain English

The [[academy-ag-fde-formal-assessment-current-source-trace|approved assessment source trace]] identified that the Academy's general assessment specification does not explicitly carry several AG-specific rules. The authoritative [[ag-assessment-complete-content-proposal|AG standards]] already decide them. We should make those rules visible at the logical system boundary without duplicating the full assessed content or changing it. Keep the programme source, including its six dimensions and full assistance rules, authoritative.

The selected target is [[academy-assessment-faculty-certificate-detailed-specification|Assessment v1.8]], especially AF-01–05, AF-07–10, AF-13, AF-18 and AF-22 and their candidate checks. [[academy-cross-system-service-contracts|Service Contracts v1.1]] SC-08/T09 already describes the high-level evidence, independent decision, completion and separation of issuance; it does not encode AG-specific eligibility or the programme standard. Recommend the three targeted additions below in Assessment first; their eventual service/API details and execution evidence remain separate rather than repeating the full standard in SC-08.

Separately, Assessment v1.8 still tells authors to reconcile legacy assessment ADRs. D-435 says old Academy legacy is historical by default, while independently approved fresh controls and applicable non-legacy canon remain. Replace only that outdated instruction; keep current programme and governance obligations. No blanket removal of safeguards or historical material is proposed.

## 2. Exact proposed additions to Assessment v1.8

D-494 integrated these exact rows as AF-36–38 and corresponding checks AF-T36–38 in [[academy-assessment-faculty-certificate-detailed-specification|Assessment v2.0]], without removing existing rows or IDs. Retain references to the approved programme source; do not read the checks as run or passed.

| ID | Requirement / source | Primary components; checks | Still to specify |
|---|---|---|---|
| AF-36 | Before AG formal assessment, establish completion of the required AG learning sequence and associated required practice under the approved programme version. The current approved practice set is all 25 lesson/stage practice companions, eight module applications and the connected eight-stage integrated application, as indexed in [[ag-practice-activity-index|AG practice index]]. Completion means undertaking each required activity and responding to its core task, not passing an undisclosed practice mark. Embedded lesson exercises, tutor guidance and teaching cases are not additional learner submissions; formative practice is not silently converted into formal evidence. [[ag-assessment-complete-content-proposal|AG standards]] §1; AS-01; existing AF-01/22. | CMP-10/15/26; AF-T36 | Trace the exact approved version, activity and completion evidence to a usable checklist; assess duplicate workload and accessibility before release. Any revision to the required set requires appropriate approval and disclosure; no new mark, deadline or release is selected. |
| AF-37 | For AG formal outcome, preserve both the Applied Project and the Professional Review. An assigned Quintuple-approved human assesses the actual project and relevant recorded review together against each of the six approved AG dimensions, considering authorised clarification; no unresolved material gap may remain. A review can fairly clarify or correct a project omission, but an entirely missing project or review cannot be compensated for. No numeric mark or automatic AI outcome is created. Confirm learning, required practice and formal requirements before separately authorised certificate issuance. AG standards §§1–2, 4–5; AS-02/04; existing AF-03/05/07/13/18. | CMP-15/16/17; AF-T37 | Apply the approved AG standard and evidence examples in the programme source; design accessible evidence, human assessment, feedback, correction and separate issuance. Do not apply AG's six dimensions to FDE or infer a 95% gate. |
| AF-38 | For AG project preparation, permit the Academy text tutor and other assistance within the approved disclosed programme rules; require the source's short acknowledgement of the nature of assistance without demanding private tutor transcripts. During formal Professional Review allow the submitted project and provided case; the AI reviewer may clarify, not coach, and no separate tutor, other AI or person supplies answers except an expressly approved accommodation. Disclose rules and interruption handling beforehand; refer suspected misuse to an authorised human with a chance to respond, not an automatic penalty. AG standards §3; AS-03/04; existing AF-02/05/07/09. | CMP-13/15/18/26; AF-T38 | Apply the full approved assistance and confidentiality rules, accessible notices and lawful evidence handling; obtain privacy/tool suitability review and define fair investigation and operational fallback without treating acknowledgement as consent. |

### Proposed candidate checks — unexecuted

| ID | Synthetic scenario | Expected boundary/outcome |
|---|---|---|
| AF-T36 | One AG learner has completed all learning but not a required module application; another has undertaken and responded to every required practice core task, without an undisclosed practice score. | The first has not met AG assessment eligibility; the second meets the selected practice condition, subject to all other applicable conditions. Neither practice nor eligibility is a formal pass or certificate. |
| AF-T37 | An AG project has a remediable omission clarified in the review; separately, a review is wholly missing; another learner has both components but an unresolved material gap in one dimension. | An assigned approved human evaluates the first against the approved combined standard; missing either component cannot be compensated for, and an unresolved material gap does not meet that standard. Missing/unreviewable evidence is handled fairly as pending/unable to assess where appropriate, not automatic misconduct or failure. No AI or numeric threshold decides. |
| AF-T38 | An AG learner used disclosed text-tutor help during preparation; during formal review an external assistant supplies an answer without an approved accommodation. In a separate case an approved accommodation is used. | Apply the source's preparation disclosure without demanding private chat transcripts; the AI reviewer may clarify but not coach. Route suspected misuse for fair human review with opportunity to respond; do not automatically penalise or treat an approved accommodation as misuse. |

## 3. Exact D-435 consistency correction in the same target

**Original**

```text
Trace each approved AG/FDE assessment and both FQP sources clause-by-clause, reconcile legacy assessment/integrity ADRs, and specify actual evidence, standards, user notices, human staffing, conflicts and certificate verification. No universal passing score, attempt count, fee, statutory deadline or legal credential claim is created here. Qualified privacy, security, accessibility and legal review remains required.
```

**Proposed replacement**

```text
Trace each approved AG/FDE assessment and both FQP sources clause-by-clause against the current fresh baseline, and specify actual evidence, standards, user notices, human staffing, conflicts and certificate verification. Old Academy legacy assessment/integrity ADRs are historical by default (D-435); independently approved current Academy and applicable non-legacy canonical requirements remain. No universal passing score, attempt count, fee, statutory deadline or legal credential claim is created here. Qualified privacy, security, accessibility and legal review remains required.
```

## 4. FDE distinction and approval boundary

The individually locked [[fde-independent-human-decision-standards|FDE human decision standards]] say PR #411 content was approved as authored; the same document also explicitly leaves final standards, calibration and operational decisions for later. The [[fde-assessment-and-certification-combined-review|FDE combined review]] approval scope and subsequent decisions must be read together with those reservations. Do not classify the eight FDE capability areas as automatically AG's dimensions, turn historical review text into a blanket rejection of approved content, or claim remaining approval/calibration gates are passed. FDE actual-run/test evidence and advisory 0–4 audit remain unchanged; no mandatory live demo or automatic result.

D-494 reconciled the originally proposed v1.8 target against intervening v1.9: the three IDs were unused and the exact paragraph still matched. Assessment v2.0 contains the approved rows, checks and paragraph correction together with the separately approved FDE batch; prior source and draft remain unchanged at their historical paths. Update living navigation while preserving historical decision references. Verify source rows/checks unchanged and earlier versions remain byte-identical. Additional programme clause trace, exact notices, current-source contract detail and independent privacy/security/accessibility review remain open. No separate build, live-use or release authority follows.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed three AG-specific source-backed requirements/checks and one exact D-435 consistency correction for controlled review. |
| v1.0 | 2026-11-23 | Founder approved this exact proposal under D-494; integrated in controlled successor specification. Candidate checks unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
