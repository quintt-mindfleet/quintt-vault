---
title: "FDE F2 Practice — Compare Agent Patterns and MCP Boundaries"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m02-u03-l03-react-multi-agent-and-mcp-v0.1]]"
  - "[[fde-f2-guidance-feature-project-activity-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
  - "[[fde-f2-lesson-practice-tutor-guidance-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/04_F2-Applied-AI/01_Lesson-Activities/Unit-03/fde-f2-u03-l03-agent-patterns-and-mcp-practice-v0.1.md"
tags: [academy, fde, f2, lesson-practice, locked]
---

# Compare Agent Patterns and MCP Boundaries

**Founder-approved and locked.** Earlier draft references record the prior review state. Content approval does not authorise learner release or operational use. Formative companion to [[fde-m02-u03-l03-react-multi-agent-and-mcp-v0.1]] after F2 teaching and tutor explanations. Use the same fictional scenario and project from F1; see [[fde-industry-scenario-review-index-v0.1]] and the [[fde-f2-guidance-feature-project-activity-v0.1|F2 project application]]. Reuse notes and checks rather than starting another project. This is not assessment, a score or a release gate; workload remains unvalidated.

**Safe working rule:** Use only the pack's fictional records and guidance. No actual personal, patient, employer or customer data, credentials, live tools or external calls. Any coding agent, provider, repository or execution requires separately approved access and safeguards. In their absence, write a labelled design and predictions, not claimed observations. Do not run unexplained commands or claim simulated model behaviour as actual model performance.

**Objective:** Compare simpler and multi-role mock designs and identify what a protocol does not authorise.

### Step 1 — Compare two designs
For the same fictional guidance task, sketch A: a single component with the read-only mock; B: a coordinator and two fictional roles for retrieval and drafting. Give both the same allowed sources, stop limits and human decision boundary. Describe an observable ReAct-style sequence of proposing an action, receiving an observation and deciding whether to stop; do not request hidden reasoning or treat a trace as proof of it.

### Step 2 — Define comparable tests
Use the same supported, unsupported, unavailable-tool and prohibited-action cases for both designs. Predict outcomes and record mock step counts if actually simulated. Extra roles can add latency and cost; treat any numbers as simulated unless measured, and agreement as no guarantee of independence or correctness.

### Step 3 — Identify a protocol boundary
Explain how a compatible MCP-style protocol may standardise discovery or invocation of exposed tools. For any hypothetical server ask who operates it, what data and operations it exposes, and how permissions, versions and failures are controlled. A protocol is not trust, access approval or permission to connect; do not connect to a server for this exercise.

### Step 4 — Recommend and document
Ask a coding agent to suggest deterministic simulations of both designs and challenge its proposed tool permissions. Compare actual mock results only where safely authorised and run, otherwise compare predicted designs. Recommend the simplest justified option, note trade-offs and the evidence still missing. Neither agentic complexity nor MCP is required in the F2 application.

**Self-check:** A multi-role design needs a reason and accountable human decision boundary. A shared test set supports comparison but a tiny mock does not prove production suitability.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted F2 lesson-practice companion for Founder review. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the F2 practice batch as authored; release and operational gates remain separate. |
