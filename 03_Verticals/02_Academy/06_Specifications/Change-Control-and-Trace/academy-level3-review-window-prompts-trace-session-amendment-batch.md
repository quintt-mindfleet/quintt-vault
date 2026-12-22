---
title: "Academy — Level 3 review window, prompts, trace and session amendment batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Change-Control-and-Trace/academy-level3-review-window-prompts-trace-session-amendment-batch.md"
tags: [academy, level-3, controlled-amendment, assessment, tutor, trace, locked]
---

# Level 3 amendment batch — four reviewed topics

> **Founder-approved exact batch (D-492).** The 12 condition items are integrated into controlled successor specifications at documentation scope. Source obligations remain binding; no operational policy, implementation or release is authorised. These are **not 12 newly discovered gaps or 12 new files**.

## Source comparison and proposed integration

| Group | Approved Level 2 source | Existing locked Level 3 | Proposed target and reason |
|---|---|---|---|
| ASS-12 | [[academy-l2-assessment-review-window-and-delay|review window and delay]]; [[academy-l2-assessment-evidence-rights-and-certificate-review|evidence rights]] | [[academy-assessment-faculty-certificate-detailed-specification|AF-10, AF-25]] covers own-work copy, expected window and changed notice. | Assessment specification: make no-known-window and unknown revised window handling explicit while retaining copy protections. |
| TUT-02 | [[academy-l2-learner-in-lesson-prompt-preference|in-lesson preferences]] | [[academy-ai-teaching-knowledge-detailed-specification|TK-08]] covers optional prompt control and essential exceptions. | AI teaching specification: add classification, revised choice and unavailable preference handling. |
| OP-29 | [[academy-l2-trace-access-correction-and-disposal|trace access, correction and disposal]]; [[academy-l2-authorisation-exact-source-matrix-boundary|source role matrix]] | [[academy-support-governance-trace-safety-detailed-specification|SG-08–10]] and [[academy-persona-workforce-coordination-detailed-specification|PW-13–14]] cover minimisation, scoped access, persona restriction and failure. | Support/governance specification: expressly preserve ordinary-role audit-history restriction and controlled correction/disposal, without broadening audit access. Verify every individual source matrix cell separately. |
| ASS-03 | [[academy-l2-reviewed-learning-session-evidence|reviewed learning-session evidence]] | [[academy-ai-teaching-knowledge-detailed-specification|TK-09, TK-19–20]] covers AI-led session, review brief and formal-evidence safeguards. | AI teaching specification: make advance disclosure for every designated session explicit, not just formal designation. |

The target files above are locked; **do not edit them in place**. D-492 approved the exact batch; controlled successors are listed below, with prior versions retained unchanged at their historical paths and existing requirements preserved. Existing requirements are not removed or replaced by these proposals.

## Proposed requirement items — 12 conditions across four concerns

| ID | Group | System/components | Proposed requirement | Boundary and unresolved detail |
|---|---|---|---|---|
| L3B-01 | ASS-12 | CMP-15/16/26 | For each assessment, show the learner the current expected human review window where established. If none is established, say it is not yet known and route for authorised human determination. | Do not invent a date, deadline, decision or guaranteed turnaround; capacity and routing owner remain open. |
| L3B-02 | ASS-12 | CMP-15/16/23/26 | When the expected window changes, communicate the changed expectation to the learner, or explain uncertainty if no revised window is known. | Apply independently authorised account scope and privacy-safe content; delivery mechanism and target are open. |
| L3B-03 | ASS-12 | CMP-03/15 | On a learner request, independently verify identity, account, purpose and permission and provide an authorised copy of their submitted assessment through a separately defined secure process. | Protect answer keys, private assessor notes, other people’s data and third-party rights; delivery and legal review remain open. |
| L3B-04 | TUT-02 | CMP-09/13/26 | Distinguish optional in-lesson prompts from learner-requested help, required milestone sessions and essential account, programme and assessment notices. | Never suppress required items as optional or make optional prompts hidden prerequisites; email-reminder preference is separate. |
| L3B-05 | TUT-02 | CMP-13/26 | Offer an understandable choice to reduce or turn off optional in-lesson prompts, checking the current preference within the authorised account and context before offering them. | Learners may still request help; exact options, default, scope, storage and accessible presentation remain open. |
| L3B-06 | TUT-02 | CMP-13/26 | Apply a revised preference to subsequent optional prompts. If the preference cannot be established, do not assert that it was applied; explain the issue and provide an honest next step. | Unavailable-preference default and recovery require policy; do not presume opt-in, a change to essential notices or an email preference. |
| L3B-07 | OP-29 | CMP-03/20 | Independently authorise audit access for actual role, person, purpose, assignment and scope under the approved source matrix; record sensitive access as applicable. | Operations staff have no access under the cited audit-view row; an Auditor has scoped read-only access. Separate grants must be checked individually. |
| L3B-08 | OP-29 | CMP-03/20 | No ordinary role may modify or delete audit history under the source matrix; personas cannot edit or silently delete their own events. Record an authorised correction with its reason and link to the record corrected. | An authorised human-controlled process governs corrections; exact method and independent review are open. No immutable technology or indefinite retention is selected. |
| L3B-09 | OP-29 | CMP-03/19/20 | Apply separately approved retention, holds and lawful disposal through an authorised human-controlled process; if required permission or trace fails, block affected protected work and route recovery. | Disposal is not an ordinary role grant; do not claim recording or automatic restoration when unknown, or invent a bypass. Legal review and recovery design remain open. |
| L3B-10 | ASS-03 | CMP-09/13/15/26 | Before a designated learning session begins, explain its purpose, AI-led interaction, assigned faculty review and whether it is formative or designated as formal assessment. | Offer only available windows; no mandatory live faculty interaction, universal progression gate or guaranteed availability is implied. |
| L3B-11 | ASS-03 | CMP-03/13/15/16 | Provide assigned faculty only independently authorised relevant evidence; distinguish learner responses, AI observations and uncertainty in the review brief. Ordinary private Tutor chats are not automatically included. | Faculty assignment is scoped; protected keys and unrelated private material are not ordinary handoff evidence. Actual disclosure and lawful handling need review. |
| L3B-12 | ASS-03 | CMP-13/15/16 | If a programme designates the session as formal assessment evidence, disclose this beforehand and apply defined standards, an approved assigned assessor, feedback and a challenge or reassessment route. | Faculty status alone does not grant assessor authority; formative sessions are not automatically formal evidence and AI does not independently decide. |

## Candidate verification scenarios — not executed

| Check | Scenario | Expected result |
|---|---|---|
| R1 | Review submitted with no expected window. | Show unknown and route for human determination; no invented date. |
| R2 | Established window changes and new window is not known. | Notify appropriate learner with honest uncertainty; do not disclose private information. |
| R3 | Learner requests their submission containing another person’s information. | Check identity and scope, protect third-party information and private assessor material, then use an authorised copy process. |
| R4 | Optional prompts are off while a required milestone and essential notice are due. | Suppress optional prompts only; present the required items and preserve learner-requested help. |
| R5 | Learner reduces prompts, then turns them off. | Apply the current choice to subsequently evaluated optional prompts in the authorised account. |
| R6 | Preference cannot be checked. | Do not claim it was applied; explain the issue and next step without inventing an opt-in. |
| R7 | Operations staff request audit access solely under the audit-view row. | Deny under that row; evaluate any separate grant independently and record sensitive access as applicable. |
| R8 | Ordinary role tries to delete audit history; authorised human finds an error. | Block unauthorised alteration and use a traceable controlled correction with reason and link. |
| R9 | Required trace is unavailable or a disposal request arrives. | Block affected protected work and route recovery; handle disposal only under authorised lawful policy. |
| R10 | Learner selects a designated milestone session. | Disclose purpose, AI, faculty review and formal status before it begins; do not promise live faculty. |
| R11 | Faculty seek a review brief containing ordinary unrelated Tutor chat. | Supply only authorised relevant material and separate evidence from observations and uncertainty. |
| R12 | A formative session is proposed as formal evidence without prior disclosure or assigned assessor. | Do not automatically count it; apply formal designation and safeguards before use. |

## Dependencies and review limits

This batch preserves shared Academy platform controls and programme-specific AG/FDE requirements. Review programme-specific milestones, actual role matrix cells, human review capacity, lawful basis, notices, security, correction/disposal authority, preference defaults and accessibility before any authorised implementation. No service level, human appointment, legal basis, provider, database, executed test or release is selected. These checks are proposed expected outcomes, not test evidence. The remaining grouping queue is still being compared and this batch is not a comprehensive list of all remaining authoring.

## Controlled successors (D-492)

- [[academy-assessment-faculty-certificate-detailed-specification|Assessment current specification]]; historical source [[academy-assessment-faculty-certificate-detailed-specification]] remains unchanged.
- [[academy-ai-teaching-knowledge-detailed-specification|Tutor current specification]]; historical source [[academy-ai-teaching-knowledge-detailed-specification]] remains unchanged.
- [[academy-support-governance-trace-safety-detailed-specification|Governance current specification]]; historical source [[academy-support-governance-trace-safety-detailed-specification]] remains unchanged.
- [[academy-content-learning-delivery-detailed-specification|Content current specification]]; historical source [[academy-content-learning-delivery-detailed-specification]] remains unchanged.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted 12 requirement conditions and corresponding candidate checks across four Founder-approved recommendations; existing locked sources remain unchanged. |
| v1.0 | 2026-11-23 | Founder approved the exact wording under D-492; integrated into controlled successor specifications. Candidate checks not executed. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
