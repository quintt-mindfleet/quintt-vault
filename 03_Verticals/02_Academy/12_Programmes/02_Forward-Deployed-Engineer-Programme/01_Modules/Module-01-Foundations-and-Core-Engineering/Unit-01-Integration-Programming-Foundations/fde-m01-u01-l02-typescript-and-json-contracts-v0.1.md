---
title: "FDE M1 U1 L2 — TypeScript and JSON Contracts"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m01-module-overview-v0.1]]"
  - "[[fde-m01-source-and-lesson-review-v0.1]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|F1.1.2_TypeScript-and-JSON-Contracts]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/01_Modules/Module-01-Foundations-and-Core-Engineering/Unit-01-Integration-Programming-Foundations/fde-m01-u01-l02-typescript-and-json-contracts-v0.1.md"
tags: [academy, fde, foundations, learner-lesson, locked]
---

# TypeScript and JSON Contracts

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


**Founder-approved and locked F1 content.** The Founder reviewed and approved F1. Earlier references to draft review describe the pre-approval stage; technical/source checks, practice authoring, tutor scripts, audio and learner-release gates remain separate.


**Founder-approved English master.** Adapted from [the existing lesson](https://github.com/quintt-mindfleet/quintt-vault/blob/436e513518d78701440f36d52e6a0a2b5344f632/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/Archive/Legacy-Reference/01_Canon/F1-Foundations-and-Core-Engineering/F1.1.2_TypeScript-and-JSON-Contracts.md); source remains in place. Ordered steps are working content identities, not a final database or frontend schema. Duration requires validation. Prepared audio, the coding environment, external agents and learner release are not authorised or assumed.

## Step 01 — The record that changed shape | Opening

A fictional support application receives a case from another system. Yesterday the case ID was text; today it is a number. The screen still looks plausible, but a later search fails. How would you spot the change before it causes trouble?

An application cannot safely assume incoming data always has the expected shape. This lesson explains TypeScript, JSON and contracts so you can instruct a coding agent and review what happens at a boundary.

## Step 02 — What you will learn | Purpose

Explain what JavaScript and TypeScript do, what JSON represents, the difference between a type and runtime validation, and how to check a boundary using valid and invalid examples. You may use an agent to help write code; you are responsible for understanding and checking the behaviour. No memorisation of all syntax is needed.

## Step 03 — TypeScript describes expectations | Concept

JavaScript runs in browsers and other environments. TypeScript adds a way to describe expected shapes and check code before JavaScript runs. A **compiler** translates TypeScript into JavaScript; its checks can catch some mismatches before execution. Types do not generally exist as runtime guards after compilation.

```typescript
type CaseRecord = { case_id: string; status: "open" | "closed" };
```

This describes a record with a text ID and one of two status values. A type is a statement about what code expects, not proof that an external system supplied it. `string` means text; a **union** such as `"open" | "closed"` lists alternatives. A third value must not be silently accepted just because the interface looks tidy.

The same application may use Python for one part and TypeScript for another. Choose according to where each part runs, ecosystem, team and constraints; neither is inherently the right answer for everything.

## Step 04 — JSON and the boundary | Concept and example

**JSON** is a common text format for exchanging structured data:

```json
{"case_id": "A-1001", "status": "open"}
```

The receiver must parse that text and validate the resulting values. JSON syntax alone does not define your business contract. It can be syntactically valid while missing `case_id`, containing a number instead of text, or adding an unknown field. Decide which fields are required, whether extra fields are ignored or rejected, and how invalid input is handled.

In TypeScript, `unknown` is a useful way to acknowledge that an outside value has not yet been checked. Validate that it is an object and that each required value meets your rules before treating it as a `CaseRecord`. A runtime validation library can help, but adding a library does not itself prove the rules or tests are correct. A type assertion that simply tells the compiler “trust me” is not a substitute for validation.

## Step 05 — A safe parser | Worked exercise

A **parser** turns an input into an understood form. Design a boundary that accepts a fictional case record or returns a clear rejection. For this exercise, require a non-empty text ID; accept `open` and `closed` regardless of case and normalise them to lowercase. An optional numeric amount may be absent; if present, define explicitly whether numeric text is accepted. Ignore or reject extra fields according to a stated rule. Do not coerce a numeric identifier to text without a reason: identifiers can have meaningful leading zeros.

Consider these tests before seeing code: valid input; uppercase status; an unsupported status; numeric and non-numeric amount; empty ID; numeric ID; `null`; an array instead of an object; and an extra field. For a batch, decide whether invalid records are separately reported while valid ones continue. A helpful error identifies a field without revealing secrets or internal details.

### Worked example: checking a value at runtime

This short illustration shows the difference between saying what a record should look like and checking the actual input. It accepts only the two statuses declared in Step 3; it rejects, rather than coerces, a numeric identifier.

```typescript
function parseCase(input: unknown): CaseRecord {
  if (input === null || typeof input !== "object" || Array.isArray(input)) {
    throw new Error("Expected a case object");
  }
  const record = input as Record<string, unknown>;
  if (typeof record.case_id !== "string" || record.case_id.trim() === "") {
    throw new Error("case_id must be non-empty text");
  }
  if (typeof record.status !== "string") throw new Error("status must be text");
  const status = record.status.toLowerCase();
  if (status !== "open" && status !== "closed") throw new Error("invalid status");
  return { case_id: record.case_id.trim(), status };
}
```

The first check excludes `null` and arrays even though JavaScript describes them as objects in some contexts. The type assertion after that check lets us inspect fields; it does **not** validate them. The following checks perform runtime validation. This short example omits amounts and batch handling; ask a coding agent to explain each omission and add tests before extending it. It illustrates the contract, not a reviewed production library.

## Step 06 — Ask an agent, then verify | Formative practice

Ask a coding agent to explain the contract and create a small TypeScript parser and tests using only fictional examples. Ask it to distinguish compile-time types from runtime validation. Predict whether each test should pass or reject before running anything. In an approved environment, inspect the proposed files and commands, execute the checks and compare the actual outputs to the contract. Ask why each rejection occurred; do not rely only on the agent's summary. An available compiler, runtime or external agent is not assumed by this lesson.

## Step 07 — Continue or revisit | Understanding check

Why can a JSON payload be valid JSON but invalid for the application? Why doesn't the `CaseRecord` type automatically reject a bad incoming value at runtime? Name one invalid example and the correct response. If unsure, revisit steps 3–5 or ask the tutor for another explanation. The next lesson addresses Git, tests and repeatability.

## Source and release notes

The original chapter and its cited technical sources are retained for attribution and review. Verify currency, rights, accessibility and technical accuracy before learner release. The practice below uses fictional data and is formative; the separately authored continuing project and GitHub workflow are not yet specified. A tutor script and audio must be authored and reviewed separately after written-lesson approval.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Adapted the existing technical lesson into explicit ordered steps for beginners and coding-agent-assisted learning; no implementation or learner release. |
| v0.1 | 2026-11-23 | Founder reviewed and approved F1; learner release and operational gates remain separate. |

| v0.1 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
