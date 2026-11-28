---
title: "Academy — FDE Scenario, Submission and Delivery Controlled Amendment Proposal"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-fde-scenario-submission-delivery-controlled-amendment-proposal-v0.1-archived-2026-11-23]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-approved-gap-integration-register-v1.0]]", "[[academy-programme-entry-assessment-gaps-specification-v1.0]]", "[[academy-content-learning-delivery-detailed-specification-v1.1]]", "[[academy-assessment-faculty-certificate-detailed-specification-v1.5]]", "[[fde-industry-scenario-review-index-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-fde-scenario-submission-delivery-controlled-amendment-proposal-v1.0.md"
tags: [academy, fde, scenarios, assessment, delivery, controlled-amendment, locked]
---

# Academy — FDE Scenario, Submission and Delivery Controlled Amendment Proposal

> **Founder-approved scoped amendment, applied to two v1.1 specifications, not build/release authorisation.** This batch proposes specific integration of approved [[academy-programme-entry-assessment-gaps-specification-v1.0|GAP-04–07]] into the initial content/delivery and assessment specifications. Prior locked versions are preserved and the approved additions applied in controlled revisions. Programme sources and existing decisions govern; no scenario, learner record, ZIP, system, audio or database was accessed or changed. Candidate checks below are not executed.

## 1. Recommendation and impact

**Approved:** apply these additions to make settled FDE scenario choice/change, submission revision and online-only delivery explicit in the detailed specifications. Preserve fixed programme order, the one continuing fictional project and human assessment. Do not treat the existence of authored scenario files as evidence that every pack has passed release or equivalence checks.

**Alternative:** rely on the separate approved gap requirements without integrating them into detailed specifications. That avoids document revisions but risks missing relevant acceptance criteria when interfaces and assessments are designed. Approval authorised only the listed changes in new controlled versions of the two named specifications, with prior versions preserved and active references repaired. It does not change programme teaching, create a review process, approve technical implementation or settle choices below.

## 2. Source comparison and dependencies

| Source | Review and boundary |
|---|---|
| Master Index **D-026**, **D-027**, **D-030**, **D-031** and approved **GAP-04–07** | The Founder already selected controlled scenario change with advance explanation and evidence preservation, revision of ZIP before formal review and traceable later corrections, first-release approved scenario packs with suggested industry and free choice, and initial online-only programme learning. No new substantive decision is implied. |
| [[academy-content-learning-delivery-detailed-specification-v1.0-archived-2026-11-23|Content/delivery v1.0]] CD-07/08/10 | Existing requirements preserve fixed forward sequence, same-account progress/version and device/accessibility aims; the explicit scenario-selection/change and online-only statements are not fully represented in the selected rows. Add CD-20–22 without replacing those safeguards. |
| [[academy-assessment-faculty-certificate-detailed-specification-v1.0-archived-2026-11-23|Assessment/faculty v1.0]] AF-06/07/10/14 | Existing rules require an actual FDE run/test for certificate, protect evidence and address interruption, record retention and valid pre-expiry submission. Add AF-17 for the explicit ZIP revision/correction boundary; do not change assessment standards, human decision, deadline or evidence rights. |
| [[fde-industry-scenario-review-index-v0.1|FDE scenario review index]] and [[fde-industry-scenario-and-project-blueprint-v0.1|scenario/project blueprint]] | Source inventory and fictional continuing-project context need pack-by-pack review. Approved authoring is not proof of release readiness, legal review or equivalent assessment difficulty. Current pack availability, accessibility and actual evidence must be confirmed before release. |
| [[fde-applied-project-submission-v0.1|FDE applied-project submission]] | Programme evidence describes ZIP and human review; its status and specific assessment rules must be checked before operational use. A local editor or audit does not prove model processing stays local or in India. |

## 3. Approved additions to controlled specifications

These rows were appended to the requirements tables in the named next versions. IDs were checked for collisions and existing requirement/check IDs remain unchanged.

### A. Content and learning delivery — add CD-20–22

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| CD-20 | Include all approved FDE industry scenario packs in the first release. Suggest an applicable scenario using the learner's industry and let the learner freely choose among applicable approved packs. **D-030**, GAP-06. | CMP-09/10/26; CD-T20 | Verify pack inventory, publication/release evidence, learner-facing choice and accessibility; suggestion is not a mandatory selection, curriculum redesign or proof of pack readiness. |
| CD-21 | Allow an FDE learner to change industry scenario through a controlled process that explains consequences before confirmation and preserves evidence; do not silently delete existing progress. **D-026**, GAP-04. | CMP-09/10/15; CD-T21 | Define timing, effects on the continuing project, prior work, assessment evidence and fairness. The change does not bypass fixed sequence, automatically reset a record or amend approved teaching. |
| CD-22 | Programme learning content is online-only initially. **D-031**, GAP-07. | CMP-10/26; CD-T22 | Define connectivity, access, accessibility and saved/unsaved-work failure behaviour; offline access is later consideration, not an assumed feature, specific technical block or availability guarantee. |

### B. Assessment, faculty and certificate — add AF-17

| ID | Proposed requirement / source | Components; candidate check | Still to specify |
|---|---|---|---|
| AF-17 | Permit FDE learners to revise project ZIP submissions before formal review; later corrections use an approved traceable process. **D-027**, GAP-05. | CMP-15/20; AF-T17 | Define review-start/cutoff, version history, integrity, authorised evidence access and correction/reassessment handling. Preserve challenge and feedback rights, valid pre-expiry submission handling and independent human decision; no automatic entitlement extension. |

## 4. Candidate checks added — not executed

| ID | Scenario | Expected outcome |
|---|---|---|
| CD-T20 | Learner's industry suggests pack A but the learner chooses applicable approved pack B; another pack lacks release evidence. | Permit free choice among applicable approved packs; verify each pack before release and do not represent missing-evidence pack as ready. |
| CD-T21 | Learner requests scenario change after prior project work. | Explain consequences before confirmation; preserve evidence/progress and apply approved timing and fairness rules, without silently deleting work or bypassing programme sequence. |
| CD-T22 | Connectivity is unavailable during online-only learning. | Explain affected access and offer practical next step under the approved design; do not assert offline learning or recovery of unsaved work. |
| AF-T17 | Learner submits revised ZIP before formal review and later requests correction. | Keep appropriate evidence/version history; handle later correction via an approved traceable process without silently overwriting evidence, extending general access or making an automatic assessment decision. |

The candidate checks have no fixtures, observed outcomes or human acceptance yet; synthetic data is preferred when testing is separately authorised. Existing CD and AF tests remain. Confirm the meaning of review start and version cutoffs before implementation rather than inventing a clock here.

## 5. Unresolved detail and next work

- **Scenario change:** define permissible timing and effect on continuing project, progress, deadlines, evidentiary integrity, fair access and notices. Recommendation: document the consequences before confirmation and preserve prior evidence; do not select an automatic reset or time limit now.
- **Pack readiness:** establish the actual approved pack list and validate content, rights, cross-industry fairness, accessibility and release evidence individually. No external research or system access is claimed in this draft.
- **ZIP and assessment:** define review start, allowed correction, data minimisation, secure retention, human access and pre-expiry evidence handling. Qualified privacy/security review and practical capacity are required; preserve at least one actual run/test for FDE certificate.
- **Delivery:** decide network/degraded-experience and saved-work design consistent with online-only scope and applicable accessibility aims; prepared audio remains a release requirement, not replaced by outage fallback.

No unresolved choice needs to block review of these stated additions. Only this scope has been applied as controlled source revisions; programme-source amendments, further contracts, implementation, tests and release remain separate.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Proposed controlled integration of GAP-04–07 with four candidate checks; no locked source or learner data changed. |
| v1.0 | 2026-11-23 | Founder approved the scoped proposal; rows applied to the two v1.1 specifications with prior versions preserved. No programme teaching, operational data, tests or release authorised. |
