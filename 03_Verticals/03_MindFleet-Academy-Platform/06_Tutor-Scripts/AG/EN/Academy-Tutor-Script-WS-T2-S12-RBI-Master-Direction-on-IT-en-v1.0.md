---
title: WS-T2-S12 — RBI Master Direction on IT — Tutor Script
lesson_id: WS-T2-S12
tier: 2
sequence: 12
language: en
version: v1.0
status: draft
tutor_style: conversational
source_content: Supabase lessons table (module_id: 63279157-37c2-4475-8f90-56b3b439d7aa, sequence: 12)
source_vault: 03_Verticals/02_MindFleet-Academy/06_Delivery-Toolkit/Tier2/ws-t2-s12-lesson.md
estimated_audio_duration: 13 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
---

# Tutor Script — WS-T2-S12: RBI Master Direction on IT

> **What this script does:** Voice tutor teaching Tier 2 Session 12 — the RBI Master Direction on Information Technology, the financial sector's IT governance requirements and their implications for AI systems.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points.

---

## MAIN SCRIPT

### Opening — The Financial Sector's IT Governance Foundation

Session 11 taught the DPDP Act — India's data protection law. Now you go deep on the financial sector's IT governance requirements: the RBI Master Direction on Information Technology. This is the regulatory foundation that every Indian bank and financial institution must comply with — and it has direct implications for AI systems deployed in the financial sector.

The RBI Master Direction on IT was issued to consolidate and strengthen IT governance across the banking sector. It applies to all banks and financial institutions regulated by the RBI. For AI systems, it means: every AI system deployed by a bank must be integrated into the bank's IT governance framework, must meet cybersecurity standards, and must have business continuity plans.

### The Master Direction's Core Requirements

The Master Direction covers several key areas:

**IT Governance Framework:** Banks must establish an IT governance framework with clear accountability. The Board of Directors is responsible for IT governance. The CEO and CTO are accountable for implementation. An IT Governance Committee oversees IT strategy and risk management.

**Risk Management:** Banks must maintain a comprehensive IT risk management framework. This includes risk identification, assessment, mitigation, and monitoring. For AI systems, this means: AI risks must be identified and assessed using the Periodic Table, mitigated using the Governance Cycle, and monitored through the Protocol Stack.

**Cybersecurity:** Banks must implement robust cybersecurity measures. This includes network security, application security, data security, and security operations. For AI systems, this means: the AI system's data pipelines must be secured, the model's outputs must be validated, and the system must be protected against adversarial attacks.

**Business Continuity Planning:** Banks must maintain business continuity plans for IT systems. This includes disaster recovery, backup and restoration, and incident response. For AI systems, this means: if the AI system fails, the bank must be able to continue operations — either through manual processes or through a fallback system.

**Outsourcing and Vendor Management:** Banks must manage IT outsourcing risks. This includes vendor due diligence, contractual safeguards, and ongoing monitoring. For AI systems, this means: if the AI system is provided by a third-party vendor, the bank must ensure the vendor meets the Master Direction's requirements.

**Data Governance:** Banks must maintain data governance policies. This includes data quality, data security, data privacy, and data lifecycle management. For AI systems, this means: the eight pillars of data governance (from Session 10) must be implemented.

### The Master Direction and AI Systems

The Master Direction doesn't specifically mention AI — it was written before AI governance became a priority. But its requirements apply to AI systems through their IT infrastructure:

**AI as IT Asset:** The AI system is an IT asset. It must be inventoried, risk-assessed, and governed like any other IT system. The bank's IT governance framework must cover the AI system.

**AI Data Pipelines:** The AI system's data pipelines are IT systems. They must meet cybersecurity standards. Data must be encrypted, access must be controlled, and breaches must be detected.

**AI Model Risk:** The AI model is a source of IT risk. Model failures, bias, and drift are IT risks that must be managed. The bank's risk management framework must cover AI model risk.

**AI Business Continuity:** The AI system's failure is an IT disruption. The bank must have a business continuity plan for AI system failures — how to continue operations if the AI system goes down.

**AI Vendor Risk:** If the AI system is provided by a third-party vendor, the bank must manage vendor risk. The vendor must meet the Master Direction's requirements for IT governance, cybersecurity, and data protection.

[BRANCH: "What if a bank uses an AI system developed in-house? Does the Master Direction still apply?"]
→ Alternative 1: Analogy

### Enterprise Case Study — NBFC AI Governance

A ₹480 crore Indian NBFC deployed an AI credit scoring system. The NBFC had to comply with the RBI Master Direction on IT:

**IT Governance Framework:** The NBFC's Board approved an IT governance policy. The CTO was assigned accountability for IT governance. An IT Governance Committee was established — including the CTO, CFO, and a risk management representative — to oversee IT strategy and risk management.

**Risk Management:** The AI credit scoring system was risk-assessed using the Periodic Table. G-1 (Biased Adjudication, S4) and H-3 (Human Oversight Ineffectiveness, S4) were identified as the primary risks. The Governance Cycle was implemented — every AI credit decision flowed through Draft, Approve, Execute & Monitor, Audit, and Learn.

**Cybersecurity:** The AI system's data pipelines were secured — encryption at rest and in transit, access controls, network security. The model's outputs were validated — no sensitive information could leak through AI recommendations. The system was protected against adversarial attacks — prompt injection attempts were detected and blocked.

**Business Continuity Planning:** A business continuity plan was developed — if the AI system failed, loan officers would revert to manual credit scoring using traditional methods. The plan was tested quarterly.

**Vendor Management:** The NBFC's AI platform vendor was subject to due diligence — the vendor's IT governance, cybersecurity, and data protection practices were audited. Contractual safeguards were implemented — the vendor was required to maintain the Master Direction's standards.

**Data Governance:** The eight pillars of data governance were implemented. Data quality, security, privacy, lifecycle, ownership, lineage, framework, and compliance were all addressed.

The result: the NBFC was RBI Master Direction compliant. When RBI conducted its annual inspection, the NBFC could demonstrate complete IT governance — including the AI system's integration into the IT governance framework.

[BRANCH: "How does the RBI Master Direction compare to the EU AI Act? Which is stricter?"]
→ Alternative 2: ELI5

### RBI Digital Lending Guidelines — Additional AI Requirements

The RBI has also issued Digital Lending Guidelines that apply specifically to digital lenders, including fintech companies. These guidelines have specific AI-related requirements:

**Transparency in Lending Algorithms:** The AI system's decision-making process must be transparent to borrowers. If the AI denies a loan, the borrower must receive an explanation of why — what factors influenced the decision.

**Prohibition of Unfair Practices:** The AI system must not engage in unfair practices — discriminatory lending, predatory pricing, or misleading borrowers. This maps to Periodic Table G-1 (Biased Adjudication, S4).

**Human Oversight:** The AI system must be subject to human oversight. All credit decisions must have a human review gate — the AI recommends, but a human approves. This maps to TAP tiered authority and the Governance Cycle's Approve stage.

**Algorithmic Accountability:** The lender is accountable for the AI system's decisions. If the AI system makes discriminatory decisions, the lender is responsible — not the AI vendor, not the algorithm, but the lender.

### RBI Master Direction and the Quintuple Framework

The Master Direction's requirements map cleanly to the Quintuple framework:

**Master Direction Requirements → Quintuple Implementation**
- IT Governance Framework → Governance Cycle Stage 1 (Draft) prerequisites + Data Governance Pillar 7 (Framework)
- Risk Management → Periodic Table risk classification + Governance Cycle Stages 1–2 (Draft, Approve)
- Cybersecurity → Data Governance Pillar 2 (Security) + Protocol Stack validation
- Business Continuity Planning → Governance Cycle Stage 3 (Execute & Monitor) + fallback procedures
- Outsourcing and Vendor Management → Protocol Stack governance boundary + vendor due diligence
- Data Governance → Eight Pillars of Data Governance (Session 10)

[BRANCH: "Can you give a concrete example of how business continuity planning works for an AI system?"]
→ Alternative 3: Examples

### Capstone Contribution — V1 RBI Master Direction Compliance Assessment

This session contributes to your V1 AI Risk Register initial draft capstone artefact. The V1 artefact requires your RBI Master Direction compliance assessment for your chosen deployment context (if in the financial sector).

Today's Hour 3 work: create your RBI Master Direction compliance assessment. For each of the six core requirements, assess your deployment's current state. Then identify the three highest-priority gaps and specify the remediation plan.

### Closing — What to Think About Before Session 13

Session 13 teaches the IRDAI Information and Cyber Security Guidelines — the insurance sector's IT governance requirements.

Three questions for your comprehension:

1. Why does the RBI Master Direction apply to AI systems even though it doesn't specifically mention AI?
2. How does the RBI Digital Lending Guidelines' transparency requirement map to the Protocol Stack's output validation?
3. Why is algorithmic accountability a key principle in the RBI's AI governance approach?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "What if a bank uses an AI system developed in-house? Does the Master Direction still apply?"
> **Purpose:** Explain why internal AI systems are subject to the same governance.
> **Duration:** ~2 min

Think of it like building a house. If you build your own house, you still need to follow the building code. The code doesn't say "this applies only to houses built by contractors." It applies to every house — whether you build it yourself or hire someone.

The RBI Master Direction works the same way. It doesn't say "this applies only to vendor-provided IT systems." It applies to all IT systems — whether they're developed in-house, purchased from a vendor, or open-source.

The reason is simple: risk doesn't care about who built the system. A biased AI credit scoring model is a risk whether it was developed by a third-party vendor or by the bank's own data science team. The risk is the same — discriminatory lending, regulatory violation, reputational damage. The governance must be the same.

If anything, in-house AI systems require MORE governance attention, because:
- The bank has full responsibility — there's no vendor to share accountability with.
- The bank's own staff might not have expertise in AI governance — the vendor might have more experience.
- In-house systems are harder to audit independently — the people who built the system are also the people who would audit it.

The Master Direction's requirements ensure that regardless of how the AI system was developed, it meets the same governance standards. The Tier 2 graduate's discipline: in-house or vendor, the governance requirements are the same. The Quintuple framework applies to both.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "How does the RBI Master Direction compare to the EU AI Act? Which is stricter?"
> **Purpose:** Compare India's sectoral approach with EU's comprehensive approach.
> **Duration:** ~2 min

Okay, think of it like two different school systems. The EU AI Act is like a national curriculum — one set of rules for every school, covering every subject. The RBI Master Direction is like a subject-specific curriculum — detailed rules for math, but the English rules are different, and the science rules are different.

Which is stricter? It depends on what you're studying.

For financial sector AI systems, the RBI Master Direction is actually quite strict — it has specific requirements for transparency, human oversight, algorithmic accountability, and data governance that are comparable to the EU AI Act's high-risk requirements.

For non-financial sector AI systems, the RBI Master Direction doesn't apply — it's only for banks and financial institutions. The EU AI Act, being comprehensive, applies to all sectors.

Here's the key difference:
- The EU AI Act is **broad** — it covers every AI system in every sector. But for any specific sector, its requirements might be less detailed than a sector-specific regulation.
- The RBI Master Direction is **narrow** — it only covers financial sector IT systems. But for financial AI systems, its requirements are detailed and specific.

If you're deploying AI in Indian financial services, you need to comply with the RBI Master Direction. It's the strictest framework for your context — even stricter than the EU AI Act in some areas (like human oversight requirements for credit decisions).

If you're deploying AI in Indian non-financial services, the RBI Master Direction doesn't apply. You need to comply with the DPDP Act, MeitY advisories, and sector-specific regulations.

The Tier 2 graduate's discipline: don't ask "which is stricter?" Ask "which applies to my context?" In financial services, the RBI Master Direction is the governing framework. In other sectors, different regulations apply. The Quintuple framework is the unifying tool — it provides the operational architecture that satisfies regulatory requirements across all sectors.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "Can you give a concrete example of how business continuity planning works for an AI system?"
> **Purpose:** Concrete walkthrough of AI business continuity planning.
> **Duration:** ~2 min

Let's walk through a specific example. A bank deploys an AI credit scoring system. The system processes 10,000 loan applications per day. Here's how business continuity planning works:

**Scenario 1 — AI System Goes Down (System Failure)**
The AI credit scoring system crashes — the model server goes down, or the data pipeline fails.

Business continuity plan:
- Within 5 minutes: The system's monitoring detects the failure and alerts the IT operations team.
- Within 15 minutes: Loan officers are notified — "AI credit scoring is unavailable. Switch to manual credit scoring process."
- Within 30 minutes: Loan officers begin using manual credit scoring — traditional credit bureau reports, income verification, employment verification. The process is slower but functional.
- Within 4 hours: The IT team diagnoses and fixes the failure. The AI system is restored.
- Within 24 hours: Loan officers revert to AI credit scoring. Applications processed during the outage are re-evaluated using the AI system.

**Scenario 2 — AI System Becomes Biased (Model Drift)**
The AI system's accuracy degrades over time — it starts making biased decisions due to data drift.

Business continuity plan:
- Within 1 hour: The system's monitoring detects bias metrics exceeding the threshold. The system is flagged for review.
- Within 4 hours: The model is rolled back to the previous version (which had acceptable bias metrics). Loan officers are notified.
- Within 24 hours: The model team investigates the drift, identifies the cause, and trains a corrected model.
- Within 72 hours: The corrected model is deployed. Bias metrics are back within acceptable range.

**Scenario 3 — AI System Compromised (Adversarial Attack)**
A threat actor attempts to manipulate the AI system through prompt injection or data poisoning.

Business continuity plan:
- Within 15 minutes: The system's security monitoring detects anomalous input patterns. The system is flagged.
- Within 1 hour: The suspected attack vectors are isolated. The AI system continues operating but with additional validation layers.
- Within 24 hours: The security team investigates, identifies the attack vectors, and implements fixes.
- Within 72 hours: The system is fully secured. Normal operations resume.

**Scenario 4 — AI Vendor Bankruptcy (Vendor Failure)**
The AI platform vendor goes bankrupt and can no longer provide support.

Business continuity plan:
- Within 30 days: The bank migrates to an alternative AI platform (identified and pre-negotiated as part of vendor management).
- Within 90 days: The bank's data science team retrains the model on the new platform.
- Within 180 days: Full migration complete. The bank operates independently of the failed vendor.

In all scenarios, the bank continues operations — not because the AI system is perfect, but because the business continuity plan ensures that the bank can function regardless of AI system status. This is the RBI Master Direction's requirement: IT systems, including AI systems, must have business continuity plans.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What if a bank uses an AI system developed in-house? Does the Master Direction still apply?" | After "Master Direction and AI Systems" — before "Enterprise Case Study" | Alt 1: Analogy |
| 2 | "How does the RBI Master Direction compare to the EU AI Act? Which is stricter?" | After "Enterprise Case Study" — before "RBI Digital Lending Guidelines" | Alt 2: ELI5 |
| 3 | "Can you give a concrete example of how business continuity planning works for an AI system?" | After "RBI Master Direction and the Quintuple Framework" — before "Capstone Contribution" | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Initial draft | Arena Agent |
