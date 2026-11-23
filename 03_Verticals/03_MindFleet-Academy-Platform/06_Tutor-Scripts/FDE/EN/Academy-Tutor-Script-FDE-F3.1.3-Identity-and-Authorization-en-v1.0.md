---
title: FDE-F3.1.3 — Identity and Authorization — Tutor Script
lesson_id: FDE-F3.1.3
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 3
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 6, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.1.3_Identity-and-Authorization.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F3.1.3: Identity and Authorization

> **What this script does:** Voice tutor teaching F D E Strand F3, Unit 6, Lesson 3 — Identity and Authorization. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Check That Ran Too Early

An endpoint for fetching an invoice does this:

> *(Audio walkthrough)*: In multi-tenant security: tenant ID is never trusted from client request bodies; it is extracted from validated authentication tokens and bound into database queries.


This is the most common shape of authorization code in the world, and it is written by competent people. It also contains four distinct defects, none of which looks like a bug in review.

First, the record is read before permission is decided. By the time the comparison runs, the record is in the process's memory. The rule established earlier: validate, then authorise, then act. Reading first means a code path exists in which another tenant's data was loaded, and every later defect in that path is a leak.

Second, the error distinguishes two different situations. A `403 Forbidden` for "exists but not yours" and a `404 Not Found` for "does not exist" together form an existence oracle. An attacker who can tell those apart can enumerate which invoice IDs are real.

Third, the check is a statement in one function. Anything that queries invoices and forgets this line is a breach. Authorization that must be remembered at every call site is authorization that will eventually be forgotten at one.

Fourth, and least visible, the query has no tenant predicate. The correct fix is not a better `if` after the fetch. It is a query that cannot return another tenant's row at all, because the database refuses.

That fourth point is the chapter.

[BRANCH: "What's the difference between authentication and authorization? I keep hearing them used interchangeably."]
→ Alternative 1: Analogy

### Authentication Is a Claim, Authorization Is a Decision

Two questions, kept separate:

| The question asked | Answered by | Failure means |
|---|---|---|
| Who is this? | Authentication — credentials, token, certificate | You are talking to an unknown entity |
| What may it do? | Authorization — policy over subject, action, resource | A known entity did something it should not |

They are routinely conflated because a token carries both. A JWT gives you a signed assertion of *who* plus claims that *look like* permissions. Treating those claims as the authorization decision is a category error with a specific consequence: a claim in a token is a statement made when the token was minted; a decision is a judgement about the request in front of you now.

A token minted an hour ago that says `role: admin` tells you the subject was an admin an hour ago. Whether it should delete *this* record, which belongs to another tenant and is under legal hold, is not in the token.

> **A token is evidence about the past. Authorization is a decision about the present.**

There are three models, and each is for a different job:

| Model | Decides on | Strength | Weakness |
|---|---|---|---|
| **RBAC** — role-based | The subject's role | Simple, auditable, understandable | Coarse; role explosion as exceptions accumulate |
| **ABAC** — attribute-based | Attributes of subject, resource, action and context | Fine-grained; expresses real policy | Harder to reason about; policy becomes code |
| **ReBAC** — relationship-based | The subject's relationship to the resource | Natural for hierarchies and sharing | Needs a relationship store to stay consistent |

The practical position: RBAC for the coarse gate, ABAC or relationship checks for the fine one. A role says "this person may read invoices"; an attribute comparison says "and only invoices belonging to their own distributor, in an open period, from an approved network." The distinction matters most in tenancy, where the coarse answer is always yes and the fine answer decides everything.

### Where the Decision Belongs

Three placements, in increasing order of reliability:

| Placement | Enforced by | Defeated by |
|---|---|---|
| Application code at each call site | Discipline | One forgotten check, one new endpoint |
| Shared middleware or policy layer | A single implementation | Any path that bypasses the layer |
| The data store | The database engine | Nothing that goes through the store |

The third is not always available; it is available far more often than it is used. Where the store can enforce it, the store should, because the store is the last thing every read and write must pass through.

Three layers of check is not paranoia; it is an acknowledgement that each layer fails differently:

| Layer | Catches | Fails when |
|---|---|---|
| Edge — token validation, gateway | Unauthenticated and malformed requests | A valid token for the wrong tenant |
| Application — policy check | Requests whose subject lacks the role | A new path that skips the check |
| Data — row-level predicate | Any query without the tenant context | The context was never set |

The layers are not redundant. Each catches a class the others do not, and the third catches the one that code review cannot: the endpoint somebody adds next quarter.

### Tenancy: The Boundary That Must Not Be Remembered

In a single-tenant system, an authorization bug exposes one customer's data to their own users. In a multi-tenant system, it exposes every customer to every other. The blast radius is a function of how many tenants you have, which means the risk grows precisely as the product succeeds — and it grows silently, because the code did not change.

The common design passes `tenant_id` in the payload or the query string, and trusts the client to be truthful about it:

> *(Audio walkthrough)*: In an insecure pattern: trusting client-supplied tenant identifiers allows malicious actors to forge tenancy; tenant context must always be derived from cryptographically verified tokens.


That is a client-controlled authorization boundary, which is another way of saying there is no boundary. The correct shape establishes the tenant from the verified token, on the server, and never from anything the client can set:

> *(Audio walkthrough)*: In the secure pipeline: incoming requests first verify the token, resolve the tenant identity from claims, and bind the tenant filter directly to all database operations.


The platform's version of this rule is blunt and worth memorising: **tenant assignment is server-side, and client-supplied tenant identifiers are ignored.** Ignored, not validated — because validating a client's claim about its own tenancy still leaves the claim as the input.

Row-level security attaches the tenancy predicate to the table rather than to the query:

> *(Audio walkthrough)*: With database-level row-level security: a tenant isolation policy guarantees that queries can only ever access rows belonging to the authenticated tenant.


Every query against `invoices` — from the application, a report, an ad-hoc script sharing the connection role — is filtered by the database. There is no code path to forget, because there is no path that bypasses the engine.

Three properties make this worth the setup cost. It is fail-closed: a missing tenant context should yield no rows, not all rows. It covers paths you did not write — migration scripts, analytics jobs, future services inherit the boundary without knowing about it. And it is auditable as a schema artefact — "show me the tenancy policy" is a question with a file as an answer, rather than a grep across handlers.

Two limits to state. Row-level security applies to the database, so anything that leaves the database — an export, a cache, a log, a message — leaves the boundary with it and needs its own control. And it depends on the connection's role not being an administrative bypass, because a superuser role ignores policies entirely.

### The Audit Is Part of the Control

Authorization decisions should be recorded, and the record needed is narrow: the subject, the action and resource, the decision, the policy or rule evaluated, and the tenant context. A denial with no record is an event nobody can investigate. An allowance with no record is an action nobody can attribute. Both are cheap to write and expensive to reconstruct afterwards.

### Why Authorization in Application Code Is a Suggestion

Application-level authorization is a convention, and conventions hold as long as every author remembers them at every call site, forever — including under deadline, including in code written by someone who joined last month. That is not a criticism of developers. It is an observation about the mechanism: a control whose correctness depends on being uniformly applied is a control that fails probabilistically, and the probability compounds with codebase size.

The remedy is not more discipline. It is moving the control to a layer where forgetting is impossible:

| Control | Depends on | Fails |
|---|---|---|
| A comment saying "remember to filter" | Being read | Immediately |
| A shared helper everyone must call | Being called everywhere | When one path does not call it |
| Middleware on every route | The route being registered through it | For jobs, scripts, replicas |
| A database policy | Nothing — it is the engine | Only if bypassed by privilege |

The progression is from "remembered" to "structural," and every step is a real reduction in the class of defects that can exist.

Three honest limits, because a security chapter that claims completeness is not one. It does not protect data that leaves the store — exports, caches, logs, message payloads and backups all cross the boundary, and each needs its own control. It does not decide policy — a policy that is enforced perfectly and written wrongly is a perfectly enforced wrong answer. And it does not cover the human path — support tooling, administrative consoles and direct database access are the most common sources of real-world cross-tenant exposure, and none of them is an application code path.

That third limit ends most security conversations honestly. The system you built is only as private as its least-audited human access.

[BRANCH: "Can you show me a real example of a cross-tenant data leak?"]
→ Alternative 2: Examples

### The One That Matters

> **The tenancy boundary is not a check you perform. It is a place data cannot be read from.**

Everything else in this chapter is scaffolding around that sentence. The `if` statement, the middleware, the audit record — each is useful, and each is weaker than a predicate the engine applies to every query that will ever run against the table.

And the corollary worth carrying into any audit: once the boundary is structural, the interesting question stops being "is the code correct" and becomes "who holds the credential that goes around it."

### Closing — What to Think About Before Unit 7

Three questions:

1. Name the four defects in the fetch-then-compare pattern. Which one is invisible in code review?
2. Why does returning `404` instead of `403` for a cross-tenant resource matter?
3. What is the difference between a tenant identifier that is validated and one that is ignored?

Before Unit 7 — Boundaries and Deployment Shape — think about this: you now know who may invoke an integration and where the boundary is. Next, these decisions stop being properties of code and become properties of a topology that someone must operate — what should be separate, and in which region does each part come to rest.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "What's the difference between authentication and authorization? I keep hearing them used interchangeably."
> **Purpose:** Distinguish authentication from authorization using a building-access analogy.
> **Duration:** ~2 min

Think of it this way. You arrive at a secure office building. At the front desk, you show a government-issued ID. The guard checks it, sees it's valid, and lets you through the lobby. That's authentication — establishing who you are.

Now you walk to a door marked "Finance Records." You have a valid ID, so you passed authentication. But the door has a keycard reader, and your badge only grants access to the Engineering floor. The reader beeps red. You are authenticated — the building knows who you are — but you are not authorised to enter this room. That's authorization — deciding what a known person may do.

Here's where the confusion comes in. Many systems hand you a single card that does both: it proves your identity and encodes your permitted floors. Because one artefact does both jobs, people collapse the two questions into one. But they are genuinely different questions, answered at different times, with different failure modes.

The card proves identity *when it was issued*. Authorization is a decision about *this door, right now*. Suppose your card says "Engineering" and was issued last year. It is valid evidence that you were an Engineering employee last year. Whether you should enter the Finance door today — which now belongs to a different company after a merger — is not in the card. The card is evidence about the past. The door's reader makes a decision about the present.

That's why a token that says `role: admin` is not the same as an authorization decision. The token was minted when the subject was an admin. Whether they may delete *this* record — which now belongs to another tenant and is under legal hold — is a separate judgement, made now, against the resource in front of the system. Authentication answers "who is asking." Authorization answers "may this specific person do this specific thing, to this specific thing, right now."

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me a real example of a cross-tenant data leak?"
> **Purpose:** Concrete examples of cross-tenant authorization failures in production systems.
> **Duration:** ~2 min

Here are three real examples of cross-tenant failures, and what each teaches.

**Example 1: The enumerable invoice IDs.** A billing platform returned `403 Forbidden` when a user requested another tenant's invoice, and `404 Not Found` when the invoice did not exist. An attacker wrote a script that tried invoice IDs 10000, 10001, 10002, and so on. A `403` meant "exists, not yours"; a `404` meant "does not exist." Within an hour, the attacker had enumerated thousands of valid invoice IDs. The platform's fix was to return `404` for both cases — an attacker learns nothing beyond "not available to you." The lesson: a cross-tenant fetch and a genuinely missing resource must look identical, or the difference is an enumeration oracle.

**Example 2: The forgotten filter.** A SaaS analytics platform isolated tenants with a filter in each query handler. Every handler had the same line: `WHERE tenant_id = current_tenant`. One handler — a new report added by a developer who joined the week before — forgot the filter. For three months, any tenant could see another tenant's report data by guessing the report ID. The platform's fix was not to review every handler again. It moved the tenant predicate into a row-level security policy on the database, so every query against the table is filtered by the engine — including the one nobody reviewed. The lesson: authorization that must be remembered at every call site will eventually be forgotten at one; a control that can be skipped will be skipped.

**Example 3: The client-supplied tenant.** A multi-tenant tool took the tenant identifier from the request payload: `tenant = request.json["tenant_id"]`. A customer set their tenant ID to another customer's ID, and the system returned the other customer's data — because it trusted the client's claim about its own tenancy. The platform's fix was to resolve the tenant from the verified token on the server, and ignore any client-supplied tenant identifier entirely. The lesson: a tenant identifier validated from the client is still a client-controlled boundary; the correct shape establishes tenancy server-side, from a source the client cannot set.

The pattern in all three: the failure was not a missing check. It was a control that lived in the wrong layer — remembered in code, trustable from the client, or distinguishable in the response. The fix is always to move the control to a layer where forgetting or forging is not an option.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What's the difference between authentication and authorization? I keep hearing them used interchangeably." | After Opening — before "Authentication Is a Claim, Authorization Is a Decision" | Alt 1: Analogy |
| 2 | "Can you show me a real example of a cross-tenant data leak?" | After "Why Authorization in Application Code Is a Suggestion" — before "The One That Matters" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
