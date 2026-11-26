---
title: "AG M4 L2 — Data Quality, Access and Appropriate Use"
type: vertical-kb
status: locked
version: v1.0
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[ag-m04-module-overview-v1.0]]"
  - "[[ag-m04-l01-data-foundations-v1.0]]"
  - "[[ag-m04-l03-privacy-and-data-responsibilities-v1.0]]"
  - "[V3.1.1_Eight-Pillars-of-Data-Governance](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/04_Canon-Layer-C/Foundational-Frameworks/V3.1.1_Eight-Pillars-of-Data-Governance.md)"
  - "[[academy-lesson-and-tutor-delivery-decision-v1.0]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/01_Modules/Module-04-Data-Governance-for-AI/lessons/ag-m04-l02-data-quality-access-and-appropriate-use-v1.0.md"
tags: [academy, ai-governance, data-governance, lesson, locked]
---

# AG M4 L2 — Data Quality, Access and Appropriate Use

**Working identity:** `ag-m04-l02` · **Order:** 2 of 3 · **Master language:** English · **Primary capability:** GC5, supported by GC3 · **Duration:** to be tested.

> **Review and delivery note:** The numbered steps are the proposed written learner lesson. Metadata and this notice are internal authoring information. The Founder has approved this written lesson. Approval does not authorise learner release or a voice-generation script. Internal guidance is in [[ag-m04-l02-internal-guidance-v1.0]] and must not automatically appear in learner content or an audio package. Step IDs are working labels, not a validated frontend or database schema.

---

## Step 01 — The address that was correct last year | Opening hook

A fictional Harbour Dairy dispatcher sees a shop address in a proposed delivery order. The address was checked last year, but the shop moved last month. The record is neatly formatted and contains no blank fields.

Is it “good data” for today's delivery? It might be complete and well formatted, yet no longer reflect the current delivery location. We also need to confirm that the reported move is itself reliable.

**Pause and think:** What would you check before using the address? Who needs permission to view or correct it, and does everyone involved need the same access?

Harbour Dairy is a fictional teaching case, not an actual Quintuple customer or deployment. For this exercise, the dates and move are scenario facts, not verified real events.

## Step 02 — What you will learn | Learning purpose

You will learn to assess data **for a specific purpose**, recognise common quality problems, distinguish permission to view from permission to change or share information, and ask whether a use is appropriate before supplying data to an AI-enabled system.

The goal is not to diagnose every technical issue or make a legal decision. It is to identify the questions and responsible expertise needed before trusting or using data.

## Step 03 — Quality is fitness for purpose | Content block 1

Data is not simply “good” or “bad” in isolation. Its **fitness for purpose** depends on the decision and context. An old address might be useful for a historical record but unsuitable as the destination for today's delivery. The same item can be adequate for one purpose and inadequate for another.

Common quality questions include:

| Question | Example |
|---|---|
| **Accuracy** | Does the address reflect the intended location? |
| **Completeness** | Are necessary details, such as a delivery entrance, available? |
| **Timeliness** | Was the information updated soon enough for this use? |
| **Consistency** | Do connected records disagree, and if so, which requires investigation? |
| **Validity** | Does the value follow the required format or business rule? |
| **Uniqueness** | Could duplicated records cause confusion or repeated action? |

These are helpful questions, not proof that a dataset is fit merely because each has a label. A correctly formatted address can be wrong; a recent timestamp does not prove a value is accurate; and consistency between two systems does not prove the shared value is correct.

**Pause:** What might happen if a model receives a well-formatted but outdated address and produces a plausible-looking delivery suggestion?

## Step 04 — Quality issues move through workflows | Content block 2

A data problem may begin before AI is involved. A shop may communicate an updated address, an employee may enter it in one system, and a different record may still be passed to the application. These are possibilities to investigate, not facts established by the fictional case.

A model or application may also change, omit, misinterpret or present information in a way that affects a decision. The responsible question is not “Is the AI always at fault?” but “What information was used, what changed, who could check it and what action followed?”

A possible response is to identify the source, provide an error-reporting and correction process, and decide what the dispatcher should do when current information is uncertain. A correction in one record should not be assumed to have propagated to every connected record. Follow the flow and verify the relevant result.

## Step 05 — Access and authorisation | Content block 3

**Access** concerns the ability to see or use information; **authorisation** concerns whether an identity is permitted to perform a particular action in a particular scope. Viewing, correcting, exporting and sharing are different actions. A person who can read an address does not automatically need permission to edit every order or download an entire customer list.

A useful access question contains four parts:

> **Who or what** is requesting **which action** on **which data**, for **what approved purpose and scope**?

For example, a dispatcher may need to view current delivery information for assigned work. A designated role may need to correct an address. An external vendor or AI service may require a different review before it receives any data. The correct access rules depend on the use case, organisational policy, agreements and applicable requirements; this lesson does not grant or prescribe those permissions.

Access decisions and security measures are related but not identical. A policy may specify who should access information; technical and procedural controls help enforce the policy. An access policy in a document alone does not prove that access is actually restricted.

## Step 06 — Appropriate use is more than technical access | Content block 4

A system may be technically capable of reading a dataset without that use being appropriate or authorised. Before sending data to an AI service, ask:

- Is the data needed for the task, or can the task be done with less?
- Is the proposed use consistent with the organisation's approved purpose and applicable obligations?
- What data will be sent, to whom and for what processing?
- Who can inspect, correct or remove it under the applicable process?
- Are there contractual, confidentiality, privacy or location constraints to verify?

These questions do not establish a legal basis or prove compliance. Where personal or sensitive information is involved, a responsible specialist must determine the applicable requirements. Do not enter real customer, employee, student or employer data into a learning exercise or tutor interaction.

### An analogy: keys to a building

A key may allow someone to enter a building, but the existence of the key does not mean they are authorised to enter every room or use everything inside. Likewise, technical access to data is not automatically permission for every purpose. Unlike a physical key, data can be copied or combined in ways that are hard to notice, so the analogy does not replace a data-specific assessment.

## Step 07 — Worked example: one record, different roles | Worked example

For the fictional delivery case, consider this **proposed** arrangement:

| Role or component | Possible need | Question before approval |
|---|---|---|
| Dispatcher | View information needed to review a route. | Is the information sufficient and limited to the assigned task? |
| Designated correction role | Update an address after checking a report. | Who verifies the correction and records the change? |
| Driver | Receive the information needed for a delivery. | Is there a route to report an issue without exposing unrelated records? |
| AI-enabled application | Receive information needed to produce a suggestion. | Which information is actually sent and under what approved conditions? |

These are questions and possible roles, not facts about a live implementation. Whether a driver can edit records or whether an AI provider may retain data is **unknown** until verified. Do not infer that an access-control design exists because it appears in a table.

## Step 08 — Practice and application | Practice activity

A fictional college application suggests an order for staff to review support requests. Staff decide what to review. We do not know what data is supplied to the application.

1. Propose two data items that might be relevant and label them as assumptions.
2. Describe one possible quality concern for an urgent request and how it could affect the workflow.
3. Identify two actions—such as viewing and correcting—that may require different permissions.
4. Ask one question before sending request information to an external AI service.
5. Explain why a field being present does not prove it is accurate or appropriate to use.

Add a quality and access note to your fictional use-case map: data item, intended use, question about fitness, proposed access action, unknown owner and evidence needed. This is practice, not a formal assessment or mandatory project. Use text-tutor support if available or review the examples independently; do not provide real student information.

## Step 09 — Understanding check | Check and reflection

1. How can the same address be useful for a historical record but unsuitable for today's delivery?
2. Why does a valid format not prove an address is accurate?
3. Why should permission to read, correct and export information be considered separately?
4. What is the difference between an access policy and evidence that it is enforced?
5. What should you do when you do not know whether a proposed use of personal information is authorised?

No formal pass mark, time lock or automatic progression rule is established by this lesson.

## Step 10 — What to carry forward | Closure

Data quality is judged against a purpose. Access and appropriate use require explicit questions about identity, action, scope, need and obligations. A good-looking record or a technically available dataset does not by itself establish suitability or permission.

The next lesson examines privacy and data responsibilities across collection, use, sharing, retention and eventual disposal, including when to seek qualified advice.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial complete written lesson draft on data fitness, quality, access and appropriate use. |
| v1.0 | 2026-11-23 | Founder approved Module 4; locked this document. Learner release and outstanding review remain separate. |
