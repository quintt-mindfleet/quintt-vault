---
title: "Academy — Minimal Level 3 closure decisions and comparison"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-level3-minimal-closure-decisions]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, chropod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/academy-level3-minimal-closure-decisions.md"
tags: [academy, level-3, closure, decisions, draft]
---

# Minimal Level 3 closure: comparison and decisions

> **D-526 Founder approval:** Decision A and the two exact authorisation clarifications in §4 are approved as presented. The retained v0.1 text below is the historical proposal; this approval does not itself settle other assessment, legal, operational or release decisions.

The Founder asked for the quickest honest completion, without another audit of already covered groups. This pack addresses only the five outstanding groups and the named P005 dependency, using existing approved decisions and reviews. C means the **grouped wording** is covered by approved requirements; it does not mean all detailed interfaces, operational decisions or tests are complete. This pack is not a new assessment standard or permission to develop, process data, run tests or release.

## 1. OP-02 — close grouped requirement

[[academy-operating-architecture|Operating §§1, 3–5]] requires the architecture to connect programme ownership, learners and organisations, teaching, assessment, personas and human governance without imposing a new hierarchy. It does not itself require every possible implementation-level interface to be completed before this grouped relationship is specified. The [[academy-level3-six-remaining-groups-and-system-handoff-review|D-523 review]] already linked all 11 systems and 26 component IDs to current detailed requirements. This comparison checks the **relationships in the actual group**, not a new complete system audit:

| Required relationship | Approved detailed connection and boundary |
|---|---|
| Programme → learner journey | [[academy-content-learning-delivery-detailed-specification|Content]] CD-01/06/08 and L3AG-02–05 preserve source/version, approved order, programme-specific capability and activity status; the learner's recorded progress is not formal competence. |
| Identity → organisation → entitlement | [[academy-operation-contracts-identity-policy|Identity contract]] establishes actor/account and independently evaluates access; [[academy-operation-contracts-organisation-payment|organisation contract]] verifies organisation, delegates invitation and requests seat/entitlement processing. Distinct accounts and independent checks remain. |
| Entitlement → teaching and practice | [[academy-cross-system-service-contracts|Cross-system contract]] SC-04/06/07 separates programme start, eligibility and approved content retrieval; free preview does not confer Tutor or paid access. |
| Teaching/practice → assessment → completion | Cross-system SC-08 sends submitted evidence to an independently assigned human, then only minimum verified completion to entitlement; [[academy-assessment-faculty-certificate-detailed-specification|Assessment]] AF-01/03/36/37 distinguishes practice, formal decision and authorised issuance. Programme-specific rules govern. |
| Persona → support → authorised human | Cross-system SC-09–11/18–19 and [[academy-persona-workforce-coordination-detailed-specification|Persona Workforce]] PW-05–09 independently check recipients/actions, preserve each actual denial and route through Nex/Masterpod to Founder. Human support access is separately governed. |
| Human governance → safety and recovery | Cross-system SC-12/20, Persona PW-21/22 and [[academy-support-governance-trace-safety-detailed-specification|Support]] SG-33–35 preserve a human decision, minimised evidence, pause and Founder-approved restart. A flag or persona role is not authority. |
| Source authority / no new hierarchy | Content L3AG-02/04/05 and Persona PW-21/22 retain separate programmes, shared/Academy rules and authorised human governance. Conflicts block affected work and follow controlled review; the operating map does not override approved foundations or imply access to other verticals. |

**Disposition: C for the exact OP-02 grouping.** This reconciles the stated operating relationships at requirement level. It does **not** establish every pairwise component interface, complete schema, transactional recovery, implemented control or release readiness; those detailed engineering and cross-cutting dependencies remain in the source contracts and Level 4/build planning. Do not interpret grouped C as their completion.

## 2. PER-25 — close grouped routing requirement; preserve live decisions

[[academy-persona-foundation-architecture|Persona Foundation §§7–8]] calls for incident reporting, authorised human review, controlled charter changes and reconciliation, not silent amendment. The earlier [[academy-level3-corpus-persona-closure-comparison-v0.1|Corpus/persona comparison]] traced PW-21/22, L3U-01–09 and SG-33–35 to these obligations. The present check additionally compares the actual current initial charters:

| Initial charter | Incident / conflict and authority comparison |
|---|---|
| [[academy-lumi-persona-charter|Lumi §§3–5]] | Handoffs independently checked; every actual denial remains blocked and goes via Nex/Masterpod for Founder decision; trace failure stops affected work. Older Tutor/corpus material is a reconciliation lead, not an automatic override. |
| [[academy-orbi-persona-charter|Orbi §§3–5]] | Human support is separately authorised and sensitive access defaults to learner approval; support ticket/persona status is not a grant. Denial and pause/restart follow the same boundary. Legacy supportpod is context, not an automatic delegation. |
| [[academy-pris-persona-charter|Pris §§3–5]] | Governance recommendations/concern flags go to humans; scoped audit metadata does not imply private-chat access; denial remains blocked. Historical ethicspod scope grants no automatic privileges. |
| [[academy-nex-persona-charter|Nex §§3–5]] | Nex prepares denial evidence but cannot make the Founder decision or activate its own recommended pause. Queue failure is not permission. Legacy Masterpod context does not automatically create Nex or cross-vertical authority. |

**Known current reconciliation leads:** D-524 resolved the specific Corpus routine-review wording; actual human support exceptions remain distinct from persona denial review under Authorization §6, Identity L3Z and the charters. D-435/D-436 make old Academy legacy historical by default, while approved fresh baseline and applicable non-legacy canon remain authoritative; any actual conflict or scope change is individually routed, blocked where required and controlled under PW-21 and L3U-04/06/07. No further charter change is inferred merely from historical context. Retention, legal grounds, reviewer capacity, exact operational exception and any future scope choice remain open; actual conflicts must still be resolved before affected use.

**Disposition: C for the grouped requirement to route and govern these matters.** This is not an assertion that every possible historical/canonical conflict has been found or that all policy decisions or charters' future changes are settled. Qualified review, specific conflict resolution, tests and release remain independent gates. Reopen the affected requirement if a material applicable conflict or missing obligation is found.

## 3. LEA-07 and ASS-01 — one genuine remaining decision

The approved [[academy-programme-capability-formal-evidence-comparison|D-525 comparison]] already maps all nine AG and eight FDE capabilities to the relevant formal evidence wording. The [[academy-programme-actual-lesson-practice-inventory-v0.1|actual practice inventory]] identifies 25 AG companion challenges and 36 FDE companion objectives and their linked lessons, without claiming full lesson-by-lesson semantic verification. The [[academy-level3-six-group-detailed-source-verification-v0.1|detailed source review]] checked an actual practice clause for each of 17 capabilities. Content L3V-01/04/08 requires understandable programme destination and separate progress/practice/formal status. [[ag-assessment-complete-content-proposal|AG assessment §1]] contains explicit learner-facing required practice, both formal components and completion; AF-36/37 preserve these. AG uses its six approved dimensions and the D-525 comparison explicitly identifies where they do not enumerate every graduate-map element as a separate pass condition. Do not add a new AG rubric.

For FDE, the approved-as-authored [[fde-applied-project-submission|project learner brief]] and [[fde-professional-review-learner-brief|review brief]] explain the ZIP and recorded review; [[fde-assessment-and-certification-combined-review|combined review §1]] records independent human decision, actual relevant run/test for certification, no mandatory live demo and advisory—not automatic—0–4 audit ratings. However, [[fde-independent-human-decision-standards|FDE decision source §§1–3]] explicitly retains the FC1–FC8 indicators as **candidate**, final-standard/calibration/disclosure and other gates despite approval of the document as authored. Thus we cannot truthfully treat a final, disclosable FDE standard as already settled by D-525. Both groups remain U pending this decision and its controlled integration; further learner comprehension, accessibility and workload checks remain release validation, not a demand to re-audit all lessons.

### Decision A — recommended FDE standard

**Recommend:** adopt the existing FDE decision source §1 decision principle and §3 FC1–FC8 sufficient-evidence and material-gap indicators as the programme's **initial written formal standard**, with project ZIP and relevant recorded Professional Review considered together by an assigned independent human; both components required, evidence across all eight areas, and no unresolved material gap after fair consideration and authorised clarification. Preserve the already approved actual relevant run/test requirement, advisory-only 0–4 ratings, no automatic average, no mandatory live demo and no implied production readiness. Treat the described examples as illustrations, not automatic verdicts or a new numeric rubric. Preserve accessibility, safety, assessor calibration/capacity, disclosed assistance, privacy, final-use and release gates; approval does not mean these have happened. Prepare a narrow controlled successor to the FDE decision source and corresponding learner-facing status/standard references, preserving historical documents and all other programme rules. Exact successor wording must be reviewed before promotion if it goes beyond this stated adoption.

**Alternative:** leave the indicators as candidates and defer the final standard; ASS-01 and the final completion explanation remain open. The Founder’s past approval of the content as authored did not decide this later question.

## 4. AUT-21 — two specific handoff clarifications for approval

The exact 59 source action rows and role cells already exist in [[academy-identity-account-access-detailed-specification|Identity v2.7]], and were mechanically checked against Level 2 earlier. The new [[academy-level3-authorization-action-consumer-index-v0.1|59-action consumer index]] locates downstream handoff references: 57 have one or more explicit current-specification handoff references and two have no direct source-ID reference in the inspected handoff rows. The cited handoff text was compared to the applicable source cells and conditions; it is consistent at the named action scope when the governing Identity rows and separately held roles are applied. Some rows deliberately refer to source cells rather than restate them; no runtime enforcement, full system audit or test result is established. The two already have authoritative Identity source rows; the following minimal downstream clarifications preserve those rules and add no grants. They should be added to the Organisation specification through a controlled successor only after explicit approval:

1. **Platform programme entitlement management (Identity L3I-17):** For the source action to manage platform programme entitlements, the Super Admin role is permitted within scope; Founder and Operations are conditional and Auditor has no grant under that action. Operations acts only within delegated limits. Independently apply the specific §4.6 entitlement action, current organisation/account and other required conditions; a general management role does not override them.
2. **Approved organisation reports (Identity L3J-26):** For the source action to view approved organisation reports, organisation owner and admin may view within current organisation scope; coordinator is conditional on delegated reporting and scope, and the learner role has no grant under that organisation action. Restrict output to separately approved fields and purposes; reporting does not grant private chats, raw answers or faculty notes.

**Recommend approval of these two exact clarifications**, subject to existing independent role grants and source restrictions. AUT-21 remains U until the two clarifications are approved and integrated through a controlled successor. Precise implementation-level consumer enforcement still requires later design and testing. Source §9 timing, exception grounds, retention and legal matters remain as recorded: decide them now only where they prevent a complete written requirement; do not invent values, approvals or executed tests.

## 5. P005 — do not reopen old architecture unnecessarily

The [[academy-p005-assessment-format-controlled-amendment-proposal|P005 proposal]] is an unapproved historical-format proposal. Its D-435 banner and [[academy-fresh-build-legacy-applicability-decision|D-435/D-436]] say old Academy legacy is historical by default for the fresh build; approved fresh AG/FDE requirements and applicable non-legacy canon remain. The old P005 95%/capstone language is therefore **not a current AG/FDE rule merely because it was once accepted**, and the proposal is not required just to remove it from the fresh build. Preserve it as pending historical evidence, not silently approved, withdrawn or amended. If a specific current or applicable non-legacy source actually imports an incompatible requirement, identify the exact clause and separately reconcile it. This disposition does not create a 95% gate or cancel any current safeguard.

## 6. Post-decision route

If Decision A and both exact role clarifications are approved, create controlled successors, update the links and decisions, complete the remaining concise learner-facing lesson/standard comparison and recalculate statuses. No group is automatically C just because this draft is approved; any actual conflicting clause still needs resolution. Communications drafts, data/contract completeness and independently governed delivery gates must be reported accurately in the final Level 3 status; this workpack does not silently approve them.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Completed scoped operating and initial-charter comparisons, identified two specific authorisation handoff clarifications and a distinct FDE final-standard decision, and assessed P005 applicability without reopening legacy by default. |
| v1.0 | 2026-11-23 | Founder approved Decision A and both exact source-faithful handoff clarifications (D-526); earlier proposal preserved. |


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier working-tree revisions in this topic family were removed after comparison; their prior contents remain available in Git history. Filename consolidation does not change the recorded decision, approval scope, or authority.
