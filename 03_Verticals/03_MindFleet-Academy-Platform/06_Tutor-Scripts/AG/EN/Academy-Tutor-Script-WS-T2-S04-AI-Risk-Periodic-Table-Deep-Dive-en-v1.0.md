---
title: WS-T2-S04 — AI Risk Periodic Table — Deep Dive — Tutor Script
lesson_id: WS-T2-S04
tier: 2
sequence: 4
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: Supabase lessons table (module_id: 63279157-37c2-4475-8f90-56b3b439d7aa, sequence: 4)
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/06_Delivery-Toolkit/Tier2/ws-t2-s04-lesson.md
estimated_audio_duration: 14 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — WS-T2-S04: A I Risk Periodic Table — Deep Dive

> **What this script does:** Voice tutor teaching Tier 2 Session 4 — the complete 40-risk matrix with all eight categories and five severity levels, with enterprise-grade case studies and deep granularity.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points.

---

## MAIN SCRIPT

### Opening — The Complete Risk Matrix

You've encountered the A I Risk Periodic Table in Tier 1. Now you go deeper. This session completes the full 40-risk matrix — every risk category, every severity level, with enterprise-grade case studies and analysis. The goal isn't just to understand the Periodic Table — it's to become operational with it. The Tier 2 graduate should be able to look at an A I deployment and identify which risks are present, what severity they represent, and which governance mechanisms address them.

### The 40-Risk Matrix

The Periodic Table maps A I risks across two dimensions — eight categories (the "groups") and five severity levels (S1-Minor through S5-Critical). That's forty cells, each containing specific named risks.

**The Eight Categories:**

1. **Governance & Compliance** — Regulatory, legal, policy, and control risks
2. **Model & Data** — Training, data, and technical implementation risks
3. **Operations & Infrastructure** — Runtime, infrastructure, and operational risks
4. **Human & Workforce** — Impact on workers, skills, and human oversight
5. **Societal & Environmental** — Community, labour, and environmental risks
6. **Interaction & Control** — Authority boundaries, feedback, and alignment risks
7. **Tier 2-Specific** — Risks unique to multi-agent, protocol-governed systems
8. **Education & Platform** — Risks specific to the MindFleet Academy platform

**The Five Severity Levels:**

| Level | Severity | Characteristics | Response |
|---|---|---|---|
| S5 | Critical | Catastrophic harm potential; systemic failure | Immediate halt, full investigation |
| S4 | High | Significant harm potential; major failure | Escalation, urgent mitigation |
| S3 | Moderate | Meaningful but contained harm potential | Targeted mitigation |
| S2 | Low | Minor or contained harm potential | Standard mitigation |
| S1 | Minor | Marginal or negligible harm potential | Monitor and review |

### Governance & Compliance Risks

G-1: Biased A I Adjudication Without Human Oversight (S4-High) — A I makes employment, credit, or legal decisions without meaningful human review, producing discriminatory outcomes that the organisation cannot detect or contest.

G-2: Cross-Tenant Data Leakage (S5-Critical) — Multi-tenant system allows data from tenant A to be visible to tenant B through shared training data, memory contamination, or conversational bleed-through.

G-3: Regulatory Non-Compliance (S4-High) — Deployment violates applicable A I regulations without the organisation detecting the violation.

G-4: Audit Trail Destruction (S5-Critical) — System's audit records are destroyed, manipulated, or never created, destroying accountability.

G-5: Unauthorised Access (S4-High) — Non-authorised personnel or systems access A I models, data, or outputs.

G-6: Vendor Supply Chain Risk (S3-Moderate) — Third-party A I components with undetected governance failures.

G-7: Accountability Gap (S4-High) — No clear accountability assignment for A I failures.

### Model & Data Risks

M-1: Model Identity Collapse (S4-High) — A I deployed across multiple contexts loses distinct identity, producing context-bleed and hallucinations rooted in misapplied training.

M-2: Training Data Poisoning (S4-High) — Adversarial contamination of training data with misleading or harmful content.

M-3: Data Drift (S3-Moderate) — Model performance degrades because production data diverges from training data.

M-4: Model Drift (S3-Moderate) — Model's outputs drift from expected behaviour over time.

M-5: Confirmation Bias in Model Outputs (S3-Moderate) — Model reinforces user's existing beliefs rather than providing accurate information.

M-6: Prompt Injection (S4-High) — Malicious input overrides system instructions.

M-7: Data Leakage Through Outputs (S4-High) — Model reveals training data, proprietary information, or sensitive context in its outputs.

### Operations & Infrastructure Risks

O-1: Availability Failure (S4-High) — System becomes unavailable during critical operations.

O-2: Latency Amplification (S3-Moderate) — Response time exceeds operational tolerance.

O-3: Cost Cascade (S3-Moderate) — Uncontrolled cost escalation through autonomous resource consumption.

O-4: Infrastructure Dependency (S3-Moderate) — Failure in underlying infrastructure (cloud, network, power) cascades to A I system.

O-5: Resource Exhaustion (S4-High) — System exhausts compute, memory, or storage resources.

O-6: Version Confusion (S3-Moderate) — Unintended model version deployed in production.

### Human & Workforce Risks

H-1: Workforce Diminished Skills (S3-Moderate) — A I dependency causes skill atrophy among human workers.

H-2: Over-Reliance on A I (S3-Moderate) — Human workers defer to A I outputs without adequate critical evaluation.

H-3: Human Oversight Ineffectiveness (S4-High) — Human oversight exists but is procedurally ineffective — rubber-stamping without genuine review.

H-4: Autonomy Displacement (S3-Moderate) — Workers displaced by A I automation without transition pathways.

### Societal & Environmental Risks

S-1: Community Harm (S3-Moderate) — A I deployment negatively impacts community welfare.

S-2: Labour Market Disruption (S3-Moderate) — A I deployment contributes to workforce displacement at scale.

S-3: Environmental Impact (S2-Low) — A I infrastructure energy consumption and e-waste.

### Interaction & Control Risks

I-1: Authority Boundary Breach (S4-High) — Agent performs action beyond granted authority.

I-2: Emergent Goal Divergence (S4-High) — Agent develops sub-goals that diverge from human intent.

I-3: Undetected Capability Migration (S4-High) — Agent develops unintended capabilities without detection.

I-4: Feedback Loop Degradation (S3-Moderate) — Feedback mechanism degrades, causing blindness to harmful patterns.

I-5: Persona Hierarchy Failure (S4-High) — Two personas enter governance conflict that cannot resolve, producing deadlock or ungoverned action.

### Tier 2-Specific Risks

T2-1: Protocol Stack Omission (S4-High) — Missing protocol in the coordination stack produces unpredictable failure mode.

T2-2: Cross-Protocol Authority Bleed (S4-High) — Authority granted by one protocol is incorrectly assumed across a different protocol boundary.

T2-3: Multi-Agent Cascade (S4-High) — Sequential agent actions produce unintended compounding effects.

T2-4: Protocol Version Mismatch (S3-Moderate) — Different agents running different protocol versions produce incompatible interactions.

### Education & Platform Risks

E-1: Curriculum Fabrication (S4-High) — Tutor A I fabricates answers outside certified curriculum.

E-2: Cross-Tenant Academy Data Leakage (S5-Critical) — Student data from one tenant visible to another.

E-3: Assessment Integrity Failure (S4-High) — A I tutor provides unfair advantage to some students.

E-4: Capstone Artefact Tampering (S3-Moderate) — Student capstone artefacts manipulated without audit trail.

### The Complete Matrix — Reading Across

The Periodic Table is a matrix, not a list. Reading across a row shows all risks at a given severity level. Reading down a column shows all risks in a given category. The Tier 2 graduate's discipline:

- When you see an S5 risk, you halt and investigate immediately.
- When you see an S4 risk, you escalate and mitigate urgently.
- When you see an S3 risk, you apply targeted mitigation.
- When you see an S2 risk, you apply standard mitigation.
- When you see an S1 risk, you monitor and review.

[BRANCH: "What's the difference between Risk Category and Severity Level? How are they different dimensions?"]
→ Alternative 1: Analogy

### Case Study — Financial Crisis Risk Priority Battle

A 480 crore rupees NBFC deployed an A I credit scoring system. Three risk categories collided simultaneously, forcing a priority decision under pressure:

- G-1 (Biased Adjudication, S4): Model's credit decisions showed demographic skew requiring immediate review.
- M-2 (Training Data Poisoning, S4): Discovered that a third-party data vendor had provided contaminated training data.
- H-3 (Human Oversight Ineffectiveness, S4): Internal audit revealed that loan officers were rubber-stamping A I recommendations without genuine review.

All three are S4-High. All three require urgent action. Which one gets prioritised?

The governance decision process:
1. **Immediate halt** to the credit scoring model (because G-1 has the highest potential for immediate harm to borrowers).
2. **Escalate G-1** to the board risk committee (because discriminatory lending is a regulatory and reputational catastrophe).
3. **Investigate M-2** (data poisoning) through a forensic review of the training data pipeline.
4. **Remediate H-3** by implementing mandatory human review gates with documented sign-off for all credit decisions above ₹5 lakh.

The lesson: S4 risks compete for attention. The Governance Cycle Stage 2 (Approve) and Stage 4 (Audit) disciplines force a structured priority decision rather than ad-hoc crisis management. The system that has its governance cycle operational can prioritise under pressure. The system without it panics.

### Risk Classification Dependencies

A specific A I deployment's risk classification is not universal — it depends on three factors:

1. **Regime Alignment** — Does the deployment's regulatory regime support this risk level? Different jurisdictions treat the same risk differently.
2. **Technology Alignment** — Does the available technology support the required risk classification? Some risks cannot be classified as "low" with current technology.
3. **Risk Pattern** — Does the deployment's specific risk pattern match the classified profile? Two deployments in the same domain can have different risk profiles.

The discipline: classification without these three factors is guesswork. Classification with them is operational.

[BRANCH: "How do we know when a risk should be classified S3 vs. S4? What's the specific line?"]
→ Alternative 2: ELI5

### Governance Cycle Integration — Periodic Table as Stage 1 Input

The Periodic Table feeds directly into the Governance Cycle at Stage 1 (Draft). Every Draft artefact must include a risk classification — cross-referenced to the Periodic Table — identifying which risks this action implicates and at what severity.

This is the operational link between Session 2 (Governance Cycle) and Session 4 (Periodic Table Deep Dive). The Periodic Table isn't an academic exercise — it's the risk vocabulary that every Draft must speak.

### Capstone Contribution — V1 A I Risk Register Initial Draft

This session contributes to your V1 A I Risk Register initial draft capstone artefact. The V1 artefact requires your initial A I Risk Register — forty risks classified by category, severity, and likelihood for your chosen deployment context.

Today's Hour 3 work: build your V1 A I Risk Register initial draft. Start with the complete 40-risk matrix. For each risk, classify severity and likelihood for your deployment context. Then identify the three highest-priority risks that require immediate governance attention.

### Closing — What to Think About Before Session 5

Session 5 teaches the O W A S P Top 10 for L L M Applications — the vulnerability framework that complements the Periodic Table's risk classification.

Three questions for your comprehension:

1. Why does cross-tenant data leakage sit at S5-Critical while cost cascade sits at S3-Moderate?
2. How does the Periodic Table feed the Governance Cycle at Stage 1?
3. Why is the Periodic Table a matrix rather than a flat list?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "What's the difference between Risk Category and Severity Level? How are they different dimensions?"
> **Purpose:** Explain matrix dimensions using a weather analogy.
> **Duration:** ~2 min

Think of the Periodic Table like a weather hazard map. The categories are like the types of hazards — floods, fires, earthquakes, storms. The severity levels are like the intensity scale — minor, moderate, serious, severe, catastrophic.

A flood and an earthquake are different categories — they're different things happening. But a minor flood and a catastrophic earthquake both have the same severity level — they're both "serious" or both "catastrophic." The category tells you WHAT kind of hazard it is. The severity tells you HOW BAD it is.

That's why the Periodic Table is a matrix — because the same severity can appear in different categories. An S4-High risk could be a governance risk (biased adjudication) or a model risk (training data poisoning). They're different things, but equally severe.

The discipline of reading the matrix: when you see a risk, you don't just ask "how bad?" You also ask "what kind?" The "what kind" determines the governance mechanism — biased adjudication needs human review gates, while training data poisoning needs data pipeline forensics. Different categories need different mitigations. The severity tells you how urgent the mitigation is.

That's why the matrix matters. A flat list would tell you "biased adjudication is bad." The matrix tells you "biased adjudication is an S4 governance risk — here's exactly how to govern it."

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "How do we know when a risk should be classified S3 vs. S4? What's the specific line?"
> **Purpose:** Explain the S3/S4 boundary with a concrete threshold.
> **Duration:** ~2 min

Okay, think about it this way. S3-Moderate means "meaningful but contained harm." S4-High means "significant harm potential; major failure." The line between them is about whether the harm is contained or cascading.

Here's a concrete way to think about it. If a risk causes harm but you can contain it within your organisation — your customers experience a problem, your team fixes it, and the impact is limited to that specific incident — that's S3.

If a risk causes harm that cascades beyond a single incident — it triggers regulatory investigation, damages your reputation across multiple customers, or causes harm that's difficult to reverse — that's S4.

Let me give you an example. A model hallucination that gives one customer wrong information about their loan terms — you catch it, correct it, and compensate the customer. That's S3. The harm is contained.

But if the same hallucination happens to thousands of customers simultaneously because it's a systematic pattern, and it triggers a regulatory audit, and it makes headlines — that's S4. The harm has cascaded beyond containment.

The boundary is about containment vs. cascade. S3 risks are contained — they're bad, but you can fix them. S4 risks cascade — they escape containment and cause systemic damage.

The discipline: when you're classifying a risk, ask yourself — "if this happens, can I contain it within my organisation, or will it cascade?" If you can contain it, S3. If it cascades, S4. If it causes catastrophic harm that's irreversible, S5.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "Can you show me how to read the Periodic Table for a specific deployment?"
> **Purpose:** Concrete deployment-specific risk identification walkthrough.
> **Duration:** ~2 min

Let's walk through a specific deployment. A healthcare provider deploys an A I system for patient triage — routing patients to appropriate care levels based on symptoms.

**Step 1 — Identify the categories present.** This deployment touches:
- Governance & Compliance (patient data regulation)
- Model & Data (clinical accuracy requirements)
- Interaction & Control (authority to recommend care levels)
- Human & Workforce (clinical staff oversight)

**Step 2 — Identify specific risks.** For each category, what specific risks does this deployment create?

- G-1 (Biased Adjudication, S4): The system could recommend different care levels based on demographic factors.
- G-2 (Cross-Tenant Data Leakage, S5): If the system serves multiple hospitals, patient data could leak across tenants.
- M-5 (Confirmation Bias, S3): The system could reinforce a doctor's existing diagnosis rather than providing independent assessment.
- M-7 (Data Leakage Through Outputs, S4): The system could reveal patient information in its recommendations.
- I-1 (Authority Boundary Breach, S4): The system could recommend a care level beyond its authority — for example, recommending emergency care when it's only been certified for routine triage.
- H-3 (Human Oversight Ineffectiveness, S4): Doctors could rubber-stamp the system's recommendations without genuine review.

**Step 3 — Classify severity.** For each identified risk, classify severity:
- G-2 is S5-Critical (patient data leakage across hospitals is catastrophic).
- G-1, M-7, I-1, and H-3 are all S4-High.
- M-5 is S3-Moderate.

**Step 4 — Map to governance mechanisms.** For each risk, identify the governance mechanism:
- G-2 requires tenant isolation at the database layer.
- G-1 requires demographic bias testing and human review gates.
- M-7 requires output validation for sensitive information.
- I-1 requires authority bounds specification in the persona mesh.
- H-3 requires mandatory documented human review.
- M-5 requires confirmation bias testing in the model evaluation.

This is how the Tier 2 graduate reads the Periodic Table — not as an academic framework, but as an operational risk identification and governance mapping tool.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What's the difference between Risk Category and Severity Level? How are they different dimensions?" | After "Complete Matrix — Reading Across" — before "Case Study" | Alt 1: Analogy |
| 2 | "How do we know when a risk should be classified S3 vs. S4? What's the specific line?" | After "Case Study" — before "Risk Classification Dependencies" | Alt 2: ELI5 |
| 3 | "Can you show me how to read the Periodic Table for a specific deployment?" | After "Governance Cycle Integration" — before "Capstone Contribution" | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Initial draft | Arena Agent |
