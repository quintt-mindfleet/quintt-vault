# RBI Master Direction on IT Governance — Tier 2 Depth

> **Lesson:** WS-T2-S12 · Session 12 of 15 · Tier 2
> **Primary canon:** V3.2.2 — RBI Master Direction (foundational) + T2.V3.2.2 — RBI Master Direction Tier 2 Expansion
> **Source canon:** `03_Canon-Layer-B/V3.2.2_RBI-Master-Direction.md` + `04_Canon-Layer-C/Tier-2-Expansions/T2.V3.2.2_RBI-Master-Direction_Tier-2.md`
> **Source session architecture:** `06_Delivery-Toolkit/Tier2/WS-T2-DT-00_Master-Programme-Architecture.md`
> **Duration:** 180 minutes (segments below)

**Tier 2 objective:** Students can operate under the RBI Master Direction on IT Governance, Risk, Controls and Assurance Practices in real conditions — classifying Critical IT Systems with defensible reasoning, translating AI deployments into Master Direction compliance patterns, and producing Board IT Strategy Committee artefacts at inspection grade.

**Coverage this lesson (compression boundary):** This single 180-minute platform session establishes the **full foundational framework** at Tier 2 depth (Hour 1), then delivers **one worked case study** from T2.V3.2.2 Session 1 (Hour 2), then advances the capstone artefact (Hour 3). The T2 expansion's internal Session 2 (Third-Party AI Vendor Risk) and Session 3 (RBI Inspection Defence and Board IT Strategy Committee) case content is compressed out of this platform session and is taught in the Tier 3 mentored sprint. Cases, inspector question sets, marking rubrics, and answer keys are Closed IP (excluded per R2/R3 / Blueprint D11) — they are never reproduced in full here.

## Lesson time plan

| Block | Content | Minutes |
|---|---|---|
| Opening hook | The most operationally consequential Indian financial sector regulation for AI deployments | 10 |
| Hour 1 — Block 1 | What the Master Direction is and why it matters | 15 |
| Hour 1 — Block 2 | The nine functional areas and their obligations | 15 |
| Hour 1 — Block 3 | Data localisation, AI tensions, the integration map | 10 |
| Hour 2 — Case Study 1 | The Credit Scoring AI Classification | 60 |
| Break | | 10 |
| Hour 3 — Capstone progression | V3 — RBI overlay added | 50 |
| Session close | | 10 |
| **Total** | | **180** |

## Opening hook — The most operationally consequential Indian financial sector regulation for AI deployments

> *"The RBI Master Direction on IT Governance is the single most operationally consequential regulatory document for any AI deployment in Indian banks or NBFCs. It is binding on all scheduled commercial banks, top/upper/middle layer NBFCs, and all-India financial institutions. RBI examines compliance through supervisory inspections. Today we learn its architecture, the eight functional areas it covers, and how Quintuple's canonical architecture provides structural alignment."*

This session anchors the **V3 Data Governance Specification** capstone artefact — today you add the RBI overlay to it. It is the second of the Indian regulatory Tier 2 trio (S11 DPDPA → S12 RBI → S13 IRDAI).

## Hour 1 — Block 1: What the Master Direction is and why it matters

The Reserve Bank of India (RBI) is the apex financial regulator in India. RBI directions are binding on all Regulated Entities (REs) — including all Scheduled Commercial Banks, Small Finance Banks, Payments Banks, certain Co-operative Banks, top/upper/middle layer NBFCs, Credit Information Companies, and All-India Financial Institutions (EXIM Bank, NABARD, NHB, SIDBI, NaBFID).

For organisations deploying AI in Indian financial services, the **November 2023 Master Direction is the single most operationally consequential regulatory document**. It consolidates and supersedes multiple earlier circulars including the 2016 Cyber Security Framework, establishing a unified IT governance regime that AI deployments must operate within.

**Why this matters for AI deployments:**

- AI in banking is no longer optional — credit scoring, fraud detection, KYC automation, customer service, and compliance monitoring are AI-augmented across nearly every Indian bank
- AI introduces specific risks (model risk, data dependency, explainability gaps, third-party LLM dependencies) that must be governed within the Master Direction framework
- RBI inspectors apply the Master Direction in supervisory examinations — non-compliance is enforced through ratings downgrades, restrictions, and penalties
- Indian fintech companies building products consumed by banks must satisfy the Master Direction through their bank customers

### Why every MindFleet student must understand it

| Reason | Implication |
|---|---|
| **Financial sector is the largest Indian AI compliance market** | Banks have largest compliance budgets and AI deployment volumes |
| **Master Direction frames AI as IT discipline** | AI deployments are governed under IT governance, not as a separate regime |
| **Building on DPDPA + Master Direction = operational ceiling** | Quintuple's depth on both regulations creates compounding competitive advantage |
| **Career relevance** | Every professional working with AI in Indian banking/NBFCs must operate within Master Direction |

### Applicability

The Master Direction applies to:
- All Commercial Banks (excluding Regional Rural Banks)
- All Small Finance Banks
- All Payments Banks
- All Local Area Banks
- Selected Primary (Urban) Co-operative Banks (Tier 3 and Tier 4)
- Top, Upper, and Middle Layer NBFCs (per Scale Based Regulation Framework)
- All Credit Information Companies
- All India Financial Institutions (EXIM, NABARD, NHB, SIDBI, NaBFID)

The Master Direction does NOT apply to:
- Regional Rural Banks (separate framework)
- Tier 1 and Tier 2 Co-operative Banks (proportionate framework)
- Base Layer NBFCs (proportionate framework)

### Layer B discipline reminder

This chapter teaches binding RBI regulation. The authoritative source is the Master Direction itself plus subsequent RBI circulars amending it. For specific compliance, organisations should engage qualified compliance counsel familiar with RBI supervisory practice.

## Hour 1 — Block 2: The nine functional areas and their obligations

### IT Governance Framework

The Board of the RE is **ultimately accountable** for IT governance. Specific Board responsibilities include:
- Approving IT Strategy and Policy aligned with business strategy
- Constituting IT Strategy Committee (board-level) with majority independent directors
- Constituting IT Steering Committee (executive-level) for implementation
- Ensuring adequate resources for IT function
- Reviewing IT-related risks periodically

### IT Strategy and Policy

REs must have:
- Documented IT Strategy aligned with business strategy
- IT Policy covering all functional areas of the Master Direction
- Periodic review (minimum annual) by Board / IT Strategy Committee
- IT Strategy implementation roadmap with measurable milestones

### IT and Cyber Risk Management

Comprehensive risk management framework covering:
- Risk identification specific to IT and cyber threats
- Risk assessment with severity and likelihood
- Risk treatment (mitigate, transfer, accept, avoid)
- Continuous monitoring of IT and cyber risks
- Reporting to Board / Risk Management Committee
- Integration with enterprise risk management

### Information Security Controls

The Master Direction requires comprehensive information security controls:
- Information Security Policy and supporting procedures
- Chief Information Security Officer (CISO) — designated, qualified, board-reporting
- Information security training for all personnel
- Access control with role-based and need-to-know principles
- Cryptographic controls for sensitive data
- Network security including segmentation, monitoring, intrusion detection/prevention
- Endpoint security
- Vulnerability management with periodic assessment
- Security testing including penetration testing
- Data classification and handling
- Secure configuration management

### IT Operations and Service Management

Operational requirements include:
- Capacity management
- Change management with appropriate approval gates
- Configuration management with documented baselines
- Problem and incident management with root cause analysis
- IT asset management
- Service level management with documented SLAs
- Documentation maintenance

### Business Continuity and Disaster Recovery (BCM-DR)

The Master Direction requires:
- Documented BCM-DR policy and plan
- Recovery Time Objective (RTO) and Recovery Point Objective (RPO) defined per service
- Disaster Recovery (DR) site at adequate distance from Primary Data Centre
- Periodic DR drills (typically quarterly to annually depending on system criticality)
- Backup procedures with verified restoration
- Crisis management framework

### IT and Information System (IS) Audit

REs must conduct:
- Internal IS Audit (in-house or co-sourced) covering full Master Direction scope
- External IS Audit periodically (frequency based on RE size and risk profile)
- Audit findings tracking with closure verification
- Independent IS Audit function (not reporting to IT operations)
- Concurrent audit for high-risk areas

### IT Outsourcing and Third-Party Risk

For outsourced IT services (including cloud, SaaS, and AI vendor relationships):
- Outsourcing policy with Board approval
- Due diligence on vendor before engagement
- Service Level Agreement (SLA) with measurable parameters
- Right to audit clause
- Exit strategy with reversibility provisions
- Concentration risk monitoring (no over-dependence on single vendor)
- Cross-border outsourcing additional approvals
- Material outsourcing reporting to RBI

**Critical for AI deployments:** LLM API consumption (OpenAI, Anthropic, etc.) typically constitutes IT outsourcing with cross-border data flow implications.

### Cyber Resilience and Incident Management

The Master Direction requires:
- Cyber Crisis Management Plan
- 24/7 monitoring with Security Operations Centre (SOC) — in-house or managed
- Incident detection and response procedures
- Cyber incident reporting to RBI within prescribed timelines
- Post-incident root cause analysis
- Threat intelligence consumption and application
- Cyber resilience testing including tabletop exercises

## Hour 1 — Block 3: Data localisation, AI tensions, the integration map

### Data localisation implications

While the Master Direction does not itself impose data localisation, it operates alongside RBI's earlier directive (April 2018, "Storage of Payment System Data") requiring payment system data to be stored only in India. This combined regulatory regime means:

| Data class | Localisation status |
|---|---|
| Payment system data | India-only storage (RBI April 2018 directive) |
| Customer information (general) | Subject to DPDPA cross-border transfer rules; sectoral restrictions may apply |
| KYC data | Often retained in India per sector practice |
| Operational logs | No specific localisation requirement; Master Direction security requirements apply |
| Model training data | Subject to underlying data class restrictions |

**Operational implication for AI deployments:** Banks operating with LLM APIs hosted outside India face strategic choices — Indian-deployed model alternatives, on-premise model deployment, or careful data scope limitation for cross-border API calls.

### The AI-specific operational tensions

Banks deploying AI under the Master Direction face specific operational tensions:

| Tension | Source | Operational resolution |
|---|---|---|
| Cross-border LLM API consumption vs material outsourcing reporting | LLM APIs (OpenAI/Anthropic/Google) are typically hosted outside India | Report as material outsourcing; assess concentration risk; consider Indian-deployed alternatives or on-premise deployment |
| Explainability vs LLM black-box behaviour | Master Direction requires audit-grade explanation | Adopt explanation augmentation (LIME, SHAP); document model limitations explicitly; maintain human-in-loop for high-impact decisions |
| Continuous model updates vs change management | LLM vendors push updates without RE approval | Pin model versions where possible; subscribe to release notes; treat material model changes as IT changes requiring approval |
| Data lineage vs RAG retrieval | RAG architecture retrieves heterogeneous content per query | [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 2 — every retrieved document logged with provenance |
| Incident classification for AI-specific failures | AI failures (hallucination, drift) don't fit traditional IT incident categories | Extend incident taxonomy per [[V1.1.1_AI-Risk-Periodic-Table]] R-C4 family |

### RBI-Quintuple integration map

| Master Direction Section | Quintuple Operational Implementation |
|---|---|
| IT Governance Framework | [[G1_Quintuple-Persona-Mesh-Architecture]] — distributed ownership; masterpod/ctopod/ethicspod/legalpod board-level coverage |
| IT Strategy and Policy | Documentation discipline per [[02_Hybrid-IP-Doctrine]] + per-persona specifications |
| IT and Cyber Risk Management | [[V1.1.1_AI-Risk-Periodic-Table]] for risk identification + [[G2_Quintuple-Governance-Cycle]] for risk lifecycle management |
| Information Security Controls | [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillars 1, 4, 5 + [[V1.2.1_OWASP-Top-10-LLM]] for AI-specific defences |
| IT Operations / Change / Incident | [[G2_Quintuple-Governance-Cycle]] Stage 2 (Approve) for change gating + Stage 4 (Audit) for incident traceability |
| BCM-DR | Out of canonical scope — RE-specific BCM-DR implementations remain organisational responsibility; Quintuple supports through multi-zone deployment options |
| IT and IS Audit | [[G3_Quintuple-Protocol-Stack]] audit logs provide AI-specific audit substrate; [[G2_Quintuple-Governance-Cycle]] Stage 4 (Audit) supports concurrent audit |
| Outsourcing and Third-Party Risk | [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 2 (Lineage) — vendor and source tracking for material outsourcing reporting |
| Cyber Resilience | [[V1.1.1_AI-Risk-Periodic-Table]] C5 (Technology Risk) + C8 (External Risk) + [[V1.2.1_OWASP-Top-10-LLM]] adversarial defences |

**Strategic observation:** Quintuple's canonical architecture provides operational implementations across Master Direction functional areas because both were designed for the same operational reality (governed enterprise IT). Banks deploying MindFleet inherit substantial Master Direction alignment as a structural property.

### The Tier 2 framing — from statute to operation

The distinction matters because RBI enforcement against banking sector IT governance is operationally active. Section 35A inspections target weak governance posture; sanctions include monetary penalties (₹50 lakh - ₹5 crore typical range), restrictions on new business activities, and reputational damage that affects depositor confidence.

The Master Direction does not directly address AI/ML deployments — its scope is IT governance generally. But banking AI deployments (credit scoring, fraud detection, customer service AI, regulatory reporting automation) almost always involve Critical IT Systems and trigger the full governance framework. Tier 2 graduates must translate AI-specific deployment decisions into Master Direction compliance pattern.

Layer B Tier 2 RBI graduates progress to:
- **CIO / CTO** roles at Indian banks, NBFCs, payment system operators
- **CISO / Head of IT Risk** roles in regulated entities
- **IT auditor** roles (internal audit, big-4 audit practice)
- **Compliance officer** with technology specialisation
- **Regulatory consulting** roles at IT governance consulting firms
- **Banking technology vendor** roles where regulatory compliance is a product requirement

## Hour 2 — Case Study 1: The Credit Scoring AI Classification

> **Source:** T2.V3.2.2 §3 — Session 1, Case Study 1 (compression boundary — this is the session's single worked case; internal Session 2's and Session 3's cases are Tier 3 mentored-sprint content).

**Why this case:** The chapter's narrative arc builds on this classification — T2.V3.2.2 Session 1 (Critical IT Systems Classification) is the foundation Session 2 (Third-Party AI Vendor Risk) and Session 3 (Inspection Defence) build on. The classification decision is cross-referenced forward by Case Study 4's inspector question: *"How does the Risk Register entry for AI bias risk connect to the credit scoring system you're operating?"* and backward by Case Study 2 opening "Same NBFC deploys an AI customer service chatbot." The canonical learning outcome prioritises it — LO-T2-S1-1 requires students to **Apply** the Critical IT Systems classification criteria to ambiguous AI deployments. Credit scoring is the canonical banking AI deployment archetype: it is customer-impacting, bureau-reporting, and portfolio-critical.

**The session structure (90 minutes):**

### Step 1 — Independent classification analysis (10 min)

Each student independently applies the four criteria to the credit scoring AI:

| Criterion | Assessment | Reasoning |
|---|---|---|
| Customer-facing impact | High / Medium / Low | Direct customer outcome (loan decision) |
| Internal operations impact | High / Medium / Low | Replaces manual underwriting process |
| Regulatory reporting impact | High / Medium / Low | Affects credit assessment data reported to bureaus |
| Systemic risk implications | High / Medium / Low | Failure propagates to loan portfolio quality |

### Step 2 — Small group consolidation (15 min)

Teams compare assessments. Most teams will reach: Critical IT System classification.

### Step 3 — The harder question (15 min)

Trainer poses: *"You've classified as Critical IT System. Now operationalise the consequences. Specifically: which Master Direction obligations apply, what does each obligation require for this AI system, and what's the operational cost?"*

Teams produce an obligation map:

| Master Direction obligation | AI-specific operational requirement | Cost/effort |
|---|---|---|
| Board IT Strategy Committee oversight | Annual Board review of AI system performance and risk | Quarterly artefacts + annual deep review |
| CIO/CISO accountability | Named accountability for AI system; reported in CIO/CISO reports | Operational ownership |
| Documented IT Strategy | AI deployment must align with documented strategy | Strategy alignment artefact |
| Risk management framework | AI-specific risk assessment per [[V1.1.1_AI-Risk-Periodic-Table]] | Risk register integration |
| Information Security framework | Security controls per [[V1.2.1_OWASP-Top-10-LLM]] | Security architecture |
| BCP/DR for Critical IT Systems | AI system recovery capability with documented RTO/RPO | DR architecture investment |
| Audit by Internal Audit Function | Independent audit of AI system controls | Annual audit engagement |
| Third-party risk management | If AI uses external models/APIs, third-party governance applies | Vendor management overhead |
| Regulatory reporting | AI system fits into IT governance reporting to Board | Reporting integration |

### Step 4 — Trainer-facilitated synthesis (20 min)

Canonical observations:

> *"The Critical IT Systems classification triggers the full Master Direction obligation set. This is not negotiable. The Tier 2 critical insight: AI deployment economics must include compliance cost from the design phase. Treating compliance as post-deployment addition produces hostile compliance posture and inspection vulnerability.*
>
> *The mature design pattern: design the AI deployment as Critical IT System from inception. Build governance into the architecture rather than overlaying it. Specifically:*
>
> *(1) Board oversight artefacts produced as standard outputs of AI governance cycle (per [[G2_Quintuple-Governance-Cycle]] Stage 4 Audit)*
>
> *(2) CIO/CISO accountability hardwired into deployment approval gates*
>
> *(3) Risk register integration via [[V1.1.1_AI-Risk-Periodic-Table]] taxonomy from day one*
>
> *(4) Security architecture aligned with [[V1.2.1_OWASP-Top-10-LLM]] from prototype phase*
>
> *(5) BCP/DR capability designed in, not retrofitted*
>
> *Compliance-as-design produces inspection-grade evidence as a side effect. Compliance-as-overlay produces forensic exercises during inspection."*

### Tier 2 Pedagogical Note

The case teaches **classification as defensible judgment, not calculation**. The mature posture documents the reasoning behind the classification decision; the decision is correct if it can be defended. Designing the AI deployment as Critical IT System from inception makes compliance a structural property rather than a retrofit.

## Break

## Hour 3 — Capstone progression: V3 — RBI overlay added

### What this session contributes to your capstone

This is the capstone progression hour. Your capstone anchors to the **V3 Data Governance Specification** artefact for the deployment context you selected in Session 4. Today's DT-00 contribution is: **RBI overlay added (if applicable to student's chosen sector)**.

### The artefact structure (per T2.V3.2.2 §6)

**Capstone title:** Comprehensive Banking IT Governance Programme for AI Deployment

**Student task:** Each Tier 2 student selects a banking AI deployment context (their employer, real case study, or designed archetype) and produces a complete IT governance programme that would withstand RBI inspection.

```yaml
capstone_banking_it_governance_programme:
  enterprise_context:
    institution_profile: "Bank / NBFC / Payment system operator"
    ai_deployment: "Specific AI system"
    business_purpose: "..."
    customer_impact: "..."

  classification_decision:
    critical_it_system_status: "Critical / Non-Critical / Contingent"
    classification_reasoning: "Per Master Direction criteria"
    documentation_pattern: "..."

  governance_architecture:
    board_it_strategy_committee:
      charter: "..."
      composition: "..."
      decision_authority: "..."
      meeting_cadence: "..."
      artefact_suite: ["..."]

    it_steering_committee:
      composition: "..."
      mandate: "..."
      reporting_line: "..."

    cio_accountability:
      named_executive: "..."
      performance_objectives: ["..."]
      reporting_pattern: "..."

    ciso_accountability:
      named_executive: "..."
      independence_safeguards: ["..."]
      reporting_pattern: "..."

  risk_management:
    # Integration with V1.1.1 Risk Periodic Table
    ai_specific_risks_identified: ["..."]
    mitigation_architecture: "..."
    monitoring_indicators: ["..."]
    escalation_triggers: ["..."]

  controls_architecture:
    security_controls: "Per V1.2.1 OWASP Top 10 LLM"
    access_controls: "Per V3.1.1 Pillar 5"
    audit_logging: "Per V3.1.1 Pillar 8"
    data_localisation: "Per RBI Payment Data Localisation"

  bcp_dr:
    rto_target: "..."
    rpo_target: "..."
    dr_architecture: "..."
    testing_cadence: "..."
    last_tested: "..."

  third_party_governance:
    vendor_portfolio: ["..."]
    dd_framework: "Per Session 2 framework"
    ongoing_governance: "..."
    exit_strategy: "..."

  audit_framework:
    internal_audit_engagement: "..."
    external_audit_engagement: "..."
    rbi_inspection_readiness: "..."

  dpdpa_overlay:
    # Integration with V3.2.1 DPDPA
    consent_architecture: "..."
    cross_border_transfer: "..."
    breach_response: "..."

  inspection_readiness:
    evidence_repositories: ["..."]
    documentation_discipline: "..."
    audit_trail_quality: "..."

  ongoing_evolution:
    regulatory_change_tracking: "..."
    technology_evolution_management: "..."
    governance_review_cadence: "..."
```

### Capstone work (45 min)

Using your selected banking AI deployment context, draft the **RBI overlay** as the DT-00 contribution to your V3 Data Governance Specification:

1. **Classification decision** — apply the Hour 2 criteria to your deployment; document reasoning per the defensible-judgment discipline.
2. **Governance architecture** — Board IT Strategy Committee charter, CIO/CISO accountability, meeting cadence and artefact suite.
3. **Obligation map** — walk the nine functional areas from Hour 1 and record obligation → AI-specific requirement → cost/effort for your deployment.
4. **Pillar integration** — map each functional area to its supporting canon (per the Hour 1 integration map).
5. **Inspection readiness** — document evidence repositories so the programme withstands RBI inspection.

Apply the Tier 2 discipline from Hour 2: classification is a defensible judgment, not a calculation — documentation is the operational compliance.

Your response has been recorded.

### Artefact contribution and defence note

- Written artifact submitted electronically
- 20-minute oral defence with 10-minute RBI-inspection-simulated Q&A from 2 examiners
- Examiners draw from Session 3 canonical inspector questions + capstone-specific probes
- Pass threshold and weighting: maintained in the delivery marking scheme [[T2.V3.2.2_RBI-Master-Direction_Tier-2-Delivery]].
- This session's contribution is the **RBI overlay** (initial draft); it is refined through S13 and reviewed for integration at S14

## Session close

**Comprehension check (1 sentence in chat):** What distinguishes a Critical IT System under the Master Direction from a system that merely has high user volume?

**Deferred to direct canon reference:** T2.V3.2.2 internal Sessions 2 and 3 (Third-Party AI Vendor Risk and RBI Inspection Defence) — taught in the Tier 3 mentored sprint.

**Preview of Session 13:** Session 13 delivers the IRDAI Information and Cyber Security Guidelines at Tier 2 depth (V3.2.3), the insurance-sector sibling of this chapter — including the claims fraud detection AI classification and the ISC Committee inspection defence.

**Integration with Session 14:** Your V3 Data Governance Specification now carries the DPDPA obligation register (S11) and the RBI overlay (S12). Session 14 reviews all three overlays together and closes the V3 artefact.

> **End of WS-T2-S12.** The RBI Master Direction converted from binding regulatory text into an operational banking IT governance capability — Critical IT Systems classification, Board governance architecture, and inspection readiness.
