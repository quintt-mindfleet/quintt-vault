---
title: WS-T2-S07 — EU AI Act — Tutor Script
lesson_id: WS-T2-S07
tier: 2
sequence: 7
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: Supabase lessons table (module_id: 63279157-37c2-4475-8f90-56b3b439d7aa, sequence: 7)
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/06_Delivery-Toolkit/Tier2/ws-t2-s07-lesson.md
estimated_audio_duration: 13 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — WS-T2-S07: E U A I Act

> **What this script does:** Voice tutor teaching Tier 2 Session 7 — the E U A I Act's risk tiers, obligations, and global impact, connecting N I S T A I RMF and the Quintuple framework to EU legal obligations.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points.

---

## MAIN SCRIPT

### Opening — The Law That Changed Everything

The E U A I Act, published in the Official Journal on 12 July 2024, is the world's first comprehensive legal framework for artificial intelligence. It didn't just create rules — it changed how every organisation worldwide thinks about A I risk.

Before the E U A I Act, A I governance was voluntary. Organisations adopted frameworks like N I S T A I RMF because it was good practice. After the E U A I Act, A I governance became a legal obligation for anyone operating in the European Union or selling A I systems into it.

The Act's impact is global. An Indian NBFC doesn't operate in the EU. But if it uses an A I system developed by a European company, or if its A I system is sold to EU customers, or if its A I decisions affect EU residents — the E U A I Act applies. The Act's extraterritorial reach means no organisation is truly outside its scope.

### The Three-Tier Risk Classification

The E U A I Act classifies A I systems into four risk categories, with three tiers carrying specific obligations:

**Unacceptable Risk — Prohibited**
A I systems deemed to pose a clear threat to safety, livelihoods, and rights are prohibited. This includes:
- Social scoring by governments
- Real-time remote biometric identification in publicly accessible spaces
- Predictive policing based solely on profiling
- Manipulation of people using exploitative techniques

These systems are not "regulated" — they are illegal. Period.

**High Risk — Regulated**
A I systems classified as high-risk must comply with strict obligations before deployment. These include:
- Risk management system
- Data governance
- Transparency
- Human oversight
- Accuracy, robustness, and cybersecurity
- Conformity assessment
- Registration in the EU database

High-risk categories include: A I used in employment decisions, credit scoring, essential services (credit, insurance, healthcare), law enforcement, and critical infrastructure.

**Limited Risk — Transparency Obligations**
A I systems with limited risk must comply with transparency obligations — users must know they're interacting with A I. This includes chatbots, deepfakes, and emotion recognition systems.

**Minimal Risk — No Specific Obligations**
A I systems with minimal risk have no specific obligations under the Act. This includes most A I applications — spam filters, A I-assisted games, and similar.

### The High-Risk Obligations — Six Core Requirements

For high-risk A I systems, the E U A I Act specifies six core obligations:

**Risk Management System** — The provider must establish, implement, document, and maintain a risk management system throughout the A I system's lifecycle. This maps directly to N I S T A I RMF's MAP and MEASURE functions.

**Data Governance** — Training, validation, and testing datasets must meet quality criteria. They must be relevant, representative, error-free, and complete. This maps to the Periodic Table's M-2 (Training Data Poisoning) and M-3 (Data Drift) risks.

**Transparency** — The A I system must be designed so that its operation is sufficiently transparent for users to interpret its output correctly. This includes clear information about the system's capabilities, limitations, and intended purpose.

**Human Oversight** — The A I system must be designed to allow effective human oversight. Humans must be able to understand the system's output, override or disregard it, and interrupt the system through a stop button or similar procedure. This maps to the Governance Cycle's Approve and Execute & Monitor stages.

**Accuracy, Robustness, and Cybersecurity** — The A I system must achieve appropriate levels of accuracy, robustness, and cybersecurity. This maps to O W A S P's LLM02, LLM05, and LLM08.

**Conformity Assessment** — Before placing a high-risk A I system on the market, the provider must carry out a conformity assessment procedure. This includes CE marking, technical documentation, and registration in the EU database.

[BRANCH: "How does the E U A I Act's human oversight requirement map to TAP tiered authority?"]
→ Alternative 1: Analogy

### Global Impact — Extraterritorial Reach

The E U A I Act's extraterritorial provisions mean it applies to:
1. Providers placing A I systems on the EU market (regardless of where the provider is established)
2. Deployers of A I systems located in the EU
3. Providers and deployers outside the EU if the A I system's output is used in the EU

This creates a de facto global standard. An Indian NBFC developing an A I credit scoring system for Indian customers may not be legally bound by the E U A I Act. But if the NBFC's A I vendor is European, or if the NBFC exports financial services to EU customers, or if the NBFC's A I decisions affect EU residents — the E U A I Act applies.

The Act also creates a conformity assessment requirement that essentially mandates N I S T A I RMF alignment. To certify an A I system as E U A I Act compliant, you must demonstrate a risk management system (N I S T MAP), data governance (N I S T MAP), transparency (N I S T MEASURE), human oversight (N I S T MANAGE), and accuracy (N I S T MEASURE). N I S T A I RMF is not required by the E U A I Act — but it's the most practical roadmap to compliance.

### Enterprise Case Study — NBFC A I Credit Scoring

A 480 crore rupees Indian NBFC deployed an A I credit scoring system. Even though the NBFC operates entirely in India, it implemented E U A I Act alignment for three reasons:

1. **Vendor compliance:** The NBFC's A I platform vendor was European. The vendor required the NBFC to demonstrate E U A I Act alignment as a contractual condition.
2. **Investor expectations:** The NBFC's investors included European firms. They required A I governance alignment with EU standards as an investment condition.
3. **Best practice:** The NBFC's leadership recognised that E U A I Act alignment was the most comprehensive governance framework available — even for Indian operations.

The NBFC's E U A I Act alignment process:

**Risk classification:** The A I credit scoring system was classified as high-risk (credit scoring is explicitly listed in the Act's Annex III).

**Risk management system:** The NBFC implemented N I S T A I RMF's MAP and MEASURE functions. The Periodic Table was used to classify risks. G-1 (Biased Adjudication, S4) and H-3 (Human Oversight Ineffectiveness, S4) were the primary risks.

**Data governance:** Training data was validated for representativeness. Demographic bias testing was added to the model evaluation. The data pipeline was audited for poisoning risks.

**Human oversight:** TAP tiered authority was implemented — the A I system could recommend credit decisions, but all decisions above ₹5 lakh required human approval. The A I system's recommendations included confidence levels, and loan officers were required to document their review.

**Conformity assessment:** The NBFC's A I vendor conducted the conformity assessment. The NBFC provided technical documentation, risk classification, and human oversight evidence.

The result: the NBFC achieved E U A I Act alignment without being legally required to — because it was the right thing to do, and because its stakeholders demanded it.

[BRANCH: "What happens if an organisation doesn't comply with the E U A I Act?"]
→ Alternative 2: ELI5

### E U A I Act and the Quintuple Framework

The E U A I Act's obligations map cleanly to the Quintuple framework:

**E U A I Act High-Risk Obligations → Quintuple Implementation**
- Risk Management System → Governance Cycle Stages 1–2 (Draft, Approve) + Periodic Table risk classification
- Data Governance → Periodic Table M-2, M-3 risks + cross-tenant isolation
- Transparency → Protocol Stack output validation + confidence representation
- Human Oversight → TAP tiered authority + Governance Cycle Stage 2 (Approve)
- Accuracy, Robustness, Cybersecurity → O W A S P vulnerability remediation + Periodic Table M-1, M-7 risks
- Conformity Assessment → Governance Cycle Stage 4 (Audit) + immutable audit trail

[BRANCH: "Can you give a concrete example of how the E U A I Act's human oversight requirement works?"]
→ Alternative 3: Examples

### Capstone Contribution — V1 E U A I Act Compliance Assessment

This session contributes to your V1 A I Risk Register initial draft capstone artefact. The V1 artefact requires your E U A I Act compliance assessment for your chosen deployment context.

Today's Hour 3 work: create your E U A I Act compliance assessment. First, classify your deployment under the E U A I Act's risk tiers. If high-risk, specify how your deployment meets each of the six core obligations. Then identify the three highest-priority gaps in your E U A I Act compliance.

### Closing — What to Think About Before Session 8

Session 8 teaches the Indian A I Governance Policy Framework — how India's regulatory landscape handles A I, and how it compares to the E U A I Act.

Three questions for your comprehension:

1. Why does the E U A I Act's extraterritorial reach make it a global standard?
2. How does the E U A I Act's high-risk classification compare to the Periodic Table's S4-S5 levels?
3. Why does E U A I Act compliance require N I S T A I RMF alignment?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "How does the E U A I Act's human oversight requirement map to TAP tiered authority?"
> **Purpose:** Explain the connection between legal obligation and technical implementation.
> **Duration:** ~2 min

Think of it like building a bridge. The E U A I Act says "you must have safety barriers on this bridge." That's the legal requirement. TAP tiered authority is like the engineering specification for those barriers — how high they should be, what materials they're made of, where they're placed, and how they work.

The E U A I Act's human oversight requirement is the legal obligation: high-risk A I systems must allow effective human oversight. Humans must be able to understand the output, override it, and stop the system.

TAP tiered authority is the technical implementation: it defines exactly what authority the A I system has, what actions require human approval, and how the delegation works. TAP creates graduated authority levels — Class 1 (low-risk, reversible) can be autonomous, Class 3 (high-risk, reversible) requires cross-persona approval, Class 4 (high-risk, irreversible) requires human approval, Class 5 (catastrophic) requires multi-party approval.

The connection: TAP implements the E U A I Act's human oversight requirement at the technical level. The Act says "humans must be able to override." TAP says "here's exactly when and how humans override — and here's the audit trail that proves the override happened."

Without TAP, the human oversight requirement is just a sentence in a legal document. With TAP, it's an operational mechanism with clear authority boundaries, escalation paths, and audit trails.

That's the pattern: the E U A I Act provides the legal obligation. The Quintuple framework — specifically TAP, the Governance Cycle, and the Protocol Stack — provides the technical implementation. The law says "what." The framework says "how."

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "What happens if an organisation doesn't comply with the E U A I Act?"
> **Purpose:** Explain the consequences of non-compliance in plain language.
> **Duration:** ~2 min

Okay, think of it like speeding. If you drive too fast, you get a fine. If you keep speeding, you lose your license. If you're caught speeding while drunk, it's much worse — bigger fine, longer license suspension, maybe jail.

The E U A I Act works the same way. If you don't comply:

**Minor violations** — like not labelling your A I chatbot as A I — get you a fine. The fine can be up to €7 million or 1% of your annual global turnover, whichever is higher.

**Moderate violations** — like not having proper human oversight for a high-risk A I system — get you a bigger fine. Up to €15 million or 3% of your annual global turnover.

**Serious violations** — like deploying a prohibited A I system (social scoring, manipulative A I) — get you the biggest fine. Up to €35 million or 7% of your annual global turnover. For a company with €1 billion in revenue, that's €70 million.

But fines are just the start. Non-compliance also means:
- Your A I system can't be sold in the EU — you lose that market.
- Your A I system can't be deployed in the EU — you lose that revenue.
- Your reputation suffers — customers and investors lose trust.
- Your partners and vendors may terminate contracts — they don't want to be associated with non-compliant A I.

The real cost isn't the fine. It's the lost market access, the lost revenue, and the lost trust. For most organisations, that's far more expensive than any fine.

That's why the E U A I Act is a global standard — not because everyone is afraid of the fines, but because everyone wants access to the EU market, and the only way to access it is to comply with the Act.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "Can you give a concrete example of how the E U A I Act's human oversight requirement works?"
> **Purpose:** Concrete walkthrough of human oversight implementation.
> **Duration:** ~2 min

Let's walk through a specific example. A European bank deploys an A I system for credit scoring — deciding whether to approve loans and at what interest rate. This is explicitly listed as high-risk under the E U A I Act.

**The human oversight requirement:** Humans must be able to understand the A I's output, override it, and stop the system.

**Here's how the bank implements it using TAP tiered authority:**

**Step 1 — Authority classification.** The A I credit scoring system is classified as Class 3 (high-risk, reversible). Loan approvals are reversible — if a loan is approved incorrectly, it can be recalled. But the risk is high because incorrect approvals can cause financial harm.

**Step 2 — TAP delegation.** The A I system can recommend loan decisions — approve, reject, or adjust interest rate. But it cannot execute the decision. All decisions above €50,000 require human approval. The loan officer reviews the A I's recommendation, sees the confidence level, and either approves, modifies, or rejects.

**Step 3 — Override mechanism.** The loan officer can override the A I's recommendation at any time. If the A I recommends approval but the officer sees something the A I missed — a red flag in the credit history — the officer can reject. The override is logged in the audit trail.

**Step 4 — Stop mechanism.** The system has a "kill switch" — a human can halt the entire A I credit scoring system if a pattern of incorrect decisions is detected. This is the "stop button" the E U A I Act requires.

**Step 5 — Understanding output.** The A I's recommendation includes not just "approve/reject" but also the factors that influenced the decision — income, credit history, employment stability. The officer can see why the A I made its recommendation, not just what it decided.

**Step 6 — Audit trail.** Every decision — A I recommendation, human override, final outcome — is logged in an immutable audit trail. If the bank is audited by EU regulators, it can demonstrate that human oversight was operational, effective, and documented.

This is how the E U A I Act's human oversight requirement works in practice — not as a legal abstraction, but as an operational mechanism implemented through TAP tiered authority, the Governance Cycle, and the Protocol Stack.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "How does the E U A I Act's human oversight requirement map to TAP tiered authority?" | After "High-Risk Obligations" — before "Global Impact" | Alt 1: Analogy |
| 2 | "What happens if an organisation doesn't comply with the E U A I Act?" | After "Enterprise Case Study" — before "E U A I Act and the Quintuple Framework" | Alt 2: ELI5 |
| 3 | "Can you give a concrete example of how the E U A I Act's human oversight requirement works?" | After "E U A I Act and the Quintuple Framework" — before "Capstone Contribution" | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Initial draft | Arena Agent |
