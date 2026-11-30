---
title: "Academy — Level 3 remaining grouped coverage closure"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/academy-level3-remaining-group-closure-v0.1.md"
tags: [academy, level-3, coverage, closure, draft]
---

# Level 3 remaining grouped coverage closure

The Founder approved both specific items in the [[academy-level3-minimal-closure-decisions-v1.0|D-526 closure pack]]. This review completes the remaining three **named grouped-requirement comparisons**, not an audit of all previous groups. All 184 queue groups now match approved material at their stated grouped scope. This is not a claim that every atomic clause, interface, message, legal policy or document across the agreed Level 3 scope is complete, or that any system, tests or release is approved. The [[academy-level3-scope-status-report-v0.1|scope status]] separately records broader remaining work.

## AUT-21 — source actions, conditions and downstream handling

[[academy-authorization-architecture-v1.2|Authorization §§7–9]] requires negative and cross-boundary verification and identifies safeguards and later decisions. The previously checked source rows and 272 cells are carried into [[academy-identity-account-access-detailed-specification-v2.7|Identity v2.7]] L3H–M, with independently granted roles and source conditions. The [[academy-level3-authorization-action-consumer-index-v0.1|59-action consumer comparison]] compared 57 explicitly referenced current-spec handoffs against those source rows and found two handoff references absent. [[academy-organisation-programme-entitlement-detailed-specification-v1.8|Organisation v1.8 D-526]] now includes those two exact Founder-approved source-faithful conditions: platform entitlement management L3I-17 and organisation report viewing L3J-26. Both retain the governing source matrix and independent role checks; no new grant is created.

[[academy-postgresql-enforcement-policy-design-v1.2|Enforcement design]] EP-01–12 and EP-T01–16 specify current account, organisation, assignment, action and recipient checks, independent database/file/tool boundaries, negative/cross-boundary cases, expiry, stale context, denial versus outage and privileged bypass considerations. Identity L3Z preserves emergency and sensitive exceptions. The source §9 timing, specific legal grounds, retention, commercial, identity mechanism and implementation decisions remain open and must be decided by the appropriate authority before affected use. Candidate checks are **unexecuted**. **C at grouped documentation scope**: source-action coverage and requirements for later verification are present; this is not evidence of actual enforcement or that all independent future technical or legal decisions have been made.

## LEA-07 — capabilities, teaching, practice and learner expectations

The approved [[academy-programme-capability-formal-evidence-comparison-v1.0|D-525 comparison]] gives the 17 capability-to-formal-evidence leads. The [[academy-level3-six-group-detailed-source-verification-v0.1|prior source review]] checked each of the nine AG and eight FDE capabilities against an actual practice challenge or project activity. [[academy-programme-actual-lesson-practice-inventory-v0.1|Practice inventory]] identifies the 25 AG and 36 FDE actual companion sources and their lesson links. This is adequate for the named requirement to describe understandable programme capability, objectives, practice, evidence and completion; it does not assert each of the 61 activities was fully quality-audited or graded.

For AG, [[ag-assessment-complete-content-proposal-v0.1|AG assessment §1]] explains required learning, 25 lesson/stage companions, eight module applications, the integrated eight-stage application, both formal components and six approved human-assessed dimensions. [[academy-content-learning-delivery-detailed-specification-v2.1|Content]] L3V-01/04/08 and [[academy-assessment-faculty-certificate-detailed-specification-v2.4|Assessment]] AF-36/37 distinguish the formative practice and programme completion from formal outcome. AG GC1–GC9 actual lesson and challenge examples are linked individually in the prior source review; D-525 records where the six formal dimensions do not impose a separate grade on each map element.

For FDE, the following additional actual lesson/companion comparisons check each capability's learner-facing teaching lead; they complement, rather than replace, the F1–F5 project comparison and formal standard. Lesson steps and practice are illustrative, not the whole capability or an added deliverable.

| Capability | Actual lesson and formative activity | Specific connection |
|---|---|---|
| FC1 | [[fde-m05-u01-l03-success-criteria-and-scope-v0.1|lesson]] → [[fde-f5-u01-l03-success-and-scope-practice-v0.1|formative companion]] | The lesson bounds included/excluded actions; practice specifies scope and evidence-based measures. |
| FC2 | [[fde-m01-u01-l01-python-as-an-integration-language-v0.1|lesson]] → [[fde-f1-u01-l01-python-record-validation-practice-v0.1|formative companion]] | The lesson explains function inputs, outputs and invalid data; practice designs validation and explains its result. |
| FC3 | [[fde-m01-u01-l03-git-tests-and-repeatability-v0.1|lesson]] → [[fde-f1-u01-l03-git-tests-repeatability-practice-v0.1|formative companion]] | The lesson distinguishes Git and an inspected agent diff from proof of safety; practice plans checks and reviewable changes. |
| FC4 | [[fde-m02-u01-l01-specifying-the-task-v0.1|lesson]] → [[fde-f2-u01-l01-task-specification-practice-v0.1|formative companion]] | The lesson distinguishes a task contract from a prompt; practice specifies authority, grounding, failures and success. |
| FC5 | [[fde-m03-u01-l03-identity-and-authorization-v0.1|lesson]] → [[fde-f3-u01-l03-identity-and-authorization-practice-v0.1|formative companion]] | The lesson examines cross-organisation access; practice distinguishes authentication, authorisation and simulated roles. |
| FC6 | [[fde-m04-u01-l01-evaluation-starts-with-intended-use-v0.1|lesson]] → [[fde-f4-u01-l01-intended-use-evaluation-practice-v0.1|formative companion]] | The lesson ties evaluation to user intent and limits; practice records supported, missing-evidence, invalid and hostile cases. |
| FC7 | [[fde-m05-u02-l03-value-realization-v0.1|lesson]] → [[fde-f5-u02-l03-value-realization-practice-v0.1|formative companion]] | The lesson gives hypothetical arithmetic; practice labels assumptions and uncertainty rather than claiming actual savings. |
| FC8 | [[fde-m05-u03-l03-handover-and-retrospective-v0.1|lesson]] → [[fde-f5-u03-l03-handover-retrospective-practice-v0.1|formative companion]] | The lesson describes honest handover and retrospective; practice records responsibilities, unresolved access and a next decision. |

[[fde-professional-review-learner-brief-v1.0|FDE learner brief v1.0]] now reproduces the approved eight evidence indicators and explains both components, independent human decision, relevant actual-run requirement, no automatic rating and no initial live demonstration. It explicitly leaves assistance, safe access and other use gates open. **C at grouped documentation scope**; reader comprehension, accessibility, workload and current source quality remain real pre-release validation and are not claimed to have been tested.

## ASS-01 — programme-specific formal standards and evidence

The named group requires formal assessment to map to capability and standard and to distinguish practice, designated faculty-reviewed sessions, project and Professional Review. [[academy-assessment-faculty-certificate-detailed-specification-v2.4|Assessment v2.4]] L3V-05/09, AF-36/37 and D-526 specify those associations and distinctions. The approved [[academy-programme-capability-formal-evidence-comparison-v1.0|D-525 comparison]] records the nine AG capability relationships to six dimensions and eight FDE relationships to their actual indicators. D-526 adopts [[fde-independent-human-decision-standards-v1.0|FDE standard v1.0]] §1 and the exact §3 FC1–FC8 evidence indicators as its initial written standard. A human considers both project ZIP and relevant recorded review together, all eight areas, and no unresolved material gap after fair consideration and authorised clarification; examples are illustrative and no numeric automatic pass is created. The FDE relevant actual-run/test certification requirement is separate. AG retains its own two-component six-dimension standard, not the FDE rubric.

Faculty-reviewed designated learning sessions are not automatically formal; L3V-09 and [[academy-ai-teaching-knowledge-detailed-specification-v2.1|AI Teaching]] TK-19/20 require advance disclosure, defined standard/evidence and an assigned human for formal use. AG practice completion is not an undisclosed practice score; FDE formative work is not silently graded. P005 remains historical and pending as described in the D-526 pack, subject to D-435 and applicable non-legacy canon. **C at grouped documentation scope**: this does not approve FDE assistance rules, assessment implementation, calibration, use of a case, real processing, qualified review or learner release.

## Result and remaining work outside the 184-group queue

The queue is **184 C, 0 D/N/M/U**, covering named grouped wording, not 184 atomic requirements, documents or fully validated operational controls. In addition to the explicitly preserved policy and release gates: individual communication specifications and the common delivery contract remain drafts pending their appropriate review; data/contract families are approved only at stated scope and not an exhaustive build-ready schema or API; applicable source/architecture conflicts must be resolved through authorised controlled changes if identified; P005 remains a pending historical-format proposal, not a fresh-build prerequisite by default. Reconcile remaining specified design, legal, privacy and operational decisions in their proper phase; no development has been started.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Integrated D-526 standard and source-faithful handoffs, checked the remaining three grouped requirements and recorded 184 C with outstanding broader documentation and delivery gates. |
