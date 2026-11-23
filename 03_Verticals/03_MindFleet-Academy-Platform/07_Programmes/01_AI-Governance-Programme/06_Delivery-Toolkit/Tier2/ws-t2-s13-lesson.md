# IRDAI Information and Cyber Security Guidelines — Tier 2 Depth

> **Lesson:** WS-T2-S13 · Session 13 of 15 · Tier 2
> **Primary canon:** V3.2.3 — IRDAI Information and Cyber Security Guidelines 2023 (foundational) + T2.V3.2.3 — IRDAI Guidelines Tier 2 Expansion
> **Source canon:** `03_Canon-Layer-B/V3.2.3_IRDAI-Information-and-Cyber-Security-Guidelines.md` + `04_Canon-Layer-C/Tier-2-Expansions/T2.V3.2.3_IRDAI-Guidelines_Tier-2.md`
> **Source session architecture:** `06_Delivery-Toolkit/Tier2/WS-T2-DT-00_Master-Programme-Architecture.md`
> **Duration:** 180 minutes (segments below)

**Tier 2 objective:** Students can operate under the IRDAI Information and Cyber Security Guidelines, 2023 in real conditions — classifying information assets across the four-tier framework with defensible reasoning, designing ISC Committee artefacts at inspection grade, and producing an integrated IRDAI + DPDPA compliance architecture for insurance AI deployments.

**Coverage this lesson (compression boundary):** This single 180-minute platform session establishes the **full foundational framework** at Tier 2 depth (Hour 1), then delivers **one worked case study** from T2.V3.2.3 Session 1 (Hour 2), then advances the capstone artefact (Hour 3). The T2 expansion's internal Session 2 (Insurance AI Vendor Governance) and Session 3 (IRDAI Inspection Defence and ISC Committee) case content is compressed out of this platform session and is taught in the Tier 3 mentored sprint. Cases, inspector question sets, marking rubrics, and answer keys are Closed IP (excluded per R2/R3 / Blueprint D11) — they are never reproduced in full here.

## Lesson time plan

| Block | Content | Minutes |
|---|---|---|
| Opening hook | Indian insurance sector information security framework | 10 |
| Hour 1 — Block 1 | What IRDAI Guidelines are, applicability, risk-based classification | 15 |
| Hour 1 — Block 2 | The twelve obligation domains | 15 |
| Hour 1 — Block 3 | Incident reporting, AI use cases, the integration map | 10 |
| Hour 2 — Case Study 2 | The Health Insurance Underwriting AI | 60 |
| Break | | 10 |
| Hour 3 — Capstone progression | V3 — IRDAI overlay added | 50 |
| Session close | | 10 |
| **Total** | | **180** |

## Opening hook — Indian insurance sector information security framework

> *"India has the world's second-largest insured population by life insurance and a fast-growing non-life market. AI is transforming Indian insurance — underwriting, claims, fraud detection, agent management. IRDAI's 2023 Guidelines are the binding security framework. Today we learn the structure, the risk-based proportionality, and how Quintuple's canonical architecture supports compliance."*

This session anchors the **V3 Data Governance Specification** capstone artefact — today you add the IRDAI overlay. It completes the Indian regulatory Tier 2 trio (S11 DPDPA → S12 RBI → S13 IRDAI).

## Hour 1 — Block 1: What IRDAI Guidelines are, applicability, risk-based classification

The Indian insurance market is among the largest in the world by life-insured population and is growing fast in non-life (general) insurance. Insurance is a data-intensive industry — underwriting, claims processing, fraud detection, customer service, agent management — and is rapidly AI-augmented. The Insurance Regulatory and Development Authority of India (IRDAI) is the apex regulator for the sector.

IRDAI's **Information and Cyber Security Guidelines, 2023** replaced earlier 2017 guidelines and consolidate information security obligations across the insurance sector. They are binding on all insurers, reinsurers, insurance intermediaries (brokers, agents, web aggregators), and Common Service Centres.

For AI deployments in Indian insurance, IRDAI Guidelines represent the **sector-specific regulatory operating envelope** within which deployments must operate, complementing DPDPA (personal data) and any RBI overlaps for banking-related insurance arrangements.

### Why every MindFleet student must understand it

| Reason | Implication |
|---|---|
| **Indian insurance is a top-3 AI deployment sector** | Substantial career and commercial opportunity |
| **IRDAI Guidelines bind all insurance entities** | No insurance entity can deploy AI outside these guidelines |
| **Insurance fraud detection is high-priority AI use case** | Specific regulatory considerations apply |
| **Sector-specific learning extends beyond banking** | Diversifies regulatory operating model |

### Applicability and Scope

The Guidelines apply to:
- **Insurers** — Life, General (non-life), Health, Reinsurance, Specialised insurers
- **Insurance intermediaries** — Brokers, Corporate Agents, Insurance Marketing Firms, Web Aggregators, Insurance Self-Network Platforms (ISNP), Common Service Centres
- **Insurance Repositories**
- All entities licensed or registered with IRDAI

### Risk-Based Classification

A distinctive feature of the IRDAI Guidelines is the **risk-based classification of regulated entities** for proportionate compliance:

| Category | Criteria | Approximate compliance burden |
|---|---|---|
| **High Risk** | Large insurers, significant data volumes, high-impact operations | Full Guidelines applicable |
| **Medium Risk** | Mid-sized insurers and large intermediaries | Substantial Guidelines applicable |
| **Low Risk** | Smaller intermediaries with limited data | Proportionate Guidelines applicable |

This classification reflects regulatory recognition that a small insurance broker cannot bear the same compliance burden as a major life insurer. The classification is determined by IRDAI based on factors including data volumes, premium income, technology dependence, customer base, and risk exposure.

## Hour 1 — Block 2: The twelve obligation domains

### Information Security Governance

- Board-approved Information Security Policy
- Chief Information Security Officer (CISO) — designated senior role, reporting to Board / IT Strategy Committee
- Information Security Committee at executive level
- Annual review of security posture
- Information security training for personnel

### Risk Management

- Documented risk assessment methodology
- Periodic risk assessment with prioritised remediation
- Risk treatment integrated with business processes
- Risk monitoring and reporting

### Asset Management

- Inventory of information assets including data, hardware, software, personnel
- Asset classification by sensitivity
- Acceptable use policies
- Asset lifecycle management including secure disposal

### Access Control

- Identity and access management framework
- Role-based access control
- Multi-factor authentication for privileged access and sensitive operations
- Periodic access reviews
- Privileged access management for administrators
- Logging and monitoring of access events

### Cryptography

- Cryptographic controls for sensitive data
- Key management practices
- Industry-standard encryption algorithms
- Cryptographic governance

### Physical and Environmental Security

- Data centre physical security
- Environmental controls (power, cooling, fire protection)
- Equipment security
- Secure disposal of physical media

### Operations Security

- Operational procedures documented
- Change management
- Capacity management
- Anti-malware controls
- Backup procedures
- Logging and monitoring
- Vulnerability management

### Communications Security

- Network security including segmentation
- Information transfer security
- Email security
- Secure communication channels for sensitive data

### System Acquisition, Development and Maintenance

- Secure development lifecycle (SDLC)
- Security testing including penetration testing and vulnerability assessment
- Test data management
- Outsourced development controls

### Supplier Relationships (Critical for AI vendors)

- Supplier security assessment before engagement
- Contractual security requirements
- Monitoring of supplier service delivery
- Managing changes in supplier services

### Information Security Incident Management

- Incident management procedures
- Reporting to IRDAI within prescribed timelines
- Forensic preservation of evidence
- Lessons learned from incidents

### Business Continuity

- BCM policy and plan
- BC and DR site arrangements
- Periodic BCM testing
- Recovery objectives defined per service

### Compliance Verification

- Internal compliance verification
- External audits (frequency by risk category)
- Audit findings tracking
- Regulatory reporting

### Classification-driven controls architecture

The four-tier information classification framework drives controls:

| Classification | Encryption | Access Controls | Audit Logging | Storage Location | Retention |
|---|---|---|---|---|---|
| Public | Optional | Open | Standard | Any | Per business need |
| Internal | At rest | Role-based | Standard | Within enterprise | Per business need |
| Confidential | At rest + transit | Least-privilege | Comprehensive | Within enterprise (India for sectoral) | Per retention policy |
| Strictly Confidential | At rest + transit + use | Least-privilege + JIT elevation | Comprehensive + alerted | Restricted infrastructure (India only for sectoral) | Per retention policy + secure disposal |

## Hour 1 — Block 3: Incident reporting, AI use cases, the integration map

### IRDAI Incident Reporting

The Guidelines require security incident reporting to IRDAI within prescribed timelines. Typical reporting cadence:
- Initial notification within hours of detection (for material incidents)
- Detailed report within prescribed days
- Closure report after remediation

Material incidents typically include: data breach, ransomware, denial of service affecting customer-facing systems, unauthorised access to sensitive data, fraud-related security incidents.

### AI-specific insurance use cases and IRDAI implications

| AI Use Case | IRDAI Considerations |
|---|---|
| **Underwriting automation** | Decision explainability; fair pricing across demographics; data quality (data minimisation per DPDPA); audit trail |
| **Claims fraud detection** | False positive impact (genuine claims delayed); model explainability for claim denial; periodic bias audit |
| **Customer service chatbots** | Multi-language support; consent for AI interaction (per DPDPA Section 5); transcript retention per policy |
| **Agent performance management** | Worker data — DPDPA Section 8 obligations + IRDAI HR-data security |
| **Health risk assessment for insurance** | Sensitive health data classification; specific consent; access controls |
| **Predictive renewal modeling** | Customer profiling — purpose-bound consent required |

### IRDAI-Quintuple integration map

| IRDAI Domain | Quintuple Operational Implementation |
|---|---|
| Information Security Governance | [[G1_Quintuple-Persona-Mesh-Architecture]] ownership distribution; ethicspod + legalpod board-level coverage |
| Risk Management | [[V1.1.1_AI-Risk-Periodic-Table]] taxonomy + [[G2_Quintuple-Governance-Cycle]] lifecycle |
| Asset Management | [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 1 (Catalog) + Pillar 6 (Metadata) |
| Access Control | [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 5; [[G1_Quintuple-Persona-Mesh-Architecture]] ACP capability inheritance |
| Cryptography | [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 4 (Security & Privacy) |
| Operations Security | [[G2_Quintuple-Governance-Cycle]] Stage 2 (Approve) for change; Stage 4 (Audit) for monitoring |
| Communications Security | [[G3_Quintuple-Protocol-Stack]] MCP for inter-persona communication; secure-by-design |
| System Development | Documentation discipline + [[V1.2.1_OWASP-Top-10-LLM]] for AI-specific SDLC controls |
| Supplier Relationships | [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 2 (Lineage) for vendor tracking |
| Incident Management | [[G2_Quintuple-Governance-Cycle]] Stage 4 (Audit) + Stage 5 (Learn); [[V1.1.1_AI-Risk-Periodic-Table]] severity classification |
| Business Continuity | RE-specific; Quintuple supports through multi-zone deployment |
| Compliance Verification | [[G3_Quintuple-Protocol-Stack]] audit logs provide IS Audit substrate |

### The Tier 2 framing — from statute to operation

[[V3.2.3_IRDAI-Information-and-Cyber-Security-Guidelines]] (Tier 1) teaches **what the Guidelines require** — ISC Committee mandate, CISO appointment and qualifications, information classification (Public/Internal/Confidential/Strictly Confidential), cyber crisis management, business continuity, third-party risk, audit framework. Students leaving Tier 1 know the framework.

This Tier 2 expansion teaches **how to operate insurance sector information security under real conditions** — classifying information assets for AI deployments where multiple classification levels overlap, designing ISC Committee artefacts that withstand IRDAI inspection, managing third-party AI vendor risk where insurance customer health data is involved, navigating sensitive personal data handling for life/health insurance AI, and producing inspection-grade evidence of information security maturity.

The Indian insurance sector has distinctive operational characteristics that distinguish it from banking:
- **Customer data sensitivity is structurally higher** — health insurance involves medical records; life insurance involves family history and lifestyle data
- **Long-tail customer relationships** — policies span 20-30 years, requiring data retention obligations that interact with AI training
- **Claims fraud detection is mature use case** — IRDAI guidance specifically anticipates AI/ML in claims; controls are operationally specific
- **Distribution channel complexity** — agents, brokers, banks, online aggregators create third-party data flows that AI deployments must navigate

Tier 2 graduates must translate insurance-specific operational realities into Guidelines compliance pattern.

Layer B Tier 2 IRDAI graduates progress to:
- **CISO / Head of Information Security** at insurance companies
- **ISC Committee** members
- **Information Security Manager** roles at insurers, reinsurers, insurance distribution
- **InsurTech CTO** roles where regulatory compliance is product requirement
- **Insurance regulatory consulting** roles
- **Insurance fraud detection / claims analytics** specialist roles

The Indian insurance sector is growing rapidly (premium volumes, customer count, AI adoption). Operational IRDAI Guidelines literacy is professionally distinguishing and increasingly required.

### Pre-prepared Q&A questions

| Pause | Question |
|---|---|
| **Pause 1 (15 min)** | "An insurance broker classified as Low Risk uses an LLM API for client communication. Which IRDAI Guidelines obligations apply, and how is proportionality interpreted?" |
| **Pause 2 (35 min)** | "Claims fraud detection AI flags 8% of claims for additional review. 12% of those flagged are false positives. How does IRDAI Guidelines require this to be managed?" |
| **Pause 3 (45 min)** | "How does IRDAI's Supplier Relationships obligation apply to an insurer's procurement of MindFleet?" |

## Hour 2 — Case Study 2: The Health Insurance Underwriting AI

> **Source:** T2.V3.2.3 §3 — Session 1, Case Study 2 (compression boundary — this is the session's single worked case; internal Session 2's and Session 3's cases are Tier 3 mentored-sprint content).

**Why this case:** The canon states it directly: *"Health insurance underwriting AI is the most compliance-intensive insurance AI deployment archetype"* and *"Health insurance AI deployment is one of the highest-compliance-cost AI use cases in Indian enterprises."* Case Study 4's inspector probes forward-reference this system — *"Your underwriting AI processes health data. How is that data segregated from your customer service chatbot operations?"* and *"Show me your information classification framework and walk me through how it applies to your underwriting AI system."* Underwriting AI is the canonical case because it concentrates every layered obligation — IRDAI classification, DPDPA sensitive data, applicant rights, and discrimination defence — in one deployment.

**The session structure (60 minutes):**

### Step 1 — Compliance complexity mapping (15 min)

The compliance complexity: this single AI deployment triggers:
- IRDAI Strictly Confidential classification (sensitive health data)
- DPDPA sensitive personal data treatment (Section 7 legitimate uses, Section 9 child data considerations)
- DPDPA Section 6 consent specificity (medical data processing for underwriting purpose)
- Potential health-sector-specific data handling (if drug regulator obligations triggered)
- Section 11 access right operationalisation (applicant requests health data summary)
- Discrimination law considerations (denial reasoning must be defensible)

### Step 2 — Integrated compliance architecture design (20 min)

Teams design the integrated compliance architecture:
- Consent architecture (DPDPA layered with IRDAI Strictly Confidential controls)
- Information classification across AI system components
- Access controls for underwriters and AI maintainers
- Audit logging discipline
- Applicant rights operationalisation
- Decision documentation for accept/reject scenarios

### Step 3 — Small group consolidation (15 min)

Teams compare architectures and converge on the layered control model, testing each component against the Hour 1 obligation domains.

### Step 4 — Trainer-facilitated synthesis (10 min)

> *"Health insurance underwriting AI is the most compliance-intensive insurance AI deployment archetype. Layered obligations from IRDAI + DPDPA + potential health-sector regulations create complexity that compliance-as-overlay cannot handle.*
>
> *The mature operational pattern: design compliance into the AI deployment from inception. Specifically:*
>
> *(1) Consent architecture (per [[T2.V3.2.1_DPDPA-2023_Tier-2]] hybrid pattern) for medical data processing*
>
> *(2) Strictly Confidential classification with enforced controls (encryption, access, audit) from data ingestion*
>
> *(3) Decision explanation capability built into AI system (not retrofitted) for applicant rights and discrimination defence*
>
> *(4) Audit trail capturing every decision factor and its weight contribution for inspection-grade evidence*
>
> *(5) Integration with claims fraud system data flows where overlap exists*
>
> *Health insurance AI deployment is one of the highest-compliance-cost AI use cases in Indian enterprises. Tier 2 graduates designing such deployments must architect compliance economics into the business case from the design phase."*

### Tier 2 Pedagogical Note

The case teaches **layered compliance as the default posture**. Misclassification cascades through compliance failures; the mature design integrates IRDAI classification, DPDPA treatment, and sectoral considerations from inception.

## Break

## Hour 3 — Capstone progression: V3 — IRDAI overlay added

### What this session contributes to your capstone

This is the capstone progression hour. Your capstone anchors to the **V3 Data Governance Specification** artefact for the deployment context you selected in Session 4. Today's DT-00 contribution is: **IRDAI overlay added (if applicable to student's chosen sector)**.

### The artefact structure (per T2.V3.2.3 §6)

**Capstone title:** Comprehensive Insurance Information Security Programme for AI Deployment

**Student task:** Each Tier 2 student selects an insurance AI deployment context (their employer, real case study, or designed archetype) and produces a complete Information Security Programme that would withstand IRDAI inspection.

```yaml
capstone_insurance_information_security_programme:
  enterprise_context:
    insurance_company_profile: "Life / General / Health / Reinsurance"
    ai_deployment: "Specific AI system"
    business_purpose: "..."
    customer_data_sensitivity: "..."

  information_classification:
    asset_inventory: ["..."]
    classification_decisions: ["..."]
    classification_reasoning: "..."
    derivative_data_handling: "Per Session 1 inheritance pattern"

  governance_architecture:
    isc_committee:
      charter: "..."
      composition: "..."
      decision_authority: "..."
      meeting_cadence: "..."
      artefact_suite: ["..."]

    ciso_accountability:
      named_executive: "..."
      qualifications: "Per IRDAI requirements"
      independence_safeguards: ["..."]
      performance_objectives: ["..."]

  controls_architecture:
    classification_driven_controls:
      strictly_confidential: { encryption, access, audit, location, retention }
      confidential: { ... }
      internal: { ... }
      public: { ... }

  cyber_crisis_management:
    cmp_document: "..."
    table_top_exercise_history: ["..."]
    real_incident_response: "..."
    learnings_integration: "..."

  third_party_governance:
    vendor_portfolio: ["..."]
    dd_framework: "Per Session 2 framework"
    sensitive_data_vendor_handling: "..."
    ongoing_governance: "..."

  layered_compliance:
    # Integration with DPDPA (T2.V3.2.1)
    dpdpa_overlay:
      consent_architecture: "..."
      sensitive_data_treatment: "..."
      cross_border_transfer: "..."
      breach_response: "..."

    # Integration with banking (if bancassurance)
    rbi_overlay_if_applicable: "..."

    # Pillar integration (T2.V3.1.1)
    eight_pillars_integration: "..."

  ai_specific_security:
    model_security: "..."
    training_data_security: "..."
    inference_pipeline_security: "..."
    owasp_top_10_llm_alignment: "Per V1.2.1"

  inspection_readiness:
    evidence_repositories: ["..."]
    documentation_discipline: "..."
    audit_trail_quality: "..."

  ongoing_evolution:
    regulatory_change_tracking: "..."
    threat_landscape_monitoring: "..."
    governance_review_cadence: "..."
```

### Capstone work (45 min)

Using your selected insurance AI deployment context, draft the **IRDAI overlay** as the DT-00 contribution to your V3 Data Governance Specification:

1. **Information classification** — apply the four-tier framework and the derivative-data inheritance pattern from Hour 2 to your deployment's asset inventory.
2. **Governance architecture** — ISC Committee charter, CISO accountability, meeting cadence and artefact suite.
3. **Controls architecture** — classification-driven controls for each level (encryption, access, audit, location, retention).
4. **Layered compliance** — DPDPA + IRDAI + (if applicable) RBI overlays and Eight Pillars integration.
5. **Inspection readiness** — document evidence repositories so the programme withstands IRDAI inspection.

Apply the Tier 2 discipline from Hour 2: classification drives controls, and layered compliance is designed from inception — documentation is the operational compliance.

Your response has been recorded.

### Artefact contribution and defence note

- Written artifact submitted electronically
- 20-minute oral defence with 10-minute IRDAI-inspection-simulated Q&A from 2 examiners
- Examiners draw from Session 3 canonical inspector questions + capstone-specific probes
- Pass threshold and weighting: maintained in the delivery marking scheme [[T2.V3.2.3_IRDAI-Guidelines_Tier-2-Delivery]].
- This session's contribution is the **IRDAI overlay** (initial draft); it is reviewed for integration at S14

## Session close

**Comprehension check (1 sentence in chat):** Why does derivative data inherit the highest sensitivity classification of its source data under the IRDAI classification framework?

**Deferred to direct canon reference:** T2.V3.2.3 internal Sessions 2 and 3 (Insurance AI Vendor Governance and IRDAI Inspection Defence) — taught in the Tier 3 mentored sprint.

**Integration with Session 14:** Your V3 Data Governance Specification now carries the DPDPA obligation register (S11), the RBI overlay (S12), and the IRDAI overlay (S13). Session 14 reviews all three overlays together and closes the V3 artefact — the Indian regulatory Tier 2 trio is complete.

> **End of WS-T2-S13.** IRDAI Guidelines converted from binding regulatory text into an operational insurance sector information security capability — risk-based information classification, ISC Committee governance, and layered compliance architecture.
