---
title: FDE-F1.1.2 — TypeScript and JSON Contracts — Tutor Script
lesson_id: FDE-F1.1.2
strand: F1
strand_title: "Foundations and Core Engineering"
sequence: 2
language: en
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F1, Unit 1, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F1-Foundations-and-Core-Engineering/F1.1.2_TypeScript-and-JSON-Contracts.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# Tutor Script — FDE-F1.1.2: TypeScript and JSON Contracts

> **What this script does:** Voice tutor teaching FDE Strand F1, Unit 1, Lesson 2 — TypeScript and JSON Contracts. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Compiler That Leaves

In the last lesson, we talked about Python. Python is honest — it fails loudly when something is wrong. This lesson is about a language that's more dangerous than Python, precisely because it's more convincing.

TypeScript.

Here's the thing about TypeScript. When you write TypeScript, the compiler checks your code while you write it. It catches typos, wrong types, missing fields. It feels like a guarantee. The green build light comes on, the autocomplete suggests exactly the fields you need, and everything feels solid.

Then the code runs. And none of those checks exist anymore.

TypeScript erases its types before the code executes. The interface you defined — the one that said "this object has a `case_id`, a `status`, and an `amount`" — is gone. It existed only during compilation. At runtime, TypeScript is just JavaScript, and JavaScript doesn't know what a `case_id` is. It doesn't check anything. It doesn't enforce anything. It just runs.

So if you receive JSON from an external system — which you always do, as an FDE — TypeScript will not protect you. The compiler checked you while you wrote the code, and then it left. Your runtime is unprotected.

[BRANCH: "Wait, so what's the point of TypeScript if it doesn't actually check anything?"]
→ Alternative 1: Analogy

### Types Describe, Don't Enforce

Let me be precise about what TypeScript types do. They describe. They say "I expect this shape." But they don't enforce — they don't check whether the data actually matches that shape when it arrives.

```typescript
interface CaseRecord {
  case_id: string;
  status: "open" | "pending" | "closed";
  amount?: number;
}
```

This interface tells TypeScript: "there's a `case_id` that's a string, a `status` that's one of three values, and an optional `amount` that's a number." TypeScript uses this to help you while you write code — it catches mistakes, suggests completions, and warns you about type mismatches.

But when JSON arrives from an API — JSON that was serialized from some other system, in another language, on another server — TypeScript does nothing. It doesn't check the `case_id` is a string. It doesn't check the `status` is one of the three valid values. It doesn't check the `amount` is a number. It just hands you the parsed object and trusts you.

And here's where it gets dangerous. A TypeScript cast — `json as CaseRecord` — is not a conversion. It's not a transformation. It's a statement of faith: "I, the developer, promise this is a `CaseRecord`, and TypeScript, you believe me." TypeScript believes you. That's the entire mechanism. And if you're wrong — if the JSON has `case_id` as a number instead of a string — nothing catches it. The code runs, the data flows through, and the bug appears in production, not in your tests.

### JSON Is a Format, Not a Schema

Let me explain what JSON actually is, because the distinction matters enormously.

JSON — JavaScript Object Notation — is a format. It defines syntax: how to write objects, arrays, strings, numbers, booleans, and null. That's what RFC 8259 specifies. It says "here's how you write a JSON document."

But JSON does not define a schema. It doesn't say what fields should exist, what types they should have, or whether there are extra fields you didn't expect. JSON just says "here's the syntax for representing data."

So when you receive JSON from another system, you're receiving data with syntax but no contract. Fields go missing. Types drift — a number arrives as a string. Extra fields appear that you didn't expect. And TypeScript, because it erased its types and doesn't check at runtime, won't catch any of this.

This is the core integration risk. The most expensive bugs in enterprise software aren't crashes — they're silent degradations. A field that defaulted to `undefined`, a status that was coerced to lowercase, an amount that became `NaN` — and a report that's quietly wrong for six weeks before anyone notices.

### The Boundary Rule: unknown In, Validated Type Out

Here's the rule that saves you. It's simple: **use `unknown` at every boundary, and validate explicitly.**

`unknown` is TypeScript's type for "I don't know what this is yet." It's honest. It says "this value could be anything, and I haven't checked it." And unlike `any` — which is also "anything" but disables all checking — `unknown` forces you to narrow it before you use it.

```typescript
function parseCaseRecord(input: unknown): CaseRecord {
  if (typeof input !== "object" || input === null || Array.isArray(input)) {
    throw new ValidationError("payload must be an object");
  }
  
  const raw = input as Record<string, unknown>;
  
  if (typeof raw.case_id !== "string" || raw.case_id.trim() === "") {
    throw new ValidationError("case_id must be a non-empty string");
  }
  
  // ... validate every field ...
  
  return {
    case_id: raw.case_id.trim(),
    status: raw.status as CaseRecord["status"],
    amount: raw.amount !== undefined ? Number(raw.amount) : undefined,
  };
}
```

Notice what this function does that the interface could not. It receives `unknown` — honest about what JSON.parse actually returns. It checks every field. It converts the unknown into a validated `CaseRecord`. The return type is a claim the function has earned, not a cast it asserted.

`unknown` versus `any` matters. `any` disables checking and spreads silently through everything downstream. `unknown` forces you to narrow before use. Use `unknown` at every boundary. Never `any` at a boundary.

### The Three Ways JSON Breaks You

There are only three ways JSON can surprise you at a boundary. Learn these three categories and you'll spend less time debugging.

**1. Missing field.** The field you expected isn't there. `case_id` is absent. Your code tries to access it and gets `undefined`. If you're lucky, you get a `TypeError`. If you're unlucky, the `undefined` flows through and corrupts something downstream.

**2. Type drift.** The field is there, but it's the wrong type. `case_id` arrives as a number instead of a string. `amount` arrives as a string `"900"` instead of a number. The data looks plausible — it's the right kind of value, just the wrong type.

**3. Extra field.** The field is unexpected. Maybe the upstream system added a new field, or renamed an old one, or sent metadata you didn't know about. Extra fields are usually harmless if you ignore them — but if your code tries to iterate over all fields or validate the full shape, unexpected fields can break you.

When your parser rejects something unexpected, classify it against these three. It's faster than debugging from scratch.

[BRANCH: "Can you show me a real example of where this actually bit someone?"]
→ Alternative 2: Examples

### Contracts Across the Wire

Here's the broader principle. When two teams deploy on different days — which is always, in enterprise integration — they need a contract that survives the gap. Four rules keep it alive:

**Additive changes are safe; everything else is not.** Adding an optional field is backwards compatible. Renaming, removing, retyping, or making a field required is a breaking change. Most integration outages are a breaking change that someone believed was additive.

**Version the contract, not the endpoint URL.** A `/v2/` prefix fragments the codebase and produces two half-maintained APIs. A version field in the payload or a header lets one endpoint serve both.

**Be liberal in what you accept, strict in what you send.** Ignore unknown fields on input. Emit exactly the documented shape. This is Postel's robustness principle, applied carefully.

**Never let the contract live only in a document.** A contract in a wiki and not in a test will drift within two sprints. Executable validation, checked in CI — that's the real contract.

### The One That Matters

Here's the sentence that ties this lesson together: **a compiler that checks you is not a system that checks its input.**

TypeScript's types are erased before your code runs. The compiler checked you while you wrote, and then it left. Nothing it told you is true at runtime. That's not a defect to work around — it's what the tool is. The skill is not learning TypeScript's type system. It's learning to notice the exact moment the tooling stops helping and your own validation has to start.

That moment is the boundary. That's where `unknown` goes in and a validated type comes out. That's where the interface's description meets the function's enforcement.

### Closing — What to Think About Before Lesson 3

Three questions:

1. Why is `unknown` safer than `any` at a boundary? What's the difference in how they behave?
2. Name the three ways JSON can break you. Which one is hardest to detect?
3. Why is an additive change safe but making a field required a breaking change?

Before Lesson 3 — Git, Tests and Repeatability — think about this: we've now written two parsers — a Python normaliser and a TypeScript safe parser. But we have no evidence anyone could re-run them. The code exists, the tests exist in your head, but if someone cloned your repository tomorrow, could they reproduce your results? That's the question the next lesson answers.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "Wait, so what's the point of TypeScript if it doesn't actually check anything?"
> **Purpose:** Explain TypeScript's type erasure using a physical-world analogy.
> **Duration:** ~2 min

Think of TypeScript as a building inspector who visits your house before you move in, checks everything, signs off, and then never comes back.

The inspector is thorough. They check the wiring, the plumbing, the structural beams. They make sure the house matches the blueprint. They give you a certificate that says "this building conforms to the plan." That certificate feels like a guarantee. It feels like the house is safe forever.

But here's the thing. The inspector leaves. And after they leave, the house can change. A pipe can break and be repaired with the wrong materials. An electrical panel can be replaced with an unsafe one. The house can shift over time. The inspector's certificate doesn't prevent these changes — it just confirms that at one point in time, the house matched the plan.

TypeScript is the inspector. The types are the blueprint. The compiler check is the inspection. And type erasure is the inspector leaving — after compilation, the types don't exist anymore, and nothing checks whether the runtime data still matches what the inspector saw.

What you need is not just the inspector's certificate. You need a security system that's always on. That's what runtime validation is. The inspector checks once, at build time. The validation function checks every time, at runtime, when data actually arrives.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me a real example of where this actually bit someone?"
> **Purpose:** Concrete examples of silent integration failures caused by unvalidated JSON.
> **Duration:** ~2 min

Here are three real failures, all caused by the same thing: TypeScript types described the shape, but nothing enforced it at runtime.

**Example 1: The lowercase status.** A fintech company received case records from an upstream case management system. Their TypeScript interface said `status: "open" | "pending" | "closed"`. The code cast the JSON directly: `json as CaseRecord`. Then the upstream system sent `"OPEN"` — uppercase. TypeScript didn't catch it because it had erased its types. The code did a switch statement on `"open"`, `"pending"`, `"closed"` — and `"OPEN"` fell through to the default case, which treated it as "unknown status" and silently set it to "pending." For three weeks, every `"OPEN"` case was marked as pending. No one noticed until a manager complained that "pending" cases were being resolved without anyone looking at them.

**Example 2: The missing amount.** A healthcare platform received insurance claims from a partner. The interface said `amount?: number`. The code accessed `claim.amount` directly. But the partner's system had a bug — it stopped sending `amount` for certain claim types. The amount was `undefined`. The code did `if (claim.amount > 10000)` — and `undefined > 10000` is `false` in JavaScript. So high-value claims were silently treated as low-value, and routing rules that should have triggered for amounts above ₹10,000 never fired. The claims were processed, but under the wrong rules. It took six weeks for an auditor to flag the discrepancy.

**Example 3: The extra field.** An e-commerce platform received product data from a supplier. The interface defined a fixed set of fields. The code iterated over all fields to build a search index. The supplier added a new field — `discontinued: true` — without telling anyone. The platform's code picked up the field, indexed it, and suddenly discontinued products were showing up in search results. Customers were ordering products that couldn't be fulfilled. The platform lost money on cancelled orders and shipping for two weeks before someone traced the issue to the new field.

The pattern in all three: **the interface looked like a guarantee, the code trusted it, and nothing checked the actual data.** The fix is always the same — a runtime validation function that takes `unknown`, checks every field, and converts it into a validated type. The interface describes. The validator enforces. You need both.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Wait, so what's the point of TypeScript if it doesn't actually check anything?" | After Opening — before "Types Describe, Don't Enforce" | Alt 1: Analogy |
| 2 | "Can you show me a real example of where this actually bit someone?" | After "The Three Ways JSON Breaks You" — before Contracts Across the Wire | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
