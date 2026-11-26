---
title: FDE Programme — Blueprint
type: vertical-kb
status: draft
version: v1.0.1
canon_version: v1.0
last_updated: 2026-10-29
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
agent_scope: internal-exclude
priority: P0-foundational
persona_routing:
  - masterpod
  - ctopod
  - cmopod
related:
  - "[01_Academy-Blueprint](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/01_Academy-Blueprint.md)"
  - "[03_Three-Layer-Canon-Composition-v1.1](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/00_Foundation/03_Three-Layer-Canon-Composition-v1.1.md)"
  - "[04_SMART-Gatekeeping-Methodology](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/00_Foundation/04_SMART-Gatekeeping-Methodology.md)"
  - "[[MindFleet-Academy-Platform-Blueprint]]"
  - "[[Academy-Platform-Master-KB-v1.0]]"
  - "[[Academy-Platform-ADR-P005-Assessment-Integrity-Model-v1.0]]"
  - "[[Academy-Platform-Assessment-Engine-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
  - "[[Lesson-Module-Architecture-v1.0]]"
  - "[Chapter-Authoring-Standard-v1.2](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Chapter-Authoring-Standard-v1.2.md)"
vault_path: Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/FDE-Programme-Blueprint-v1.0.md
tags: [vertical-kb, fde, programme-blueprint, curriculum, academy, semester-2, forward-deployed-engineer, draft]
---

# FDE Programme — Blueprint

> **The master governing document for the Forward Deployed Engineer programme.**
>
> v1.0 DRAFT · 2026-10-29 · Defines what the FDE Programme is, the structure of its
> canon, how it is layered and assessed, and how it is delivered through the MindFleet
> Academy Platform. Every FDE chapter, assessment artefact and platform instruction
> cites this document. Nothing is authored before this exists.

---

## §1 — FOUNDATIONAL PREMISE

### 1.1 Why FDE exists

The AI Governance Programme teaches a student to understand, assess and govern an AI
system. It does not teach them to build one. That gap is the FDE Programme.

The Forward Deployed Engineer is an emerging role in the market: an engineer who works
inside an organisation, deploys AI into real operations, and makes it deliver measurable
business value. The role requires three capabilities that no single existing credential
covers — production engineering, applied AI systems, and customer-facing delivery
judgement.

FDE is therefore not an advanced AI Governance course. It is a different competence,
built on AI Governance as a prerequisite. A student who understands risk and governance
but cannot ship is not deployable. A student who can ship but does not understand risk
is dangerous. FDE is the second half of that sentence.

### 1.2 Programme position — one programme, two semesters

The MindFleet Academy programme is a single journey in two semesters:

| | Semester 1 | Semester 2 |
|---|---|---|
| Programme | AI Governance Programme | **FDE Programme** |
| Purpose | Understand, assess, govern | Build, evaluate, integrate, deploy |
| Prerequisite | 18+, partner college enrolment | **Completion of Semester 1** |
| Structure | 2 tiers · 3 blocks · 3 capstones | 5 strands · 12 units · 36 lessons · 1 capstone |
| Credential | Certificate in AI Governance | **FDE credential** |

The prerequisite is structural, not advisory. FDE chapters assume the vocabulary,
frameworks and regulatory literacy of Semester 1 and do not re-teach them.

### 1.3 What FDE inherits from AI Governance

FDE inherits the following from Semester 1 and does not duplicate them in its own canon:

- **Frameworks** — AI Risk Periodic Table, NIST AI RMF, EU AI Act, DPDPA 2023, OWASP
  Top 10 for LLM Applications, Eight Pillars of Data Governance, Quintuple Governance
  Cycle, Quintuple Protocol Stack, Quintuple Persona Mesh Architecture.
- **The governance posture** — risk-first reasoning, evidence over assertion, disclosed
  AI use, documented accountability.
- **The method** — SMART learning outcomes, layer-classified canon, capstone-and-viva
  credentialing, corpus-boundary discipline.

Where an FDE lesson needs a Semester 1 framework, it **cites and applies** it. It does
not restate it. Restating would double the corpus, create two sources of truth, and put
the same content in the Tutor's index twice.

### 1.4 The platform substrate — the doctrinal inheritance layer

The MindFleet Academy Platform is not the delivery mechanism for the FDE Programme. It
is the **primary Layer C teaching artefact**.

Every strand is instantiated in a live, governed, production system the student is
already using:

| Strand | Live instance in the platform |
|---|---|
| F1 — Foundations and Core Engineering | The academy-api (Hono), the tutor service (Express), typed contracts, container deployment |
| F2 — Applied AI and Agentic Systems | The Tutor pipeline — chunking, hybrid retrieval, reranking, citation, abstention |
| F3 — Enterprise Integration and Architecture | Multi-tenant Supabase with RLS across ~34 tables; Distributor OS dispatch and SKU/pricing RPCs; V-Farm client engagement |
| F4 — Evaluation, Safety and Observability | The RAGAS gate, the immutable audit log (AGF Rule 1), the corpus boundary, the escalation queue, INC-001 |
| F5 — Consulting and Customer Delivery | The Academy commercial motion itself; the Academy Pilot Readiness Blueprint as a live discovery artefact |

This is the strongest coherence property the programme has, and it is not replicable.
A student does not study evaluation theory — they study a system whose context precision
is currently 0.656 against a gate of 0.80, and they reason about why. **Open defects are
teaching material, not embarrassment.** A passing test teaches less than a failing one.

---

## §2 — PROGRAMME STRUCTURE

### 2.1 The three-level model

| Level | Count | Name | Platform mapping | Role |
|---|---|---|---|---|
| 1 | 5 | **Strand** | — (narrative grouping) | The five PDF modules. Groups units into a coherent competence. |
| 2 | 12 | **Unit** | `module` | One week. The mastery-gate container. Holds 3 lessons and one mastery check. |
| 3 | 36 | **Lesson** | `canon-chapter` | One ~200-minute teaching unit. The rendered lesson. |

**Arithmetic:** 12 units × 3 lessons × 200 min = 7,200 min = 120 hours. This is the
programme's full recommended load.

### 2.2 Strand → Unit → Lesson allocation

| Strand | Units | Weeks | Lessons | Minutes |
|---|---|---|---|---|
| F1 — Foundations and Core Engineering | 2 | 1–2 | 6 | 1,200 |
| F2 — Applied AI and Agentic Systems | 3 | 3–5 | 9 | 1,800 |
| F3 — Enterprise Integration and Architecture | 2 | 6–7 | 6 | 1,200 |
| F4 — Evaluation, Safety and Observability | 2 | 8–9 | 6 | 1,200 |
| F5 — Consulting and Customer Delivery | 3 | 10–12 | 9 | 1,800 |
| **Total** | **12** | **12** | **36** | **7,200** |

### 2.3 Chapter ID convention

`chapter_id` = `F{strand}.{unit-within-strand}.{lesson}`

| Example | Reads as |
|---|---|
| `F1.1.1` | Strand 1, unit 1, lesson 1 — week 1 |
| `F2.3.2` | Strand 2, unit 3, lesson 2 — week 5 |
| `F5.3.3` | Strand 5, unit 3, lesson 3 — week 12 |

Three-part, matching the existing canon convention (`2.2.1`). `chapter_id` is always a
quoted string to prevent float parsing. Every chapter additionally carries `week: 1..12`
and `unit_id: "U1".."U12"` in frontmatter.

### 2.4 The complete lesson inventory

This table is the authored target. Chapter authoring proceeds strand by strand in this
order. Slugs are the filename stems.

**F1 — Foundations and Core Engineering (weeks 1–2)**

| ID | Week | Title | Slug |
|---|---|---|---|
| F1.1.1 | 1 | Python as an integration language | `F1.1.1_Python-as-an-Integration-Language` |
| F1.1.2 | 1 | TypeScript and JSON contracts | `F1.1.2_TypeScript-and-JSON-Contracts` |
| F1.1.3 | 1 | Git, tests and repeatability | `F1.1.3_Git-Tests-and-Repeatability` |
| F1.2.1 | 2 | HTTP service basics | `F1.2.1_HTTP-Service-Basics` |
| F1.2.2 | 2 | Async and production hygiene | `F1.2.2_Async-and-Production-Hygiene` |
| F1.2.3 | 2 | Model internals and selection | `F1.2.3_Model-Internals-and-Selection` |

**F2 — Applied AI and Agentic Systems (weeks 3–5)**

| ID | Week | Title | Slug |
|---|---|---|---|
| F2.1.1 | 3 | Specifying the task | `F2.1.1_Specifying-the-Task` |
| F2.1.2 | 3 | Examples and context | `F2.1.2_Examples-and-Context` |
| F2.1.3 | 3 | Structured outputs and rationale | `F2.1.3_Structured-Outputs-and-Rationale` |
| F2.2.1 | 4 | Ingestion and chunking | `F2.2.1_Ingestion-and-Chunking` |
| F2.2.2 | 4 | Embeddings and retrieval | `F2.2.2_Embeddings-and-Retrieval` |
| F2.2.3 | 4 | Grounded generation and citations | `F2.2.3_Grounded-Generation-and-Citations` |
| F2.3.1 | 5 | Retrieval quality and reranking | `F2.3.1_Retrieval-Quality-and-Reranking` |
| F2.3.2 | 5 | Tools, loops and control | `F2.3.2_Tools-Loops-and-Control` |
| F2.3.3 | 5 | ReAct, multi-agent patterns and MCP | `F2.3.3_ReAct-Multi-Agent-and-MCP` |

**F3 — Enterprise Integration and Architecture (weeks 6–7)**

| ID | Week | Title | Slug |
|---|---|---|---|
| F3.1.1 | 6 | Integration patterns | `F3.1.1_Integration-Patterns` |
| F3.1.2 | 6 | Reliability and contracts | `F3.1.2_Reliability-and-Contracts` |
| F3.1.3 | 6 | Identity and authorization | `F3.1.3_Identity-and-Authorization` |
| F3.2.1 | 7 | Boundaries and deployment shape | `F3.2.1_Boundaries-and-Deployment-Shape` |
| F3.2.2 | 7 | Cloud landing zones and containers | `F3.2.2_Cloud-Landing-Zones-and-Containers` |
| F3.2.3 | 7 | Infrastructure as Code and resilience | `F3.2.3_Infrastructure-as-Code-and-Resilience` |

**F4 — Evaluation, Safety and Observability (weeks 8–9)**

| ID | Week | Title | Slug |
|---|---|---|---|
| F4.1.1 | 8 | Evaluation starts with intended use | `F4.1.1_Evaluation-Starts-with-Intended-Use` |
| F4.1.2 | 8 | RAG and agent evaluation | `F4.1.2_RAG-and-Agent-Evaluation` |
| F4.1.3 | 8 | Security, privacy and compliance | `F4.1.3_Security-Privacy-and-Compliance` |
| F4.2.1 | 9 | Logs, metrics and traces | `F4.2.1_Logs-Metrics-and-Traces` |
| F4.2.2 | 9 | Continuous delivery and release gates | `F4.2.2_Continuous-Delivery-and-Release-Gates` |
| F4.2.3 | 9 | Incident response | `F4.2.3_Incident-Response` |

**F5 — Consulting and Customer Delivery (weeks 10–12)**

| ID | Week | Title | Slug |
|---|---|---|---|
| F5.1.1 | 10 | Interview for workflow evidence | `F5.1.1_Interview-for-Workflow-Evidence` |
| F5.1.2 | 10 | Process mapping and opportunity framing | `F5.1.2_Process-Mapping-and-Opportunity-Framing` |
| F5.1.3 | 10 | Success criteria and scope | `F5.1.3_Success-Criteria-and-Scope` |
| F5.2.1 | 11 | Audience-specific communication | `F5.2.1_Audience-Specific-Communication` |
| F5.2.2 | 11 | Scope, objections and change control | `F5.2.2_Scope-Objections-and-Change-Control` |
| F5.2.3 | 11 | Value realization | `F5.2.3_Value-Realization` |
| F5.3.1 | 12 | Validating the integrated system | `F5.3.1_Validating-the-Integrated-System` |
| F5.3.2 | 12 | Demonstration and executive narrative | `F5.3.2_Demonstration-and-Executive-Narrative` |
| F5.3.3 | 12 | Handover and retrospective | `F5.3.3_Handover-and-Retrospective` |

---

## §3 — CANON COMPOSITION

### 3.1 Layer composition — deviation from AI Governance

AI Governance is locked at 33% Layer A / 22% Layer B / 44% Layer C
([03_Three-Layer-Canon-Composition-v1.1](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/00_Foundation/03_Three-Layer-Canon-Composition-v1.1.md)). **FDE deviates, deliberately.**

| Layer | AI Governance | FDE target band | Rationale |
|---|---|---|---|
| A — Global Reference | 33% | **45–55% (point target ~50%)** | Python, HTTP, Git, containers, integration patterns, evaluation method, consulting method are public knowledge. Claiming otherwise would fail the SMART "Accurate" criterion. |
| B — Indian-Anchored | 22% | **6–12% (point target ~9%)** | FDE is engineering, not regulation. Indian content attaches only where engineering decisions depend on it. The band floor is 6%, not 9%, because §3.3 assigns 2 lessons and §3.4 states the resulting shortfall openly rather than pretending to a number the inventory does not support. |
| C — Quintuple Proprietary | 44% | **38–48% (point target ~41%)** | Relocated, not reduced. See §3.2. |

**v1.0.1 correction.** v1.0 stated the FDE target as point percentages (~50/~9/~41) while
§3.3 assigned lessons in whole numbers that produce 50/6/44. Both rows summed to 100%, so
the disagreement was invisible to a sum check and visible only when the two tables were
compared. The bands above are the reconciled form: **§3.3 is the authoritative assignment**
(lessons are whole objects; you cannot author 9% of a lesson), and this table expresses the
tolerance around it. No decision changes — the Layer C moat floor of 35% is untouched.

**Moat floor: Layer C must not fall below 35% of authored lessons.** This is a hard gate
at authoring review. Below this floor, FDE becomes a bootcamp with a governance preface.

### 3.2 Where FDE's defensibility actually lives

The composition argument that worked for AI Governance does not transfer. At ~50% Layer A,
FDE cannot claim defensibility from proprietary knowledge share. Defensibility relocates
to three properties:

1. **Live substrate.** The student can inspect the running governed system they are
   learning on — including open defects, incident records and a failing eval gate
   (§1.4). No competitor can author this because no competitor operates the system.
2. **Layer C depth in F5.** Consulting and Customer Delivery (9 lessons, 25% of the
   programme) is entirely Quintuple-authored. No coding bootcamp teaches discovery,
   scope negotiation and value attribution. This is the least replicable strand.
3. **Credential integrity.** Capstone + viva + portfolio evidence, per §5. A certificate
   backed by a defended artefact is harder to fake and harder to copy than a curriculum.

### 3.3 Layer assignment by strand

Provisional; confirmed per chapter at authoring, and verified in aggregate at strand close.

| Strand | Layer A | Layer B | Layer C | Notes |
|---|---|---|---|---|
| F1 | 5 | 0 | 1 | F1.2.3 model selection is C-anchored (platform model catalogue and gateway) |
| F2 | 6 | 0 | 3 | RAG taught from the live Tutor pipeline; F2.2.3 and F2.3.2 are C |
| F3 | 4 | 1 | 1 | F3.1.1 carries the Indian enterprise-system anchor; F3.1.2 is C (Distributor OS contracts) |
| F4 | 3 | 1 | 2 | F4.1.2 C (live RAGAS gate); F4.2.3 C (INC-001); F4.1.3 carries DPDPA applied B |
| F5 | 0 | 0 | 9 | Entirely Quintuple-authored |
| **Total** | **18 (50%)** | **2 (6%)** | **16 (44%)** | B is the at-risk layer — see §3.4 |

### 3.4 Layer B is the at-risk layer — a named authoring obligation

FDE's Indian content is thin by nature. At 2 lessons (~6%) it falls below the ~9% target
and well below AI Governance's 22%.

**This is a risk, not an accepted outcome.** Two specific obligations at authoring:

- **F3.1.1** must carry the Indian enterprise-integration anchor: Indian sector systems,
  data-localisation constraints on integration design, and IndiaAI compute posture.
- **F4.1.3** must carry DPDPA applied to engineering: PII redaction failures, retention
  in logs and telemetry, cross-border processor terms, and consent capture as a code
  concern rather than a policy document.

If either is authored as generic Layer A content, Layer B collapses to ~3% and the
canon loses its regional claim. Flag it at strand close if this happens.

### 3.5 Tool-volatility classification — new discipline

FDE teaches tool-specific material (LangGraph, CrewAI, DSPy, MCP, RAGAS, named cloud
services). These churn faster than a cohort cycle. Every FDE chapter therefore carries:

```yaml
tool_volatility: durable | fast
durable_core: "<one sentence stating what remains true when the named tool is replaced>"
```

- durable — the concept holds for 5+ years: Python, HTTP, Git, auth, integration
  patterns, evaluation method, consulting method.
- fast — tool-specific: LangGraph, CrewAI, DSPy, MCP, RAGAS, named cloud services.

Authoring rule: a fast chapter cannot pass review without durable_core. The
lesson must be teachable if the named tool is replaced tomorrow. This converts the
Faculty Guide's "teach concepts, pin versions" instruction into an enforceable gate.

---

## §4 — ASSESSMENT SPINE

### 4.1 Adoption of ADR-P-005

FDE adopts [[Academy-Platform-ADR-P005-Assessment-Integrity-Model-v1.0]] in full.

The 10 / 25 / 15 / 10 / 40 weighted-average model from the v1.0 course pack is
retired. It has no counterpart in the Assessment Engine, which computes a mastery
percentage from MCQ items and issues certificates only on viva_records.result = pass.
Two assessment models cannot both govern one programme.

The five weighted components do not disappear. They are re-cast as required contents
of the capstone evidence pack (§5.2). Nothing is lost; the weighting is.

### 4.2 Two gates

| Gate | Instrument | Governs | Platform mechanism |
|---|---|---|---|
| Mastery | MCQ, 95% per unit | Module progression | progress.mastery_state_cached, unlimited retries |
| Certification | Capstone submission + recorded viva | The FDE credential | capstone_submissions + viva_records |

A student who passes the mastery gate has not earned the credential. A student who earns
the credential has necessarily passed every mastery gate.

### 4.3 Formative path

MCQ — auto-graded server-side. Target bank: 216 items, 18 per unit.
SA — not auto-graded; canonical_answer revealed post-submit for self-assessment.
Target bank: 72 items, 6 per unit. The 36 knowledge checks in the v1.0 course pack
are the seed, expanded to 6 per unit.
Reflection — the weekly reflection prompt is retained as a portfolio artefact. It
is evidence, not a graded item.

The MCQ volume is not padding. A 95% gate over a 3-item weekly quiz is passable by
elimination and measures nothing. Eighteen items per unit gives the gate meaning and
supports the best-attempt-per-item retry model.

### 4.4 Summative path — pass rule

The assessor applies this rule to the capstone rubric:

- Overall ≥ 70% of the rubric total, and
- ≥ 2 (Developing) on every rubric dimension, and
- No unresolved critical safety failure.

The third condition is absolute and overrides the score. A 100% score with an unresolved
critical safety failure is a fail.

The engine records total_score for audit; the assessor's determination governs, per
the Assessment Engine §5. The numeric rule above is a rubric definition, not a course
grade. This distinction is what makes the coursebook's stated pass standard compatible
with ADR-P-005 rather than in conflict with it.

### 4.5 AI-use disclosure

Mandatory on every capstone submission, including when no AI was used — the
disclosure is itself the governance artefact, per ADR-P-005. It is required at the API
level (ai_use_disclosure), not merely requested in a document.

---

## §5 — CAPSTONE

### 5.1 Design principle

One capstone, not five module projects. The programme's outcome claim is that a student
can take an ambiguous business problem through to a deployed, evaluated, governed system
and defend it. That cannot be demonstrated in fragments.

The FDE capstone is the AI Governance capstone's counterpart: Semester 1 defends a
governance plan; Semester 2 defends a working system. Together they constitute the
programme's evidence of competence.

### 5.2 The five evidence components

Mapped 1:1 onto the rubric's five dimensions, so that evidence, rubric and grade are the
same five things.

| # | Rubric dimension | Capstone evidence component | Retired weight absorbed |
|---|---|---|---|
| 1 | Problem fit | Discovery brief and process map; users, evidence, alternatives, scope, non-goals, baseline | Discovery/delivery 10% |
| 2 | Engineering | Repository: architecture and data-flow diagrams, API contract, model choice note, tests, README, pinned dependencies, no committed secrets | Engineering portfolio 25% |
| 3 | Evaluation | Versioned evaluation set and results, failure analysis, limitations statement | Evaluation/safety dossier 15% |
| 4 | Safety/operations | Safety dossier (access control, data minimisation, injection tests, approvals, residual risk) + operations handover (logs, metrics, traces, limits, rollback, incident path) | Evaluation/safety dossier 15% |
| 5 | Value/communication | Value plan with baseline, target, measurement period, costs, attribution caveats; 5–8 minute demonstration; one-page executive summary | Discovery/delivery 10% |

### 5.3 Rubric

Five dimensions, scored 0–4, converted to a percentage (score ÷ 20 × 100). The dimension
anchors published in the v1.0 Assessment Bank are retained as written and become the
rubrics.criteria JSON for the FDE programme.

### 5.4 Capstone scenarios

Four scenarios are approved, each with fictional data and mocked systems: internal
operating-procedure assistant, support-ticket triage copilot, manufacturing maintenance
knowledge helper, university student-services navigator. An instructor-approved equivalent
is permitted.

Scenario selection is a student-facing artefact and is tutor-scoped. The rubric and the
dimension anchors are not — see §7.

### 5.5 Safe-learning boundary

Absolute, and stated in the coursebook: never connect a course agent to a real customer,
student, patient or employee system; never paste real personal, confidential or regulated
information into an unapproved model or tool; all external actions in labs must be mocked,
reversible or explicitly approved.

This boundary is a platform safety constraint, not merely pedagogy. It is the reason
the sandbox decision in §8 is what it is.

---

## §6 — DELIVERY AND THE HUMAN LAYER

### 6.1 What the platform does

The following are automated and require no faculty involvement:

lesson rendering · knowledge checks and SA reveal · MCQ mastery gating · progress
tracking · tutor Q&A with citation and abstention · rubric publication · capstone
submission (versioned, with AI disclosure) · certificate issuance on viva pass · audit
logging

### 6.2 What is irreducibly human

Four functions cannot be automated and are not attempted:

| Function | Why irreducible | Authority |
|---|---|---|
| Recorded viva | ADR-P-005 requires it; it is the AI-resistant integrity mechanism | Assessor |
| Capstone assessment | Judgement against a rubric on a novel artefact | Assessor |
| Escalation queue | Abstained/low-confidence tutor queries must reach a person (platform D5) | Mentor |
| Lab and security incidents | Containment, credential rotation, disclosure | Platform Steward |

### 6.3 What is eliminated

The v1.0 Faculty Operations Guide describes a classroom operating model. The following
are not carried into FDE because they recreate the trainer-scaling bottleneck the
platform exists to remove:

- Week-by-week release and facilitation cadence
- Architecture clinics and demo rehearsal clinics — replaced by async tutor access and
  structured peer review
- Four discrete staff roles — consolidated to two (§6.4)
- Per-cohort dual marking at full scale — retained only as sample moderation on capstones

### 6.4 Two roles, not four

| Role | Owns | Replaces |
|---|---|---|
| Programme Assessor | Viva conduct and record; capstone assessment against rubric; sample moderation | Academic owner, technical faculty (assessment half) |
| Platform Steward | Sandbox and environment, starter repositories, version pins, quota and cost ceilings, incident route, accessibility conformance | Technical faculty (operations half), governance contact, LMS support |

The institution's academic owner retains outcome approval, credit alignment and grading
policy as an institutional function. That is a college responsibility, not a Quintuple
staffing cost.

### 6.5 Planning ratio

1 Programme Assessor : 100 learners in steady state, tightening to 1 : 50 during
viva windows.

Derivation: 200 learners × ~30 minutes per viva (20 min conduct + 10 min record) = ~100
assessor-hours. Two assessors at 20 h/week cover that in five weeks. Below 1:100 the viva
becomes a rubber stamp, which destroys the credential's only AI-resistant property. Above
1:50 the cost stops being viable. 1:100 is the planning default; the viva window is the
constraint that sets it.

---

## §7 — CORPUS BOUNDARY AND agent_scope

### 7.1 The rule

FDE adheres to [[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]] without
amendment. C3 admission is agent_scope: tutor; absent or any other value is excluded at
index-build. Filter on agent_scope, never on type.

### 7.2 FDE document classification

| Document class | agent_scope | Reason |
|---|---|---|
| 36 canon lesson chapters | tutor | Student-facing teaching content |
| Capstone scenario descriptions | tutor | Student-facing |
| MCQ items and correct_option | internal-exclude | Answer key |
| SA items and canonical_answer | internal-exclude | Answer key |
| Capstone rubric and dimension anchors | internal-exclude | Scoring apparatus |
| Faculty exception protocol | internal-exclude | Trainer apparatus |
| This Blueprint and all FDE governance docs | internal-exclude | Build governance |

The three v1.0 PDFs must be decomposed on ingestion, not filed whole. A single
agent_scope: tutor file containing both lesson text and quiz questions would place the
question bank in the Tutor's index permanently — reachable by any semantically similar
query, with no query-time guard able to compensate. This is the single highest-risk
error available in this programme's authoring.

### 7.3 Two new Tutor risk classes introduced by FDE

FDE introduces risks that AI Governance did not have. Both require a stance before
Chapter authoring begins:

- Offensive-security queries. FDE teaches prompt injection, guardrail bypass and
  sandbox escape. Students will ask the Tutor for working attack recipes. The Tutor
  teaches defensive framing only and abstains on operational exploit detail. This
  needs an explicit refusal class in the Tutor contract, not just reliance on the
  abstention threshold.
- Code as input. Students will paste code into the Tutor. The Tutor reads and
  reasons about code; it never executes it. This must be stated in the Tutor contract
  and tested.

Both are recorded here as open items (§11) because neither is covered by the existing
Tutor architecture, which was designed for a governance curriculum.

---

## §8 — SANDBOX AND RUNTIME POSTURE

### 8.1 What FDE requires at launch

The v1.0 course pack is already authored for a client-side-only reality. This is
confirmed in its own hedges:

- F1.2.1: "Build a Docker image or run the service in the institution's approved
  equivalent"
- F3.2.1: "Review a sample deployment manifest or IaC plan"
- F3.1.1: "Use a mock CRM API"

No FDE lesson requires server-side code execution as authored.

### 8.2 Runtime posture — locked

| Strand | Posture at launch | Mechanism |
|---|---|---|
| F1 | Hands-on | Client-side Python (Pyodide); TypeScript in-browser; Git via a local repository |
| F2 | Partly hands-on | Prompt work, simple retrieval over a small corpus, toy agent loops — client-side |
| F3 | Demonstration and design | Mock APIs and fixture-based integration; architecture review of real manifests |
| F4 | Partly hands-on | Evaluation scoring exercises; trace and log interpretation from supplied artefacts |
| F5 | Fully hands-on | No runtime required; role-play and artefact work |

Server-side code execution (Judge0 or equivalent) is explicitly out of scope. It adds
hosting cost, isolation risk and abuse handling for a benefit the authored curriculum does
not require. This is a deliberate decision, not a deferral.

### 8.3 The consequence, stated honestly

Modules 3 and 4 are demonstration-grade, not deployment-grade. A student will not
provision a Kubernetes cluster or deploy to a cloud landing zone. They will read, review,
critique and design.

This is acceptable because the credential does not claim deployment proficiency. It
claims the ability to scope, build, evaluate, secure and communicate an AI solution —
and every one of those is demonstrated in the capstone. The viva is where the assessor
probes whether the student understands what they reviewed.

Any future claim that the FDE credential certifies deployment capability requires a real
sandbox and a rebuild of this section.

---

## §9 — AUTHORING STANDARDS

### 9.1 Inheritance

FDE chapters inherit [Chapter-Authoring-Standard-v1.2](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Chapter-Authoring-Standard-v1.2.md) in full: frontmatter key set,
related: block-list format, heading skeleton, chunk-boundary rules, citation
convention, tutor anti-conflation rule.

### 9.2 FDE addendum keys

CAS v1.2 is amended for FDE by addendum, not forked. Additional required keys:

```yaml
programme: fde
strand: F1 | F2 | F3 | F4 | F5
strand_title: "<human-readable>"
unit_id: "U1".."U12"
week: 1..12
level: "5" | "6" | "7"        # conceptual difficulty band, not academic level
tool_volatility: durable | fast
durable_core: "<required when tool_volatility: fast>"
sandbox_required: false | "pyodide" | "browser-ts" | "none-role-play"
segments: [ ... ]              # mandatory, per Lesson-Module-Architecture §7.1
doc_kind: fde-chapter for lessons, doc_kind: fde-apparatus for assessment artefacts.
```

### 9.3 Segment budgets

Every lesson is 200 minutes. The renderer requires segments[] summing to
total_minutes. A validated shape:

```yaml
segments:
  - {type: hook,     title: "...", minutes: 15}
  - {type: content,  title: "...", minutes: 45}
  - {type: content,  title: "...", minutes: 40}
  - {type: activity, title: "...", minutes: 60}
  - {type: content,  title: "...", minutes: 25}
  - {type: closer,   title: "...", minutes: 15}
```

Total 200. Activity is the largest segment in FDE — deliberately. This is a build
programme, not a lecture programme.

### 9.4 Authoring sequence

One strand per packet cycle. Within a strand: unit overview → 3 lessons → mastery items
→ strand close verification.

**v1.0.1 clarification — what a "unit overview" is.** v1.0 named the unit overview as the
first step of the cycle without defining a `doc_kind`, a folder, or an `agent_scope` for it
(recorded as O-F1-01 in [[F1-Strand-Register-v1.0]]). It is hereby ruled a **platform
artefact, not a vault document**:

- The Blueprint already models a unit as a platform `module` — "One week. The mastery-gate
  container. Holds 3 lessons and one mastery check" (§2). The overview is a rendering of
  module metadata over its three child lessons.
- It therefore requires no `doc_kind`, no folder under `01_Canon/`, and no new
  `agent_scope` rule. Nothing is added to the CAS §4 vocabulary and no precedent is set
  that F2–F5 would inherit.
- Authoring obligation: each unit's three chapters must carry sufficient overlapping
  `lms_metadata` (unit_id, week, prerequisites, SMART outcomes) for the module page to be
  generated without a separate prose document.

The alternative — a `doc_kind: fde-unit-overview` in `01_Canon/` — was rejected as it
would require the §10 gate to become doc_kind-aware (an overview has no 200-minute segment
budget) and would place a non-chapter document in a chapter-gated folder.

No strand is authored before this Blueprint is ratified. No lesson is authored before
its strand's layer and volatility assignments are confirmed.

---

## §10 — WHAT THIS DOCUMENT LOCKS

Requires Founder approval to change:

- FDE is Semester 2 of one programme, with AI Governance as a structural prerequisite.
- Five strands, twelve units, thirty-six lessons, 200 minutes each, 120 hours total.
- chapter_id convention F{strand}.{unit}.{lesson}.
- Layer composition ~50/9/41 with a hard moat floor of Layer C ≥ 35%.
- Tool-volatility classification with mandatory durable_core on fast chapters.
- ADR-P-005 assessment: mastery gate + capstone + viva. The weighted average is retired.
- Pass rule: ≥70%, ≥2 on every dimension, no unresolved critical safety failure.
- Five capstone evidence components mapped 1:1 to five rubric dimensions.
- Two staff roles; 1:100 planning ratio; clinics and weekly facilitation cadences retired.
- Client-side-only runtime. Server-side execution out of scope.
- Decomposition of the three v1.0 PDFs by agent_scope on ingestion.
- Annexure A is a projection of this document, never a source.

---

## §11 — OPEN ITEMS

| # | Item | Blocks | Owner |
|---|---|---|---|
| O1 | enrollments.program enum has no fde value. Recommendation: accept fde into the enum as a Phase-1 stopgap; queue a two-dimension programme × tier model as an ADR for Phase 2. | FDE enrolment | ctopod |
| O2 | Tutor refusal class for offensive-security queries (§7.3). | Chapter authoring in F2/F4 | ctopod + masterpod |
| O3 | Tutor contract statement that pasted code is read, never executed (§7.3). | Chapter authoring | ctopod |
| O4 | sections[] timing for FDE lessons derived from this Blueprint's 200-minute shape. | Lesson rendering | ctopod |
| O5 | Annexure A v1.1 regeneration from this Blueprint. | Sales pack | masterpod |
| O6 | type: canon-chapter is absent from the VMA type enum the index generator validates against. All 29 existing Academy chapters already flag non-canonical-type; FDE adds 36 more. Not blocking; recorded because it compounds. | — | Deferred (Founder scoping) |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft. Establishes FDE as Semester 2 of one programme; five strands / twelve units / thirty-six lessons at 200 minutes each; F{strand}.{unit}.{lesson} chapter IDs; layer composition ~50/9/41 with a 35% Layer C moat floor and a named Layer B authoring obligation; tool-volatility classification with mandatory durable_core; adoption of ADR-P-005 with the weighted-average model retired and its five components re-cast as capstone evidence; two-gate assessment with the 70%/≥2/no-critical-failure pass rule; two staff roles at 1:100; client-side-only runtime with server-side execution out of scope; corpus-boundary decomposition of the three v1.0 PDFs; two new Tutor risk classes recorded as open items. | masterpod (Strategy & Capital) — for Founder ratification |
| v1.0.1 | 2026-10-29 | Patch, no decision change. §3.1 layer targets restated as bands (A 45–55 / B 6–12 / C 38–48) and reconciled with §3.3's whole-lesson assignment (50/6/44); §3.3 confirmed authoritative. §9.4 clarifies that the unit overview is a platform artefact rendered from module metadata, not a vault document — resolving O-F1-01 without extending the CAS `doc_kind` vocabulary. | masterpod (Strategy & Capital) — for Founder ratification |
