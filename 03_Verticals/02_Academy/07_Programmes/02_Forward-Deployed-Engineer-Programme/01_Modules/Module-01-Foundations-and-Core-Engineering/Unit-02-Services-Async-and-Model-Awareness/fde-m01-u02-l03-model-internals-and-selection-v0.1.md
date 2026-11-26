---
title: "FDE M1 U2 L3 — Model Internals and Selection"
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
  - "[[fde-legacy-removal-and-history-index-v0.1|F1.2.3_Model-Internals-and-Selection]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Modules/Module-01-Foundations-and-Core-Engineering/Unit-02-Services-Async-and-Model-Awareness/fde-m01-u02-l03-model-internals-and-selection-v0.1.md"
tags: [academy, fde, foundations, learner-lesson, locked]
---

# Model Internals and Selection

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


**Founder-approved and locked F1 content.** The Founder reviewed and approved F1. Earlier references to draft review describe the pre-approval stage; technical/source checks, practice authoring, tutor scripts, audio and learner-release gates remain separate.


**Founder-approved English master.** Adapted from [the existing lesson](https://github.com/quintt-mindfleet/quintt-vault/blob/436e513518d78701440f36d52e6a0a2b5344f632/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/Archive/Legacy-Reference/01_Canon/F1-Foundations-and-Core-Engineering/F1.2.3_Model-Internals-and-Selection.md); source remains in place. Ordered steps are working content identities, not a final database or frontend schema. Duration requires validation. Prepared audio, the coding environment, external agents and learner release are not authorised or assumed.

## Step 01 — The impressive model that was unsuitable | Opening

A fictional team chooses a model because a demonstration looks impressive. In its actual task, the model often returns the wrong format and processes data in an unsuitable location. “Most capable” was not enough to decide. What should the team have tested and confirmed first?

## Step 02 — What you will learn | Purpose

Explain at a basic level what an AI model is and is not, compare candidates against a defined task, and make a reasoned selection that considers quality, cost, speed, data handling and operational constraints. A model is one component in a wider application, not the product or a guarantee of correct answers.

## Step 03 — Model basics and limits | Concept

A model is a trained computational component that takes inputs and produces outputs according to its design. Different model types can classify, generate or transform information. A language model produces text or other supported outputs based on its input and model behaviour; a plausible response can still be wrong or incomplete. An application may add retrieval, rules, tools, a user interface and human oversight around it.

A **context window** is a limit on information the model can process in a particular interaction; a larger window is not proof that it uses all information correctly. Providers also have versions, interfaces, limits and terms that change. A coding agent may use a model, but the agent's actions and tools introduce additional risks beyond the model's text output.

## Step 04 — Compare against the actual task | Concept

Start with intended use and representative examples. Consider task quality, instruction-following and output format, response time, total cost including retries, data handling and processing location, access and security, version stability and ability to change providers. Confirm requirements and provider facts; do not infer location, rights or compliance from a product name. Provider selection or external processing needs separate approval.

A useful evaluation set contains inputs and expected outcomes representative of real use, including difficult and boundary cases. For structured responses, invalid JSON may be counted as invalid even if it contains a plausible answer; the agreed scoring rule must say how this affects quality. Compare results against the same task and document uncertainty. A small illustrative set is a learning exercise, not a universal minimum or a guarantee of future performance.

## Step 05 — Routing, costs and change | Worked example

A fictional service compares three simulated options: a fast smaller model, a more capable but slower and costlier model, and a cheaper unreliable model. Assume their outcomes and costs are **fictional test data**, not measured vendor results. One possible design sends straightforward requests to a smaller model and harder requests to another: this is **routing**. Measure whether the router itself misclassifies requests; a route is not automatically better than a single model.

Calculate cost per successful task, including any retries specified by the exercise. Record the decision, alternatives, evidence, data-handling assumptions and conditions that would cause reconsideration. Before a future model change, compare the candidate against task-relevant tests and approved thresholds; thresholds depend on the use and are not supplied as a universal score here. Version and monitor the configuration. A gateway can reduce coupling to a provider, but may itself become a dependency; it does not guarantee portability or security.

### What happens inside and around a model?

At a simplified level, a language model uses learned parameters—numbers adjusted during training—to produce output based on input. Text is represented as tokens, which are pieces of text rather than necessarily whole words. The way training, tokenisation and generation work varies by model; a model does not automatically consult a live source or know whether a statement is current. An application can retrieve documents and supply relevant context, but retrieval and source quality need their own checks.

**Latency** is the time taken to respond; average latency can hide slow responses, so a percentile such as p95 is one way to describe a slower portion of measured requests. Measure and explain the method rather than compare incompatible numbers. A model's output may vary across runs; evaluation should specify inputs, expected results and how variation is handled. A small seeded simulation can make the exercise repeatable, but does not make a real provider deterministic.

For a model swap, define the task and evaluation set first, compare both candidates consistently, examine failures and data-handling requirements, then seek the appropriate approval. Monitor the outcome after an authorised change and retain a rollback or escalation plan where relevant. Do not adopt an old internal platform threshold as a universal standard.

## Step 06 — Agent-assisted model comparison | Formative practice

Ask an agent to suggest a simulated comparison using a small set of fictional questions with known expected outputs. Ask it to report correct answers, invalid formats, response times and fictional costs, and to explain the limitations of the small sample. Predict the results before running, then check actual results in an authorised environment. If a simulation is random, use and record a seed for repeatability; simulated numbers are not real provider performance. No real model call, account, cost or data transfer is required or assumed.

## Step 07 — Continue or revisit | Understanding check

Why can a model be strong in a general demonstration but unsuitable for a particular task? What is lost if invalid structured output is treated as a correct answer? What else must be checked before processing sensitive data? Revisit or ask for a different explanation. F2 will develop applied AI and agentic systems further.

## Source and release notes

The original chapter and its cited technical sources are retained for attribution and review. Verify currency, rights, accessibility and technical accuracy before learner release. The practice below uses fictional data and is formative; the separately authored continuing project and GitHub workflow are not yet specified. A tutor script and audio must be authored and reviewed separately after written-lesson approval.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Adapted the existing technical lesson into explicit ordered steps for beginners and coding-agent-assisted learning; no implementation or learner release. |
| v0.1 | 2026-11-23 | Founder reviewed and approved F1; learner release and operational gates remain separate. |

| v0.1 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
