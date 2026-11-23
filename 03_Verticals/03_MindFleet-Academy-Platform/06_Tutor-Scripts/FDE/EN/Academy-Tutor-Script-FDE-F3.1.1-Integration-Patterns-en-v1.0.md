---
title: FDE-F3.1.1 — Integration Patterns — Tutor Script
lesson_id: FDE-F3.1.1
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 1
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 6, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.1.1_Integration-Patterns.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F3.1.1: Integration Patterns

> **What this script does:** Voice tutor teaching F D E Strand F3, Unit 6, Lesson 1 — Integration Patterns. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — The Integration That Could Not Leave the Country

Imagine an engineering team builds a useful thing. Their product reads a customer's order records from an Indian retail E R P, enriches them with a hosted analytics service, and returns a summary. The architecture is a diagram anyone would approve:

> *(Audio walkthrough)*: In the data pipeline: on-premise E R P data flows through the integration service and reaches the hosted analytics A P I securely.


It works. It is well tested. Then procurement sends it back, and the reason is a single sentence: *"Which country is the analytics service in, and what payment data does it see?"*

The team's first answer is that the analytics service only receives order data — amounts, SKUs, timestamps — not card numbers or bank details. They expect that to close the question. It does not, for two reasons they had not encountered.

First, the classification is not theirs to make. India's R B I directive on storage of payment system data requires payment system data to be stored only in India. Whether a derived summary or an aggregated total counts as "payment system data" is a question about the regulatory definition, not about the engineer's intuition — and an architecture that cannot answer it must be redesigned so the answer is unnecessary.

Second, the data is not simply "the customer's." Under India's Digital Personal Data Protection Act, personal data moves on a lawful basis, and cross-border transfer is permitted except to countries the Central Government has notified as restricted. That is a negative list — operationally simpler than an adequacy regime, and requiring ongoing monitoring, because the list can change after your architecture is fixed.

Neither constraint is exotic. Both are ordinary facts of building in India. But notice what they did to the design: they arrived after the pattern was chosen, and the pattern had no place to put them. This chapter is about choosing patterns that have a place to put them.

[BRANCH: "What do you mean by a pattern versus a protocol? How is that different from just picking a technology?"]
→ Alternative 1: Analogy

### The Pattern Is Not the Protocol

A pattern is a shape of coupling. A protocol is today's way of expressing it. REST, gRPC, message queues, webhooks and file drops are protocols; request-response, publish-subscribe, and choreography versus orchestration are patterns.

This distinction earns its place because protocols churn and patterns do not. The vocabulary in this chapter is older than every framework you will use, and will outlive them.

There are four decisions every integration makes, and the fourth is the one left implicit:

| Decision | Options | What it determines |
|---|---|---|
| **Direction** | Pull or push | Who initiates, and therefore who must be reachable |
| **Timing** | Synchronous or asynchronous | What happens when the other side is slow, down or absent |
| **Coupling** | Shared contract or shared database | What breaks when either side changes |
| **Ownership of failure** | Caller retries, queue retries, or a human | Who is accountable when it does not work |

The fourth is the one that generates the incidents, and it is almost never written down.

### Synchronous Request-Response: the Default, and Its Honest Limits

> *(Audio walkthrough)*: In a synchronous pattern: the client sends a request and waits directly for the service response; if the downstream service stalls, the caller blocks.


Synchronous request-response is the default, and it is right when the caller genuinely cannot proceed without the answer. But its costs are stated plainly, not hidden:

- **Availability is multiplied.** If the caller is 99.9% and the dependency is 99.9%, the composed path is about 99.8% — and it degrades multiplicatively with each synchronous hop.
- **Latency is summed.** Every hop is on the critical path.
- **Failure is contagious.** The dependency's slowdown becomes the caller's timeout, which becomes the caller's caller's outage.
- **The callee must be reachable.** In a partner integration, that means a conversation about network paths and allowlists before any code is written.

When it is right: the caller genuinely cannot proceed. That is less often than the default suggests.

### Asynchronous Messaging: Decoupling the Three Things Sync Couples

> *(Audio walkthrough)*: In an asynchronous queue pattern: the producer pushes messages to a broker, and consumers process at their own pace, fully decoupling the systems.


Asynchrony decouples time — the producer does not wait — availability — the consumer may be down when the message is sent — and identity — the producer need not know who consumes. The costs are equally specific, and they are the ones teams underestimate:

| Cost | Detail |
|---|---|
| **Ordering** | Not guaranteed without explicit design; two events about the same record can be processed out of order |
| **Duplication** | At-least-once delivery means the consumer will see duplicates — hence idempotency |
| **Debuggability** | A failure is not a stack trace at the caller; it is a message in a dead-letter queue someone must look at |
| **Eventual consistency** | The system is briefly inconsistent by design, and every consumer must tolerate that |

That last row is not a flaw to apologise for. It is the trade: you bought availability and decoupling, and you paid with instant consistency.

### The Patterns Worth Naming

| Pattern | Shape | Use when |
|---|---|---|
| **Request-response** | Caller blocks for a reply | The answer is needed to proceed |
| **Publish-subscribe** | One event, many independent consumers | Several downstream systems care about one fact |
| **Webhook / callback** | Callee calls you back at a registered URL | The counterparty is the one who knows when something happened |
| **Polling** | You ask repeatedly | The counterparty offers no callback — the common case in older Indian enterprise systems |
| **Batch / file exchange** | Periodic drops | Volumes are large and latency is tolerated |
| **Saga / compensating transaction** | A sequence with explicit undo steps | A business process spans systems with no distributed transaction |
| **Outbox** | Write the event in the same transaction as the state change | You need "the event was sent" to be as reliable as "the record was saved" |

The **outbox** pattern deserves naming because it solves a problem people otherwise solve badly. Writing to a database and publishing to a queue are two operations; without an outbox they can disagree, and you get either a saved record nobody was told about, or an event about a record that was rolled back. Writing the event into an outbox table inside the same transaction, then relaying it, makes the two atomic.

[BRANCH: "Can you show me a real example of when asynchronous messaging was the wrong choice?"]
→ Alternative 2: Examples

### Contract-First, and Why It Is a Governance Choice

An integration contract is what each side promises. It must be explicit and versioned, for a reason that is more than tidiness: a contract is the artefact you can show an auditor, a partner, or a regulator to demonstrate what data crosses a boundary.

- Contract in a machine-readable spec, so clients are generatable and diffs are checkable over time.
- Explicit version, additive changes only — breaking a partner's integration is an incident with an external party.
- Schema validation at the boundary, both directions.
- Contract tests in CI, so a partner's change is detected before it reaches production.
- The contract names fields and their sensitivity — which is the basis for the locality question.

That last point is the bridge to everything Indian-specific in this chapter.

### The Indian Integration Surface

India's enterprise integration landscape has properties that are unusual internationally, and they are not trivia — they change which pattern is correct. Five surfaces matter for an F D E.

**GSTN — compliance as an integration.** The Goods and Services Tax Network is where tax filing happens, and for most Indian businesses it is the integration that cannot fail. An invoice that is not reported is a compliance event, not a data-quality event. Pattern consequences: batch and scheduled rather than interactive; reconciliation between internal records and portal state as a first-class concern; failure handling that escalates to a human because a missed filing has a statutory consequence. The integration's availability requirement is derived from a deadline, not from a user's patience.

**UPI — asynchronous by design, with a callback you must honour.** A payment is initiated, and the outcome arrives later — the payer's bank, the payee's bank and the switch are three parties, and the final state is not knowable at request time. You cannot model a payment as a synchronous function that returns success. You model it as an intent, a pending state, and a callback that resolves it. The callback must be idempotent — it will be retried — authenticated — it can be spoofed — and reconcilable — a callback that never arrives is a real and common state, not an edge case. This is the single most useful pattern transfer in the chapter: any integration with a multi-party settlement is a callback integration, not a request-response one, whatever the protocol on top looks like.

**ONDC — a protocol, not a platform.** The Open Network for Digital Commerce specifies how buyers and sellers find each other across independent networks rather than through one marketplace. Its significance is that the protocol is the product — participants implement a specification and interoperate without a central system holding the transaction. Contract-first is not optional here; the specification is the integration. And because there is no central platform, there is no central place to fix a mistake — error handling must be reciprocal.

**Account Aggregator — consent as an architectural primitive.** The Account Aggregator framework moves financial data between institutions on the basis of a machine-readable, revocable consent artefact. A user grants a purpose-bound, time-bound, recipient-bound consent; data flows under it; the consent can be withdrawn. Here is the chapter's central claim: consent is not a checkbox in a form, it is a structurally enforced parameter of every data request. The integration must carry the consent identifier, the request must be validated against its scope and validity, and withdrawal must be able to propagate to stop future flow. An architecture where consent is checked by application logic before a call is weaker than one where the data provider refuses to serve without a valid consent reference.

**DigiLocker, Aadhaar and eSign — identity documents as services.** Document-backed identity, issued once and verified by reference rather than by copy, is the pattern. The integration implication is a shift from storing documents to storing references and verification results, which reduces both the data you hold and the obligations attached to it. Every category of personal data you do not store is a category you cannot leak, cannot mis-retain, and do not have to locate when someone asks where it lives. Reference-instead-of-copy is a privacy control that also happens to be good architecture.

What these five share: asynchronous by default, specification-governed, multi-party, consent- or purpose-bound, and statutorily consequential. A pattern chosen without these properties in view will be correct software and an incorrect integration — which is precisely what happened in the hook.

### The Three-Layer Legal Stack

India's integration constraints come from three layers with three different legal characters, and conflating them misleads in both directions:

| Layer | Instrument | Legal character | Architectural consequence |
|---|---|---|---|
| Statute | D P D P Act §16 | Binding law | Routing and configuration for transfers; a negative list |
| Sector regulator | R B I payment data directive + Master Direction | Binding on regulated entities | India-only storage; classification at the boundary; outsourcing governance |
| Executive scheme | IndiaAI Mission | **Not binding** | Build-versus-buy economics; nothing to comply with |

The D P D P Act takes a negative-list approach: personal data may be transferred outside India except to countries the Central Government has notified as restricted. That is a routing property, not a storage prohibition — transfer destinations are configuration, not hardcoded endpoints, and the list is monitored because it can change after your architecture is fixed.

R B I's directive requires payment system data to be stored only in India — a positive localisation requirement, the strictest category in the stack. Data residency must be a property of the topology, not a promise in a policy. Classification must happen at the boundary, so a field is tagged before it is stored or forwarded. And third-party processors are in scope: an offshore analytics service processing payment data is a governance problem, not just a technical one.

The IndiaAI Mission is an executive scheme, not a statute. It creates no legal obligations on private entities. Treating it as a compliance obligation is a common error. Never present a dated operational figure as current — state the date or do not state the number. And distinguish scheme from statute in every risk assessment.

Read top to bottom, that table is the answer to the hook's procurement question, and it is why an integration designer in India needs a classification scheme as much as a protocol.

### The One That Matters

> **Ask of every integration boundary: what data crosses it, whose consent authorises it, and where does it come to rest?**

Three questions, and any integration that cannot answer all three is not ready to cross an organisational boundary in a regulated environment — regardless of how well it performs in testing.

### Closing — What to Think About Before Lesson 2

Three questions:

1. Name the four decisions every integration makes. Which one is almost never written down?
2. What are the four costs of asynchronous messaging, and why is eventual consistency a trade rather than a flaw?
3. Why is the fourth decision — ownership of failure — the one that causes the incidents?

Before Lesson 2 — Reliability and Contracts — think about this: you have chosen a pattern and mapped the jurisdiction. Next is what happens when the counterparty is unavailable, the contract changes without warning, and a retry across an organisational boundary creates an obligation rather than a duplicate row.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "What do you mean by a pattern versus a protocol? How is that different from just picking a technology?"
> **Purpose:** Explain the difference between an integration pattern and a protocol using a plumbing analogy.
> **Duration:** ~2 min

Think of it this way. A pattern is the shape of the plumbing — where the pipes go, which direction the water flows, whether it's a one-way pipe or a shared tank. A protocol is the material the pipes are made of — copper, PVC, steel.

You can replace the material without changing the shape. Copper pipes and PVC pipes can both carry water in the same direction at the same rate. But if you decide you need a tank in the middle — to decouple the supply from the demand — that's a change to the *shape*, not the material. You're no longer describing which pipe to buy; you're describing a different system.

Here's why that distinction matters in practice. Suppose you design a system with a queue between the producer and the consumer — an asynchronous shape. Five years later, your messaging vendor goes out of business. You don't tear down the architecture; you swap the material. The queue becomes a different product, or a database table, or a webhook. The shape — the pattern — is unchanged, because it was never about the vendor.

Now suppose instead you had designed the system around a specific protocol — say, REST over H T T P — and you think of that as "the architecture." When the protocol changes, you feel like you're changing the architecture, because you never separated the two ideas. That's the trap: treating today's syntax as if it were the durable decision.

So the rule is: decide the shape first, and let the protocol be a detail you can replace. A pattern outlives its vendor. A protocol does not.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me a real example of when asynchronous messaging was the wrong choice?"
> **Purpose:** Concrete examples of integration-pattern selection going right and wrong in production systems.
> **Duration:** ~2 min

Here are three examples of integration-pattern decisions, two failures and one success.

**Example 1: The payment that was not a function.** A fintech company modelled a UPI payment as a synchronous call: `pay()` returns success or failure. It worked in testing, because the test always returned success immediately. In production, the payer's bank sometimes authorised the payment but the response was lost, and the company's system recorded "failure" while the customer's bank recorded "success." The mismatch surfaced three days later in reconciliation, as a customer complaint about a double charge. The fix was to stop modelling the payment as a function that returns an answer. The payment is an intent, a pending state, and a callback that resolves it — exactly the pattern UPI's architecture is built around. The lesson: a multi-party settlement is never request-response, whatever the protocol on top looks like.

**Example 2: The outbox that was not atomic.** A retail company wrote an order to its database and published an event to a queue — two separate operations, no outbox. During a weekend outage, the write succeeded but the publish failed. When the system recovered, the order existed but no downstream system knew about it. A customer waited three weeks for a delivery that never shipped. The company's fix was the outbox pattern: write the event into an outbox table inside the same transaction as the order, then relay it after the transaction commits. Either both happen or neither does. The lesson: "the event was sent" must be as reliable as "the record was saved," and that requires one transaction, not two.

**Example 3: The consent that was a checkbox.** A lending platform needed to pull a customer's bank statements through the Account Aggregator framework. The first version checked the customer's consent in the application before calling the provider — a caller-side `if`. The platform's security review flagged it: if any other code path forgot that `if`, the provider would serve data with no valid consent. The fix moved enforcement to the provider, which refuses to serve unless a valid, unexpired, unrevoked, scoped consent reference is attached to the request. The lesson: consent is not a checkbox in a form, it is a structurally enforced parameter of the request — and the provider, not the caller, should enforce it.

The pattern in all three: the durable decision is the shape, not the syntax. A protocol you can swap; a pattern you have to reason about once and it holds.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What do you mean by a pattern versus a protocol? How is that different from just picking a technology?" | After Opening — before "The Pattern Is Not the Protocol" | Alt 1: Analogy |
| 2 | "Can you show me a real example of when asynchronous messaging was the wrong choice?" | After "The Patterns Worth Naming" — before "Contract-First" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
