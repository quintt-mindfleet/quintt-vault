# WS-T1-S05 — Session 5 Facilitation Guide
## Data Governance in Practice

> **Session number:** 5 of 10
> **Duration:** 3 hours (180 minutes)
> **Horizon:** 2 — The Foundation
> **Primary chapter:** V3.1.1 Eight Pillars of Data Governance — Pillars 5–8 (Access Control, Metadata Management, Compliance Tracking, Audit Logs)
> **Tier 1 objective this session:** Students complete the Eight Pillars framework and can assess an organisation's full data governance maturity, connecting all eight pillars to the risk register they produced in S03
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-S05_Data-Governance-Practice.md`
> **Trainer prep:** Review S04 content. Students should enter S05 knowing Pillars 1–4. The maturity assessment in Activity 2 requires all eight pillars — prepare the full maturity framework.

---

## SESSION AT A GLANCE

| Item | Detail |
|---|---|
| Session title | Data Governance in Practice |
| Chapter source | V3.1.1 Eight Pillars (Pillars 5–8) |
| Materials | Slide deck S05, Exercise Sheet S05-A (Full Eight Pillars Maturity Assessment), attendance sheet, students' S03 risk registers |
| Quintuple connection | MindFleet's 71 Row-Level Security (RLS) policies are the operational implementation of Pillar 5 (Access Control). Pillar 8 (Audit Logs) is Layer 8 of MindFleet's 8-Layer Architecture — the governance visibility layer that makes the entire system auditable. |
| Key concept students leave with | The Eight Pillars form an integrated system — not a checklist. A gap in any one pillar creates vulnerabilities that propagate across the others. And Pillar 8 (Audit Logs) is the pillar that makes all other pillars verifiable. |

---

## SESSION OBJECTIVES

By end of session, students can:
1. Name and describe all eight pillars of data governance
2. Explain how Pillars 5–8 interact with Pillars 1–4
3. Assess an organisation's full data governance maturity using a structured 4-level scale
4. Connect their S03 risk register data risks to specific pillar gaps
5. Explain why Pillar 8 (Audit Logs) is the foundation of regulatory compliance

---

## TIME PLAN

| Block | Content | Duration |
|---|---|---|
| S04 Recap + S03 risk register bridge | | 15 min |
| Block 1 | Pillar 5 — Access Control | 20 min |
| Block 2 | Pillar 6 — Metadata Management | 15 min |
| Block 3 | Pillar 7 — Compliance Tracking | 20 min |
| Block 4 | Pillar 8 — Audit Logs | 25 min |
| Activity 1 | Risk register to pillar gap mapping | 20 min |
| Activity 2 | Full Eight Pillars maturity assessment | 30 min |
| Comprehension check + bridge | | 10 min |
| Buffer | | 25 min |
| **Total** | | **180 min** |

---

## S04 RECAP + RISK REGISTER BRIDGE (15 minutes)

Quick recall: ask students for the four S04 pillars by name. Take answers from the room — do not lecture.

Then: *"Before we add Pillars 5–8, let me connect where we've been to why this matters for your risk registers. Take out the risk register from Session 3."*

Ask: *"Find the data-related risks in your register. For each one — which of the four pillars from Session 4 would address it? Take 3 minutes."*

Take 2–3 examples from the room. Confirm connections. This activates the S03 artefact as a living reference — not a completed exercise.

---

## BLOCK 1 — Pillar 5: Access Control (20 minutes)

### Definition (5 min)

> *"Access Control is the governance architecture that ensures only authorised people — in authorised roles — can access specific data assets, at the appropriate level of access (read, write, modify, delete).*
>
> *Access control is the difference between 'our data is stored securely' and 'only the right people can see and use the right data.' Security (Pillar 4) keeps data safe from external threats. Access Control keeps data safe from internal misuse — which is statistically more common."*

### The AI-specific access challenge (8 min)

> *"Access control for AI systems creates a specific governance challenge: the AI model needs access to large volumes of data during training — data it would not need in production. A fraud detection model might need 5 years of transaction history to train on, but in production only needs real-time transaction data.*
>
> *Governance-grade access control for AI means: training access is time-limited, scope-limited, and logged. The AI model in production has the minimum access necessary to function. Every access decision by the AI is attributable — it accessed data X at time Y for purpose Z. This is the access control that makes AI auditable.*
>
> *At Quintuple, MindFleet operates 71 Row-Level Security policies — rules that ensure each AI persona can only access the data relevant to its specific function. The dispatch AI cannot access financial records. The HR AI cannot access customer data. Access control is not just permission management — it is the architecture of data sovereignty inside the AI system."*

### Practical implementation elements (7 min)

**Role-based access:** Access is granted to roles, not individuals. When a person joins, they inherit the access of their role. When they move roles, access changes. This prevents 'permission drift' — where people accumulate access they no longer need.

**Principle of least privilege:** Every user, role, and AI system has the minimum access required to perform their specific function. No more.

**Access review cadence:** Access permissions are reviewed periodically — at minimum annually. Particularly for AI systems, access that was appropriate during training may not be appropriate during production.

---

## BLOCK 2 — Pillar 6: Metadata Management (15 minutes)

### Definition (5 min)

> *"Metadata is data about data — descriptions, tags, classifications, and context that explain what a data asset is, what it means, and how it should be used. Metadata Management is the governance discipline of creating, maintaining, and using metadata systematically.*
>
> *The simplest way to understand metadata: the data itself is the contents of a book; the metadata is the library catalog entry — title, author, subject, location, condition. Without the catalog entry, finding and using the book is difficult. Without metadata, finding and using data correctly is impossible at scale."*

### Why metadata matters for AI (7 min)

**Discovery:** When building a new AI model, data scientists need to find relevant data across the organisation. Without managed metadata, they spend weeks searching. With a metadata-rich Data Catalog (Pillar 1), they find appropriate data in hours.

**Interpretation:** A column named "Score" in a database means nothing without metadata explaining: score of what, on what scale, calculated how, as of what date. An AI trained on misinterpreted data will produce wrong outputs — not because the data was inaccurate, but because the AI learned the wrong meaning.

**Compliance:** Under DPDPA 2023, organisations must know which data is personal data and how it should be processed. Metadata classification — tagging each data asset as personal/non-personal, sensitive/non-sensitive — is how organisations manage DPDPA compliance at scale.

### Practical note (3 min)

> *"Metadata Management is often the least glamorous pillar — it does not have obvious failure stories because its failures are invisible. When metadata is missing, data is misused silently. The AI produces wrong outputs and no one knows why. The invisibility of metadata failure is exactly what makes it dangerous."*

---

## BLOCK 3 — Pillar 7: Compliance Tracking (20 minutes)

### Definition (5 min)

> *"Compliance Tracking is the governance process of monitoring whether all data processing activities — including AI training, inference, and data flows — comply with applicable laws, regulations, and internal policies, and of documenting that compliance for regulatory inspection.*
>
> *Compliance is not a single moment. It is a continuous state that must be monitored and demonstrated. An organisation that was compliant on Day 1 of deployment may not be compliant 18 months later — because regulations change, data flows expand, or new processing activities are added without compliance review."*

### The compliance tracking components (10 min)

**Processing records:** Under DPDPA 2023, organisations must maintain records of processing activities — what personal data is processed, for what purpose, with what legal basis, for how long, and who it is shared with. Compliance Tracking maintains these records for all AI-related processing.

**Regulatory change monitoring:** Laws and regulations change. A compliance tracking programme monitors regulatory developments and flags when a change may require governance modifications. An organisation that learned about the DPDPA 2023 on the day it came into force was not tracking compliance.

**Policy adherence monitoring:** Internal AI governance policies — which the organisation has created to go beyond regulatory minimums — must also be tracked. If the policy says "no AI decision affecting a customer will be made without explainability capability," compliance tracking verifies this is true for all deployed AI systems.

**Consent management (DPDPA specific):** AI systems that process personal data based on consent must track that consent — when it was given, what it covered, and whether it has been withdrawn. Compliance Tracking for DPDPA-covered AI includes a consent management system.

### The regulatory consequence of absence (5 min)

> *"The DPDPA 2023 establishes a Data Protection Board with penalty powers. Non-compliance with data protection requirements can attract penalties up to ₹250 crore for certain categories of failure. Compliance Tracking is not an optional overhead — it is the governance mechanism that allows an organisation to demonstrate DPDPA compliance to the Data Protection Board.*
>
> *An organisation that cannot produce its records of processing activities when asked by the Board has no Pillar 7. The penalty may be for the compliance failure itself — or for the inability to demonstrate compliance. Both are costly."*

---

## BLOCK 4 — Pillar 8: Audit Logs (25 minutes)

### Definition (5 min)

> *"Audit Logs are comprehensive, tamper-evident records of every action taken in a data or AI system — who accessed what data, when, what they did with it, and what the outcome was. Audit logs are the governance visibility layer that makes all other pillars verifiable.*
>
> *Without audit logs, every other governance claim is an assertion. With audit logs, governance claims are evidence-based. The difference matters when a regulator audits, when a customer challenges a decision, when an internal investigation is required, or when litigation occurs."*

### Why Pillar 8 is architecturally unique (8 min)

> *"Every other pillar is about doing the right thing. Pillar 8 is about proving you did the right thing. This asymmetry matters profoundly in a governance context.*
>
> *A company can have excellent data quality processes (Pillar 3) but if there are no audit logs of the quality checks performed, they cannot demonstrate those checks happened. A company can claim that its AI model accessed only authorised data (Pillar 5) but without logs showing every data access, that claim is unverifiable.*
>
> *Audit logs are the foundation of accountability. They answer the question that every governance system must be able to answer: 'Prove it.'"*

### What audit logs must capture for AI systems (8 min)

**Data access logs:** Every query executed against a dataset by an AI system, with timestamp, query content, and result summary.

**Decision logs:** Every consequential decision made by the AI system — the inputs, the model version used, the output, the confidence score (if applicable), and the human oversight action taken.

**Change logs:** Every modification to the model, the training data, the system configuration, or the governance policies — by whom, when, and why.

**Incident logs:** Every anomaly detected, every escalation triggered, every governance exception recorded.

**Retention requirements:** Under DPDPA 2023 and sector regulations (RBI, IRDAI), specific retention periods apply. For AI systems in banking, RBI requires records retention for defined periods. Audit logs must be retained per the most stringent applicable requirement.

### The Quintuple architectural expression (4 min)

> *"Audit Logs are Layer 8 of MindFleet's 8-Layer Architecture — the Governance Layer that sits at the top of the entire system. Every action Thaarai takes in governing MYLK Factory's operations is logged: which route was assigned, which supplier order was placed, which escalation was triggered, which human approved which exception. The log is tamper-evident and retained per Quintuple's governance protocol.*
>
> *This is what makes MindFleet auditable in a SEBI, RBI, or DPDPA context. Not because the organisation claims governance — because the logs prove it."*

---

## ACTIVITY 1 — Risk Register to Pillar Gap Mapping (20 minutes)

Students retrieve their S03 risk registers. In pairs, they map each data-related risk in their register to the specific pillar that addresses it.

**Expected mappings to confirm:**
- DR-1 (Training Data Bias) → Pillar 3 (Quality Checks — bias audit) + Pillar 6 (Metadata — demographic tagging)
- DR-2 (Quality Degradation) → Pillar 3 (ongoing quality monitoring)
- DR-3 (Lineage Loss) → Pillar 2 (Data Lineage)
- DR-4 (Data Sovereignty) → Pillar 7 (Compliance Tracking) + Pillar 4 (Security)

**Then ask:** "Which pillars in your assessment are absent or weak for your chosen deployment context? What is the governance consequence of each gap?"

Take 3–4 examples from the room. Confirm the connection between the risk and the pillar.

---

## ACTIVITY 2 — Full Eight Pillars Maturity Assessment (30 minutes)

### Full scenario for comprehensive assessment

*Navi Retail is a mid-size e-commerce company processing 50,000 orders per day. They deploy AI in three places: a product recommendation engine, a fraud detection system, and a customer service chatbot. They have a data team of 8 people.*

*Current state:*
- *They know where their main databases are but have no formal data inventory document*
- *Data flows between systems are partially mapped in a wiki that was last updated 14 months ago*
- *Data quality is checked by running SQL scripts before model training runs; no ongoing monitoring exists*
- *Customer data (names, addresses, payment data) is stored encrypted; API keys are rotated quarterly*
- *Access to databases is granted by IT on request; no formal review has been done of who has what access in the past 2 years*
- *Metadata tagging does not exist; column names in databases are abbreviated and often ambiguous*
- *The company has a privacy policy on its website; DPDPA compliance review has not been formally conducted*
- *System logs exist at the infrastructure level; application-level decision logging for the AI systems does not exist*

**Students assess each pillar (Level 1–4) and identify the three highest-priority remediations in sequence.**

**Expected assessment:**
1. Data Catalog: Level 2 (informal knowledge, not documented)
2. Data Lineage: Level 2 (partial wiki, stale)
3. Data Quality: Level 2 (ad hoc scripts, no ongoing monitoring)
4. Data Security: Level 3 (encryption and key rotation exist; documented)
5. Access Control: Level 2 (functional but unreviewed; access drift risk)
6. Metadata Management: Level 1 (does not exist)
7. Compliance Tracking: Level 1–2 (privacy policy exists; DPDPA review not done)
8. Audit Logs: Level 1 (infrastructure logs only; AI decision logs absent)

**Three highest-priority remediations:**
1. Pillar 7 (Compliance Tracking) — DPDPA legal obligation; non-compliance carries penalty risk
2. Pillar 8 (Audit Logs) — AI decision logs absent; fraud detection AI making consequential decisions with no accountability trail
3. Pillar 5 (Access Control) — 2-year review gap; access drift risk is active and accumulating

---

## COMPREHENSION CHECK (10 minutes)

**Check 1:** "What makes Pillar 8 (Audit Logs) architecturally different from the other seven pillars?"
*Expected:* The other pillars are about doing governance correctly. Audit logs are about proving governance was done correctly. Every other pillar is an assertion without audit logs; with audit logs it becomes evidence.

**Check 2:** "A company tells a regulator: 'We comply with DPDPA requirements for all our AI processing.' The regulator asks for their records of processing activities. They don't have them. Which pillar failed, and what is the consequence?"
*Expected:* Pillar 7 (Compliance Tracking) — records of processing activities are a DPDPA requirement. Without them, the company cannot demonstrate compliance and may face Data Protection Board penalties.

**Check 3:** "What is the relationship between Access Control and the principle of least privilege? Give one AI-specific example."
*Expected:* Least privilege means each user/role/AI system has only the minimum access needed. AI example: a customer service chatbot should access only the customer's current order status — not their full transaction history, financial data, or data belonging to other customers.

---

## SESSION CLOSE AND BRIDGE

> *"You now have all eight pillars. Together, Sessions 4 and 5 have given you the data governance vocabulary that every AI governance practitioner uses — and that every Indian regulator is now beginning to require.*
>
> *Session 6 is where the architecture comes together: the AI governance lifecycle. How does an AI system move from an idea in someone's head to a live, governed system in production? That journey — Plan, Build, Deploy, Operate, Review — is what we call the Governance Cycle. And every stage of that cycle touches the data governance pillars you now know.*
>
> *Before Session 6: look at your full Eight Pillars maturity assessment from today. Think about where in the AI deployment journey each pillar becomes relevant. Does Data Quality matter more during Build or during Operate? Does Compliance Tracking matter more during Plan or during Deploy? Bring your thinking."*

---

## TRAINER NOTES

**Q: "Do small startups need all eight pillars?"**
A: The principle is risk-proportionality, not completeness. A startup processing no personal data and with no regulated AI deployment has less immediate obligation than a bank or hospital. But: (1) Pillars 2, 3, and 8 are relevant from Day 1 for any AI deployment — lineage, quality, and audit logging cost relatively little and prevent expensive problems; (2) once personal data is involved (which is almost universal), DPDPA applies and Pillars 4, 5, 7 become legal obligations regardless of company size; (3) the cost of retrofitting pillars that were absent from the start is always higher than building them in.

**Problem:** Students rush through the maturity assessment and produce shallow ratings without justification.
**Response:** "The rating is 20% of the exercise. The justification is 80%. For each pillar, I want to hear: what specific evidence in the scenario led you to that rating? One sentence per pillar."

> **Document status:** v1.0 LOCKED | **Session:** 5 of 10
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-S05_Data-Governance-Practice.md`
