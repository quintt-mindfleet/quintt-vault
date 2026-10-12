# Eight Pillars of Data Governance — Tier 2 Depth: Pillar Implementation & Architecture Decisions

> **Lesson:** WS-T2-S10 · Session 10 of 15 · Tier 2
> **Primary canon:** V3.1.1 — Eight Pillars of Data Governance (foundational) + T2.V3.1.1 — Eight Pillars Tier 2 (implementation)
> **Source canon:** `04_Canon-Layer-C/Foundational-Frameworks/V3.1.1_Eight-Pillars-of-Data-Governance.md` + `04_Canon-Layer-C/Tier-2-Expansions/T2.V3.1.1_Eight-Pillars_Tier-2.md`
> **Source session architecture:** `06_Delivery-Toolkit/Tier2/WS-T2-DT-00_Master-Programme-Architecture.md`
> **Duration:** 180 minutes (segments below)

**Tier 2 objective:** Students can implement the Eight Pillars of Data Governance under real constraints — sequencing pillar implementation defensibly, distinguishing cosmetic from operational implementations, and producing the Eight Pillars maturity assessment section of the V3 Data Governance Specification.

**Coverage this lesson (compression boundary):** This single 180-minute platform session establishes the **full** V3.1.1 + T2.V3.1.1 canon in compressed form. Compressed out: the internal session-by-session canon (T2.V3.1.1 Sessions 2 and 3) is represented through its highest-value canonical content; Case Studies 2 (The Cosmetic vs Operational Audit), 3 (The Pillar 2 Lineage Failure) and 4 (Engineering Handoff Specification) are deferred to direct canon reference in the Session close. Case Study 1 (The Pillar Sequencing Decision) is the session's single worked case because the capstone's implementation sequencing mirrors it directly. Capstone marking schemes and assessment banks are Closed IP / internal-exclude per R2/R3 / Blueprint D11.

## Lesson time plan

| Block | Content | Minutes |
|---|---|---|
| Opening hook | The data governance problem in the age of AI — the framing question | 10 |
| Hour 1 — Block 1 | Why the framework exists — the AI-first inversion | 15 |
| Hour 1 — Block 2 | The eight pillars — structured coverage | 15 |
| Hour 1 — Block 3 | Interdependencies, integration, strategic assessment | 10 |
| Hour 2 — Case Study 1 | The Pillar Sequencing Decision | 60 |
| Break | | 10 |
| Hour 3 — Capstone progression | V3 — Eight Pillars maturity assessment added | 50 |
| Session close | | 10 |
| **Total** | | **180** |

## Opening hook — The data governance problem in the age of AI — the framing question

Data governance as a discipline predates AI. Enterprise data management frameworks — DAMA-DMBOK, CMMI Data Management Maturity Model, ISO 8000 — have existed for decades. They were designed for an era where data was input to human decision-making.

The era has changed. In an [[Autonomous-Enterprise]], data is input to AI decision-making at production scale. The governance bar rises structurally:

| Era | Data governance failure mode | Consequence severity |
|---|---|---|
| **Pre-AI (analytics era)** | Bad data produces bad reports | Decision-makers see wrong numbers, make wrong calls episodically |
| **AI era (ML/analytics era)** | Bad data produces biased models | Models systematically wrong; deployed at scale |
| **Autonomous Enterprise era** | Bad data produces wrong autonomous actions | AI personas execute wrong decisions continuously, governed by audit trails that themselves depend on data integrity |

The third row is structurally new. When AI personas execute decisions at scale, every data quality failure propagates into operational reality — not into a report someone reads. This session converts that inversion into an implementation discipline: sequencing the eight pillars, distinguishing substance from theatre, and committing the Eight Pillars maturity assessment section to your V3 Data Governance Specification.

## Hour 1 — Block 1: Why the framework exists — the AI-first inversion

### Why existing frameworks were not enough

Existing data management frameworks address the first two rows well but were not designed for the third. They focus on **data as a managed asset**; they were not designed for **data as a substrate that AI decisions execute on top of**.

Reviewing existing frameworks:

| Framework | Coverage gap for Autonomous Enterprise |
|---|---|
| **DAMA-DMBOK** | Comprehensive but pre-AI; treats data quality as a reporting concern not a decision-execution concern |
| **CMMI Data Management Maturity** | Process maturity model; assumes data feeds analytics not autonomous execution |
| **ISO 8000 Data Quality** | Quality standards; not architecturally anchored to AI governance frameworks |
| **NIST AI RMF Data Components** | Strong on AI-specific data risk but only partial pillar coverage |
| **Indian DPDPA + sector regulators** | Strong on compliance but not on architectural coverage |

None provides a **complete operational architecture for data governance in an AI-first organisation.** The Quintuple Eight Pillars of Data Governance™ is that architecture.

### What makes this Layer C canonical

This framework synthesises elements from DAMA-DMBOK, NIST AI RMF data components, [[V1.1.1_AI-Risk-Periodic-Table]] Category 3 (Data Risk), DPDPA structural requirements, and Quintuple's operational experience deploying MindFleet across 220 active delivery shops where every operational decision depends on data integrity.

It is a Layer C framework under [[02_Hybrid-IP-Doctrine]] — Quintuple-authored, trademark-protected, structurally open for adoption.

**Brand alignment per [[Canon-Decisions-Log]] QB-4 (Honest Architecture Trumps Brand Alignment):** Eight pillars are retained because each is operationally distinct. Compressing to five would lose architectural depth; expanding to ten would dilute pillar-level coherence. Eight is the honest count. Brand alignment is delivered via trademark designation and through integration with 5-aligned downstream frameworks ([[G2_Quintuple-Governance-Cycle]] 5 stages, [[G3_Quintuple-Protocol-Stack]] 5 classes, [[G1_Quintuple-Persona-Mesh-Architecture]] 5 persona classes).

### The AI-first data governance inversion

Traditional data governance was built for **data as input to human decisions**. Quintuple's Eight Pillars are built for **data as substrate for AI execution**. The inversion has structural consequences:

| Dimension | Traditional Data Governance | AI-First Data Governance (Quintuple) |
|---|---|---|
| **Quality threshold** | Good enough for human review | Validated to AI consumption SLA |
| **Lineage requirement** | Periodic reports | Real-time chain for every decision |
| **Access governance** | Role-based for humans | Persona-based with capability inheritance |
| **Metadata audience** | Data analysts | AI personas + data analysts |
| **Audit cadence** | Annual + quarterly | Continuous via protocol audit |
| **Update propagation** | Batch (weekly/monthly) | Stream (millisecond-to-minute) |
| **Failure response** | Email and meet | Persona escalation per Governance Cycle |

## Hour 1 — Block 2: The eight pillars — structured coverage

### Definition

**The Quintuple Eight Pillars of Data Governance™ is an architectural framework defining eight operationally distinct pillars that together govern enterprise data for AI-first organisations.** Each pillar is independently necessary; together they are jointly sufficient for data governance in an Autonomous Enterprise context.

```mermaid
graph BT
    Pillars[Quintuple 8 Pillars of Data Governance TM] --> P1[P1: Data Catalog and Discovery<br/>What data exists where]
    Pillars --> P2[P2: Data Lineage and Provenance<br/>Where data came from and where it flows]
    Pillars --> P3[P3: Data Quality and Validation<br/>Whether data is fit for purpose]
    Pillars --> P4[P4: Data Security and Privacy<br/>Protection of sensitive data]
    Pillars --> P5[P5: Data Access and Authorization<br/>Who can read and write what]
    Pillars --> P6[P6: Metadata Management<br/>Descriptive context about data]
    Pillars --> P7[P7: Data Lifecycle and Retention<br/>Creation to deletion]
    Pillars --> P8[P8: Data Compliance and Audit<br/>Regulatory and audit obligations]

    style Pillars fill:#FFD700,stroke:#000,stroke-width:3px
    style P1 fill:#90EE90,stroke:#000,stroke-width:2px
    style P2 fill:#90EE90,stroke:#000,stroke-width:2px
    style P3 fill:#87CEEB,stroke:#000,stroke-width:2px
    style P4 fill:#FFB6C1,stroke:#000,stroke-width:2px
    style P5 fill:#FFB6C1,stroke:#000,stroke-width:2px
    style P6 fill:#FFE4B5,stroke:#000,stroke-width:2px
    style P7 fill:#FFE4B5,stroke:#000,stroke-width:2px
    style P8 fill:#E0E0FF,stroke:#000,stroke-width:2px
```

### PILLAR 1 — DATA CATALOG & DISCOVERY

**What this pillar governs:** Knowing what data exists, where it lives, and how to find it.

**Why this is structurally first:** Without a catalog, no other pillar can operate. You cannot govern quality of data you cannot find. You cannot enforce access on data you cannot locate. You cannot audit lineage of data you cannot identify. The catalog is foundational.

**Operational scope:**
- Inventory of all data assets (tables, files, streams, embeddings, model artifacts)
- Searchable index by domain, owner, classification
- Asset metadata: schema, freshness, volume, source system
- Discovery interfaces for human operators AND AI personas
- Automatic registration of new data assets through pipeline integration

**Failure mode if absent:** Shadow data — data assets exist outside the catalog, governance protocols cannot reach them, [[V1.1.1_AI-Risk-Periodic-Table]] C3-S3 (Data Lineage Loss) risk materialises.

### PILLAR 2 — DATA LINEAGE & PROVENANCE

**What this pillar governs:** Where data originated, how it was transformed, and where it flows to.

**Why this is structurally distinct from catalog:** Catalog answers "what exists." Lineage answers "what produced this and what depends on it." In an AI-first organisation, every model output, every persona decision, every audit trail entry must be traceable to its source data — and source data must be traceable to its origin.

**Operational scope:**
- Source-system attribution for every data asset
- Transformation graph: which pipeline created this data from which inputs
- Downstream consumption graph: which models, personas, or processes use this data
- Time-versioned lineage (data lineage as of any point in time)
- Lineage integrity validation through pipeline instrumentation

**Failure mode if absent:** Cannot answer regulatory inquiries about which data influenced which AI decision; cannot debug model behaviour by tracing back to training inputs; [[V1.1.1_AI-Risk-Periodic-Table]] C3-S3 (Data Lineage Loss) and C2-S2 (Audit Gap) risks both materialise.

### PILLAR 3 — DATA QUALITY & VALIDATION

**What this pillar governs:** Whether data is accurate, complete, consistent, timely, and fit for the purpose it is being used for.

**Why this pillar deserves architectural independence:** Quality is not a property of data in isolation — it is a property of data relative to its use. The same data may be high quality for one use and low quality for another. In an AI-first organisation, quality must be validated against AI consumption needs, not just human reporting needs.

**Operational scope:**
- Quality dimensions: accuracy, completeness, consistency, timeliness, validity, uniqueness
- Validation rules at ingestion, transformation, and consumption points
- Statistical drift detection (training-production distribution comparison)
- Quality scorecards per data asset
- Quality SLA enforcement: AI personas refuse to consume data below quality threshold

**Failure mode if absent:** Models silently degrade as data drifts; AI personas make decisions on stale or invalid data; [[V1.1.1_AI-Risk-Periodic-Table]] C3-S2 (Training-Production Drift) and C4 (Model Risks) propagate from data quality failures.

### PILLAR 4 — DATA SECURITY & PRIVACY

**What this pillar governs:** Protection of sensitive data from unauthorised access, modification, exfiltration, and re-identification.

**Why this is structurally distinct from access:** Access (Pillar 5) governs who is authorised; Security & Privacy governs what is protected and how. Access is the policy layer; Security is the enforcement layer.

**Operational scope:**
- Data classification: sensitivity tiers (public, internal, confidential, restricted, regulated)
- Encryption: at rest, in transit, in use (where feasible)
- Tokenisation and pseudonymisation for sensitive fields
- Privacy-preserving techniques: differential privacy, federated learning, synthetic data
- Cross-tenant isolation guarantees (multi-tenant deployments like MindFleet)
- Privacy-by-design for new data flows

**Failure mode if absent:** [[V1.1.1_AI-Risk-Periodic-Table]] C5-S4 (Security Breach) risk materialises; cross-tenant data leakage in multi-tenant deployments; regulatory exposure under DPDPA, GDPR, sector-specific requirements.

### PILLAR 5 — DATA ACCESS & AUTHORIZATION

**What this pillar governs:** Who (human or AI persona) is authorised to read, write, modify, or delete what data.

**Why this is operationally distinct from security:** Security protects data; Access decides authorisation. Access policies are explicit rules; security mechanisms enforce them.

**Operational scope:**
- Role-based access control (RBAC) for human operators
- Persona-based access control for AI personas (per [[G1_Quintuple-Persona-Mesh-Architecture]] ACP capability inheritance)
- Attribute-based access control for fine-grained scenarios
- Purpose-bound access (DPDPA consent purpose limitation)
- Just-in-time access elevation with approval gating
- Access audit logging (who accessed what data when for what purpose)

**Failure mode if absent:** Unauthorised access; over-privileged AI personas executing decisions on data they should not be reading; DPDPA purpose-limitation violations; [[V1.1.1_AI-Risk-Periodic-Table]] C2-S4 (Regulatory Misalignment) and C6-S4 (Prompt Injection / Social Engineering — when access policies are too permissive).

### PILLAR 6 — METADATA MANAGEMENT

**What this pillar governs:** Descriptive context about data — what it means, how to interpret it, what it represents in the business domain.

**Why this is structurally distinct from catalog:** Catalog tracks what data exists; metadata tracks what data means. Two assets with identical schemas can mean completely different things — metadata is what makes data interpretable.

**Operational scope:**
- Business glossary: canonical definitions of business entities (customer, order, transaction)
- Technical metadata: schema, data types, value ranges, null semantics
- Operational metadata: refresh cadence, data steward, retention policy
- Semantic metadata: meaning, business context, related entities
- AI-consumable metadata: structured for LLM context window injection
- Metadata versioning: how definitions have evolved over time

**Failure mode if absent:** Semantic confusion across teams; AI personas misinterpret data; canonical definitions drift across the organisation; [[V1.1.1_AI-Risk-Periodic-Table]] C3-S1 (Data Staleness — including metadata staleness) and C4-S1 (Output Inconsistency) risks compound.

### PILLAR 7 — DATA LIFECYCLE & RETENTION

**What this pillar governs:** Data from creation through transformation through retirement — including retention periods, archival, and secure deletion.

**Why this pillar deserves architectural independence:** Data is not static. Creation, modification, archival, and deletion each have governance implications. Retention is regulated (DPDPA Section 8(7) requires deletion when purpose expires). Archival requires balancing accessibility with cost.

**Operational scope:**
- Data lifecycle stages: ingestion, active use, archive, retire, delete
- Retention policies by data class and regulatory regime
- Secure deletion (cryptographic shredding, certificate of destruction)
- Archive cost optimisation (cold storage, compression, deduplication)
- Right-to-erasure operational workflows (DPDPA Section 8(7))
- Time-bound access controls (data accessible only during defined retention windows)

**Failure mode if absent:** Indefinite retention creates compliance exposure; failure to delete on request violates DPDPA; archive cost becomes uncontrolled; [[V1.1.1_AI-Risk-Periodic-Table]] C3-S5 (Catastrophic Data Loss — including over-aggressive deletion) and C2-S4 (Regulatory Misalignment).

### PILLAR 8 — DATA COMPLIANCE & AUDIT

**What this pillar governs:** Demonstrating that data governance is being performed correctly, to internal stakeholders, external auditors, and regulators.

**Why this is structurally last:** Compliance and audit synthesise the outputs of all other pillars. You cannot audit catalog without catalog. You cannot demonstrate compliance with lineage requirements without lineage. Audit is the verification layer that operates across the other seven pillars.

**Operational scope:**
- Compliance frameworks alignment: DPDPA, GDPR, sector regulators (RBI, IRDAI, SEBI, etc.)
- Audit trail completeness across all pillars
- Internal audit cadence (per [[G2_Quintuple-Governance-Cycle]] Stage 4 Audit)
- External audit preparation (regulator inquiries, certification audits)
- Incident reporting (DPDPA breach notification within 72 hours)
- Compliance reporting automation
- Audit evidence preservation per regulatory retention requirements

**Failure mode if absent:** Unable to demonstrate compliance to regulators; audit findings; enforcement action; [[V1.1.1_AI-Risk-Periodic-Table]] C2-S4 (Regulatory Misalignment) and C8-S2 (Regulatory Shift) materialise without ability to respond.

## Hour 1 — Block 3: Interdependencies, integration, strategic assessment

### Pillar interdependencies — the architecture

The eight pillars are not independent silos. They form a structural architecture with explicit interdependencies:

```mermaid
graph BT
    P1[P1 Catalog and Discovery] --> P2[P2 Lineage and Provenance]
    P1 --> P3[P3 Quality and Validation]
    P1 --> P6[P6 Metadata Management]
    P2 --> P3
    P2 --> P8[P8 Compliance and Audit]
    P3 --> P8
    P4[P4 Security and Privacy] --> P5[P5 Access and Authorization]
    P5 --> P8
    P6 --> P3
    P6 --> P5
    P7[P7 Lifecycle and Retention] --> P8
    P1 --> P4
    P1 --> P5
    P1 --> P7

    style P1 fill:#90EE90,stroke:#000,stroke-width:2px
    style P2 fill:#90EE90,stroke:#000,stroke-width:2px
    style P3 fill:#87CEEB,stroke:#000,stroke-width:2px
    style P4 fill:#FFB6C1,stroke:#000,stroke-width:2px
    style P5 fill:#FFB6C1,stroke:#000,stroke-width:2px
    style P6 fill:#FFE4B5,stroke:#000,stroke-width:2px
    style P7 fill:#FFE4B5,stroke:#000,stroke-width:2px
    style P8 fill:#FFD700,stroke:#000,stroke-width:2px
```

**Key dependency patterns:**

| Pattern | What it means | Strategic implication |
|---|---|---|
| **Catalog (P1) is the root dependency** | Every other pillar requires P1 | Build P1 first; cannot bypass |
| **Audit (P8) is the convergence point** | Synthesises outputs from all other pillars | Build P8 last; depends on others' maturity |
| **Security (P4) and Access (P5) are paired** | Security enforces; Access defines | Build together, not separately |
| **Metadata (P6) supports Quality (P3) and Access (P5)** | Semantic context enables validation and policy | Metadata maturity bottlenecks other pillars |

**This is why the architecture is taught as "Eight Pillars" not "Eight Independent Disciplines"** — the pillars depend on each other; partial coverage produces structurally weak governance.

### The Tier 2 framing — from pillar knowledge to implementation decisions

[[V3.1.1_Eight-Pillars-of-Data-Governance]] (Tier 1) teaches **what the 8 pillars are** — Catalog, Lineage, Quality, Security, Access, Metadata, Lifecycle, Compliance. Students leaving Tier 1 know the pillar architecture.

This Tier 2 expansion teaches **how to implement the pillars under real conditions** — making architectural choices when pillars compete for resources, sequencing pillar implementation, recognising when pillar implementations are cosmetic vs. operational, and producing implementation specifications that engineering teams can build from.

The distinction matters because data governance failures are predictable: organisations implement pillar 4 (Security) heavily because it's politically visible, neglect pillar 2 (Lineage) because it's invisible until something breaks, and discover their compliance posture (pillar 8) is hollow when regulators inspect. Tier 2 graduates make architectural choices that prevent these failure patterns.

### The deferred sessions' key insights (from T2.V3.1.1)

**Session 2 insight (verbatim):**

The pedagogical insight: Pillar 8 (Compliance & Audit) is the pillar most prone to cosmetic implementation. Compliance certificates can be obtained through documentation alone; operational compliance requires substance across all 8 pillars. Tier 2 graduates must recognise this pattern.

**Session 3 insight (verbatim):**

> *"Pillar implementation specifications fail in three ways:*
>
> *(1) Too abstract — 'implement catalog' without specifying mechanism, classification, ownership. Engineers cannot build from this.*
>
> *(2) Too specific too early — locking technology choices before architecture is understood. Constrains engineering to suboptimal solutions.*
>
> *(3) Integration-blind — describing the pillar in isolation without specifying how it connects to other pillars. Produces silos that fail at integration boundaries.*
>
> *The mature implementation specification is concrete at the architectural level, abstract at the technology level, and explicit about pillar integration. Engineering teams can build defensibly from such specifications without being trapped by premature technology choices."*

## Hour 2 — Case Study 1: The Pillar Sequencing Decision

> **Source:** T2.V3.1.1 §Session 1 — Case Study 1 (compression boundary — this is the session's single worked case; internal exercise timing 90 minutes is rescaled to fill this 60-minute hour, with the canonical sequencing reveal delivered in full and reflection expanded).

### Session 1 overview (from T2.V3.1.1)

**Duration:** 3 hours · **Format:** Trainer-led + 2 mentored case studies

**Why this case:** Case Study 1 is the case the chapter's own capstone is built on. The capstone's `implementation_sequencing` requires `months_1_to_4`, `months_5_to_8`, and `months_9_to_12` blocks with priority pillars — exactly the sequencing Case Study 1 teaches. And the capstone context flows from the same NBFC the case uses: Case Study 4's specification template carries `deployment_context: "Indian NBFC, 50K customers, 8-month RBI inspection cycle"`, and Case Study 4 Step 2 states "Teams produce a Pillar 1 (Catalog) implementation specification for the NBFC." Selecting this case means the sequencing discipline you build in Hour 2 is directly consumed by your Hour 3 capstone work. No other case in the chapter produces the sequence the capstone demands.

**Setting:**

A Tier 2 Indian NBFC (₹500 crore loan book, 50,000 active customers, 8 months from RBI inspection cycle) decides to implement formal data governance for its AI credit scoring deployment. Available: 1 data architect + 2 engineers + 12-month budget. The full 8-pillar implementation would require 24-30 months of work at this capacity. The question: which pillars first, and why?

**The pedagogical principle:** Tier 2 students must make implementation sequencing decisions under realistic constraints. Mature engineering organisations never have unlimited resources; the question is always allocation.

### Step 1 — Individual sequencing (5 min)

Each student independently produces an 8-pillar sequencing for 12 months. Document reasoning briefly for top 3 priorities.

### Step 2 — Small group consolidation (10 min)

Teams compare individual sequences. Identify agreement and divergence. Produce team-consensus top 3 pillars for 12 months.

### Step 3 — Public reporting (5 min)

Teams report. Trainer maps responses on board. Likely distribution:
- Many teams prioritise Pillar 4 (Security) first — instinctive choice
- Some prioritise Pillar 8 (Compliance) first — regulatory deadline awareness
- Some prioritise Pillar 1 (Catalog) first — foundational architecture instinct
- Few prioritise Pillar 2 (Lineage) — its strategic importance is invisible until it matters

### Step 4 — Canonical reveal (30 min)

Trainer provides the canonical sequencing analysis:

> *"For an NBFC 8 months from RBI inspection with one data architect and two engineers, the canonical sequencing is:*
>
> *Months 1-4: Pillar 1 (Catalog) + Pillar 8 (Compliance). Why this pairing first: Catalog is the foundational architecture that everything else builds on; without knowing what data assets exist, no other pillar can be implemented meaningfully. Compliance is the regulatory deadline driver; RBI inspection in 8 months requires demonstrable compliance posture, which builds on catalog.*
>
> *Months 5-8: Pillar 2 (Lineage) + Pillar 5 (Access). Why this pairing second: Lineage enables audit and explainability — both critical for RBI inspection. Access controls are inspection-visible and DPDPA-required. These pillars deliver inspection-readiness before the regulatory deadline.*
>
> *Months 9-12: Pillar 4 (Security) deepening + Pillar 3 (Quality). Pillar 4 starts at baseline from initial implementation; deepening occurs after foundational pillars are in place. Pillar 3 quality validation builds on Pillar 1 catalog.*
>
> *Pillars 6, 7 deferred to months 13-24 in next cycle. Pillar 6 (Metadata) is enabled by Pillars 1, 2, 5. Pillar 7 (Lifecycle) requires Pillars 1, 4, 8 baseline.*
>
> *The mature analyst observation: most organisations get this sequencing wrong by prioritising Pillar 4 (Security) first because it is politically visible. They build security controls on a foundation that lacks catalog and lineage, producing security theater that fails under inspection. The correct sequencing is architecturally driven, not politically driven."*

### Step 5 — Reflection (10 min)

Discussion: Why is the politically-driven sequencing tempting? What organisational discipline supports architecturally-driven sequencing?

### The cosmetic vs operational audit (extension — T2.V3.1.1 Case Study 2, deferred)

The sequencing discipline depends on telling substance from theatre. The audit material — examples of cosmetic vs operational implementations:

| Pillar | Cosmetic implementation | Operational implementation |
|---|---|---|
| Pillar 1 Catalog | Spreadsheet listing major data assets, updated annually | Live data catalog with automated discovery, asset ownership, classification, last-updated metadata, integrated with all production systems |
| Pillar 2 Lineage | Architectural diagram showing data flows at a high level | Automated lineage tracking from source to consumption, integrated with pipeline orchestration, queryable per asset, evidence-grade for audit |
| Pillar 3 Quality | Annual data quality assessment report | Continuous data quality monitoring with automated alerts at quality thresholds, remediation workflows, quality SLAs by data class |
| Pillar 4 Security | Encryption-at-rest enabled, RBAC documented | Threat-model-aligned security controls, key management discipline, regular pen testing, incident response procedures, OWASP Top 10 LLM defences for AI deployments |
| Pillar 5 Access | RBAC roles defined in IAM | Just-in-time access elevation, periodic access reviews, MFA for sensitive operations, audit logging of all access events, segregation of duties enforced |
| Pillar 6 Metadata | Data dictionary in shared drive | Active metadata management with automated capture, business glossary integrated, lineage-connected, used by data consumers |
| Pillar 7 Lifecycle | Retention policy document | Automated retention enforcement, secure deletion workflows, retention-by-data-class, compliance verification |
| Pillar 8 Compliance | Compliance certificates filed | Continuous compliance monitoring, evidence-grade documentation, regulatory change tracking, audit-ready artifacts |

### Tier 2 Pedagogical Note

**Principle 1 — Force pillar interaction thinking constantly.**

Tier 2 students default to pillar-by-pillar isolation. The single most important pedagogical move is forcing interaction awareness. Whenever a student discusses one pillar, ask: "How does this interact with [pillar X]?" Repeat until students automatically think in interaction terms.

**Principle 2 — Distinguish cosmetic from operational throughout.**

The cosmetic vs operational distinction from Case 2 should appear in every subsequent session. Whenever students propose "compliance certificate" or "RBAC defined" or "encryption enabled" as sufficient, probe: "Is that cosmetic or operational? What's the test?"

**Principle 3 — Honor resource constraints.**

Students often produce implementation plans that ignore resource reality. Trainer should anchor: "How many engineering-months is this? Do they have that capacity? What gets deferred?" Real implementations live within constraints.

## Break

## Hour 3 — Capstone progression: V3 — Eight Pillars maturity assessment added

### What this session contributes to your capstone

This is Hour 3 of a Tier 2 session: the capstone progression hour. Today you add the **Eight Pillars maturity assessment** section to your V3 Data Governance Specification — per the master programme architecture, the V3 contribution for S10 is "Eight Pillars maturity assessment added," and the V3 specification requires the section to deliver a current-state assessment, a target-state specification, and the gap analysis between them. The analytical scaffold for this contribution is the chapter's capstone structure — the Comprehensive Data Governance Implementation Specification — which you produce against your chosen deployment context and commit as the maturity assessment section.

### The artefact structure — Comprehensive Data Governance Implementation Specification (per T2.V3.1.1 §Capstone)

### Brief

Each Tier 2 student selects a deployment context (their employer's, a case study, or designed archetype) and produces a complete implementation specification covering all 8 pillars with explicit pillar interactions.

### Required artefact structure

```yaml
capstone_data_governance_specification:
  deployment_context:
    organisation_profile: "..."
    regulatory_envelope: "..."
    operational_context: "..."
    capacity_constraints: "..."

  pillar_specifications:
    pillar_1_catalog: { full canonical structure from Session 3 }
    pillar_2_lineage: { full canonical structure }
    pillar_3_quality: { full canonical structure }
    pillar_4_security: { full canonical structure }
    pillar_5_access: { full canonical structure }
    pillar_6_metadata: { full canonical structure }
    pillar_7_lifecycle: { full canonical structure }
    pillar_8_compliance: { full canonical structure }

  pillar_interaction_specifications:
    # Specific integration requirements between pillars
    # Following the interaction matrix from Session 2
    # Minimum 10 explicit pillar interactions specified

  implementation_sequencing:
    months_1_to_4: { priority pillars, deliverables, dependencies }
    months_5_to_8: { priority pillars, deliverables, dependencies }
    months_9_to_12: { priority pillars, deliverables, dependencies }
    rationale: "Why this sequence vs alternatives"

  regulatory_mapping:
    dpdpa_obligations_satisfied: ["..."]
    sectoral_obligations_satisfied: ["..."]
    global_framework_alignment: ["..."]

  failure_mode_analysis:
    # For each pillar: what failure looks like, cascading effects, mitigations
    # Following Session 2 cascade analysis pattern

  governance_integration:
    # How this implementation connects to G2 Governance Cycle
    # Specifically: which Governance Cycle stages consume which pillars
    # Bidirectional flow specified

  resource_estimation:
    engineering_capacity_required: "..."
    timeline_realistic: "..."
    technology_dependencies: "..."

  acceptance_and_governance:
    operational_readiness_criteria: ["..."]
    inspection_readiness_criteria: ["..."]
    ongoing_maintenance_model: "..."
```

### Capstone work (40 min)

Using your selected deployment context (the same context you selected for V1 and will use for V3), produce the **Eight Pillars maturity assessment** section of your V3 Data Governance Specification by working the implementation-specification scaffold:

1. **Deployment context** — organisation profile, regulatory envelope, operational context, capacity constraints.
2. **Pillar specifications** — current-state assessment and target-state specification for each of the 8 pillars, using the operational scope you covered in Hour 1.
3. **Pillar interaction specifications** — at least 10 explicit pillar interactions, following the interaction matrix and dependency patterns from Hour 1 Block 3.
4. **Implementation sequencing** — the 12-month sequence with `months_1_to_4`, `months_5_to_8`, and `months_9_to_12` blocks, applying the Hour 2 canonical sequencing discipline (P1+P8 first, P2+P5 second, P4 deepening + P3 third, P6+P7 deferred), with rationale.
5. **Failure mode analysis** — for each pillar, what failure looks like and its cascading effects.
6. **Resource estimation and acceptance criteria** — engineering capacity, timeline realism, inspection-readiness criteria.

Apply the Hour 2 discipline: sequencing is architecturally driven, not politically driven — build the foundation the inspection actually tests. Commit the completed section to your V3 Google Doc; the commit timestamp is your Hour 3 attendance verification.

Your response has been recorded.

### Artefact contribution and defence note

The capstone marking scheme for this artefact is maintained in the paired delivery guide, excluded from canon per R3 / Blueprint D11.

- Written artifact submitted electronically
- 20-minute oral defence with 10-minute engineering-review-simulated Q&A from 2 examiners
- Examiners use canonical "engineering review" question set (from Session 3 Step 3)
- This session's contribution is the **Eight Pillars maturity assessment** section of V3 (per the master programme architecture, S10 V3 contribution); V3 is reviewed for integration at S14

## Session close

**Comprehension check (1 sentence in chat):** Why is Pillar 1 (Catalog) structurally first, and what is the difference between a cosmetic and an operational pillar implementation?

**Deferred to direct canon reference:** T2.V3.1.1 internal Sessions 2 and 3 (Pillar Integration and Interaction Effects; Implementation Specification for Engineering) and Case Studies 3 (The Pillar 2 Lineage Failure) and 4 (Engineering Handoff Specification), which this single-session pilot compresses out. The cascading consequences from Case Study 3, for direct reference:

| Pillar | How it was affected by Pillar 2 failure |
|---|---|
| Pillar 3 (Quality) | Quality validation occurred at ingestion but lineage didn't propagate quality-state changes; downstream consumers had stale quality assumptions |
| Pillar 8 (Compliance) | Regulatory submissions based on this data are now questionable; compliance reports must be revised |
| Pillar 4 (Security) | Security incident classification triggered because data integrity compromise occurred |
| Pillar 6 (Metadata) | Metadata showing "quality validated" was technically true but operationally misleading |
| Pillar 1 (Catalog) | Catalog showed the data asset; provenance metadata was inadequate to enable upstream investigation |

When you encounter the deferred sessions in later Tier 2 work, the sequencing and substance disciplines you developed here are their foundation.

**Preview of Session 11:** Session 11 continues the Tier 2 programme with the next canon chapter at Tier 2 depth. Ensure your Eight Pillars maturity assessment section is committed before then.

> **End of WS-T2-S10.** The Eight Pillars of Data Governance converted pillar knowledge into an implementation discipline — sequencing, substance, and maturity assessment — anchoring the Eight Pillars maturity assessment section of the V3 Data Governance Specification. Next: the Tier 2 programme continues.
