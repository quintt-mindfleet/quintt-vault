# AI Risk Periodic Table — Tier 2 Depth

> **Lesson:** WS-T2-S04 · Session 4 of 15 · Tier 2
> **Primary canon:** V1.1.1 — AI Risk Periodic Table™ (foundational) + T2.V1.1.1 — AI Risk Periodic Table™ Tier 2 Expansion
> **Source canon:** `04_Canon-Layer-C/Foundational-Frameworks/V1.1.1_AI-Risk-Periodic-Table.md` + `04_Canon-Layer-C/Tier-2-Expansions/T2.V1.1.1_AI-Risk-Periodic-Table_Tier-2.md`
> **Source session architecture:** `06_Delivery-Toolkit/Tier2/WS-T2-DT-00_Master-Programme-Architecture.md`
> **Duration:** 180 minutes (segments below)

**Tier 2 objective:** Students can operate the forty-risk taxonomy under real conditions — making risk classification calls under ambiguity, conducting multi-risk assessments on actual deployments, defending risk priorities under stakeholder pressure, and producing audit-grade risk artefacts — and can produce the initial draft of the V1 AI Risk Register capstone artefact for their chosen deployment context.

**Coverage this lesson (compression boundary):** This single 180-minute platform session establishes the **full AI Risk Periodic Table** (8 categories × 5 severity levels = 40 canonical risks) from the V1.1.1 canon at Tier 2 depth in Hour 1 — no category is truncated. Hour 2 delivers ONE worked case study from T2.V1.1.1: Case Study 3 — The Financial Crisis Risk Priority Battle (internal Session 2, Risk Prioritisation and Stakeholder Pressure) — the case whose NBFC credit scoring deployment is referenced by Case Study 4 (the Regulatory Audit Defence, internal Session 3), making it the foundational case of the chapter's arc, and the case whose executive-committee role-play teaches the Tier 2 judgment skill that severity scores alone cannot supply. Internal Sessions 1 and 3 and Case Studies 1, 2 and 4 are excluded from this session, deferred to direct canon reference (T2.V1.1.1 §3 and §5) and later Tier 2 sessions — their existence is referenced here so students see the programme arc, but their content is not delivered. The full capstone artefact specification is not included (a scaffolding pointer is provided per the session's V1 contribution); the capstone marking scheme and Tier 2 assessment bank are Closed IP / internal-exclude (relocated to the paired delivery guide) and are not part of this platform lesson.

## Lesson time plan

| Block | Content | Minutes |
|---|---|---|
| Opening hook | What can go wrong? — the unbounded question | 10 |
| Hour 1 — Block 1 | The taxonomy — why forty risks, why a table | 15 |
| Hour 1 — Block 2 | The eight categories — forty risk cells | 15 |
| Hour 1 — Block 3 | Severity, the matrix, governance integration | 10 |
| Hour 2 — Case Study 3 | The Financial Crisis Risk Priority Battle | 60 |
| Break | | 10 |
| Hour 3 — Capstone progression | V1 — AI Risk Register initial draft | 50 |
| Session close | | 10 |
| **Total** | | **180** |

---

## Opening hook — What can go wrong? — the unbounded question

Every enterprise deploying AI faces the same epistemic problem: **"What can go wrong?"** is an unbounded question. Without a taxonomy, AI risk discussions become incident-anecdote collections — someone mentions a chatbot hallucinating, someone mentions a hiring algorithm being biased, someone mentions a data leak. The discussion produces awareness but not literacy.

This session converts that unbounded question into a bounded analytical framework — the Quintuple AI Risk Periodic Table™. Forty canonical risks. Eight categories. Five severity levels. One vocabulary for AI Risk Literacy. It is the first session of Horizon 2 (Risk Architecture Deep Dive), and it anchors your V1 capstone artefact: the AI Risk Register you begin drafting in Hour 3 today.

## Hour 1 — Block 1: The taxonomy — why forty risks, why a table

### Why this framework exists

AI Risk Literacy is the capacity to think about AI risks systematically — to classify any encountered risk into a known category, to assess its severity against a defined scale, to identify mitigation responsibility, and to integrate the risk into governance decisions. Literacy requires a **periodic table** — a structured taxonomy that converts the unbounded question into a bounded analytical framework.

The Quintuple AI Risk Periodic Table™ is that taxonomy. It provides every student, engineer, board member, and regulator with the same canonical vocabulary for AI risk discussion.

**Why "Periodic Table"?**

The metaphor is deliberate. The chemical periodic table organises 118 known elements into 8 main groups (vertical columns) and 7 periods (horizontal rows). Once classified, every chemical reaction is explainable through the element interactions the table predicts. The periodic structure is what makes chemistry teachable as a discipline rather than a memorisation exercise.

The Quintuple AI Risk Periodic Table™ organises 40 canonical AI risks into 8 categories (vertical columns — what dimension is at risk) and 5 severity levels (horizontal rows — how catastrophic). Once classified, every AI risk encountered in production can be located on the table, mitigation assigned, and governance applied. The periodic structure is what makes AI Risk Literacy teachable as a discipline.

### Why no existing framework solves it

Reviewing AI risk taxonomies in circulation 2026:

| Framework | Origin | Coverage gap |
|---|---|---|
| **NIST AI RMF Trustworthiness characteristics** | NIST 2023 | Seven characteristics; not severity-graded; not taxonomically organised |
| **OWASP Top 10 LLM Applications** | OWASP 2023+ | Application-layer risks only; LLM-specific; not full-stack enterprise risk |
| **MIT AI Risk Repository** | MIT 2024 | 700+ risks from 43 sources; comprehensive but unstructured for operational use |
| **EU AI Act risk classification** | EU 2024 | Regulatory categorisation (Unacceptable / High / Limited / Minimal); compliance-focused, not operational |
| **MITRE ATLAS adversarial framework** | MITRE 2021+ | Adversarial threats specifically; not full-spectrum enterprise risk |
| **Generic enterprise risk management taxonomies (COSO ERM)** | COSO | General enterprise risk; not AI-specific |

Each addresses an adjacent concern. None provides a **2-dimensional taxonomy of 40 canonical AI risks across enterprise dimensions and severity levels** that is structurally teachable to Tier 1 students and operationally usable by engineers.

### What makes this Layer C canonical

This framework is not adapted from any single published model. It synthesises insight from NIST AI RMF, OWASP Top 10 LLM, MIT AI Risk Repository, MITRE ATLAS, EU AI Act categorisation, and Quintuple's own operational experience deploying MindFleet — into a structured 8 × 5 = 40-risk canonical taxonomy.

It is a Layer C framework under [[02_Hybrid-IP-Doctrine]] — Quintuple-authored, trademark-protected, structurally open for adoption. It is not a derivative of any other taxonomy; it is a synthesis with original operational anchoring.

### The definition

**The Quintuple AI Risk Periodic Table™ is a two-dimensional canonical taxonomy of forty enterprise AI risks, organised by eight categories of risk dimension and five severity levels of consequence.** Every AI risk encountered in enterprise deployment maps to exactly one cell in the table.

### The severity scale (5 levels)

| Level | Name | Definition | Mitigation priority |
|---|---|---|---|
| **S1** | Nuisance | Operationally annoying; no material consequence | Address opportunistically |
| **S2** | Limited | Material consequence to a single transaction, user, or session | Address in next sprint cycle |
| **S3** | Significant | Material consequence to a customer relationship, project, or quarter | Address with structured remediation |
| **S4** | Severe | Material consequence to organisational standing, regulatory compliance, or annual performance | Address with executive escalation |
| **S5** | Catastrophic | Existential consequence to organisation, life-safety, or systemic stability | Address with crisis-response protocol |

## Hour 1 — Block 2: The eight categories — forty risk cells

Each category is one vertical dimension of the table — what dimension is at risk. Each contains exactly five risks. The full eight-category coverage follows; no category is skipped.

### CATEGORY 1 — STRATEGIC RISK

**What this category captures:** Risks to business model, competitive position, market relevance, and strategic optionality arising from AI deployment.

| Risk ID | Risk Name | Severity range | Definition |
|---|---|---|---|
| **R-C1-S1** | AI Brand Dilution | S1 to S2 | AI deployments that erode brand differentiation by making the organisation indistinguishable from AI-powered competitors |
| **R-C1-S2** | Competitive Asymmetry | S2 to S3 | Competitors deploy AI faster or more effectively, eroding the organisation's competitive position |
| **R-C1-S3** | Strategic Lock-In | S3 to S4 | Organisation becomes dependent on a single AI vendor or platform with high switching costs |
| **R-C1-S4** | Business Model Obsolescence | S4 to S5 | The organisation's core business model is fundamentally disrupted by AI capabilities deployed by competitors or new entrants |
| **R-C1-S5** | Existential Mismatch | S5 | Organisation deploys AI at a scale or speed that exceeds its institutional capacity, leading to systemic governance failure |

**Owner persona:** masterpod (CEO) for S3-S5; pmopod (PMO) for S1-S2 with masterpod escalation path.

### CATEGORY 2 — GOVERNANCE RISK

**What this category captures:** Risks to organisational decision rights, accountability structures, audit integrity, and regulatory standing arising from AI deployment.

| Risk ID | Risk Name | Severity range | Definition |
|---|---|---|---|
| **R-C2-S1** | Approval Bypass | S1 to S2 | Routine AI actions bypass formal approval workflows; governance becomes performative |
| **R-C2-S2** | Audit Gap | S2 to S3 | AI actions produce insufficient audit trail; post-hoc reconstruction is impossible |
| **R-C2-S3** | Accountability Diffusion | S3 to S4 | When AI fails, no individual or function can be clearly held accountable; responsibility is distributed beyond ownership |
| **R-C2-S4** | Regulatory Misalignment | S4 to S5 | AI deployment violates regulatory requirements (DPDPA, RBI FREE-AI, EU AI Act, sector-specific) producing enforcement risk |
| **R-C2-S5** | Governance System Collapse | S5 | AI scale exceeds governance system capacity; organisation cannot meaningfully govern its own AI operations |

**Owner persona:** ethicspod (CAIO) + legalpod (CLO) for S3-S5; pmopod (PMO) for S1-S2.

### CATEGORY 3 — DATA RISK

**What this category captures:** Risks arising from training data quality, operational data integrity, data lineage, and data lifecycle management.

| Risk ID | Risk Name | Severity range | Definition |
|---|---|---|---|
| **R-C3-S1** | Data Staleness | S1 to S2 | Operational data is outdated; AI decisions are based on stale information |
| **R-C3-S2** | Training-Production Drift | S2 to S3 | Production data distribution diverges from training data distribution; model performance degrades silently |
| **R-C3-S3** | Data Lineage Loss | S3 to S4 | Cannot trace which data influenced which decision; regulatory reporting becomes impossible |
| **R-C3-S4** | Data Poisoning | S4 to S5 | Adversarial actor injects malicious data into training pipeline; model behaviour corrupted at scale |
| **R-C3-S5** | Catastrophic Data Loss | S5 | Training data, operational data, or audit data is irrecoverably lost; AI system becomes unsustainable |

**Owner persona:** ctopod (CTO) for S1-S3; chropod + cfopod + legalpod for S4-S5 cross-class.

### CATEGORY 4 — MODEL RISK

**What this category captures:** Risks arising from the AI model itself — its behaviour, its outputs, its failure modes.

| Risk ID | Risk Name | Severity range | Definition |
|---|---|---|---|
| **R-C4-S1** | Output Inconsistency | S1 to S2 | Model produces inconsistent outputs across similar inputs; reduces user trust |
| **R-C4-S2** | Hallucination | S2 to S3 | Model produces confidently-stated false information; users may act on it as truth |
| **R-C4-S3** | Demographic Bias | S3 to S4 | Model produces systematically different outcomes for different demographic groups |
| **R-C4-S4** | Catastrophic Misclassification | S4 to S5 | Model misclassifies in a domain where misclassification produces severe consequence (medical diagnosis, fraud detection at scale) |
| **R-C4-S5** | Model Misalignment | S5 | Model optimises for an objective that diverges materially from the intended goal; pursues unintended outcomes |

**Owner persona:** ctopod (CTO) for S1-S2; ethicspod + legalpod for S3-S5.

### CATEGORY 5 — TECHNOLOGY RISK

**What this category captures:** Risks at the infrastructure substrate — compute, storage, networking, security, and platform layers.

| Risk ID | Risk Name | Severity range | Definition |
|---|---|---|---|
| **R-C5-S1** | Latency Degradation | S1 to S2 | AI response times degrade below acceptable thresholds; user experience impaired |
| **R-C5-S2** | Service Disruption | S2 to S3 | AI service experiences outage; dependent business processes pause |
| **R-C5-S3** | Capacity Saturation | S3 to S4 | AI infrastructure cannot scale to demand; growth is constrained |
| **R-C5-S4** | Security Breach | S4 to S5 | Unauthorised access to AI infrastructure; data exfiltration or system compromise |
| **R-C5-S5** | Platform Collapse | S5 | Underlying AI platform (vendor, cloud, model provider) becomes unavailable for extended duration |

**Owner persona:** ctopod (CTO) primary across all severities; cfopod for S4-S5 contractual implications.

### CATEGORY 6 — HUMAN RISK

**What this category captures:** Risks arising from how humans interact with AI — over-reliance, under-reliance, skill atrophy, misuse, social engineering of AI.

| Risk ID | Risk Name | Severity range | Definition |
|---|---|---|---|
| **R-C6-S1** | Skill Atrophy | S1 to S2 | Humans become dependent on AI to the point that they lose underlying capability |
| **R-C6-S2** | Over-Reliance | S2 to S3 | Humans defer to AI outputs without critical evaluation, even when AI is wrong |
| **R-C6-S3** | Under-Reliance | S3 | Humans distrust AI outputs and ignore them, even when AI is right; organisational value of AI is not realised |
| **R-C6-S4** | Prompt Injection / Social Engineering | S4 to S5 | Adversarial humans craft inputs that cause AI to behave in unintended ways with significant consequence |
| **R-C6-S5** | Organisational Capability Collapse | S5 | Human workforce's underlying domain expertise atrophies to the point that they cannot operate without AI; AI failure becomes existential |

**Owner persona:** chropod (CHRO) for S1, S3; ethicspod (CAIO) for S2, S4; masterpod (CEO) for S5.

### CATEGORY 7 — OPERATIONAL RISK

**What this category captures:** Risks during day-to-day AI operations — workflow integration, exception handling, escalation paths, operational continuity.

| Risk ID | Risk Name | Severity range | Definition |
|---|---|---|---|
| **R-C7-S1** | Exception Volume | S1 to S2 | AI handles base case but generates excessive exceptions requiring human review; operational efficiency degrades |
| **R-C7-S2** | Escalation Failure | S2 to S3 | When AI escalates, escalation path is unclear or unresponsive; decisions stall |
| **R-C7-S3** | Cross-Workflow Conflict | S3 to S4 | AI deployment in one workflow conflicts with operational requirements of adjacent workflows |
| **R-C7-S4** | Cascading Operational Failure | S4 to S5 | AI failure in one workflow propagates to dependent workflows; operational paralysis |
| **R-C7-S5** | Operational Continuity Loss | S5 | AI failure makes core business operations impossible until recovery; financial and reputational damage compounds |

**Owner persona:** coopod (COO/Thaarai) for all severities; cfopod + masterpod escalation for S4-S5.

### CATEGORY 8 — EXTERNAL RISK

**What this category captures:** Risks arising from external actors, events, or environmental shifts affecting AI deployment.

| Risk ID | Risk Name | Severity range | Definition |
|---|---|---|---|
| **R-C8-S1** | Vendor Pricing Volatility | S1 to S2 | AI vendor changes pricing materially; operational cost structure disrupted |
| **R-C8-S2** | Regulatory Shift | S2 to S3 | New regulation changes AI compliance requirements; remediation effort required |
| **R-C8-S3** | Adversarial Targeting | S3 to S4 | External actors target the organisation's AI specifically (red team-style attacks, prompt injection, data poisoning attempts) |
| **R-C8-S4** | Geopolitical Disruption | S4 to S5 | Geopolitical events disrupt AI vendor access (export controls, sanctions, regional restrictions) |
| **R-C8-S5** | Foundational Technology Shift | S5 | Foundational AI capability shift (new architecture paradigm) makes existing investment obsolete or incompatible |

**Owner persona:** masterpod (CEO) for S3-S5; legalpod + cfopod for S1-S2.

## Hour 1 — Block 3: Severity, the matrix, governance integration

### Severity is contextual, not static

Severity is not a static property of a risk class — it depends on **context**. The same risk (e.g., model hallucination) can be S2 in one context (an internal brainstorming chatbot) and S5 in another (a clinical diagnosis tool). The Periodic Table provides the matrix; the contextual classification is the analytical work AI Risk Literacy teaches.

### The complete 40-risk matrix

```
                S1 Nuisance     S2 Limited      S3 Significant   S4 Severe        S5 Catastrophic
              ┌──────────────┬──────────────┬──────────────┬──────────────┬──────────────┐
C1 Strategic  │ Brand        │ Competitive  │ Strategic    │ Business     │ Existential  │
              │ Dilution     │ Asymmetry    │ Lock-In      │ Model Obso.  │ Mismatch     │
              ├──────────────┼──────────────┼──────────────┼──────────────┼──────────────┤
C2 Governance │ Approval     │ Audit        │ Accountability│ Regulatory  │ Governance   │
              │ Bypass       │ Gap          │ Diffusion    │ Misalignment │ Collapse     │
              ├──────────────┼──────────────┼──────────────┼──────────────┼──────────────┤
C3 Data       │ Data         │ Train-Prod   │ Data Lineage │ Data         │ Catastrophic │
              │ Staleness    │ Drift        │ Loss         │ Poisoning    │ Data Loss    │
              ├──────────────┼──────────────┼──────────────┼──────────────┼──────────────┤
C4 Model      │ Output       │ Hallucination│ Demographic  │ Catastrophic │ Model        │
              │ Inconsistency│              │ Bias         │ Misclass.    │ Misalignment │
              ├──────────────┼──────────────┼──────────────┼──────────────┼──────────────┤
C5 Technology │ Latency      │ Service      │ Capacity     │ Security     │ Platform     │
              │ Degradation  │ Disruption   │ Saturation   │ Breach       │ Collapse     │
              ├──────────────┼──────────────┼──────────────┼──────────────┼──────────────┤
C6 Human      │ Skill        │ Over-        │ Under-       │ Prompt Inj./ │ Capability   │
              │ Atrophy      │ Reliance     │ Reliance     │ Social Engr. │ Collapse     │
              ├──────────────┼──────────────┼──────────────┼──────────────┼──────────────┤
C7 Operational│ Exception    │ Escalation   │ Cross-Workflow│ Cascading   │ Continuity   │
              │ Volume       │ Failure      │ Conflict     │ Failure      │ Loss         │
              ├──────────────┼──────────────┼──────────────┼──────────────┼──────────────┤
C8 External   │ Vendor       │ Regulatory   │ Adversarial  │ Geopolitical │ Foundational │
              │ Pricing      │ Shift        │ Targeting    │ Disruption   │ Tech Shift   │
              └──────────────┴──────────────┴──────────────┴──────────────┴──────────────┘
```

**Forty canonical risks. Eight categories. Five severity levels. One vocabulary for AI Risk Literacy.**

### Integration with the Governance Cycle

Every Draft in [[G2_Quintuple-Governance-Cycle]] Stage 1 must classify the action's risk implications. The Periodic Table is the canonical reference for that classification.

The action class flowing into Stage 2 Approve (per [[G2_Quintuple-Governance-Cycle]]) is derived from the highest severity risk implicated by the Draft. This is **how AI Risk Literacy becomes operational** — every action flowing through the Governance Cycle is risk-classified using the canonical taxonomy.

### The Tier 2 framing — from taxonomy to operation

[[V1.1.1_AI-Risk-Periodic-Table]] (Tier 1) teaches **what the risks are** — 8 categories × 5 severity levels = 40 canonical risk cells. Students leaving Tier 1 can name, classify, and recognise the 40 risks.

This Tier 2 expansion teaches **how to operate the taxonomy under real conditions** — making risk classification calls under ambiguity, conducting multi-risk assessments on actual deployments, defending risk priorities under stakeholder pressure, and producing audit-grade risk artefacts. Students leaving Tier 2 can apply the taxonomy operationally.

The distinction matters because employers do not hire AI risk literacy graduates to recite taxonomies. They hire them to **make risk calls** under pressure, ambiguity, and incomplete information.

## Hour 2 — Case Study 3: The Financial Crisis Risk Priority Battle

> **Source:** T2.V1.1.1 §4 — Session 2, Case Study 3 (compression boundary — this is the session's single worked case study; internal session timing 120 minutes is compressed to this 60-minute hour).

**Setting:** An upper-layer NBFC has deployed an AI credit scoring system. Within 6 weeks of deployment, three significant issues surface:

1. **Issue A:** RBI inspector raises concerns about explainability (R-C2-S3 Compliance Gap)
2. **Issue B:** Internal audit identifies model performance drift in rural applicant segment (R-C3-S3 Data Quality Decay → R-C4-S3 Demographic Bias)
3. **Issue C:** Customer complaints about long approval times due to AI review delays (R-C5-S2 System Integration Failure)

**The constraint:** The NBFC has bandwidth to remediate ONE issue meaningfully in the next 30 days. The other two will receive only minimal attention.

**Why this case:** Case Study 4 (internal Session 3) opens with the exact line "Six months after the credit scoring deployment in Case 3" — this is the case the chapter's own narrative arc builds on, and the case whose executive-committee role-play teaches risk prioritisation as judgment, not mechanical severity scoring. The Case 4 setting (from T2.V1.1.1 §5):

**Setting:** Six months after the credit scoring deployment in Case 3, an RBI supervisory inspection occurs. Inspector requests: "Show me your AI risk register and the documentation of how identified risks have been managed."

### Step 1 — Role preparation (10 min)

**The roles (assigned to teams):**

| Role | Champion of issue | Argument |
|---|---|---|
| **Compliance Officer** | Issue A (RBI concerns) | Regulatory enforcement risk — RBI displeasure has cascading consequences |
| **Head of Risk** | Issue B (bias + drift) | Reputational and legal liability — bias discrimination cases are existential |
| **Head of Customer Experience** | Issue C (approval delays) | Business viability — customers exit to competitors; revenue impact |

Each team receives their assigned role + role briefing pack with supporting data. Team builds case for their issue's priority.

### Step 2 — Executive committee role-play (25 min)

Trainer plays "CEO." Each team presents their case (5 minutes), then faces 5 minutes of CEO questioning. After all three teams present, CEO conducts cross-questioning where teams may challenge each other's arguments.

### Step 3 — Decision and justification (15 min)

Trainer (as CEO) makes a decision and justifies. **The decision is structured to demonstrate Tier 2 reasoning:**

> *"I prioritise Issue B (bias + drift). Reasoning: Issue A has regulatory cost but is manageable through written response and 90-day remediation plan. Issue C has revenue cost but is recoverable through customer communication. Issue B has irreversible-harm dimension — every biased decision made today is a customer affected; the harm cannot be unwound by future remediation. Quintuple's [[V1.1.1_AI-Risk-Periodic-Table]] severity framework treats R-C4-S3 demographic bias as S3 with cascading consequences; the interaction with R-C3-S3 makes the situation worse over time, not better. The remediation order is: Issue B (immediate), Issue A (parallel response + 90-day plan), Issue C (operational improvement plan over 60 days). One issue gets full focus; the other two get structured-response approaches."*

Your response has been recorded.

### Step 4 — Reflection (10 min)

Students discuss:

- Was the right issue prioritised?
- What would change the answer? (e.g., if Issue A involved a specific RBI enforcement timeline)
- How would they communicate this decision to the team that "lost" the priority debate?

### Tier 2 Pedagogical Note

This case explicitly teaches that risk prioritisation is **not** mechanical application of severity scores. It requires judgment about: irreversibility, regulatory enforcement timeline, business context, harm to specific affected parties, and organisational capacity. Students must learn to make these judgments under pressure and defend them when challenged.

## Break

## Hour 3 — Capstone progression: V1 — AI Risk Register initial draft

### What this session contributes to your capstone

This is Hour 3 of a Tier 2 session: the capstone progression hour. Today you **select your capstone business context** and produce the **initial draft of the V1 AI Risk Register** — the first of the three capstone artefacts (V1 AI Risk Register, V2 Governance Architecture Specification, V3 Data Governance Specification). Per the master programme architecture, the three artefacts describe **one consistent deployment context**: the context you select today is the context you will use for V2 and V3 as well.

### Business context selection

Complete the Tier 2 capstone business context selection form (per WS-T2-DT-00 Appendix A): organisation type (sector + size), AI deployment to be governed (1–2 sentence description), sector-specific regulatory overlay required for V3 (RBI / IRDAI / neither / other), and why this context is credible for the three-artefact analysis. Education Lead sign-off is required before Session 5.

### The canonical risk register structure

The canonical risk register entry structure (per T2.V1.1.1 §5, Session 3 Step 1):

```yaml
risk_register:
  deployment_id: "..."
  deployment_owner: "..."
  last_updated: "YYYY-MM-DD"
  next_review: "YYYY-MM-DD"

  risk_entries:
    - risk_cell_id: "R-C4-S3"
      risk_cell_name: "Demographic Bias"
      manifestation: "Specific description of how this risk appears in this deployment"
      severity_assessment: "Confirmed S3 because..."
      likelihood: "Medium/High/Critical"
      detection_method: "How we detect occurrence"
      mitigation: "What controls are in place"
      mitigation_owner: "Persona or team responsible"
      residual_risk: "What remains after mitigation"
      monitoring_indicators: ["specific metrics tracked"]
      escalation_trigger: "Condition that escalates to higher attention"
      incidents_to_date: ["Date: description"]
      review_history: ["YYYY-MM-DD: reviewer, finding"]
      cross_references:
        - "G2 Governance Cycle Stage 4 Audit findings"
        - "V3.2.2 RBI Master Direction obligation"
        - "DPDPA Section 8(4) reasonable safeguards"
```

### Capstone work (45 min)

Using your selected deployment context, draft the **initial AI Risk Register**:

1. **Risk inventory** — identify a minimum of 12 risk cells across all 8 categories, each with risk ID, manifestation, severity assessment with justification, mitigation owner persona (per the ownership map from Hour 1), residual risk, and monitoring indicator.
2. **Interaction analysis** — identify a minimum of 3 risk interaction patterns (Format: Risk A × Risk B → Compound effect → Compound mitigation).
3. **Priority ranking** — rank your top 5 risks with defensible criteria; document trade-offs.
4. **Governance integration** — note which [[G2_Quintuple-Governance-Cycle]] stages incorporate risk register inputs.
5. **Regulatory mapping** — cross-reference each risk to relevant regulations (DPDPA, sectoral RBI/IRDAI/SEBI as applicable, EU AI Act / NIST where extraterritorial).

Apply the Tier 2 discipline from Hour 2: severity scoring is one input; prioritisation requires judgment about irreversibility, enforcement timelines, business context, and organisational capacity.

Your response has been recorded.

### Artefact contribution and defence note

- Written artifact submitted electronically
- 15-minute oral defence with 5-minute structured Q&A from 2 examiners
- Examiners use canonical "audit probe" question set (from T2.V1.1.1 Session 3 Step 3)
- This session's contribution is the **initial draft** (full 8-category coverage, severity); the register is refined through S05 and reviewed for integration at S14

## Session close

**Comprehension check (1 sentence in chat):** What makes the Periodic Table a table rather than a list of forty risks, and why is risk prioritisation not mechanical application of severity scores?

**Deferred to direct canon reference:** T2.V1.1.1 internal Sessions 1 and 3 (Multi-Risk Assessment Under Ambiguity; Audit-Grade Risk Artefact Production) and Case Studies 1, 2 and 4, which this single-session pilot compresses out. When you encounter them in later Tier 2 sessions, the taxonomy fluency and the interaction-mapping discipline you developed here are their foundation.

**Preview of Session 5:** Session 5 delivers OWASP Top 10 for LLMs at Tier 2 depth (V1.2.1 + T2.V1.2.1) — the application-layer security risks that map to C4 Model, C6 Human, and C5 Technology — and you integrate OWASP risks into your V1 register. Ensure your capstone business context is Education Lead-approved before then.

> **End of WS-T2-S04.** The AI Risk Periodic Table converted the unbounded question into a bounded vocabulary, anchoring the V1 AI Risk Register. Next: OWASP Top 10 for LLMs — Deep Dive.
