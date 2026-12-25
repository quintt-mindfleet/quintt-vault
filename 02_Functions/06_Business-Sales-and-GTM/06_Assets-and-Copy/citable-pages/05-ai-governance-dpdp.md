---
title: "What must an Indian institution do to govern AI under the DPDP Act?"
type: citable-page
status: living
version: v1.0
slug: /resources/ai-governance-dpdp
target_question: "What must an Indian institution do to govern AI under the DPDP Act?"
citable_sentence: "Under the DPDP Act an Indian institution must be able to show, for any AI system it runs, what personal data is processed, on what lawful basis, with what consent, for how long, and who authorised each access — and those obligations become enforceable on 13 May 2027."
last_updated: 2026-12-24
review_cycle: 180d
review_owner: cmopod
last_reviewed: 2026-12-24
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-24
review_triggers: [price-change, product-release]
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
related:
  - "[[geo-and-ai-visibility-v1.0]]"
  - "[[04-institutional-ai]]"
vault_path: "Quintuple-KB/02_Functions/06_Business-Sales-and-GTM/06_Assets-and-Copy/citable-pages/05-ai-governance-dpdp.md"
tags: [copy, geo, definitional, citable, dpdp, compliance]
---

# What must an Indian institution do to govern AI under the DPDP Act?

**Under the DPDP Act an Indian institution must be able to show, for any AI system it runs, what personal data is processed, on what lawful basis, with what consent, for how long, and who authorised each access.** Those obligations become enforceable on **13 May 2027**.

The Act sets outcomes. It does not prescribe architecture, which is why two institutions can comply in completely different ways and why the evidence question is the institution's to answer.

## The five questions with an evidential answer

Regulators and auditors converge on the same set, regardless of sector.

**What data does the system see?** Named fields, named purpose. "Student data" is not an answer; "attendance, assessment scores and guardian contact for enrolled students" is.

**On what basis?** Consent, or one of the Act's other grounds. For children, consent must be verifiable and must come from a parent or guardian.

**For how long?** A retention period with a deletion mechanism attached. Deleting on request is an obligation; being able to find everything that must be deleted is the hard part.

**Who accessed what, when?** An access record the institution controls, not one the vendor can edit.

**What does the system refuse?** This is the question most institutions cannot answer, and the one an auditor finds most persuasive.

## Where AI makes this harder than ordinary software

Three reasons, and none of them is about model quality.

AI systems ingest data to answer questions, which means the data boundary determines what can leak. A retrieval system that indexes everything will return the wrong tenant's records if nobody stopped it at ingest.

Personalisation accumulates. A system trained on one cohort carries traces into the next, and consent given for one purpose does not travel.

Decisions become distributed. When a model recommends and a person approves, the record of who decided is the record of the approval, and it has to be attributable to a named human.

## The uncomfortable part

DPDP does not require an institution to buy anything, and a school with disciplined manual processes can comply on paper.

What the Act requires is proof, and proof has a shelf life. Evidence assembled for an audit describes a system as it was on the day it was assembled. A system that changes weekly needs evidence that is produced continuously, or the institution is always retrofitting its own compliance.

That is the argument for governance at the infrastructure layer rather than in an annual project. It is a cost argument as much as a legal one.

## What this page is not

Legal advice. The DPDP Act's implementing rules, exemptions for research and statistical purposes, and the treatment of children's data in specific contexts are matters for counsel. This page describes what an auditor will ask, which is narrower, more practical, and the part that tends to decide the outcome.

---

*Anand Ganesan is Founder and Chief Architect of Quintuple Technology, Chennai. Reviewed and verified by the author, 24 December 2026.*

*See [the proof](/proof) — a demonstration, not a claim.*

---

**Ratified 24 December 2026** by Anand Ganesan, Founder and MD, on review. Amendments follow the review cycle and the merge gate.
