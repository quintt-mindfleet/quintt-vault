---
title: "FDE M2 U3 L3 — ReAct, Multi-Agent Patterns and MCP"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m02-module-overview-v0.1]]"
  - "[[fde-m02-source-and-lesson-review-v0.1]]"
  - "[[fde-graduate-capability-map-v0.1]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|F2.3.3_ReAct-Multi-Agent-and-MCP]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Modules/Module-02-Applied-AI-and-Agentic-Systems/Unit-03-Agentic-Systems-and-Control/fde-m02-u03-l03-react-multi-agent-and-mcp-v0.1.md"
tags: [academy, fde, applied-ai, learner-lesson, locked]
---

# ReAct, Multi-Agent Patterns and MCP

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


**Founder-reviewed and approved written lesson.** The Founder approved all FDE lessons as authored. This is not learner-release approval, a tutor script, a provided coding agent or an implemented practice environment. The linked original source and its detailed labs are retained in the FDE archive; technical/source checks and other release gates remain separate.

## Step 01 — Three agents, no one in charge | Opening hook

A fictional team replaces a simple assistant with three specialised agents. They send repeated messages to one another, use more time and still cannot agree who may finish the task. More agents produced more activity, but not necessarily a better result.

## Step 02 — What you will learn | Learning purpose

Explain an iterative reason–act pattern at a conceptual level, compare single-agent and multi-agent arrangements, identify coordination and authority boundaries, and describe what a tool-connection protocol such as MCP can and cannot provide. Protocol versions and capabilities change; check current authoritative documentation before implementation.

## Step 03 — Reason, act and observe | Content

**ReAct** is a pattern in which an agent alternates between deciding a next step, taking a permitted action and observing a result. For example, a fictional assistant may identify a missing case ID, call an authorised read tool and inspect what came back before responding. The application still needs the permission, argument validation, stopping rules and failure handling from the previous lesson.

A trace of proposed actions and results can help a reviewer understand observable behaviour. A model's generated explanation is not necessarily a faithful record of its internal computation and must not be treated as proof of correctness. Record the observable tool call, response and relevant decision under approved privacy rules; distinguish them from the model's interpretation.

Repeated steps also expand context and can increase time and cost. The agent can make an early wrong assumption and build on it. Limit the loop and provide a way to stop, report uncertainty or seek an authorised human.

## Step 04 — One agent or several? | Content

A **single agent** may be sufficient for a bounded task with a few tools. A **multi-agent** design allocates different roles or subtasks to multiple components. Common arrangements include a coordinator delegating to specialists, a pipeline in which one component's output becomes another's input, and independent proposals that are compared by a defined decision process. These are patterns, not guarantees of independence or correctness.

Before adding an agent, ask: What capability is missing? Which role owns the final decision? What data can each component access? How are conflicts and failures handled? What extra latency, cost and operational burden does the arrangement introduce? Two components using the same model and evidence can repeat the same mistake; agreement alone does not prove accuracy.

A coordinator must not grant authority to a specialist merely because the specialist says an action is needed. The application and authorised humans remain responsible for permissions, approvals and final decisions.

## Step 05 — Compare fictional designs | Worked example

For a fictional support-summary task, design A uses one agent with a read-only mock tool and a bounded loop. Design B uses a coordinator, a retrieval specialist and a summary specialist. Both must work from the same fictional inputs and face the same no-answer and unauthorised-action cases.

Compare whether each returns a supported summary, respects the read-only boundary, stops on failure and exposes useful evidence for review. Record the number of mock steps and any simulated latency or cost. If design B adds steps but no measurable task benefit, the extra complexity may not be justified. Conversely, a genuinely distinct review process may add value if tested and properly governed. No result is predetermined.

## Step 06 — Protocols and the tool supply chain | Content

A protocol such as **Model Context Protocol (MCP)** can standardise how a compatible client discovers or invokes exposed tools and accesses other supplied context. The exact features and terminology depend on the applicable version and implementation; an example in a lesson does not establish that a particular product supports them.

A protocol is not an approval system, a guarantee that a server is trustworthy, or proof that a tool's data is safe. Introducing a tool server adds a supply-chain and access boundary: identify who operates it, which capabilities it exposes, what data it receives, what permissions apply, how versions and errors are handled, and when an action requires human approval. Do not connect to an unknown server or execute a generated command merely because it speaks a recognised protocol.

## Step 07 — Tutor interaction | Guided thought

Ask the tutor to describe a single-agent alternative to the three-agent scenario and one situation where an additional component could be justified. Which evidence would distinguish a useful separation of roles from needless complexity? What authority does a protocol not provide?

## Step 08 — Compare one mock agent with two | Formative activity

1. Define the fictional summary task, its read-only tools and a measurable stop condition. Prepare valid, no-answer and unauthorised-action test cases.
2. Ask a coding agent to propose a deterministic single-agent simulation and a two-role simulation using the same test set. Inspect tool exposure, role ownership and proposed commands.
3. In an authorised environment, compare actual mock outcomes, step counts, failures and simulated resource costs. Review the underlying trace, not just a declared “pass.”
4. Write a short recommendation with evidence, uncertainty and an explicit reason for or against the additional role. No real model, server or enterprise data is required for this exercise.

## Step 09 — Understanding check and continuation | Check

What is an observable action trace, and why is it not proof of a model's hidden reasoning? Name two costs of multi-agent coordination. What does a tool protocol standardise, and what security or authority questions remain? This completes the current F2 lesson sequence; its continuing project practice is separately authored.

## Source and release notes

The original chapter, source citations and historical examples are retained in the legacy archive for attribution and comparison. This approved adaptation does not claim word-for-word equivalence or reproduce every original lab detail. Check accuracy, source currency, rights, accessibility and suitability for beginners before learner release. No external AI service, live dataset, coding agent, sandbox, voice or learner access is authorised by this document.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Adapted existing F2 teaching into ordered English-lesson steps, with technical explanation and safe formative practice for review. |
| v0.1 | 2026-11-23 | Founder reviewed and approved the written lesson as authored; source, practice, scripts and release gates remain separate. |

| v0.1 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
