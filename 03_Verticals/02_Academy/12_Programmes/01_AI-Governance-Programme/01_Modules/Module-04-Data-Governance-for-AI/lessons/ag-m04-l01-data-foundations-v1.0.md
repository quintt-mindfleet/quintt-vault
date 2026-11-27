---
title: "AG M4 L1 — Data Foundations for AI"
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
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/01_AI-Governance-Programme/01_Modules/Module-04-Data-Governance-for-AI/lessons/ag-m04-l01-data-foundations-v1.0.md"
tags: [academy, ai-governance, data-governance, lesson, locked]
---

# AG M4 L1 — Data Foundations for AI

**Working identity:** `ag-m04-l01` · **Order:** 1 of 3 · **Master language:** English · **Primary capability:** GC5 · **Duration:** to be tested.

> **Review and delivery note:** The numbered steps are the proposed written learner lesson. Metadata and this notice are internal authoring information. The Founder has approved this written lesson. Approval does not authorise learner release or a voice-generation script. Internal guidance is in [[ag-m04-l01-internal-guidance-v1.0]] and must not automatically appear in learner content or an audio package. Step IDs are working labels, not a validated frontend or database schema.

---

## Step 01 — The address on the screen | Opening hook

At fictional Harbour Dairy Distribution, a dispatcher sees an AI-suggested delivery order. One shop's address is incorrect. The dispatcher asks, “Where did this address come from, and who can correct it?”

A colleague replies, “The AI showed it, so the AI must own the data.” Another says, “The address is in a database, so it must be correct.”

What can we actually conclude? We know only that an address appears in the teaching scenario. We do not know where it originated, when it was last checked or who is responsible for correcting it.

**Pause and think:** Write down two possible sources of the address and one question you would ask before relying on it. Harbour Dairy is fictional; it is not a real Quintuple customer or deployment.

## Step 02 — What you will learn | Learning purpose

AI-enabled systems use and produce information. To govern their use, an organisation needs to understand not only the model, but also the data that enters, moves through and leaves the surrounding workflow.

In this lesson you will identify data used by a use case, distinguish source and transformation, explain data ownership and stewardship as organisational responsibilities, and use catalog, metadata and lineage as ways to ask better questions. You do not need to write code or know the internal structure of a database.

## Step 03 — What is the data in a use case? | Content block 1

**Data** is information represented in a form that people or systems can record, use or exchange. It can include an address, an order quantity, a delivery time, a staff note, a file or a model-generated suggestion. Data may be structured into fields, or held in text, documents, audio and other forms.

In the delivery scenario, possible data includes shop addresses, order details and a suggested delivery order. The case does not establish that the assistant receives all of them directly. Some may be shown to the dispatcher but not sent to the model; other information may be missing. We need to ask what happens in the particular workflow.

It is useful to distinguish:

- **Source data:** information obtained or collected from some origin, such as an order system or a person. A source can itself depend on earlier sources.
- **Data supplied to the AI-enabled use:** the information actually made available for a particular task. It may be selected or changed before use.
- **Output data:** a suggestion, classification, generated text or other result produced by the system.
- **Operational records:** information about a decision or action, such as an approval record, where such a record exists.

These are teaching distinctions, not a claim that all organisations store separate copies or that output records automatically prove how the system worked.

## Step 04 — Ownership and stewardship | Content block 2

An organisation needs people or roles responsible for decisions about important data. **Data ownership** is often used to describe accountability for a data asset or its use; **data stewardship** often describes practical responsibilities for maintaining definitions, quality and coordination. Organisations define these terms differently, so confirm what they mean in the actual context.

Imagine an operations manager is proposed to be accountable for delivery-address quality, while a staff member is responsible for reviewing corrections. This is a possible arrangement for the fictional case—not a fact about an existing organisation. The roles need authority and a usable process; putting a name in a document does not update an outdated address.

Ask: Who can decide the appropriate use? Who can identify and correct an error? Who resolves a disagreement between sources? Who needs to know when the data changes? If those answers are unknown, record that as a governance gap to investigate.

Ownership should not be confused with permission to use data for any purpose. An organisation's policies, agreements and applicable obligations may restrict use; determine those separately with appropriate expertise.

## Step 05 — Finding data: catalog and metadata | Content block 3

A **data catalog** is an organised way to discover and describe data assets. It might help a team find an order list, understand its purpose and identify a contact responsible for it. A catalog can take different forms; the mere existence of a list does not prove that every data asset is complete or accurate.

**Metadata** is information that helps describe other data. Examples could include a field's meaning, source, date of last update, responsible contact, permitted use or classification. In one organisation this information might be recorded in a formal catalog; in another it might be held in maintained documentation. The value comes from making the information understandable and keeping it reliable, not from owning a particular tool.

For example, “delivery address” could mean a shop's registered address, the current delivery entrance or a temporary alternate location. A field name alone does not tell the dispatcher which meaning applies. A useful description can reduce ambiguity, but it needs verification and maintenance.

## Step 06 — Following the flow: lineage and provenance | Content block 4

**Provenance** concerns where data came from and its relevant origin. **Lineage** describes how data moves or changes through a process. These ideas overlap; the key learner question is: “Where did this information come from, and what happened to it before it was used?”

A possible fictional flow is:

```text
Shop provides a delivery address
    → order record is entered or updated
    → application receives relevant delivery information
    → assistant suggests an order
    → dispatcher reviews and communicates an approved order
```

This is a teaching illustration, not evidence that Harbour Dairy operates this flow. At each arrow ask what is transmitted, who or what changes it, when it changed and whether the next person can identify an error.

Lineage can help investigate a wrong address, but it does not automatically prove the original address was correct. A complete-looking diagram is not the same as an observed and tested data flow. The level of tracing needed depends on the use and its consequences.

## Step 07 — Worked example: what we know and need to know | Worked example

| Item | Working note | Question |
|---|---|---|
| Data | An address appears on a delivery screen. | Is it a current delivery location or another kind of address? |
| Source | Not established. | Which person or system supplied it? |
| Metadata | Not established. | Is an update time or definition available, and is it reliable? |
| Lineage | Not established. | How did it move from source to screen, and was it changed? |
| Stewardship | Not established. | Who can investigate and correct a reported error? |

Notice that none of the unknowns can be answered just by saying “the AI used data.” The same reasoning applies to a fictional college tool that helps staff order support requests: who supplied request information, what is shown to staff and who can correct an error?

## Step 08 — Practice and application | Practice activity

For the fictional college scenario, assume only that a tool suggests the order in which staff review support requests and staff make the decision. Do not use actual student information.

1. Name two kinds of data that **might** be relevant and mark them as assumptions.
2. For one item, identify a possible source and a question about its meaning.
3. Draw or describe one possible handoff, marking any missing step as unknown.
4. Identify a responsibility that must be assigned for correction or review. Do not invent a confirmed owner.
5. Explain what a catalog or metadata entry might help the team find, and what it would not prove.

Add a short **data note** to your fictional use-case map: data item, purpose, possible source, people involved, movement and open questions. This is practice, not formal assessment or a mandatory Applied Project. Ask the text tutor for support if available or review the example independently.

## Step 09 — Understanding check | Check and reflection

Answer in your own words:

1. Why is a data source different from the application screen that displays a value?
2. How can metadata help someone interpret a field?
3. What can lineage help investigate, and what does a diagram not prove by itself?
4. Why is a named steward not enough if they have no authority or process to correct an error?

No formal pass mark, time lock or automatic progression rule is established by this lesson.

## Step 10 — What to carry forward | Closure

A data-governance discussion begins by finding and describing the information that matters, understanding where it comes from and travels, and identifying who can make or support decisions about it. Unknowns are useful starting points for investigation.

Next we will examine whether data is fit for a particular use and who should be allowed to access or change it. Privacy and lifecycle responsibilities follow in the third lesson.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v1.0 | 2026-11-23 | Initial complete written lesson draft on data sources, stewardship, catalog, metadata and lineage. |
| v1.0 | 2026-11-23 | Founder approved Module 4; locked this document. Learner release and outstanding review remain separate. |
