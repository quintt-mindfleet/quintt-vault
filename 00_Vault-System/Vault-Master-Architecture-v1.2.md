---
title: Quintuple Vault Master Architecture
subtitle: The Structural Spine — Folder Hierarchy, Naming Discipline, and Operating Conventions for the Quintuple-KB Institutional Memory
type: canonical-document
status: locked
version: v1.2.4
canon_version: v1.2.4
last_updated: 2026-09-17
supersedes:
  - "[[Vault-Master-Architecture-v1.0-superseded-2026-05-27]]"
  - "[[Vault-Master-Architecture-v1.1-superseded-2026-06-01]]"
owner: Founder (Anand Ganesan) + Director — Education & People (Sharmila)
priority: P0-foundational
classification: Internal — Authoritative
tags: [vault, architecture, canon, system, infrastructure, obsidian, git, foundational, mindfleet, locked]
vault_path: Quintuple-KB/00_Vault-System/Vault-Master-Architecture-v1.2.md
related:
  - "[[Canonical-Facts]]"
  - "[[AG-Persona-Prompt-v2]]"
  - "[[8-Layer-Architecture]]"
  - "[[I-equals-MC2]]"
  - "[[Autonomous-Enterprise]]"
  - "[[LCM-Architecture]]"
  - "[[HR-Foundation-Blueprint-v1.2]]"
  - "[[Founder-Risk-Model]]"
  - "[[Emotional-Pattern-Index]]"
---

# Quintuple Vault Master Architecture

> **The Structural Spine — Folder Hierarchy, Naming Discipline, and Operating Conventions for the Quintuple-KB Institutional Memory**
>
> v1.0 LOCKED · May 20, 2026 · The single canonical document that defines where every Quintuple document lives, how it is named, and how it connects to the institutional memory layer that will become the C in I=MC² for MindFleet for Quintuple

---

## TABLE OF CONTENTS

1. [Foundational Premise](#1-foundational-premise)
2. [Vault Scope & Boundaries](#2-vault-scope--boundaries)
3. [Operating Reality at Lock Date](#3-operating-reality-at-lock-date)
4. [Vault Architecture Principles](#4-vault-architecture-principles)
5. [Top-Level Folder Hierarchy](#5-top-level-folder-hierarchy)
6. [Folder-by-Folder Specifications](#6-folder-by-folder-specifications)
7. [File Naming Conventions](#7-file-naming-conventions)
8. [YAML Frontmatter Standard](#8-yaml-frontmatter-standard)
9. [Cross-Link Discipline](#9-cross-link-discipline)
10. [Version Control & Git Workflow](#10-version-control--git-workflow)
11. [Plugin Baseline](#11-plugin-baseline)
12. [Persona-to-Vault Routing](#12-persona-to-vault-routing)
13. [IP Classification & Access Scope](#13-ip-classification--access-scope)
14. [Migration Plan from Current State](#14-migration-plan-from-current-state)
15. [Vault Hygiene & Discipline](#15-vault-hygiene--discipline)
16. [Document Authoring Sequence](#16-document-authoring-sequence)
17. [Worked Examples](#17-worked-examples)
18. [Version Control & Amendment Protocol](#18-version-control--amendment-protocol)

---

## 1. FOUNDATIONAL PREMISE

### 1.1 Why this vault exists

The Quintuple-KB is not a notes repository, a documentation site, or a wiki. It is the **institutional memory layer of an Autonomous Enterprise being built in real time** — the persistent context substrate that will, over the next 18–24 months, become the C in the I = MC² equation for MindFleet for Quintuple.

The vault serves three concurrent purposes:

| Purpose | Audience | Use Pattern |
|---|---|---|
| **Today's operating reference** | Founder, Director — Education & People (Sharmila), Engineering Architect (Mano), incoming team | Active reading, writing, decision-making, onboarding new hires |
| **Tomorrow's persona KB substrate** | The 13 MindFleet personas as they come online during the MindFleet for Quintuple build | Each persona retrieves its operational context from a defined vault subset; no persona reasons from training-data priors alone |
| **The fine-tuning corpus** | Open-source LLMs that Quintuple will progressively fine-tune for persona-specific reasoning | Every .md file becomes potential training data; vault structure determines training corpus quality |

These three purposes converge on one design constraint: **every document must be locally stored, markdown-native, version-controlled, and structurally addressable.** The vault is not a place to store documents; it is the architectural foundation of the company's intelligence layer.

### 1.2 The position of this document in the canon

This document is the **structural parent of every other document in the vault**. Where the HR Foundation Blueprint v1.2 defines the canonical authority on people-and-education matters, the Vault Master Architecture v1.0 defines the canonical authority on *where things go and how they connect*. Every blueprint that follows — Strategy & Capital, Research & Intelligence, Engineering & Technology, Finance, Sales/GTM, Operations, Legal, Customer Experience — lands in vault locations defined here.

When a document conflicts with this Master Architecture, this Master Architecture wins. When the Master Architecture itself needs to change, it changes through the amendment protocol in §18, and all dependent documents re-cascade.

### 1.3 What this document supersedes

This document supersedes:

- All ad-hoc folder structures currently in the local Obsidian vault
- The implicit organisation of the MindFleet Academy folder (partial structure that emerged organically during Academy vault authoring)
- The Notion-based organisation of the Distributor OS KB (which will be migrated, not preserved)
- Any future temptation to organise the vault by tool affordance (e.g., "what Obsidian makes easy") rather than by institutional logic

There is no v0 of this document. v1.0 is the first canonical lock.

### 1.4 What this document does NOT do

This document does **not** define:

- The content of any function blueprint (each function authors its own blueprint within the structure defined here)
- The internal organisation of vault-external systems (Google Drive structure, GitHub repository structure for code, Slack workspace organisation)
- Live operational data structures (e.g., the schema of the HR record spreadsheet, the schema of the financial tracking sheet — those live outside the vault per §2.2)
- The MindFleet for Quintuple build architecture (that is a separate document authored in the dedicated MindFleet build project)

---

## 2. VAULT SCOPE & BOUNDARIES

### 2.1 What belongs in the vault

The Quintuple-KB vault holds:

| Content Category | Examples | Rationale |
|---|---|---|
| **Canonical foundational documents** | Canonical-Facts, 8-Layer-Architecture, I=MC², AG-Persona-Prompt-v2, Autonomous-Enterprise, LCM-Architecture | These define Quintuple's identity and architectural posture; they are the cognitive substrate |
| **Function blueprints** | HR Foundation Blueprint, future Strategy Blueprint, Research Blueprint, etc. | Top-level operating canon per function |
| **Child documents under each function** | POSH Policy, Code of Conduct, Talent Acquisition Playbook, HR Analytics Dashboard spec, etc. | Operational depth documents that elaborate function blueprints |
| **Vertical-specific KBs** | MindFleet Academy vault, Distributor OS KB (post-migration), future Pharma/Logistics/NBFC KBs | Vertical operating knowledge |
| **Persona pod definitions** | masterpod scope, researchpod scope, chropod scope, ctopod scope, etc. | Persona behaviour and KB-routing specifications |
| **Role charters** | Sharmila Role Charter, Mano Role Charter, future role definitions | Per-individual operating context |
| **Strategic narratives** | Series A IR Narrative, board materials, investor decks (as markdown) | Strategic positioning documents |
| **Architecture diagrams** | 8-Layer-Architecture visualisations, MindFleet topology, persona interaction maps | Visual canon, stored as Excalidraw or Mermaid in markdown |
| **Research artefacts** | Market research, regulatory monitoring outputs, Edu OS reconnaissance reports, competitor analysis, academic paper summaries | researchpod's output corpus |
| **Decision logs** | Major decisions with reasoning, alternatives considered, outcomes | Audit trail of strategic and operational decisions |
| **Templates** | Document templates, meeting templates, blueprint templates | Reusable scaffolds |
| **Glossaries and reference indexes** | Maps of Content, term glossaries, cross-reference tables | Navigation aids |

### 2.2 What does NOT belong in the vault

The vault is deliberately *not* a catch-all. The following live outside the vault:

| Content Type | Where it Lives Instead | Reason |
|---|---|---|
| **Live operational data** (current attendance records, real-time financial figures, active hiring pipeline tracker) | Google Sheets / Google Drive / future CHRO-Pod | Vault is canonical and durable; live data churns daily |
| **Code repositories** (Distributor OS code, MindFleet platform code, MindFleet Academy Platform code) | GitHub private repos | Code has its own version control; vault references code architecture, not code itself |
| **Customer data** (MYLK Factory operational data, future client tenant data) | Distributor OS production database; client-tenant-isolated | Customer data is governed by tenant agreements; vault is internal |
| **Personal identifiable information at scale** (full HR records of all employees, BGV reports, salary disbursement records) | Future CHRO-Pod + payroll vendor + HR file (encrypted) | Vault holds policies and role context, not bulk PII |
| **Active draft documents being co-edited** | Google Docs (until ready to canonicalise) | Multi-user real-time editing is not Obsidian's strength; once canonical, doc migrates into vault |
| **External communications** (emails, Slack threads, WhatsApp conversations) | Their native systems | Vault holds decisions extracted from communications, not the communications themselves |
| **Multimedia files at scale** (videos, audio recordings, large image libraries) | Google Drive or dedicated media storage | Vault holds references and transcripts, not raw media |
| **Customer contracts and signed legal documents** (executed) | Encrypted document storage; vault holds templates and references | Executed legal documents have their own retention discipline |

### 2.3 The principle behind scope discipline

Every byte in the vault should pass this test:

> "If MindFleet for Quintuple were operational tomorrow, would a persona pod need this document as part of its reasoning context?"

If yes → vault.
If no → wrong location; lives elsewhere.

This test prevents vault bloat, preserves the quality of the eventual fine-tuning corpus, and keeps the vault navigable for humans today.

---

## 3. OPERATING REALITY AT LOCK DATE

### 3.1 Current vault state — May 20, 2026

The Quintuple-KB exists today in fragmented form across multiple systems:

| Location | Content | Migration Status |
|---|---|---|
| **Obsidian local vault** (Founder's machine — currently Windows; transitioning to MacBook Pro arriving 2026-05-21) | MindFleet Academy folder (partial — curriculum chapters, legal documents, IR narrative, faculty programme), HR Foundation Blueprint v1.2 (just locked), AG's Second Brain (partial — needs updating), various canonical files (Canonical-Facts, AG-Persona-Prompt-v2, 8-Layer-Architecture, I=MC², Autonomous-Enterprise, LCM-Architecture, Founder-Risk-Model, Emotional-Pattern-Index) | Becomes the canonical Quintuple-KB upon migration to new structure per §5 |
| **Notion workspace** | Distributor OS KB | Migrate to vault within 30–60 days per §14 |
| **Claude project memories** (multiple Claude projects per function — Finance, Code Architecture, HR, etc.) | Active reasoning context across functions | Gradually consolidated into vault as canonical knowledge is extracted; Claude projects become deprecated over 12–18 months as MindFleet for Quintuple personas come online |
| **Google Drive / Google Workspace** | Live operational documents (active spreadsheets, draft docs), customer-facing materials | Stays operational; vault references but does not absorb |
| **Founder's mental model** | Significant institutional knowledge not yet externalised | Progressive externalisation via authoring discipline over next 18–24 months |

### 3.2 Hardware reality at lock date

| Hardware | Status | Vault Implication |
|---|---|---|
| Founder's current Windows laptop (pre-2018) | Active until MacBook Pro arrives | Vault remains here in local Obsidian until migration |
| MacBook Pro 16-inch (2018 Intel i7, 16GB RAM, Intel UHD Graphics, macOS Tahoe 26.3.1) | Arriving 2026-05-21 (tomorrow) | Becomes interim vault host; sufficient for Obsidian + Git workflow; not sufficient for local LLM inference at MindFleet scale |
| Target hardware (M5 / M4 MBP + Mac Mini Pro + enterprise servers) | 30–45 days out | Target home for local model orchestration; vault unchanged structurally |

The vault architecture is designed to be **hardware-independent**. Folder structure, naming conventions, Git workflow, and frontmatter standards work identically across any hardware. Hardware affects only inference capacity, not vault structure.

### 3.3 Team access at lock date

| Person | Vault Access | Use Pattern |
|---|---|---|
| Founder (AG) | Full read/write | Primary author; canonical decision authority |
| Director — Education & People (Sharmila) | Full read; write access to People & Academy folders | Co-author for HR and Academy domains; reader for cross-function context |
| Engineering Architect (Mano) | Read access to Engineering and cross-function technical folders; write access to engineering function | Engineering domain authoring; technical architecture documentation |
| Incoming team (William, Subasri, future hires) | Layered access per IP classification per §13 | Onboarding through Academy induction; progressive access expansion |

Multi-user access is operationalised via **Git-based collaboration** per §10, not via paid Obsidian Sync. Each team member clones the vault Git repository to their local Obsidian; commits flow through pull requests for canonical changes; daily-edit autonomy preserved for personal working folders.

---

## 4. VAULT ARCHITECTURE PRINCIPLES

### 4.1 The six principles

The vault is built on six non-negotiable principles. Every structural decision in this document derives from these.

#### Principle 1 — Local-first

Every file lives as a plain `.md` file on disk. No proprietary formats. No cloud-locked content. The vault must be fully functional with no internet connection and must be readable by any markdown-aware tool (Obsidian, VS Code, plain text editors, future tools yet to exist).

**Why:** LLM fine-tuning requires direct file access. Tool independence over a 10-year horizon. Portability is non-negotiable.

#### Principle 2 — Structurally addressable

Every concept has a single canonical location. Every document is reachable through a predictable folder path. No "where did I put that?" — the structure tells you where.

**Why:** Persona pods need deterministic context retrieval. Humans need navigability. Both fail under organic-growth chaos.

#### Principle 3 — Linked, not duplicated

Cross-references use Obsidian wikilinks (`[[document-name]]`). Information lives in one place; everywhere else references it. Copy-pasted content is a vault sin.

**Why:** Duplication creates conflicting truths; updates fail; the vault decays. One canonical statement, many references.

#### Principle 4 — Versioned and audit-trailed

Canonical documents carry version numbers in their filenames (`hr-foundation-blueprint-v1.2.md`). Every meaningful change is committed to Git with a reasoned commit message. Superseded versions move to `09_Archive/`, not deleted.

**Why:** Audit readiness for Series A. Decision archaeology when revisiting old choices. Compliance with the canonical-document discipline.

#### Principle 5 — Frontmatter-rich

Every canonical document carries YAML frontmatter per the standard in §8. Type, status, owner, version, classification, related links — machine-readable metadata that enables Dataview queries today and persona-context-routing tomorrow.

**Why:** Frontmatter is what makes the vault queryable and what makes persona pods able to filter and retrieve precisely.

#### Principle 6 — Persona-routable

The folder structure aligns with persona pod boundaries. Each persona pod has a defined "context territory" — a set of folders it primarily pulls from. New documents land where their primary persona consumer is.

**Why:** This vault is the precursor to MindFleet for Quintuple. Building the routing topology now means the persona pods plug into it cleanly later.

#### Principle 7 — Vertical (WHAT) × Function (HOW) → Persona (executor)

Verticals (`03_Verticals/<v>/`) store product-specific knowledge, each with its own internal substructure and `_system`/README. Functions (`02_Functions/<f>/`) define execution doctrine applied across all verticals. Personas (`04_Personas/<p>/`) operate across verticals, using functions. Consequence: per-vertical substructure is correct-by-rule **within** `03_Verticals/<vertical>/` — bounded by the hard guard that the locked 11-folder top-level hierarchy (§6) is invariant.

### 4.2 What these principles exclude

By committing to these six principles, the vault explicitly rejects:

- Cloud-native tools that lock content (Notion, Roam Research, Capacities for canonical storage)
- Block-based proprietary formats (anything that doesn't round-trip to clean markdown)
- Real-time collaborative editing as the primary mode (Obsidian is single-author per file; collaboration via Git)
- Visual-first authoring tools where the visual representation IS the source (Miro, Whimsical for canonical work)
- Tag-only organisation without folder structure (tags supplement; folders determine canon)

---

## 5. TOP-LEVEL FOLDER HIERARCHY

### 5.1 The structure

The Quintuple-KB top-level folder hierarchy is:

```
Quintuple-KB/
├── 00_Vault-System/          # Vault meta — this document, conventions, plugin configs
├── 01_Canonical/             # Foundational identity and architecture canon
├── 02_Functions/             # Function blueprints + child documents (HR, Engineering, etc.)
├── 03_Verticals/             # Vertical-specific KBs (Distributor OS, Academy, Pharma, etc.)
├── 04_Personas/              # Persona pod scope definitions, prompts, KB routing
├── 05_People/                # Individual HR records, role charters, agreements (access-controlled)
├── 06_Research/              # researchpod's collected intelligence corpus
├── 07_Operations/            # Active operational artefacts (decision logs, meeting notes)
├── 08_Templates/             # Reusable document templates
├── 09_Archive/               # Superseded documents preserved for audit
└── _Inbox/                   # Capture inbox before sorting (always empty at session end)
```

### 5.2 Why this structure

The hierarchy reflects four design choices:

1. **Numeric prefixes (`00_`, `01_`, etc.)** force a logical reading order in Obsidian's default alphabetical file tree. The eye traverses from System → Canonical → Functions → Verticals → Personas → People → Research → Operations → Templates → Archive. This sequence mirrors how the vault is consumed: meta-rules first, foundational identity next, operating canon next, vertical-specific knowledge after, individual context last.

2. **Underscore prefix on `_Inbox/`** sorts it to the bottom of the alphabetical list — it should never be visually prominent. Inbox is a transient location.

3. **Function/Vertical/Persona separation** explicitly distinguishes three orthogonal axes:
   - **Functions** (cross-vertical operating disciplines: HR, Engineering, Finance, etc.)
   - **Verticals** (specific business domains: Distributor OS, Academy, Pharma, etc.)
   - **Personas** (the MindFleet pod definitions that consume both)
   
   This three-axis separation prevents the common vault sin of conflating "what we do" with "what business we do it for."

4. **Single People folder** (`05_People/`) keeps individual context centralised — easy to apply access controls and easy for chropod to retrieve.

### 5.3 What this structure does NOT include

Deliberately absent:

- **No `Projects/` folder.** Projects come and go. Their artefacts land in the function or vertical they belong to. A folder called "Projects" becomes a dumping ground.
- **No `Drafts/` folder.** Drafts live where their final version will live, with `status: draft` in frontmatter. Moving files around when they "graduate" is friction without value.
- **No `Daily-Notes/` folder.** Daily notes (if used) live in `07_Operations/Daily-Notes/`. Not elevated to top level because they're operational ephemera, not canon.
- **No tool-specific folders.** No `Obsidian-Plugins/`, no `Tools/`, no `Resources/`. The vault is content-organised, not tool-organised.

---

## 6. FOLDER-BY-FOLDER SPECIFICATIONS

### 6.1 `00_Vault-System/`

**Purpose:** Vault meta. Documents *about* the vault, not *of* the vault.

**Contents:**
```
00_Vault-System/
├── Vault-Master-Architecture-v1.0.md          # This document
├── Naming-Conventions-Reference.md            # Quick reference extracted from §7
├── Frontmatter-Standard-Reference.md          # Quick reference extracted from §8
├── Plugin-Configuration-Notes.md              # Plugin install order and config decisions
├── Git-Workflow-Reference.md                  # Quick reference for Git operations
└── Vault-Maintenance-Log.md                   # Date-stamped record of structural changes
```

**Owners:** Founder + Director — Education & People (joint)

**Access:** Read-only for the team; write only for owners.

**Routing:** Not consumed by any persona pod directly. Pure meta layer.

### 6.2 `01_Canonical/`

**Purpose:** The foundational documents that define Quintuple's identity, architecture, and cognitive posture. These are the documents every persona pod must have in its context.

**Contents:**
```
01_Canonical/
├── Identity/
│   ├── Canonical-Facts-v2026-05.md            # Cap table, financials, milestones (versioned monthly)
│   ├── AG-Persona-Prompt-v2.md                # Founder's cognitive prompt
│   ├── AG-Second-Brain-Index.md               # Map of AG's externalised reasoning
│   ├── Founder-Risk-Model.md                  # Founder-specific risk posture
│   └── Emotional-Pattern-Index.md             # Founder's emotional-pattern self-knowledge
├── Architecture/
│   ├── 8-Layer-Architecture.md                # Quintuple's foundational technical architecture
│   ├── LCM-Architecture.md                    # Large Concept Model architecture
│   ├── I-equals-MC2.md                        # The cognitive equation
│   ├── Autonomous-Enterprise.md               # The end-state vision
│   ├── Reconfigure-Not-Rebuild.md             # The architectural principle
│   └── Multi-Model-Hybrid-LCM.md              # The persona-to-model routing architecture
├── Frameworks/
│   ├── Quintuple-Five-Layers.md               # Founders → Architects → Builders → Practitioners → Scholars
│   ├── Quintuple-Five-Values.md               # Governance-First → Architect Mindset → Practitioner-Led → Compounding Intelligence → Built in India
│   ├── 13-Personas-Canon.md                   # The persona inventory and mapping
│   └── Balloon-Principle.md                   # The container-content scaling principle
└── _Canon-Maps/
    └── Canonical-MoC.md                       # Map of Content for the canonical layer
```

**Owners:** Founder (primary author for all). Sharmila co-authors Quintuple-Five-Values and Quintuple-Five-Layers.

**Access:** Full read for all team members. Write only by Founder.

**Routing:** Every persona pod pulls from `01_Canonical/`. This is universal context.

### 6.3 `02_Functions/`

**Purpose:** The function blueprints and their child documents. This is the largest and most actively-authored section of the vault.

**Contents:**
```
02_Functions/
├── 01_Strategy-and-Capital/
│   ├── Strategy-and-Capital-Blueprint-v1.0.md     # (Future)
│   ├── Capital-Operations/
│   ├── Board-and-Governance/
│   └── Strategic-Narratives/
│       └── Series-A-IR-Narrative.md               # (Existing — migrate from Academy folder)
├── 02_Research-and-Intelligence/
│   ├── Research-and-Intelligence-Blueprint-v1.0.md # (Future)
│   ├── Edu-OS-Reconnaissance-Methodology.md       # (Existing — migrate from Academy folder)
│   └── Research-Cadence-and-Outputs.md
├── 03_Engineering-and-Technology/
│   ├── Engineering-and-Technology-Blueprint-v1.0.md # (Future)
│   ├── Persona-Charters/
│   │   └── Persona-Charter-ctopod-v1.0.md         # (Future)
│   ├── Technical-Standards/
│   ├── Build-Discipline/
│   └── Tooling-Decisions/
├── 04_People-and-Education/
│   ├── HR-Foundation-Blueprint-v1.2.md            # ✅ LOCKED — migrate here
│   ├── Persona-Charters/
│   │   └── Persona-Charter-chropod-v1.0.md        # (Future)
│   ├── HR-Policies/
│   │   ├── POSH-Policy-v1.0.md                    # (P0 — within 30 days)
│   │   ├── Code-of-Conduct-v1.0.md                # (P0 — within 30 days)
│   │   ├── Leave-Policy-v1.0.md                   # (P0 — within 60 days)
│   │   └── Grievance-Redressal-SOP-v1.0.md
│   ├── HR-Operations/
│   │   ├── HR-Operations-Handbook-v1.0.md         # (P0 — within 90 days)
│   │   ├── Offer-Letter-Templates/
│   │   ├── Payroll-SOPs/
│   │   └── Statutory-Compliance-Tracker.md
│   ├── Talent-Acquisition/
│   │   ├── Talent-Acquisition-Playbook-v1.0.md
│   │   └── Interview-Question-Banks/
│   ├── Learning-and-Development/
│   │   ├── LandD-Framework-v1.0.md
│   │   ├── Mentorship-Pairing-Matrix-v1.0.md
│   │   └── Capability-Ladders/
│   └── Education-Vertical/
│       └── (links to 03_Verticals/Academy/ — Education vertical content lives there)
├── 05_Finance-and-Capital-Operations/
│   ├── Finance-and-Capital-Operations-Blueprint-v1.0.md # (Future)
│   ├── Persona-Charters/
│   │   └── Persona-Charter-cfopod-v1.0.md
│   ├── Burn-Discipline/
│   ├── Investor-Relations/
│   └── Statutory-Filings/
├── 06_Business-Sales-and-GTM/
│   ├── Business-Sales-and-GTM-Blueprint-v1.0.md   # (Future)
│   ├── Persona-Charters/
│   │   ├── Persona-Charter-salespod-v1.0.md
│   │   └── Persona-Charter-cmopod-v1.0.md
│   ├── Sales-Operations/
│   ├── Partnership-Discipline/
│   └── Marketing-Discipline/
├── 07_Operations-and-PMO/
│   ├── Operations-and-PMO-Blueprint-v1.0.md       # (Future)
│   ├── Persona-Charters/
│   │   └── Persona-Charter-pmopod-v1.0.md
│   ├── Program-Management/
│   └── Cross-Vertical-Coordination/
├── 08_Legal-and-Governance/
│   ├── Legal-and-Governance-Blueprint-v1.0.md     # (Future)
│   ├── Persona-Charters/
│   │   └── Persona-Charter-legalpod-v1.0.md
│   ├── IP-Doctrine/
│   ├── Regulatory-Engagement/
│   └── Contract-Templates/
└── 09_Customer-and-Product-Experience/
    ├── Customer-and-Product-Experience-Blueprint-v1.0.md # (Future)
    ├── Persona-Charters/
    │   ├── Persona-Charter-supportpod-v1.0.md
    │   └── Persona-Charter-designpod-v1.0.md
    ├── Customer-Success/
    └── Product-Design-Discipline/
```

**Owners:** Each function folder has a designated owner per the HR Blueprint §19 ownership trajectory. Founder owns Strategy, Research, and (until handoff) every function as primary author or co-author.

**Access:** Read across functions (no walls between functions internally). Write per function ownership.

**Routing:** Each function folder routes to its corresponding persona pod. `02_Functions/04_People-and-Education/` → chropod. `02_Functions/03_Engineering-and-Technology/` → ctopod. And so on.

### 6.4 `03_Verticals/`

**Purpose:** Vertical-specific knowledge bases. Each business vertical (Distributor OS, Academy, Pharma OS, Logistics OS, Collections OS, Clinic OS, Edu OS for governments) gets its own subfolder.

**Contents:**
```
03_Verticals/
├── 01_Distributor-OS/
│   ├── Distributor-OS-Master-KB.md                # (Migrate from Notion within 30–60 days)
│   ├── Tenant-1-MYLK-Factory/
│   ├── Product-Architecture/
│   ├── Operational-Playbooks/
│   └── Commercial-Reference/
├── 02_MindFleet-Academy/                          # (Migrate existing Academy vault folder here)
│   ├── Curriculum/
│   │   ├── Tier-1/
│   │   ├── Tier-2/
│   │   └── Tier-3/
│   ├── Trainer-Programme/
│   ├── Faculty-Programme/
│   ├── College-Partnerships/
│   ├── Capstone-Pathways/
│   └── Platform-Specifications/
├── 03_MindFleet-Academy-Platform/                 # The internal LMS being built
│   ├── Platform-Architecture.md
│   ├── Feature-Specifications/
│   └── Delivery-Specifications/
├── 04_Pharma-OS/                                  # (Future — at Tenant 1 contract signing)
├── 05_Logistics-OS/                               # (Future)
├── 06_Collections-OS/                             # (Future)
├── 07_Clinic-OS/                                  # (Future)
└── 08_Edu-OS/                                     # (Future — government-facing Edu OS)
    └── Reconnaissance-Reports/
```

**Owners:** Each vertical has a Vertical Architect (current: Distributor OS — Founder; Academy — Sharmila). Vertical Architect owns the corresponding folder.

**Access:** Full read across all verticals (cross-pollination is valuable). Write per vertical ownership.

**Routing:** Vertical content routes to multiple persona pods depending on the persona's scope:
- Distributor OS content → ctopod (technical), salespod+cmopod (commercial), pmopod (operations)
- Academy content → chropod (people-and-education dual scope), salespod (commercial), pmopod (delivery)
- Future verticals follow the same pattern

### 6.5 `04_Personas/`

**Purpose:** The MindFleet persona pod definitions. Each persona has a scope document defining its responsibilities, decision authority, KB routing, and behavioural prompt.

**Contents:**
```
04_Personas/
├── 00_Persona-Inventory-Canon.md                  # (Links to 01_Canonical/Frameworks/13-Personas-Canon.md)
├── 01_masterpod/
│   ├── masterpod-Scope-v1.0.md
│   ├── masterpod-Prompt-v1.0.md
│   └── masterpod-KB-Routing.md
├── 02_researchpod/
│   ├── researchpod-Scope-v1.0.md
│   ├── researchpod-Prompt-v1.0.md
│   └── researchpod-KB-Routing.md
├── 03_ctopod/
│   ├── ctopod-Scope-v1.0.md
│   ├── ctopod-Prompt-v1.0.md
│   └── ctopod-KB-Routing.md
├── 04_chropod/
│   ├── chropod-Scope-v1.0.md
│   ├── chropod-Prompt-v1.0.md
│   └── chropod-KB-Routing.md
├── 05_cfopod/
├── 06_salespod/
├── 07_cmopod/
├── 08_pmopod/
├── 09_legalpod/
├── 10_supportpod/
├── 11_designpod/
├── 12_ethicspod/
├── 13_coopod-Thaarai/                             # External-facing; minimal internal scope doc
└── _MindFleet-Architecture/
    └── Persona-Interaction-Topology.md            # How personas coordinate
```

**Owners:** Founder owns persona definition until each persona has a dedicated human owner (typically the L2 Architect of that function).

**Access:** Full read across team. Write by Founder + designated persona owner.

**Routing:** Each persona's own folder is its primary self-context.

### 6.6 `05_People/`

**Purpose:** Individual employee context — role charters, agreements, KRA history, performance reviews, individual development plans.

**Contents:**
```
05_People/
├── 00_People-Manifest.md                          # (Links to HR Blueprint §6 Team Manifest)
├── _Templates/
│   ├── Role-Charter-Template.md
│   ├── KRA-Document-Template.md
│   └── Performance-Review-Template.md
├── Founders/
│   ├── AG/
│   │   ├── AG-Role-Charter-v1.0.md
│   │   ├── KRA/
│   │   └── Reviews/
├── Architects/
│   └── Sharmila/
│       ├── Sharmila-Role-Charter-v1.0.md          # (Existing — migrate)
│       ├── Sharmila-Employment-Agreement-v1.1.md  # (Existing — migrate; held open for revision)
│       ├── KRA/
│       │   └── Sharmila-KRA-H1-2026.md            # (Future)
│       └── Reviews/
├── Builders/
│   ├── Mano/
│   │   ├── Mano-Role-Charter-v1.0.md              # (Future)
│   │   ├── KRA/
│   │   └── Reviews/
│   └── William/                                    # (Created upon onboarding)
├── Practitioners/
│   └── (Empty at lock date)
└── Scholars/
    ├── Hema/
    ├── Hari/
    └── Subasri/                                    # (Created upon onboarding)
```

**Owners:** Director — Education & People (Sharmila) owns the folder structure. Each individual's subfolder is co-owned by Sharmila + the individual themselves + the individual's reporting manager.

**Access:** **Closed IP per HR Blueprint §12.8.** Sharmila + Subasri (operational) + Founder access only. Individual subfolders: the individual has read access to their own; reporting managers have read access to their direct reports. POSH-related files have separate ICC-only access.

**Routing:** chropod is the primary consumer. Other personas access via chropod-mediated retrieval, not direct read.

### 6.7 `06_Research/`

**Purpose:** researchpod's collected intelligence corpus. The forward-looking layer that keeps Quintuple's institutional memory fresh against current trends.

**Contents:**
```
06_Research/
├── 00_Research-Index.md                           # MoC for the research corpus
├── 01_Market-Intelligence/
│   ├── AI-Infrastructure-Landscape/
│   ├── Governance-First-AI-Competitors/
│   ├── Indian-AI-Ecosystem/
│   └── Global-AI-Trends/
├── 02_Regulatory-Monitoring/
│   ├── India-AI-Governance/
│   ├── DPDP-Act-Updates/
│   ├── POSH-Amendments/
│   ├── Sectoral-Regulations/
│   │   ├── Pharma-Distribution-Regulations/
│   │   ├── NBFC-Collections-Regulations/
│   │   ├── Healthcare-Regulations/
│   │   └── Education-Regulations/
│   └── Global-AI-Regulations/
├── 03_Vertical-Intelligence/
│   ├── Distribution-Market/
│   ├── Pharma-Operations/
│   ├── NBFC-Collections/
│   ├── Logistics-Operations/
│   ├── Healthcare-Operations/
│   └── Education-Sector/
├── 04_Customer-Intelligence/
│   ├── MYLK-Factory-Research/
│   └── Future-Tenant-Profiles/
├── 05_Edu-OS-Reconnaissance/                      # (Existing methodology — migrate from Academy folder)
│   ├── Reconnaissance-Methodology.md
│   └── State-Level-Reports/
├── 06_Academic-and-Technical-Research/
│   ├── LLM-Architecture-Research/
│   ├── Multi-Agent-Systems/
│   └── Knowledge-Graph-Approaches/
├── 07_Organisational-Learning/
│   ├── Internal-Post-Mortems/
│   ├── Decision-Retrospectives/
│   └── Pattern-Library/
└── _Briefings/
    ├── Monthly-Founder-Briefings/
    ├── Quarterly-Strategic-Briefings/
    └── Ad-Hoc-Briefings/
```

**Owners:** Initially Founder (researchpod is currently human-led by Founder). First researchpod hire (incoming Edu OS Researcher, expanded scope) becomes day-to-day operator. Founder retains canonical authority.

**Access:** Full read across team (research is meant to be widely available internally). Write by Founder + researchpod operative(s).

**Routing:** masterpod is the primary consumer (researchpod feeds strategic decisions). All other persona pods pull vertical-specific intelligence as needed.

### 6.8 `07_Operations/`

**Purpose:** Active operational artefacts — meeting notes, decision logs, retrospectives, daily/weekly working notes, project tracking.

**Contents:**
```
07_Operations/
├── 00_Operations-Index.md
├── Decision-Log/
│   ├── 2026/
│   │   ├── Q2/
│   │   └── Q3/
│   └── _Decision-Template.md
├── Meeting-Notes/
│   ├── Founder-Weekly-Sync/
│   ├── L2-Architects-Meeting/
│   ├── All-Hands/
│   ├── Engineering-Standup/                       # Summary notes only; not daily verbatim
│   ├── Academy-Operations-Sync/
│   └── Founder-1-1s/                               # Per-person folders (chropod-mediated access)
├── Retrospectives/
│   ├── Sprint-Retros/
│   ├── Milestone-Retros/
│   └── Quarterly-Retros/
├── Daily-Notes/                                    # Optional — for individual day-stamped notes
│   └── 2026-05-20.md
├── Project-Tracking/
│   ├── MindFleet-for-Quintuple-Build/              # (Lives here until that project gets its own dedicated structure)
│   ├── HR-Function-P0-Items/
│   └── Series-A-Preparation/
└── _Templates/
    ├── Meeting-Notes-Template.md
    ├── Decision-Log-Template.md
    └── Retrospective-Template.md
```

**Owners:** Decentralised — whoever runs the meeting/decision/retro owns the note. Founder owns project tracking for strategic projects.

**Access:** Full read across team for most content. Founder 1-1 notes are private to the participants. Project tracking is full read.

**Routing:** pmopod is the primary consumer for project tracking. masterpod consumes decision logs and retrospectives. Each persona consumes meetings relevant to its function.

### 6.9 `08_Templates/`

**Purpose:** Reusable document templates used across the vault.

**Contents:**
```
08_Templates/
├── 00_Template-Index.md
├── Canonical-Document-Template.md                 # Master template for canonical docs
├── Function-Blueprint-Template.md                 # Template for function blueprints
├── Persona-Charter-Template.md
├── Role-Charter-Template.md                       # (Also referenced from 05_People/_Templates/)
├── KRA-Document-Template.md
├── Performance-Review-Template.md
├── Decision-Log-Template.md
├── Meeting-Notes-Template.md
├── Retrospective-Template.md
├── Research-Briefing-Template.md
├── Policy-Document-Template.md
├── SOP-Template.md
├── Employment-Agreement-Template.md
├── Contractor-Agreement-Template.md
└── External-Communication-Template.md
```

**Owners:** Founder + Director — Education & People.

**Access:** Full read for the team. Write only by owners.

**Routing:** Templater plugin (per §11) instantiates these into the vault. No persona pod consumes templates directly.

### 6.10 `09_Archive/`

**Purpose:** Superseded documents preserved for audit and decision archaeology. Documents move here when they are replaced by a new version OR when they become deprecated entirely.

**Contents:**
```
09_Archive/
├── _Archive-Index.md
├── Superseded-Versions/
│   ├── 2026/
│   │   ├── HR-Foundation-Blueprint-v1.0-superseded-2026-05-17.md
│   │   ├── HR-Foundation-Blueprint-v1.1-superseded-2026-05-17.md
│   │   └── Comprehensive-Role-Framework-2026-01-superseded-2026-05-17.md
│   └── 2025/
└── Deprecated-Concepts/
    └── (Old frameworks no longer in use, preserved for audit)
```

**Owners:** Founder + Director — Education & People.

**Access:** Read-only across team. Write only when moving newly-superseded documents in.

**Routing:** Persona pods do **not** consume from `09_Archive/`. Archive content is excluded from fine-tuning corpora. Archive exists for audit and human decision archaeology only.

### 6.11 `_Inbox/`

**Purpose:** Transient capture location. New notes, ideas, drafts captured during the day that haven't been sorted into their canonical folder yet.

**Discipline:** `_Inbox/` should be empty at the end of every working day. Founder + each user is responsible for clearing their own captures. Items older than 7 days in `_Inbox/` get moved to `09_Archive/Deprecated-Concepts/Stale-Inbox/` or sorted, never left to rot.

**Owners:** Distributed.

**Access:** Each user accesses only their own captures (separated by per-user subfolders if needed: `_Inbox/AG/`, `_Inbox/Sharmila/`, etc.).

**Routing:** No persona pod consumes `_Inbox/`.

---

## 7. FILE NAMING CONVENTIONS

### 7.1 The naming rules

Every file in the vault follows these naming rules:

1. **Kebab-case for filenames.** Lowercase, words separated by hyphens. Example: `hr-foundation-blueprint-v1.2.md`. No spaces, no underscores in filenames (underscores reserved for special folder prefixes).

2. **Descriptive, not cryptic.** Filename must convey what the document is without opening it. `hr-blueprint.md` is wrong (which version?). `hr-foundation-blueprint-v1.2.md` is right.

3. **Versioned canonical documents include version in filename.** Format: `document-name-vMAJOR.MINOR.md`. Examples: `hr-foundation-blueprint-v1.2.md`, `vault-master-architecture-v1.0.md`, `posh-policy-v1.0.md`.

4. **Date-stamped documents use ISO format prefix.** Format: `YYYY-MM-DD_description.md`. Examples: `2026-05-17_decision-log_blueprint-lock.md`, `2026-05-20_meeting-notes_founder-sharmila-vault-architecture.md`. ISO format ensures correct chronological sort.

5. **Persona scope documents use persona name prefix.** Format: `persona-name-scope-vX.X.md`. Examples: `masterpod-scope-v1.0.md`, `chropod-prompt-v1.0.md`.

6. **Role charters use individual name + document type.** Format: `firstname-role-charter-vX.X.md`. Examples: `sharmila-role-charter-v1.0.md`, `mano-role-charter-v1.0.md`.

7. **Templates carry the `-template` suffix.** Examples: `canonical-document-template.md`, `meeting-notes-template.md`.

8. **Index documents carry the `-index` or `-moc` suffix.** Examples: `canonical-moc.md`, `research-index.md`, `template-index.md`. ("MoC" = Map of Content, a standard Obsidian concept.)

9. **Archived documents append the supersession date.** Format: `original-name-superseded-YYYY-MM-DD.md`. Example: `hr-foundation-blueprint-v1.0-superseded-2026-05-17.md`.

### 7.2 Folder naming rules

1. **Numeric-prefix top-level folders.** Format: `NN_Folder-Name/` where NN is a two-digit number. Examples: `00_Vault-System/`, `01_Canonical/`, `02_Functions/`.

2. **Function and vertical subfolders use numeric prefix + descriptive name.** Examples: `02_Functions/04_People-and-Education/`, `03_Verticals/01_Distributor-OS/`.

3. **Persona subfolders use persona-number + persona-name.** Examples: `04_Personas/01_masterpod/`, `04_Personas/04_chropod/`.

4. **PascalCase or Title-Case for folder names** (in contrast to kebab-case for files). Reason: visual distinction in file tree. Examples: `01_Canonical/`, `02_Functions/`, `Persona-Charters/`.

5. **Underscore prefix for transient/special folders.** Examples: `_Inbox/`, `_Templates/`, `_Canon-Maps/`. Sorts these visually distinct from canon folders.

### 7.3 What never appears in filenames

The following are prohibited in filenames:

- Spaces (use hyphens)
- Special characters: `?`, `*`, `<`, `>`, `:`, `|`, `"`, `\`, `/` (filesystem incompatibility)
- Apostrophes and quotation marks
- Tilde (`~`) or other shell-meaningful characters
- Trailing dots
- Names longer than 80 characters (impractical for terminal navigation)

### 7.4 Renaming discipline

When a document is renamed (rare; happens on major versioning or scope clarification):

1. Update the YAML frontmatter `vault_path` field
2. Use Obsidian's "Rename" command (which updates all wikilinks to it automatically)
3. Commit the rename to Git with a clear message: `rename: old-name.md → new-name.md (reason)`
4. Verify wikilink integrity post-rename by running Dataview query for broken links

---

## 8. YAML FRONTMATTER STANDARD

### 8.1 The mandatory frontmatter fields

Every canonical document carries YAML frontmatter at the top of the file. The mandatory fields:

```yaml
---
title: [Human-readable document title]
type: [
  # canonical / architecture
  canonical-document | canonical-identity-document | canonical-architecture-document |
  canonical-framework-document | canonical-facts | architectural-decision-record |
  # function & persona doctrine
  function-blueprint | persona-charter | persona-prompt | persona-kb-routing | role-charter |
  # operational doctrine (blueprint children)
  policy | sop | framework | playbook | handbook | protocol | child-document | operational-runbook |
  # research
  research-briefing | standing-index | registry | strategic-intel | brief |
  # operational / system
  meeting-notes | decision-log | retrospective | project-tracking | plan | audit |
  legal-instrument | map-of-content | system-document | template | vault-index | vault-patch | session-recap |
  # vertical
  vertical-kb | brand-design | personal-record | narrative | vertical-adr
]
status: [draft | living | locked | superseded | archived]
version: [vMAJOR.MINOR — present for living, locked, superseded, archived; optional for draft. living increments in place; locked is frozen until supersession]
last_updated: [YYYY-MM-DD]
owner: [Role or person responsible]
classification: [Open IP | Hybrid IP | Closed IP — per HR Blueprint §12.8]
vault_path: [Quintuple-KB/relative/path/to/file.md]
tags: [list, of, tags]
---
```

The status vocabulary is exhaustive. Non-canonical statuses — `gate-open`, `closed`, `active`, `generated`, or any prose-sentence status — are compliance defects.

A `type` or `status` value not in this enum is a compliance defect regardless of how many files already use it. Precedent does not create canon.

### 8.2 Optional frontmatter fields

Use as relevant:

```yaml
canon_version: vMAJOR.MINOR              # When status is "locked" — reinforces lock state
mutability: [append-only]                # Content may be appended but never edited (founding narrative, audit logs)
supersedes:                              # When this version replaces previous version(s)
  - "[[Previous-Document-Name]]"
superseded_by:                           # When this document has been superseded
  - "[[Newer-Document-Name]]"
priority: [P0-foundational | P0 | P1 | P2 | P3]
related:                                 # Cross-reference wikilinks
  - "[[Related-Doc-1]]"
  - "[[Related-Doc-2]]"
persona_routing:                         # Which persona pods consume this doc
  - masterpod
  - chropod
  - cfopod
agent_scope: [tutor | internal-exclude]   # Tutor RAG corpus gate; absent ⇒ internal-exclude (fail-safe). Enum owned here; enforcement: CAS §9 RF-004 + AI-ML-Infra §3.4.
authors:                                 # Multi-author documents
  - [Person 1]
  - [Person 2]
review_cadence: [monthly | quarterly | annual | on-trigger]
next_review_date: YYYY-MM-DD
gates:                                   # For documents with operational gates
  - "P0 within 30 days of lock"
parent_document:                         # Pointer to parent in document hierarchy
  - "[[Function-Blueprint-Name]]"
```

### 8.3 Frontmatter for non-canonical documents

Operational documents (meeting notes, daily notes, captures) carry lighter frontmatter:

```yaml
---
type: meeting-notes
date: YYYY-MM-DD
participants: [List]
meeting_type: [Founder-Weekly-Sync | L2-Architects | Academy-Operations | etc.]
related:
  - "[[Decision-Log-Item]]"
---
```

### 8.4 Why YAML frontmatter matters

Frontmatter is what makes the vault **queryable**. With it:

- Dataview plugin can produce live tables of "all P0 documents," "all documents owned by Sharmila," "all documents last updated more than 90 days ago"
- Persona pods (when MindFleet for Quintuple comes online) can filter context retrieval by `persona_routing` field
- Two corpora are derived from frontmatter, each with its own inclusion rule. **Fine-tuning corpus** (model weights): `status ∈ {locked, living}` AND `type ∈ doctrine classes` (canonical/architecture, function & persona doctrine, operational doctrine, standing research) AND `classification ≠ Closed IP`; excludes operational/system types and transients. **Retrieval corpus / LTM** (Qdrant, per `[[Vector-Memory-Architecture-ADR-v1.0]]`): `status ∈ {locked, living}` AND `classification ≠ Closed IP` AND `type ∉ {generated manifests, patches}`; includes decision-logs and briefings. Membership is computed from (`type`, `status`, `classification`) — never one field alone.
- Compliance audits can verify document discipline at scale
- Document hierarchy traversal becomes machine-traceable

Without frontmatter, the vault is just a pile of markdown files. With it, the vault is structured institutional memory.

### 8.5 Frontmatter enforcement

- **Templates in `08_Templates/` pre-populate the mandatory frontmatter fields.** Authors fill in values.
- **A Dataview query in `00_Vault-System/Vault-Maintenance-Log.md` lists documents missing frontmatter fields.** Monthly review by Founder + Sharmila.
- **Git pre-commit hook (future) validates frontmatter completeness for canonical documents.** Not enforced at lock date; manual discipline until automation is implemented.

### 8.6 Controlled-vocabulary governance

`status`, `type`, and `agent_scope` are closed controlled vocabularies owned by this document. Authors select from the enum; authors do not coin new values. A genuinely new document class or lifecycle state requires a VMA amendment (recorded as a dated ADR) that adds the value with a one-line definition. Inventing a value out-of-band is the drift mechanism this rule exists to close. See `[[Vault-Architecture-ADR-v1.0]]`.

---

## 9. CROSS-LINK DISCIPLINE

### 9.1 The wikilink as the canonical reference mechanism

Every cross-reference within the vault uses Obsidian's `[[wikilink]]` syntax, **not** hardcoded file paths.

**Correct:**
```markdown
See [[HR-Foundation-Blueprint-v1.2]] §15.5 for ICC composition.
```

**Wrong:**
```markdown
See `02_Functions/04_People-and-Education/HR-Foundation-Blueprint-v1.2.md` §15.5 for ICC composition.
```

**Why:** Wikilinks survive file rename (Obsidian updates all references automatically). Hardcoded paths break.

### 9.2 Wikilink aliases for natural prose

Use the pipe syntax for natural reading:

```markdown
The five-layer model is defined in [[HR-Foundation-Blueprint-v1.2|the HR Blueprint]] §4.
```

This renders as: *"The five-layer model is defined in the HR Blueprint §4."* with "the HR Blueprint" being the clickable link.

### 9.3 Linking conventions

| Context | Pattern | Example |
|---|---|---|
| Reference a canonical document | `[[Document-Name]]` (exact filename without `.md`) | `[[Canonical-Facts]]` |
| Reference a document section | `[[Document-Name#Section-Heading]]` | `[[HR-Foundation-Blueprint-v1.2#15.5 POSH Policy]]` |
| Reference a specific block | `[[Document-Name#^block-id]]` | Rarely used; for granular pinpointing |
| Reference with custom display text | `[[Document-Name\|display text]]` | `[[Quintuple-Five-Values\|the five values]]` |
| Reference an external URL | `[Display text](https://url)` (standard markdown) | `[Anthropic](https://anthropic.com)` |

### 9.4 Maps of Content (MoCs)

Every major folder has a Map of Content document — `Folder-Name-MoC.md` — that serves as the navigation hub for that folder. The MoC contains:

- A short description of the folder's purpose
- Curated list of the most important documents in the folder
- Cross-references to related MoCs

Example: `01_Canonical/_Canon-Maps/Canonical-MoC.md` lists the Identity, Architecture, and Frameworks subfolders with one-line descriptions of each canonical document.

MoCs are the human-navigable layer. They prevent the vault from devolving into a search-only experience.

### 9.5 What never gets linked

- Code repositories (use the GitHub URL with markdown link syntax)
- Customer-facing materials (live in Google Drive; reference via URL)
- Live operational data (live in Google Sheets; reference via URL)
- External websites (use standard markdown links)

Wikilinks are exclusively for vault-internal references.

### 9.6 Backlink discipline

Obsidian's backlinks panel shows every document linking *to* the current document. This is a powerful navigation aid. To make it useful:

- **Be specific in link context.** Don't just write "[[Canonical-Facts]]" — write what about it: "[[Canonical-Facts]] §14 lists the protocol stack."
- **Avoid redundant backlinks.** If a document is already linked once in the same section, don't link it three more times in the same paragraph.
- **Use unlinked mentions for narrative readability.** If "the HR Blueprint" appears as natural prose without needing to be a link, leave it un-linked — over-linking degrades readability.

---

## 10. VERSION CONTROL & GIT WORKFLOW

### 10.1 The Git layer

The entire Quintuple-KB vault sits under Git version control. Every meaningful change is committed with a reasoned commit message. This serves five purposes:

1. **Audit trail** for canonical document evolution
2. **Recovery** from accidental deletion or corruption
3. **Multi-user collaboration** without paid Obsidian Sync
4. **Series A audit readiness** — investors can see decision archaeology
5. **Fine-tuning corpus versioning** — model retraining anchors to specific vault states

### 10.2 Repository setup

- **Repository host:** Private GitHub repository under Quintuple's GitHub organisation
- **Repository name:** `quintuple-kb`
- **Branch model:** Single `main` branch at lock date; feature branches for major blueprint authoring sessions (per §10.4)
- **Access control:** Team members are added as collaborators with role-appropriate permissions
- **Obsidian Git plugin:** Each team member installs the [Obsidian Git plugin](https://github.com/denolehov/obsidian-git) on their local Obsidian; this provides Git operations from inside Obsidian without needing terminal

### 10.3 Commit discipline

**Commit message format:**
```
<type>(<scope>): <subject>

<optional body>
```

**Types:**
- `feat:` — New document or major addition
- `update:` — Substantive update to existing document
- `fix:` — Correction (typo, broken link, factual error)
- `rename:` — Document or folder renamed
- `archive:` — Document moved to archive
- `meta:` — Vault structure or convention change

**Scopes:** Use the function or vertical the change touches: `hr`, `strategy`, `research`, `engineering`, `academy`, `distributor-os`, `vault-system`, etc.

**Examples:**
```
feat(hr): author HR Foundation Blueprint v1.2 with comprehensive scope expansion

update(canonical): refresh Canonical-Facts with May 2026 burn/runway figures

fix(academy): correct broken wikilinks in trainer certification programme

archive(hr): move HR Blueprint v1.0 and v1.1 to archive after v1.2 lock

meta(vault-system): lock Vault Master Architecture v1.0
```

### 10.4 Branching strategy

For most edits, work directly on `main` and commit. For major blueprint authoring sessions:

1. Create feature branch: `feat/strategy-blueprint-v1.0` or `feat/research-blueprint-v1.0`
2. Author in feature branch over multiple sessions
3. Merge to `main` via pull request when blueprint locks
4. Lock commit is tagged: `git tag -a hr-blueprint-v1.2 -m "HR Foundation Blueprint v1.2 LOCKED"`

This pattern keeps `main` always in a consistent state while allowing iterative authoring.

### 10.5 Commit cadence

| Activity | Commit Frequency |
|---|---|
| Major blueprint authoring | Commit at each major section completion + at lock |
| Operational notes (meetings, decisions, dailies) | Commit at end of working day |
| Small fixes (typos, link corrections) | Commit individually or batch at end of day |
| Vault structure changes | Commit immediately with `meta:` type |
| Migration imports (e.g., Notion → Obsidian) | Commit per migrated batch |

**Minimum cadence:** At least one commit per active working day to preserve change history granularity.

### 10.6 Conflict resolution

When two team members edit the same file (rare but possible):

1. Git surfaces the merge conflict on next sync
2. Person who pulls last resolves the conflict locally
3. If conflict is non-trivial, both authors meet briefly to reconcile
4. Resolution commit message includes context: `fix(hr): merge concurrent edits to leave-policy.md — resolved per Sharmila's authoritative version`

Concurrent editing of canonical documents should be rare because canonical documents have designated owners. Concurrent editing is more common in operational documents (meeting notes co-authored in real time) — Google Docs is the right tool for that phase, with the final version migrating into the vault.

### 10.7 What does NOT go into Git

The vault Git repository tracks `.md` files and their immediate metadata. The following are gitignored:

- `.obsidian/workspace.json` and similar UI-state files (per-user, not canonical)
- `.obsidian/plugins/[plugin]/data.json` for plugins with per-user state
- `.trash/` Obsidian's trash folder
- Temporary files (`.swp`, `.tmp`, `~`)
- OS-specific metadata files (`.DS_Store` on macOS, `Thumbs.db` on Windows)

A `.gitignore` file at the vault root defines these exclusions.

#### Vault-native file formats

The vault is Markdown-native. Knowledge content is authored and committed as `.md`.
Structured/technical data (CSV, JSON, XLSX-as-raw-data with a documented processing
pipeline, code) is vault-native where a defined system consumes it — e.g. the LinkedIn
Analytics hybrid store (`02_Functions/06_Business-Sales-and-GTM/LinkedIn-Analytics/`:
raw `.xlsx` + distilled `.md` insights).

Human-consumption document formats — PDF, DOCX, PPTX, EPUB — are never committed to the
vault tree. If their content is needed as vault knowledge, it is transcribed or extracted
into Markdown; the source document is kept outside the git tree (see `.gitignore`).

Enforced at `.gitignore` (root): `*.pdf`, `*.docx`, `*.pptx`, `*.epub`.

Precedent: c79024a (2026-08-11) — stray Edu-OS EPUB relocated to a sibling
`Reference-Sources/` directory outside the git tree; `.gitignore` extended to prevent
recurrence.

---

## 11. PLUGIN BASELINE

### 11.1 The minimum-viable plugin set

At vault initialisation, install only the following plugins. Each serves a clear vault function.

| Plugin | Function | Priority |
|---|---|---|
| **Obsidian Git** | Version control integration | P0 — install first |
| **Dataview** | SQL-like queries over vault YAML frontmatter | P0 — enables vault-as-queryable-database |
| **Templater** | Dynamic templates with variables (date stamps, file-path-aware values) | P0 — supports template-driven authoring |
| **Excalidraw** | Hand-drawn diagrams stored as `.excalidraw.md` inside the vault | P1 — visual architecture work |
| **Tag Wrangler** | Tag management, rename, hierarchical tag operations | P1 — keeps tag taxonomy clean |
| **Smart Connections** | Semantic search over vault content using local embeddings | P1 — proto-AI-augmented vault navigation |

### 11.2 Plugins to add later (with explicit trigger)

| Plugin | Trigger to Add |
|---|---|
| **Copilot for Obsidian** | When local LLM is operational (target hardware available, 30–45 days out). Enables chat-with-vault using local models. |
| **Advanced Slides** | If/when in-Obsidian presentation becomes useful (low priority; Gamma is the primary presentation tool) |
| **Periodic Notes** | If daily/weekly note discipline is adopted formally |
| **Kanban** | If Obsidian becomes a project tracker for a specific function (not recommended; use external project tools) |
| **Calendar** | If daily notes adopted |
| **Mind Map** | If brainstorming inside Obsidian becomes a regular workflow |
| **PDF Plus / Annotator** | If PDF annotation in vault becomes a regular workflow |

### 11.3 Plugins NOT to install

The following plugins are popular but **inappropriate** for Quintuple's vault discipline:

- **Notion-style database plugins.** The Notion model fights the file-based approach. Use Dataview instead.
- **Heavy syncing plugins** (Remotely Save, etc.). Git is the canonical sync layer.
- **AI plugins from unknown vendors.** Vault contents are sensitive; only audited AI plugins (Copilot, Smart Connections) are acceptable.
- **Theme switchers, eye-candy plugins.** The vault is a working tool, not a showcase.

### 11.4 Plugin discipline rules

1. **Every plugin install is logged in `00_Vault-System/Plugin-Configuration-Notes.md`** with reason for install and date.
2. **Plugins are reviewed annually.** Remove plugins that haven't been used in 6+ months.
3. **No experimental plugins on team members' vaults.** Founder experiments on personal isolated vault first; team rollout only after validation.
4. **Plugin updates are pulled with caution.** Read changelog before updating any plugin that touches vault content (Git, Templater, Dataview).

---

## 12. PERSONA-TO-VAULT ROUTING

### 12.1 The routing principle

Each MindFleet persona pod, when operational, will retrieve its context from a defined subset of vault folders. The routing topology is designed *now* so that persona pods plug in cleanly *later*.

### 12.2 Universal context

**Every persona pod, regardless of function, retrieves from:**

- `01_Canonical/` (all foundational identity and architecture)
- `00_Vault-System/Vault-Master-Architecture-v1.0.md` (this document — to understand the vault structure)

This is the irreducible context every persona needs.

### 12.3 Function-specific routing

| Persona | Primary Folders (Direct Read) | Secondary Folders (As-Needed) |
|---|---|---|
| **masterpod** | `01_Canonical/*`, `02_Functions/01_Strategy-and-Capital/*`, `06_Research/_Briefings/*`, `07_Operations/Decision-Log/*` | All other function folders (cross-vertical visibility); `06_Research/*` for evidence retrieval |
| **researchpod** | `06_Research/*`, `02_Functions/02_Research-and-Intelligence/*` | `01_Canonical/*` for grounding; vertical folders for vertical-specific research |
| **ctopod** | `02_Functions/03_Engineering-and-Technology/*`, `03_Verticals/*/Product-Architecture/`, `03_Verticals/*/Technical-Standards/` | `01_Canonical/Architecture/*`, `04_Personas/03_ctopod/*` |
| **chropod** | `02_Functions/04_People-and-Education/*`, `05_People/*`, `03_Verticals/02_MindFleet-Academy/*` | Operational notes from `07_Operations/Founder-1-1s/`; researchpod outputs on HR trends |
| **cfopod** | `02_Functions/05_Finance-and-Capital-Operations/*` | Strategic narratives in `02_Functions/01_Strategy-and-Capital/Strategic-Narratives/`; cap-table-relevant content in `01_Canonical/Identity/Canonical-Facts*` |
| **salespod** | `02_Functions/06_Business-Sales-and-GTM/Sales-Operations/`, `03_Verticals/*/Commercial-Reference/` | researchpod customer intelligence; cfopod pricing context |
| **cmopod** | `02_Functions/06_Business-Sales-and-GTM/Marketing-Discipline/`, `01_Canonical/Frameworks/` (for brand positioning) | researchpod market intelligence |
| **pmopod** | `07_Operations/Project-Tracking/*`, `02_Functions/07_Operations-and-PMO/*` | All function folders for cross-vertical PM coordination |
| **legalpod** | `02_Functions/08_Legal-and-Governance/*`, `06_Research/02_Regulatory-Monitoring/*` | Contract templates in `08_Templates/`; HR Blueprint for employment law context |
| **supportpod** | `02_Functions/09_Customer-and-Product-Experience/Customer-Success/`, `03_Verticals/*/Operational-Playbooks/` | Customer intelligence in `06_Research/04_Customer-Intelligence/` |
| **designpod** | `02_Functions/09_Customer-and-Product-Experience/Product-Design-Discipline/`, `03_Verticals/*/Product-Architecture/` | Brand positioning in `01_Canonical/Frameworks/` |
| **ethicspod** | `01_Canonical/*`, `02_Functions/08_Legal-and-Governance/*`, regulatory monitoring | Cross-function ethical review context |
| **coopod (Thaarai)** | External-facing; minimal internal vault routing | N/A — operates against customer tenant context, not internal vault |

### 12.4 Routing implementation in MindFleet for Quintuple

When MindFleet for Quintuple is built (separate project), each persona pod's KB-routing logic will be implemented as:

1. A list of vault folders the persona has read access to
2. A retrieval ranking algorithm (semantic + recency + frontmatter-priority)
3. Frontmatter-priority tiers feed the `semantic + recency + frontmatter-priority` ranking: **Tier 1** — `living` and `locked` (authoritative canon; the recency component surfaces fresh `living` docs for state-of-record queries); **Tier 2** — `draft` (provisional, de-prioritised); **excluded by default** — `superseded`, `archived` (retrievable only on explicit decision-archaeology request).
4. Access control (Closed IP folders only retrievable by personas with explicit access grants — e.g., chropod and masterpod only for `05_People/*`)

This document captures the *topology*. The *implementation* is deferred to the MindFleet for Quintuple build.

### 12.5 Why route by folder, not by tag

Folder-based routing is preferred over tag-based routing because:

1. Folders enforce structure; tags drift
2. Folder access control is filesystem-native; tag access control requires custom logic
3. Folders survive vault migration; tags don't always
4. Persona context retrieval is faster with folder-scoped search

Tags supplement (used for cross-cutting concerns like `tags: [governance-first, locked, priority-p0]`) but do not replace folder-based routing.

---

## 13. IP CLASSIFICATION & ACCESS SCOPE

### 13.1 Three-tier IP classification

Per HR Foundation Blueprint v1.2 §12.8, every document is classified into one of three IP tiers. The vault structure aligns with this classification.

| Classification | Description | Folders That Default to This Classification |
|---|---|---|
| **Open IP** | Knowledge shared freely within Quintuple; non-sensitive; can be referenced in interviews, external communications with attribution, future open-sourcing | `01_Canonical/Architecture/` (architectural concepts), `08_Templates/`, parts of `02_Functions/*/` (general policies like Code of Conduct), parts of `06_Research/` (publishable intelligence summaries) |
| **Hybrid IP** | Sensitive but shared within Quintuple under confidentiality; team-internal only; never external without Founder approval | Most of `02_Functions/*/` (operating blueprints), `04_Personas/*/` (persona definitions), `03_Verticals/*/` (vertical-specific knowledge), `06_Research/` (most intelligence reports), `07_Operations/Decision-Log/` |
| **Closed IP** | Strictly confidential; access restricted to specific roles only; not shared with broader team | `05_People/*` (individual HR records), `01_Canonical/Identity/Canonical-Facts*` (cap table details), POSH-related materials, executed legal agreements, sensitive financial details |

### 13.2 Frontmatter declares classification

Every document declares its classification in YAML frontmatter:
```yaml
classification: Hybrid IP
```

This is **non-optional** for canonical documents.

### 13.3 Access control by role

| Role | Open IP | Hybrid IP | Closed IP |
|---|---|---|---|
| Founder | Full | Full | Full |
| Director — Education & People (Sharmila) | Full | Full | Full |
| Engineering Architect (Mano) | Full | Full read; write to ctopod folders | Read-only to relevant sections (his own HR records, technical architecture canonical facts); no access to other employees' HR records |
| L3 Builders (e.g., future People Lead) | Full | Full read across most folders; write to own function | Per-folder; chropod folders accessible to People Lead; no access to financial cap table or other employees' HR records |
| L4 Practitioners | Full | Read access to most folders; no write to canonical documents | None |
| L5 Scholars (interns) | Full | Read access to function-relevant folders only | None |
| External Members (POSH ICC External Member, future board observers) | Full to relevant scope | Per-engagement-scope | Per-engagement-scope |

### 13.4 Implementation note

Filesystem-level access control is not Obsidian-native. Implementation options at lock date:

1. **Team members clone only the parts of the repository they have access to.** Git submodules or sparse-checkout enable this — Closed IP folders live in a separate sub-repository with restricted GitHub access.
2. **For interim period (small team):** Honour-based access — team members are instructed not to navigate into Closed IP folders unless authorised. Frontmatter classification serves as a signal.
3. **Future state (with CHRO-Pod):** Access control becomes pod-mediated — team members query CHRO-Pod for chropod-relevant context rather than browsing `05_People/` directly.

At lock date, **Option 2 (honour-based)** is the operating model with **Option 1 (sub-repository)** planned for implementation within 90 days when more team members come online.

### 13.5 Audit logging

For Closed IP documents, every read and write is logged in `07_Operations/Audit-Log/` with date, person, action, and document. This is currently manual; CHRO-Pod eventually automates it.

---

## 14. MIGRATION PLAN FROM CURRENT STATE

### 14.1 The migration imperative

The vault at lock date is fragmented. Migration to the new structure happens in five phases over 30–90 days, with strict no-data-loss discipline and Git-checkpointed progress.

### 14.2 Phase 1 — Vault Skeleton Creation (Day 0, immediate)

**Owner:** Founder (manually)

**Actions:**
1. Create new local Obsidian vault on incoming MacBook Pro (tomorrow): `~/Documents/Quintuple-KB/`
2. Create all top-level folders per §5.1
3. Create all sub-folders per §6 specifications
4. Initialize Git repository: `git init`
5. Add `.gitignore` per §10.7
6. Create the initial commit: `meta(vault-system): initialize Quintuple-KB with canonical folder structure per Vault Master Architecture v1.0`
7. Push to private GitHub repository `quintuple-kb`

**Deliverable:** Empty but fully-structured vault ready to receive content.

**Time estimate:** 2 hours.

### 14.3 Phase 2 — Canonical Document Migration (Day 1–3)

**Owner:** Founder (with Sharmila for HR documents)

**Actions:**
1. Migrate the following existing canonical documents to `01_Canonical/`:
   - Canonical-Facts (rename to versioned form `canonical-facts-v2026-05.md`)
   - AG-Persona-Prompt-v2
   - 8-Layer-Architecture
   - I-equals-MC2
   - Autonomous-Enterprise
   - LCM-Architecture
   - Founder-Risk-Model
   - Emotional-Pattern-Index
   - AG's Second Brain (extract into multiple canonical documents per the Index structure)
2. Update YAML frontmatter on each per §8 standard
3. Re-establish wikilinks per §9
4. Place this Vault Master Architecture v1.0 in `00_Vault-System/`
5. Place HR Foundation Blueprint v1.2 in `02_Functions/04_People-and-Education/`
6. Commit each migration: `update(canonical): migrate <document-name> with v1.0 frontmatter standard applied`

**Deliverable:** All foundational canon in place. Vault is operational for canonical reference.

**Time estimate:** 1–2 days of focused work.

### 14.4 Phase 3 — Academy Vault Migration (Day 4–10)

**Owner:** Founder + Director — Education & People (Sharmila)

**Actions:**
1. Move the entire MindFleet Academy folder content to `03_Verticals/02_MindFleet-Academy/`
2. Reorganise into the sub-structure per §6.4 (Curriculum / Trainer Programme / Faculty Programme / College Partnerships / Capstone Pathways / Platform Specifications)
3. Update YAML frontmatter on every document
4. Extract Edu OS Reconnaissance Methodology to `06_Research/05_Edu-OS-Reconnaissance/`
5. Extract Series A IR Narrative to `02_Functions/01_Strategy-and-Capital/Strategic-Narratives/`
6. Re-establish all wikilinks (the Academy vault has dense internal cross-references)
7. Commit per migration batch

**Deliverable:** Academy vault fully integrated into the master structure with classification and cross-routing intact.

**Time estimate:** 5–7 days, can be done in parallel with other work.

### 14.5 Phase 4 — Notion → Obsidian Migration (Day 10–60)

**Owner:** Founder + Engineering Architect (Mano)

**Actions:**
1. Export Distributor OS KB from Notion as markdown bundle
2. Place in `03_Verticals/01_Distributor-OS/` per §6.4 sub-structure
3. Convert Notion-specific syntax (callouts, toggles, databases) to Obsidian-compatible markdown:
   - Notion callouts → markdown blockquotes with bold prefix
   - Notion toggles → markdown headers with content below
   - Notion databases → Dataview queries OR static markdown tables (depending on use case)
4. Add YAML frontmatter to every migrated document
5. Re-establish all internal cross-references as wikilinks
6. Verify completeness — every Notion page accounted for in vault
7. Commit per migration batch
8. **Notion workspace deprecation:** Once migration is complete and verified, the Notion Distributor OS KB is archived (read-only) for 90 days as a safety net, then deleted. The vault becomes the single source of truth.

**Deliverable:** Distributor OS KB fully migrated; Notion deprecated for canonical knowledge.

**Time estimate:** 30–60 days (depends on Notion KB size and Mano's bandwidth alongside engineering work).

### 14.6 Phase 5 — Existing Drafts and Scattered Documents (Day 30–90)

**Owner:** Distributed — Founder, Sharmila, Mano each own their domains

**Actions:**
1. Audit scattered documents in Google Drive that are canonical-grade and should migrate to vault
2. Identify documents currently held only in Claude project memories and externalise to vault
3. Migrate any other location where canonical knowledge resides
4. Vault Maintenance Log captures every migration with rationale

**Deliverable:** Vault is the unambiguous single source of truth for canonical Quintuple knowledge.

**Time estimate:** Ongoing, with substantial completion by Day 90.

### 14.7 Migration success criteria

The migration is complete when:

- [ ] All top-level folders exist per §5.1
- [ ] All foundational canonical documents are in `01_Canonical/` with v1.0-compliant frontmatter
- [ ] HR Foundation Blueprint v1.2 is in `02_Functions/04_People-and-Education/`
- [ ] MindFleet Academy vault is fully integrated under `03_Verticals/02_MindFleet-Academy/`
- [ ] Distributor OS KB is fully migrated from Notion
- [ ] Git repository is operational with all team members able to clone and contribute
- [ ] No active reference is being made to Notion for canonical knowledge
- [ ] Every document in the vault has compliant YAML frontmatter (verified by Dataview query)
- [ ] Maps of Content exist for at least `01_Canonical/`, `02_Functions/`, `03_Verticals/`, `06_Research/`

---

## 15. VAULT HYGIENE & DISCIPLINE

### 15.1 Daily discipline

| Action | Owner | When |
|---|---|---|
| Clear `_Inbox/` to canonical locations | Each user | End of working day |
| Commit changes to Git | Each user | End of working day OR at major section completion |
| Sync local vault with remote (`git pull` then resolve any conflicts) | Each user | Start of working day |

### 15.2 Weekly discipline

| Action | Owner | When |
|---|---|---|
| Review `_Inbox/` items older than 7 days; sort or archive | Each user | Weekly check-in |
| Verify Git push status (no uncommitted local changes lingering) | Founder + Sharmila | Weekly |
| Update Vault Maintenance Log if any structural changes were made | Whoever made the change | Weekly review |

### 15.3 Monthly discipline

| Action | Owner | When |
|---|---|---|
| Dataview query: documents missing required frontmatter fields → remediate | Founder | Monthly |
| Dataview query: documents not updated in 90+ days → review for staleness | Founder + Sharmila | Monthly |
| Dataview query: documents marked `status: draft` for 30+ days → either lock or archive | Document owner | Monthly |
| Review and update Canonical-Facts with current month's figures | Founder | Monthly (first week of month) |
| Backlink audit: are there orphaned documents with no incoming links? | Founder | Monthly |

### 15.4 Quarterly discipline

| Action | Owner | When |
|---|---|---|
| Full vault structure audit: every document is in the right folder per §6 | Founder + Sharmila | Quarterly |
| Plugin audit: remove unused plugins; review plugin updates | Founder | Quarterly |
| Archive review: are there documents in `09_Archive/` that should be permanently deleted? | Founder | Quarterly (very conservative — default to keep) |
| Access control review: is the role-based access matrix still accurate? | Founder + Sharmila | Quarterly |

### 15.5 Annual discipline

| Action | Owner | When |
|---|---|---|
| Vault Master Architecture review: is v1.0 still right or does it need v1.1 amendments? | Founder + Sharmila | Annually |
| Full backup verification: can the vault be fully restored from Git? | Founder + Mano | Annually |
| Fine-tuning corpus snapshot: tag the vault state used for any LLM training | Founder | At each fine-tuning event |

### 15.6 The hygiene principle

**A vault rots without discipline.** Documents drift, links break, frontmatter goes stale, the inbox fills. Hygiene is not optional; it is the work of preserving the institutional memory layer.

Hygiene effort is bounded: ~15 minutes per day, ~1 hour per week, ~2 hours per month. Total: under 5% of working time. This is the price of compounding intelligence.

---

## 16. DOCUMENT AUTHORING SEQUENCE

### 16.1 Post-Vault-Master authoring order

With Vault Master Architecture v1.0 locked, the next authoring priorities are the function blueprints. Order:

| Order | Document | Function | Persona Track | Why this order |
|---|---|---|---|---|
| 0 | HR Foundation Blueprint v1.2 | People & Education | chropod | ✅ Already locked |
| 1 | Strategy & Capital Blueprint v1.0 | Strategy & Capital | masterpod | Meta-blueprint; every other function references strategic direction |
| 2 | Research & Intelligence Blueprint v1.0 | Research & Intelligence | researchpod | Intelligence layer that feeds every downstream blueprint with current-trend evidence |
| 3 | Engineering & Technology Blueprint v1.0 | Engineering & Technology | ctopod | Build velocity; Mano-led; constructs every other persona pod |
| 4 | Finance & Capital Operations Blueprint v1.0 | Finance | cfopod | Investor-readiness; Series A preparation |
| 5 | Business / Sales / GTM Blueprint v1.0 | Business / Sales / GTM | salespod + cmopod | CBO operating framework once active |
| 6 | Operations & PMO Blueprint v1.0 | Operations & PMO | pmopod | Multi-vertical coordination at scale |
| 7 | Legal & Governance Blueprint v1.0 | Legal & Governance | legalpod | Series A trigger |
| 8 | Customer & Product Experience Blueprint v1.0 | Customer & Product Experience | supportpod + designpod | 15–25 client trigger |

### 16.2 In parallel — Persona Charters

While function blueprints are being authored, persona charter authoring proceeds in parallel:

- masterpod Scope v1.0 — alongside Strategy Blueprint
- researchpod Scope v1.0 — alongside Research Blueprint
- ctopod Scope v1.0 — alongside Engineering Blueprint
- chropod Scope v1.0 — derived from HR Blueprint v1.2
- And so on

### 16.3 In parallel — P0 HR Items per HR Blueprint v1.2

Independent of function blueprint authoring, the HR Blueprint v1.2's P0 items continue:

- POSH Policy v1.0 — within 30 days
- Code of Conduct v1.0 — within 30 days
- Offer Letter Templates (5 layer-specific) — within 30 days
- POSH ICC External Member identification — within 30 days
- Statutory compliance audit — within 30 days

### 16.4 Authoring discipline

Every blueprint follows the HR Foundation Blueprint v1.2 template:

1. Foundational premise
2. Operating reality at lock date
3. Function architecture
4. Mapping to Quintuple Five layers and persona tracks
5. Operational framework (rules, processes, gates)
6. Document hierarchy and child documents to be authored
7. Version control and amendment protocol
8. Appendices (changelog, open items, glossary)

The template lives in `08_Templates/Function-Blueprint-Template.md` once instantiated post-migration.

---

## 17. WORKED EXAMPLES

### 17.1 Example 1 — Where does the POSH Policy v1.0 live?

The POSH Policy is a P0 child document of the HR Foundation Blueprint v1.2.

**Filename:** `posh-policy-v1.0.md`

**Vault location:** `02_Functions/04_People-and-Education/HR-Policies/posh-policy-v1.0.md`

**YAML frontmatter:**
```yaml
---
title: Quintuple POSH Policy
type: policy
status: locked
canon_version: v1.0
last_updated: 2026-06-XX
owner: Director — Education & People (Sharmila) + Founder (Anand Ganesan)
parent_document:
  - "[[HR-Foundation-Blueprint-v1.2]]"
classification: Hybrid IP
priority: P0
persona_routing:
  - chropod
  - legalpod
related:
  - "[[HR-Foundation-Blueprint-v1.2]]"
  - "[[Code-of-Conduct-v1.0]]"
  - "[[ICC-Charter]]"
vault_path: Quintuple-KB/02_Functions/04_People-and-Education/HR-Policies/posh-policy-v1.0.md
tags: [hr, posh, policy, statutory, locked, p0]
---
```

**Wikilinks established:**
- From HR Blueprint §15.5: `[[POSH-Policy-v1.0]]` appears multiple times
- From this POSH Policy to HR Blueprint: `[[HR-Foundation-Blueprint-v1.2#15.5 POSH Policy]]`
- Code of Conduct will cross-link from §15 sections that reference POSH

**Persona routing:**
- chropod retrieves this document when operating on harassment-related cases
- legalpod retrieves this document for regulatory compliance review
- masterpod retrieves it when responding to any strategic question about Quintuple's compliance posture

### 17.2 Example 2 — Where does a Founder strategic decision get logged?

Suppose Founder makes a strategic decision: "Quintuple will NOT pursue Logistics OS in 2026; deferred to Q1 2027 post-Series A."

**Filename:** `2026-05-22_decision_logistics-os-deferral-to-q1-2027.md`

**Vault location:** `07_Operations/Decision-Log/2026/Q2/2026-05-22_decision_logistics-os-deferral-to-q1-2027.md`

**YAML frontmatter:**
```yaml
---
type: decision-log
date: 2026-05-22
decision_owner: Founder
classification: Hybrid IP
persona_routing:
  - masterpod
  - cfopod
  - salespod
  - pmopod
related:
  - "[[Canonical-Facts-v2026-05]]"
  - "[[Strategy-and-Capital-Blueprint-v1.0]]"  # If exists
  - "[[Series-A-IR-Narrative]]"
tags: [decision, strategic, vertical-sequencing, logistics-os, defer]
---
```

**Cross-linking back from canon:**
- Canonical-Facts v2026-05 references this decision in its vertical roster section: "Logistics OS — deferred to Q1 2027 per [[2026-05-22_decision_logistics-os-deferral-to-q1-2027]]"

**Persona routing:**
- masterpod retrieves it when reasoning about Quintuple's vertical roadmap
- cfopod retrieves it when projecting burn and capital allocation
- salespod retrieves it when prospects ask about Logistics OS timing
- pmopod retrieves it when planning vertical activation sequencing

### 17.3 Example 3 — How does a researchpod intelligence briefing land in the vault?

Suppose researchpod produces a monthly briefing on Indian AI governance regulatory developments.

**Filename:** `2026-05-31_briefing_india-ai-governance-regulatory-monthly.md`

**Vault location:** `06_Research/_Briefings/Monthly-Founder-Briefings/2026-05-31_briefing_india-ai-governance-regulatory-monthly.md`

**YAML frontmatter:**
```yaml
---
title: India AI Governance Regulatory Update — May 2026
type: research-briefing
date: 2026-05-31
briefing_cadence: monthly
classification: Hybrid IP
owner: researchpod operative (Founder until first hire)
persona_routing:
  - masterpod
  - legalpod
  - cfopod
related:
  - "[[Research-and-Intelligence-Blueprint-v1.0]]"
  - "[[India-AI-Governance-Index]]"  # The standing index
tags: [research, regulatory, india, ai-governance, briefing, monthly]
---
```

**Cross-linking:**
- This briefing is referenced from the standing `06_Research/02_Regulatory-Monitoring/India-AI-Governance/Index.md`
- masterpod's monthly strategic review pulls all `briefing_cadence: monthly` documents via Dataview

### 17.4 Example 4 — How does an employee's role charter live in the vault?

Suppose Mano's Role Charter v1.0 is being authored.

**Filename:** `mano-role-charter-v1.0.md`

**Vault location:** `05_People/Builders/Mano/mano-role-charter-v1.0.md`

**YAML frontmatter:**
```yaml
---
title: Mano — Engineering Architect — Role Charter
type: role-charter
status: locked
canon_version: v1.0
last_updated: 2026-06-XX
owner: Founder + Director — Education & People (Sharmila)
subject: Manoprathaban S
parent_document:
  - "[[HR-Foundation-Blueprint-v1.2]]"
  - "[[Engineering-and-Technology-Blueprint-v1.0]]"
classification: Closed IP
persona_routing:
  - chropod
related:
  - "[[HR-Foundation-Blueprint-v1.2#6.3 Builders Layer]]"
  - "[[Persona-Charter-ctopod-v1.0]]"
  - "[[mano-kra-h1-2026]]"  # Once authored
vault_path: Quintuple-KB/05_People/Builders/Mano/mano-role-charter-v1.0.md
tags: [role-charter, individual, mano, l3, builder, ctopod, closed-ip]
---
```

**Access control:** Closed IP. Read access for: Founder, Sharmila, Mano himself. Write access for: Founder, Sharmila.

**Persona routing:** Only chropod accesses Mano's role charter directly. Other personas access it via chropod-mediated retrieval (when MindFleet for Quintuple operationalises persona-to-persona protocols).

---

## 18. VERSION CONTROL & AMENDMENT PROTOCOL

### 18.1 Current version

Authoritative version, status, and lock date are declared in the YAML frontmatter (`version:`, `status:`, `last_updated:`) and Appendix A (Changelog). Prose hardcoding of version numbers in this section is prohibited — it creates drift each time the document is amended. Consult frontmatter as the single version source of truth.

### 18.2 Amendment triggers

The Vault Master Architecture is amended when:

| Trigger | Type | Impact |
|---|---|---|
| New top-level folder addition (e.g., a 10th major axis emerges) | Structural | Major revision; v1.x or v2.0 depending on scope |
| Material change to YAML frontmatter standard | Structural | Cascade through all canonical documents to update |
| Material change to file naming conventions | Structural | Mass rename event; new filenames committed in batch |
| Material change to persona-to-vault routing | Structural | Affects MindFleet for Quintuple architecture decisions |
| Tool migration (e.g., Obsidian → alternative tool) | Foundational | Triggers v2.0 with full Migration Plan |
| Folder reorganisation within a major folder | Minor | Update affected folder spec in §6 only |
| New plugin added to baseline | Minor | Update §11 only |
| New role added to access control matrix | Structural | Update §13 only |

### 18.3 Amendment authority

| Amendment Type | Approval Required |
|---|---|
| Minor (typos, clarifications, plugin additions) | Founder OR Director — Education & People (either can amend) |
| Structural (new folders, frontmatter changes, naming convention changes) | Founder + Director — Education & People (joint) |
| Foundational (tool migration, top-level architecture revision) | Founder + Co-Founder (once active) + (post-Series A) Board notification |

### 18.4 Version increment protocol

| Increment | Trigger |
|---|---|
| v1.x (e.g., v1.1, v1.2) | Minor and structural amendments — operational updates |
| v2.0 | Foundational revision (tool migration, top-level architecture restructure) |
| v3.0 | Reserved for the post-MindFleet-for-Quintuple state where vault structure adapts to persona-pod-mediated access |

### 18.5 Amendment audit trail

Every amendment is logged in Appendix A (Changelog) of the new version and committed to Git with a clear `meta(vault-system):` commit message. The previous version is moved to `09_Archive/Superseded-Versions/` with the supersession date appended to the filename.

---

## APPENDIX A — CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| **v1.2.4** | **2026-09-17** | §8.1: added `legal-instrument` to type enum — formalizes usage introduced by legalpod's P0-1 ingest (Incorporation Certificate, PAN, TAN, MOA, AOA, INC-20A, Founder DSC, Rental Agreement; commit d9a6f6c). Authority: Founder (Anand Ganesan) — SOLO-APPROVED as minor/clarification, consistent with v1.2.2/v1.2.1 precedent. **Follow-up retag:** the 8 ingested records currently declare `type: registry` — retag to `legal-instrument` scheduled as a follow-up (CORRECTION-003), not applied in this amendment. | Founder (Anand Ganesan) |
| **v1.2.3** | **2026-09-16** | BATCH 1 — mechanical Akram-reference removal (fictional pre-governance name per D-2026-08-21/D-2026-08-28). Changelog-only; no version bump. §11 folder diagram: removed `Akram/` subfolder placeholder line. §9.2 access matrix: removed "Co-Founder (Akram, once executed)" row. §13 GTM Blueprint description: "Akram's operating framework once CBO active" → "CBO operating framework once active". | Founder (Anand Ganesan) |
| **v1.2.3** | **2026-08-11** | §10.7: codified vault-native file formats — Markdown-native content; PDF/DOCX/PPTX/EPUB never committed (transcribe to `.md`); structured data (CSV/JSON/`.xlsx`-with-pipeline) vault-native where a defined system consumes it; LinkedIn Analytics hybrid store named as precedent. Enforced at `.gitignore`; follows c79024a (EPUB relocation). Authority: Founder (Anand Ganesan) — SOLO-APPROVED as minor/clarification; §18.3 joint-authority deviation logged (Director Education & People co-sign deferred). | Founder (Anand Ganesan) |
| **v1.2.2** | **2026-08-08** | Added `vertical-adr` to §8.1 type enum — formalizes existing consistent usage across Edu-OS's 6 ADR files (P001–P006). Authority: masterpod. | masterpod |
| **v1.2.1** | **2026-08-08** | Added `session-recap`, `narrative` to §8.1 type enum; locked status enum as exhaustive with explicit precedent-does-not-create-canon clause. Authority: masterpod. | masterpod |
| **v1.2** | **2026-06-01** | §8.2: added `agent_scope` optional field, closed enum `tutor | internal-exclude`. Semantics: `tutor` = included in Academy Tutor RAG index at index-build time; `internal-exclude` = physically excluded at index-build (not query-time); absent = `internal-exclude` (fail-safe default). §8.6: `agent_scope` added to controlled-vocabulary list. Ownership layering: VMA owns the value enum; CAS §9 RF-004 + AI-ML-Infra §3.4 own pipeline enforcement. §18.1: de-hardcoded version reference (drift fix). Authority: Founder (Anand Ganesan) — SOLO-APPROVED; §18.3 joint-authority deviation logged (Director Education & People co-sign deferred to role formalisation). Closes GAP-02 (Step-3.0 recon). | Founder (Anand Ganesan) |
| **v1.1** | **2026-05-27** | Per [[Vault-Architecture-ADR-v1.0]]: status enum → 5 states + mutability modifier; type enum → curated controlled vocabulary; controlled-vocabulary governance rule (§8.6); two-corpus rule (§8.4); retrieval tiers (§12.4); Vertical × Function → Persona model (Principle 7). v1.0 superseded to archive. | Founder (Anand Ganesan) |
| **v1.0** | **2026-05-20** | **Initial canonical version. Establishes top-level folder hierarchy (11 folders, numerically prefixed), folder-by-folder specifications, file naming conventions (kebab-case, version-suffixed), YAML frontmatter standard (mandatory + optional fields), cross-link discipline (wikilinks, MoCs), Git workflow (private repo, conventional commits, feature branches for blueprint authoring), plugin baseline (Obsidian Git, Dataview, Templater, Excalidraw, Tag Wrangler, Smart Connections), persona-to-vault routing topology for all 13 personas, IP classification three-tier (Open/Hybrid/Closed) with role-based access matrix, five-phase migration plan from current scattered state (skeleton creation → canonical migration → Academy migration → Notion migration → scattered documents migration), vault hygiene rituals (daily/weekly/monthly/quarterly/annual), document authoring sequence post-Vault-Master (Strategy → Research → Engineering → Finance → Sales/GTM → Operations → Legal → CX), and four worked examples covering POSH Policy placement, Founder decision logging, researchpod briefing routing, and individual Role Charter access control. Designed as the structural parent of every subsequent document in the Quintuple-KB.** | Founder (Anand Ganesan) + Director — Education & People (Sharmila) — co-authored with the AI architecture function (Claude) operating as the cognitive layer of Quintuple's vault design |

---

## APPENDIX B — OPEN ITEMS FOR FUTURE RESOLUTION

The following items are explicitly deferred at lock date and require future resolution:

### P0 — within 30 days of v1.0 lock

1. **Vault skeleton creation on new MacBook Pro** (per §14.2) — Founder, immediate upon hardware availability.
2. **Canonical document migration to `01_Canonical/`** (per §14.3) — Founder, within first week of vault initialisation.
3. **HR Foundation Blueprint v1.2 placement in `02_Functions/04_People-and-Education/`** with v1.0-compliant frontmatter — Founder + Sharmila.
4. **GitHub private repository creation** (`quintuple-kb`) and initial push — Founder + Mano (technical setup).
5. **Plugin baseline installation** (Obsidian Git, Dataview, Templater, Excalidraw, Tag Wrangler, Smart Connections) — Founder.

### P0 — within 60 days

6. **MindFleet Academy vault migration to `03_Verticals/02_MindFleet-Academy/`** (per §14.4) — Founder + Sharmila.
7. **Maps of Content (MoCs) authored for major folders** — Founder.
8. **Templates instantiated in `08_Templates/`** — Founder, drawing from HR Blueprint v1.2 as the function-blueprint template reference.

### P1 — within 90 days

9. **Distributor OS KB migration from Notion to `03_Verticals/01_Distributor-OS/`** (per §14.5) — Founder + Mano.
10. **Access control sub-repository architecture for Closed IP folders** (per §13.4 Option 1) — Founder + Mano.
11. **Vault Maintenance Log initiated** in `00_Vault-System/` — Founder.

### P2 — within 6 months

12. **AG's Second Brain externalisation** — extract into canonical documents under `01_Canonical/Identity/`; current state is "needs updating" per Founder.
13. **Git pre-commit hooks for frontmatter validation** — Mano, as part of engineering automation work.
14. **Persona-pod-mediated access control transition planning** — bridge from current honour-based access (Option 2) to CHRO-Pod-mediated access (future state per §13.4).

### Strategic / structural (gate-triggered)

15. **Sub-repository split for Closed IP folders** — at first non-Founder/Sharmila hire who needs vault access.
16. **CHRO-Pod operationalisation** — at internal MindFleet build operational readiness.
17. **Fine-tuning corpus snapshot mechanism** — at first local LLM fine-tuning event (target hardware availability + model selection lock).

---

## APPENDIX C — VOCABULARY GLOSSARY

Vault-specific terms used in this document, for reference:

| Term | Definition |
|---|---|
| **Quintuple-KB** | The complete knowledge base of Quintuple Technology Pvt Ltd. The single canonical vault. |
| **Canonical document** | A document whose state at any point in time is the authoritative truth for what it covers. Has version-locked frontmatter discipline. |
| **Function blueprint** | A top-level operating canon for one of Quintuple's nine functions (Strategy, Research, Engineering, People/Education, Finance, Sales/GTM, Operations/PMO, Legal/Governance, Customer/Product Experience). HR Foundation Blueprint v1.2 is the template. |
| **Persona pod** | One of 13 MindFleet personas (masterpod, researchpod, ctopod, chropod, cfopod, salespod, cmopod, pmopod, legalpod, supportpod, designpod, ethicspod, coopod/Thaarai). Each has a defined vault context territory. |
| **YAML frontmatter** | The machine-readable metadata block at the top of every canonical markdown document, between `---` delimiters. |
| **Wikilink** | Obsidian's internal link syntax `[[Document-Name]]`. The only mechanism for vault-internal cross-references. |
| **Map of Content (MoC)** | A curated navigation document for a major folder, listing key documents with one-line descriptions. |
| **Frontmatter** | Shorthand for YAML frontmatter. |
| **Dataview** | The Obsidian plugin that enables SQL-like queries over YAML frontmatter fields. |
| **Persona routing** | The topology defining which persona pods retrieve context from which vault folders. Designed in this document; implemented in MindFleet for Quintuple build. |
| **IP Classification** | Three-tier (Open / Hybrid / Closed) per HR Blueprint §12.8. Determines who can access which folders. |
| **Vault hygiene** | The set of daily, weekly, monthly, quarterly, and annual disciplines that prevent vault decay. |
| **Migration** | The five-phase plan to consolidate Quintuple's currently scattered institutional knowledge into the structured Quintuple-KB. |
| **Lock** | The state of a canonical document when its current version is the authoritative reference. Indicated by `status: locked` in frontmatter and the version number in filename. |
| **Supersession** | The act of replacing a locked document with a new version. Old version moves to `09_Archive/Superseded-Versions/`. |

---

## APPENDIX D — REFERENCE TEMPLATES

The following templates land in `08_Templates/` post-migration and exemplify the standards defined in this document.

### D.1 Canonical Document Template

```markdown
---
title: [Document Title]
type: canonical-document
status: draft
last_updated: YYYY-MM-DD
owner: [Role or Person]
classification: [Open IP | Hybrid IP | Closed IP]
priority: [P0-foundational | P0 | P1 | P2]
persona_routing:
  - [persona-name]
related:
  - "[[Related-Document]]"
vault_path: Quintuple-KB/[path-to-file]
tags: [tag1, tag2, tag3]
---

# [Document Title]

> [One-sentence purpose statement]

## Table of Contents

1. [Section 1](#1-section-1)
2. [Section 2](#2-section-2)

---

## 1. SECTION 1

[Content]

---

## APPENDIX A — CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | YYYY-MM-DD | Initial authoring | [Author] |
```

### D.2 Decision Log Template

```markdown
---
type: decision-log
date: YYYY-MM-DD
decision_owner: [Role]
classification: [Open IP | Hybrid IP | Closed IP]
persona_routing:
  - [persona-name]
related:
  - "[[Related-Document]]"
tags: [decision, tags]
---

# Decision: [Short Title]

**Date:** YYYY-MM-DD
**Decision owner:** [Role]
**Context:** [Why this decision was needed]
**Decision:** [What was decided]
**Alternatives considered:** [What else was on the table]
**Rationale:** [Why this option won]
**Impact:** [What this changes]
**Reversibility:** [How hard is this to undo if wrong]
**Review trigger:** [When to revisit]
```

### D.3 Research Briefing Template

```markdown
---
title: [Briefing Title]
type: research-briefing
date: YYYY-MM-DD
briefing_cadence: [monthly | quarterly | ad-hoc]
classification: Hybrid IP
owner: researchpod operative
persona_routing:
  - masterpod
  - [other-relevant-personas]
related:
  - "[[Standing-Index-Document]]"
tags: [research, area, briefing]
---

# [Briefing Title]

## Executive Summary

[3–5 sentences: what changed, what matters, what to do]

## Key Findings

1. [Finding with source citation]
2. [Finding with source citation]

## Implications for Quintuple

[How does this affect Quintuple's architecture, GTM, or strategic posture?]

## Recommended Actions

[Specific, time-bound recommendations]

## Sources

[Linked sources, both web and academic]
```

---

**End of Quintuple Vault Master Architecture v1.0.**

**Status:** LOCKED. The single canonical document defining the structural spine of Quintuple-KB.

**Vault path (target):** `Quintuple-KB/00_Vault-System/Vault-Master-Architecture-v1.0.md`

**Critical action items exiting v1.0 lock (P0 within 30 days):**

1. **Vault skeleton creation on MacBook Pro** (tomorrow upon hardware availability)
2. **Canonical document migration to `01_Canonical/`** with v1.0 frontmatter applied
3. **HR Foundation Blueprint v1.2 placement** in `02_Functions/04_People-and-Education/`
4. **GitHub private repository (`quintuple-kb`) setup** with initial push
5. **Plugin baseline installation** (Obsidian Git, Dataview, Templater, Excalidraw, Tag Wrangler, Smart Connections)

**Next document to author:** Per the locked authoring sequence in §16.1, the next blueprint is **Strategy & Capital Blueprint v1.0** (masterpod's operating canon), to be authored in the new MindFleet for Quintuple project once Founder establishes that workspace.

---

*This Vault Master Architecture was authored on May 20, 2026 as the structural parent of every subsequent document in the Quintuple-KB. It defines where things go, how they are named, how they connect, and how they survive over a 10-year horizon. It is the single canonical authority on vault structure. When any structural question arises about the vault, this document is the answer.*
