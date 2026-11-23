---
chapter_id: "2.4.4"
title: "Quintuple Protocol Stack"
tier: "T1"
doc_kind: "canon"
agent_scope: "tutor"
version: "v0.1"
status: "draft"
curriculum_layer: "Layer-C"
pillar: "AI Governance Architecture"
trademark: "Quintuple Protocol Stack™"
owner: "Founder"
classification: "internal"
last_updated: 2026-05-31
vault_path: "03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/04_Canon-Layer-C/Priority-1-Frameworks/G3_Quintuple-Protocol-Stack-Canon.md"

lms_metadata:
  chapter_id: "2.4.4"
  vertical_id: "V2"
  subject_id: "S2.4"
  tier_1_session_count: 1
  tier_2_session_count: 3
  tier_3_extension: true
  prerequisites:
    - "2.4.3"
  estimated_hours: 9
  capstone_checkpoint: "V2.Governance-Architecture-Specification"
  assessment_artefact_count: 4

multi_modal_extensibility:
  video_script_ready: true
  scenario_compatible: true
  live_anchor_required: true
  capstone_artefact_compatible: true

tags:
  - canon
  - layer-C
  - vertical-2
  - subject-S2.4
  - priority-1-framework
  - protocol-stack
  - quintuple-proprietary
  - academy

related:
  - "[[2.4.1-Quintuple-AI-Governance-Framework]]"
  - "[[2.4.3-G2-Quintuple-Governance-Cycle]]"
  - "[[2.4.5-G1-Quintuple-Persona-Mesh-Architecture]]"
  - "[[2.4.2-8-Layer-Architecture]]"
  - "[[2.1.2-LCM-Architecture]]"
  - "[[01_Academy-Blueprint]]"
  - "[[02_Hybrid-IP-Doctrine]]"
---

# Quintuple Protocol Stack™

> **Five Protocol Classes Governing Agent Behaviour in Governance-First AI**
>
> **Chapter 2.4.4** · Vertical 2 (AI Governance Architecture) · Subject 2.4 (Governance Operations) · Layer C (Quintuple Proprietary)
>
> **Authored by:** Quintuple Technology Private Limited
> **Canonical Status:** v0.1 draft · 2026-05-31 (canon split from G3_Quintuple-Protocol-Stack.md v1.0)

---

## 1. STRATEGIC FRAMING — WHY THIS FRAMEWORK EXISTS

### The problem this framework solves

A Governance-First AI system with multiple agents — like MindFleet, running 735 agents across 13 personas — needs more than the [[G2_Quintuple-Governance-Cycle]] to operate safely. The Governance Cycle defines **what rhythm** every action follows. The Protocol Stack defines **what rules** govern how agents behave during that rhythm.

Without a protocol stack, multi-agent AI systems exhibit four failure modes:

1. **Resource runaway** — an agent consumes unlimited compute or budget because no protocol caps it
2. **Tool misuse** — an agent invokes a tool with unintended consequences because no protocol wraps the call
3. **Agent confusion** — an agent does not know which other agents exist or what they can do because no protocol registers capability
4. **Communication chaos** — agents talk past each other or lose context across handoffs because no protocol structures their exchange

Each of these failure modes has occurred in production AI deployments globally — from prompt-injection attacks in customer-facing chatbots to runaway cost incidents in autonomous-agent prototypes. The Quintuple Protocol Stack™ exists to make these failure modes architecturally impossible, not just operationally rare.

### Why no existing framework solves it

Reviewing the available protocol frameworks in 2026:

| Framework | Origin | Coverage gap |
|---|---|---|
| **MCP (Model Context Protocol)** | Anthropic 2024+ | Single protocol, not a stack; covers context passing only |
| **OpenAI Function Calling specification** | OpenAI 2023+ | Tool invocation interface; no resource governance, no agent registry |
| **LangChain agent protocols** | Open source community | Tool patterns, not governed protocols; no canonical stack |
| **AutoGen multi-agent framework** | Microsoft Research | Agent orchestration patterns; no canonical protocol class structure |
| **CrewAI / OpenAI Swarms** | Recent multi-agent frameworks | Agent coordination; no resource or audit protocol layer |

Each addresses one or two concerns. None provides a **complete protocol stack** covering all governance dimensions an enterprise multi-agent system needs. The Quintuple Protocol Stack™ is built to fill this gap — drawn from MindFleet's operational reality where every agent action requires resource governance, tool safety, identity verification, and communication structure simultaneously.

### What makes this Layer C canonical

This framework is not adapted from any published model. It was constructed during MindFleet architecture development to operationalise the [[G2_Quintuple-Governance-Cycle]] across multi-agent execution. Six protocols emerged operationally; they are categorised into five classes per [[Canon-Decisions-Log]] Canonical Brand Alignment Rule QB-2 (Categorisation Over Compression).

It is a Layer C framework under [[02_Hybrid-IP-Doctrine]] — Quintuple-authored, trademark-protected, structurally open for adoption.

---

## 2. CONCEPTUAL CORE — THE QUINTUPLE PROTOCOL STACK™

### Definition

**The Quintuple Protocol Stack™ is the five-class protocol architecture governing agent behaviour in Governance-First AI systems.** The five classes are: **Resource Governance / Tool Governance / Agent Identity / Agent Communication / Reserved.** The four populated classes contain six operational protocols (AGORA, TAP, FCP, ACP, A2A, MCP). The fifth class is explicitly Reserved for canonical evolution.

### The five protocol classes

```mermaid
graph BT
    Stack[Quintuple Protocol Stack TM] --> C1[Class 1: Resource Governance<br/>AGORA]
    Stack --> C2[Class 2: Tool Governance<br/>TAP plus FCP]
    Stack --> C3[Class 3: Agent Identity<br/>ACP]
    Stack --> C4[Class 4: Agent Communication<br/>A2A plus MCP]
    Stack --> C5[Class 5: Reserved<br/>Future: Persona / Audit / Memory protocols]

    style Stack fill:#FFD700,stroke:#000,stroke-width:3px
    style C1 fill:#E0E0FF,stroke:#000,stroke-width:2px
    style C2 fill:#90EE90,stroke:#000,stroke-width:2px
    style C3 fill:#87CEEB,stroke:#000,stroke-width:2px
    style C4 fill:#FFB6C1,stroke:#000,stroke-width:2px
    style C5 fill:#D3D3D3,stroke:#000,stroke-width:2px,stroke-dasharray: 5 5
```

> **The Reserved class is intentional.** Class 5 is explicitly empty, not artificially populated. It signals that the canon is living — that protocol evolution is expected and prepared for. Per QB-5: *"Reserved slots signal canonical evolution."*

### How the classes interact within the Governance Cycle

Every action flowing through the [[G2_Quintuple-Governance-Cycle]] activates protocols from multiple classes:

| Governance Cycle Stage | Protocols active |
|---|---|
| **Draft** | ACP (verify drafting agent's capability) + MCP (load context for reasoning) |
| **Approve** | AGORA (check budget threshold) + ACP (verify approving authority) |
| **Execute & Monitor** | TAP (safe tool invocation) + FCP (function call audit) + A2A (cross-agent handoff if needed) |
| **Audit** | FCP (audit trail from execution) + MCP (context for retrospective review) |
| **Learn** | MCP (context compounding) + ACP (capability profile updates) |

The Protocol Stack is the **operational substrate** that makes the Governance Cycle executable across multi-agent systems. Without these protocols, the Governance Cycle would be a process diagram with no enforcement mechanism.

---

### CLASS 1 — RESOURCE GOVERNANCE

**What this class governs:** Cost, budget, computational resource consumption — every dimension of "what an action costs the system."

**Why it is Class 1 (foundational):** Resource governance is the foundation under all other governance. An agent without budget caps can execute infinite actions; an agent without compute caps can consume infinite cognitive cycles. Resource is the first axis of governance because it is the most catastrophic when missing.

**Constituent protocol:** AGORA.

#### AGORA — Governance and Budget Protocol

**Full name:** AGORA — Adaptive Governance Over Resource Allocation

**Function:** Sets and enforces hard caps on agent credit consumption, cost limits, usage metering, and kill-switch conditions. Operates as the system's resource governance layer.

**Operational components:**

| Component | What it does |
|---|---|
| **Credit cap** | Maximum aggregate cost an agent can consume per defined window (per action, per session, per day, per month) |
| **Usage meter** | Real-time tracking of agent consumption against caps |
| **Threshold escalation** | When usage approaches cap, escalation triggers to authority (per [[G2_Quintuple-Governance-Cycle]] Stage 2) |
| **Kill switch** | Hard stop mechanism when cap is exceeded or anomalous consumption pattern detected |
| **Audit trail** | Every resource decision logged to [[8-Layer-Architecture]] Layer 8 Governance Layer |

**Example AGORA in operation:**
Thaarai (AI COO persona) operates with monthly credit cap configured per MindFleet tenant. When monthly cost reaches 80% threshold, AGORA escalates to human operator for budget review. When cost reaches 100%, AGORA triggers kill switch — Thaarai's autonomous actions pause; only human-approved actions execute.

**Why AGORA matters strategically:** Without AGORA, multi-agent systems exhibit cost runaway — the most common failure mode in autonomous-agent prototypes. Every commercial-grade multi-agent system requires this protocol class; the question is whether it is built deliberately (Quintuple's approach) or bolted on after first cost incident.

---

### CLASS 2 — TOOL GOVERNANCE

**What this class governs:** Safe invocation of tools and functions — every dimension of "what an action does when it calls external capability."

**Why it is Class 2 (immediate after resource):** Tool invocation is where intentions become actions. Resource caps prevent runaway consumption; tool governance prevents runaway behaviour.

**Constituent protocols:** TAP + FCP (two protocols, one class — they jointly govern tool invocation).

#### TAP — Tool Abstraction Protocol

**Function:** Wraps every tool invocation with safety guarantees — idempotency, budget governance for the specific call, parameter validation, runtime constraint enforcement.

**Operational components:**

| Component | What it does |
|---|---|
| **Parameter validation** | Every tool call's parameters validated against tool's declared schema before invocation |
| **Idempotency wrapper** | Repeated identical calls produce identical results (no duplicate side effects) |
| **Budget governance per call** | Cost of this specific call checked against AGORA caps before execution |
| **Runtime constraint enforcement** | Approval conditions from [[G2_Quintuple-Governance-Cycle]] Stage 2 enforced during tool execution |
| **Error handling envelope** | Tool failures captured, retried (where idempotent), or escalated structurally |

#### FCP — Function Call Protocol

**Function:** Structured function invocation with audit logging. Every function call produces an immutable record of what was called, by whom, with what arguments, with what result.

**Operational components:**

| Component | What it does |
|---|---|
| **Call signature** | Function name + version + parameters + invoking agent + timestamp captured at invocation |
| **Result signature** | Return value + side effects + execution duration + memory footprint captured at completion |
| **Audit storage** | Immutable record stored to [[8-Layer-Architecture]] Layer 8 audit trail |
| **Replayability** | Every function call can be replayed deterministically from the audit record (within external state constraints) |
| **Forensic chain** | Function calls within an action trace are linked, enabling post-hoc forensic analysis |

#### Why TAP + FCP are one class

TAP is **pre-execution and runtime** — wrapping the call with safety. FCP is **execution and post-execution** — logging the call for audit. Together they govern the full tool invocation lifecycle. Neither alone is sufficient; together they constitute Tool Governance.

Per Canon Decision Log Rule QB-2 (Categorisation Over Compression): TAP and FCP are not merged into a single protocol — they govern operationally distinct phases of tool invocation. They are categorised into one class because they jointly fulfill the Tool Governance function.

**Example TAP + FCP in operation:**
Thaarai drafts an action to query inventory state. TAP wraps the database query call — validates parameters, checks AGORA budget, applies idempotency guarantee. FCP logs the call signature. Query executes. TAP captures the result envelope. FCP logs the result signature. If a downstream agent later asks "did Thaarai query inventory at 06:14 IST?", the FCP audit trail answers definitively.

---

### CLASS 3 — AGENT IDENTITY

**What this class governs:** Agent capability declaration, registry, and role-based access — every dimension of "what an agent IS and what it is permitted to do."

**Why it is Class 3 (after resource and tool):** Identity governance comes after operational governance because identity questions arise when multiple agents interact. A single-agent system needs Resource and Tool governance immediately; identity governance becomes critical when "which agent did this?" is a meaningful question.

**Constituent protocol:** ACP.

#### ACP — Agent Capability Protocol

**Function:** Agent registry, capability declaration, and role-based access control. Every agent in the system has an ACP profile that declares what it is, what it can do, and what authority it carries.

**Operational components:**

| Component | What it does |
|---|---|
| **Agent registry** | Authoritative list of all agents in the system with status (designed / in development / live / deprecated) |
| **Capability declaration** | Each agent declares: what tools it can invoke, what data it can access, what other agents it can communicate with, what governance authority it carries |
| **Role-based access** | Capabilities are gated by agent role — Thaarai (COO persona) can invoke dispatch tools; chropod (CHRO persona) cannot |
| **Capability inheritance** | Specialist agents inherit capabilities from lead agents which inherit from personas |
| **Capability evolution** | When an agent's capabilities change (new tool granted, capability revoked), ACP records the change with timestamp and authority |

**Example ACP in operation:**
A new specialist agent is being added to Thaarai's persona — a dispatch-route-optimisation specialist. ACP registers the agent, declares its capabilities (read inventory state, propose route changes, invoke route optimisation library), gates its access (cannot directly modify production routes — must Draft proposals for Thaarai's approval per [[G2_Quintuple-Governance-Cycle]]), and tracks its capability evolution as the specialist matures.

**Why ACP is foundational for multi-agent governance:** Without ACP, multi-agent systems cannot answer the question "which agent did this and was it permitted to?" — which is the core question of governance accountability. ACP makes accountability structurally answerable.

---

### CLASS 4 — AGENT COMMUNICATION

**What this class governs:** Inter-agent messaging, context handoff, and cross-session memory — every dimension of "what passes between agents."

**Why it is Class 4 (after identity):** Communication governance assumes identity is established (Class 3). Once agents have ACP profiles, the question becomes "how do they exchange information safely and with context preservation?"

**Constituent protocols:** A2A + MCP (two protocols, one class — they jointly govern inter-agent information transfer).

#### A2A — Agent-to-Agent Protocol

**Function:** Inter-agent messaging, handoff coordination, conflict resolution. Governs the **routing** of communication between agents.

**Operational components:**

| Component | What it does |
|---|---|
| **Message routing** | Identifies sender, recipient, message type, priority, expected response |
| **Handoff coordination** | When one agent passes a Draft to another agent for approval (per [[G2_Quintuple-Governance-Cycle]] Stage 2), A2A coordinates the handoff |
| **Conflict resolution** | When two agents propose conflicting actions, A2A invokes conflict resolution protocol (escalation to next-tier authority per ACP) |
| **Acknowledgement** | Every message produces acknowledgement; unacknowledged messages trigger retry or escalation |
| **Priority queuing** | High-priority messages (e.g., kill-switch escalations from AGORA) bypass normal queue |

#### MCP — Model Context Protocol

**Function:** Context passing between agents and across sessions. Governs the **payload** of communication — what context travels with a message.

**Operational components:**

| Component | What it does |
|---|---|
| **Context packaging** | When agent A communicates with agent B, MCP packages the context agent B needs to act (history, current state, prior decisions) |
| **Context compression** | Long context histories are compressed to essential signal without losing decision-critical information |
| **Cross-session persistence** | Context that must survive across sessions (e.g., persona memory, learned patterns) is persisted via MCP |
| **Privacy partitioning** | Context that is private to one agent is filtered out when communicating with agents that lack ACP authority to see it |
| **Versioning** | Context format is versioned; agents declare compatible context versions to prevent format mismatches |

#### Why A2A + MCP are one class

A2A is **routing** — who is talking to whom. MCP is **payload** — what is being said. Together they constitute inter-agent communication. Like Class 2 (TAP + FCP), these are categorised together because they jointly fulfill the Agent Communication function while operating on distinct concerns.

**Example A2A + MCP in operation:**
At 14:30 cmopod (CMO persona) drafts a marketing campaign budget allocation that exceeds cmopod's authority. Per ACP, this requires cfopod approval. A2A routes the handoff message from cmopod to cfopod (recipient, message type "approval request", priority "standard"). MCP packages the context cfopod needs to evaluate: the Draft details, cmopod's marketing performance history, current cash position, prior similar Drafts and their outcomes. cfopod receives a routed message with full payload context — can make the approval decision without any back-and-forth context retrieval.

**Note on MCP and Anthropic's public Model Context Protocol:** Anthropic published Model Context Protocol (MCP) in 2024 as an open standard. The Quintuple Protocol Stack™ MCP class member is conceptually aligned with Anthropic's MCP and may adopt the public MCP specification with Quintuple-specific extensions for governance-first context handling. This is an example of Layer A (Global Reference) integration with Layer C (Quintuple Proprietary) per [[02_Hybrid-IP-Doctrine]]. Where Anthropic's MCP governs context passing for single-vendor agent systems, Quintuple's MCP governs context passing within a multi-protocol governance stack.

---

### CLASS 5 — RESERVED

**What this class is:** Explicitly empty. Reserved for canonical evolution.

**Why it is explicitly Reserved (not artificially populated):** Per Canonical Brand Alignment Rule QB-5 in [[Canon-Decisions-Log]] — *"Reserved slots signal canonical evolution."*

Three protocol candidates are under early consideration for Class 5 promotion as MindFleet matures. None is yet authored at canonical depth:

| Candidate | What it would govern | Maturity status |
|---|---|---|
| **Persona Protocol** | Persona-level governance (cross-cutting all stages of [[G2_Quintuple-Governance-Cycle]] for a given persona) | Designed; not yet promoted |
| **Audit Protocol** | Cross-action audit chains, regulatory reporting interfaces, forensic analysis | Emerging from production needs |
| **Memory Protocol** | Long-term memory consolidation, episodic vs semantic memory distinction, memory forgetting policies | Research-stage at Quintuple |

**Why this is architecturally honest:** Forcing one of these into Class 5 today would be brand-driven distortion — none is mature enough to be a canonical protocol. Leaving Class 5 explicitly Reserved signals that:
- The canon is living
- Protocol evolution is expected and welcomed
- Brand-numeric alignment (5 classes) is preserved as the framework matures
- Future protocols will be promoted to Class 5 when they meet canonical bar

**When Class 5 will be populated:** When one of the candidate protocols (or a new emerging protocol) is operationally proven inside MindFleet, formally specified, and added to canon via Canon-Decisions-Log version increment.

---

## 3. THE STACK AS LAYERED DEPTH

The Protocol Stack offers **layered cognitive depth** for students across tiers:

```mermaid
graph BT
    Tier1[Tier 1 Student Comprehension] --> Class[5 Protocol Classes<br/>Resource Tool Identity Communication Reserved]
    Tier2[Tier 2 Student Comprehension] --> Protocols[6 Operational Protocols<br/>AGORA TAP FCP ACP A2A MCP]
    Tier3[Tier 3 Builder Cohort] --> Implementation[Working code implementations<br/>RACI between protocols and Governance Cycle stages]

    Class --> Brand[Brand-anchored memorable architecture]
    Protocols --> Engineering[Engineering implementation depth]
    Implementation --> Mastery[Canonical mastery]

    style Tier1 fill:#E0E0FF,stroke:#000,stroke-width:2px
    style Tier2 fill:#90EE90,stroke:#000,stroke-width:2px
    style Tier3 fill:#87CEEB,stroke:#000,stroke-width:2px
    style Class fill:#FFE4B5,stroke:#000,stroke-width:2px
    style Protocols fill:#FFE4B5,stroke:#000,stroke-width:2px
    style Implementation fill:#FFE4B5,stroke:#000,stroke-width:2px
    style Brand fill:#FFD700,stroke:#000,stroke-width:2px
    style Engineering fill:#FFD700,stroke:#000,stroke-width:2px
    style Mastery fill:#FFD700,stroke:#000,stroke-width:2px
```

**Tier 1 students** internalise the 5 protocol classes — brand-anchored, memorable, architecturally sufficient for AI literacy.

**Tier 2 students** learn the 6 operational protocols within their classes — engineering implementation depth.

**Tier 3 Builder Cohort participants** implement working protocol code, learn RACI patterns between protocols and Governance Cycle stages, and contribute to canonical evolution candidates for Class 5.

This is **canonical layered depth** — the same framework teaches differently at different tiers without sacrificing canonical authority.

---

## 4. SMART LEARNING OUTCOMES

Per [[04_SMART-Gatekeeping-Methodology]], every chapter's learning outcomes must satisfy SMART criteria.

### Tier 1 Learning Outcomes (foundational, 1 session)

Upon completion of this chapter, a Tier 1 student will be able to:

| # | Learning outcome | Assessment |
|---|---|---|
| LO-T1-1 | **Name** the five Protocol Classes of the Quintuple Protocol Stack™ in correct order (Resource Governance / Tool Governance / Agent Identity / Agent Communication / Reserved) | MCQ — direct recall |
| LO-T1-2 | **Explain** why Class 5 is explicitly Reserved rather than artificially populated | Short-answer — conceptual explanation |
| LO-T1-3 | **Describe** the four multi-agent failure modes the Protocol Stack prevents | Short-answer — comparative analysis |

---

## 5. INTEGRATION WITH OTHER CANON CHAPTERS

```mermaid
graph BT
    QPS[Quintuple Protocol Stack TM] --> QGC[G2 Quintuple Governance Cycle TM<br/>Stack operationalises Cycle stages]
    QPS --> PersonaMesh[G1 Persona Mesh Architecture TM<br/>ACP declares Persona capabilities]
    QPS --> Layer8[8-Layer Architecture<br/>Layer 8 hosts protocol enforcement]
    QPS --> LCM[LCM Architecture<br/>Protocols govern Brain Eyes Hands integration]
    QPS --> RiskTable[AI Risk Periodic Table<br/>Protocol breach maps to risk categories]
    QPS --> DataGov[8 Pillars of Data Governance<br/>FCP audit trail enables lineage]
    QPS --> NIST[NIST AI RMF Layer A<br/>Map function operationalised by ACP capability declaration]
    QPS --> ISO[ISO IEC 42001 Layer A<br/>Audit trail satisfies management system req]
    QPS --> DPDPA[DPDPA Layer B<br/>MCP privacy partitioning plus FCP audit]
    QPS --> MCP_Public[Anthropic MCP Public Layer A<br/>Quintuple MCP extends with governance]

    style QPS fill:#FFD700,stroke:#000,stroke-width:3px
    style QGC fill:#E0E0FF,stroke:#000,stroke-width:2px
    style PersonaMesh fill:#E0E0FF,stroke:#000,stroke-width:2px
    style Layer8 fill:#E0E0FF,stroke:#000,stroke-width:2px
    style LCM fill:#E0E0FF,stroke:#000,stroke-width:2px
    style RiskTable fill:#E0E0FF,stroke:#000,stroke-width:2px
    style DataGov fill:#E0E0FF,stroke:#000,stroke-width:2px
    style NIST fill:#FFE4B5,stroke:#000,stroke-width:2px
    style ISO fill:#FFE4B5,stroke:#000,stroke-width:2px
    style DPDPA fill:#FFE4B5,stroke:#000,stroke-width:2px
    style MCP_Public fill:#FFE4B5,stroke:#000,stroke-width:2px
```

---

## 6. CANONICAL CITATION FORMAT

Per [[02_Hybrid-IP-Doctrine]], the framework is published under Layer C with structural openness and trademark protection.

**Internal wikilink:** `[[G3_Quintuple-Protocol-Stack]]` → canonical source: `04_Canon-Layer-C/Priority-1-Frameworks/G3_Quintuple-Protocol-Stack.md`

**Academic citation:**
> Ganesan, A. (2026). *Quintuple Protocol Stack™: A Five-Class Protocol Architecture for Governance-First Multi-Agent AI Systems*. MindFleet Academy Canonical Frameworks, v1.0. Quintuple Technology Private Limited, Chennai.

**Implementation attribution:**
> "This implementation adopts the Quintuple Protocol Stack™ (Quintuple Technology Pvt Ltd, 2026), a five-class protocol architecture for governance-first multi-agent AI systems."

**Reference link:** quintt.co.in/canon/protocol-stack *(when published)*

---

## 7. CANONICAL DEFINITIONS GLOSSARY

| Term | Definition |
|---|---|
| **Quintuple Protocol Stack™** | The five-class protocol architecture governing agent behaviour in Governance-First AI; Layer C canonical framework of Quintuple Technology |
| **Class 1: Resource Governance** | Protocol class governing cost, budget, and computational resource consumption; populated by AGORA |
| **Class 2: Tool Governance** | Protocol class governing safe tool and function invocation; populated by TAP and FCP |
| **Class 3: Agent Identity** | Protocol class governing agent capability declaration and registry; populated by ACP |
| **Class 4: Agent Communication** | Protocol class governing inter-agent messaging and context handoff; populated by A2A and MCP |
| **Class 5: Reserved** | Explicitly empty protocol class signalling canonical evolution; candidates include Persona / Audit / Memory protocols |
| **AGORA** | Adaptive Governance Over Resource Allocation; the foundational resource governance protocol |
| **TAP** | Tool Abstraction Protocol; pre-execution and runtime safety wrapper for tool invocation |
| **FCP** | Function Call Protocol; audit logging protocol for function invocation lifecycle |
| **ACP** | Agent Capability Protocol; agent registry and capability declaration protocol |
| **A2A** | Agent-to-Agent Protocol; inter-agent message routing and handoff coordination protocol |
| **MCP** | Model Context Protocol (Quintuple variant); context packaging and passing protocol with governance-first extensions |
| **Capability Inheritance** | ACP mechanism where specialist agents inherit capabilities from lead agents from personas |
| **Protocol-level partitioning** | Architecture pattern where governance boundaries (e.g., multi-tenant isolation) are enforced via protocol class structure rather than application-level filtering |
| **Layered depth** | Pedagogical property where the same framework teaches at different cognitive resolutions (5 classes for Tier 1, 6 protocols for Tier 2, working code for Tier 3) |

---

## 8. CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-05-31 | Canon split from G3_Quintuple-Protocol-Stack.md v1.0. Extracted: §1 strategic framing, §2 five-class conceptual core (all 6 protocol definitions with operational components, Governance Cycle interaction table, per-class examples), §3 Reserved class QB-5 rationale and Class 5 candidate protocols, §4 layered depth property (T1/T2/T3 cognitive resolution), §5 T1 SMART outcomes (LO-T1-1 through LO-T1-3), §6 integration map and Mermaid diagram, §7 canonical citation, §8 glossary. Excluded: delivery apparatus (§5/§6/§7 lecture outline, case analyses, capstone YAML schema, T2/T3 learning outcomes, §9 MCQ/SA assessment bank, §10 in-session delivery notes). | Founder via Cowork |
