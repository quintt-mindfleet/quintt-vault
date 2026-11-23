---
title: WS-T2-S11 — DPDPA 2023 — Tutor Script
lesson_id: WS-T2-S11
tier: 2
sequence: 11
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: Supabase lessons table (module_id: 63279157-37c2-4475-8f90-56b3b439d7aa, sequence: 11)
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/06_Delivery-Toolkit/Tier2/ws-t2-s11-lesson.md
estimated_audio_duration: 13 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — WS-T2-S11: D P D P Act 2023

> **What this script does:** Voice tutor teaching Tier 2 Session 11 — the Digital Personal Data Protection Act 2023, India's data protection law and its implications for A I systems.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points.

---

## MAIN SCRIPT

### Opening — India's Data Protection Law

Session 10 taught the eight pillars of data governance. Now you go deep on one of the most important compliance pillars: the Digital Personal Data Protection Act 2023 — the D P D P Act. This is India's data protection law, and it governs how A I systems process personal data.

The D P D P Act was enacted on 11 August 2023. It establishes a framework for the protection of personal data — the data that identifies an individual. It's not an A I law, but it governs A I systems through their data pipelines. Every A I system that processes personal data — and that's most A I systems — must comply with the D P D P Act.

### The D P D P Act's Core Principles

The D P D P Act establishes seven core principles:

**1. Consent:** Personal data can only be processed with the consent of the individual (the "Data Principal"). Consent must be free, specific, informed, unconditional, and unambiguous.

**2. Purpose Limitation:** Data can only be processed for the purpose it was collected for. If you collected data for credit scoring, you can't use it for marketing.

**3. Data Minimisation:** Only data necessary for the stated purpose can be collected. If credit scoring requires income and credit history, you can't collect the individual's medical records.

**4. Data Accuracy:** Data must be accurate and complete. Inaccurate data can lead to incorrect A I decisions.

**5. Data Retention Limitation:** Data can only be retained for as long as necessary for the stated purpose. After that, it must be deleted or anonymised.

**6. Security Safeguards:** Data must be protected using appropriate security measures. Breaches must be notified.

**7. Accountability:** The entity processing personal data (the "Data Fiduciary") is accountable for compliance. The Data Fiduciary must designate a Data Protection Officer in certain cases.

### The D P D P Act and A I Systems

The D P D P Act doesn't directly regulate A I. It regulates data processing. But A I systems are data-intensive — they consume personal data as input, produce personal data as output, and maintain personal data in their training pipelines. The D P D P Act governs every stage:

**Training Data:** The personal data used to train A I models must be processed with consent. If the training data contains personal data without consent — customer names, email addresses, purchase history — the A I system's training violates the D P D P Act.

**Input Data:** The personal data the A I system receives as input must be processed with consent and purpose limitation. An A I credit scoring system that receives income and credit history data must have obtained consent for that specific purpose.

**Output Data:** The A I system's output may contain personal data. If the A I system generates personalised recommendations that include personal data, the output processing must comply with the D P D P Act.

**Model Memory:** A I systems that maintain "memory" of personal data — conversation history, preference data, behavioural patterns — must comply with the D P D P Act's retention limitation. If the system retains personal data longer than necessary, it violates the Act.

### The D P D P Act's Extraterritorial Reach

Like the E U A I Act, the D P D P Act has extraterritorial provisions. It applies to:
1. Processing of personal data within India
2. Processing of personal data outside India if it's offered to Indian data principals

This means an A I system developed outside India — say, in Singapore or the US — that processes personal data of Indian customers must comply with the D P D P Act. The Act follows the data, not the organisation.

[BRANCH: "How does the D P D P Act compare to GDPR? Are they the same?"]
→ Alternative 1: Analogy

### Enterprise Case Study — NBFC A I Compliance

A 480 crore rupees Indian NBFC deployed an A I credit scoring system. The NBFC had to comply with the D P D P Act at every stage:

**Consent:** Borrowers consented to the processing of their personal data (income, credit history, employment details) for the specific purpose of credit scoring. Consent was obtained through a clear, informed consent form — not buried in terms and conditions.

**Purpose Limitation:** The NBFC used borrower data only for credit scoring. It did not use the data for marketing, cross-selling, or other purposes. The NBFC maintained separate data pipelines for credit scoring and marketing — the data was not shared across purposes.

**Data Minimisation:** The NBFC collected only the data necessary for credit scoring. It did not collect medical records, political opinions, or other data not relevant to credit assessment.

**Data Accuracy:** The NBFC validated the accuracy of borrower data before using it for credit scoring. If the credit bureau report showed incorrect information, the NBFC provided a mechanism for the borrower to correct it.

**Retention Limitation:** Borrower data was retained for seven years (regulatory requirement under R B I guidelines), then securely destroyed. Training data was versioned — each model version used a specific data snapshot, and outdated data was destroyed.

**Security Safeguards:** Borrower data was encrypted at rest and in transit. Access controls were implemented. Breaches were notified to the Data Protection Board within 72 hours.

**Accountability:** The NBFC designated a Data Protection Officer. The DPO was responsible for ensuring D P D P Act compliance across all data processing activities.

The result: the NBFC was D P D P Act compliant from day one. When the Data Protection Board conducted its first audit, the NBFC could demonstrate complete compliance — consent management, purpose limitation, data minimisation, accuracy, retention, security, and accountability.

[BRANCH: "What happens if an organisation doesn't comply with the D P D P Act?"]
→ Alternative 2: ELI5

### D P D P Act and the Quintuple Framework

The D P D P Act's requirements map cleanly to the Quintuple framework:

**D P D P Act Principles → Quintuple Implementation**
- Consent → Protocol Stack input validation + Data Governance Pillar 3 (Privacy)
- Purpose Limitation → Governance Cycle Stage 1 (Draft) purpose specification + Data Governance Pillar 7 (Framework)
- Data Minimisation → Data Governance Pillar 4 (Lifecycle) + Data Governance Pillar 3 (Privacy)
- Data Accuracy → Data Governance Pillar 1 (Quality) + Periodic Table M-3 (Data Drift)
- Retention Limitation → Data Governance Pillar 4 (Lifecycle) + Governance Cycle Stage 5 (Learn)
- Security Safeguards → Data Governance Pillar 2 (Security) + Periodic Table G-5 (Unauthorised Access)
- Accountability → Data Governance Pillar 5 (Ownership) + Governance Cycle Stage 4 (Audit)

[BRANCH: "Can you give a concrete example of how consent works in an A I system?"]
→ Alternative 3: Examples

### The D P D P Act's Implementation — Rules and Regulations

The D P D P Act's rules are being finalised by the government. When the rules are issued, they will create specific obligations:

- **Consent Management:** Rules for how consent must be obtained, recorded, and managed.
- **Data Principal Rights:** Rules for individual rights — access, correction, deletion, grievance redressal.
- **Data Fiduciary Obligations:** Rules for Data Fiduciary responsibilities — DPO designation, breach notification, audit.
- **Significant Data Fiduciary:** Additional obligations for entities processing large volumes of personal data — independent audit, data localisation.
- **Data Protection Board:** Establishment and powers of the Data Protection Board.

The Tier 2 graduate should monitor the rule-making process — the Act provides the framework, but the rules provide the operational detail. The Quintuple framework is designed to be compliant with both the Act and the rules once they're issued.

### Capstone Contribution — V1 D P D P Act Compliance Assessment

This session contributes to your V1 A I Risk Register initial draft capstone artefact. The V1 artefact requires your D P D P Act compliance assessment for your chosen deployment context.

Today's Hour 3 work: create your D P D P Act compliance assessment. For each of the seven core principles, assess your deployment's current state. Then identify the three highest-priority D P D P Act compliance gaps and specify the remediation plan.

### Closing — What to Think About Before Session 12

Session 12 teaches the R B I Master Direction on IT — the financial sector's IT governance requirements.

Three questions for your comprehension:

1. Why does the D P D P Act govern A I systems through their data pipelines rather than directly regulating A I?
2. How does consent under the D P D P Act differ from consent under GDPR?
3. Why does the D P D P Act's extraterritorial reach matter for A I deployments?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "How does the D P D P Act compare to GDPR? Are they the same?"
> **Purpose:** Compare India's D P D P Act with EU's GDPR.
> **Duration:** ~2 min

Think of it like two different driving licences. Both GDPR and the D P D P Act allow you to drive — they both let you process personal data. But they have different rules, different tests, and different requirements.

Both frameworks share the same core principles: consent, purpose limitation, data minimisation, accuracy, retention limitation, security, and accountability. They're both built on the same foundation — the idea that individuals have rights over their personal data.

But the details differ:

**Consent:** GDPR requires explicit, informed consent for each specific purpose. D P D P Act allows consent to be implied in certain contexts — for example, when the data principal voluntarily provides data for a stated purpose. GDPR is stricter on consent.

**Data Localisation:** D P D P Act doesn't mandate data localisation for most categories. GDPR doesn't mandate localisation either, but it restricts data transfers outside the EU through adequacy decisions and standard contractual clauses. D P D P Act is more flexible on cross-border data flows.

**Penalties:** GDPR fines can reach €20 million or 4% of global turnover. D P D P Act fines are lower — up to ₹250 crore (approximately €27 million) for significant breaches. The penalty structures are different.

**Enforcement:** GDPR is enforced by national Data Protection Authorities. D P D P Act is enforced by a central Data Protection Board. The enforcement structures are different.

**Right to erasure:** GDPR has a well-established right to erasure (Article 17). D P D P Act has a right to erasure but with more exceptions — for example, if retention is required by law.

The practical implication: if you're operating in both EU and India, you need to comply with both GDPR and the D P D P Act. The Quintuple framework's data governance pillars are designed to satisfy both — consent management that meets GDPR's stricter standard satisfies D P D P Act's requirements, and security safeguards that meet GDPR's standards exceed D P D P Act's minimums.

The Tier 2 graduate's discipline: implement to the stricter standard. If you implement GDPR-compliant consent management, you're D P D P Act compliant. If you implement D P D P Act-compliant security, you might not be GDPR compliant. Implement to the stricter standard and satisfy both.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "What happens if an organisation doesn't comply with the D P D P Act?"
> **Purpose:** Explain consequences of D P D P Act non-compliance.
> **Duration:** ~2 min

Okay, think of it like a speeding ticket. If you speed, you get a fine. If you keep speeding, you lose your license. If you're caught speeding while drunk, it's much worse.

The D P D P Act works the same way:

**Minor violations** — like not having a clear consent mechanism — get you a fine. The fine can go up to ₹50 crore (about €5 million).

**Moderate violations** — like not having proper security safeguards, or not notifying a breach — get you a bigger fine. Up to ₹150 crore (about €16 million).

**Serious violations** — like processing personal data without consent, or failing to delete data after the retention period — get you the biggest fine. Up to ₹250 crore (about €27 million).

But fines are just the start. Non-compliance also means:
- Your customers lose trust — they don't want to give you their data if they know you'll mishandle it.
- Your reputation suffers — negative media coverage of a data breach can destroy customer relationships.
- Your partners may terminate contracts — vendors and partners don't want to be associated with non-compliant organisations.
- You may face legal action — individuals whose data was mishandled can file complaints with the Data Protection Board.

The real cost isn't the fine. It's the lost trust, the lost customers, and the lost reputation. For most organisations, that's far more expensive than any fine.

That's why the D P D P Act matters — not because the fines are devastating, but because compliance is the cost of doing business in a world where customers expect their data to be protected.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "Can you give a concrete example of how consent works in an A I system?"
> **Purpose:** Concrete walkthrough of consent management in A I.
> **Duration:** ~2 min

Let's walk through a specific example. A healthcare A I system provides personalised health recommendations — analysing patient data to suggest lifestyle changes, medication adherence tips, and preventive care reminders.

**Step 1 — What data is collected?**
- Demographic data: age, gender, location
- Health data: medical history, medication list, lab results
- Behavioural data: exercise habits, diet logs, sleep patterns
- Device data: from wearable devices (heart rate, steps, sleep quality)

**Step 2 — What consent is needed?**
Each category of data requires specific consent:
- Demographic data: General consent — collected during patient registration.
- Health data: Specific consent — obtained during the first A I consultation. The patient is informed that their medical history will be processed by the A I system for health recommendations.
- Behavioural data: Specific consent — obtained when the patient starts using the behavioural tracking feature. The patient is informed that their exercise, diet, and sleep data will be processed for personalised recommendations.
- Device data: Specific consent — obtained when the patient connects their wearable device. The patient is informed that device data will be processed for health monitoring.

**Step 3 — How is consent recorded?**
Consent is recorded in a consent management system:
- Each consent is logged with: what data, what purpose, when obtained, from whom, in what format.
- The patient can view their consent history at any time.
- The patient can withdraw consent at any time — and when they do, the data is deleted or anonymised.

**Step 4 — How does consent constrain the A I system?**
The A I system's data access is constrained by consent:
- The A I system can only access data for which consent has been obtained.
- If a patient withdraws consent for behavioural data, the A I system stops using that data for recommendations.
- If a patient withdraws consent for health data, the A I system stops providing health recommendations — it can still provide general wellness information, but not personalised health advice.

**Step 5 — How is consent audited?**
The consent management system provides an audit trail:
- For each A I recommendation, the system can trace which data was used.
- For each data point used, the system can verify that consent was obtained.
- If an audit occurs, the system can demonstrate that all processed data had valid consent.

This is consent management in practice — not just a legal formality, but an operational mechanism that constrains A I system behaviour and enables audit compliance.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "How does the D P D P Act compare to GDPR? Are they the same?" | After "Extraterritorial Reach" — before "Enterprise Case Study" | Alt 1: Analogy |
| 2 | "What happens if an organisation doesn't comply with the D P D P Act?" | After "Enterprise Case Study" — before "D P D P Act and the Quintuple Framework" | Alt 2: ELI5 |
| 3 | "Can you give a concrete example of how consent works in an A I system?" | After "D P D P Act and the Quintuple Framework" — before "Implementation — Rules and Regulations" | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Initial draft | Arena Agent |
