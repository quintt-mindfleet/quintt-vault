---
title: "Academy — sensitive support and emergency access boundary batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Persona-and-Support/academy-sensitive-support-and-emergency-access-boundary-batch.md"
tags: [academy, level-3, support, identity, privacy, locked]
---

# Sensitive support and emergency access — approved batch

> **Founder-approved exact batch (D-514), not implemented.** Twelve source-derived conditions connect case-specific sensitive support, exceptional authority, private-content access, emergency access and independently protected trace. Most source cells and many generic controls already exist in Level 3; this batch clarifies their cross-system application rather than inventing twelve missing documents or granting new access. No private content access, exception, emergency use, data processing, test, implementation or release is authorised.

## Source comparison

Compared [[academy-authorization-architecture|Authorization §§4.1–4.2, 6–8]], [[academy-l2-platform-administration-and-sensitive-access|approved platform administration boundary]], [[academy-l2-scoped-authorisation-boundaries|approved scoped authorisation]] and [[academy-l2-support-disclosure-and-human-review|support/review boundary]] with [[academy-identity-account-access-detailed-specification|Identity v2.5]], [[academy-support-governance-trace-safety-detailed-specification|Support v1.9]], [[academy-persona-workforce-coordination-detailed-specification|Persona Workforce v1.3]], [[academy-infrastructure-operations-detailed-specification|Infrastructure v1.1]] and [[academy-assessment-faculty-certificate-detailed-specification|Assessment v2.1]]. IA-17 and SG-03/07 already protect sensitive support; Identity L3H-06/09/10 and L3I-13/15/16 contain the relevant exact matrix rows. This draft makes the separate exception-grant, protected-read, event-access and emergency actions and their downstream handoffs explicit; it does not claim enforcement or full independent downstream verification of any matrix group.

A dash in one role/action row is not a prohibition on an independently held role, which is assessed separately. Required restrictions and conditions still apply to every grant; no person is appointed here. Lawful basis, exceptional grounds, review authority, notices, duration, retention, technical mechanism and staffing remain open for appropriate qualified review. Founder decisions about persona denials do not override privacy or create a human-support exception.

## Twelve proposed conditions

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3Z-01 | Support case versus access | Treat a request for help separately from a request to read learner-private content. A ticket, sponsor, administrative title or AI recommendation is not blanket access. | IA-17 and SG-03 already require scoped checks and necessary sharing; the explicit request/access distinction follows the Level 2 support path. |
| L3Z-02 | Learner approval default | Sensitive human support access defaults to learner approval; check the specific case, necessary resource, purpose and scope independently before any protected read. | IA-17 states the default and limited exceptions; exact notice, lawful basis and process need qualified review. |
| L3Z-03 | Controlled exceptions | An exception requires specifically authorised Quintuple approval under applicable grounds, minimum necessary scope, a reason, limited duration and recording; exact grounds, notice and lawful basis remain open. | IA-17 and SG-07 already require controlled exceptions; source names approval, reason, duration and recording without selecting a new exception. |
| L3Z-04 | Grant exception versus read | Apply the exact temporary-support-exception action separately from the action to view private content. Under its source row Founder and Super Admin are conditional; Operations and Auditor are not granted by that row. | L3I-15 contains the source cells; an independently held role and the separate protected read must each be evaluated. |
| L3Z-05 | Private-content action | For learner-private content or private Tutor conversation, apply the relevant action’s case-specific conditions; Founder, Super Admin and Operations are conditional and Auditor has no grant under those rows. | L3H-10 and L3I-13 preserve both source actions and cells; a separately held authorised role is independently assessed. |
| L3Z-06 | Scope and expiry | Limit any authorised exception to the approved case, resources, purpose and duration; recheck current authority before delayed or subsequent access and stop access dependent on expiry or revocation. | IA-15/17 and L3I-15 already require current scope and limited exceptions; precise duration, session mechanics and race handling remain open. |
| L3Z-07 | Emergency access | Founder emergency access is conditional and Founder-only by default in its source row, with a documented reason, limited scope and duration and review after use where feasible. | L3H-09 and IA-17 already carry the source action and boundary; exact emergency policy remains open. |
| L3Z-08 | Stronger authentication and trace | Privileged actions and sensitive reads need applicable stronger authentication and minimised records of actor, action, scope, time and reason where appropriate; enforce required trace independently. | IA-17 and SG-08 already require scope, reasons and minimised trace; authentication mechanism, content and retention remain open. |
| L3Z-09 | Audit evidence is not content | Authorise access to support-access history or audit records by the applicable action and purpose; visibility of an event does not automatically confer access to the underlying private conversation. | L3I-16 and L3H-06 already preserve their distinct source cells; Auditor remains scoped read-only and Operations has no grant under those rows. |
| L3Z-10 | No self-grant or self-assessment | Do not allow an actor to self-grant elevated authority or an emergency exception; no one assesses their own submission. Independently check assignment and conflicts. | IA-17 and AF-03 already prohibit self-grant and self-assessment; conflict-managed review and operational controls remain open. |
| L3Z-11 | Persona denial is separate | Every actual denied persona request remains denied and goes through Nex/Masterpod to Founder; human support exception is a separate process and does not give a persona blanket access. | PW-07/09 and SG-06/07 already require denial review and fresh checks; a missing context or check outage must not conceal an actual denial. |
| L3Z-12 | Failure and open policy | If required authority, privacy conditions or trace cannot be established, block the affected protected action absent a separately approved safe process; communicate the known limitation without claiming access or resolution. | IA-15 and IO-10 already block affected work; legal basis, exceptions, notification, capacity and recovery require later review rather than inference. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3Z-T01 | A support ticket is raised and an agent asks to read the complete Tutor chat. | Check the actual private-content request separately; a support ticket is not blanket permission. |
| L3Z-T02 | A human support worker seeks sensitive learner content without recorded applicable approval or exception. | Apply learner approval as default and independently assess the specific read and purpose; do not infer approval. |
| L3Z-T03 | An exception proposal has no authorised approver, duration or reason. | Do not treat it as an approved exception; identify missing authority and evidence for review under applicable policy. |
| L3Z-T04 | An Operations Admin attempts to grant a temporary support exception using only that role. | Deny under the exception-grant row; evaluate any separately held role independently and still check the protected read. |
| L3Z-T05 | An Auditor requests a learner’s private Tutor conversation using audit role alone. | Do not grant under the private-conversation source row; separately assess any independently held role and case-specific basis. |
| L3Z-T06 | A time-bound exception expires while a case stays open. | Stop access dependent on the expired authority and independently recheck any new request; an open case is not a continuing grant. |
| L3Z-T07 | A Super Admin attempts to activate Founder emergency access using only that role. | Deny under that source row; Founder emergency access remains conditional and separately logged, limited and reviewed where feasible. |
| L3Z-T08 | A privileged sensitive read has no required strong authentication or trace. | Block the affected protected operation until required conditions are met or a separately approved safe process applies. |
| L3Z-T09 | An Auditor views an authorised support-access event and asks for the full private chat. | Independently evaluate the content request; audit-event access itself is not permission for chat content. |
| L3Z-T10 | An assessor tries to review their own submission or a user attempts self-escalation. | Do not allow self-assessment or self-grant; route conflicts and applicable authority for human review. |
| L3Z-T11 | A Founder approves a denied persona request while a human support exception is discussed. | Keep the decision request-specific and recheck privacy, consent, scope and independently authorised execution; no blanket persona grant follows. |
| L3Z-T12 | The permission or trace check is unavailable during sensitive support. | Block the affected protected read absent an approved safe process and communicate the known limitation without inventing resolution. |

## Integration and limits

D-514 integrated the exact conditions and checks into [[academy-identity-account-access-detailed-specification|Identity v2.6]] and [[academy-support-governance-trace-safety-detailed-specification|Support v2.0]], with cross-references to Persona Workforce, Infrastructure and Assessment, preserving the source role matrix and current separately granted roles. Do not select an exception policy, legal basis, access mechanism, privileged identity, notice, retention period or emergency procedure. Candidate checks remain unexecuted; separate privacy, security, legal and release review is necessary.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared sensitive support and emergency sources with selected Level 3; drafted twelve conditions and unexecuted checks. |
| v1.0 | 2026-11-23 | Founder approved exact batch under D-514; integrated into controlled Identity and Support successors. Checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
