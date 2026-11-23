---
title: FDE-F2.3.2 — Tools, Loops and Control — Tutor Script
lesson_id: FDE-F2.3.2
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 8
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 5, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.3.2_Tools-Loops-and-Control.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F2.3.2: Tools, Loops and Control

> **What this script does:** Voice tutor teaching F D E Strand F2, Unit 5, Lesson 2 — Tools, Loops and Control. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — It Did What You Authorised

A support agent is given three tools: look up a customer, check refund eligibility, and issue a refund. It is instructed to "resolve the customer's issue."

A customer writes: "I still haven't got my refund from three weeks ago."

The agent looks up the customer. Checks eligibility — the refund is eligible. Issues it. Then, because the instruction was to resolve the issue and nothing said the issue was now resolved, it checks again. Still eligible — the eligibility check reads a status that has not yet updated downstream. It issues again.

Eleven calls. Eleven refunds. The tools worked exactly as specified. The loop had no stopping condition, the eligibility check was not idempotent with respect to the issuance, and nothing in the system was authorised to decide that the job was done.

[BRANCH: "What's the difference between a tool call and a message? Why does it matter?"]
→ Alternative 1: Analogy

### A Tool Call Is an Action, Not a Message

Everything up to now in Strand F2 produced text, and text can be checked, blocked, and corrected before it is shown. An action has already changed the world by the time you can review it. You cannot un-issue a refund. You cannot un-send an email. You cannot un-delete a record.

A tool definition is not documentation for the model. It is a capability grant, expressed in a schema. What you describe, the system can do; what you omit, it cannot.

> *(Audio walkthrough)*: With the tool decorator: the Python function is registered with typed parameters and a clean docstring so the model knows when and how to call it.


Three properties distinguish those two tools, and they need to be visible in the schema rather than buried in prose:

**Reversibility.** `lookup_customer` is reversible — it has no effect on the world. `issue_refund` is irreversible — once issued, it cannot be undone.

**Idempotency.** `lookup_customer` is naturally safe to repeat. `issue_refund` requires a caller-supplied idempotency key — repeating it without the key creates a second refund.

**Authority.** `lookup_customer` may be called by anyone. `issue_refund` may require approval — a human must sign off before the refund is issued.

If those properties are not declared, they are not enforced — and the model has no way to treat a read and a refund differently, because from its perspective they are both just functions it may call.

### Least Privilege Is a Schema Decision

The most effective control on an agent is not a guardrail prompt. It is not giving it the tool.

Every capability you grant increases the space of things that can go wrong, and the cost is paid in monitoring, approval design, and incident response. So the question is not "what might be useful" but "what is the smallest set of actions that makes this worth building."

One tool per action, with the action's authority attached. Not `update_order(status, refund, note)` — because that single tool lets the agent choose to refund, and you cannot grant "look things up" without also granting "issue refunds."

### Idempotency: The Discipline Returns

F1.2.2 established that retrying a POST without an idempotency key can create a duplicate. In an agent loop, retries are not exceptional — they are the normal mode of operation, because the loop's whole structure is attempt, observe, decide again.

So the idempotency requirement is stronger here: every irreversible tool requires a key, and the key is derived from the run's intent, not from the attempt. A key derived from the attempt — a fresh UUID per call — protects nothing. A key derived from intent — the run identifier plus the action's target and parameters — means the second attempt is recognised as the same intent and returns the original result.

### Bounded Loops and Stopping Conditions

The eleven-refund failure happened because the loop had no stopping condition beyond "task complete." The agent chose when to stop, and it chose wrong.

Every loop needs three things: a per-run budget (maximum iterations), a stopping condition that is checkable and not delegated to the model, and a way to detect that the loop is stuck (same action, same result, no progress).

The MindFleet Academy Platform's most instructive control decision is a capability it chose not to ship: the Tutor is read-only in v1, precisely because a surfaced response cannot be un-surfaced. That restraint is the subject of this chapter.

[BRANCH: "Can you show me a real example of an agent loop failure?"]
→ Alternative 2: Examples

### The One That Matters

> **A wrong answer can be corrected in the next sentence. A wrong action has already happened — and the loop that produced it will happily run again.**

The difference between text and action is the difference between a mistake you can fix and a mistake that has already changed the world. Everything in Strand F2 up to this point was about producing text — specifying it, structuring it, grounding it, measuring its retrieval. This chapter is about the moment text becomes action, and why that moment requires a different discipline.

### Closing — What to Think About Before Lesson 9

Three questions:

1. What's the difference between a read tool and a write tool? Why must they be treated differently in a schema?
2. Why is "least privilege" a schema decision rather than a prompt decision? What's the difference?
3. Why must an idempotency key be derived from intent rather than from the attempt? What does that prevent?

Before Lesson 9 — ReAct, Multi-Agent and MCP — think about this: the last lesson gave the agent one tool at a time. What happens when you give it multiple tools and let it choose? What happens when you give it multiple agents that talk to each other? That's the question the final lesson of Strand F2 answers.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "What's the difference between a tool call and a message? Why does it matter?"]
> **Purpose:** Explain the difference between text and action using a phone call analogy.
> **Duration:** ~2 min

Think of it this way. Imagine you are a customer service representative with a script.

When you read a script — "Hello, thank you for calling, how can I help you?" — that is text. You can read it wrong, stumble over your words, or forget a line. But none of that changes the world. The customer is still waiting, the problem is still unresolved, and you can start over.

When you take an action — "I am processing your refund now" — that is a tool call. You have already changed the world. The refund is being processed. You cannot un-process it. You cannot start over and "not process" it. The action has already happened.

Now imagine your manager gives you a script that says "Resolve the customer's issue." You read the script. You look at the tools available to you. You have a "process refund" button. You press it. The refund is processed. But the script also said "resolve the issue" — and nothing told you that pressing the button once was enough. So you press it again. And again. Eleven times.

The tools worked exactly as specified. The button did what it was supposed to do. The problem was not the button — it was that nothing told you when to stop. A message can be corrected: "Oh, I already processed that, let me not do it again." An action cannot: the refund is already processed eleven times.

That is the difference between text and action. Text can be checked, blocked, and corrected before it is shown. Action has already changed the world by the time you can review it.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me a real example of an agent loop failure?"
> **Purpose:** Concrete examples of agent loop failures in production.
> **Duration:** ~2 min

Here are three agent loop failures from production systems.

**Example 1: The email flood.** A sales platform deployed an agent that drafted and sent follow-up emails to potential customers. The agent was instructed to "follow up until the customer responds." The agent had no stopping condition beyond "customer responds." For customers who never responded, the agent sent follow-up emails every day — 30 emails in 30 days. The customers complained of spam, and the company's email reputation was damaged. The fix was a per-run budget (max 5 emails) and a stopping condition that was not delegated to the model ("stop after 5 attempts or after 14 days").

**Example 2: The data overwrite.** A data management platform deployed an agent that updated customer records. The agent had a tool called `update_record(field, value)`. The agent was instructed to "ensure the customer's address is current." The agent would update the address field, but because nothing told it the update was complete, it would update the address again — sometimes with slightly different formatting, creating duplicate entries in the change log. Over a month, the change log grew to 10,000 entries for 1,000 customers. The fix was splitting the tool into `lookup_address(customer_id)` and `update_address(customer_id, address)` — the first is read-only, the second is idempotent (it checks whether the address has changed before writing).

**Example 3: The self-modifying agent.** A DevOps platform deployed an agent that managed cloud infrastructure. The agent had tools for deploying, rolling back, and scaling. The agent was instructed to "ensure the application is running at the correct scale." The agent would scale up, check, scale up again because the check hadn't propagated, and so on — creating 200 instances when 10 were needed. The cost spike was $40,000 in one day before anyone noticed. The fix was a per-run budget (max 3 scaling actions), a stopping condition that checked actual instance count rather than expected count, and an approval gate for any action that would increase cost by more than 20%.

The pattern in all three: **the agent did exactly what it was authorised to do, but nothing told it when to stop, and the tools were not designed to be safe when repeated.** The fix is never "better prompts" — it is bounded loops, idempotent tools, least privilege, and stopping conditions that are checkable and not delegated to the model.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What's the difference between a tool call and a message? Why does it matter?" | After Opening — before "A Tool Call Is an Action, Not a Message" | Alt 1: Analogy |
| 2 | "Can you show me a real example of an agent loop failure?" | After "Bounded Loops and Stopping Conditions" — before "The One That Matters" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
