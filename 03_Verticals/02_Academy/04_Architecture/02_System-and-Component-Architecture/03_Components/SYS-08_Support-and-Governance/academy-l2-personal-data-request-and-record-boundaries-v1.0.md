---
title: "Academy Level 2 — Personal-data requests and record boundaries"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-personal-data-request-and-record-boundaries-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-learning-experience-architecture-v1.2]]", "[[academy-governance-ethics-privacy-security-requirements-v0.3]]", "[[academy-identity-account-access-detailed-specification-v1.8]]", "[[academy-l2-learner-memory-and-record-boundaries-v1.0]]", "[[academy-l2-assessment-evidence-rights-and-certificate-review-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-08_Support-and-Governance/academy-l2-personal-data-request-and-record-boundaries-v1.0.md"
tags: [academy, architecture, level-2, component, locked]
---

# Personal-data requests and record boundaries

> **Founder-approved at stated scope (D-488).** Source-derived logical handoffs only; no implementation, processing, operational action or release is authorised.

## Source and identified Level 2 handoff

[[academy-learning-experience-architecture-v1.2|Learning Foundation]] §10 requires understandable privacy and separates memory, conversation, progress and formal evidence. The approved [[academy-governance-ethics-privacy-security-requirements-v0.3|governance requirements]] §§3 and 8 and [[academy-identity-account-access-detailed-specification-v1.8|identity specification]] IA-18/22 require a route for access, correction or deletion requests subject to rights, identity checks and retention. [[academy-l2-learner-memory-and-record-boundaries-v1.0|Memory architecture]] covers optional personalisation; [[academy-l2-assessment-evidence-rights-and-certificate-review-v1.0|assessment rights architecture]] covers submitted work. Neither defines a cross-record request handoff. This draft does not establish legal rights, a retention policy or a deletion mechanism.

## Request lifecycle

| Transition | Logical responsibility | Boundary |
|---|---|---|
| Receive and identify | CMP-18 accepts an appropriate request and explains the intended route; CMP-01/03 independently check identity, account, purpose and applicable authority before disclosure or action. | A support case or sponsor role is not permission to read unrelated content. Exact identity evidence, alternatives, requester rights and deadlines require qualified review. |
| Identify applicable records | Authorised human review distinguishes the requested account and relevant optional memory, private conversation, progress, assessment, certificate and audit records; the responsible owner is consulted through scoped handoffs. | Different purposes and lawful retention may apply; do not treat all records as one profile, automatically transfer B2B data to B2C, or disclose another person's data or protected assessment keys. |
| Assess and decide | The authorised decision process considers the request, applicable policy, current authority, lawful basis, retention/hold and third-party interests, using minimum necessary evidence. | The document does not decide legal entitlement, blanket refusal or immediate erasure. Route ambiguous issues for qualified human review; no persona independently approves a sensitive read or action. |
| Perform separately authorised action | The relevant record owner performs only the independently authorised disclosure, correction or lawful disposal; SYS-09 records minimised request, decision and outcome where justified. | Correcting optional memory does not silently erase formal assessment or audit. No ordinary role silently modifies/deletes audit history; controlled correction and lawful disposal follow their separate approved boundary. A report is not proof an action completed. |
| Communicate and preserve status | SYS-10/18 provide an appropriate explanation of confirmed, pending or disputed status to the verified requester through an approved channel. | Do not promise a deadline, disclose private material to sponsors, guarantee a result or claim indefinite retention. Earned B2B certificate retention remains independent of sponsored-record access. |
| Required control unavailable | Block the affected protected read/action and route an honest unresolved status for authorised support and recovery. | No outage bypass, automatic full data export, provider deletion or operating process is approved here. |

## Candidate checks

Not executed: request scoped to correct account; invalid identity; memory removal without erasing formal evidence; learner copy without protected keys; third-party data minimisation; trace failure; lawful hold and qualified decision; sponsored departure with independently retainable certificate. Privacy/legal review, notices, response times and retention remain open.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted source-derived Level 2 boundary for Founder review; candidate checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-488); open decisions and unexecuted checks remain. |
