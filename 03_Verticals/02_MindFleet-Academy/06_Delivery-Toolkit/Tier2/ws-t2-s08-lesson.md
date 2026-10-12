# Indian AI Governance Policy Framework — Tier 2 Depth

> **Lesson:** WS-T2-S08 · Session 8 of 15 · Tier 2
> **Primary canon:** V2.3.1 — Indian AI Governance Policy Framework (foundational) + T2.V2.3.1 — Indian AI Governance Policy Tier 2 Expansion
> **Source canon:** `03_Canon-Layer-B/V2.3.1_Indian-AI-Governance-Policy-Framework.md` + `04_Canon-Layer-C/Tier-2-Expansions/T2.V2.3.1_Indian-AI-Governance-Policy_Tier-2.md`
> **Source session architecture:** `06_Delivery-Toolkit/Tier2/WS-T2-DT-00_Master-Programme-Architecture.md`
> **Duration:** 180 minutes (segments below)

**Tier 2 objective:** Students can govern under policy ambiguity — designing governance architecture that satisfies India's current advisory AI policy instruments, anticipates the likely trajectory of India's evolving framework, and positions organisations to absorb new requirements without rebuilding governance from scratch — and can add the Indian AI Policy alignment section to their V2 Governance Architecture Specification capstone artefact.

**Coverage this lesson (compression boundary):** This single 180-minute platform session establishes the **full composite Indian AI governance framework** (NITI Aayog Strategy and Responsible AI Principles, MeitY Advisory, IndiaAI Mission, IT Act 2000, proposed Digital India Act, sector regulators) and the operating envelope from the V2.3.1 canon at Tier 2 depth in Hour 1 — no instrument is truncated. Hour 2 delivers ONE worked case study from T2.V2.3.1: Case Study 3.2 — The Architectural Stability Assessment (internal Session 3, Future-Proofing) — the case whose stability-volatility framework the chapter's own capstone builds on (Component 5 of the Indian AI Governance Readiness Assessment states: "Using the stability-volatility framework from Case Study 3.2"), making it the case the chapter's future-proofing arc rests on, and the case whose framework students apply directly to their own V2 architecture elements in Hour 3. Internal Sessions 1 and 2 and Case Studies 1.1, 1.2, 1.3, 2.1, 2.2, 2.3, 3.1 and 3.3 are excluded from this session, deferred to direct canon reference (T2.V2.3.1 Sessions 1, 2 and 3) and later Tier 2 sessions — their existence is referenced here so students see the programme arc, but their content is not delivered. The full capstone artefact specification is not included (a scaffolding pointer is provided per the session's V2 contribution); the capstone marking scheme and Tier 2 assessment bank are Closed IP / internal-exclude (relocated to the paired delivery guide) and are not part of this platform lesson.

## Lesson time plan

| Block | Content | Minutes |
|---|---|---|
| Opening hook | India's composite AI governance — the framing question | 10 |
| Hour 1 — Block 1 | Why composite, not single-law — the landscape | 15 |
| Hour 1 — Block 2 | The key instruments — structured coverage | 15 |
| Hour 1 — Block 3 | The operating envelope, integration, strategic assessment | 10 |
| Hour 2 — Case Study 3.2 | The Architectural Stability Assessment | 60 |
| Break | | 10 |
| Hour 3 — Capstone progression | V2 — Indian AI Policy alignment added | 50 |
| Session close | | 10 |
| **Total** | | **180** |

---

## Opening hook — India's composite AI governance — the framing question

India does not yet have a single comprehensive AI law. Every Indian AI deployment today is governed by a **composite** of instruments — NITI Aayog principles, MeitY advisories, sector regulators, IT Act 2000 foundational law, IndiaAI Mission, and a proposed Digital India Act in consultation. The first test of AI Governance literacy in the Indian context is whether a practitioner can see the whole composite, not one document.

This session converts that landscape into a usable framework. It is the seventh session of Horizon 3 (Global and National Governance Standards), and it anchors the **Indian AI Policy alignment** section of your V2 Governance Architecture Specification — the capstone artefact you begin extending in Hour 3 today.

## Hour 1 — Block 1: Why composite, not single-law — the landscape

### Why a composite chapter is needed

Unlike DPDPA (single Act), RBI Master Direction (single document), or IRDAI Guidelines (single document), India's AI governance does not currently exist as a single comprehensive instrument. It is **composite** — built from multiple policy documents, advisories, sector regulations, and one foundational law (IT Act 2000) supplemented by sector-specific regulators.

This composite nature is not accidental. India's regulatory philosophy on AI has been deliberately principles-based rather than prescriptive, allowing sector regulators to translate principles into sector-specific obligations. The result is an AI governance landscape that:
- **Is real and binding** — multiple instruments operationally apply to AI deployments today
- **Is emerging and evolving** — new advisories, missions, and proposed laws actively reshape the landscape
- **Requires composite literacy** — practitioners must navigate multiple instruments rather than reading one document

### Why this is a Vertical 2 (AI Governance Architecture) chapter, not Vertical 3

Unlike V3.2.x chapters (DPDPA, RBI, IRDAI — all data and sector-specific regulatory), this chapter belongs in Vertical 2 (AI Governance Architecture) because it covers **AI-specific governance policy** rather than data-specific or sector-specific regulation. The vertical placement reflects content nature.

### Why this is Layer B

This chapter teaches Indian AI policy framework. Layer B because:
- Indian-anchored (national policy instruments)
- Operational depth comes from Quintuple's experience inside the Indian regulatory environment
- Structurally defensible against global content providers (Coursera/edX/TCS iON) who cannot match Indian operational specificity

### The Tier 2 chapter structure

- **Session 1 (3 hours):** Governing Under Policy Ambiguity — Principles Without Statutes
- **Session 2 (3 hours):** Cross-Sectoral Integration — Where Policy Meets Sector Regulation
- **Session 3 (3 hours):** Future-Proofing — Building Governance Architectures That Survive Regulatory Evolution
- **Capstone:** Indian AI Governance Readiness Assessment

### Why every MindFleet student must understand it

| Reason | Implication |
|---|---|
| **All Indian AI deployments operate within this framework** | Composite literacy is operational necessity |
| **Framework is evolving rapidly** | Students entering practice will encounter forthcoming Digital India Act + AI-specific instruments |
| **Government as AI customer is major opportunity** | IndiaAI Mission allocates ₹10,372 crore over 5 years |
| **Sector regulators reference national policy** | RBI, IRDAI, SEBI build on national AI policy direction |

### The instrument inventory

```mermaid
graph BT
    Indian[Indian AI Governance Framework] --> Policy[Policy and Strategy]
    Indian --> Advisory[MeitY Advisories]
    Indian --> Mission[IndiaAI Mission]
    Indian --> Foundation[Foundational Law]
    Indian --> Sector[Sector Regulators]
    Indian --> Proposed[Proposed Instruments]

    Policy --> NITI[NITI Aayog 2018 National Strategy for AI<br/>NITI Aayog 2021 Responsible AI Principles]
    Advisory --> MeitYAdv[MeitY Advisory on AI Models March 2024 revised]
    Mission --> IndiaAI[IndiaAI Mission Cabinet approval March 2024<br/>10372 crore allocation 5 years]
    Foundation --> ITAct[IT Act 2000 amended IT Intermediary Rules 2021]
    Sector --> SectorReg[RBI IRDAI SEBI MeitY for govt deployment]
    Proposed --> DIA[Digital India Act in consultation<br/>Replaces IT Act 2000]
    Proposed --> AILaw[Proposed AI Act or AI Bill speculative]
```

## Hour 1 — Block 2: The key instruments — structured coverage

### NITI Aayog National Strategy for AI (2018) — "AI for All"

**Status:** Policy document, non-binding but influential.

**Core themes:**
- Five focus sectors: Healthcare, Agriculture, Education, Smart Cities & Infrastructure, Smart Mobility & Transportation
- Vision: India as a global AI leader through democratised AI access
- "AI for All" framing — India's distinct positioning vs Western or Chinese AI strategies

**Operational implication:** Government procurement and public-sector AI initiatives often reference these five sectors. Aligning private-sector AI offerings with these sectoral priorities improves government engagement.

### NITI Aayog Principles for Responsible AI (2021)

**Status:** Approach document; non-binding principles framework.

**Seven principles:**
1. **Safety and Reliability** — AI systems safe and reliable in defined operating contexts
2. **Equality** — AI systems treat individuals and groups equally
3. **Inclusivity and Non-Discrimination** — AI systems do not produce discriminatory outcomes
4. **Privacy and Security** — AI systems respect privacy and ensure security
5. **Transparency** — AI systems' functioning understandable to relevant stakeholders
6. **Accountability** — Clear accountability for AI system outcomes
7. **Protection and Reinforcement of Positive Human Values** — AI aligned with broader human values

**Operational implication:** These principles align substantially with NIST AI RMF trustworthiness characteristics. Organisations satisfying NIST trustworthiness substantially satisfy NITI Aayog principles.

### MeitY Advisory on AI Models (March 2024, as revised)

**Status:** Advisory; non-binding but signals regulatory direction.

**History:**
- 1 March 2024: Initial MeitY advisory required platforms to obtain government permission before deploying "under-tested or unreliable AI models" to Indian users
- Significant industry pushback citing innovation chill
- 15 March 2024: Revised advisory removed prior permission requirement; replaced with labelling, due diligence, and content provenance obligations

**Current (revised) advisory content:**
- AI-generated content should be labelled appropriately
- Platforms should perform due diligence before deploying AI models
- Content provenance and unique identifiers for synthetic content where applicable
- Compliance with IT Act 2000 and Intermediary Rules 2021

**Operational implication:** Indian deployments deploying generative AI should implement content labelling, model due diligence documentation, and provenance mechanisms. The advisory has evolved iteratively and may continue evolving.

### IndiaAI Mission (March 2024)

**Status:** Cabinet-approved mission with ₹10,372 crore allocation over 5 years.

**Seven components:**
1. **IndiaAI Compute Capacity** — building public AI computing infrastructure (10,000+ GPUs target)
2. **IndiaAI Innovation Centre** — supporting indigenous foundation model development
3. **IndiaAI Datasets Platform** — quality datasets for Indian AI ecosystem
4. **IndiaAI Application Development Initiative** — promoting AI applications across sectors
5. **IndiaAI FutureSkills** — democratising AI education at scale
6. **IndiaAI Startup Financing** — supporting AI startups including DeepTech AI
7. **Safe and Trusted AI** — responsible AI deployment

**Operational implication:** IndiaAI Mission creates substantial government-supported infrastructure and demand. Organisations aligned with mission priorities access compute resources, datasets, and government customer base. MindFleet Academy positioning aligns with IndiaAI FutureSkills component.

### Information Technology Act, 2000 (as amended)

**Status:** Binding law. Foundational digital governance law.

**AI-relevant provisions:**
- **Section 43A** — Reasonable security practices for sensitive personal data (largely superseded by DPDPA for personal data)
- **Section 66** — Computer offences including hacking
- **Section 67** — Publishing obscene material
- **Section 79** — Intermediary liability with conditions
- **Intermediary Rules 2021** — Due diligence obligations for intermediaries; significant social media intermediary obligations

**AI applicability:**
- AI service providers may qualify as intermediaries under Section 79; Intermediary Rules apply
- Generative AI producing content may face Section 67 implications for objectionable content
- AI hosting may face data localisation pressures through related rules

### Proposed Digital India Act

**Status:** In active consultation as of canon authoring date (May 2026).

**Proposed scope (subject to evolution):**
- Replaces IT Act 2000 with modern framework
- Specific provisions for AI, including liability allocation
- Stronger intermediary obligations
- User rights expansion
- Sector-neutral foundational digital governance

**Operational implication:** Organisations should monitor consultation drafts; structural compliance work to align with current IT Act + DPDPA + sector regulations substantially anticipates Digital India Act direction.

### Sector Regulators

Multiple sector regulators have issued or are issuing AI-specific guidance:
- **RBI** — Master Direction on IT Governance (covered in [[V3.2.2_RBI-Master-Direction]]) + specific guidance on AI in banking
- **IRDAI** — Information and Cyber Security Guidelines (covered in [[V3.2.3_IRDAI-Information-and-Cyber-Security-Guidelines]]) + emerging AI-specific obligations
- **SEBI** — Cyber security framework + research into AI in capital markets
- **TRAI** — AI in telecom services
- **MoHFW** — AI in healthcare (Telemedicine Guidelines and emerging digital health framework)
- **MOSPI** — Statistical AI applications

## Hour 1 — Block 3: The operating envelope, integration, strategic assessment

### The operating envelope — how instruments compose

For any Indian AI deployment, the operational regulatory envelope is composed as follows:

```mermaid
graph BT
    Operating[Operating Envelope for Indian AI Deployment] --> Cross[Cross-Sectoral]
    Operating --> Sector[Sector-Specific]
    Operating --> Function[Functional Layer]

    Cross --> DPDPA[V3.2.1 DPDPA<br/>Personal data baseline]
    Cross --> ITAct[IT Act 2000<br/>Foundational digital governance]
    Cross --> MeitY[MeitY Advisory<br/>AI-specific guidance]

    Sector --> Banking[RBI for Banking and NBFC]
    Sector --> Insurance[IRDAI for Insurance]
    Sector --> Capital[SEBI for Capital Markets]
    Sector --> Health[MoHFW for Healthcare]
    Sector --> Telecom[TRAI for Telecom]

    Function --> NITI[NITI Aayog Principles<br/>Voluntary alignment]
    Function --> Mission[IndiaAI Mission<br/>Compute and ecosystem]
```

**Operational implication:** Indian AI deployment compliance is not single-instrument — it is a layered analysis across cross-sectoral, sector-specific, and functional layers. The composite framework requires composite literacy.

### The Indian AI Policy–Quintuple integration map

| Indian Policy Element | Quintuple Operational Implementation |
|---|---|
| NITI Aayog Principle: Safety and Reliability | [[V2.2.1_NIST-AI-Risk-Management-Framework]] T1 + T2 |
| NITI Aayog Principle: Equality + Non-Discrimination | [[V1.1.1_AI-Risk-Periodic-Table]] R-C4-S3 (Demographic Bias) + ethicspod ownership |
| NITI Aayog Principle: Privacy and Security | [[V3.1.1_Eight-Pillars-of-Data-Governance]] Pillar 4 + [[V3.2.1_DPDPA-2023]] |
| NITI Aayog Principle: Transparency | [[V2.2.1_NIST-AI-Risk-Management-Framework]] T4 + T5 |
| NITI Aayog Principle: Accountability | [[G1_Quintuple-Persona-Mesh-Architecture]] distributed ownership |
| MeitY Advisory: AI-generated content labelling | Persona introduction identifies AI; content provenance via [[G3_Quintuple-Protocol-Stack]] |
| MeitY Advisory: Model due diligence | Documentation per [[02_Hybrid-IP-Doctrine]] + per-persona specifications |
| IT Act 2000 Intermediary obligations | [[G3_Quintuple-Protocol-Stack]] FCP audit logs + Pillar 8 compliance evidence |
| IndiaAI Mission: FutureSkills | MindFleet Academy itself — operational alignment |
| Sector regulator AI obligations | Cross-references to V3.2.2 (RBI), V3.2.3 (IRDAI), forthcoming V3.2.4 (SEBI) |

**Key insight from the mapping:** The AI Policy fills specific governance gaps that sector frameworks leave open — particularly explainability depth, fairness assessment, and values-alignment documentation. A compliance strategy built only on sector frameworks is incomplete. A governance architecture that also satisfies AI Policy principles covers the full landscape.

**Debrief:** The exercise reveals that approximately 60–70% of the governance architecture is shared across all frameworks (audit trail, board accountability, periodic review, third-party governance). The framework-specific elements are a smaller proportion than students typically expect. This is the efficiency of governance-first design: build the shared infrastructure once, add framework-specific extensions on top.

### Trajectory observations

| Observation | Strategic implication |
|---|---|
| **India approaches AI principles-based not prescriptive** | Regulatory chill is moderated; innovation space preserved |
| **Sector regulators carry primary AI governance burden** | Sector-specific literacy is highly valuable |
| **Digital India Act forthcoming** | Continued legal evolution; monitoring required |
| **IndiaAI Mission creates substantial government infrastructure** | Engagement opportunities; alignment with mission priorities valuable |
| **MeitY Advisory iterations show responsiveness to industry** | Pushback through proper channels can influence policy |
| **No prohibited practices (unlike EU AI Act)** | India does not currently prohibit specific AI applications absolutely |
| **No comprehensive AI law (unlike EU)** | Operating envelope is layered, not single-statute |

### Comparative positioning

| Dimension | India | EU | United States |
|---|---|---|---|
| AI-specific law | None currently | Comprehensive (EU AI Act) | Sector-specific + state laws |
| Approach | Principles-based + sector-specific | Comprehensive risk-based regulation | Voluntary frameworks (NIST AI RMF) + sector regulation |
| Innovation orientation | Growth-priority | Trust-priority | Innovation-priority + emerging trust focus |
| Penalty severity | Sector-specific; DPDPA up to ₹250 crore | Up to 7% global turnover | Sector and state variable |
| International influence | Growing | Substantial (Brussels effect) | Influential through NIST |

### The Tier 2 framing — governing while the policy is still being written

Tier 1 frameworks are relatively easy to apply when they are fully enacted, well-defined, and enforcement-grade. V2.3.1 is none of these things yet. The Indian AI Policy framework is advisory, principles-based, evolving, and incomplete. This creates the real governance challenge this chapter addresses: **how do you build a governance architecture when the policy framework is still being written?**

Tier 2 teaches the operational skill of governing under policy ambiguity — designing architectures that satisfy current advisory requirements, anticipate the likely trajectory of India's evolving framework, and position organisations to absorb new requirements without rebuilding governance from scratch. This is the highest-order governance skill in the Indian context, precisely because India's AI regulatory landscape is in rapid flux.

### The deferred sessions' key insights (from T2.V2.3.1)

**Session 1 wrap-up (verbatim):**

**Advisory principles are operational requirements without an enforcement timeline.** The absence of enforcement does not reduce the governance obligation — it only means the harm from non-compliance is currently borne by affected parties (rejected loan applicants, underpaid claimants, misdiagnosed patients) rather than by regulators. When enforcement arrives, the governance architecture that exists at that moment determines the accountability position. Building governance now is not getting ahead of regulation — it is preventing the harm that regulation is designed to prevent.

**Session 2 wrap-up (verbatim):**

The cross-sectoral integration insight: India's AI governance landscape is not five separate frameworks that happen to overlap. It is one governance problem — accountable AI that protects people and markets — addressed by multiple regulatory actors using different instruments. A practitioner who understands the underlying problem can navigate the frameworks as expressions of that problem, not as separate compliance checklists. This is why integrated governance programmes are more defensible than compliance silos: they demonstrate that the organisation understands the governance problem, not just the regulatory rules.

## Hour 2 — Case Study 3.2: The Architectural Stability Assessment

> **Source:** T2.V2.3.1 §Session 3 — Case Study 3.2 (compression boundary — this is the session's single worked case study; internal exercise timing 30 minutes is rescaled to fill this 60-minute hour, with transfer and reflection steps added around the delivered canonical content).

### Session 3 overview (from T2.V2.3.1)

**Core tension:** Governance architectures built for today's regulatory requirements may be non-compliant or sub-optimal when India's AI governance framework evolves. Rebuilding governance architecture after enforcement begins is expensive, disruptive, and potentially signals non-compliance during the rebuild period. But over-building governance for future requirements not yet specified is wasteful and may create unnecessary operational complexity.

**Session 3 teaches:** How to assess the likely evolution trajectory of Indian AI regulation; how to identify which elements of a governance architecture are stable (unlikely to change regardless of regulatory evolution) versus volatile (likely to need modification); and how to design governance architectures with deliberate adaptability — extensible without requiring full rebuild.

**Context:** Prism Technologies is a Series B startup that has built an AI governance platform for enterprise clients. They are assessing their own platform's architecture against the trajectory of Indian AI regulation. Their CTO asks: "Which parts of our governance platform architecture are stable — things we will not need to change regardless of how India's AI law evolves? Which parts are volatile — things we will need to modify as regulations change?"

**Why this case:** Case Study 3.2 is the case the chapter's own capstone builds on — Component 5 of the Indian AI Governance Readiness Assessment (T2.V2.3.1 §Capstone) states: "Using the stability-volatility framework from Case Study 3.2, classify each governance mechanism in the organisation's current architecture as stable or volatile. For volatile elements: specify how they should be redesigned to be extensible." It is the case the chapter's culminating future-proofing arc rests on, and the only case the capstone names directly — making it the foundational case of the chapter's architecture.

### Step 1 — The stability question and element inventory (10 min)

Students are given a list of governance architecture elements. For each element, they assess: stable (core governance infrastructure unlikely to change) or volatile (specific mechanism likely to need modification as requirements evolve).

| Architecture element | Stable or volatile? | Reasoning |
|---|---|---|
| Audit trail generation and storage | | |
| Consent management mechanism | | |
| Model risk register | | |
| Board reporting dashboard | | |
| Kill switch mechanism | | |
| Fairness audit methodology | | |
| Explainability mechanism | | |
| Third-party vendor assessment process | | |
| High-risk AI classification system | | |
| Conformity assessment documentation | | |

### Step 2 — Pairs stability-volatility assessment (15 min)

**Exercise 3.2 — Stability-volatility assessment (30 minutes, pairs)**

*Rescaled to 15 minutes for this compressed platform session.*

Working in pairs, students complete the table for all ten elements with reasoning. Note the Tier 2 discipline: stability and volatility are assessed against India's evolving framework trajectory — not against today's rules. An element required by every existing and every proposed framework is stable; an element whose specific parameters may be re-specified under future law is volatile.

### Step 3 — Canonical assessment debrief (20 min)

**Canonical assessment (trainer reference):**
- **Stable:** Audit trail, kill switch mechanism, board reporting, model risk register, third-party vendor assessment — these are required by every existing framework and every proposed framework; they will not become less required
- **Volatile:** Consent management (DPDPA implementation rules may change specific requirements), fairness audit methodology (thresholds and protected characteristics may be specified differently under future law), high-risk AI classification (India's final classification scheme may differ from EU Act), explainability mechanism (depth and format of explainability may be specified differently), conformity assessment (not yet required in India; will become required when high-risk AI law is enacted)

**Insight:** Stable elements should be built with depth and durability. Volatile elements should be built with extensibility — designed to accept new parameters, new thresholds, new reporting formats without architectural rebuild.

### Step 4 — Transfer to your own architecture (10 min)

Apply the stability-volatility framework to your own V2 Governance Architecture Specification elements. For each element in your architecture (governance cycle gates, persona authority boundaries, protocol audit logs, regulatory mapping sections), classify stable or volatile and record what an extensible design would require. This is the direct capstone bridge: your V2 architecture must absorb India's regulatory evolution as extensions, not rebuilds.

### Step 5 — Reflection (5 min)

- Why is the politically-driven tendency to over-build volatile elements (e.g., high-risk classification) tempting?
- What does "build volatile elements extensible, not fixed" mean for a governance architecture's contract with engineering?

### Tier 2 Pedagogical Note

**Trainer profile required:** Framework-operational with policy literacy. This chapter requires a trainer who can navigate the distinction between advisory principles and enforceable obligations without either overstating the current legal weight or dismissing the practical governance relevance. Sector-operational BFSI experience is not required — but familiarity with India's policy development process and the landscape covered in V2.3.1 Tier 1 is essential.

**Dual-use property:** This chapter's content is directly applicable to MindFleet's positioning narrative — the "Governance-First AI" thesis is precisely the approach India's AI Policy is advocating. Students who master this chapter can explain why MindFleet's architecture is ahead of the regulatory curve, not merely compliant with it.

The future-proofing insight: governance architecture future-proofing is not prediction. No one can predict exactly what India's AI law will require. Future-proofing is building on the stable foundations that all governance frameworks share — accountability, transparency, audit trail, human oversight, periodic review — while keeping volatile elements extensible. An organisation that has built its governance on these foundations will absorb new regulations as extensions. An organisation that has built governance as a compliance checklist for current rules will face a rebuild every time the rules change.

## Break

## Hour 3 — Capstone progression: V2 — Indian AI Policy alignment added

### What this session contributes to your capstone

This is Hour 3 of a Tier 2 session: the capstone progression hour. Today you add the **Indian AI Policy alignment** section to your V2 Governance Architecture Specification — per the master programme architecture, the V2 contribution for S08 is "Indian AI Policy alignment added," and the V2 specification requires the section to show "how the architecture satisfies the principles in V2.3.1." The analytical scaffold for this contribution is the chapter's capstone structure — the Indian AI Governance Readiness Assessment — which you produce against your chosen deployment context and commit as the alignment section.

### The artefact structure — Indian AI Governance Readiness Assessment (per T2.V2.3.1 §Capstone)

### Brief

Design an **Indian AI Governance Readiness Assessment** for a specified organisation context. The assessment must evaluate the organisation's current governance architecture against both current Indian regulatory requirements and the likely trajectory of India's evolving AI governance framework — producing a readiness score, a gap analysis, and a prioritised remediation roadmap.

### Required artefact components

**Component 1 — Organisation profile (1–2 pages)**
Specify the organisation: sector, size, AI systems deployed (at least two, with different regulatory exposures), current governance architecture summary (what exists today).

**Component 2 — Regulatory applicability matrix (table)**
Map every applicable Indian regulatory framework to every AI system in the organisation's profile. For each framework-system combination: applicable (yes/no) and primary governance obligation triggered.

**Component 3 — Current state gap analysis**
For each of the five governance patterns from V3.2.6 (board accountability, audit trail, periodic review, vendor governance, disclosure), assess the organisation's current maturity on a 4-level scale:
- Level 1 — Not present: no governance mechanism exists
- Level 2 — Documented only: policy exists but is not operationally implemented
- Level 3 — Operationally implemented: mechanism exists and functions, but is not independently validated
- Level 4 — Independently validated: mechanism exists, functions, and is validated by an independent party

For each gap (anything below Level 3 for current requirements; anything below Level 2 for advisory requirements), document: what is missing, what regulatory framework is affected, and the consequence of non-closure.

**Component 4 — Trajectory assessment**
Identify two specific developments in India's emerging AI governance landscape (from V2.3.1 Tier 1 content and this chapter's case studies) that will create new governance requirements for this organisation within 24–36 months. For each development: what governance requirement will it create, and what does the organisation need to do now to prepare?

**Component 5 — Stability-volatility map**
Using the stability-volatility framework from Case Study 3.2, classify each governance mechanism in the organisation's current architecture as stable or volatile. For volatile elements: specify how they should be redesigned to be extensible.

**Component 6 — Prioritised remediation roadmap**
A 24-month remediation roadmap that closes the identified gaps and prepares for the trajectory developments. The roadmap must: sequence actions by priority (severity × time to close), specify who owns each action, and identify the milestone that signals each gap is closed.

**Component 7 — Governance readiness score**
A single composite score (1–100) reflecting the organisation's overall AI governance readiness — for current requirements and for anticipated future requirements. Document the methodology for calculating the score (how are the five pattern scores weighted? how does trajectory preparedness factor in?). The score must be defensible — a different assessor using the same methodology and the same evidence should arrive at approximately the same score.

### Capstone work (45 min)

Using your selected deployment context (the same context you selected for V1 and will use for V3), produce the **Indian AI Policy alignment** section of your V2 Governance Architecture Specification by working the readiness assessment scaffold:

1. **Organisation profile (Component 1)** — state the deployment context and its regulatory exposures.
2. **Regulatory applicability matrix (Component 2)** — map every applicable Indian instrument (DPDPA, IT Act, MeitY Advisory, NITI principles, sector regulators as applicable) to each AI system in the context.
3. **Current state gap analysis (Component 3)** — score the five governance patterns on the 4-level scale; document gaps and consequences.
4. **Trajectory assessment (Component 4)** — identify two evolving-landscape developments that create new requirements within 24–36 months (per Hour 1's trajectory observations).
5. **Stability-volatility map (Component 5)** — apply the Hour 2 framework to your architecture's mechanisms.
6. **Prioritised remediation roadmap (Component 6)** — sequence by priority (severity × time to close), with named-role owners and closing milestones.
7. **Governance readiness score (Component 7)** — a single defensible 1–100 score with documented methodology.

Apply the Tier 2 discipline from Hour 2. Commit the completed section to your V2 Google Doc; the commit timestamp is your Hour 3 attendance verification.

**Common student errors to watch for (T2.V2.3.1 §Capstone, Trainer facilitation notes):**

1. **Conflating advisory and mandatory requirements** — students frequently treat NITI Aayog Responsible AI principles as equivalent in legal weight to DPDPA obligations. The assessment artefact must distinguish the two explicitly. Advisory non-compliance creates risk; mandatory non-compliance creates liability. Different consequence levels require different remediation urgency.

2. **Under-identifying trajectory developments** — students often identify only the most prominent trajectory development (unified AI Act) and miss sector-specific evolutions (healthcare AI governance, public sector AI governance, mandatory ESG disclosure of AI risk). Push students to identify sector-relevant trajectory developments, not just the headline development.

3. **Scoring without methodology** — the governance readiness score is only valuable if the methodology is documented. A score of "72/100" without a scoring methodology is meaningless. Require students to show the calculation, not just the result.

4. **Remediation roadmap without ownership** — every remediation action must have a named role (not person — role) that owns it. Actions without owners are not actions — they are aspirations.

Your response has been recorded.

### Artefact contribution and defence note

The capstone marking scheme for this artefact is maintained in the paired delivery guide, excluded from canon per R3 / Blueprint D11.

**This chapter's unique capstone challenge:** Unlike the other Tier 2 chapters where the framework is fully specified and the capstone tests application depth, this chapter's capstone requires students to reason about an evolving landscape. The most sophisticated artefacts will acknowledge what is uncertain, document the uncertainty explicitly, and design governance architecture that is robust to multiple plausible regulatory trajectories — not just the single most likely one. This is the governance equivalent of scenario planning, and it is a genuinely advanced skill.

- Written artifact submitted electronically
- 15-minute oral defence with 5-minute structured Q&A from 2 examiners
- Examiners probe the reasoning behind the readiness score and the stability-volatility classifications
- This session's contribution is the **Indian AI Policy alignment** section of V2 (per the master programme architecture, S08 V2 contribution); V2 is refined through S09 and reviewed for integration at S14

## Session close

**Comprehension check (1 sentence in chat):** Why is India's AI governance a composite framework rather than a single law, and what is the stability-volatility test for any governance mechanism in your architecture?

**Deferred to direct canon reference:** T2.V2.3.1 internal Sessions 1 and 2 (Governing Under Policy Ambiguity — Principles Without Statutes; Cross-Sectoral Integration — Where Policy Meets Sector Regulation) and Case Studies 1.1, 1.2, 1.3, 2.1, 2.2, 2.3, 3.1 and 3.3, which this single-session pilot compresses out. The canonical overviews of the two deferred sessions, for direct reference:

**Session 1 overview (verbatim):**

**Core tension:** India's AI Policy provides principles (responsible AI, human-centric design, safety, accountability) but no enforceable rules. An organisation that waits for the rules to be written before building governance is taking a risk — both the risk of regulatory surprise and the risk of AI harm occurring before governance is in place. An organisation that builds governance architecture based on principles alone risks building the wrong architecture when rules are eventually written.

**Session 1 teaches:** How to translate advisory principles into operational governance decisions; how to assess the "regulatory distance" between current advisory requirements and likely future statutory requirements; and how to design governance that is principle-compliant now and rule-ready later.

**Session 2 overview (verbatim):**

**Core tension:** Most organisations are subject to both India's cross-sectoral AI Policy principles and one or more sector-specific regulatory frameworks (RBI, IRDAI, SEBI, DPDPA). The sector frameworks are more specific and more enforceable. But they do not cover every governance dimension that the AI Policy addresses. A governance architecture built only to satisfy the sector framework may still be non-compliant with the AI Policy's principles — and vice versa.

**Session 2 teaches:** How to identify the governance obligations that come only from the AI Policy (not from sector frameworks); how to build integrated governance architectures that satisfy both; and how to present a coherent governance position to a regulator, investor, or board that asks: "Are you compliant with India's AI governance requirements?"

When you encounter the deferred sessions in later Tier 2 work, the composite-literacy fluency and the stability-volatility discipline you developed here are their foundation.

**Preview of Session 9:** Session 9 delivers the Autonomous Enterprise category at Tier 2 depth (V2.4.1 + T2.V2.4.1) — the strategic synthesis session where you defend a category-positioning position for your deployment context and add the Autonomous Enterprise positioning section to your V2 specification. Ensure your V2 alignment section is committed before then.

> **End of WS-T2-S08.** The Indian AI Policy framework converted India's composite landscape into a governance architecture discipline, anchoring the Indian AI Policy alignment section of the V2 Governance Architecture Specification. Next: Autonomous Enterprise — Applied.
