---
title: WS-T2-S06 — NIST AI Risk Management Framework — Tutor Script
lesson_id: WS-T2-S06
tier: 2
sequence: 6
language: en
version: v1.0
status: draft
tutor_style: conversational
source_content: Supabase lessons table (module_id: 63279157-37c2-4475-8f90-56b3b439d7aa, sequence: 6)
source_vault: 03_Verticals/02_MindFleet-Academy/06_Delivery-Toolkit/Tier2/ws-t2-s06-lesson.md
estimated_audio_duration: 13 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
---

# Tutor Script — WS-T2-S06: NIST AI Risk Management Framework

> **What this script does:** Voice tutor teaching Tier 2 Session 6 — NIST AI RMF (GOVERN, MAP, MEASURE, MANAGE) with depth, cross-referencing to the Periodic Table and Governance Cycle.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points.

---

## MAIN SCRIPT

### Opening — The Framework That Connects Everything

You've learned the AI Risk Periodic Table (Session 4), the OWASP Top 10 (Session 5), and the Governance Cycle (Session 2). Now you encounter the framework that connects them to global standards: the NIST AI Risk Management Framework.

NIST AI RMF is the US standard — developed by the National Institute of Standards and Technology. It provides the strategic architecture that organisations use to govern AI risks. The Quintuple framework implements NIST AI RMF's principles through operational architecture.

The connection is not coincidental. The Governance Cycle's five stages map to NIST's four functions. The Periodic Table's risk categories align with NIST's risk classification. The OWASP vulnerabilities map to NIST's MEASURE function. Understanding NIST AI RMF is understanding how the Quintuple framework connects to the global governance landscape.

### The Four NIST Functions

NIST AI RMF operates through four core functions, each with subcategories:

**GOVERN (Govern) — Establishing Governance Foundations**
GOVERN establishes the organisation's risk management policies, processes, and governance structures for AI systems. It includes:

- **GOVERN-1: Roles and Responsibilities** — Assigning accountability for AI risk management across the organisation. Who owns the risk? Who has authority to mitigate it?
- **GOVERN-2: Policies and Procedures** — Establishing policies for AI development, deployment, and use. What is allowed? What is prohibited?
- **GOVERN-3: Risk Management Strategy** — Defining the overall approach to AI risk management. What framework? What severity thresholds? What escalation paths?
- **GOVERN-4: Culture and Training** — Building organisational culture and competence around AI risk. Are people trained to recognise risks?

In the Governance Cycle, GOVERN is the Plan stage's first activity — defining purpose, assigning accountability, and establishing governance prerequisites before any Draft can be created.

**MAP (Map) — Identifying and Classifying Risks**
MAP identifies and classifies AI risks based on context and context-dependent factors. It includes:

- **MAP-1: Context** — Defining the intended use, users, and impact of the AI system. What is this system supposed to do? For whom?
- **MAP-2: Risk Identification** — Identifying potential risks from AI system development and use. What could go wrong?
- **MAP-3: Risk Classification** — Classifying risks by severity and likelihood. How bad? How likely?

In the Governance Cycle, MAP is the Draft stage's risk classification component — cross-referencing the action to the AI Risk Periodic Table, identifying which risks this action implicates and at what severity.

**MEASURE (Measure) — Quantifying and Evaluating Risks**
MEASURE quantifies identified risks and evaluates their severity. It includes:

- **MEASURE-1: Measurement** — Quantifying risk factors, likelihood, and impact. What are the numbers?
- **MEASURE-2: Evaluation** — Evaluating the severity of identified risks. Is this risk acceptable?

In the Governance Cycle, MEASURE spans two stages: the Approve stage's threshold check (is this action within its class's governance bar?) and the Execute & Monitor stage's real-time monitoring (are parameters within bounds during execution?).

**MANAGE (Manage) — Mitigating and Monitoring Risks**
MANAGE implements risk treatments, monitors effectiveness, and maintains governance over time. It includes:

- **MANAGE-1: Risk Treatment** — Implementing mitigation measures for identified risks. What are we doing about it?
- **MANAGE-2: Monitoring** — Continuously monitoring AI system performance and risk factors. Is it working?
- **MANAGE-3: Revision** — Revising risk management measures based on monitoring results. What needs to change?

In the Governance Cycle, MANAGE is the full post-approval pipeline: execution with monitoring, retrospective audit, and the learning that feeds the next cycle.

### The GOVERN-MAP-MEASURE-MANAGE Loop

NIST AI RMF is not a linear sequence. It's a loop — GOVERN informs MAP, MAP informs MEASURE, MEASURE informs MANAGE, and MANAGE feeds back to GOVERN. The loop operates continuously, not once.

The Quintuple Governance Cycle implements this loop:

1. **GOVERN → Stage 1 (Draft) prerequisites:** Governance policies and accountability must exist before Drafts can be created.
2. **MAP → Stage 1 (Draft) risk classification:** The Draft must classify its risks using the Periodic Table.
3. **MEASURE → Stage 2 (Approve) + Stage 3 (Execute & Monitor):** Approval thresholds are checked, and real-time monitoring validates parameters.
4. **MANAGE → Stages 3, 4, 5 (Execute & Monitor, Audit, Learn):** Execution, audit, and learning complete the risk treatment pipeline.

[BRANCH: "Why does GOVERN come first? Can't you just start measuring risks?"]
→ Alternative 1: Analogy

### NIST AI RMF and the Periodic Table

The NIST AI RMF's risk classification aligns with the Periodic Table's severity levels:

| NIST Classification | Periodic Table Level | Description |
|---|---|---|
| High | S4-S5 | Significant to catastrophic harm potential |
| Medium | S3 | Moderate harm potential |
| Low | S1-S2 | Minor to negligible harm potential |

NIST's high-risk classification corresponds to S4 and S5 in the Periodic Table. NIST's medium-risk classification corresponds to S3. NIST's low-risk classification corresponds to S1 and S2.

The Tier 2 graduate's discipline: when a deployment is classified as "high-risk" under NIST, you know immediately that S4 and S5 risks from the Periodic Table are present and require governance mechanisms from the Governance Cycle.

### NIST AI RMF and OWASP

OWASP Top 10 for LLM Applications maps to NIST AI RMF's MEASURE and MANAGE functions:

**LLM01 (Prompt Injection) → MAP-2 (Risk Identification) + MEASURE-1 (Measurement)**
Prompt injection is identified as a risk during MAP and quantified during MEASURE.

**LLM02 (Sensitive Information Disclosure) → MAP-2 + MEASURE-1**
Sensitive information disclosure is identified and quantified.

**LLM06 (Excessive Agency) → GOVERN-1 (Roles and Responsibilities) + MANAGE-1 (Risk Treatment)**
Excessive agency is a governance failure — roles and authority boundaries were not properly defined. Risk treatment involves implementing TAP tiered authority.

**LLM10 (Unbounded Consumption) → MANAGE-2 (Monitoring)**
Unbounded consumption is addressed through continuous monitoring of resource consumption.

### NIST AI RMF 1.0 vs. 2.0

NIST has released version 1.0 of the AI RMF. A version 2.0 is in development. Key areas of focus for v2.0 include:

- Enhanced guidance on AI system lifecycle integration
- Expanded treatment of generative AI risks
- Improved metrics and measurement approaches
- Strengthened governance of supply chain risks

The Tier 2 graduate should be aware of both versions — v1.0 for current operational use and v2.0 for anticipatory governance.

[BRANCH: "How does NIST AI RMF relate to the EU AI Act? Are they competing frameworks?"]
→ Alternative 2: ELI5

### Enterprise Case Study — Banking Sector Alignment

A ₹480 crore NBFC implemented NIST AI RMF alignment for its AI credit scoring deployment. The implementation followed the four-function loop:

**GOVERN:** The board approved an AI governance policy. The CTO was assigned accountability for AI risk management. A risk committee was established with cross-functional representation. Staff received training on AI risk recognition.

**MAP:** The AI credit scoring system was mapped to the Periodic Table. G-1 (Biased Adjudication, S4) and H-3 (Human Oversight Ineffectiveness, S4) were identified as the primary risks.

**MEASURE:** The risks were quantified — demographic skew was measured at 8% above the acceptable threshold. Human oversight effectiveness was measured at 30% (only 30% of AI recommendations received genuine review).

**MANAGE:** Risk treatment was implemented — demographic bias testing was added to the model evaluation. Human review gates were established for all credit decisions above ₹5 lakh. Continuous monitoring was deployed to track both bias metrics and review effectiveness.

The implementation produced a 40% reduction in biased adjudication incidents within six months. The NIST alignment was not just a compliance exercise — it was the operational foundation for effective AI governance.

[BRANCH: "What if our organisation is not in the US? Does NIST AI RMF still apply?"]
→ Alternative 3: Examples

### Capstone Contribution — V1 NIST AI RMF Alignment Map

This session contributes to your V1 AI Risk Register initial draft capstone artefact. The V1 artefact requires your NIST AI RMF alignment map.

Today's Hour 3 work: create your NIST AI RMF alignment map for your chosen deployment context. For each of the four NIST functions, specify how your deployment addresses each subcategory. Then identify the three highest-priority gaps in your NIST alignment.

### Closing — What to Think About Before Session 7

Session 7 teaches the EU AI Act — the regulatory framework that creates legal obligations for AI deployments in the European Union.

Three questions for your comprehension:

1. Why does GOVERN need to happen before MAP?
2. How does the NIST AI RMF loop differ from the Quintuple Governance Cycle?
3. What is the relationship between NIST's high-risk classification and the Periodic Table's S4-S5 levels?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "Why does GOVERN come first? Can't you just start measuring risks?"
> **Purpose:** Explain why governance foundations must precede risk measurement.
> **Duration:** ~2 min

Think of it like building a house. You could start measuring rooms and planning furniture before you've built the foundation. But without the foundation, the measurements don't matter — the walls won't stand, the roof won't stay up, and the furniture will just slide across the floor.

GOVERN is the foundation. It establishes who's responsible, what the policies are, and how risk management works before you start measuring anything. Without GOVERN, your risk measurements are just numbers floating in space — they don't connect to accountability, to action, or to consequences.

Here's what happens if you skip GOVERN and jump straight to MAP: you identify a risk, but no one owns it. You measure a risk, but no one has authority to mitigate it. You manage a risk, but no one is accountable for whether the management worked.

GOVERN ensures that when you identify, measure, and manage risks, someone is responsible for each step. The roles are assigned. The policies are clear. The accountability chain is unbroken.

In the Quintuple Governance Cycle, this is why Stage 1 (Draft) requires governance policies to exist before the Draft can be created. You can't draft an action if the governance rules for that action haven't been defined. The governance foundation must precede the operational activity.

That's not just NIST's opinion. It's the structure of any effective governance system — whether it's corporate governance, government regulation, or AI risk management. Foundations first. Measurement second. Action third.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "How does NIST AI RMF relate to the EU AI Act? Are they competing frameworks?"
> **Purpose:** Explain the relationship between NIST and EU AI Act in plain language.
> **Duration:** ~2 min

Okay, think of it this way. NIST AI RMF is like a recipe book — it tells you how to cook safely. The EU AI Act is like a health inspection — it tells you what's legal to serve and what's not.

NIST AI RMF is a framework — a set of guidelines and best practices. It's voluntary. You can follow it or not. If you follow it, your AI system is well-governed. If you don't, you might still be legally compliant, but your system is probably risky.

The EU AI Act is a law — it's mandatory for anyone operating in the European Union. If your AI system falls under certain categories (like credit scoring, employment decisions, or critical infrastructure), you have legal obligations: risk management, data governance, transparency, human oversight, etc.

They're not competing — they work together. If you implement NIST AI RMF properly, you're well on your way to EU AI Act compliance. The NIST framework's four functions — GOVERN, MAP, MEASURE, MANAGE — map directly to the EU AI Act's requirements for high-risk AI systems.

Here's the practical implication: if you're deploying AI in the EU, the EU AI Act tells you what you must do. NIST AI RMF tells you how to do it well. The Tier 2 graduate uses NIST AI RMF as the operational implementation of EU AI Act requirements — not as a competing framework, but as the roadmap.

In the Quintuple framework, the Governance Cycle implements NIST AI RMF, and NIST AI RMF aligns with the EU AI Act. The chain is: EU AI Act (legal obligation) → NIST AI RMF (operational framework) → Quintuple Governance Cycle (implementation). Three layers, same goal: governed AI.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "What if our organisation is not in the US? Does NIST AI RMF still apply?"
> **Purpose:** Explain NIST AI RMF's global applicability.
> **Duration:** ~2 min

Yes, NIST AI RMF applies globally — not because it's legally binding outside the US, but because it's the most widely adopted AI risk management framework worldwide. Let me give you three concrete examples:

**Example 1 — Indian NBFC.** A ₹480 crore NBFC in Chennai implemented NIST AI RMF alignment for its AI credit scoring system. The NBFC is regulated by RBI, not NIST. But the NIST framework provided the operational structure for meeting RBI's IT guidelines. GOVERN established accountability, MAP identified risks, MEASURE quantified bias, and MANAGE implemented human review gates. The NIST framework wasn't legally required — it was the best available roadmap for meeting Indian regulatory obligations.

**Example 2 — European Bank.** A European bank deploying AI for customer service must comply with the EU AI Act. The bank used NIST AI RMF as the operational implementation framework. NIST's GOVERN function mapped to the EU AI Act's governance obligations. NIST's MAP function mapped to the EU AI Act's risk assessment requirements. NIST's MEASURE function mapped to the EU AI Act's transparency obligations. NIST's MANAGE function mapped to the EU AI Act's monitoring requirements. The bank was EU AI Act compliant because it implemented NIST AI RMF properly.

**Example 3 — Singapore AI Venture.** A Singapore-based AI startup building an education platform used NIST AI RMF as its internal governance framework. Singapore has its own AI governance framework, but NIST AI RMF provided the operational detail that Singapore's framework didn't specify. The startup's NIST alignment attracted investors who wanted to see proper risk management in place before scaling.

The pattern: NIST AI RMF is globally applicable not because of US legal authority, but because it's the most comprehensive and widely-adopted operational framework for AI risk management. Organisations in every jurisdiction use it — not to comply with US law, but to implement effective governance that aligns with their local regulatory obligations.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Why does GOVERN come first? Can't you just start measuring risks?" | After "GOVERN-MAP-MEASURE-MANAGE Loop" — before "NIST AI RMF and the Periodic Table" | Alt 1: Analogy |
| 2 | "How does NIST AI RMF relate to the EU AI Act? Are they competing frameworks?" | After "NIST AI RMF 1.0 vs. 2.0" — before "Enterprise Case Study" | Alt 2: ELI5 |
| 3 | "What if our organisation is not in the US? Does NIST AI RMF still apply?" | After "Enterprise Case Study" — before "Capstone Contribution" | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Initial draft | Arena Agent |
