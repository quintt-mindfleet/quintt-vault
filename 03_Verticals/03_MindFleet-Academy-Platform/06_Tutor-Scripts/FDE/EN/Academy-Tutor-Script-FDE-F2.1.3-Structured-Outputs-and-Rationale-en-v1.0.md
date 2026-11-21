---
title: FDE-F2.1.3 — Structured Outputs and Rationale — Tutor Script
lesson_id: FDE-F2.1.3
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 3
language: en
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 3, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.1.3_Structured-Outputs-and-Rationale.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# Tutor Script — FDE-F2.1.3: Structured Outputs and Rationale

> **What this script does:** Voice tutor teaching FDE Strand F2, Unit 3, Lesson 3 — Structured Outputs and Rationale. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — Confident, Fluent and Untraceable

Imagine an assistant summarises a compliance case and returns this: "The case appears to involve a data-retention concern raised during Q3. Given the pattern, the matter likely requires escalation to the Data Protection Officer, and the vendor's processing agreement may need review."

Every sentence is well-formed. Read it twice and you will notice something: there is no fact in it you can check against the case. "Appears to involve," "given the pattern," "likely requires," "may need review." The output is unfalsifiable, and it is exactly the output a system produces when nothing in the specification required it to cite, and nothing in the schema required it to separate observation from inference.

Now the same case, structured:

```json
{
  "finding": "retention_period_exceeded",
  "evidence_field": "records_retained_after_retention_date",
  "confidence": "high",
  "recommended_action": "escalate_to_dpo",
  "requires_human_review": true,
  "basis": "the case record states 18 months retained against a 12-month policy"
}
```

The second version is less impressive prose and vastly more useful. You can validate it against a schema. You can count how often confidence high accompanies thin evidence. You can route requires_human_review true to a queue. You can assert in a test that evidence_field names a field that exists in the input.

That transition — from prose an engineer reads to a structure a program checks — is this chapter.

[BRANCH: "Why is structure so important? What does it actually buy you?"]
→ Alternative 1: Analogy

### Making the Output Machine-Checkable

Structure is not cosmetic. Here's what it buys you:

A prose output is validatable only by reading. A structured output is validatable by a schema, automatically. A prose output is testable with fragile string assertions. A structured output is testable with field-level assertions. A prose output is routable only with parsing. A structured output has requires_human_review as a branch. A prose output is measurable only by judgement per item. A structured output is measurable by agreement across items. And a prose output is not safe to change — any rewording is a breaking change. A structured output supports schema versioning.

A system whose output cannot be validated has no way to fail loudly. It fails quietly, in a downstream process, later.

### The Schema Is the Contract

Declare the output shape once, in code, in a form the runtime can enforce:

```json
{
  "type": "object",
  "required": ["finding", "evidence_field", "confidence", "recommended_action", "requires_human_review", "basis"],
  "additionalProperties": false,
  "properties": {
    "finding":            { "enum": ["retention_period_exceeded", "consent_missing", "transfer_unmapped", "none_identified"] },
    "evidence_field":     { "type": "string", "minLength": 1 },
    "confidence":         { "enum": ["high", "medium", "low"] },
    "recommended_action": { "enum": ["escalate_to_dpo", "request_evidence", "close_no_action"] },
    "requires_human_review": { "type": "boolean" },
    "basis":              { "type": "string", "minLength": 1, "maxLength": 400 }
  }
}
```

Five design decisions in that schema, each of them a decision you must make consciously.

**Enum over free string.** Closed vocabularies are what make aggregation possible. "finding: retention issue" and "finding: retention_period_exceeded" are the same idea and different data.

**AdditionalProperties false.** Without it, a model can add fields, and those fields flow into your storage unreviewed. This is the "extra field" failure class from F1.1.2 arriving at generation time.

**Required on everything.** Optional fields are fields the model will omit when it is uncertain, which converts a visible failure into a missing value downstream.

**A none_identified enum member.** The explicit empty case from F2.1.1. If the schema has no way to say "nothing found," the model will find something — inventing a category rather than returning nothing.

**Requires_human_review as a first-class boolean.** Decision authority, expressed as data rather than as prose the caller must interpret.

### Constrained Decoding

Some providers offer strict schema adherence — the sampler is constrained so that only schema-valid tokens can be emitted. That is genuinely stronger than instruction-following, and where it is available you should use it. But three cautions: it is not universal across providers, it constrains syntax not semantics, and it does not replace validation — always validate at the boundary regardless.

[BRANCH: "Can you show me what happens when you don't use structured outputs?"]
→ Alternative 2: Examples

### Rationale: A Claim About Reasoning, Not a Transcript

A rationale field is not a transcript of the model's reasoning. It is a claim about the reasoning — a statement of what evidence the model used and what conclusion it drew from that evidence. The distinction matters because models produce coherent-sounding rationales even when their actual reasoning was different.

A rationale is useful when it can be checked: "evidence_field names a field that exists in the input" is a checkable claim. "The model considered all relevant factors" is not.

### The One That Matters

> **An output you must read is an output you cannot test. Structure is what turns a generated response into a checkable artefact — and rationale is a claim about reasoning, not a transcript of it.**

The transition from prose to structure is the same discipline as the transition from wish to specification. In both cases, you are replacing something that cannot be tested with something that can. The structured output is the specification in executable form.

### Closing — What to Think About Before Lesson 4

Three questions:

1. Name the five properties that structure buys you over prose. Which one matters most in production?
2. What's the difference between a schema that constrains syntax and one that constrains semantics? Can you give an example?
3. Why is a rationale field a claim about reasoning rather than a transcript of it?

Before Lesson 4 — Ingestion and Chunking — think about this: structured outputs control what comes out of the model. But what controls what goes in? The next three lessons are about the corpus — how documents are ingested, chunked, embedded, and retrieved. The quality of every answer is bounded by decisions made at ingestion time, months before anyone asked a question.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "Why is structure so important? What does it actually buy you?"
> **Purpose:** Explain structured outputs using a filing cabinet analogy.
> **Duration:** ~2 min

Think of it this way. Imagine you are running a shipping company. Every day, your employees fill out forms describing what they shipped, where it went, and when it arrived.

If the forms are free text — "We sent some boxes to the warehouse yesterday" — you cannot do anything with that data. You cannot count how many boxes were shipped. You cannot track which warehouse received them. You cannot verify that anything arrived on time. The information is there, but it is locked inside prose that only a human can read.

If the forms are structured — "Shipment ID: S-4471, Destination: Warehouse B, Arrival: 2026-10-28, Items: 12" — now you can do things. You can count shipments per day. You can track which warehouse is receiving more volume. You can flag shipments that are overdue. You can route issues to the right team automatically.

The structured form is not "less impressive" than the prose form. It is vastly more useful. It turns information into data — something a program can process, check, route, and measure.

The same applies to model outputs. A prose summary is a form that only a human can read. A structured output is a form that a program can validate against a schema, test with field-level assertions, route based on boolean flags, and measure across items. The model produces the same content either way — the difference is what you can do with it afterward.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me what happens when you don't use structured outputs?"
> **Purpose:** Concrete examples of unstructured output failures in production.
> **Duration:** ~2 min

Here are three failures caused by unstructured outputs.

**Example 1: The unroutable escalation.** A compliance platform classified cases and recommended actions. Output was prose: "This case may require escalation to the Data Protection Officer." The compliance team read this and manually escalated. But the platform also had an automated routing system that looked for the string "escalate to DPO" in the output. The prose never contained that exact string, so automated routing never fired. Cases that should have been automatically routed sat in the manual queue for days. The fix was structured output with a recommended_action enum containing "escalate_to_dpo" — now the routing system can branch on a boolean or enum value instead of parsing prose.

**Example 2: The unmeasurable drift.** A support platform summarised customer cases. Output was prose. The team wanted to measure how often summaries were accurate, but there was no automated way to check — they had to manually review samples. After a model update, summaries became subtly less accurate, but no one noticed for six weeks because nobody was measuring. The fix was structured output with a confidence field — now the team can count how often confidence high accompanies thin evidence, and set an alert when the ratio degrades.

**Example 3: The undetectable fabrication.** A legal tech platform summarised contracts. Output was prose. A model update caused the system to occasionally include terms that were not in the contract — plausible legal language that the model generated from its training data. No one noticed because the output was readable prose and no one checked each summary against the source contract. After a client complained about a contract summary that did not match the actual contract, the team added a structured output with a basis field that must quote the specific contract clause the finding is based on. Now every finding can be checked against the source — and fabricated findings fail the check.

The pattern in all three: **prose outputs cannot be automatically validated, tested, routed, or measured.** They fail quietly, in downstream processes, weeks after the model update that caused them. Structured outputs turn the same content into data that a program can check — and what can be checked can be maintained.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Why is structure so important? What does it actually buy you?" | After Opening — before "Making the Output Machine-Checkable" | Alt 1: Analogy |
| 2 | "Can you show me what happens when you don't use structured outputs?" | After "Constrained Decoding" — before "Rationale" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
