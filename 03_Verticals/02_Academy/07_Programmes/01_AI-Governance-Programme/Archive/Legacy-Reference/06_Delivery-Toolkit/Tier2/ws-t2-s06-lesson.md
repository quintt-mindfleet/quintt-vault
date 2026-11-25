# NIST AI Risk Management Framework — Tier 2 Depth

> **Lesson:** WS-T2-S06 · Session 6 of 15 · Tier 2
> **Primary canon:** V2.2.1 — NIST AI Risk Management Framework (foundational) + T2.V2.2.1 — NIST AI RMF Tier 2 Expansion
> **Source canon:** `02_Canon-Layer-A/V2.2.1_NIST-AI-Risk-Management-Framework.md` + `04_Canon-Layer-C/Tier-2-Expansions/T2.V2.2.1_NIST-AI-Risk-Management-Framework_Tier-2.md`
> **Source session architecture:** `06_Delivery-Toolkit/Tier2/WS-T2-DT-00_Master-Programme-Architecture.md`
> **Duration:** 180 minutes (segments below)

**Tier 2 objective:** Students can translate the NIST AI RMF from principle to practice for a specific AI deployment — operationalising the four core functions (GOVERN, MAP, MEASURE, MANAGE), applying the seven trustworthiness characteristics with explicit tension resolution, producing a NIST-compliant MAP output using the AI Risk Periodic Table as the categorisation structure, and mapping every NIST AI RMF element to its Quintuple operational implementation — and can add the NIST AI RMF mapping to the V2 Governance Architecture Specification capstone artefact for their chosen deployment context.

**Coverage this lesson (compression boundary):** This single 180-minute platform session establishes the **full NIST AI RMF 1.0 architecture** from the V2.2.1 canon at Tier 2 depth in Hour 1 — all seven trustworthiness characteristics (T1 to T7), all four core functions (GOVERN, MAP, MEASURE, MANAGE) with their operational scope, the trustworthiness tensions, the continuous-not-sequential property, and the complete NIST-to-Quintuple integration map — no entry truncated. Hour 2 delivers ONE worked case study from T2.V2.2.1: Case Study 2.1 — AI Risk Mapping for a Complex Deployment (internal Session 2, MAP and MEASURE — the public sector bank credit assessment system) — the case whose MAP output is referenced by Case Study 2.2 ("The bank's MAP output identified 47 risks for the credit assessment system") and Case Study 3.1 ("The bank's MEASURE function has produced a quantified risk register with 47 risks"), making it the chapter's recurring deployment, and the case that teaches the Tier 2 skill of producing a MAP output that survives MEASURE — the architecture of a NIST-compliant risk catalogue. Internal Sessions 1 (GOVERN — Cases 1.1, 1.2, 1.3), 2 (Cases 2.2, 2.3) and 3 (MANAGE — Cases 3.1, 3.2, 3.3) are excluded from this session, deferred to direct canon reference (T2.V2.2.1) and later Tier 2 sessions — their existence is referenced here so students see the programme arc, but their content is not delivered. The full capstone artefact specification is not included (a scaffolding pointer is provided per the session's V2 contribution); the capstone marking scheme and Tier 2 assessment bank are Closed IP / internal-exclude (relocated to the paired delivery guide) and are not part of this platform lesson.

## Lesson time plan

| Block | Content | Minutes |
|---|---|---|
| Opening hook | The vocabulary every enterprise uses — why NIST matters | 10 |
| Hour 1 — Block 1 | NIST AI RMF — the most influential global AI governance reference | 15 |
| Hour 1 — Block 2 | The seven trustworthiness characteristics — T1 to T7 | 15 |
| Hour 1 — Block 3 | The four core functions and the Quintuple integration map | 10 |
| Hour 2 — Case Study 2.1 | AI Risk Mapping for a Complex Deployment | 60 |
| Break | | 10 |
| Hour 3 — Capstone progression | V2 — NIST AI RMF mapping added | 50 |
| Session close | | 10 |
| **Total** | | **180** |

---

## Opening hook — The vocabulary every enterprise uses — why NIST matters

Your first client meeting as an AI governance practitioner will reference NIST vocabulary. The auditor asks whether the system is "valid and reliable", "safe", "fair". The board asks whether the organisation "governs, maps, measures and manages" AI risk. Where Session 5 gave you the adversarial vocabulary — the OWASP Top 10 for LLM Applications — this session gives you the trustworthiness vocabulary the global AI governance discussion converged on between 2023 and 2026.

This is the sixth session of the 15-session Tier 2 platform, and the second of three consecutive Layer A reference sessions (S05 OWASP, S06 NIST, S07 EU AI Act). It advances the V2 Governance Architecture Specification you have been building since Session 1: the NIST AI RMF mapping you produce in Hour 3 today is the reference-framework layer of that specification.

## Hour 1 — Block 1: NIST AI RMF — the most influential global AI governance reference

### What NIST AI RMF is

The NIST AI Risk Management Framework (AI RMF) is voluntary guidance developed by the U.S. National Institute of Standards and Technology, released in January 2023 (version 1.0) following Congressional direction in the National AI Initiative Act of 2020. It provides organisations with a structured approach to managing risks associated with AI systems throughout their lifecycle.

It is not a regulation. It is not a certification framework. It is a **voluntary reference architecture** that organisations adopt to demonstrate disciplined AI risk management.

### Why it became the global reference

Three factors made NIST AI RMF the most influential global AI governance reference between 2023-2026:

1. **Released early in the operationalisation window.** Published January 2023, just months after ChatGPT's November 2022 launch made generative AI an enterprise priority. Organisations needed a framework; NIST had one ready.

2. **Voluntary and adaptable.** Unlike the EU AI Act (regulation) or sector-specific compliance frameworks (e.g., FDA SaMD), NIST AI RMF is structurally adaptable across industries, geographies, and AI system types. Organisations could adopt it without regulatory mandate.

3. **Anchored in trustworthiness.** The framework's seven trustworthiness characteristics (covered below) provided shared vocabulary that the global AI governance discussion converged on. By 2025, most enterprise AI governance documentation referenced NIST trustworthiness characteristics directly or indirectly.

### Why every MindFleet student must understand it

Three reasons NIST AI RMF is the first Layer A reference chapter every student encounters:

| Reason | Implication for student |
|---|---|
| **Industry vocabulary alignment** | Students will encounter NIST trustworthiness vocabulary in every enterprise AI governance discussion |
| **Regulatory bridge** | Many emerging AI regulations (US, India, others) reference NIST AI RMF concepts; understanding the framework prepares students for regulatory contexts |
| **Integration with Quintuple canon** | Quintuple's operational architecture is designed to be NIST-compatible; students learn how Quintuple's frameworks operationalise NIST's reference patterns |

### Layer A discipline — what this chapter does and does not do

This chapter is Layer A (Global Reference) per [[02_Hybrid-IP-Doctrine]]. The discipline:

| What this chapter does | What this chapter does NOT do |
|---|---|
| Teach the NIST AI RMF accurately with full attribution | Claim Quintuple authorship of NIST concepts |
| Provide structured learning material organised for Tier 1 pedagogy | Modify NIST's substance or reframe its conceptual model |
| Integrate NIST concepts with Quintuple operational canon | Substitute Quintuple frameworks for NIST learning |
| Provide assessment material aligned to learning outcomes | Position this material as superseding NIST authority |

This is the canonical pattern for all Layer A chapters — teach faithfully with attribution; integrate with Quintuple canon; respect the source's authority.

### What Tier 1 established

V2.2.1 established the NIST AI Risk Management Framework (AI RMF 1.0) — its four core functions (GOVERN, MAP, MEASURE, MANAGE), the six characteristics of trustworthy AI (Valid and Reliable, Safe, Secure and Resilient, Explainable and Interpretable, Privacy-Enhanced, Fair with Harmful Bias Managed), and the voluntary, non-prescriptive nature of the framework. Students who completed Tier 1 understand the AI RMF's architecture and can describe what each function and characteristic requires.

Note the canon counting convention: the T2 expansion's "What Tier 1 established" overview lists six characteristics, omitting T4 Accountable and Transparent. The foundational chapter — and NIST AI RMF 1.0 itself — teaches **seven** trustworthiness characteristics. The seven-characteristic set is canonical for this programme; Hour 1 teaches all seven, and the integration map below carries all seven rows.

### What Tier 2 adds

The NIST AI RMF is deliberately non-prescriptive. It tells organisations what to do (govern, map, measure, manage AI risk) without specifying exactly how. This design choice makes the framework broadly applicable — and operationally demanding. The gap between "we should GOVERN our AI risk" and "this is how our governance architecture works in practice" is the Tier 2 territory.

This chapter teaches the operational translation of NIST AI RMF from principle to practice: building the GOVERN function's organisational accountability structures, executing MAP and MEASURE against real deployment conditions, and operationalising MANAGE as a continuous risk treatment process — not a one-time compliance exercise.

The NIST AI RMF is also the international framework most directly integrated with the Quintuple Governance Cycle. Students completing this chapter will understand that the Governance Cycle is MindFleet's operational implementation of the NIST AI RMF's structural logic — and will be able to explain this connection to enterprise clients and investors.

### Tier 2 chapter structure

- **Session 1 (3 hours):** GOVERN Function Operationalisation — Building Accountability Architecture
- **Session 2 (3 hours):** MAP and MEASURE — Risk Identification and Assessment at Deployment Scale
- **Session 3 (3 hours):** MANAGE — Risk Treatment as a Continuous Operating Discipline
- **Capstone:** NIST AI RMF Implementation Programme

## Hour 1 — Block 2: The seven trustworthiness characteristics — T1 to T7

NIST identifies seven characteristics that, taken together, define trustworthy AI systems. These are not independent — they have tensions and trade-offs that operational governance must navigate.

### T1 — Valid and Reliable

**NIST definition:** AI systems should perform as intended and be reproducible.

**Operational meaning:** The system produces outputs that match its specified function within defined performance bounds, and produces consistent outputs across repeated executions with equivalent inputs.

**How it surfaces in deployment:** Performance benchmarks, accuracy metrics, reproducibility tests, model versioning.

**Integration with Quintuple canon:** [[V1.1.1_AI-Risk-Periodic-Table]] R-C4-S1 (Output Inconsistency) and R-C4-S4 (Catastrophic Misclassification) are direct manifestations of Valid and Reliable failures. [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 3 (Quality & Validation) provides the data foundation for validity.

### T2 — Safe

**NIST definition:** AI systems should not endanger human life, health, property, or the environment under defined conditions of use.

**Operational meaning:** Operational boundaries are defined; behaviour within boundaries is bounded; behaviour at boundaries triggers fallback to safe states.

**How it surfaces in deployment:** Safety envelopes, fail-safe defaults, human-in-the-loop for safety-critical decisions, monitoring for boundary conditions.

**Integration with Quintuple canon:** [[V1.1.1_AI-Risk-Periodic-Table]] Severity Level S5 (Catastrophic) is anchored in safety failures. [[G2_Quintuple-Governance-Cycle]] Stage 2 Class 5 (catastrophic-risk, irreversible) approval gating implements operational safety.

### T3 — Secure and Resilient

**NIST definition:** AI systems should withstand adversarial use and resist attacks.

**Operational meaning:** The system protects against unauthorised access, manipulation, exfiltration, and adversarial inputs; recovers from incidents to defined operational state.

**How it surfaces in deployment:** Adversarial robustness testing, penetration testing, incident response capability, recovery procedures.

**Integration with Quintuple canon:** [[V1.1.1_AI-Risk-Periodic-Table]] Category C5 (Technology Risk) and C6-S4 (Prompt Injection / Social Engineering) directly address secure and resilient concerns. [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 4 (Security & Privacy) is the data foundation.

### T4 — Accountable and Transparent

**NIST definition:** AI systems should be subject to human oversight and provide information about their operation.

**Operational meaning:** Clear assignment of accountability for AI system outcomes; mechanisms for human oversight; documentation of system operation accessible to relevant stakeholders.

**How it surfaces in deployment:** Audit trails, accountability matrices, transparency reports, oversight committees.

**Integration with Quintuple canon:** [[V1.1.1_AI-Risk-Periodic-Table]] Category C2 (Governance Risk) — especially R-C2-S3 (Accountability Diffusion) — addresses accountable and transparent failures. [[G2_Quintuple-Governance-Cycle]] Stage 4 (Audit) operationalises transparency. [[G1_Quintuple-Persona-Mesh-Architecture]] persona ownership mapping provides accountability structure.

### T5 — Explainable and Interpretable

**NIST definition:** AI systems should provide information about how they arrive at decisions and outputs, appropriate to the context and audience.

**Operational meaning:** Decisions can be explained in terms understandable to the relevant audience (technical for engineers, semantic for business users, plain for regulated subjects of decisions).

**How it surfaces in deployment:** Explanation interfaces, feature importance, decision rationale records, audience-appropriate communication.

**Integration with Quintuple canon:** [[V1.1.1_AI-Risk-Periodic-Table]] R-C2-S2 (Audit Gap) when explanations are insufficient; R-C4-S3 (Demographic Bias) when explanations reveal bias patterns. [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 6 (Metadata Management) provides semantic context for explanation.

### T6 — Privacy-Enhanced

**NIST definition:** AI systems should respect and protect privacy norms in the contexts they operate.

**Operational meaning:** Privacy-by-design throughout the AI lifecycle; minimisation of personal data; privacy-preserving techniques where applicable; respect for data subject rights.

**How it surfaces in deployment:** Privacy impact assessments, data minimisation, differential privacy, consent management, data subject rights workflows.

**Integration with Quintuple canon:** [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 4 (Security & Privacy) and Pillar 7 (Lifecycle & Retention) directly implement privacy-enhanced. DPDPA compliance (Layer B Indian regulatory canon) is the regulatory anchor.

### T7 — Fair with Harmful Bias Managed

**NIST definition:** AI systems should treat individuals and groups equitably and address harmful bias.

**Operational meaning:** Bias is measured, reported, and managed; differential outcomes across demographic groups are detected and remediated; fairness criteria are explicitly chosen and defended.

**How it surfaces in deployment:** Bias audits, fairness metrics, disparate impact analysis, bias mitigation techniques.

**Integration with Quintuple canon:** [[V1.1.1_AI-Risk-Periodic-Table]] R-C4-S3 (Demographic Bias) is the canonical fairness failure mode. ethicspod (CAIO) per [[G1_Quintuple-Persona-Mesh-Architecture]] is the primary persona owner.

### The trustworthiness tensions

NIST explicitly notes that these characteristics have tensions:

| Tension | Example |
|---|---|
| Privacy vs Transparency | Full transparency may require revealing personal data |
| Accuracy vs Fairness | Optimising overall accuracy may produce disparate impact across groups |
| Explainability vs Performance | Inherently interpretable models may sacrifice performance |
| Security vs Accessibility | Strong security can reduce system accessibility for legitimate users |
| Safety vs Capability | Hard safety constraints may limit AI capability |

**Operational implication:** Trustworthiness is not a checklist where every characteristic is maximised. It is a balanced configuration where characteristics are prioritised based on deployment context, with trade-offs explicitly chosen and justified. This is the operational discipline NIST AI RMF teaches.

## Hour 1 — Block 3: The four core functions and the Quintuple integration map

The four core functions are the operational activities organisations perform to manage AI risks. They are described as continuous and iterative — not a sequential one-time process.

### F1 — GOVERN

**NIST definition:** Cultivate a culture of risk management; map risk and benefits; integrate risk management throughout the organisation.

**What organisations do under GOVERN:**
- Policy and procedures establishment
- Roles and responsibilities assignment
- Workforce training and capability building
- Third-party and supply chain risk management
- Documentation standards
- Continuous improvement

**Integration with Quintuple canon:** GOVERN is fundamentally distributed across all of [[G1_Quintuple-Persona-Mesh-Architecture]]:
- masterpod (CEO) — organisational risk culture
- ethicspod (CAIO) — AI-specific policy
- chropod (CHRO) — workforce training
- legalpod (CLO) — third-party and regulatory governance
- pmopod (PMO) — continuous improvement coordination

In a Quintuple-aligned deployment, NIST GOVERN is operationalised through the persona mesh ownership structure rather than as a separate organisational function.

### F2 — MAP

**NIST definition:** Establish context and identify risks of AI systems.

**What organisations do under MAP:**
- Inventory AI systems and their contexts
- Identify intended purposes and reasonably foreseeable uses
- Establish risk tolerance criteria
- Document AI system capabilities and limitations
- Identify potential negative impacts on individuals and society
- Engage stakeholders affected by the AI system

**Integration with Quintuple canon:** MAP corresponds directly to [[G2_Quintuple-Governance-Cycle]] Stage 1 (Draft) — establishing the action's context including risk implications classified via [[V1.1.1_AI-Risk-Periodic-Table]]. The Risk Periodic Table is what Quintuple uses for the "identify risks" component of MAP.

### F3 — MEASURE

**NIST definition:** Analyse, assess, benchmark, and monitor AI risks and related impacts.

**What organisations do under MEASURE:**
- Quantitative and qualitative risk assessment
- Trustworthiness characteristic measurement (per the seven characteristics)
- Performance benchmarking
- Bias and fairness auditing
- Adversarial robustness testing
- Continuous monitoring during operation

**Integration with Quintuple canon:** MEASURE is operationalised through [[G2_Quintuple-Governance-Cycle]] Stage 3 (Execute & Monitor). Monitoring metrics map to trustworthiness characteristics; failures trigger Stage 4 (Audit) and Stage 5 (Learn). [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 3 (Quality & Validation) provides the data foundation for measurement.

### F4 — MANAGE

**NIST definition:** Prioritise risks and act upon them based on projected impact.

**What organisations do under MANAGE:**
- Risk treatment selection (accept, transfer, mitigate, avoid)
- Resource allocation for risk management
- Incident response and recovery
- Stakeholder communication during incidents
- Continuous improvement based on lessons learned
- Decommissioning AI systems when risks become unacceptable

**Integration with Quintuple canon:** MANAGE operationalises through multiple Quintuple frameworks: persona mesh ownership of mitigation actions ([[G1_Quintuple-Persona-Mesh-Architecture]]); protocol stack enforcement of risk-bounded actions ([[G3_Quintuple-Protocol-Stack]]); Governance Cycle Stage 5 (Learn) closing the loop on lessons learned.

### Continuous vs sequential

A crucial property: NIST does not specify these as Govern → Map → Measure → Manage sequentially. They operate continuously and concurrently. In a mature deployment:
- GOVERN sets the substrate (always operating)
- MAP runs continuously as new systems are deployed or contexts change
- MEASURE runs continuously during operation
- MANAGE runs continuously responding to MEASURE outputs

This is structurally similar to how [[G2_Quintuple-Governance-Cycle]] operates as a Möbius loop rather than a linear sequence.

### The NIST-to-Quintuple integration map

**Comprehensive integration table:**

| NIST AI RMF Element | Quintuple Operational Implementation |
|---|---|
| GOVERN function | Distributed across [[G1_Quintuple-Persona-Mesh-Architecture]] persona ownership |
| MAP function | [[G2_Quintuple-Governance-Cycle]] Stage 1 (Draft) + [[V1.1.1_AI-Risk-Periodic-Table]] for risk identification |
| MEASURE function | [[G2_Quintuple-Governance-Cycle]] Stage 3 (Execute & Monitor) + [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 3 (Quality) |
| MANAGE function | [[G2_Quintuple-Governance-Cycle]] Stages 4-5 (Audit + Learn) + [[G3_Quintuple-Protocol-Stack]] enforcement |
| T1 Valid and Reliable | [[V1.1.1_AI-Risk-Periodic-Table]] R-C4 risks + [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 3 |
| T2 Safe | [[V1.1.1_AI-Risk-Periodic-Table]] S5 severity + [[G2_Quintuple-Governance-Cycle]] Class 5 approval gating |
| T3 Secure and Resilient | [[V1.1.1_AI-Risk-Periodic-Table]] Category C5 + [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 4 |
| T4 Accountable and Transparent | [[V1.1.1_AI-Risk-Periodic-Table]] Category C2 + [[G2_Quintuple-Governance-Cycle]] Stage 4 + [[G1_Quintuple-Persona-Mesh-Architecture]] persona ownership |
| T5 Explainable and Interpretable | [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 6 (Metadata) |
| T6 Privacy-Enhanced | [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 4 + Pillar 7 + DPDPA (Layer B) |
| T7 Fair with Harmful Bias Managed | [[V1.1.1_AI-Risk-Periodic-Table]] R-C4-S3 + ethicspod (per [[G1_Quintuple-Persona-Mesh-Architecture]]) |

This integration table is what makes Quintuple canon **NIST-compatible**. An organisation operating under Quintuple's frameworks can demonstrate NIST AI RMF alignment because every NIST element has a defined operational implementation in Quintuple's canon.

### Pre-prepared Q&A pauses

| Pause | Question to pose to class |
|---|---|
| **Pause 1 (15 min)** | "NIST identifies a tension between Privacy (T6) and Transparency (T4). Give an example where these conflict in a real deployment, and explain how operational governance would resolve it." |
| **Pause 2 (30 min)** | "NIST core functions are described as 'continuous and concurrent, not sequential.' Why is this important architecturally? What goes wrong if an organisation treats them as a sequential process?" |
| **Pause 3 (40 min)** | "Quintuple's frameworks were designed to be NIST-compatible. Look at the integration map (Section 5). Which Quintuple framework is most central to NIST compatibility, and why?" |

### Tier 2 learning outcomes

| # | Learning outcome | Assessment |
|---|---|---|
| LO-T2-1 | **Apply** NIST GOVERN/MAP/MEASURE/MANAGE functions to a specific AI deployment scenario | Scenario analysis |
| LO-T2-2 | **Produce** a NIST AI RMF compliance demonstration using Quintuple operational artefacts | Capstone artefact contribution |
| LO-T2-3 | **Resolve** trustworthiness trade-offs with documented rationale | Case essay |
| LO-T2-4 | **Distinguish** NIST AI RMF 1.0 from the Generative AI Profile extensions | Comparative analysis |
| LO-T2-5 | **Articulate** the business value of NIST-compatible operational architecture | Short-answer — strategic reasoning |

## Hour 2 — Case Study 2.1: AI Risk Mapping for a Complex Deployment

> **Source:** T2.V2.2.1 — Session 2, Case Study 2.1 (compression boundary — this is the session's single worked case study; the internal 40-minute Exercise 2.1 is rescaled to this 60-minute hour: 40 → 45 across two work steps, plus a 10-minute governance-integration debrief and a 5-minute reflection).

**Core tension:** MAP identifies risks; MEASURE quantifies them. Both functions must operate at deployment scale — not as theoretical exercises but as operational processes running against real systems, real data, and real performance metrics. The challenge is that AI risks are often probabilistic, context-dependent, and partially observable. MAP and MEASURE must produce actionable intelligence despite this inherent uncertainty.

**Context:** A large public sector bank is deploying an AI-powered credit assessment system. The MAP function requires identifying the risks across the full AI lifecycle for this specific deployment. The bank's AI governance team has 45 days to complete the MAP output before the system goes to the MEASURE function.

**Why this case:** Case Study 2.2 (internal Session 2) opens with the exact line "The bank's MAP output identified 47 risks for the credit assessment system. The MEASURE function must now quantify these risks." — and Case Study 3.1 (internal Session 3) opens with the exact line "The bank's MEASURE function has produced a quantified risk register with 47 risks. The AI governance committee must now select risk treatments for the top 15." The bank's credit assessment deployment is the chapter's recurring case: the MAP output produced here is the input to MEASURE (Case 2.2) and to MANAGE treatment selection (Case 3.1). It is also the case that teaches the canonical insight Hour 3 operationalises — that the AI Risk Periodic Table is the natural categorisation structure for the MAP function, the same Risk Periodic Table the V1 register (Session 4-5) and the V2 Governance Architecture Specification require.

### Step 1 — MAP output: context profile and risk catalogue (25 min)

**Exercise 2.1 — Structured risk mapping exercise (40 minutes, groups of 4)**

Students execute a structured MAP function output for the credit assessment deployment. The MAP function has five categories: MAP 1 (context is established), MAP 2 (scientific understanding of AI risks informs team), MAP 3 (AI risks are identified and categorised), MAP 4 (risks are prioritised), MAP 5 (risks are documented).

Students must produce:
- A context profile (deployment context, stakeholders, regulatory environment)
- A risk catalogue using the AI Risk Periodic Table taxonomy (V1.1.1) as the categorisation structure — minimum 20 risks identified
- A prioritisation matrix (likelihood × impact) for the top 10 risks
- A documentation standard for the risk catalogue (what fields must each risk entry contain to be MAP-compliant?)

### Step 2 — Prioritisation matrix and documentation standard (20 min)

Groups consolidate their MAP output into the two artefacts MEASURE will consume: (1) the prioritisation matrix for the top 10 risks, applying the likelihood × impact methodology used in the V1 register; and (2) the documentation standard — the field schema each risk entry must contain to be MAP-compliant (risk ID, Periodic Table category, description, likelihood, impact, priority score, evidence). Every row of the risk catalogue must be traceable to a Risk Periodic Table cell — the same cross-referencing discipline applied to OWASP entries in Session 5.

### Step 3 — Debrief and governance integration (10 min)

**Canonical insight:** The AI Risk Periodic Table is the natural categorisation structure for the NIST AI RMF MAP function. The Periodic Table's eight categories (Strategic, Governance, Data, Model, Technology, Human, Operational, External) map directly to the AI RMF's risk taxonomy requirements. This is the architectural integration between MindFleet Academy's Layer C foundational framework and its Layer A reference framework.

The MAP output produced here is the exact risk intelligence Hour 3 integrates into the V2 Governance Architecture Specification — the categorised risk catalogue becomes the NIST AI RMF mapping layer, cross-referenced to the V1 register rows built in Sessions 4-5.

### Step 4 — Reflection (5 min)

Students discuss:

- Why is a NIST-compliant MAP output impossible without a categorisation structure? What happens when risks are listed without categories?
- The bank has 45 days to complete MAP before MEASURE. What would you cut first under time pressure — and why is that the governance-riskiest cut?
- How does the MAP output here relate to the OWASP applicability assessment you ran for Veridian Insurance in Session 5?

### Tier 2 Pedagogical Note

This case teaches that MAP is not a brainstorming exercise — it is an operational process with a documentation standard, a prioritisation method, and an explicit categorisation structure. MAP identifies; MEASURE quantifies; MANAGE acts. A risk catalogue that cannot be measured is not a MAP output — it is a list.

## Break

## Hour 3 — Capstone progression: V2 — NIST AI RMF mapping added

### What this session contributes to your capstone

This is Hour 3 of a Tier 2 session: the capstone progression hour. Per the master programme architecture (DT-00), Session 6's V2 contribution is **"NIST AI RMF mapping added"** — advancing the V2 Governance Architecture Specification anchored across Sessions 1-3 and 6-9. The NIST mapping you produce today demonstrates that your V2 specification operationalises the global reference framework element by element.

### The T2 canonical capstone scaffolding — NIST AI RMF Implementation Programme

The chapter's full capstone artefact is the **NIST AI RMF Implementation Programme** (per T2.V2.2.1). Its required components define the artefact structure the mapping draws on:

Design a **NIST AI RMF Implementation Programme** for a specified organisation deploying a consequential AI system. The programme must demonstrate full-cycle implementation of all four NIST AI RMF functions — GOVERN, MAP, MEASURE, MANAGE — integrated into an operational governance architecture.

1. **Deployment context (1–2 pages):** Organisation, AI system, stakeholders, regulatory environment, current governance maturity baseline.
2. **GOVERN architecture:** Accountability structure (named roles, reporting lines, board reporting), policies and processes established (what exists after GOVERN), workforce literacy programme (what capability is required and how it is built), third-party governance standard.
3. **MAP output:** Risk catalogue (minimum 25 risks, categorised using AI Risk Periodic Table taxonomy), context profile, prioritisation matrix (top 10 risks with likelihood × impact scores).
4. **MEASURE methodology:** For top 5 risks: measurement approach, data required, threshold definitions, measurement limitations acknowledged.
5. **MANAGE programme:** Treatment selection for top 10 risks (with documented rationale), residual risk register (post-treatment), monitoring architecture (what is monitored, at what frequency, by whom), emerging risk integration mechanism.
6. **Governance Cycle integration:** Map the NIST AI RMF implementation to the Quintuple Governance Cycle stages. For each Governance Cycle stage, identify which NIST function it implements and what governance gate exists.
7. **Investor/board narrative (1 page):** A summary of the AI governance programme written for a non-technical board or investor audience — demonstrating NIST AI RMF alignment without jargon.

**Assessment rubric (from the T2 expansion):**

| Dimension | Weight |
|---|---|
| GOVERN architecture completeness and risk-proportionality | 25% |
| MAP output quality (risk identification depth, categorisation accuracy, prioritisation defensibility) | 25% |
| MEASURE methodology rigour (measurement design, limitation acknowledgement, threshold definition) | 20% |
| MANAGE programme operational specificity (treatments are implementable, monitoring is concrete) | 20% |
| Governance Cycle integration accuracy | 10% |

### Capstone work (45 min)

Using your selected deployment context, add the NIST AI RMF mapping to your V2 Governance Architecture Specification:

1. **Function mapping** — for each of the four NIST core functions (GOVERN, MAP, MEASURE, MANAGE), identify the Quintuple operational implementation in your V2 specification (persona ownership, Governance Cycle stages, Protocol Stack, Eight Pillars) and document the governance gate that exists.
2. **Trustworthiness profile** — for each of the seven characteristics, state your deployment's risk level, the dominant tension (from the tensions table), and your documented resolution.
3. **MAP output** — produce the categorised risk catalogue (using the Risk Periodic Table taxonomy) and the prioritisation matrix for your deployment's top 10 risks (the Hour 2 discipline).
4. **NIST alignment statement** — a short statement demonstrating that your V2 specification is NIST AI RMF aligned because every NIST element has a defined operational implementation (the integration-map test).
5. **Cross-artefact link** — cross-reference the OWASP risks in your V1 register to the T3 Secure and Resilient row of your NIST mapping (Sessions 4-5 work).

Apply the Tier 2 discipline from Hour 2: every risk is categorised, every priority is scored, and every mapping is documented — not assumed.

Your response has been recorded.

### Artefact contribution and defence note

- Written artifact submitted electronically
- 15-minute oral defence with 5-minute structured Q&A from 2 examiners
- Examiners use canonical "audit probe" question set
- This session's contribution advances the **V2 Governance Architecture Specification's NIST AI RMF mapping** (anchored across Sessions 1-3 and 6-9 per DT-00); the specification is reviewed for cross-artefact integration at S14

## Appendix — Tier 1 foundational case analyses (canon reference)

The two case analyses from the V2.2.1 foundational chapter (Hour 2, Tier 1) are reproduced as reference — they anchor the trustworthiness tensions and the NIST adoption demonstration in concrete scenarios.

### Case 1 — The Trustworthiness Trade-off Resolution

**Setting:** A Tier-2 hospital is deploying an AI clinical decision support tool. The hospital must balance NIST trustworthiness characteristics with operational requirements.

**The trade-offs surfaced during pre-deployment review:**

1. **Explainability (T5) vs Performance:** The highest-performance model is a deep neural network with limited interpretability. The hospital's clinical advisory board demands explanation for every recommendation.
2. **Privacy (T6) vs Validity (T1):** Validation requires reviewing model outputs against ground truth. Patient data must be de-identified for review, but de-identification reduces validation precision.
3. **Safety (T2) vs Accessibility:** Safety envelopes are conservative — the model flags more cases than radiologists actually want to review. Over-flagging reduces system accessibility (alert fatigue).
4. **Fairness (T7) vs Accuracy:** The model performs well on majority demographic groups but underperforms on under-represented groups. Improving fairness reduces overall accuracy slightly.

**The student question:**

> *"For each of the four trade-offs, propose a resolution that respects NIST AI RMF principles. Justify your resolution by referencing specific NIST functions (GOVERN/MAP/MEASURE/MANAGE) and explaining how Quintuple's operational canon would implement the resolution."*

**Discussion guide for trainer:**

| Trade-off | Acceptable resolution | NIST function invoked | Quintuple implementation |
|---|---|---|---|
| T5 Explainability vs Performance | Adopt explanation-augmented model (LIME, SHAP) providing post-hoc explanation while preserving performance | MAP (define context: clinical board requires explanation) + MANAGE (choose risk treatment: augmented explainability) | [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 6 (Metadata) provides explanation infrastructure |
| T6 Privacy vs T1 Validity | Federated validation: validate model on properly consented patient data with explicit privacy guarantees; supplement with synthetic data validation | GOVERN (privacy-by-design policy) + MEASURE (continuous bias and performance monitoring) | [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 4 (Security & Privacy) + Pillar 3 (Quality) coexisting |
| T2 Safety vs Accessibility | Tunable safety thresholds with cooling-off periods; radiologist feedback loop adjusts thresholds; structured alert fatigue monitoring | MEASURE (monitor alert volume and accuracy) + MANAGE (tune safety thresholds based on operational feedback) | [[G2_Quintuple-Governance-Cycle]] Stage 5 (Learn) updates thresholds based on operational data |
| T7 Fairness vs Accuracy | Accept marginal accuracy reduction (e.g., from 94% to 92%) to achieve fairness across demographic groups; explicitly document the trade-off and rationale | GOVERN (organisational fairness policy) + MEASURE (disparate impact monitoring) + MANAGE (accept this trade-off as documented decision) | ethicspod ownership per [[G1_Quintuple-Persona-Mesh-Architecture]] makes fairness trade-off decisions |

**Learning takeaway:** NIST trustworthiness is not a checklist of independent requirements — it is a system of characteristics with operational tensions. Mature AI governance navigates the tensions explicitly with documented rationale. Quintuple's operational canon provides the architectural infrastructure to do this navigation in production.

### Case 2 — NIST AI RMF Adoption for an Existing Quintuple Deployment

**Setting:** A mid-sized Indian B2B SaaS company has been operating MindFleet under Quintuple's canonical frameworks for 8 months. They face an upcoming customer audit from a U.S. enterprise that requires NIST AI RMF compliance demonstration. The auditor will assess: GOVERN, MAP, MEASURE, MANAGE functions; and all seven trustworthiness characteristics.

**The student question:**

> *"Produce a NIST AI RMF compliance demonstration for this company using their Quintuple-canonical operational records. For each NIST element, identify (a) the Quintuple operational artefact that provides evidence, (b) the audit answer the company can give, (c) any gaps that need remediation before the audit."*

**Discussion guide for trainer:**

| NIST Element | Quintuple Operational Evidence | Audit Answer | Gap Analysis |
|---|---|---|---|
| GOVERN — policies | [[G1_Quintuple-Persona-Mesh-Architecture]] ownership map; ethicspod policy documents | "We have distributed AI governance ownership across our persona mesh with named accountability." | None — Quintuple structure is mature on GOVERN |
| GOVERN — training | chropod training records; MindFleet Academy enrollment | "Our team has completed structured AI Risk Literacy training through MindFleet Academy." | None — Academy enrollment is documented |
| MAP — risk identification | [[G2_Quintuple-Governance-Cycle]] Stage 1 records; [[V1.1.1_AI-Risk-Periodic-Table]] classifications per action | "Every action's risks are classified through our canonical Risk Periodic Table." | None — Risk Periodic Table application is operational |
| MEASURE — bias auditing | Quarterly bias audit records under ethicspod | "We have quarterly bias auditing run by ethicspod with documented results." | May need to enhance documentation depth for audit |
| MEASURE — adversarial testing | Penetration testing records | "We perform adversarial robustness testing pre-deployment." | Verify cadence aligns with NIST recommendations |
| MANAGE — incident response | [[G2_Quintuple-Governance-Cycle]] Stage 4 (Audit) and Stage 5 (Learn) records | "Every incident triggers our Governance Cycle Stages 4-5 with documented learnings." | None — Cycle Stage 4-5 is operational |
| T1-T7 trustworthiness | Distributed across multiple Quintuple artefacts | "We can map every NIST trustworthiness characteristic to our operational canon." | None — integration map provides this |

**Likely audit outcome:** Quintuple-operated deployments demonstrate strong NIST AI RMF alignment with minimal additional documentation effort. The integration was designed in from the start.

**Learning takeaway:** Quintuple's NIST-compatible architecture is itself a business asset. Organisations operating MindFleet can demonstrate NIST compliance to U.S. customers, multinational corporations, and global regulators with minimal incremental effort. This is the strategic value of designing for global framework compatibility from the foundation.

### T2 reference — GOVERN gap assessment (internal Session 1, Case 1.1)

The Tarsus Industries GOVERN gap table is reproduced as reference for the GOVERN function's six categories:

| GOVERN category | Typical gap in conglomerate context | Why it matters |
|---|---|---|
| GOVERN 1 — Policies and processes | Business unit-level policies exist; no group-level policy; five different policy architectures operating simultaneously | Inconsistent governance creates regulatory exposure at group level; holding company directors bear accountability for all units |
| GOVERN 2 — Accountability | AI accountability lives in IT departments across units; no named AI governance officer at group level | Companies Act director duties require board-level accountability; group board cannot discharge duty without group-level accountability structure |
| GOVERN 3 — Workforce knowledge | Technical teams are trained; commercial, operations, and management teams have no AI risk literacy | Governance fails at the point where non-technical decision-makers are making AI deployment decisions without governance literacy |
| GOVERN 4 — Organisational resources | Healthcare subsidiary acquired without AI governance review; no dedicated AI governance function at group level | M&A AI risk is a blind spot; healthcare diagnostics AI has the highest governance complexity of any unit |
| GOVERN 5 — Third-party policies | No standardised third-party AI vendor governance; each unit manages vendor relationships independently | Vendor AI risk aggregates at group level even when managed unit by unit; one vendor failure affects the group |
| GOVERN 6 — Lifecycle policies | Pre-deployment governance exists (procurement approval); no post-deployment monitoring or decommissioning policy | AI systems accumulate governance debt over time without lifecycle governance; models drift, data changes, regulatory context evolves |

### Canonical definitions glossary

| Term | NIST Definition | Source |
|---|---|---|
| **AI System** | An engineered or machine-based system that can, for a given set of objectives, generate outputs such as predictions, recommendations, or decisions influencing real or virtual environments | NIST AI RMF 1.0 |
| **Trustworthy AI** | AI exhibiting valid and reliable performance, safe operation, security and resilience, accountability and transparency, explainability, privacy enhancement, and fair management of harmful bias | NIST AI RMF 1.0 |
| **GOVERN** | NIST core function for establishing AI risk management culture, structure, and policies | NIST AI RMF 1.0 |
| **MAP** | NIST core function for establishing context and identifying risks of AI systems | NIST AI RMF 1.0 |
| **MEASURE** | NIST core function for analysing, assessing, benchmarking, and monitoring AI risks | NIST AI RMF 1.0 |
| **MANAGE** | NIST core function for prioritising and acting on AI risks | NIST AI RMF 1.0 |
| **Valid and Reliable (T1)** | AI systems performing as intended and being reproducible | NIST AI RMF 1.0 |
| **Safe (T2)** | AI systems not endangering human life, health, property, or environment | NIST AI RMF 1.0 |
| **Secure and Resilient (T3)** | AI systems withstanding adversarial use and resisting attacks | NIST AI RMF 1.0 |
| **Accountable and Transparent (T4)** | AI systems subject to human oversight with operational information available | NIST AI RMF 1.0 |
| **Explainable and Interpretable (T5)** | AI systems providing information about decision-making appropriate to context and audience | NIST AI RMF 1.0 |
| **Privacy-Enhanced (T6)** | AI systems respecting and protecting privacy norms | NIST AI RMF 1.0 |
| **Fair with Harmful Bias Managed (T7)** | AI systems treating individuals and groups equitably with bias addressed | NIST AI RMF 1.0 |

**Quintuple-specific terms used in this chapter:**

| Term | Definition |
|---|---|
| **NIST Compatibility** | Property of Quintuple canonical architecture: every NIST AI RMF element has a defined operational implementation in Quintuple's frameworks |
| **Integration Map** | Visual and tabular representation of how NIST AI RMF elements correspond to Quintuple operational frameworks |
| **Layer A Attribution Discipline** | Canonical practice of teaching external frameworks with full source attribution and without claiming Quintuple authorship |
| **Trustworthiness Tensions** | Operational conflicts between NIST trustworthiness characteristics requiring explicit trade-off resolution |

### Canonical citation format

**Source attribution (required for all use of NIST content):**
> National Institute of Standards and Technology (NIST). (2023). *AI Risk Management Framework (AI RMF 1.0)* (NIST AI 100-1). U.S. Department of Commerce. https://doi.org/10.6028/NIST.AI.100-1
> National Institute of Standards and Technology (NIST). (2024). *AI RMF Generative AI Profile* (NIST AI 600-1). U.S. Department of Commerce.

**MindFleet Academy chapter citation:**
> MindFleet Academy. (2026). *V2.2.1 NIST AI Risk Management Framework: Layer A Reference Chapter with Quintuple Canon Integration*. Quintuple Technology Private Limited.

## Session close

**Comprehension check (1 sentence in chat):** Why does the NIST AI RMF describe GOVERN, MAP, MEASURE, and MANAGE as continuous and concurrent rather than sequential — and what goes wrong when an organisation treats them as a one-time process?

**Deferred to direct canon reference:** T2.V2.2.1 internal Sessions 1 (GOVERN Function Operationalisation — Cases 1.1 Tarsus GOVERN gap assessment, 1.2 Board Reporting, 1.3 Workforce Governance Literacy), 2 (Cases 2.2 MEASURE under uncertainty and 2.3 the Risk Dashboard) and 3 (MANAGE — Cases 3.1 Risk Treatment Selection, 3.2 MANAGE/Governance Cycle alignment, 3.3 the Undeclared Risk), which this single-session pilot compresses out. When you encounter them in later Tier 2 sessions, the MAP-output discipline you developed here is their foundation.

**Preview of Session 7:** Session 7 delivers the EU AI Act at Tier 2 depth (V2.2.2 + T2.V2.2.2) — the risk-based four-tier architecture, high-risk obligations, and conformity assessment — and you add the EU AI Act classification to your V2 Governance Architecture Specification. Where NIST gave you the voluntary reference vocabulary, the EU AI Act gives you the binding regulation the same systems must comply with.

> **End of WS-T2-S06.** The NIST AI RMF converted governance principle into operational process, adding the reference-framework layer to the V2 specification. Next: EU AI Act.
