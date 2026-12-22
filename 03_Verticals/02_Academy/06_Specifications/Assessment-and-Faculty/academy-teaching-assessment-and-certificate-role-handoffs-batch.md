---
title: "Academy — teaching, assessment and certificate role handoffs batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, chropod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Assessment-and-Faculty/academy-teaching-assessment-and-certificate-role-handoffs-batch.md"
tags: [academy, level-3, assessment, faculty, authorisation, locked]
---

# Teaching, assessment and certificate role handoffs — approved batch

> **Founder-approved exact batch (D-518); not implemented.** Twelve source-derived conditions clarify the ten teaching, assessment and certificate actions and current-role checks. Identity already records the exact source cells; these are downstream handoffs, not new role grants or twelve missing documents. No assessment, certificate, access, testing, implementation or release is authorised.

## Source comparison

[[academy-authorization-architecture|Authorization §4.5]] and [[academy-l2-authorisation-exact-source-matrix-boundary|approved Level 2 matrix]] are preserved in [[academy-identity-account-access-detailed-specification|Identity v2.6]] L3K-40–43 and L3L-44–49. Compare [[academy-assessment-faculty-certificate-detailed-specification|Assessment v2.2]] AF-03/04/08/10/13/15/19/21/26, [[academy-organisation-programme-entitlement-detailed-specification|Organisation v1.5]] OE-09/17, and [[academy-support-governance-trace-safety-detailed-specification|Support v2.0]] SG-15. They already specify human independence, assigned access and protected evidence; category/action-specific downstream role and correction boundaries need explicit tracing. Apply original matrix, separate roles and all applicable conditions. Procedures, issuer, notice, privacy, accessibility and operational safeguards remain open.

## Twelve proposed conditions

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3AD-01 | Separate learner access | Faculty and assessors need independently authorised learner access and current entitlement to study; their professional role does not grant study access. | Identity L3K-40 and Organisation OE-09 state separate learner authority; AF-21 distinguishes professional assignment. |
| L3AD-02 | Assigned teaching scope | Only assigned faculty may view teaching content and a cohort roster under this action, limited to what is necessary for assigned teaching; assessor and learner roles have no grant under this action. | L3K-41 states these cells; AF-19/21 restrict work areas to assigned personnel but do not enumerate the roster boundary. |
| L3AD-03 | Escalation context | Assigned faculty may respond only within the approved learner escalation context; learner access is own, and the assessor role has no grant under this action. Apply approved sharing and privacy conditions separately. | L3K-42 and SG-15 already constrain escalation sharing; check current assignment and context independently. |
| L3AD-04 | Submitting own assessment | A learner may submit their own assessment under programme eligibility rules. Faculty or assessors need a separately granted learner role and applicable eligibility to submit their own work. | L3K-43 gives the source cells; AF-21 and enrolment checks distinguish professional work from learner status. |
| L3AD-05 | Assessment evidence | An assigned assessor may view submissions and assess the relevant project and Professional Review within assigned scope; faculty need a separate approved assessor grant and assignment. Learner access is own under this action. | L3L-44, AF-03/04/19 establish independent assessment and protected evidence; do not infer unrestricted key or private-note disclosure. |
| L3AD-06 | Recording an outcome | An assigned assessor may record an outcome for assigned work using the approved programme standard or rubric. Faculty need separate assessor authority and assignment; learner has no grant to record the formal outcome under this action. | L3L-45 and AF-03/05 specify independent human decision; use the applicable AG or FDE standard without importing one programme’s rules into the other. |
| L3AD-07 | Self-assessment prohibition | A person must not assess their own formal submission even when they hold faculty, assessor or learner roles; route conflicts to an independently authorised human process. | L3L-46 and AF-03 explicitly prohibit self-assessment; do not treat a professional designation as an exception. |
| L3AD-08 | Controlled outcome correction | An assessor may correct an outcome only under the separately controlled correction or appeal process and applicable authority. Preserve the original evidence; the faculty and learner roles have no direct grant under this action. | L3L-47 and AF-08/10 preserve evidence and challenge; correction procedure, authorities and retention remain open. |
| L3AD-09 | Certificate issuance | Do not derive certificate issuance authority from faculty, assessor or learner role. A Quintuple-authorised process issues only after the human assessment decision and all programme requirements. | L3L-48 and AF-13 specify the separation; actual issuer authority and issuance procedure remain open. |
| L3AD-10 | Certificate correction or revocation | Correction or revocation requires controlled human review, recorded reason and appropriate notice; no automatic revocation from a flag or ordinary faculty, assessor or learner role is authorised. | L3L-48 and AF-15 specify the boundary; specific authority, grounds, process and challenge details remain open. |
| L3AD-11 | Earned certificate retention | An entitled learner may view and retain their own earned completion certificate; faculty or assessor access is conditional on a separately authorised role. A B2B learner may retain an earned certificate after removal without continuing sponsor-record access. | L3L-49, AF-15/26 and OE-17 protect retention; delivery, identity recovery and verification remain to be designed. |
| L3AD-12 | Recheck and independent roles | Before each affected action check actual independently held role, relevant learner account or current assignment, scope, applicable programme rules and conditions. Missing required authority blocks the affected action; role changes do not rewrite past audit history. | IA-15/24, AF-19/21 and L3Z protect scoped checks and trace; original matrix and separately authorised exception rules prevail. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3AD-T01 | An assigned assessor tries to begin paid study without a separate learner entitlement. | Do not grant study solely from assessor status; check independent learner access and entitlement. |
| L3AD-T02 | A faculty member requests an unassigned cohort roster; an assessor requests the teaching roster under assessor role. | Limit the faculty action to assigned teaching and minimum necessary; the assessor role has no grant under this action. |
| L3AD-T03 | A faculty member tries to view an entire Tutor history to answer one escalation. | Limit access to approved escalation context and applicable sharing conditions. |
| L3AD-T04 | An assessor submits formal work without separate learner status or programme eligibility. | Do not infer eligibility from assessor role; check independent learner grant and applicable requirements. |
| L3AD-T05 | A faculty member without assessor grant or assignment attempts to assess a submission. | Require separate approved assessor authority and current assignment; protect submission scope. |
| L3AD-T06 | An assigned assessor records an outcome against another programme’s standard. | Use the applicable approved programme standard for the assigned work; correct through governed process if needed. |
| L3AD-T07 | The assigned assessor is also the learner who submitted the work. | Do not allow self-assessment; refer to conflict-managed independently authorised human review. |
| L3AD-T08 | A learner or faculty member tries to overwrite an outcome directly. | No direct grant under this action; route through controlled correction or appeal preserving original evidence. |
| L3AD-T09 | An assessor tries to issue a certificate solely from assessor assignment. | Do not infer issuing authority; require the Quintuple-authorised process and all completion requirements. |
| L3AD-T10 | A risk flag triggers automatic certificate revocation. | Do not automatically revoke; require controlled human review, recorded reason and appropriate notice. |
| L3AD-T11 | A sponsored learner loses the organisation seat after earning a certificate. | Preserve independently retainable earned certificate subject to applicable design and identity checks, without granting sponsor records. |
| L3AD-T12 | Assignment is withdrawn between opening and recording an assessment. | Recheck current authority at the affected action; block it when required authority is missing, preserve governed trace and route for human resolution. |

## Integration and limits

D-518 integrated the exact conditions and checks into [[academy-assessment-faculty-certificate-detailed-specification|Assessment v2.3]] with cross-references to Identity, Organisation and Support; the source matrix and existing role restrictions are preserved. No new role, issuing authority, policy, actual assessment, certificate, implementation or test result is approved by this draft. Procedures, independent human capacity, lawful basis, retention, audit and release gates require separate decisions.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared ten source teaching, assessment and certificate actions with selected downstream safeguards; drafted twelve handoffs and unexecuted checks. |
| v1.0 | 2026-11-23 | D-518 approved the exact conditions and candidate checks; integrated into a controlled Assessment successor. Checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
