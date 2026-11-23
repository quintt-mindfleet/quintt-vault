---
title: FDE-F3.1.2 — Reliability and Contracts — Tutor Script
lesson_id: FDE-F3.1.2
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 2
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 6, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.1.2_Reliability-and-Contracts.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F3.1.2: Reliability and Contracts

> **What this script does:** Voice tutor teaching F D E Strand F3, Unit 6, Lesson 2 — Reliability and Contracts. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Second Confirm

A distributor's sales representative approves a dispatch on a phone, in a warehouse, on a poor connection. The approval request times out. The app retries.

The server receives the approval twice, four seconds apart. Both are valid requests. Both pass authorisation. The dispatch is confirmed twice.

Downstream, the pricing engine has already computed a total. Two confirmations produce two confirmations of the same order — and because the pricing engine is deterministic, both compute the same figure. Nothing looks wrong. Then reconciliation runs, finds the order confirmed twice, and the finance team spends two days establishing whether the distributor was charged once or twice.

The answer, in this case, is once — because the charge step happened to be idempotent. That is not a design; that is a coincidence that prevented an incident.

Now change one detail. Suppose the confirm step also decremented available stock. Two confirms, two decrements, and a phantom shortage that appears weeks later as an unexplained stock-out.

Three things went wrong, and only one of them is about retries:

| What failed | Why |
|---|---|
| The retry was permitted without a stable identity | Two requests, no way to tell they were the same intent |
| The gate had no version check | Both requests passed because neither knew the other existed |
| The consequence was not idempotent | The repeated confirm produced a repeated effect |

This chapter is about all three, because fixing only the first is the most common and least effective response. An idempotency key without a version check still lets two different late requests both pass. A version check without idempotent effects still lets a legitimate retry produce a duplicate.

[BRANCH: "What do you mean by 'exactly once'? Can a system really be exactly once?"]
→ Alternative 1: Analogy

### A Contract Is a Promise About Behaviour Under Failure

Across an organisational or tenant boundary, a contract becomes harder in three specific ways:

- **You do not control the caller.** You cannot fix their retry policy, their clock, or their interpretation of a timeout.
- **You cannot see their failure.** A caller that gives up looks identical to a caller that succeeded, from your side.
- **The consequences outlive the request.** A duplicate in your system is a discrepancy in someone else's accounts.

That third is why contracts in financial and operational systems are stricter than in most software. A duplicate row in a content system is an annoyance; a duplicate confirmation in a dispatch system is an accounting event.

A reliable contract needs four clauses:

| Clause | What it promises | What breaks without it |
|---|---|---|
| **Identity** | A request can be recognised as the same intent when repeated | Every retry is a new operation |
| **Versioning** | Concurrent updates cannot silently overwrite each other | Last-write-wins corruption |
| **Idempotency** | A repeated valid request produces one effect | Duplicates across every retried call |
| **Outcome envelope** | Every response says what happened, in a form the caller can act on | The caller guesses, and guesses wrongly |

Notice that the first three are not independent. Identity makes idempotency possible; versioning makes identity meaningful under concurrency. A contract with idempotency but no versioning handles retries and fails on simultaneous edits — which is exactly the case where a governance gate matters most.

### Versioning: Optimistic Concurrency as a Governance Control

There are two ways to handle two simultaneous writers, and only one is acceptable for a consequential operation.

Pessimistic locking holds a lock while a writer thinks. It is correct, and it does not scale into a mobile client that may never come back. Optimistic concurrency carries a version with the record. A write states the version it read; the system accepts only if the record is still at that version.

> *(Audio walkthrough)*: In versioning and concurrency control: update requests supply an expected version header, ensuring two workers do not overwrite each other's changes.


The second response is the valuable one. It converts a silent overwrite into an explicit conflict that a human or a policy can resolve — which is why the platform treats version pinning as a governance gate rather than a concurrency optimisation. A dispatch approval that overwrites a concurrent override has not merely lost data; it has lost the record of a decision someone made.

The failure mode optimistic concurrency introduces must be handled explicitly: **a 409 is not an error to retry automatically.** Retrying a conflict without re-reading is how last-write-wins gets reintroduced through the back door.

### The Outcome Envelope

A caller who cannot distinguish outcomes will invent them.

| Outcome | Meaning | Caller action |
|---|---|---|
| `applied` | The mutation took effect now | Proceed |
| `already_applied` | The same intent had already taken effect | Proceed — this is success |
| `conflict` | Another writer won; re-read and decide | Re-read, do not blind-retry |
| `rejected` | Policy or validation refused it | Fix the request; do not retry |
| `unavailable` | Dependency down; nothing happened | Retry with backoff |

`already_applied` is the clause teams omit, and its absence is what makes retries dangerous. If the server cannot say "I already did this," the caller must assume either that it did or that it did not — and both assumptions are sometimes wrong.

### Exactly-Once Is a Lie You Implement

Every network you will build on delivers at least once, or at most once, or sometimes both. It does not deliver exactly once, because a timeout is indistinguishable from a lost response — the sender genuinely cannot know whether the effect occurred.

So "exactly once" is not a delivery property. It is an effect property you construct:

> **At-least-once delivery, plus idempotent handling, equals an exactly-once effect.**

That sentence is the whole discipline. You are not trying to prevent duplicate delivery — you cannot. You are trying to make the second delivery harmless.

There are three levels of idempotency, and the one you need is the third:

| Level | Mechanism | Protects against |
|---|---|---|
| **Naturally idempotent** | The operation is a state assignment | Repeats of the same request |
| **Key-based** | A caller-supplied key maps the request to a recorded outcome | Repeats of the same intent, including retries with different request IDs |
| **Effect-level** | The effect itself is conditional | Repeats regardless of what the caller sent |

Key derivation is the mechanism, and it is where implementations fail. A key derived from the *attempt* — a fresh UUID per call — is unique per attempt and protects nothing. A key derived from the **intent** — operation, target, and the caller's logical transaction — means two attempts at one intent collapse into one.

Two further requirements that are easy to miss. The key must be recorded atomically with the effect — a key written after the effect can be lost in a crash between the two, and the retry then duplicates. And the key must be scoped to the caller and operation, not global — a global key space lets one tenant's identifier collide with another's.

### Effects That Resist Idempotency, and the Ledger

Some effects cannot be made idempotent directly: decrementing a counter, appending to a journal, firing an action in the physical world. The standard remedy is to convert the operation from a delta into a decision recorded once:

> *(Audio walkthrough)*: In a fragile non-idempotent operation: repeating 'stock = stock minus one' double-decrements inventory; a robust implementation uses idempotency keys to guarantee at-most-once mutation.


This is why financial systems keep immutable records and derive balances, rather than mutating a balance in place. The record is the truth; the balance is a projection. A repeat can add a second record attempt and be refused, but it cannot silently alter a number the truth was computed from.

That property — immutability of the financial record — enables replay and reconciliation, and makes the accounting defensible after the fact.

### Reconciliation Is a Feature, Not an Apology

A reliable integration assumes messages will be lost and provides a way to find out. Every request carries an identity you can search by later. Every effect is recorded with the identity that caused it. A reconciliation job compares what you believe happened with what the counterparty believes happened. Mismatches are surfaced as work items, not swallowed as noise.

The sentence worth carrying into an interview: *"the system was reliable because we could always tell what had happened, not because nothing ever failed."*

### Deterministic Core, Advisory Edge

A system is only as reliable as its least predictable component. If a non-deterministic component can write operational state, no amount of contract discipline establishes what happened, because the write itself was not reproducible.

The platform's answer is a boundary:

> **Operational mutations must be deterministic, executed only through approved endpoints. A I surfaces are read-only advisors; any mutation they propose must be routed through a deterministic A P I with explicit policy and audit.**

| Layer | May do | May not do |
|---|---|---|
| **Deterministic core** | Mutate operational and financial state, via versioned approved endpoints | Invoke a model in the compute path |
| **Advisory edge** | Read, suggest, rank, draft, orchestrate | Write operational state directly |

Four consequences follow, and each is a reliability property rather than an A I property. The core is replayable. The edge is cheap to change. The audit is decidable — every mutation has a deterministic cause you can name. And failure is attributable — when the edge is wrong, the core still contains a valid record of what it was asked to do.

This is the same separation F2.3.2 arrived at from a safety direction. When three independent arguments produce the same architecture, that is usually a sign it is load-bearing.

### Reliability Is Bounded by the Weakest Contract

Closing on the honest limit. Contract discipline, idempotency and determinism make *your* side trustworthy. They cannot make a counterparty's side trustworthy. So a reliable integration also needs properties that are about watching rather than promising: observable effect rate, reconciliation, dead-letter visibility, and contract drift detection. None of these prevents a failure. All of them convert silence into a work item.

[BRANCH: "Can you show me a real example of a retry causing a duplicate?"]
→ Alternative 2: Examples

### The One That Matters

> **"Exactly once" is not a delivery guarantee. It is a property you construct on the receiving side.**

The hook's team did not have a retry bug. They had a contract that could not express "this is the same request" and could not express "someone else already decided," and an effect that could be applied twice if either of those gaps was hit. The retry merely revealed it.

### Closing — What to Think About Before Lesson 3

Three questions:

1. Name the four clauses a reliable contract needs. Which one is most often omitted, and why is its absence what makes retries dangerous?
2. Why must a 409 conflict never be retried blind?
3. What is the difference between an attempt-derived key and an intent-derived key?

Before Lesson 3 — Identity and Authorization — think about this: you now have a contract that cannot be duplicated. Next is the harder question — who is allowed to invoke it at all, and why authorisation that lives in application code is a suggestion rather than a boundary.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "What do you mean by 'exactly once'? Can a system really be exactly once?"
> **Purpose:** Explain exactly-once delivery vs exactly-once effect using a postal analogy.
> **Duration:** ~2 min

Think of it this way. You mail a payment order to a supplier. The postal service is not reliable — letters sometimes arrive twice, and sometimes never. You cannot make the postal service deliver exactly once. You can only design the system at the other end so that a duplicate letter is harmless.

That is the distinction. The delivery is at-least-once — it may come twice, or it may not come at all. The effect is exactly-once — the supplier records your order once, even if two letters arrive. You construct the exactly-once effect by making the receiving side idempotent: when the second letter arrives, the supplier sees it is the same order and says "I already processed this" instead of processing it again.

Here's the part teams get wrong. Suppose you stamp each letter with a fresh number before sending it. The first letter is number 101, the retry is number 102. From the supplier's perspective, those are two different orders — so it processes both. The key must be derived from the *intent*, not the attempt: "pay supplier X for invoice Y." Then letter 101 and letter 102 both carry the same intent, and the supplier's idempotency check collapses them into one.

And here is the part that is genuinely hard. The supplier must record the order and the fact that it was processed in the same step. If the supplier processes the order and then, before recording that it was done, the building burns down — the retry arrives and the order is processed again. The key and the effect must be recorded atomically. One transaction, not two.

So the answer to "can a system really be exactly once?" is: not the delivery. The delivery is never exactly once. But the effect can be, if you construct it deliberately — with intent-derived keys, recorded atomically, and effects that are conditions rather than blind changes.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me a real example of a retry causing a duplicate?"
> **Purpose:** Concrete examples of retry-induced duplicates in production systems.
> **Duration:** ~2 min

Here are three real examples of retries causing duplicates, and what fixed each.

**Example 1: The double-charged subscription.** A SaaS company's billing endpoint charged customers monthly. A customer's payment processor timed out, the billing service retried, and the customer was charged twice. The company's first fix was to make the charge idempotent — but they keyed the idempotency key on the retry's request ID, which was fresh each time, so the key protected nothing. The real fix was to key on the intent: the customer ID plus the billing period. Now a retry with a different request ID collapses into the same intent and the duplicate is refused. The lesson: a key that exists but is derived from the attempt rather than the intent protects nothing.

**Example 2: The lost stock decrement.** A dispatch system confirmed an order and decremented available stock. On a poor connection, the confirm timed out and retried. The confirm was idempotent — a second confirmation returned `already_applied` — but the stock decrement was a blind `stock = stock - 1`, applied twice. Two confirms, two decrements, and a phantom shortage appeared weeks later as an unexplained stock-out. The fix was to convert the delta into a decision recorded once: append an immutable confirmation record (unique on the key), then derive stock from the records. A duplicate attempt adds no record, and the derived stock is stable after any number of retries. The lesson: a delta can be applied twice; a decision recorded once can be refused.

**Example 3: The duplicate invoice.** A finance system created an invoice when a customer signed a contract. The signature service timed out, the finance system retried, and two invoices were created for one contract. The company added optimistic concurrency: each invoice carry a version, and the create states the version of the contract it read. Two concurrent creates from the same version — one succeeds, one gets a 409 conflict. And critically, the retried 409 is not blindly retried: it re-reads the contract first. The lesson: versioning converts a silent overwrite into an explicit conflict, but a 409 must never be retried blind — that reintroduces last-write-wins through the back door.

The pattern in all three: the retry is not the bug. The bug is a contract that cannot say "this is the same request" or "someone else already decided." Fix the contract, and the retry becomes harmless.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What do you mean by 'exactly once'? Can a system really be exactly once?" | After Opening — before "A Contract Is a Promise About Behaviour Under Failure" | Alt 1: Analogy |
| 2 | "Can you show me a real example of a retry causing a duplicate?" | After "Reliability Is Bounded by the Weakest Contract" — before "The One That Matters" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
