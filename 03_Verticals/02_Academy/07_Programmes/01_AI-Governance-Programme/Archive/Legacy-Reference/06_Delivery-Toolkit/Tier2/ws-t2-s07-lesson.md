# EU AI Act (Regulation 2024/1689) — Tier 2 Depth

> **Lesson:** WS-T2-S07 · Session 7 of 15 · Tier 2
> **Primary canon:** V2.2.2 — EU AI Act (foundational) + T2.V2.2.2 — EU AI Act Tier 2 Expansion
> **Source canon:** `02_Canon-Layer-A/V2.2.2_EU-AI-Act.md` + `04_Canon-Layer-C/Tier-2-Expansions/T2.V2.2.2_EU-AI-Act_Tier-2.md`
> **Source session architecture:** `06_Delivery-Toolkit/Tier2/WS-T2-DT-00_Master-Programme-Architecture.md`
> **Duration:** 180 minutes (segments below)

**Tier 2 objective:** Students can apply the EU AI Act (Regulation 2024/1689) as binding regulatory reality for a specific AI deployment — classifying systems under the risk-based architecture, mapping all eight high-risk obligations (Articles 9-22) to Quintuple canonical infrastructure, designing the technical documentation architecture (Article 11 + Annex IV) that Annex-compliant systems require, and building the dual-jurisdiction compliance architecture for Indian companies whose AI systems are used in the EU — and can add the EU AI Act risk classification to the V2 Governance Architecture Specification capstone artefact for their chosen deployment context.

**Coverage this lesson (compression boundary):** This single 180-minute platform session establishes the **full EU AI Act architecture** from the V2.2.2 canon at Tier 2 depth in Hour 1 — the four risk tiers, the eight prohibited practices (Article 5), the Annex I/Annex III high-risk categories, the limited-risk transparency obligations (Article 50), the GPAI two-tier track (Chapter V), the phased implementation timeline, and all eight high-risk obligations (Articles 9-22) with the complete EU-Quintuple integration map — no entry truncated. Hour 2 delivers ONE worked case study from T2.V2.2.2: Case Study 2.1 — Technical Documentation Architecture (Article 11 + Annex IV) (internal Session 2, High-Risk Compliance Architecture — Finova Credit) — the case whose deployment is referenced by Case Study 2.2 ("Finova's credit assessment system currently shows loan officers a credit score and a decision recommendation") and Case Study 2.3 ("Finova Credit wants to sell its AI credit assessment system to banks across the EU"), making it the chapter's recurring high-risk deployment, and the case that teaches the Tier 2 skill of building the documentation architecture that survives conformity assessment. Internal Sessions 1 (Risk Classification — Cases 1.1, 1.2, 1.3), 2 (Cases 2.2, 2.3) and 3 (Cross-Border — Cases 3.1, 3.2, 3.3) are excluded from this session, deferred to direct canon reference (T2.V2.2.2) and later Tier 2 sessions — their existence is referenced here so students see the programme arc, but their content is not delivered. The full capstone artefact specification is not included (a scaffolding pointer is provided per the session's V2 contribution); the capstone marking scheme and Tier 2 assessment bank are Closed IP / internal-exclude (relocated to the paired delivery guide) and are not part of this platform lesson.

## Lesson time plan

| Block | Content | Minutes |
|---|---|---|
| Opening hook | The regulation that applies to your AI regardless of where you build it | 10 |
| Hour 1 — Block 1 | The EU AI Act — the world's first comprehensive AI regulation | 15 |
| Hour 1 — Block 2 | The four risk tiers — Prohibited, High-Risk, Limited, Minimal + GPAI | 15 |
| Hour 1 — Block 3 | The eight high-risk obligations and the EU-Quintuple integration map | 10 |
| Hour 2 — Case Study 2.1 | Technical Documentation Architecture (Article 11 + Annex IV) | 60 |
| Break | | 10 |
| Hour 3 — Capstone progression | V2 — EU AI Act classification added | 50 |
| Session close | | 10 |
| **Total** | | **180** |

---

## Opening hook — The regulation that applies to your AI regardless of where you build it

The EU AI Act is the world's first comprehensive AI regulation, and it has **extraterritorial reach**. Whether you build in India or anywhere else, if your AI system is used in the EU or affects EU persons, the Act applies. Penalties run up to €35 million or 7% of global annual turnover for prohibited practices.

This is the seventh session of the 15-session Tier 2 platform, and the third and final of the Layer A reference trilogy (S05 OWASP adversarial security, S06 NIST voluntary guidance, S07 EU AI Act binding regulation). It closes Horizon 3's global reference sequence and adds the EU AI Act risk classification to the V2 Governance Architecture Specification.

## Hour 1 — Block 1: The EU AI Act — the world's first comprehensive AI regulation

### What the EU AI Act is

The EU AI Act is the **world's first comprehensive horizontal regulation of artificial intelligence**. Adopted by the European Parliament on 13 March 2024, formally adopted by the Council on 21 May 2024, signed on 13 June 2024, published 12 July 2024, and entered into force on 1 August 2024. It establishes a risk-based regulatory framework applying to AI systems placed on the EU market or whose output is used in the EU — regardless of where the provider is established.

**Key fact:** The Act has **extraterritorial reach**. Indian, U.S., and other non-EU companies must comply if their AI systems are used in the EU or affect EU persons. This is structurally important for any AI infrastructure company with global ambitions — including those building from India.

### Why it became globally influential

Three factors:

1. **First comprehensive AI regulation.** Other jurisdictions (U.S. state laws, UK approach, India's emerging framework) reference or react to the EU AI Act. It sets the baseline reference.

2. **Risk-based architecture.** Rather than regulate all AI uniformly, the Act stratifies AI systems by risk level — Prohibited, High-Risk, Limited Risk, Minimal/No Risk. This architecture has been substantively adopted in other jurisdictions' regulatory thinking.

3. **Substantial penalties.** Up to €35 million or 7% of global annual turnover (whichever is higher) for prohibited practices violations. Up to €15 million or 3% of global turnover for high-risk system violations. Enforcement creates strong compliance incentive.

### Why every MindFleet student must understand it

| Reason | Implication |
|---|---|
| **Indian companies serving EU customers** | Must demonstrate EU AI Act compliance to retain EU customer base |
| **Multinational deployments** | Most enterprise AI deployments will eventually touch EU jurisdiction |
| **Regulatory reference globally** | Other jurisdictions' AI regulations build on EU AI Act concepts |
| **Career mobility** | Professionals trained on EU AI Act have global regulatory fluency |

### Layer A discipline reminder

This chapter teaches binding EU law. Where this chapter paraphrases provisions, it does so for pedagogical clarity; **the authoritative source is Regulation (EU) 2024/1689 itself**. Students preparing for actual EU AI Act compliance should consult the official text and qualified legal counsel.

### What Tier 1 established

V2.2.2 established the EU AI Act — the world's first comprehensive enacted AI law — its risk classification system (unacceptable risk, high risk, limited risk, minimal risk), the governance obligations that apply to high-risk AI systems (technical documentation, conformity assessment, human oversight, logging, transparency, accuracy), and its territorial scope (applying to providers and deployers of AI systems that affect EU persons regardless of where the provider is based).

### What Tier 2 adds

The EU AI Act is the most operationally demanding AI governance framework in this canon. It is not advisory, not principles-based, and not sector-specific — it is a comprehensive law with enforcement mechanisms, fines, and a market access consequence for non-compliance. For Indian companies deploying AI systems used by or affecting EU persons — or building AI systems that will be deployed in EU markets — the EU AI Act is operational reality.

Tier 2 teaches three capabilities that Tier 1 cannot: (1) risk classification under ambiguity — real AI systems do not arrive pre-labelled as "high-risk"; practitioners must classify them, and the classification is often contested; (2) high-risk compliance architecture — building the technical documentation, human oversight mechanisms, and post-market monitoring that Annex requirements demand; (3) cross-border compliance design — how Indian companies navigate dual compliance under both Indian frameworks and the EU AI Act simultaneously.

This is the final canon chapter. It closes the Layer A Tier 2 trilogy and completes the full MindFleet Academy canon.

### Tier 2 chapter structure

- **Session 1 (3 hours):** Risk Classification Under Ambiguity — When the Category Is Contested
- **Session 2 (3 hours):** High-Risk Compliance Architecture — Building Annex-Compliant AI Systems
- **Session 3 (3 hours):** Cross-Border Compliance — Indian Companies in EU AI Act Scope
- **Capstone:** EU AI Act Compliance Architecture

## Hour 1 — Block 2: The four risk tiers — Prohibited, High-Risk, Limited, Minimal + GPAI

The EU AI Act stratifies AI systems into four risk tiers, with regulatory obligations scaling by tier:

### Tier 1 — Prohibited AI Practices (Article 5)

AI practices completely prohibited in the EU. Eight specific categories:

1. **Subliminal/manipulative techniques** causing significant harm beyond person's consciousness
2. **Exploitation of vulnerabilities** (age, disability, social/economic) causing significant harm
3. **Social scoring** by public authorities leading to detrimental treatment in unrelated contexts
4. **Predictive policing based solely on profiling** of individuals
5. **Untargeted scraping for facial recognition databases** from internet or CCTV
6. **Emotion recognition in workplace and education** (with limited safety/medical exceptions)
7. **Biometric categorisation systems** inferring sensitive attributes (race, political opinions, religion, sexual orientation, etc.)
8. **Real-time remote biometric identification** in publicly accessible spaces for law enforcement (with narrow exceptions)

**Penalty for violation:** Up to **€35 million or 7% of global annual turnover** (whichever higher).

### Tier 2 — High-Risk AI Systems (Article 6, Annexes I and III)

AI systems classified as high-risk fall into two categories:

**Annex I — AI as safety component of regulated products** (e.g., AI in medical devices, machinery, toys, vehicles already regulated under EU product safety legislation)

**Annex III — Standalone high-risk AI in specific use areas:**
1. Biometric systems (where not prohibited)
2. Critical infrastructure (transport, water, gas, electricity, heating, digital infrastructure)
3. Education and vocational training (admissions, evaluation, assessment monitoring)
4. Employment, workers management, access to self-employment (recruitment, work-related task allocation, monitoring, performance evaluation, termination)
5. Access to essential private and public services (creditworthiness, public assistance, emergency dispatch, life/health insurance pricing)
6. Law enforcement (with various sub-categories)
7. Migration, asylum, border control (with various sub-categories)
8. Administration of justice and democratic processes

**Obligations for high-risk systems:** Risk management system, data governance, technical documentation, record-keeping, transparency, human oversight, accuracy/robustness/cybersecurity, conformity assessment, registration in EU database.

**Penalty for violation:** Up to **€15 million or 3% of global annual turnover**.

### Tier 3 — Limited Risk (Article 50 — Transparency Obligations)

AI systems with specific transparency obligations:

- **AI systems interacting with natural persons** — must inform user they are interacting with AI
- **Emotion recognition systems** — must inform persons exposed
- **Biometric categorisation systems** — must inform persons exposed
- **AI-generated or manipulated content (deepfakes)** — must be labelled as artificially generated
- **AI-generated text on matters of public interest** — must be labelled as AI-generated

### Tier 4 — Minimal or No Risk

AI systems not falling into above tiers (spam filters, AI-enabled video games, basic productivity tools) — no specific obligations under the Act, though voluntary codes of conduct encouraged.

### Cross-Cutting — General Purpose AI (GPAI) Models (Chapter V)

Separate regulatory track for **General Purpose AI models** (foundation models like GPT, Claude, Gemini, Llama). Two sub-tiers:

**Tier A — All GPAI models:**
- Technical documentation
- Information to downstream providers integrating the model
- Copyright compliance policy
- Public summary of training content

**Tier B — GPAI models with systemic risk** (training compute >10²⁵ FLOPS or designated by Commission):
- Model evaluation including adversarial testing
- Systemic risk assessment and mitigation
- Serious incident reporting
- Cybersecurity protection

### The phased implementation timeline

The Act applies progressively:

| Date | Provisions taking effect |
|---|---|
| **1 August 2024** | Entry into force |
| **2 February 2025** | Chapter I (general provisions) + Chapter II (prohibited practices) applicable |
| **2 August 2025** | GPAI model obligations + governance/penalties provisions |
| **2 August 2026** | Most high-risk AI system obligations applicable (Annex III categories) |
| **2 August 2027** | Annex I high-risk systems obligations (AI as safety components of regulated products) |

**Operational implication:** As of May 2026 (canon authoring date), prohibited practices and GPAI obligations are already enforceable. High-risk system obligations become enforceable in three months (August 2026). Organisations operating in the EU should already have compliance infrastructure in place.

### The foundational Hour 1 lecture outline (canon reference)

**Opening (5 min):** Position the regulatory significance.
> *"The EU AI Act is the world's first comprehensive AI regulation. Adopted June 2024. Penalties up to 7% of global turnover. Extraterritorial reach — applies to your AI if it touches the EU regardless of where you are based. Whether you build in India or Tamil Nadu or Tiruvannamalai, if your AI system is used in the EU or affects EU persons, the Act applies. Today we learn the four risk tiers, the eight high-risk obligations, the phased implementation timeline, and how Quintuple's canonical architecture aligns with these obligations."*

**Risk-based architecture (15 min):**
- Four risk tiers: Prohibited, High-Risk, Limited Risk, Minimal/No Risk (5 min)
- Prohibited practices (8 categories) (5 min)
- High-risk classification (Annex I + III) (5 min)

**Eight high-risk obligations (20 min):** ~2.5 min per obligation.
- Risk management, Data governance, Technical documentation, Record-keeping, Transparency, Human oversight, Accuracy/robustness/cybersecurity, Quality management system

**GPAI track (5 min):** Two-tier model regulation; cross-cutting application.

**Quintuple integration (5 min):** Walk Section 6 map.

## Hour 1 — Block 3: The eight high-risk obligations and the EU-Quintuple integration map

The eight regulatory obligations for high-risk AI systems (Articles 9-22) — the operational heart of the Act:

### Obligation 1 — Risk Management System (Article 9)

Continuous, iterative risk management throughout AI system lifecycle:
- Identify and analyse known and foreseeable risks
- Estimate and evaluate risks emerging in intended use and reasonably foreseeable misuse
- Evaluate risks from post-market monitoring data
- Adopt appropriate risk management measures

**Quintuple operational alignment:** [[G2_Quintuple-Governance-Cycle]] Stage 1 (Draft) + Stage 4 (Audit) + Stage 5 (Learn) implement continuous risk management. [[V1.1.1_AI-Risk-Periodic-Table]] provides the risk identification taxonomy.

### Obligation 2 — Data Governance (Article 10)

Training, validation, and testing data must meet quality criteria:
- Relevant for intended purpose
- Representative of intended target population
- Free of errors and complete
- Appropriate statistical properties
- Examined for biases that may affect health, safety, or fundamental rights

**Quintuple operational alignment:** [[V3.1.1_Eight-Pillars-of-Data-Governance]] — particularly Pillar 3 (Quality & Validation) and Pillar 8 (Compliance & Audit).

### Obligation 3 — Technical Documentation (Article 11, Annex IV)

Comprehensive technical documentation including: general description, detailed description of elements and development process, monitoring/functioning/control information, risk management description, post-market monitoring plan, list of standards applied, EU declaration of conformity.

**Quintuple operational alignment:** Documentation discipline embedded across [[02_Hybrid-IP-Doctrine]] and [[03_Three-Layer-Canon-Composition]]; persona-specific documentation per [[G1_Quintuple-Persona-Mesh-Architecture]].

### Obligation 4 — Record-Keeping (Article 12)

Automatic logging of events ("logs") over duration of system lifetime to ensure traceability appropriate to intended purpose.

**Quintuple operational alignment:** [[G3_Quintuple-Protocol-Stack]] FCP and TAP audit logging; [[G2_Quintuple-Governance-Cycle]] Stage 4 audit infrastructure.

### Obligation 5 — Transparency and Information Provision (Article 13)

Sufficient transparency for users to interpret system output and use appropriately. Information including: identity/contact of provider, characteristics/capabilities/limitations, human oversight measures, expected lifetime/maintenance.

**Quintuple operational alignment:** [[V2.2.1_NIST-AI-Risk-Management-Framework]] T4 (Accountable and Transparent) + T5 (Explainable and Interpretable) integration.

### Obligation 6 — Human Oversight (Article 14)

Effective oversight by natural persons during AI system's period of use. Oversight measures must enable humans to: understand capacities and limitations, monitor operation, identify anomalies, intervene or interrupt, decide to override or disregard.

**Quintuple operational alignment:** [[G2_Quintuple-Governance-Cycle]] Stage 2 (Approve) — human approval for Class 4-5 actions; persona authority bounds prevent unsupervised consequential actions.

### Obligation 7 — Accuracy, Robustness, Cybersecurity (Article 15)

System must achieve appropriate accuracy, robustness, and cybersecurity throughout lifecycle. Includes: accuracy metrics declared, resilience to errors/inconsistencies/feedback loops, technical solutions against adversarial threats, vulnerability mitigation.

**Quintuple operational alignment:** [[V1.2.1_OWASP-Top-10-LLM]] adversarial robustness defences; [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 4 (Security & Privacy).

### Obligation 8 — Quality Management System (Article 17)

Documented quality management system covering: regulatory compliance strategy, design/development/quality control processes, examination/testing/validation procedures, technical specifications, data management procedures, risk management procedures, post-market monitoring, accountability, resource management, record-keeping.

**Quintuple operational alignment:** [[02_Hybrid-IP-Doctrine]] structure + [[03_Three-Layer-Canon-Composition]] documentation + [[Canon-Decisions-Log]] discipline produce a coherent quality management infrastructure.

### Conformity assessment and CE marking

High-risk AI systems must undergo **conformity assessment** before EU market placement and bear **CE marking** demonstrating compliance.

| Assessment type | When applicable |
|---|---|
| **Internal control (Article 43(2))** | Most Annex III high-risk systems where harmonised standards or common specifications applied |
| **Third-party assessment (Article 43(1), (3))** | Specific high-risk systems including biometric identification, certain critical infrastructure, certain product-integrated AI |

Post-assessment: EU declaration of conformity issued; CE marking affixed; registration in EU database of high-risk AI systems.

### The EU-Quintuple integration map

| EU AI Act Element | Quintuple Operational Implementation |
|---|---|
| Article 5 prohibited practices | Risk classification at deployment — [[V1.1.1_AI-Risk-Periodic-Table]] flags prohibited patterns; persona deployment refused for prohibited use cases |
| Article 6/Annex III high-risk classification | Pre-deployment risk classification via [[G2_Quintuple-Governance-Cycle]] Stage 1 |
| Article 9 risk management system | [[G2_Quintuple-Governance-Cycle]] full cycle + [[V1.1.1_AI-Risk-Periodic-Table]] |
| Article 10 data governance | [[V3.1.1_Eight-Pillars-of-Data-Governance]] — direct architectural coverage |
| Article 11 technical documentation | Canon documentation discipline ([[02_Hybrid-IP-Doctrine]]) + per-persona specifications |
| Article 12 record-keeping | [[G3_Quintuple-Protocol-Stack]] FCP TAP audit logging |
| Article 13 transparency | [[V2.2.1_NIST-AI-Risk-Management-Framework]] T4 T5 + DPDPA Section 11 alignment |
| Article 14 human oversight | [[G2_Quintuple-Governance-Cycle]] Stage 2 + [[G1_Quintuple-Persona-Mesh-Architecture]] persona authority bounds |
| Article 15 accuracy/robustness/cybersecurity | [[V1.2.1_OWASP-Top-10-LLM]] + [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 4 |
| Article 17 quality management system | Hybrid IP Doctrine + Three-Layer Canon Composition + Decisions Log discipline |
| Article 50 transparency obligations (limited risk) | AI system identification embedded in persona introductions |
| Chapter V GPAI obligations | Vendor selection discipline ensures only compliant GPAI vendors used |

**Strategic observation:** Quintuple's canonical architecture provides operational implementations for substantially all EU AI Act high-risk system obligations. The architecture was not designed for the EU AI Act specifically, but the structural alignment is high because both are responding to the same underlying engineering reality of governed AI deployment.

### Pre-prepared Q&A pauses

| Pause | Question |
|---|---|
| **Pause 1 (15 min)** | "Article 5 prohibits social scoring. What distinguishes a 'social scoring' system from a legitimate creditworthiness assessment under the Act?" |
| **Pause 2 (35 min)** | "Article 14 requires human oversight 'effective during the AI system's period of use.' How does Quintuple's [[G2_Quintuple-Governance-Cycle]] structurally produce effective human oversight without becoming a bottleneck?" |
| **Pause 3 (45 min)** | "The Act has extraterritorial reach. What does this mean concretely for Quintuple's India-based deployments?" |

### Tier 2 learning outcomes

| # | Learning outcome | Assessment |
|---|---|---|
| LO-T2-1 | **Classify** a given AI system under Annex III with justification | Scenario |
| LO-T2-2 | **Map** all 8 high-risk obligations to Quintuple canonical infrastructure | Integration table |
| LO-T2-3 | **Produce** an EU AI Act compliance gap analysis for a specified deployment | Capstone artefact |
| LO-T2-4 | **Distinguish** GPAI Tier A from Tier B obligations | Comparative analysis |
| LO-T2-5 | **Sequence** compliance work for an organisation preparing for August 2026 high-risk obligations | Project plan |

### Tier 1 learning outcomes (reference)

| # | Learning outcome | Assessment |
|---|---|---|
| LO-T1-1 | **Name** the four EU AI Act risk tiers in correct order | MCQ |
| LO-T1-2 | **List** at least 5 of 8 prohibited AI practices | Short-answer |
| LO-T1-3 | **State** the maximum penalty for prohibited practice violation | MCQ |
| LO-T1-4 | **Explain** the extraterritorial reach of the Act | Short-answer |

## Hour 2 — Case Study 2.1: Technical Documentation Architecture (Article 11 + Annex IV)

> **Source:** T2.V2.2.2 — Session 2, Case Study 2.1 (compression boundary — this is the session's single worked case study; the internal 40-minute Exercise 2.1 is rescaled to this 60-minute hour: 40 → 45 across two work steps, plus a 10-minute governance-integration debrief and a 5-minute reflection).

**Core tension:** High-risk classification triggers a comprehensive set of obligations under the EU AI Act. The challenge is that these obligations — technical documentation, quality management system, logging, transparency, human oversight, accuracy — must be designed into the system from the start, not added retrospectively. Session 2 builds the operational architecture for high-risk AI compliance.

**Context:** Finova Credit has classified its AI credit assessment system as high-risk under Annex III Category 5b (AI systems intended to be used to evaluate the creditworthiness of natural persons). Annex IV of the EU AI Act specifies the technical documentation requirements. Finova's AI governance team must build the technical documentation for this system.

**Why this case:** Case Study 2.2 (internal Session 2) opens with the exact line "Finova's credit assessment system currently shows loan officers a credit score and a decision recommendation. Officers can override the recommendation but in practice do so for fewer than 3% of cases." — and Case Study 2.3 (internal Session 2) opens with the exact line "Finova Credit wants to sell its AI credit assessment system to banks across the EU — not just deploy it internally. As a provider (not just a deployer) of a high-risk AI system, Finova faces additional obligations: conformity assessment (Article 43), EU declaration of conformity (Article 47), and CE marking (Article 48)." Finova Credit is the chapter's recurring high-risk deployment, and credit assessment is the canonical capstone example in the master programme architecture (DT-00). The technical documentation built here is the artefact the conformity assessment in Case 2.3 and the genuine-oversight redesign in Case 2.2 both depend on — and the documentation discipline maps directly onto the Eight Pillars data governance you already hold in your V2 specification.

### Step 1 — Annex IV documentation build (25 min)

**Exercise 2.1 — Technical documentation build (40 minutes, groups of 4)**

Using Annex IV as the specification, students design the technical documentation architecture for Finova's credit assessment AI:

1. **System description and purpose (Annex IV.1):** What must be documented about the system's intended purpose, version, and deployment context?
2. **Development process documentation (Annex IV.2):** Training data, validation data, test data — what documentation of each is required? How does this connect to the Eight Pillars of Data Governance?
3. **Monitoring, functioning, and control (Annex IV.3):** What ongoing logging is required? What is the format and retention period?
4. **Accuracy, robustness, cybersecurity (Annex IV.4):** What performance metrics must be documented? What testing methodology is required?
5. **Human oversight measures (Annex IV.5):** How must the human oversight mechanism be documented? What must be demonstrable about the override capability?

### Step 2 — Eight Pillars connection and documentation architecture (20 min)

**Key connection to Eight Pillars:** Annex IV's training data documentation requirements are a direct operationalisation of Pillars 1 (Data Catalog), 2 (Data Lineage), and 3 (Data Quality Checks). An organisation that has implemented the Eight Pillars framework has the data governance infrastructure to satisfy Annex IV's data documentation requirements. This is the integration link between Layer C foundational content and Layer A compliance requirements.

Groups consolidate the five Annex IV sections into a documentation architecture: the document set, its ownership (persona-specific per [[G1_Quintuple-Persona-Mesh-Architecture]]), its versioning, and its connection to the obligations matrix Hour 3 builds. Every Annex IV.2 requirement is cross-referenced to the Eight Pillars artefact that evidences it — Pillars 1, 2, 3 — and to the record-keeping (Article 12) and accuracy (Article 15) obligations from the foundational chapter.

### Step 3 — Debrief and governance integration (10 min)

Technical documentation is not a compliance filing — it is the evidence an enforcement authority reads when it asks "was this system governed?" A documentation architecture designed in advance (Annex IV as the specification) is materially different from documentation assembled under enforcement pressure.

The documentation architecture produced here is the exact content Hour 3 integrates into the V2 Governance Architecture Specification's EU AI Act layer — the obligations matrix and the classification row.

### Step 4 — Reflection (5 min)

Students discuss:

- Finova's documentation must satisfy Annex IV whether or not a notified body ever reviews it. What does that mean for the difference between documentation as evidence and documentation as compliance theatre?
- Which Annex IV section is hardest to write honestly, and why?
- How does the technical documentation architecture here relate to the NIST AI RMF MAP output you produced in Session 6?

### Tier 2 Pedagogical Note

This case teaches that high-risk compliance obligations must be designed into the system from the start, not added retrospectively. The documentation architecture is the integration point: it connects the Eight Pillars data governance (Layer C), the Risk Periodic Table classifications, and the obligations matrix that governs the deployment — exactly the structure the V2 capstone artefact requires.

## Break

## Hour 3 — Capstone progression: V2 — EU AI Act classification added

### What this session contributes to your capstone

This is Hour 3 of a Tier 2 session: the capstone progression hour. Per the master programme architecture (DT-00), Session 7's V2 contribution is **"EU AI Act classification added"** — advancing the V2 Governance Architecture Specification anchored across Sessions 1-3 and 6-9. Per the specification, the EU AI Act element is: "EU AI Act risk classification (which risk tier the deployment falls into; what obligations apply if marketed in the EU)". Today you run that classification against your own deployment.

### The T2 canonical capstone scaffolding — EU AI Act Compliance Architecture

The chapter's full capstone artefact is the **EU AI Act Compliance Architecture** (per T2.V2.2.2). Its required components define the artefact structure the classification draws on:

Design an **EU AI Act Compliance Architecture** for a specified Indian company whose AI system is (or will be) deployed in EU markets. The architecture must demonstrate full compliance with EU AI Act obligations as provider and/or deployer, integrated with the company's existing Indian regulatory obligations.

1. **Company and system profile (1–2 pages):** Indian company, AI system(s), EU deployment context (which EU markets, what user base, what decisions does the AI influence), Indian regulatory obligations applicable.
2. **Classification analysis:** Complete risk classification for each AI system. For any system in a grey area, document the best argument for each classification and the final classification decision with rationale. For any system that may approach prohibited categories: explicit analysis confirming it does not meet the prohibited criteria.
3. **Obligations matrix:** For each AI system classified as high-risk, map all applicable EU AI Act obligations (Articles 9–15 for deployers; Articles 16–27 for providers as applicable). For each obligation: current compliance status (compliant / gap / not applicable) and gap remediation action.
4. **High-risk compliance architecture (for primary AI system):**
   - Technical documentation structure (Annex IV mapping)
   - Quality management system outline (Article 17)
   - Human oversight mechanism specification (Article 14)
   - Logging architecture (Article 12)
   - Accuracy and robustness testing methodology (Article 15)
   - Post-market monitoring programme (Article 72, if provider)
5. **Dual jurisdiction integration:** How the EU AI Act compliance architecture integrates with DPDPA, Companies Act, and any applicable sector framework obligations. Where requirements overlap: single mechanism satisfying both. Where requirements conflict or diverge: explicit mapping and resolution.
6. **Cross-border incident response:** Incident response playbook for a serious AI incident affecting EU users — addressing EU AI Act Article 73 reporting timeline alongside DPDPA notification obligations simultaneously.
7. **India trajectory note (1 page):** Three EU AI Act requirements this company has built into its architecture as forward compliance — requirements not yet mandated in India but anticipated based on Indian regulatory trajectory.

**Assessment rubric (from the T2 expansion):**

| Dimension | Weight |
|---|---|
| Classification accuracy and reasoning quality | 20% |
| Obligations matrix completeness | 15% |
| High-risk compliance architecture specificity and implementability | 30% |
| Dual jurisdiction integration coherence | 20% |
| India trajectory reasoning quality | 15% |

### Capstone work (45 min)

Using your selected deployment context, add the EU AI Act classification to your V2 Governance Architecture Specification:

1. **Risk tier classification** — classify your deployment under the four risk tiers (Prohibited / High-Risk / Limited / Minimal) with justification. If high-risk, cite the Annex I or Annex III category and run the "grey area" test: document the best argument for the higher and lower classification, then the final decision.
2. **Obligations matrix** — for your deployment, map the applicable EU AI Act obligations (Articles 9-15 and, if a provider, Articles 16-27) as compliant / gap / not applicable, with a gap remediation action for every gap.
3. **Technical documentation structure** — produce the Annex IV mapping for your deployment's documentation architecture (the Hour 2 discipline), cross-referenced to the Eight Pillars artefacts (Pillars 1, 2, 3).
4. **GPAI and Article 50 check** — if your deployment uses a GPAI model or has limited-risk features (chatbots, deepfake content, AI-generated public-interest text), document the applicable transparency obligations.
5. **Dual-jurisdiction note** — one short section on how the EU obligations interact with your Indian obligations (DPDPA, Companies Act) — where one mechanism satisfies both.

Apply the Tier 2 discipline from Hour 2: every classification is justified, every obligation is mapped, and every gap has a remediation action — not assumed.

Your response has been recorded.

### Artefact contribution and defence note

- Written artifact submitted electronically
- 15-minute oral defence with 5-minute structured Q&A from 2 examiners
- Examiners use canonical "audit probe" question set
- This session's contribution advances the **V2 Governance Architecture Specification's EU AI Act classification** (anchored across Sessions 1-3 and 6-9 per DT-00); the specification is reviewed for cross-artefact integration at S14

## Appendix — Tier 1 foundational case analyses (canon reference)

The two case analyses from the V2.2.2 foundational chapter (Hour 2, Tier 1) are reproduced as reference — they anchor the Annex III classification discipline and the Article 5 prohibition boundary in concrete scenarios.

### Case 1 — Annex III Classification Decision

**Setting:** An Indian B2B SaaS company is preparing a chropod-equivalent recruitment AI tool for European customer deployment. Their tool screens resumes, ranks candidates, and recommends shortlists for interview.

**The question to resolve:** Is this a high-risk system under Annex III?

**The student question:**

> *"Apply Annex III to this tool. Determine its classification. List all eight high-risk obligations the company must satisfy before EU deployment. For each obligation, identify the Quintuple canonical infrastructure that supports compliance and any gaps requiring remediation."*

**Discussion guide:**

| Step | Analysis |
|---|---|
| Classification | **Annex III(4)(b)** — "AI systems intended to be used in employment...for the recruitment or selection of natural persons, in particular to place targeted job advertisements, to analyse and filter job applications, and to evaluate candidates" — confirmed high-risk |
| Obligation 1 Risk management | [[G2_Quintuple-Governance-Cycle]] full cycle applies; [[V1.1.1_AI-Risk-Periodic-Table]] particularly R-C4-S3 (demographic bias) |
| Obligation 2 Data governance | [[V3.1.1_Eight-Pillars-of-Data-Governance]] — Pillar 3 quality validation; Pillar 8 compliance documentation |
| Obligation 3 Technical documentation | Per-persona specification documents + canon documentation |
| Obligation 4 Record-keeping | [[G3_Quintuple-Protocol-Stack]] FCP + TAP audit logging — automatic |
| Obligation 5 Transparency | Candidate notification that AI is used; explanation of decision logic |
| Obligation 6 Human oversight | Final hiring decision by human; Stage 2 approval for all hiring decisions |
| Obligation 7 Accuracy/robustness/cybersecurity | OWASP defences applied; bias auditing; adversarial testing |
| Obligation 8 Quality management system | Hybrid IP Doctrine + Decisions Log produces auditable QMS |
| Conformity assessment | Internal control assessment (Article 43(2)) — feasible if harmonised standards applied |
| CE marking | Required before EU placement; register in EU database |

**Learning takeaway:** Recruitment AI is unambiguously high-risk under Annex III. Quintuple canonical architecture provides substantial obligation coverage. Remaining gaps (conformity assessment process, EU representative if not established in EU, specific candidate transparency mechanisms) require deployment-specific work but build on the canonical foundation.

### Case 2 — Article 5 Prohibition Boundary

**Setting:** An organisation deploys an AI system that monitors employee productivity by analysing keystroke patterns, application use, and webcam-based attention detection. The system produces productivity scores used in performance reviews.

**The student question:**

> *"Does this system fall under Article 5 prohibitions, Annex III high-risk obligations, or neither? Justify your answer with specific reference to the Act. What modifications, if any, would change the classification?"*

**Discussion guide:**

| Analysis dimension | Assessment |
|---|---|
| Article 5(1)(f) prohibition on emotion recognition in workplace | **Triggered if** webcam-based attention detection is interpreted as emotion recognition (likely yes — "attention" is an emotional state inference) — **PROHIBITED** |
| Article 5(1)(g) prohibition on biometric categorisation inferring sensitive attributes | Not triggered if system doesn't infer race, political opinions, etc. — likely not triggered |
| Annex III(4)(c) high-risk employment workplace monitoring | Triggered for the keystroke/application monitoring component — **HIGH-RISK** |
| Modifications to avoid prohibition | Remove webcam attention detection (moves prohibited component out of system); rely on consent-based keystroke/application monitoring with strict purpose limitation |
| Post-modification classification | High-risk under Annex III(4)(c) — substantial compliance burden but legally deployable |

**Learning takeaway:** Some AI features are prohibited and cannot be legally deployed in the EU. The Act forces architectural choices — organisations must either remove prohibited functionality or exit the EU market for that product. This is structurally different from compliance-with-effort regimes; it is compliance-as-architectural-constraint.

### T2 reference — genuine human oversight (internal Session 2, Case 2.2)

The canonical answer on distinguishing genuine oversight from rubber stamping is reproduced as reference for the Article 14 discipline:

**Canonical answer:** The override rate alone is not diagnostic. What distinguishes genuine oversight from rubber stamping is: (a) whether officers can independently justify their non-override decisions — not just "I agreed with the AI" but "I reviewed the creditworthiness factors and reached the same conclusion independently"; (b) whether there is variance in override rates across officers with similar portfolios (low variance suggests herd behaviour rather than independent review); (c) whether officers have received specific training on when and how to override, and whether that training included practice cases.

### Trainer guidance (canon reference)

**Pre-session preparation**
- Read the official Regulation (EU) 2024/1689 text directly via EUR-Lex
- Review at least the operative articles (Articles 5, 6, 9-22, 50, Chapter V)
- Track current implementation guidance (Commission delegated acts, harmonised standards in development)
- Prepare 2 recent enforcement examples or pre-enforcement public guidance updates

**In-session delivery cautions**

| Pitfall | Avoidance |
|---|---|
| Students treat the Act as binding only on EU companies | Emphasise extraterritorial reach repeatedly; use SA-2 |
| Students confuse high-risk with limited risk obligations | Use Section 4 obligations vs Section 6 Article 50 transparency contrast |
| Students conflate EU AI Act with GDPR | Use SA-13 to articulate complementary frameworks |
| Students underestimate prohibition severity | Anchor: Article 5 violations = up to 7% global turnover |
| Students treat compliance as cosmetic | Emphasise CE marking, EU database, post-market surveillance |

### Canonical definitions glossary

| Term | Definition | Source |
|---|---|---|
| **AI System** | Per Article 3(1) of the Act, a machine-based system designed to operate with varying levels of autonomy and that may exhibit adaptiveness, and that, for explicit or implicit objectives, infers from input it receives, how to generate outputs such as predictions, content, recommendations, or decisions | EU AI Act Article 3(1) |
| **Provider** | Natural or legal person developing an AI system or having an AI system developed and placing it on the market under their own name | EU AI Act Article 3(3) |
| **Deployer** | Natural or legal person using an AI system under their authority (except personal non-professional use) | EU AI Act Article 3(4) |
| **High-Risk AI System** | AI system meeting criteria in Article 6 — either as safety component of Annex I product or standalone in Annex III categories | EU AI Act Articles 6, Annex III |
| **General Purpose AI Model (GPAI)** | AI model trained on large amounts of data using self-supervision at scale, displaying significant generality and capable of competently performing wide range of distinct tasks | EU AI Act Article 3(63) |
| **Conformity Assessment** | Process to demonstrate whether high-risk AI system requirements have been fulfilled | EU AI Act Article 3(20) |
| **CE Marking** | Visible mark by which the provider indicates that an AI system is in conformity with the requirements set out in the Act | EU AI Act Article 3(24) |
| **Extraterritorial Reach** | The Act applies to AI systems placed on the EU market or whose output is used in the EU, regardless of provider establishment location | EU AI Act Article 2 |

### Canonical citation format

**Source attribution (required):**
> Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence and amending Regulations (EC) No 300/2008, (EU) No 167/2013, (EU) No 168/2013, (EU) 2018/858, (EU) 2018/1139 and (EU) 2019/2144 and Directives 2014/90/EU, (EU) 2016/797 and (EU) 2020/1828 (Artificial Intelligence Act). OJ L, 12 July 2024. Available via EUR-Lex.

**MindFleet Academy chapter citation:**
> MindFleet Academy. (2026). *V2.2.2 EU AI Act (Regulation 2024/1689): Layer A Reference Chapter with Quintuple Canon Integration*. Quintuple Technology Private Limited.

## Session close

**Comprehension check (1 sentence in chat):** The EU AI Act's Article 14 requires "effective" human oversight of high-risk AI systems. How is effective oversight distinguished from performative oversight — and what distinguishes a genuine override capability from a rubber stamp?

**Deferred to direct canon reference:** T2.V2.2.2 internal Sessions 1 (Risk Classification Under Ambiguity — Cases 1.1 Pragma Analytics, 1.2 HealthScan AI, 1.3 the Prohibited AI System Boundary), 2 (Cases 2.2 Human Oversight Architecture and 2.3 Conformity Assessment and CE Marking) and 3 (Cross-Border Compliance — Cases 3.1 Prakash AI, 3.2 the India-EU Partnership Due Diligence, 3.3 the India Trajectory), which this single-session pilot compresses out. When you encounter them in later Tier 2 sessions, the documentation-architecture discipline you developed here is their foundation.

**Preview of Session 8:** Session 8 delivers the Indian AI Governance Policy Framework at Tier 2 depth (V2.3.1 + T2.V2.3.1), and you add the Indian AI policy alignment to your V2 Governance Architecture Specification. The EU AI Act's extraterritorial reach and the NIST AI RMF's voluntary reference vocabulary combine with the national policy — the global-to-national sequence of Horizon 3 — into the dual-compliance architecture your capstone must carry.

> **End of V2.2.2 — EU AI Act v1.0.**
>
> *This is the third Layer A canonical chapter — the regulatory complement to [[V2.2.1_NIST-AI-Risk-Management-Framework]] (voluntary guidance) and [[V1.2.1_OWASP-Top-10-LLM]] (adversarial security). Together they constitute the global Layer A trio for AI governance, security, and regulation.*
>
> **Source Authority:** European Parliament and Council of the European Union. Binding law within EU member states.
> **Layer:** A (Global Reference) under [[02_Hybrid-IP-Doctrine]].

> **End of WS-T2-S07.** The EU AI Act converted regulatory reference into binding compliance architecture, completing the Layer A trilogy in the V2 specification. Next: Indian AI Governance Policy.
