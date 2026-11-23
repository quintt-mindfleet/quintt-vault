---
title: FDE-F1.2.1 — HTTP Service Basics — Tutor Script
lesson_id: FDE-F1.2.1
strand: F1
strand_title: "Foundations and Core Engineering"
sequence: 4
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F1, Unit 2, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F1-Foundations-and-Core-Engineering/F1.2.1_HTTP-Service-Basics.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F1.2.1: H T T P Service Basics

> **What this script does:** Voice tutor teaching F D E Strand F1, Unit 2, Lesson 1 — H T T P Service Basics. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The A P I Is a Promise About Failure

Everything so far in Strand F1 has been a function called by you, in your environment. You wrote the normaliser, you tested it locally, you committed it with a good message. But now it becomes an endpoint — called by people you've never met, in conditions you did not choose, over a network you don't control.

This changes everything.

An A P I endpoint is not a function. It's a promise — and specifically, it's a promise about failure. Callers depend on your error behaviour because that's the only time they need to reason about you. The success path is obvious: you return 200 and the data. But what happens when the record doesn't exist? When the input is wrong? When a downstream dependency is down? When an unexpected exception occurs?

Those are the questions this lesson answers. Because a caller who gets a `500` with a stack trace is a caller who now has your file paths, your library versions, and your internal architecture. A caller who gets a `200` with a fabricated answer is a caller who believes something that isn't true.

[BRANCH: "Why is the error path more important than the success path?"]
→ Alternative 1: Analogy

### The Five-Part Contract

Every endpoint defines five things. Together, they're the contract — the agreement between you and every caller.

**1. Method.** GET, POST, PUT, DELETE. Each one has a meaning. GET is safe and idempotent — calling it twice doesn't change anything. POST is "create one" — calling it twice creates two. That distinction matters for retries, which we'll cover in F1.2.2.

**2. Path.** Where the endpoint lives. `/v1/cases/summary` — version 1, cases resource, summary operation.

**3. Request shape.** What the caller sends. In this programme, it's a `CaseSummaryRequest` with a `case_id` (string, required) and `include_priority` (boolean, optional, defaults to true).

**4. Response shape.** What you return. A `CaseSummaryResponse` with `case_id`, `customer`, `amount`, `status`, and `priority`.

**5. Failure behaviour.** What you return when things go wrong. This is the part most developers underinvest in, and it's the part callers depend on most.

### Status Codes That Mean Something

Here's the status code vocabulary you need to get right. The distinctions matter because they tell the caller what to do.

`200 OK` — success. The request was valid, the record exists, here's the response.

`400 Bad Request` — the request could not be understood. Malformed syntax, unparseable body. "I couldn't even read what you sent."

`422 Unprocessable Content` — the request parsed correctly but is semantically invalid. The body was valid J SON, but `case_id` was empty, or `status` was "archived" instead of one of the three valid values. "I understood what you sent, and it's wrong."

The distinction between 400 and 422 is not academic. If you return 400 for a semantically invalid body, the caller thinks their J SON is malformed and they start debugging the syntax. But the syntax is fine — the values are wrong. They're looking in the wrong place. 400 means "couldn't parse." 422 means "parsed, but wrong."

`404 Not Found` — the request was valid but the resource doesn't exist. The `case_id` is fine, but there's no case with that ID.

`503 Service Unavailable` — the server is functioning but a dependency is not. The case database is down, or the model provider is unreachable. This is temporary and retryable.

`500 Internal Server Error` — something unexpected happened. An unhandled exception, a bug in your code. This is not retryable in the same way — the caller should escalate, not retry.

The distinction between 500 and 503 is the same as 400 and 422: it tells the caller whether to retry or escalate. A 503 says "try again in a moment." A 500 says "this is a bug, don't retry, report it."

### Fail Closed: The Decision That Defines the F D E Role

Here's the single most consequential judgement in this lesson, and it appears again in F2.3.2 and F4.2.3.

There's a specific pattern that recurs in A I systems: a dependency fails, and the system manufactures a plausible answer instead.

> *(Audio walkthrough)*: In the service flow: the caller sends a request to the endpoint, the endpoint routes it to the model provider, and on timeout returns a 503 Service Unavailable error with a retry flag.


The caller now believes they received an answer. In a governance product, a fabricated answer delivered with confidence is worse than an outage — because an outage is visible and a fabrication is not.

The F D E position, and the platform's position, is that the endpoint must **fail closed**:

> *(Audio walkthrough)*: In the service flow: the caller sends a request to the endpoint, the endpoint routes it to the model provider, and on timeout returns a 503 Service Unavailable error with a retry flag.


An honest `503` costs a retry. A fabricated `200` costs trust, and possibly a regulatory finding. This is the rule: when correctness cannot be established, do not return content. Return an error.

### Errors That Do Not Leak

Three things an error must never do:

**1. Leak internals.** A stack trace, a S Q L fragment, a file path, a library version — these tell an attacker how your system is built. Useful to them, harmful to you.

**2. Leak data.** A "not found" message that echoes the identifier a caller asked for can confirm the existence of records they were not entitled to probe. "No case with ID A-1001 exists" tells a caller that A-1001 doesn't exist — but it also tells them that A-1001 is a valid format, which they can use to probe other IDs.

**3. Lie.** A failure reported as success is the defect that costs the most, because nobody is looking for it.

The fix is a structured error body with four properties:

> *(Audio walkthrough)*: In error responses: when validation fails, the service returns an H T T P 400 Bad Request with a structured J SON body specifying the error code and exact failure message.


A machine-readable `error` code, a human-readable `message`, the offending `field` where applicable, and a `request_id` that ties the client's report to your logs. That last one converts "it failed yesterday" into a searchable query.

**Never include the exception's `str()` in a production response.** Log it with the `request_id`. Return the `request_id`. You get diagnosability without disclosure.

### Validate Before You Act

Order matters. Every endpoint follows the same sequence:

1. Parse the body. Reject `400` if unparseable.
2. Validate the shape and values. Reject `422` with the field.
3. Establish identity. Reject `401`.
4. Check permission. Reject `403` — or `404` if existence itself is sensitive.
5. Act.
6. Map the outcome to a status code honestly.

An endpoint that reads a record before checking permission has already leaked whether the record exists. Validate first, then act.

### Handler, Service, Provider

Here's the architecture that makes an endpoint maintainable:

> *(Audio walkthrough)*: In the three-layer architecture: the outer handler handles routing, the middle service manages business logic, and the inner provider connects to the external world.


Three layers, three reasons to change:

- **Handler** changes when the A P I contract changes — the path, the method, the request parsing, the status mapping.
- **Service** changes when the business rule changes — how a summary is built, what fields are included.
- **Provider** changes when the external dependency changes — the model call, the database query, the C R M integration.

An endpoint that does all three in one function is a function that changes for three unrelated reasons — which means it changes constantly and is never safely modifiable.

The provider boundary is a hard rule in the platform: all model traffic routes through a single gateway. No application code calls a model provider directly. A model swap should be a configuration change, not a code change. That's only possible if the provider is behind an interface.

[BRANCH: "Can you show me what a real A P I failure looks like in practice?"]
→ Alternative 2: Examples

### The One That Matters

> **The endpoint is the door. Everything inside may assume what the door has verified.**

That sentence ties Units 1 and 2 together. In F1.1.1 and F1.1.2 you wrote the checks — the Python normaliser, the TypeScript safe parser. Here you placed them where they actually belong: at the boundary, before anything else happens, before permission is checked, before a record is read.

An endpoint that reads first and validates second has already leaked whether the record exists. Order is not style. It is the control.

### Closing — What to Think About Before Lesson 5

Three questions:

1. Why is an A P I a promise about failure rather than success? What do callers depend on more?
2. What's the difference between 400 and 422? Between 500 and 503? How does each tell the caller to behave differently?
3. What does "fail closed" mean in the context of a dependency outage? Why is a fabricated answer worse than an outage?

Before Lesson 5 — Async and Production Hygiene — think about this: your endpoint now promises the right things. But it has to keep that promise while four hundred callers are waiting, retrying, and timing out. Throughput is the next problem.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "Why is the error path more important than the success path?"
> **Purpose:** Explain why A P I contracts are about failure using a restaurant analogy.
> **Duration:** ~2 min

Think of an A P I endpoint like a restaurant kitchen.

The success path — the food arrives, the customer is happy — that's the obvious part. Everyone designs for success. Everyone thinks about what the plate looks like when it reaches the table.

But the failure paths are what separate a professional kitchen from a amateur one. What happens when the customer orders something that's not on the menu? A professional kitchen says "I'm sorry, we don't have that" — clearly, politely, immediately. An amateur kitchen says "let me try to make it" and gives you something that looks like the dish but isn't. You eat it. You think it's fine. But it's not what you ordered, and you might have an allergy to an ingredient they substituted.

What happens when the kitchen runs out of an ingredient? A professional kitchen says "we're out of that, would you like something else?" — and they do it before they start cooking. An amateur kitchen starts cooking, realises halfway through that they're out, and serves you a half-finished dish with an apology.

What happens when the power goes out? A professional kitchen has a generator, a backup plan, and they tell the customers immediately: "we're temporarily unavailable, please come back in twenty minutes." An amateur kitchen keeps taking orders, keeps cooking in the dark, and serves you food that's undercooked because the oven stopped working midway.

The success path is the food. The failure paths are the professionalism. Callers — customers — remember the failures more than the successes, because the failures are when they're forced to reason about you. A `503` that says "we're temporarily unavailable, please retry" is a professional kitchen. A `200` with a fabricated answer is an amateur kitchen serving you undercooked food with a smile.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me what a real A P I failure looks like in practice?"
> **Purpose:** Concrete examples of A P I failure modes and how to handle them correctly.
> **Duration:** ~2 min

Here are three real A P I failures, and what the correct response should have been.

**Example 1: The leaked stack trace.** A healthcare platform had an endpoint that looked up patient records. When an unexpected exception occurred, the handler returned `str(exc)` in the response body — the full Python exception text. A caller who sent a malformed request got back: `"ValueError: could not convert string to float: 'NaN' at /app/services/patient.py line 42"`. That response tells the caller the exact file path, the line number, the function name, and the internal logic. An attacker can use this to map the system's internals. The correct response: return `{ "error": "internal_error", "request_id": "req_abc123" }` and log the full exception with the request_id. The caller gets a traceable identifier. The developer gets the diagnostic detail. Neither gets the other's information.

**Example 2: The existence leak.** A financial platform had an endpoint that returned `404` when a record didn't exist and `200` when it did. But the error message said "no account found for ID 1007." A caller could probe IDs sequentially — 1001, 1002, 1003 — and determine which accounts existed by whether they got a 200 or a 404. That's a data leak: the caller wasn't entitled to know whether account 1007 existed. The correct response: return the same `404` for both "doesn't exist" and "doesn't exist or you're not allowed to see it." The caller can't distinguish.

**Example 3: The fabricated answer.** A governance platform had an endpoint that summarised case records using an A I model. When the model provider timed out, the handler caught the exception and returned a generic summary — "This case involves a dispute over service delivery" — with a `200` status. The caller believed they received a real summary. But the summary was fabricated. It wasn't based on any case data. It was a template that sounded plausible. For six weeks, callers received fabricated summaries and no one noticed, because the fabricated summaries looked reasonable. The correct response: return `503 { "error": "service_unavailable", "retryable": true, "request_id": "req_xyz" }`. The caller retries. They get a real answer when the dependency recovers. They never receive a fabricated one.

The pattern: **the failure path is where trust is earned or lost.** A leaked stack trace tells an attacker your internals. A leaked existence tells a caller your data. A fabricated answer tells a caller something that isn't true. All three are prevented by the same discipline: structured errors, no disclosure, fail closed.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Why is the error path more important than the success path?" | After Opening — before "The Five-Part Contract" | Alt 1: Analogy |
| 2 | "Can you show me what a real A P I failure looks like in practice?" | After "Handler, Service, Provider" — before "The One That Matters" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
