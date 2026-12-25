---
title: "Where should an AI system's limits actually be enforced?"
type: citable-page
status: living
version: v1.0
slug: /resources/where-limits-are-enforced
target_question: "Where should an AI system's limits be enforced?"
citable_sentence: "An AI system's limits should be enforced at the data layer, because the database is the only component an application cannot route around."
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
  - "[[01-governance-first-ai-infrastructure]]"
vault_path: "Quintuple-KB/02_Functions/06_Business-Sales-and-GTM/06_Assets-and-Copy/citable-pages/06-why-a-limit-belongs-in-the-database.md"
tags: [copy, geo, definitional, citable, architecture]
---

# Where should an AI system's limits actually be enforced?

**An AI system's limits should be enforced at the data layer, because the database is the only component an application can route around.** A limit that sits there holds when the code above it is wrong.

Everything else in the stack is written by someone who might forget, on a day they are in a hurry.

## The three-layer argument

**Prompt-level controls** are instructions to a model. They work most of the time, and their failure mode is a well-crafted input. Nobody should build a boundary on a compliance rate.

**Application-level controls** are checks written by developers: filter rows, reject requests, redact fields. This is where most systems put their boundaries, and it fails in a specific way. Not usually through malice — through the fourth developer who adds a route, the script that was run directly against the database during an incident, the import job that bypassed the service layer because it was faster.

**Data-level controls** are enforced by the storage engine. A query that crosses a boundary does not return partial results; it fails. Every route inherits the rule, because the rule is beneath the routes.

## What this looks like concretely

Multi-tenancy is the clearest case. Each school's records carry a tenant identifier. Row-level security in PostgreSQL, or an equivalent policy engine, checks the tenant against the authenticated context on every statement — including statements issued by a background job, an analytics query, or a developer with a connection string.

A request from school A for school B's records returns an error. There is no application code involved in that decision, which is why it cannot be forgotten in a refactor.

## Where the argument stops

Some limits cannot live in a database, and pretending otherwise makes the whole idea less credible.

A judgement about whether a student's essay was plagiarised, a decision to expel, a recommendation to a parent — these are human decisions that a system may inform and must not make. Their enforcement mechanism is a workflow with a named approver, not a constraint.

Data quality limits are similar. A database will accept a wrong value as readily as a right one.

The honest split: **structural limits belong in the substrate; judgement belongs with people.** Systems fail when those two get swapped — a database making decisions, or a person being asked to remember a rule that software should have enforced.

## Why this is becoming a business question

India's DPDP obligations become enforceable on **13 May 2027**, and they include the protection of children's data and the avoidance of profiling minors. Those are exactly the limits that cannot be enforced by good intentions in application code, because the failure is silent and the evidence arrives after the fact.

An architecture that refuses is also the cheapest form of audit evidence. You do not gather it. It exists because the system ran.

---

*Anand Ganesan is Founder and Chief Architect of Quintuple Technology, Chennai. Reviewed and verified by the author, 24 December 2026.*

*See [the proof](/proof) — a demonstration, not a claim.*

---

**Ratified 24 December 2026** by Anand Ganesan, Founder and MD, on review. Amendments follow the review cycle and the merge gate.
