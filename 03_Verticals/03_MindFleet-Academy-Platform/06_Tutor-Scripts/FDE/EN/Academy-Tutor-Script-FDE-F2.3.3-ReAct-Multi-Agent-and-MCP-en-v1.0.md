---
title: FDE-F2.3.3 — ReAct, Multi-Agent and MCP — Tutor Script
lesson_id: FDE-F2.3.3
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 9
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 5, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.3.3_ReAct-Multi-Agent-and-MCP.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — F D E-F2.3.3: ReAct, Multi-Agent and MCP

> **What this script does:** Voice tutor teaching F D E Strand F2, Unit 5, Lesson 3 — ReAct, Multi-Agent and MCP. Conversational one-on-one teaching style. Makes the material feel real through explanation, connection, and code.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle. Code examples are in English in all language versions.

---

## MAIN SCRIPT

### Opening — Adding an Agent Adds a Coordination Problem

A team solves a hard problem with one agent: it exceeds context limits on long tasks. The fix that follows the architecture instinctively is to split it — put a coordinator above sub-agents, each working on a part of the task.

The sub-agents work beautifully. Each one stays within its context budget, returns a focused result, and the coordinator assembles the answer. The system handles longer tasks, handles more of them, and does it faster.

Then a user asks something that requires a fact held by one sub-agent to be used by another. The coordinator passes the request between them, each sub-agent returns a summary of the fact rather than the fact itself, and the summary loses the detail that the original had. The answer is plausible and wrong, and nobody can find where it went wrong because it passed through three agents, each of whom summarised.

The team did not create an agent. They created a coordination problem, and the coordination problem created a correctness problem, and the correctness problem created a trust problem.

[BRANCH: "What is ReAct? How is it different from a normal agent loop?"]
→ Alternative 1: Analogy

### Layer C: The Platform's Position on Agents

The MindFleet Academy Platform addresses multi-agent patterns in its Canon. Layer C — the Agentic and Autonomy Canon — holds that model intelligence is managed in the model layer while the platform is stateful, deterministic, compliant, and observable. The academic ReAct pattern, Thought-Action-Observation loops, are incorporated as a technical exercise and governed by the architectural decision that the loop state is owned by the platform, not by the model.

This is a real decision, not a rhetorical one. If the loop state — the history of thoughts, actions, and observations — is owned by the model in the conversation, then you cannot deterministically replay it, audit it, or recover from it when the model produces a mismatched Thought/Action pair. If the loop state is owned by the platform, you can.

### ReAct: Thought, Action, Observation

The ReAct pattern interleaves reasoning traces with actions: Thought — what I am doing; Action — what I will call; Observation — what the tool returned.

> *(Audio walkthrough)*: In the ReAct loop: the agent reasons through a Thought, takes a Tool Action, observes the execution result, and produces the final answer.


The critical requirement is that the Thought and Action are paired — the action must correspond to the reasoning that preceded it. A Thought that says "I need to check refund eligibility" followed by an Action that issues a refund is a mismatch, and it is the failure mode that ReAct's structure exists to expose.

### The Thought-Action Mismatch Is a Real Failure

A Thought-Action mismatch is not a theoretical problem. It is the failure mode that occurs when the model's reasoning and its actions diverge.

The Thought says: "I should check whether the refund has already been issued." The Action says: "issue_refund(order_id, amount, idempotency_key)." The reasoning led to a check; the action performed an issuance. The mismatch is not caught by the loop — the loop just records the Thought, executes the Action, and stores the Observation. The mismatch is only caught if something checks whether the Action followed from the Thought.

In the MindFleet Academy Platform, this is the layer that separates an academic ReAct demonstration from a governed agent: the platform validates the pairing. A mismatch is not a malformed message — it is a violation of the loop's contract.

### Context Growth Is the Practical Limit

Every thought, action, and observation becomes part of the conversation history. The history grows on every step. A task that takes twenty steps has twenty thoughts, twenty actions, and twenty observations in the context window — and at some point, the history exceeds the model's context window.

This is not a theoretical concern. It is the practical limit on how complex a ReAct loop can be before it must be split into sub-agents, and it is why multi-agent architectures exist: to bound the context each agent holds.

### Multi-Agent: The Tradeoff

Splitting a task across sub-agents bounds each agent's context. But it introduces three new problems:

**Summarisation loss.** Information passed between agents is summarised, and summarisation loses detail. A fact held by one sub-agent, when passed to another, arrives as a summary — and the summary may not contain the detail the receiving agent needs.

**Coordination failure.** When a task requires coordination between agents, the coordinator must decide which agent to ask, what to ask, and how to interpret the response. If the coordinator asks the wrong agent, or interprets the response incorrectly, the answer is wrong — and tracing the error requires tracing the entire coordination history.

**Trust dilution.** When an answer passes through three agents, each of whom summarises, the user cannot verify any part of it. The answer is plausible but unverifiable, and the trust the user placed in the system is diluted across three layers of summarisation.

### MCP: The Emerging Standard for Tool Interfaces

Model Context Protocol is an emerging standard for connecting agents to tools and data sources. It provides a standardised interface for tool discovery, invocation, and result formatting.

The key value of MCP is not that it enables new capabilities. It is that it standardises how capabilities are described, discovered, and invoked — reducing the cost of adding a tool from a custom integration project to a configuration change.

But MCP does not change the requirements this chapter has established: a tool is still a capability grant, the schema still declares reversibility and idempotency, and a loop still needs bounded iterations and checkable stopping conditions. A standardised interface to an unbounded loop is still an unbounded loop.

[BRANCH: "Can you show me a real example of a multi-agent failure?"]
→ Alternative 2: Examples

### The One That Matters

> **Adding an agent does not add a capability. It adds a coordination problem, and the coordination problem creates a correctness problem, and the correctness problem creates a trust problem.**

Every agent you add is a new place for information to be lost, for coordination to fail, and for trust to be diluted. The question is not "can the architecture support more agents?" but "does the task require more agents, and if so, what new problems does that introduce?"

### Closing — What to Think About Before Strand F3

Three questions:

1. What's the difference between Thought and Action in ReAct? Why must they be paired?
2. Name the three problems that multi-agent architectures introduce. Which one is hardest to detect?
3. Why does context growth force multi-agent splitting? What's the tradeoff?

Before Strand F3 — Enterprise Integration and Architecture — think about this: Strand F2 has been about individual patterns. ReAct, embeddings, tools, loops. Strand F3 is about how these patterns fit together at enterprise scale — multiple models, multiple data sources, multiple tenants, and the architecture that holds them.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "What is ReAct? How is it different from a normal agent loop?"]
> **Purpose:** Explain ReAct using a detective investigation analogy.
> **Duration:** ~2 min

Think of it this way. Imagine you are a detective solving a case. You could just gather evidence and produce a conclusion. But a good detective thinks out loud — records what they are thinking, what they are about to do, and what they found.

That is ReAct. It has three parts:

**Thought:** "I think the suspect was at the scene. I need to check the security camera footage."

**Action:** "Request security camera footage for Building A, entrance B, time window 8:00-9:00 PM."

**Observation:** "The footage shows a person matching the suspect's description entering at 8:15 PM."

The key is that the Thought and Action must match. If your Thought is "I need to check the security camera footage" but your Action is "issue an arrest warrant," that is a mismatch — you jumped from gathering evidence to taking action without the evidence supporting it.

Now imagine you have a detective who does not think out loud. They just say "the suspect is guilty" and issue an arrest warrant. You cannot check whether their reasoning led to their action. You cannot see where they went wrong. ReAct exposes the reasoning, so you can check whether the action followed from the thought.

But here's the catch. Every Thought, Action, and Observation takes up space in the detective's notebook. After twenty steps, the notebook is full. You cannot remember everything. That is context growth — the practical limit on how complex a ReAct loop can be. And that is why multi-agent architectures exist: to split the case among multiple detectives, each with their own notebook.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Can you show me a real example of a multi-agent failure?"
> **Purpose:** Concrete examples of multi-agent failures in production.
> **Duration:** ~2 min

Here are three multi-agent failures from production systems.

**Example 1: The summarisation cascade.** A financial analysis platform deployed a multi-agent system: one agent retrieved financial reports, one agent analysed them, one agent summarised the analysis, and one agent wrote the final response. A user asked "What was Company Y's revenue growth in Q3 2025?" The retrieval agent found the relevant report. The analysis agent computed the growth rate — 12.3%. The summarisation agent summarised it as "approximately 12%." The response agent wrote "Company Y's revenue growth was 12% in Q3 2025." The user, seeing 12%, assumed it was precise. The actual figure was 12.3%, and the difference matters for investment decisions. The error was introduced in the summarisation step, amplified in the response step, and undetectable at any single point in the chain.

**Example 2: The coordination deadlock.** A DevOps platform deployed a multi-agent system for incident response: one agent monitored infrastructure, one agent wrote remediation scripts, one agent executed them. A critical incident occurred. The monitoring agent detected it and notified the remediation agent. The remediation agent wrote a script but needed the infrastructure agent to confirm the target environment. The infrastructure agent was busy monitoring, did not respond immediately. The remediation agent waited. The incident escalated. The root cause was not technical — it was a coordination failure: nobody specified who was responsible for the handoff, or what the expected response time was.

**Example 3: The trust dilution.** A customer support platform deployed a multi-agent system for complex queries. A user asked "Why was my refund rejected?" The query agent received the question and delegated to a billing agent. The billing agent checked the refund policy and returned "Refund rejected because the order was outside the 30-day window." The query agent passed this to the response agent. The response agent wrote: "Your refund was rejected due to a policy issue." The user, seeing "policy issue," could not verify whether the reason was the 30-day window, a fraud flag, or a system error. The specific, verifiable fact — "outside the 30-day window" — was lost in the response. The user could not trust the answer because it had been generalised beyond what any single agent could verify.

The pattern in all three: **each agent in the chain added a layer of interpretation, and each layer of interpretation lost or altered information.** The final answer was plausible but unverifiable, and the user could not trust it. Multi-agent architectures are not free — they trade coordination complexity for context bounds, and the tradeoff is only worthwhile when the task genuinely requires multiple context-bounded agents.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What is ReAct? How is it different from a normal agent loop?" | After Opening — before "Layer C: The Platform's Position on Agents" | Alt 1: Analogy |
| 2 | "Can you show me a real example of a multi-agent failure?" | After "MCP: The Emerging Standard for Tool Interfaces" — before "The One That Matters" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
