# DPDPA 2023 — Tier 2 Depth

> **Lesson:** WS-T2-S11 · Session 11 of 15 · Tier 2
> **Primary canon:** V3.2.1 — DPDPA 2023 (foundational) + T2.V3.2.1 — DPDPA 2023 Tier 2 Expansion
> **Source canon:** `03_Canon-Layer-B/V3.2.1_DPDPA-2023.md` + `04_Canon-Layer-C/Tier-2-Expansions/T2.V3.2.1_DPDPA-2023_Tier-2.md`
> **Source session architecture:** `06_Delivery-Toolkit/Tier2/WS-T2-DT-00_Master-Programme-Architecture.md`
> **Duration:** 180 minutes (segments below)

**Tier 2 objective:** Students can operate under DPDPA 2023 in real conditions — making consent architecture decisions when statute is silent on specifics, distinguishing valid consent from procedurally compliant but operationally hollow consent, handling consent-withdrawal complications including derived data, and producing operational compliance artefacts — and can add the DPDPA obligation register to their V3 Data Governance Specification capstone artefact for their chosen deployment context.

**Coverage this lesson (compression boundary):** This single 180-minute platform session establishes the **full DPDPA 2023 framework** from the V3.2.1 canon at Tier 2 depth in Hour 1 — Data Fiduciary obligations (Sections 4–10), Data Principal rights (Sections 11–15), children's data (Section 9), cross-border transfer (Section 16), Data Protection Board enforcement, and the penalty schedule — no obligation is truncated. Hour 2 delivers ONE worked case study from T2.V3.2.1: Case Study 1 — The Multi-Purpose Consent Architecture (internal Session 1, Consent Architecture Under Ambiguity) — the case whose consent-architecture domain is probed by Case Study 4's Data Protection Board inspection (inspector question: "Show me the consent that 12,000 affected customers had given for this processing."), making it the foundational case of the chapter's arc. Internal Sessions 2 and 3 and Case Studies 2, 3 and 4 are excluded from this session, deferred to direct canon reference (T2.V3.2.1 §4 and §5) and later Tier 2 sessions — their existence is referenced here so students see the programme arc, but their content is not delivered. The full capstone artefact specification is not included (a scaffolding pointer is provided per the session's V3 contribution); the capstone marking scheme and Tier 2 assessment bank are Closed IP / internal-exclude (relocated to the paired delivery guide) and are not part of this platform lesson.

## Lesson time plan

| Block | Content | Minutes |
|---|---|---|
| Opening hook | India's first comprehensive personal data protection law | 10 |
| Hour 1 — Block 1 | What DPDPA is and why it is the Layer B foundation | 15 |
| Hour 1 — Block 2 | Data Fiduciary obligations and Data Principal rights | 15 |
| Hour 1 — Block 3 | Enforcement, penalties, the integration map | 10 |
| Hour 2 — Case Study 1 | The Multi-Purpose Consent Architecture | 60 |
| Break | | 10 |
| Hour 3 — Capstone progression | V3 — DPDPA obligation register added | 50 |
| Session close | | 10 |
| **Total** | | **180** |

---

## Opening hook — India's first comprehensive personal data protection law

The Digital Personal Data Protection Act, 2023 (DPDPA) is **India's first comprehensive personal data protection law**, applying to digital personal data processing by Data Fiduciaries. It establishes:

- Lawful basis for personal data processing
- Rights of Data Principals (data subjects)
- Obligations of Data Fiduciaries (data controllers in GDPR analogy)
- Special obligations for Significant Data Fiduciaries (SDFs)
- Data Protection Board of India for enforcement
- Penalties up to ₹250 crore per breach

> *"DPDPA is India's first comprehensive personal data protection law. It applies to every Indian deployment of any digital service that processes personal data. Penalties up to ₹250 crore per breach. As MindFleet Academy students operating in the Indian AI and data ecosystem, you must understand DPDPA in operational depth. This is also our first Layer B chapter — Indian-anchored canon — which is where the Quintuple advantage over global content providers is structurally clearest. Coursera and TCS iON can teach you GDPR. They cannot teach you DPDPA at the depth Quintuple operates inside it."*

This session anchors the **V3 Data Governance Specification** capstone artefact — today you add the DPDPA obligation register to it. It is the first of the Indian regulatory Tier 2 trio (S11 DPDPA → S12 RBI → S13 IRDAI).

## Hour 1 — Block 1: What DPDPA is and why it is the Layer B foundation

### Layer B as the Indian competitive moat

Per [[02_Hybrid-IP-Doctrine]], MindFleet Academy canon is structured across three layers:

- **Layer A** — Global Reference (NIST, EU AI Act, OWASP) — open globally; structural defensibility comes from quality of integration
- **Layer B** — Indian-Anchored (DPDPA, RBI, IRDAI, SEBI, Companies Act, sector-specific regulations) — **structurally defensible because Quintuple operates inside the Indian regulatory environment and global competitors cannot match the depth**
- **Layer C** — Quintuple Proprietary (Persona Mesh, Governance Cycle, Protocol Stack, Risk Periodic Table, Eight Pillars) — Quintuple-authored intellectual property

V3.2.1 is the **FIRST Layer B canonical chapter** — it establishes the Layer B authoring discipline that all subsequent Indian-anchored regulatory chapters follow.

**The strategic significance of activating Layer B:** Layer B is where MindFleet Academy curriculum becomes genuinely defensible against Coursera, TCS iON, Infosys Springboard, NIIT, and global content providers. They cannot author DPDPA depth at this quality because they do not operate inside the Indian regulatory environment with deployed Indian customers. Layer B canon is **Quintuple's structural competitive moat in education**.

This chapter establishes the Layer B authoring pattern that all subsequent Indian regulatory chapters follow:
- Indian regulatory source authoritatively attributed
- Indian deployment context throughout (Indian customers, Indian sectors, Indian regulators)
- Integration with Quintuple canon (which itself was designed for Indian operational context)
- Defensibility argument: this depth is genuinely hard to replicate

### Layer B attribution discipline

This chapter teaches binding Indian law. Like Layer A discipline:
- The authoritative source is the DPDPA itself
- Quintuple's contribution is structured pedagogy + integration with operational canon
- For actual DPDPA compliance, organisations should consult the Act, MeitY notifications, and qualified Indian legal counsel

**Distinction from Layer A:** Layer B teaches Indian regulations Quintuple operationally lives inside. The teaching depth and operational specificity are higher because Quintuple's deployed customers are subject to these regulations daily. This depth-of-context is the Layer B differentiator.

### Tier 2 audience targeting — distinctive to Layer B

Layer B Tier 2 graduates progress to specific roles that Layer C Tier 2 does not directly produce:

- **DPO (Data Protection Officer)** roles at SDFs — DPDPA mandates DPO appointment for SDFs; market demand is structurally growing
- **Compliance lead** at AI-deploying enterprises across BFSI, healthcare, edtech, retail
- **Privacy engineering** roles where consent architecture meets technical implementation
- **Regulatory affairs** at AI consulting / law firm intersections
- **In-house counsel** with privacy specialisation at Indian enterprises

### Why every MindFleet student must understand DPDPA

| Reason | Implication |
|---|---|
| **Indian deployments default to DPDPA jurisdiction** | Any AI system processing personal data of persons in India triggers DPDPA |
| **Sector regulations build on DPDPA** | RBI, IRDAI, SEBI, MeitY guidelines reference DPDPA as the baseline |
| **Cross-border data flows affected** | DPDPA constrains data export to countries on Indian government negative list |
| **Career relevance** | Every Indian professional working with personal data in any sector must understand DPDPA |

### Key DPDPA Definitions

The Act uses specific Indian terminology that diverges from GDPR usage:

| DPDPA Term | GDPR Equivalent | Definition under DPDPA |
|---|---|---|
| **Data Principal** | Data Subject | Individual to whom personal data relates |
| **Data Fiduciary** | Data Controller | Person who determines purpose and means of processing |
| **Data Processor** | Data Processor | Person who processes data on behalf of Data Fiduciary |
| **Personal Data** | Personal Data | Any data about an individual identifiable by or in relation to such data |
| **Digital Personal Data** | (no exact equivalent) | Personal data in digital form |
| **Significant Data Fiduciary (SDF)** | (no exact equivalent) | Data Fiduciary designated by government based on factors like volume and sensitivity |
| **Consent Manager** | (no exact equivalent) | Registered intermediary enabling Data Principal consent management |

### Scope (Section 3)

DPDPA applies to:
- Processing of digital personal data within India
- Processing outside India if connected to offering goods/services to Data Principals in India

DPDPA does NOT apply to:
- Non-digital personal data
- Personal data processed by individuals for personal/domestic purposes
- Personal data that has been made publicly available by Data Principal or under law
- Research, archiving, or statistical purposes meeting specified conditions

## Hour 1 — Block 2: Data Fiduciary obligations and Data Principal rights

The core operational obligations for Data Fiduciaries:

### Lawful Processing (Section 4)

Personal data may be processed only:
- For a lawful purpose for which Data Principal has given consent, OR
- For certain "legitimate uses" specified in Section 7 (legal obligations, medical emergencies, employment, public interest, etc.)

### Notice to Data Principal (Section 5)

Before processing or at the time of seeking consent, Data Fiduciary must provide notice including:
- Personal data and purpose for which to be processed
- Manner in which Data Principal may exercise rights
- Manner in which Data Principal may make complaint to Data Protection Board

### Consent (Section 6)

Consent must be:
- Free, specific, informed, unconditional, unambiguous
- Given through clear affirmative action
- Limited to the personal data necessary for the purpose
- Withdrawable at any time (with equal ease as giving)

If processing is based on consent and consent is withdrawn, Data Fiduciary must cease processing within reasonable time unless retention is required by law.

### Data Fiduciary Obligations (Section 8)

Comprehensive obligations including:
- Implement appropriate technical and organisational measures (Section 8(4))
- Take reasonable security safeguards (Section 8(5))
- Notify Data Protection Board and affected Data Principals of personal data breach (Section 8(6))
- Erase personal data when purpose served or consent withdrawn (Section 8(7))
- Maintain accuracy and completeness (Section 8(3))
- Appoint Data Protection Officer for SDFs

### Children's Data (Section 9)

For children (defined as individuals below 18 years of age):
- Verifiable consent of parent/lawful guardian required before processing
- Prohibition on tracking, behavioural monitoring, targeted advertising directed at children
- Exemption for processing necessary for child welfare or notified by Central Government

### Significant Data Fiduciary (Section 10)

Government may designate Data Fiduciaries as SDFs based on:
- Volume and sensitivity of personal data processed
- Risk to rights of Data Principal
- Potential impact on sovereignty and integrity of India
- Risk to electoral democracy
- Security of the State and public order

SDF additional obligations:
- Appoint Data Protection Officer based in India
- Independent Data Auditor for annual audit
- Periodic Data Protection Impact Assessment (DPIA)

### Data Principal Rights (Sections 11-15)

Five rights of Data Principals under DPDPA:

### Right to Information (Section 11)
Data Principal has the right to obtain from Data Fiduciary:
- Confirmation that personal data is being processed
- Summary of personal data being processed and processing activities
- Identities of all other Data Fiduciaries and Data Processors with whom personal data has been shared
- Any other information as may be prescribed

### Right to Correction and Erasure (Section 12)
Data Principal has the right to:
- Correction of inaccurate or misleading personal data
- Completion of incomplete personal data
- Updating of personal data
- Erasure of personal data no longer necessary for purpose (subject to legal retention requirements)

### Right of Grievance Redressal (Section 13)
Data Principal has the right to readily available means of grievance redressal:
- Data Fiduciary must respond within prescribed period
- If unsatisfied, Data Principal may complain to Data Protection Board

### Right to Nominate (Section 14)
Data Principal has the right to nominate another individual to exercise rights in event of death or incapacity.

### Duties of Data Principal (Section 15)
DPDPA uniquely imposes duties on Data Principals:
- Comply with applicable laws while exercising rights
- Not impersonate another person
- Not suppress material information when providing data
- Not register false or frivolous grievance
- Furnish only authentic information when exercising rights

**This dual rights+duties framework is distinctive to DPDPA**, distinguishing it from GDPR which imposes obligations only on data controllers/processors.

### Cross-Border Data Transfer (Section 16)

Personal data may be transferred outside India to any country except those notified by Central Government as restricted.

**Strategic operational implication:** The Indian government maintains a "negative list" approach (transfer is permitted except to listed countries) rather than GDPR's "adequacy decision" approach (transfer permitted only to adequacy-determined countries). Operationally simpler but requires ongoing monitoring of the restricted-country list.

**For Quintuple deployments:** Most international data transfers from India remain permissible. Specific country restrictions must be monitored; sector-specific regulators (RBI, IRDAI) may impose additional restrictions on top of DPDPA baseline.

## Hour 1 — Block 3: Enforcement, penalties, the integration map

### Enforcement — Data Protection Board (Chapter V)

The **Data Protection Board of India** is the regulatory enforcement body. Its powers and functions include:
- Conduct inquiries into complaints
- Direct urgent remedial or preventive action in case of breach
- Impose financial penalties
- Issue directions binding on Data Fiduciaries

**The Board is intended to be a digital-by-design regulator** — complaints, inquiries, and proceedings primarily online. This is a structural innovation in Indian regulatory architecture aligned with the Digital India initiative.

### Penalties (Chapter VI, Schedule)

DPDPA penalties are scheduled in the Act:

| Breach type | Maximum penalty |
|---|---|
| Failure to protect personal data leading to breach | ₹250 crore |
| Failure to notify breach to Board and Data Principals | ₹200 crore |
| Failure regarding children's data | ₹200 crore |
| Failure to comply with additional obligations as SDF | ₹150 crore |
| Failure regarding Data Principal duties | ₹10,000 |
| Other breaches | ₹50 crore |

**Operational implication:** DPDPA penalties scale with breach severity but remain bounded (unlike GDPR's percentage-of-turnover framework). For most Indian organisations, ₹250 crore is a material penalty; for the largest organisations it is meaningful but proportionate.

### DPDPA-Quintuple integration map

| DPDPA Element | Quintuple Operational Implementation |
|---|---|
| Section 4 Lawful processing | [[G2_Quintuple-Governance-Cycle]] Stage 1 (Draft) — purpose definition and lawful basis selection |
| Section 5 Notice | [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 6 (Metadata) + Pillar 8 (Compliance) — notice templates as governed assets |
| Section 6 Consent | Consent management infrastructure; [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 7 (Lifecycle) — consent state tracked through data lifecycle |
| Section 8(4) Technical and organisational measures | [[V3.1.1_Eight-Pillars-of-Data-Governance]] all 8 pillars + [[G3_Quintuple-Protocol-Stack]] |
| Section 8(5) Security safeguards | [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 4 (Security & Privacy) |
| Section 8(6) Breach notification | [[G2_Quintuple-Governance-Cycle]] Stage 4 (Audit) detection → Stage 5 (Learn) reporting workflow |
| Section 8(7) Erasure | [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 7 (Lifecycle & Retention) — secure deletion workflows |
| Section 9 Children's data | ethicspod (per [[G1_Quintuple-Persona-Mesh-Architecture]]) ownership; specific protocol for children's data |
| Section 10 SDF obligations | If MindFleet client designated SDF — Data Protection Officer engagement; annual independent audit; DPIA via [[G2_Quintuple-Governance-Cycle]] |
| Section 11-15 Data Principal rights | Operational workflows for each right; [[G2_Quintuple-Governance-Cycle]] integration |
| Section 16 Cross-border transfer | Vendor selection discipline; ongoing restricted-country monitoring |

**Strategic observation:** Quintuple's canonical architecture was designed for the Indian regulatory environment from the foundation. DPDPA alignment is structural, not retrofitted. This is a Layer B competitive moat in operational form.

### The Tier 2 framing — from statute to operation

[[V3.2.1_DPDPA-2023]] (Tier 1) teaches **what DPDPA requires** — Data Fiduciary obligations, Data Principal rights, consent architecture, Significant Data Fiduciary (SDF) classification, penalty structure. Students leaving Tier 1 can navigate the statutory framework.

This Tier 2 expansion teaches **how to operate under DPDPA in real conditions** — making consent architecture decisions when statute is silent on specifics, navigating ambiguous SDF classification calls, handling cross-border data transfer scenarios where DPDPA Section 16 interacts with sectoral regulation, defending compliance posture during Data Protection Board inspection, and producing operational artefacts (consent notices, DPO appointment files, breach response runbooks).

The distinction matters because DPDPA compliance failures are typically not statutory ignorance — they are operational mistranslations of statutory text into deployable systems. The Tier 1 graduate knows the law; the Tier 2 graduate operates compliance under it.

### Pre-prepared Q&A questions

| Pause | Question |
|---|---|
| **Pause 1 (15 min)** | "DPDPA distinguishes 'Data Fiduciary' (controller) from 'Data Processor.' If a Quintuple-deployed persona at a client processes personal data — is Quintuple the Data Fiduciary, the Data Processor, or neither? Justify your answer with reference to Section 2(i) and (k)." |
| **Pause 2 (35 min)** | "Section 9 imposes special obligations for children's data. Children are defined as below 18. How does this differ from GDPR's age threshold? What operational implication does this have for Indian deployment of AI systems?" |
| **Pause 3 (45 min)** | "Section 15 imposes duties on Data Principals — a unique feature of DPDPA. What is the rationale for this dual rights+duties framework, and how does it change operational design compared to GDPR-aligned systems?" |

## Hour 2 — Case Study 1: The Multi-Purpose Consent Architecture

> **Source:** T2.V3.2.1 §3 — Session 1, Case Study 1 (compression boundary — this is the session's single worked case study; internal session timing 90 minutes is compressed to this 60-minute hour; step timings rescaled 20/25/20/15/10 → 15/15/15/10/5).

**Setting:** An Indian healthtech startup operates a diagnostic platform. The platform processes personal data for: (a) primary purpose — diagnostic consultation, (b) secondary purpose — AI model training to improve diagnostic accuracy, (c) tertiary purpose — research partnerships with academic institutions, (d) operational purpose — internal analytics for product improvement, (e) regulatory purpose — compliance reporting to drug regulators where adverse events surface.

DPDPA Section 6 requires consent be "free, specific, informed, unconditional, unambiguous, with clear affirmative action." Section 6(2) further requires consent be limited to specified purpose.

**Why this case:** The chapter's narrative arc builds on consent architecture — Session 1 (Consent Architecture Under Ambiguity) → Session 2 (SDF Classification) → Session 3 (Breach Response and Board Inspection Defence) — and the arc's culminating inspection tests the consent architecture this case establishes. Case Study 4's (internal Session 3) inspector question set includes:

| Inspector question | What it tests |
|---|---|
| "Show me the consent that 12,000 affected customers had given for this processing." | Consent architecture quality |

The canonical observation framing that inspection (from T2.V3.2.1 §5): "Strong inspection postures share: ... (e) integration with broader compliance architecture (consent records, access controls, lineage)." This is also the case the foundational chapter's own Tier 2 outcomes prioritise — LO-T2-5 requires students to **Design** consent collection and management workflows compliant with Section 6. This chapter contains no explicit "as in Case N" cross-reference between cases; the arc-foundation and Case 4 probe are the priority signal.

**The session structure (90 minutes):**

### Step 1 — Independent consent architecture design (15 min)

Each student independently designs a consent architecture for this platform. Must address: (a) how consent is collected, (b) what notice is provided, (c) how consent is segmented across purposes, (d) how consent withdrawal is handled, (e) what happens to derived data (AI model weights) if consent is withdrawn.

Your response has been recorded.

### Step 2 — Small group consolidation (15 min)

Teams of 4-5 compare designs. Identify three patterns:
- Granular consent (separate consent per purpose, each rejectable)
- Bundled consent (single consent across all purposes — Tier 1 students often default here)
- Hybrid consent (mandatory baseline + optional secondary purposes)

Teams critique each pattern against DPDPA Section 6 requirements.

Your response has been recorded.

### Step 3 — Trainer-facilitated reveal (15 min)

Trainer presents the canonical analysis:

> *"The bundled consent pattern is operationally tempting but legally fragile. DPDPA Section 6(2) requires consent limited to specified purpose. Bundling purposes A through E in single consent fails the 'specific' requirement and is non-severable under withdrawal scenarios.*
>
> *The granular consent pattern is legally robust but operationally costly — high user friction, potential to lose data principals at consent stage.*
>
> *The hybrid pattern is the canonical operational solution: mandatory consent for primary purpose (diagnostic consultation) without which service cannot be delivered, optional consents for secondary purposes (AI training, research, analytics) each separately rejectable. Section 7(g) 'legitimate use' provisions may cover some operational purposes (compliance reporting) without requiring consent.*
>
> *The hard question Tier 2 students must answer: which secondary purposes are 'specified' enough to satisfy Section 6(2), and which are too vague? 'AI model training' is borderline — what specific AI models, what specific use? 'Research partnerships' is too vague — research by whom, for what purpose, with what data? Tier 2 design discipline: specificity requirement applies to consent text, not just consent mechanism."*

### Step 4 — The withdrawal complication (10 min)

Trainer poses the operational follow-up:

> *"A data principal withdraws consent for AI training six months after data was used to train a model. The model weights now embed information derived from this data principal's data. What is the operational obligation?*
>
> *DPDPA Section 6(6) requires cessation of processing after consent withdrawal. Does this require model retraining without this data principal's data? The statute is silent on derived data.*
>
> *Mature DPO position: document the operational decision (whether to retrain or not) with reasoning grounded in proportionality (cost of retraining vs. data principal harm). Maintain audit trail of withdrawal request and operational response. Consult Data Protection Board guidance as it emerges. The principle: when statute is silent, document defensible reasoning."*

Your response has been recorded.

### Step 5 — Reflection (5 min)

Discussion: What organisational discipline supports granular consent at scale? What technical architecture (per [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 5 Access controls) enables consent enforcement?

### Tier 2 Pedagogical Note

The case distinguishes **valid consent** from **procedurally compliant but operationally hollow consent**. The hybrid pattern is the canonical operational solution; specificity must be enforced in the consent text, not just the consent mechanism.

## Break

## Hour 3 — Capstone progression: V3 — DPDPA obligation register added

### What this session contributes to your capstone

This is the capstone progression hour. Your capstone anchors to the **V3 Data Governance Specification** artefact for the deployment context you selected in Session 4. Today's DT-00 contribution is: **DPDPA obligation register added**.

### The artefact structure (per T2.V3.2.1 §6)

The canonical DPDPA Operational Compliance Programme structure — the obligation register this session adds sits inside this artefact:

**Capstone title:** Comprehensive DPDPA Operational Compliance Programme for a Specific Indian Enterprise

**Student task:** Each Tier 2 student selects an Indian enterprise context (their employer, real case study, or designed archetype) and produces a complete DPDPA operational compliance programme that would withstand Data Protection Board inspection.

```yaml
capstone_dpdpa_compliance_programme:
  enterprise_context:
    organisation_profile: "..."
    data_processing_purposes: ["..."]
    data_principal_population: "..."
    sectoral_overlay: "..."

  data_fiduciary_classification:
    current_status: "Regular DF / Voluntary SDF Posture / Notified SDF"
    classification_reasoning: "..."
    escalation_triggers: ["..."]

  consent_architecture:
    consent_collection_mechanism: "..."
    consent_segmentation: "By purpose"
    notice_design: { Section 5 compliance with specifics }
    withdrawal_mechanism: "..."
    derived_data_handling: "..."
    consent_audit_logging: "..."

  section_9_children_data:
    detection_protocol: "..."
    verification_mechanism: "..."
    threshold_reasoning: "..."
    documentation_pattern: "..."

  dpo_function:
    appointment_status: "..."
    reporting_line: "..."
    operational_responsibilities: ["..."]
    independence_safeguards: ["..."]

  rights_response_architecture:
    section_11_access_right: "Response process and SLA"
    section_12_correction_right: "..."
    section_13_grievance: "..."
    section_14_nomination: "..."

  breach_response_runbook:
    first_72_hours: "Per Session 3 template"
    notification_templates: ["Board template", "Principal template"]
    escalation_pathways: "..."
    incident_pattern_tracking: "..."

  pillar_integration:
    # How DPDPA compliance integrates with V3.1.1 Eight Pillars
    pillar_1_catalog_dpdpa_role: "..."
    pillar_2_lineage_dpdpa_role: "..."
    pillar_3_quality_dpdpa_role: "..."
    pillar_4_security_dpdpa_role: "..."
    pillar_5_access_dpdpa_role: "..."
    pillar_6_metadata_dpdpa_role: "..."
    pillar_7_lifecycle_dpdpa_role: "..."
    pillar_8_compliance_dpdpa_role: "..."

  inspection_readiness:
    evidence_repositories: ["..."]
    documentation_discipline: "..."
    audit_trail_quality: "..."
    response_capability_under_inspection: "..."

  cross_border_transfer:
    section_16_compliance: "..."
    transfer_agreements: ["..."]
    notified_countries_handling: "..."

  ongoing_governance:
    review_cadence: "..."
    regulatory_change_tracking: "..."
    DPIA_trigger_conditions: ["..."]
    board_reporting_pattern: "..."
```

### Capstone work (45 min)

Using your selected deployment context, draft the **DPDPA obligation register** as the DT-00 contribution to your V3 Data Governance Specification:

1. **Enterprise context** — organisation profile, data processing purposes, data principal population, sectoral overlay.
2. **Obligation register** — walk every obligation from Hour 1 (Sections 4–10, 11–15, 16) and record for your deployment: obligation → operational implementation → owner persona → evidence that would satisfy Data Protection Board inspection.
3. **Consent architecture** — apply the Hour 2 hybrid pattern: consent segmentation by purpose, notice design, withdrawal mechanism, derived-data handling, consent audit logging.
4. **Pillar integration** — map each obligation to its supporting Eight Pillars (per the Hour 1 integration map).
5. **Inspection readiness** — document evidence repositories and documentation discipline so the register withstands the Case 4-style inspector question set.

Apply the Tier 2 discipline from Hour 2: when the statute is silent, document defensible reasoning — that documentation is the operational compliance.
Your response has been recorded.

### Artefact contribution and defence note

- Written artifact submitted electronically
- 20-minute oral defence with 10-minute Board-inspection-simulated Q&A from 2 examiners
- Examiners draw from Session 3 canonical inspector questions + capstone-specific probes
- Pass threshold and weighting: maintained in the delivery marking scheme [[T2.V3.2.1_DPDPA-2023_Tier-2-Delivery]].
- This session's contribution is the **DPDPA obligation register** (initial draft); it is refined through S13 and reviewed for integration at S14

## Session close

**Comprehension check (1 sentence in chat):** What makes bundled consent legally fragile under DPDPA Section 6(2), and what operational discipline replaces legal fragility when the statute is silent?

**Deferred to direct canon reference:** T2.V3.2.1 internal Sessions 2 and 3 (SDF Classification and Operational Implications; Breach Response and Board Inspection Defence) and Case Studies 2, 3 and 4 (The Child Data Edge Case; The Borderline SDF Classification; The Data Protection Board Inspection), which this single-session pilot compresses out. When you encounter them in later Tier 2 sessions, the consent-architecture discipline you developed here is their foundation.

**Preview of Session 12:** Session 12 delivers the RBI Master Direction on IT Governance at Tier 2 depth (V3.2.2 + T2.V3.2.2) — the most operationally consequential Indian financial sector regulation for AI deployments, whose banking-sector overlay builds on the DPDPA baseline — and you add the RBI overlay (if applicable to your chosen sector) to your V3 Data Governance Specification.

> **End of WS-T2-S11.** DPDPA 2023 converted the statutory framework into an operational compliance capability, anchoring the DPDPA obligation register in your V3 Data Governance Specification. Next: RBI Master Direction on IT Governance — Critical IT Systems Architecture & Banking Compliance.
