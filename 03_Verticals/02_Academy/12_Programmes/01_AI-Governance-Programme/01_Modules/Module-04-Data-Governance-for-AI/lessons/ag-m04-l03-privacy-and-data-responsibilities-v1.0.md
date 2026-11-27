---
title: "AG M4 L3 — Privacy and Data Responsibilities"
type: vertical-kb
status: locked
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-m04-module-overview-v1.0]]"
  - "[[ag-m04-l02-data-quality-access-and-appropriate-use-v1.0]]"
  - "[V3.1.1_Eight-Pillars-of-Data-Governance](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Foundational-Frameworks/V3.1.1_Eight-Pillars-of-Data-Governance.md)"
  - "[[academy-lesson-and-tutor-delivery-decision-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/01_AI-Governance-Programme/01_Modules/Module-04-Data-Governance-for-AI/lessons/ag-m04-l03-privacy-and-data-responsibilities-v1.0.md"
tags: [academy, ai-governance, data-governance, lesson, locked]
---

# AG M4 L3 — Privacy and Data Responsibilities

**Working identity:** `ag-m04-l03` · **Order:** 3 of 3 · **Master language:** English · **Primary capability:** GC5, with GC3 and GC7 foundations · **Duration:** to be tested.

> **Review and delivery note:** The numbered steps are the proposed written learner lesson. Metadata and this notice are internal authoring information. The Founder has approved this written lesson. Approval does not authorise learner release or a voice-generation script. Internal guidance is in [[ag-m04-l03-internal-guidance-v1.0]] and must not automatically appear in learner content or an audio package. Step IDs are working labels, not a validated frontend or database schema.

---

## Step 01 — “Can I just paste the list?” | Opening hook

At fictional Harbour Dairy Distribution, a staff member wants an AI assistant to help organise a delivery schedule. They consider pasting a list of customer names, telephone numbers, addresses and order notes into an external AI tool.

A colleague asks, “Do we need all of that information? Who operates the tool? What happens to the information after it is sent?”

The staff member replies, “We have the list already, so using it must be fine.”

**Pause and think:** Why is having access to information different from knowing that this particular use is appropriate? Write two questions you would ask before sending anything.

This is a fictional teaching case, not a description of Quintuple's actual customers or systems. Do not paste real personal or organisational information into the text tutor while completing this exercise.

## Step 02 — What you will learn | Learning purpose

You will learn to recognise when information may relate to an identifiable person, ask whether data is needed for a defined purpose, consider access and sharing across the data lifecycle, and identify when a privacy or legal specialist should be involved.

This lesson teaches governance questions. It does **not** decide whether a particular processing activity is lawful, what notice or consent is required, or how long any record must be retained. Those questions depend on the facts, applicable requirements and qualified advice.

## Step 03 — Recognise personal information and context | Content block 1

Information may relate to a person directly, such as a name or contact number, or become identifying when combined with other information. Whether particular data is treated as personal data under an applicable law is a question of the relevant definition and circumstances; do not assume every address or every business record has the same legal status.

In the fictional list, a contact number associated with a named individual could raise privacy questions. Order notes might also reveal information that is unrelated to preparing a delivery sequence. Before using the list, the team should understand what it contains and whose interests or confidentiality may be affected.

Privacy and security overlap but are not the same. Security measures can help protect information from unauthorised access or change. Privacy also concerns questions such as appropriate use, transparency and handling of information about people. A secure system does not automatically make every use appropriate.

## Step 04 — Purpose, need and permitted use | Content block 2

Start with the intended task: “Help a dispatcher review a delivery sequence.” Then ask what information is genuinely needed to do it. Perhaps location and delivery constraints are relevant; free-text notes or personal telephone numbers may or may not be necessary. The scenario does not establish the answer.

A sensible review asks:

1. **Purpose:** What specific activity is the information being used for?
2. **Need:** Which items are relevant, and can the task be done with less or with a fictional example?
3. **Authority and conditions:** Who can approve the use, and what organisational, contractual and legal requirements apply?
4. **Recipients and processing:** Who operates the service, what receives the information and what happens to it?
5. **People affected:** Who might need information, correction or a route to raise a concern under the applicable process?

Asking whether less data is needed is a sound design question, but it does not itself prove that a particular use satisfies every legal requirement. Nor should a learner assume that consent is always the only possible condition or that consent is never needed. Identify the facts and seek appropriate qualified advice.

## Step 05 — Follow information across its lifecycle | Content block 3

Data responsibilities do not end when an AI response appears. Consider the stages below for the particular use case:

| Stage | Questions to ask |
|---|---|
| **Collection or receipt** | What information is received, from whom and for what purpose? |
| **Storage and access** | Where is it held, who can view or change it, and are those permissions appropriate? |
| **Use and transformation** | What is sent to the application or model, what changes, and what output is produced? |
| **Sharing** | Which people, organisations or services receive it, and under what approved conditions? |
| **Retention and disposal** | What rules determine how long each relevant copy is kept and how it is disposed of? |
| **Review and correction** | Who can investigate an error, update information or respond to a request under the applicable process? |

The stages can repeat or overlap. A correction may need to reach several systems. A policy stating that a copy should be deleted does not prove that all copies were actually deleted. A backup, third-party service or operational record may need separate investigation. Do not invent a universal retention period or promise deletion from every location without verified design and policy.

## Step 06 — Worked example: selecting information | Worked example

For the fictional delivery task, compare two **proposals**:

- **Proposal A:** Send the entire customer list and all free-text notes to an external tool because it is convenient.
- **Proposal B:** First identify the minimum information the task appears to need, examine whether an approved service can be used under suitable conditions, and refer uncertain privacy or contractual questions to the responsible specialist.

Proposal B is a better **investigation approach**, not proof that the resulting use will be legally compliant. It still needs an authorised decision, an understanding of the service and relevant requirements, and checks that the information actually sent matches the approved purpose.

A fictionalised or sanitised practice example can help a team learn without exposing real records. But removing names alone does not automatically prove data is anonymous or safe to disclose; re-identification and contextual risks may require specialist assessment.

## Step 07 — What to do when something is unknown | Content block 4

A learner or employee may not know the applicable law, the provider's processing location, a retention rule or whether a particular data-sharing arrangement is permitted. That uncertainty is a reason to **pause and ask the responsible person**, not to invent an answer.

A useful escalation note includes:

- The proposed purpose and intended recipients.
- The types of information involved, described without unnecessarily copying personal details.
- What is known about the systems and locations, and what remains unverified.
- The decision needed and any deadline.
- The potential effect if the use is delayed or goes ahead without clarification.

The specialist may need to review applicable law, notices, agreements, security and organisational policy. This lesson does not replace that review. In a real situation, do not send the information to an unapproved service while waiting for a decision.

## Step 08 — Practice and application | Practice activity

In the fictional college support-request case, a team proposes copying request details into an AI application to suggest review order. Staff make the decision about what to review. The scenario does not identify the provider, data fields or applicable policy.

1. Name two types of information that **might** be involved; label each as an assumption.
2. Explain why copying all details may require investigation before use.
3. Write two questions about purpose, recipients or access.
4. Identify one question about retention or correction.
5. Identify a decision that should be escalated rather than answered by guesswork.

Add a privacy and lifecycle note to your fictional use-case map: intended purpose, possible information, people affected, proposed recipients, known/unknown conditions and questions for a responsible specialist. Use fictional information only. This is formative practice, not formal assessment or a legal opinion.

## Step 09 — Understanding check | Check and reflection

1. Why does technical access to a list not automatically authorise every use of it?
2. What is the difference between a question about data security and a broader privacy question?
3. Why is a sanitised example not automatically proven anonymous simply because names were removed?
4. Why is a written retention instruction not proof that all relevant copies were deleted?
5. What information would you include in an escalation note without unnecessarily disclosing personal details?

You may revisit the lesson or request appropriate text-tutor support when available. No formal pass mark or automatic progression rule is established here.

## Step 10 — Module closure | Closure

You have learned to identify relevant information and its flow, consider data quality and authorised access, and ask privacy and lifecycle questions before data is used in an AI-enabled workflow.

Your notes are a **starting point for governance**, not a completed compliance assessment. The next module develops governance architecture and controls, bringing together purpose, risk, data, authority, evidence and escalation.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial complete written lesson draft on privacy, purpose, data lifecycle and specialist escalation. |
| v1.0 | 2026-11-23 | Founder approved Module 4; locked this document. Learner release and outstanding review remain separate. |
