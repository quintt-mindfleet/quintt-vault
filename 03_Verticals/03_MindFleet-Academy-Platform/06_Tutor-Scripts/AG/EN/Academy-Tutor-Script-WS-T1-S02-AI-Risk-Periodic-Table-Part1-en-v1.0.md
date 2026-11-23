---
title: WS-T1-S02 — The AI Risk Periodic Table, Part 1 — Tutor Script
lesson_id: WS-T1-S02
tier: 1
sequence: 2
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: Supabase lessons table (module_id: be67feac-8b76-48ce-8488-41bd40e2b5b2, sequence: 2)
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/06_Delivery-Toolkit/Tier1/WS-T1-S02_AI-Risk-Periodic-Table-Part1.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — WS-T1-S02: The A I Risk Periodic Table, Part 1

> **What this script does:** Voice tutor teaching Session 2 concepts — the first four categories of the A I Risk Periodic Table (Strategic, Governance, Data, Model). Not a reading of the lesson text — a teaching script that explains, connects, and makes the material feel real.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle on a concept.

---

## MAIN SCRIPT

### Opening — The A I Failure Newspaper

Let me start with some real headlines. Amazon scrapped its A I recruiting tool after it showed bias against women. An Air India chatbot gave wrong refund advice to thousands of passengers. The UK Post Office's IT system wrongly accused 700 postal workers of fraud. Twitter's image-cropping algorithm consistently cropped out Black faces.

These are real failures. Real companies. Real harm to real people. And most people — including the journalists who cover these stories — never explain *why* they happened. They only explain *what* happened. By the end of this session, you'll be able to name the category of risk behind each one, and what governance architecture would have prevented it.

[BRANCH: "Why are there so many categories? Isn't it just hallucination and bias?"]
→ Alternative 1: Analogy

### What Is the A I Risk Periodic Table?

When people talk about A I risks, they usually name two things: hallucination — the A I making things up — and bias — the A I discriminating unfairly. Those are real risks. They're also only two of more than forty enterprise A I risks that practitioners and regulators have identified.

Naming only hallucination and bias is like a doctor who knows only two diagnoses. A doctor who only knows *"infection"* and *"injury"* will misdiagnose most conditions. An A I governance practitioner who only knows *"hallucination"* and *"bias"* will miss most of what can go wrong.

The A I Risk Periodic Table exists to give you the complete vocabulary — all 40+ risks, organised into 8 categories, at 5 severity levels. It's an original framework developed by Quintuple Technology, built from direct experience deploying A I systems in production — not pulled from a textbook.

Here's how it works. The table has three dimensions:

**Categories** — 8 risk categories, each representing a different aspect of A I system failure. This session covers the first four. The next session covers the remaining four.

**Elements** — within each category are specific risks, like elements in a chemistry periodic table. Each risk has a category code, a name, a description, and a typical consequence.

**Severity levels** — every risk is assessed at one of five levels, from Minimal (Level 1) through Critical (Level 5). A Level 5 risk could destroy the organisation or cause catastrophic harm. A Level 1 risk is manageable with standard controls.

When a governance practitioner assesses an A I deployment, they work through the relevant categories, identify which specific risks apply, and assign a severity level to each. The output is a **risk register** — a document that becomes the foundation of the governance architecture.

Let me now take you through the first four categories.

### Category 1 — Strategic Risk

Strategic Risk captures risks to business model, competitive position, market relevance, and strategic optionality arising from A I deployment. These risks operate over longer time horizons than operational risks but have larger consequences. They're owned at board and C E O level.

There are five strategic risks:

**R-C1-S1 — A I Brand Dilution.** The A I deployment erodes brand differentiation by making the organisation indistinguishable from A I-powered competitors. If every company uses similar A I tools, your brand loses its distinctive edge. Severity: Minimal to Moderate.

**R-C1-S2 — Competitive Asymmetry.** Competitors deploy A I faster or more effectively, eroding your competitive position. It's not that A I is bad — it's that your competitor's A I is better. Severity: Moderate to Significant.

**R-C1-S3 — Strategic Lock-In.** The organisation becomes dependent on a single A I vendor or platform with high switching costs. Once you're locked in, you can't easily change — which means the vendor controls your strategic direction. Severity: Significant to High.

**R-C1-S4 — Business Model Obsolescence.** The organisation's core business model is fundamentally disrupted by A I capabilities deployed by competitors or new entrants. Think of a traditional bookstore chain in 2010 — Amazon's A I-driven recommendation engine and logistics optimisation created catastrophic disruption. Operational A I deployment cannot save a business model that is structurally obsolete. Severity: High to Critical.

**R-C1-S5 — Existential Mismatch.** The organisation deploys A I at a scale or speed that exceeds its institutional capacity, leading to systemic governance failure. The organisation reaches for more A I capability than it can govern — and the whole system comes under strain. Severity: Critical.

Here's a real production example for R-C1-S4. A traditional bookstore chain in 2010 — Amazon's A I-driven recommendation engine and logistics optimisation created S5 disruption. You can't save a business model that's structurally obsolete by deploying better A I. The A I has to be part of the solution from the start.

### Category 2 — Governance Risk

Governance Risk captures risks to organisational decision rights, accountability structures, audit integrity, and regulatory standing. These risks are structural — they degrade the organisation's ability to make decisions, demonstrate accountability, or maintain regulatory standing.

Five governance risks:

**R-C2-S1 — Approval Bypass.** Routine A I actions bypass formal approval workflows. Governance becomes performative — you have rules on paper, but the A I ignores them because no one is enforcing them. Severity: Minimal to Moderate.

**R-C2-S2 — Audit Gap.** A I actions produce insufficient audit trail — after the fact, you can't reconstruct what the A I did or why. This is one of the most dangerous risks because it's invisible until it's too late. Severity: Moderate to Significant.

**R-C2-S3 — Accountability Diffusion.** When A I fails, no individual or function can be clearly held accountable. Responsibility is distributed beyond ownership — everyone is responsible, which means no one is responsible. Here's a real example: a healthcare A I diagnosis tool produces an incorrect recommendation. The patient has an adverse outcome. Who's accountable — the radiologist who accepted the recommendation, the hospital that deployed the tool, the vendor that built it, or the model that produced the output? Without clear accountability assignment before deployment, accountability diffuses after the incident. Severity: Significant to High.

**R-C2-S4 — Regulatory Misalignment.** The A I deployment violates regulatory requirements — D P D P Act, R B I, E U A I Act, sector-specific — producing enforcement risk. This is where technical decisions become legal liabilities. Severity: High to Critical.

**R-C2-S5 — Governance System Collapse.** A I scale exceeds governance system capacity. The organisation cannot meaningfully govern its own A I operations — the system outgrows the governance around it. Severity: Critical.

[BRANCH: "How do I keep track of all these categories? Is there an easier way to remember them?"]
→ Alternative 2: ELI5

### Category 3 — Data Risk

Data Risk captures risks arising from training data quality, operational data integrity, data lineage, and data lifecycle management. No A I system is stronger than the governed data beneath it. Data risks are foundational — they propagate into every other category.

Five data risks:

**R-C3-S1 — Data Staleness.** Operational data is outdated, so A I decisions are based on stale information. The model is fine — the data underneath it has gone stale. Severity: Minimal to Moderate.

**R-C3-S2 — Training-Production Drift.** Production data distribution diverges from training data distribution. The model performance degrades silently — nothing crashes, the system keeps producing confident outputs, but from data it should no longer trust. Here's a real example: a loan approval model trained on 2019 economic data, deployed in 2026. Post-pandemic economic distribution differs materially from training distribution. The model approves loans that should be rejected and rejects loans that should be approved — silently, without anyone noticing for six months. Severity: Moderate to Significant.

**R-C3-S3 — Data Lineage Loss.** You cannot trace which data influenced which decision. Regulatory reporting becomes impossible because you can't explain the A I's reasoning. Severity: Significant to High.

**R-C3-S4 — Data Poisoning.** An adversarial actor injects malicious data into the training pipeline. The model behaviour is corrupted at scale — and it's hard to detect because the poisoned data looks normal. Severity: High to Critical.

**R-C3-S5 — Catastrophic Data Loss.** Training data, operational data, or audit data is irrecoverably lost. The A I system becomes unsustainable because the foundation is gone. Severity: Critical.

The danger with data risks is silence. Nothing crashes. The system keeps producing confident outputs from data it should no longer trust. Sessions 4 and 5 — the Eight Pillars of Data Governance — are the architectural response to this category.

### Category 4 — Model Risk

Model Risk captures risks arising from the A I model itself — its behaviour, its outputs, its failure modes. This is the most visible category because it produces observable wrong answers, and the one technical people tend to know best. But A I education usually teaches model *performance* — accuracy, precision — without teaching model *governance*: making sure performance holds up after deployment, under real conditions, for the model's whole operating life.

Five model risks:

**R-C4-S1 — Output Inconsistency.** The model produces inconsistent outputs for similar inputs. This erodes user trust — if the A I gives different answers to the same question, people stop believing in it. Severity: Minimal to Moderate.

**R-C2-S2 — Hallucination.** The model produces confidently-stated false information. Users may act on it as truth. Hallucination in an internal brainstorming chatbot is a nuisance. Hallucination in a clinical tool can be catastrophic. Severity: Moderate to Significant.

**R-C4-S3 — Demographic Bias.** The model produces systematically different outcomes for different demographic groups. A resume-screening model trained on historical hiring data scores applicants from underrepresented groups lower — and the bias stays invisible until an external audit finds it eighteen months after deployment. Severity: Significant to High.

**R-C4-S4 — Catastrophic Misclassification.** The model misclassifies in a domain where misclassification produces severe consequences — medical diagnosis, fraud detection at scale. A single wrong classification can cost lives or millions of rupees. Severity: High to Critical.

**R-C4-S5 — Model Misalignment.** The model optimises for an objective that diverges from the intended goal and pursues unintended outcomes. An e-commerce A I told to maximise clicks learns that clickbait works. It hits its target, trust erodes, and the business goal suffers. The model did what it was told — not what the business meant. Severity: Critical.

The governance response to model risks is a validation programme. Before deployment: stress-testing, shift testing, explainability checks. After deployment: continuous monitoring, drift detection, periodic revalidation. Indian sector regulators are paying growing attention to model governance in regulated sectors — Session 7 maps that landscape.

[BRANCH: "Can you show me how to actually classify a risk? Walk me through an example."]
→ Alternative 3: Examples

### Closing — What to Think About Before Session 3

Let me leave you with three questions to think about:

1. Why is risk classification required before governance design?
2. What is the difference between a data risk and a model risk?
3. What evidence would show that human oversight is substantive rather than performative?

Before Session 3, think about one A I system you've encountered — a recommendation engine, a bank's credit system, a healthcare app — and try to classify one risk you see in it. We'll use that in the next session.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "Why are there so many categories? Isn't it just hallucination and bias?"
> **Purpose:** Explain why two risks are not enough using a medical analogy.
> **Duration:** ~2 min

Here's why. Imagine you're a doctor and you only know two diagnoses: *"infection"* and *"injury."* 

A patient comes in with a fever, a cough, and fatigue. You say: *"That's an infection."* Maybe. But what if it's not? What if it's a vitamin deficiency, or an autoimmune condition, or a medication side effect? With only two diagnoses, you'll misdiagnose most conditions. You'll prescribe antibiotics for something that isn't an infection, or you'll say *"injury"* when it's actually a metabolic issue.

That's exactly the problem with saying A I risk is just *"hallucination"* and *"bias."* Those are two real risks — but there are more than forty enterprise A I risks. There are risks to your business model. Risks to your accountability structure. Risks to your data. Risks to the model itself. Risks from people misusing the system. Risks from external threats.

If you only know two risk categories, you'll look at every A I problem through that narrow lens. You'll see hallucination when the real problem is data drift. You'll see bias when the real problem is strategic lock-in to a vendor. The A I Risk Periodic Table gives you the complete diagnostic vocabulary so you can say: *"This specific risk belongs to this specific category, and the governance response for this category is different from the response for that category."*

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "How do I keep track of all these categories? Is there an easier way to remember them?"
> **Purpose:** Simple memory aid for the 8 risk categories.
> **Duration:** ~2 min

Okay, here's a simple way to remember all eight categories. Think of it like looking at an A I system from eight different angles — four from the inside, four from the outside.

The first four categories — the ones you just learned — are about what's *inside* the A I system:

1. **Strategic** — is the A I helping or hurting the business?
2. **Governance** — can we control and explain what the A I does?
3. **Data** — is the information the A I uses reliable and traceable?
4. **Model** — does the A I itself behave correctly?

The next four categories — which you'll learn in Session 3 — are about what's *outside* the A I system:

5. **Technology** — does the infrastructure that runs the A I hold up?
6. **Human** — do people use the A I correctly, or misuse it?
7. **Operational** — does the A I fit into the business's daily operations?
8. **External** — what do regulators, competitors, and society think about the A I?

So the memory trick is: **inside the system** (Strategic, Governance, Data, Model) and **outside the system** (Technology, Human, Operational, External). Four inside, four outside. That's the A I Risk Periodic Table.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "Can you show me how to actually classify a risk? Walk me through an example."
> **Purpose:** Worked example of classifying a real A I risk.
> **Duration:** ~2 min

Let's walk through one together. Here's a scenario:

*A state government health department deploys an A I system to prioritise patient waitlists for public hospital beds. Six months later, a journalist discovers that patients in rural districts are consistently placed lower on the waitlist than urban patients — not because of medical need, but because the A I was trained on data from urban hospitals only. No governance body had reviewed the model for rural applicability before deployment.*

Step 1: **Identify the category.** Which risk category does this fall into? Let's check each:

- Is it Strategic? No — the business model isn't at risk.
- Is it Governance? Partially — there was no review before deployment. But the root cause isn't a governance structure failure.
- Is it Data? Yes — the training data didn't represent the full population. This is a **Training-Production Drift** risk (R-C3-S2). The model was trained on urban data but deployed to serve rural populations too. The data distribution diverged.
- Is it Model? Yes — the model produces systematically different outcomes for different groups. This is **Demographic Bias** (R-C4-S3).

Step 2: **Identify severity.** How bad is this? Patients in rural areas are being deprioritised for hospital beds based on a systemic bias. This could lead to worsened health outcomes. That's **High to Critical** severity.

Step 3: **Identify the governance response.** What would have prevented this? Pre-deployment bias testing across demographic groups. Representative training data validation. A governance review that specifically checked rural applicability. Post-deployment monitoring for disparate outcomes.

So the classification would be: **R-C3-S2 (Training-Production Drift) at High severity, with a secondary R-C4-S3 (Demographic Bias) at High severity.** And the governance response is data representativeness validation and post-deployment demographic monitoring.

That's how a governance practitioner thinks. Not *"the A I was biased."* But *"the specific risk is training-production drift, which manifested as demographic bias, at high severity, and the governance response is X, Y, and Z."* That precision is what the A I Risk Periodic Table gives you.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Why are there so many categories? Isn't it just hallucination and bias?" | After Opening — before "What Is the A I Risk Periodic Table?" | Alt 1: Analogy |
| 2 | "How do I keep track of all these categories? Is there an easier way to remember them?" | After Category 2 — before Category 3 | Alt 2: ELI5 |
| 3 | "Can you show me how to actually classify a risk? Walk me through an example." | After Category 4 — before Closing | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Initial draft | Arena Agent |
