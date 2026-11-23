---
title: WS-T2-S14 — Capstone Integration Architecture & Selection Pathways — Tutor Script
lesson_id: WS-T2-S14
tier: 2
sequence: 14
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: Supabase lessons table (module_id: 63279157-37c2-4475-8f90-56b3b439d7aa, sequence: 14)
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/06_Delivery-Toolkit/Tier2/ws-t2-s14-lesson.md
estimated_audio_duration: 14 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — WS-T2-S14: Capstone Integration Architecture & Selection Pathways

> **What this script does:** Voice tutor teaching Tier 2 Session 14 — how to integrate all Tier 2 learnings into a coherent capstone artefact, and how to select the right architecture for your deployment context.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points.

---

## MAIN SCRIPT

### Opening — From Sessions to Artefact

You've completed thirteen Tier 2 sessions — the Quintuple Persona Mesh, the Governance Cycle, the Protocol Stack, the Periodic Table, O W A S P, N I S T A I RMF, the E U A I Act, Indian A I Governance, Autonomous Enterprise, Data Governance, the D P D P Act, the R B I Master Direction, and the I R D A I Guidelines. Each session taught a framework, a case study, and a capstone contribution.

Now it's time to integrate. This session teaches how to compose all of these into a coherent capstone artefact — the V2 Governance Architecture Specification. You'll learn the integration architecture, the selection pathways, and how to choose the right combination of frameworks for your deployment context.

The capstone is not a test. It's a build — an operational artefact that demonstrates your ability to compose Governance-First A I architecture for a real deployment context.

### The Capstone Architecture — Five Layers

The V2 Governance Architecture Specification is structured in five layers:

**Layer 1 — Risk Classification (Periodic Table):** The complete 40-risk matrix for your deployment context. Each risk classified by category, severity, and likelihood. The three highest-priority risks identified.

**Layer 2 — Governance Cycle Implementation:** The five-stage Governance Cycle mapped to your deployment's A I lifecycle. Each stage with human oversight gate and operational indicator. One cross-stage hook and one Stage 5 mechanism specified.

**Layer 3 — Protocol Stack Composition:** The protocol stack for your deployment. The five protocol classes specified. Protocols selected from each class (QS-native, external, or custom). Validation mechanisms at each interaction point.

**Layer 4 — Persona Mesh Specification:** The 5 classes and 13 personas for your deployment. Authority bounds specified for each persona (autonomous, approval-required, outside bounds, escalation). Mesh interaction patterns defined.

**Layer 5 — Regulatory Compliance Map:** The regulatory landscape for your deployment context. N I S T A I RMF alignment, E U A I Act classification, D P D P Act compliance, sectoral regulator requirements. Three highest-priority gaps identified.

### The Integration Architecture

The five layers are not independent. They interact and depend on each other:

**Risk Classification feeds Governance Cycle:** The Periodic Table's risk classification determines the Governance Cycle's action class for each action. S4-S5 risks trigger Class 4-5 governance (human approval, multi-party). S1-S2 risks trigger Class 1-2 governance (autonomous, standard).

**Governance Cycle feeds Protocol Stack:** The Governance Cycle's stages determine which protocols are used. Stage 2 (Approve) uses AGORA negotiation. Stage 3 (Execute & Monitor) uses ACP execution with FCP synchronization. Stage 4 (Audit) uses A2A communication for audit trails.

**Protocol Stack feeds Persona Mesh:** The protocols define how personas interact. A2A enables persona-to-persona communication. TAP defines persona authority bounds. AGORA manages cross-persona negotiation.

**Persona Mesh feeds Regulatory Compliance:** The persona mesh's authority bounds satisfy regulatory requirements for human oversight. The mesh's audit trails satisfy transparency requirements. The mesh's data isolation satisfies data protection requirements.

**Regulatory Compliance feeds Risk Classification:** Regulatory requirements determine which risks are material. If the E U A I Act classifies your deployment as high-risk, your Periodic Table must classify S4-S5 risks as present.

The Tier 2 graduate's discipline: implement the five layers as an integrated system, not as five separate documents. The layers interact — a weakness in one layer creates vulnerabilities in others.

[BRANCH: "Which layer should I start with? Is there a specific order?"]
→ Alternative 1: Analogy

### Selection Pathways — Three Deployment Contexts

The capstone architecture adapts to the deployment context. Three common pathways:

**Pathway 1 — Financial Services A I (Credit Scoring, Fraud Detection):**
- Risk Classification: G-1, H-3, M-2 are the primary risks (S4-High)
- Governance Cycle: Full five-stage implementation with human-in-loop for Class 3-4 actions
- Protocol Stack: AGORA for negotiation, TAP for authority, ACP for execution
- Persona Mesh: Credit Scoring persona (Class 2), Fraud Detection persona (Class 2), Human Review persona (Class 4)
- Regulatory Compliance: R B I Master Direction, D P D P Act, N I S T A I RMF, E U A I Act (if applicable)

**Pathway 2 — Insurance A I (Claims Processing, Underwriting):**
- Risk Classification: G-1, E-2, M-6 are the primary risks (S4-S5)
- Governance Cycle: Full five-stage implementation with human-in-loop for claims above threshold
- Protocol Stack: AGORA for negotiation, TAP for authority, ACP for execution, A2A for cross-product coordination
- Persona Mesh: Claims Adjudication persona (Class 2), Fraud Detection persona (Class 2), Human Review persona (Class 4)
- Regulatory Compliance: I R D A I Guidelines, D P D P Act, N I S T A I RMF

**Pathway 3 — Education A I (Tutor System, Assessment):**
- Risk Classification: E-1, E-2, E-3 are the primary risks (S4-S5)
- Governance Cycle: Full five-stage implementation with tutor abstention protocol
- Protocol Stack: AGORA for negotiation, TAP for authority, ACP for execution, MCP for external context
- Persona Mesh: Tutor persona (Class 1, restricted), Assessment persona (Class 2), Student Support persona (Class 2)
- Regulatory Compliance: UGC guidelines, D P D P Act, N I S T A I RMF

[BRANCH: "What if my deployment context doesn't fit any of these pathways?"]
→ Alternative 2: ELI5

### Enterprise Case Study — NBFC Capstone Integration

A 480 crore rupees Indian NBFC deployed an A I credit scoring system. The capstone architecture for this deployment:

**Layer 1 — Risk Classification:**
- G-1 (Biased Adjudication, S4): Primary risk — demographic skew in credit decisions
- H-3 (Human Oversight Ineffectiveness, S4): Secondary risk — loan officers rubber-stamping A I recommendations
- M-2 (Training Data Poisoning, S4): Tertiary risk — third-party data vendor contamination

**Layer 2 — Governance Cycle:**
- Stage 1 (Draft): Credit decision draft with risk classification, rationale, expected outcome
- Stage 2 (Approve): Human review gate for all decisions above ₹5 lakh (TAP Class 3)
- Stage 3 (Execute & Monitor): Real-time monitoring of decision parameters, bias metrics
- Stage 4 (Audit): Quarterly audit of decision patterns, bias metrics, override rates
- Stage 5 (Learn): Pattern recognition, threshold calibration, persona memory update

**Layer 3 — Protocol Stack:**
- Negotiation: AGORA for cross-persona negotiation (Credit Scoring ↔ Finance)
- Authority: TAP tiered authority (Class 1 auto-approve below ₹5 lakh, Class 3 human approval above)
- Execution: ACP for autonomous credit decision execution
- Communication: A2A for persona-to-persona messages
- Validation: Input validation, output validation, identity verification at each interaction point

**Layer 4 — Persona Mesh:**
- Credit Scoring persona (Class 2): Drafts credit decisions, recommends approval/rejection
- Finance persona (Class 2): Reviews cost implications, approves budget allocations
- Fraud Detection persona (Class 2): Detects anomalous patterns, flags suspicious applications
- Human Review persona (Class 4): Approves/rejects decisions above ₹5 lakh, overrides A I recommendations

**Layer 5 — Regulatory Compliance:**
- R B I Master Direction on IT: IT governance, risk management, cybersecurity, business continuity
- R B I Digital Lending Guidelines: Transparency, human oversight, algorithmic accountability
- D P D P Act: Consent, purpose limitation, data minimisation, security safeguards
- N I S T A I RMF: GOVERN, MAP, MEASURE, MANAGE alignment
- E U A I Act: High-risk classification, six core obligations (for vendor compliance)

The result: a complete, integrated capstone artefact that satisfies all five layers simultaneously. The NBFC's capstone demonstrated that Governance-First A I architecture can be composed for a real deployment context.

[BRANCH: "How do I know if my capstone is complete? What's the minimum viable artefact?"]
→ Alternative 3: Examples

### The Minimum Viable Capstone

The minimum viable capstone artefact must address all five layers, but not with equal depth. The minimum depth for each layer:

**Layer 1 — Risk Classification:** Identify the top 5 risks from the Periodic Table for your context. Classify severity and likelihood. Specify governance mechanism for each.

**Layer 2 — Governance Cycle:** Map the five stages to your A I lifecycle. Specify one human oversight gate per stage. Identify one cross-stage hook.

**Layer 3 — Protocol Stack:** Identify which protocol classes your deployment requires. Select one protocol from each required class. Specify one validation mechanism.

**Layer 4 — Persona Mesh:** Identify the personas your deployment requires (minimum 3). Specify authority bounds for each. Define one mesh interaction pattern.

**Layer 5 — Regulatory Compliance:** Identify which regulations apply to your context (minimum 3). Specify how each regulation is satisfied. Identify one compliance gap.

The minimum viable capstone is not a shortcut — it's a foundation. You can always go deeper on each layer in subsequent iterations. The discipline: start with the minimum viable artefact, then iterate.

### Capstone Contribution — V2 Governance Architecture Specification

This session is the capstone integration session. Your V2 Governance Architecture Specification is the deliverable for this entire course.

Today's Hour 3 work: build your V2 Governance Architecture Specification. Start with the minimum viable capstone for all five layers. Then identify the three highest-priority areas for deeper analysis.

### Closing — What to Think About Before Session 15

Session 15 is the Capstone Defence Protocol — how to present and defend your capstone artefact.

Three questions for your comprehension:

1. Why does the capstone architecture use five layers rather than one comprehensive document?
2. How do the five layers interact — what happens when a weakness in one layer creates vulnerabilities in others?
3. Why is the minimum viable capstone a foundation rather than a shortcut?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "Which layer should I start with? Is there a specific order?"
> **Purpose:** Explain the recommended layer ordering.
> **Duration:** ~2 min

Think of it like building a house. You don't start with the roof. You start with the foundation. Then the walls. Then the plumbing and electrical. Then the interior. Then the roof.

The capstone layers work the same way:

**Start with Layer 1 (Risk Classification).** This is the foundation. You can't design governance without knowing what risks you're governing. The Periodic Table gives you the risk vocabulary — you need to speak it before you can build with it.

**Then Layer 2 (Governance Cycle).** Once you know your risks, you design the governance process. The Governance Cycle tells you how actions flow through the system — Draft, Approve, Execute & Monitor, Audit, Learn. The risk classification from Layer 1 determines the action classes and oversight gates.

**Then Layer 3 (Protocol Stack).** Once you have the governance process, you design the technical implementation. The Protocol Stack tells you how the system enforces the governance — which protocols are used at each stage, how validation works, how authority is checked.

**Then Layer 4 (Persona Mesh).** Once you have the technical implementation, you design the actors. The Persona Mesh tells you who the agents are, what authority they have, how they interact.

**Then Layer 5 (Regulatory Compliance).** Once you have all four layers, you verify compliance. The Regulatory Compliance Map tells you which regulations apply and how your architecture satisfies them.

The order matters because each layer depends on the previous one. You can't design protocols without knowing the governance stages. You can't design personas without knowing the protocols. You can't verify compliance without knowing the architecture.

The discipline: start with the foundation. Build up. Each layer supports the next.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "What if my deployment context doesn't fit any of these pathways?"]
> **Purpose:** Explain how to adapt the capstone to any context.
> **Duration:** ~2 min

Okay, so the three pathways are examples — not the only options. The framework adapts to any context. Here's how:

**Step 1 — Identify your context's characteristics.** What sector are you in? What A I capabilities are you deploying? What data are you processing? What regulations apply?

**Step 2 — Map your context to the frameworks.** Use the Periodic Table to identify which risks are relevant. Use the Governance Cycle to design the governance process. Use the Protocol Stack to design the technical implementation. Use the Persona Mesh to design the actors. Use the Regulatory Compliance Map to identify applicable regulations.

**Step 3 — Adapt, don't copy.** The three pathways are examples, not templates. If you're deploying A I in healthcare, your primary risks are different from financial services — but the framework is the same. If you're deploying A I in manufacturing, your personas are different — but the Protocol Stack is the same.

**Step 4 — Validate the fit.** Ask yourself: does this architecture address the specific risks of my context? Does it satisfy the applicable regulations? Does it implement the governance principles? If yes, the fit is good. If no, iterate.

The key insight: the Quintuple framework is modular. The Periodic Table, Governance Cycle, Protocol Stack, Persona Mesh, and Regulatory Compliance Map are independent components that compose into a coherent architecture. You can use all five, or adapt them to your context.

The Tier 2 graduate's discipline: don't force your context into a pathway. Adapt the framework to your context. The framework is the tool, not the constraint.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "How do I know if my capstone is complete? What's the minimum viable artefact?"]
> **Purpose:** Explain the minimum viable capstone criteria.
> **Duration:** ~2 min

A capstone is complete when it satisfies all five layers at minimum depth. Here's what "minimum depth" means for each layer, with a concrete example:

**Layer 1 — Risk Classification (Minimum):**
- Identify the top 5 risks from the Periodic Table for your context.
- Classify severity and likelihood.
- Specify governance mechanism for each.

*Example:* For an NBFC credit scoring deployment:
1. G-1 (Biased Adjudication, S4) — governance: human review gates, bias testing
2. H-3 (Human Oversight Ineffectiveness, S4) — governance: mandatory documented review
3. M-2 (Training Data Poisoning, S4) — governance: data pipeline forensics
4. I-1 (Authority Boundary Breach, S4) — governance: TAP tiered authority
5. E-2 (Cross-Tenant Data Leakage, S5) — governance: database-level tenant isolation

**Layer 2 — Governance Cycle (Minimum):**
- Map the five stages to your A I lifecycle.
- Specify one human oversight gate per stage.
- Identify one cross-stage hook.

*Example:* Stage 2 gate = human approval for credit decisions above ₹5 lakh. Cross-stage hook = Stage 4 audit findings feed into Stage 5 learning, which updates Stage 1 draft quality.

**Layer 3 — Protocol Stack (Minimum):**
- Identify which protocol classes your deployment requires.
- Select one protocol from each required class.
- Specify one validation mechanism.

*Example:* Classes required: Negotiation (AGORA), Authority (TAP), Execution (ACP). Validation: input validation at every A2A message — identity verification, message structure validation.

**Layer 4 — Persona Mesh (Minimum):**
- Identify the personas (minimum 3).
- Specify authority bounds for each.
- Define one mesh interaction pattern.

*Example:* Credit Scoring persona (Class 2, drafts decisions), Human Review persona (Class 4, approves/rejects above ₹5 lakh), Finance persona (Class 2, reviews budget implications). Interaction: Credit Scoring drafts → Finance reviews → Human Review approves (if above ₹5 lakh).

**Layer 5 — Regulatory Compliance (Minimum):**
- Identify which regulations apply (minimum 3).
- Specify how each regulation is satisfied.
- Identify one compliance gap.

*Example:* R B I Master Direction (satisfied via IT governance framework), D P D P Act (satisfied via consent management and data minimisation), N I S T A I RMF (satisfied via GOVERN-MAP-MEASURE-MANAGE alignment). Gap: E U A I Act conformity assessment not yet completed.

If your capstone addresses all five layers at this minimum depth, it's complete. You can always go deeper — but the minimum viable artefact is a solid foundation.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Which layer should I start with? Is there a specific order?" | After "Integration Architecture" — before "Selection Pathways" | Alt 1: Analogy |
| 2 | "What if my deployment context doesn't fit any of these pathways?" | After "Selection Pathways" — before "Enterprise Case Study" | Alt 2: ELI5 |
| 3 | "How do I know if my capstone is complete? What's the minimum viable artefact?" | After "Enterprise Case Study" — before "Minimum Viable Capstone" | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Initial draft | Arena Agent |
