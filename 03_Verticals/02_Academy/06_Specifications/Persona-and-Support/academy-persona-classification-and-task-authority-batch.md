---
title: "Academy — persona classification and task authority batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Persona-and-Support/academy-persona-classification-and-task-authority-batch.md"
tags: [academy, level-3, persona, classification, identity, locked]
---

# Persona classification and task authority — approved batch

> **Founder-approved exact batch (D-516), not implemented.** Twelve source-derived conditions connect data classification to the existing default-deny persona task path, recipient checks and trace. Generic access and admission protections already exist; this batch does not create twelve missing documents, a classification taxonomy or a grant. No protected access, processing, test, tool, implementation or release is authorised.

## Source comparison

[[academy-persona-foundation-architecture|Persona Foundation §3]] expressly includes data classification with the persona, user, purpose, account, organisation, programme, relationship and entitlement in task-scoped decisions. [[academy-l2-current-context-and-revocation|Approved current-context boundary]] and [[academy-l2-persona-tool-admission-and-action-boundary|tool admission/action boundary]] define independent checks, handoffs and failure. Compared [[academy-identity-account-access-detailed-specification|Identity v2.6]], [[academy-persona-workforce-coordination-detailed-specification|Persona Workforce v1.3]], [[academy-ai-teaching-knowledge-detailed-specification|AI Teaching v2.1]] and [[academy-support-governance-trace-safety-detailed-specification|Support v2.0]]. IA-15 and PW-05/06/11/14 already require default-deny and task-specific authority. L3S-01/02 explicitly mention classification for corpus admission and retrieval; selected generic persona-operation clauses do not explicitly name classification at all protected task boundaries. This draft clarifies that source requirement without asserting a particular database label, schema, exhaustive classification coverage or deployed enforcement.

Existing source matrix cells, restrictions, privacy/legal rules, human approvals and independently held roles govern. A label is not a grant or proof of security. Categories, ownership, lawful basis, scope, event fields, tool contracts and actual implementation remain open.

## Twelve proposed conditions

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3AB-01 | Distinct actors | Identify the actual persona, requesting human and service identity separately for the task; none is interchangeable with another or independently grants authority. | PW-01 and L3N-01 already distinguish persona, human and credential; issuance and trust remain open. |
| L3AB-02 | Task and purpose | Establish the actual task, requested purpose, target resource and action before protected access; a charter or prompt is not an executable grant. | PW-05/11 and IA-15 already require separately scoped actions; classification applies to the requested resource. |
| L3AB-03 | Current relationship | Evaluate current account, programme, organisation, user relationship, entitlement and role or assignment where applicable, without merging personal and sponsored records. | IA-01/15 and PW-06 already protect current account and scope; the relevant context varies by request. |
| L3AB-04 | Classification at each boundary | Include the applicable data classification and current resource restrictions in the independent decision for persona reads, advice, requests, handoffs and actions where relevant, not only at corpus admission. | L3S-01/02 expressly consider classification for admission/retrieval; IA-15 states required conditions generally but does not explicitly list classification for every persona action. |
| L3AB-05 | Unknown context | If necessary classification, approval, role, relationship or other required context cannot be established, block the affected protected operation and route uncertainty for authorised review. | L3S-02 blocks unknown corpus conditions and PW-14 blocks failed checks; distinguish unavailability from an actual denial and do not hide one. |
| L3AB-06 | Minimum necessary | Provide the persona and independently authorised tool only information necessary and permitted for the actual task and purpose. | PW-11/12 already limit tools and returned information; classification does not itself create an access grant. |
| L3AB-07 | Separate operations | Check read, advice, request and execution independently. Viewing account facts or receiving information does not itself authorise a refund, account, policy or entitlement change. | PW-05 and IA-15 already distinguish acts and require fresh authority; sensitive actions also require applicable human approval. |
| L3AB-08 | Independent handoff | For each recipient recheck its identity, purpose, action, resource and current scope, sharing only permitted context; disclose the handoff as appropriate without revealing security-sensitive detail. | PW-06 already requires independent recipient checks and disclosure; a sender’s permission never transfers by handoff. |
| L3AB-09 | Source and protected information | Treat teaching material, protected assessment, private conversations, internal governance and unrelated records under their actual classification, purpose and permissions; no folder, label, prompt or citation alone proves access or correctness. | TK-03 and L3S-03/04 already distinguish corpus material and caution against label-only controls; apply relevant classification beyond admission. |
| L3AB-10 | Changed or delayed context | After delay, human approval, revocation or recovery, recheck the current applicable authority, relationship, entitlement, restrictions and required trace before the affected action. | IA-15/16, PW-09/14 already require rechecks; do not interrupt independently authorised work or replay denied/withdrawn actions automatically. |
| L3AB-11 | Denied and unavailable | Keep actual persona denials denied and route each through Nex/Masterpod to Founder; do not equate missing context or check outage with permission or suppress an actual denial. | PW-07 and SG-10 already define the distinction; no blanket grant follows from human review. |
| L3AB-12 | Trace and privacy | Record minimised linked actor, task purpose, relevant scope, decision and outcome under separately governed trace/access rules; do not collect a full conversation by default. | PW-13 and SG-08 already require minimised trace and restricted access; exact event format, retention and legal basis remain open. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3AB-T01 | A model or service credential claims the permissions of a persona and requesting human. | Distinguish each actor and evaluate applicable grants; neither model nor credential alone inherits the other’s authority. |
| L3AB-T02 | A persona prompt instructs an unapproved account change. | Check actual task, purpose, resource and action independently; a prompt or charter does not grant execution. |
| L3AB-T03 | A person has a personal account and an organisation-sponsored account. | Use the current authorised account, relationship and programme; do not merge records or infer sponsor access. |
| L3AB-T04 | A persona requests a protected file for an otherwise approved task but its classification or restrictions are unknown. | Block the affected protected request and route classification and authority uncertainty for human review; do not accept task approval as blanket permission. |
| L3AB-T05 | A required role or classification check is unavailable. | Block the affected protected operation and communicate uncertainty honestly; do not treat failure as allow or hide a real denial. |
| L3AB-T06 | An approved tool returns a full private chat when a status field was sufficient. | Limit the returned context to authorised task need and investigate excess through authorised review. |
| L3AB-T07 | A persona can view a balance but asks to issue a refund. | Evaluate the refund as a separate action with applicable approval; read access is not execution authority. |
| L3AB-T08 | An authorised sender hands a request to a recipient that lacks its own permission. | Do not inherit authority; independently check the recipient and share only permitted necessary context. |
| L3AB-T09 | A protected answer key is labelled as approved teaching content. | Apply actual classification and access restrictions independently; a label or citation cannot make the protected key ordinary Tutor material. |
| L3AB-T10 | A role is revoked after human approval but before a delayed action. | Recheck current authority and conditions before execution; stop access dependent on the revoked grant. |
| L3AB-T11 | An actual persona denial occurs while the denial queue is unavailable. | Keep it denied, preserve the obligation to route via Nex to Founder and do not call it an allow or discard the event. |
| L3AB-T12 | An audit proposal stores entire Tutor conversations for every interaction. | Use minimised authorised trace; full conversation capture needs separate justification and permission. |

## Integration and limits

D-516 integrated the exact conditions and checks into [[academy-persona-workforce-coordination-detailed-specification|Persona Workforce v1.4]], preserving the predecessor and original draft and coordinating with Identity, AI Teaching, Support, tool and data specifications; existing access and trace safeguards remain authoritative. Complete downstream data-classification and role/action mapping separately; this approval would not establish it. Candidate checks are unexecuted; no provider, taxonomy, permission, legal basis or release follows.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared persona task classification and current-context sources with selected Level 3; drafted twelve conditions and unexecuted checks. |
| v1.0 | 2026-11-23 | Founder approved exact batch under D-516; integrated into controlled Persona Workforce successor. Checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
