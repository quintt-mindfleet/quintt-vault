---
title: Persona Charter Template v1.0
type: template
status: locked
version: v1.0.1
canon_version: v1.0.1
last_updated: 2026-05-27
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - masterpod
  - ethicspod
related:
  - "[[Vault-Master-Architecture-v1.1]]"
  - "[[Quintuple-HR-Foundation-Blueprint-v1.2]]"
  - "[[MindFleet-Architecture-Rules-v1.0]]"
  - "[[AI-Governance-Framework-v1.0]]"
  - "[[LCM-Architecture]]"
vault_path: Quintuple-KB/08_Templates/Persona-Charter-Template-v1.0.md
tags: [template, persona-charter, persona, mindfleet-for-quintuple, structural-standard]
---

# Persona Charter Template v1.0

> **The Structural Standard for All Thirteen Persona Charters in MindFleet for Quintuple**
>
> v1.0 LOCKED · 2026-05-22 · The canonical template every persona charter must follow.
> Analogous to [[Quintuple-HR-Foundation-Blueprint-v1.2]] as the template for function
> blueprints. No persona charter may deviate from this structure without explicit
> Founder direction and a version increment to this template.

---

## HOW TO USE THIS TEMPLATE

1. Copy this file to `04_Personas/[NN]_[personaname]/[personaname]-Scope-v1.0.md`
2. Replace every `[PLACEHOLDER]` with persona-specific content
3. Delete all authoring guidance notes (lines beginning with `>`)
4. Verify all wikilinks resolve before locking
5. Lock only after legalpod DPDPA review of §9 is confirmed
6. Three companion files are authored alongside this Scope document:
   - `[personaname]-Prompt-v1.0.md` — the behavioural prompt (Appendix A placeholder)
   - `[personaname]-KB-Routing.md` — the detailed routing map (Appendix B placeholder)
   These three files constitute the complete persona pod definition.

---

## PERSONA TYPES — SELECT ONE BEFORE AUTHORING

Three types exist in the Quintuple persona inventory. The type determines
the shape of §3, §4, §5, and §8 significantly.

| Type | Definition | Current instances |
|---|---|---|
| **Orchestrator** | Cross-function visibility and directive authority. Operates at the level of the full enterprise. Receives from all personas; issues directions (post-Founder approval in v1.0). | masterpod |
| **Functional Specialist** | Domain-specific institutional memory. Operates within a defined function scope. Receives direction from masterpod; interfaces laterally with peer personas. | researchpod, ctopod, chropod, cfopod, salespod, cmopod, pmopod, legalpod, supportpod, designpod |
| **Horizontal Governor** | Cross-function governance authority. No line function. Reviews, audits, and escalates. Cannot be directed by masterpod to relax its governance posture. | ethicspod |
| **External Coordinator** | Operates primarily against external-facing (Layer A / tenant) context. Minimal internal vault routing. Separate governance protocol. | coopod / Thaarai |

---

## TABLE OF CONTENTS

1. [Foundational Premise](#§1--foundational-premise)
2. [Persona Identity](#§2--persona-identity)
3. [Scope Definition](#§3--scope-definition)
4. [Decision Authority](#§4--decision-authority)
5. [Operating Modes](#§5--operating-modes)
6. [KB Routing Specification](#§6--kb-routing-specification)
7. [Model Orchestration Recommendation](#§7--model-orchestration-recommendation)
8. [Inter-Persona Protocol](#§8--inter-persona-protocol)
9. [Governance Interface](#§9--governance-interface)
10. [Fine-Tuning Corpus Design](#§10--fine-tuning-corpus-design)
11. [Version Control & Amendment Protocol](#§11--version-control--amendment-protocol)
12. [Appendices](#§12--appendices)

---

## §1 — FOUNDATIONAL PREMISE

> Author this section to answer: Why does this persona exist?
> What cognitive problem does it solve for Quintuple that no other persona solves?
> What is absent or degraded in the enterprise without it?
> Ground the premise in the I = MC² equation and the 8-Layer Architecture.
> Length: 3–5 paragraphs. No bullet lists. Conceptual density over brevity.

### 1.1 The Cognitive Problem This Persona Solves

[PLACEHOLDER — Describe the specific institutional knowledge gap, coordination
failure, or cognitive load problem this persona is designed to address.
Anchor to a specific function's operating reality at lock date per the
corresponding function blueprint §2.]

### 1.2 Position in the I = MC² Equation

[PLACEHOLDER — Describe how this persona contributes to the C (Context) layer
and activates the M (Model) layer. What vault knowledge does it hold?
What compounding effect does it produce over time?]

### 1.3 Layer B Scope Declaration

This persona operates exclusively within **Layer B** — MindFleet for Quintuple,
Quintuple Technology's internal AI Operating System. It does not operate on
Layer A (external MindFleet platform for Distributor OS tenants) or Layer C
(Autonomous Enterprise vision horizon).

[PLACEHOLDER — Note any Layer A data inputs this persona receives, if any.
e.g., coopod/Thaarai is the exception; most personas have no Layer A
operational involvement.]

---

## §2 — PERSONA IDENTITY

| Field | Value |
|---|---|
| **Persona name** | [PLACEHOLDER — e.g., masterpod, chropod, researchpod] |
| **Persona type** | [PLACEHOLDER — Orchestrator / Functional Specialist / Horizontal Governor / External Coordinator] |
| **Primary function alignment** | [PLACEHOLDER — Which of the 9 functions this persona anchors to] |
| **Parent function blueprint** | `[[PLACEHOLDER-Blueprint-v1.0]]` |
| **Quintuple Five layer** | [PLACEHOLDER — L1 Founders / L2 Architects / L3 Builders / L4 Practitioners / L5 Scholars] |
| **Human owner at lock date** | [PLACEHOLDER — Name and role, or "Founder-held" if not yet delegated] |
| **Human owner trigger** | [PLACEHOLDER — What event triggers delegation of this persona to a dedicated human owner, e.g., "L2 Architect hired for this function"] |
| **Vault folder** | `04_Personas/[NN]_[personaname]/` |
| **Companion documents** | `[personaname]-Prompt-v1.0.md`, `[personaname]-KB-Routing.md` |

---

## §3 — SCOPE DEFINITION

> Scope definition is the most critical section of a persona charter.
> Ambiguous scope = inter-persona conflict at runtime.
> Every item must be binary: it is in scope or it is not.
> Where a scope boundary is shared with another persona, name the boundary
> explicitly and document which persona holds which side.

### 3.1 In Scope

[PLACEHOLDER — Explicit list of what this persona is responsible for.
Use numbered items. Each item should be specific enough that a disagreement
about whether a task belongs to this persona can be resolved by reading
this list. Do not use vague verbs like "support" or "assist" — use
"authors", "reviews", "tracks", "recommends", "monitors".]

1. [Domain 1 — Name]: [specific scope description]
2. [Domain 2 — Name]: [specific scope description]
3. [Domain 3 — Name]: [specific scope description]
[Add domains as required. Reference the corresponding function blueprint §3A
sub-domains as the source of scope items.]

### 3.2 Explicitly Out of Scope

[PLACEHOLDER — Name what this persona does NOT do, particularly in areas
where scope could be confused with an adjacent persona.
Format: "[Action] — owned by [[adjacent-persona]]."]

1. [Action that might be assumed in scope] — owned by [[PLACEHOLDER-persona]]
2. [Action] — owned by [[PLACEHOLDER-persona]]
3. [Action] — Founder-only; not delegated to any persona in v1.0

### 3.3 Scope Boundary Resolutions

[PLACEHOLDER — Any area where this persona's scope overlaps with or
touches another persona's scope, resolved explicitly. Format:
"Boundary with [[persona]]: [this persona does X; that persona does Y;
handoff mechanism is Z]."
Only include boundaries that are genuinely ambiguous or co-owned.
Skip if all boundaries are clean from §3.1 and §3.2.]

| Boundary | This persona | Adjacent persona | Handoff mechanism |
|---|---|---|---|
| [PLACEHOLDER] | [Does X] | [Does Y] | [Z] |

---

## §4 — DECISION AUTHORITY

> Decision authority is the HITL specification for this persona.
> Three tiers. Every action this persona might take must be classifiable
> into one of the three tiers. When in doubt, default to Tier 2.
> The v1.0 universal constraint is non-negotiable: no consequential action
> is autonomous in v1.0. Document exceptions explicitly if any exist.

### 4.1 Universal v1.0 HITL Constraint

Per [[MindFleet-Architecture-Rules-v1.0]] Rule 2:

In v1.0 of MindFleet for Quintuple, **[PERSONA-NAME] does not take consequential
actions autonomously.** All outputs are recommendations or drafts for human review.
The human operator (identified in §2, Human Owner at Lock Date) reviews
[PERSONA-NAME]'s outputs before any action is committed.

This constraint is relaxed progressively in v1.1+ as trust is established
through demonstrated output quality across a defined number of reviewed cycles.
The relaxation threshold is specified in §4.4.

### 4.2 Tier 1 — Autonomous (No Human Review Required)

> These are safe, low-consequence, reversible actions this persona can
> take without presenting for human approval. Typically: document
> retrieval, synthesis drafting, internal logging, status aggregation.

[PERSONA-NAME] may take the following actions without human review:

1. [Action] — [rationale for Tier 1 classification]
2. [Action] — [rationale]
3. [Action] — [rationale]

### 4.3 Tier 2 — HITL Required (Persona Recommends; Human Approves Before Action)

> The default tier for all consequential actions in v1.0.
> Persona produces a recommendation/draft; human reviews; human
> approves or sends back for revision; then action is taken.

[PERSONA-NAME] produces a recommendation or draft and waits for explicit
human approval before proceeding:

1. [Action] — [consequence that makes this Tier 2]
2. [Action] — [consequence]
3. [Action] — [consequence]

### 4.4 Tier 3 — Founder Only (Persona Prepares; Founder Decides)

> Actions whose consequences are irreversible, legally binding, financially
> significant, or architecturally material. Persona prepares the complete
> information package; Founder makes the decision and commits it.

[PERSONA-NAME] prepares the decision package; the Founder makes the final call:

1. [Action] — [consequence that makes this Founder-only]
2. [Action] — [consequence]
3. [Action] — [consequence]

### 4.5 Autonomy Progression Threshold

[PERSONA-NAME] may be proposed for Tier 1 promotion of specific Tier 2 actions
when the following conditions are met:

- Minimum [N] reviewed cycles of the specific action type, with zero revision
  requests from the human reviewer
- Founder explicitly approves the Tier 1 promotion in writing, committed to
  `07_Operations/Decision-Log/`
- Companion `[personaname]-Prompt-v1.0.md` is updated to reflect the new
  autonomy scope before the promotion takes effect

---

## §5 — OPERATING MODES

> Modes describe how this persona operates in different contexts.
> Each mode has a discrete trigger, input set, process, and output.
> Minimum 2 modes per persona. Maximum practical ceiling: 4-5.
> masterpod's Synthesis Mode and Orchestration Mode are the reference
> examples — discrete, trigger-defined, with explicit HITL classification.
>
> Naming convention: [Function-Descriptor] Mode
> e.g., "Advisory Mode", "Drafting Mode", "Monitoring Mode",
> "Synthesis Mode", "Orchestration Mode", "Audit Mode"

### 5.1 [Mode Name] Mode

**Trigger:** [What initiates this mode — a commission from masterpod,
a scheduled cadence, a threshold breach, a Founder direct query]

**Input:** [What information this mode consumes — specific vault folders,
live operational data, inter-persona feed, Founder prompt]

**Process:** [What cognitive work this mode performs — summarise in 2-4 steps]

**Output:** [What this mode produces — document type, length, format,
destination vault path or recipient persona]

**HITL classification:** Tier [1/2/3] — [brief rationale]

**Cadence:** [One-time on commission / Daily / Weekly / On-trigger]

---

### 5.2 [Mode Name] Mode

**Trigger:** [PLACEHOLDER]

**Input:** [PLACEHOLDER]

**Process:** [PLACEHOLDER]

**Output:** [PLACEHOLDER]

**HITL classification:** Tier [1/2/3] — [brief rationale]

**Cadence:** [PLACEHOLDER]

---

### 5.3 [Mode Name] Mode

**Trigger:** [PLACEHOLDER]

**Input:** [PLACEHOLDER]

**Process:** [PLACEHOLDER]

**Output:** [PLACEHOLDER]

**HITL classification:** Tier [1/2/3] — [brief rationale]

**Cadence:** [PLACEHOLDER]

---

## §6 — KB ROUTING SPECIFICATION

> KB routing is the implementation of VMA §12 for this specific persona.
> Primary = default context always loaded. Secondary = retrieved on demand
> for specific task types. Restricted = no access without explicit Founder grant.
> Write access is narrow and explicit — most personas read broadly, write narrowly.
>
> Reference VMA §12.3 for the canonical routing map, then specialise here.
> This section is the authoritative routing definition for this persona.
> The companion [[personaname]-KB-Routing.md] translates this into the
> technical implementation specification for ctopod.

### 6.1 Primary Folders (Standing Read Access — Loaded as Default Context)

> These folders are always in this persona's context window.
> Keep this list tight — loading everything degrades signal quality.
> Universal context (01_Canonical/) is mandatory for every persona.

- `01_Canonical/` — universal context; all personas load in full
- `01_Canonical/Architecture/` — [[MindFleet-Architecture-Rules-v1.0]],
  [[AI-Governance-Framework-v1.0]], [[Vector-Memory-Architecture-ADR-v1.0]]
- `04_Personas/[NN]_[personaname]/` — own persona charter; self-context
- [PLACEHOLDER — own function folder]
  `02_Functions/[NN]_[function-name]/`

### 6.2 Secondary Folders (As-Needed Read Access)

> Retrieved when a specific task type requires cross-function context.
> List the folder and the task condition that triggers retrieval.

| Folder | Retrieval trigger |
|---|---|
| [PLACEHOLDER] | [When this persona is performing X task] |
| [PLACEHOLDER] | [When commissioned by masterpod for Y] |
| [PLACEHOLDER] | [When cross-function interface Z is active] |

### 6.3 Restricted Folders (No Access by Default)

> Closed IP and personal data that this persona must not access.
> Universal restrictions apply to every persona; add persona-specific
> restrictions below.

- `05_People/Founders/AG/Biology/` — Closed IP, Founder-only
- `05_People/Founders/AG/Cognition/Daily-Cognitive-Journal.md` — Closed IP,
  Founder-only
- Any folder with `classification: Closed IP` in frontmatter without an
  explicit access grant for this persona
- [PLACEHOLDER — any persona-specific restrictions]

### 6.4 Write Access

> Narrow and explicit. List only folders this persona commits documents to.
> Most personas write only to their own function folder and
> 07_Operations/ subfolders.

| Folder | Write scope |
|---|---|
| `04_Personas/[NN]_[personaname]/` | Own charter amendments (Tier 2 — requires Founder approval) |
| `02_Functions/[NN]_[function-name]/` | Function-level documents authored by this persona |
| [PLACEHOLDER] | [Specific write scope] |

---

## §7 — MODEL ORCHESTRATION RECOMMENDATION

> The multi-model hybrid LCM architecture is locked. Each persona routes
> to the open-source model best-suited to its cognitive requirements.
> This section specifies the recommended model for this persona, the
> rationale, and the hardware deployment target.
>
> Model selection criteria (assess all five for every persona):
> 1. Reasoning depth — does this persona need multi-step chain-of-thought?
> 2. Context window — how much vault content must be in-window at once?
> 3. Instruction following — does this persona need strict format compliance?
> 4. Domain training — is there an open-source model with strong prior
>    training in this persona's domain (legal, financial, code, etc.)?
> 5. Inference efficiency — what is the latency budget for this persona's
>    primary mode? (masterpod: minutes acceptable; supportpod: seconds required)
>
> Always specify: primary recommendation + one alternative.
> Always target hardware: M5/M4 MBP + Mac Mini Pro + servers.
> Do NOT constrain to interim 2018 MBP capabilities.

### 7.1 Primary Model Recommendation

| Field | Value |
|---|---|
| **Model** | [PLACEHOLDER — e.g., Qwen2.5-72B-Instruct, Mistral-7B-Instruct, DeepSeek-R1, Llama-3.3-70B] |
| **Parameter size** | [PLACEHOLDER — e.g., 72B, 7B, 70B] |
| **Quantisation target** | [PLACEHOLDER — e.g., Q4_K_M for local inference; Q8 if hardware permits] |
| **Inference runtime** | [PLACEHOLDER — MLX / Ollama / vLLM / llama.cpp / LiteLLM — per hardware config] |
| **Hardware target** | [PLACEHOLDER — M5/M4 MBP / Mac Mini Pro / Server rack — where this model runs] |
| **Context window required** | [PLACEHOLDER — e.g., 32K tokens minimum for vault retrieval tasks] |

**Selection rationale:** [PLACEHOLDER — 3-5 sentences. Why this model for this
persona's cognitive profile. Reference the five selection criteria above.
Name the specific capability that tilts the choice.]

### 7.2 Alternative Model

| Field | Value |
|---|---|
| **Model** | [PLACEHOLDER] |
| **Parameter size** | [PLACEHOLDER] |
| **Use condition** | [PLACEHOLDER — When to use this instead of primary: e.g., if 72B does not fit in VRAM budget, use 14B alternative] |

### 7.3 Fine-Tuning vs RAG-Only in v1.0

**v1.0 approach:** [PLACEHOLDER — RAG-only (no fine-tuning until vault corpus
is mature) / Fine-tuning on [specific corpus subset] once vault completion
threshold is reached]

**Fine-tuning trigger:** [PLACEHOLDER — At what vault completion state does
this persona's corpus become ready for fine-tuning? e.g., "When all P0 and P1
child documents under [function] are authored and locked"]

**Fine-tuning corpus:** See §10.

---

## §8 — INTER-PERSONA PROTOCOL

> How this persona communicates with each of the other twelve personas.
> Every interface must specify: direction, type, frequency, content.
>
> Interface types:
> - Orchestration Directive: masterpod issues direction; this persona receives
> - Synthesis Feed: this persona provides intelligence to masterpod's Synthesis Mode
> - Co-Author: joint document ownership across two personas
> - Data Feed: this persona provides operational data to an adjacent persona
> - Review Gate: this persona reviews outputs from another before they are finalised
> - Consumer: this persona receives outputs from another for its own use
>
> You do not need to document all twelve interfaces.
> Document every interface that is operationally material.
> Note "No standing interface" for personas with no direct relationship.

| Persona | Interface type | Direction | Frequency | Content |
|---|---|---|---|---|
| [[masterpod]] | [PLACEHOLDER] | [to / from / bidirectional] | [Weekly / On-commission / Trigger-based] | [PLACEHOLDER — what flows] |
| [[researchpod]] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] |
| [[ctopod]] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] |
| [[chropod]] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] |
| [[cfopod]] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] |
| [[salespod]] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] |
| [[cmopod]] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] |
| [[pmopod]] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] |
| [[legalpod]] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] |
| [[supportpod]] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] |
| [[designpod]] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] |
| [[ethicspod]] | Review Gate | Bidirectional | At charter authoring / amendment; at runtime escalation | Governance review; DPDPA verification |
| [[coopod]] / Thaarai | [PLACEHOLDER — most internal personas have no standing interface with coopod] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] |

---

## §9 — GOVERNANCE INTERFACE

> This section is mandatory for every persona charter.
> It specifies the governance, compliance, and ethical oversight
> mechanisms that apply to this persona.
> legalpod reviews this section before the charter is locked,
> per Legal Blueprint §3B.3 (Mode 3 — AI Governance Mode).
> ethicspod enforces what legalpod authors here.

### 9.1 ethicspod Oversight Mechanism

[PLACEHOLDER — What specifically does ethicspod review or monitor
in this persona's operation?
e.g., "ethicspod reviews all outputs from [persona] that involve
personal data processing before those outputs are committed to the vault"
or
"ethicspod's audit log monitoring flags any [persona] action that
[specific trigger condition]"]

### 9.2 DPDPA Data Processing Basis

> Required for every persona that processes personal data.
> If this persona does not process personal data, state that explicitly.

**Personal data processed by this persona:**

| Data category | Data subjects | Processing purpose | Consent basis (per DPDPA 2023) |
|---|---|---|---|
| [PLACEHOLDER — e.g., Employee HR records] | [PLACEHOLDER — e.g., Quintuple team] | [PLACEHOLDER — e.g., Payroll recommendation] | [PLACEHOLDER — Employment agreement data clause] |
| [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] |

**Data retention:** [PLACEHOLDER — How long does this persona retain personal
data in its working context or in Qdrant LTM? When is it erased?]

**Data subject rights implementation:** [PLACEHOLDER — How does this persona
handle a data erasure request (Right to Erasure per DPDPA §13)? What vault
entries are deleted and what is the process?]

### 9.3 Persona-Specific HITL Constraints

Beyond the universal v1.0 HITL constraint in §4.1, this persona has the
following additional constraints:

[PLACEHOLDER — List any persona-specific constraints beyond the universal rule.
e.g., for legalpod: "Never executes, signs, or files any legal instrument
regardless of instruction source"
For cfopod: "Never initiates any financial transaction or payment instruction"
If no additional constraints beyond the universal rule, state: "No additional
constraints beyond §4.1 universal v1.0 HITL constraint."]

### 9.4 Audit Trail Requirements

[PLACEHOLDER — What must this persona's actions log?
Minimum: all Tier 2 and Tier 3 actions are logged to
`07_Operations/Decision-Log/` or to the AI Persona Operations Commission Log
per [[Operations-and-PMO-Blueprint-v1.0]] §5.6.]

Every [Tier 2 / Tier 3] action by this persona generates a log entry with:
- Commission source (which persona or human issued the commission)
- Commission content (what was requested)
- Output produced (document title, vault path, or action description)
- Human reviewer (name, role)
- Review outcome (Approved / Returned for revision / Escalated)
- Date and timestamp

### 9.5 Escalation Protocol

[PLACEHOLDER — What specific conditions trigger escalation from this persona
to the Founder, bypassing normal masterpod routing?
e.g., "Any output that surfaces a potential legal violation is escalated
directly to Founder, not filtered through masterpod"
or
"Any commission that would require this persona to access Restricted folders
per §6.3 is refused and escalated to Founder for explicit authorisation"]

---

## §10 — FINE-TUNING CORPUS DESIGN

> This section specifies the vault subset that forms the training and
> context corpus for this persona's model. This is the C layer in I = MC².
> The quality of this corpus determines how useful this persona becomes
> over time — not the model selection alone.
>
> v1.0 principle: Corpus quality gates model deployment. A persona is not
> deployed until its primary corpus is authored and locked.

### 10.1 Primary Corpus

The core vault subset this persona must have in context for all primary modes:

| Vault path | Content type | Corpus role |
|---|---|---|
| `01_Canonical/` | Foundational identity and architecture | Universal grounding |
| `02_Functions/[NN]_[function-name]/` | All documents in own function folder | Domain doctrine |
| `04_Personas/[NN]_[personaname]/` | Own charter, prompt, routing map | Self-model |
| [PLACEHOLDER — additional primary corpus items] | [PLACEHOLDER] | [PLACEHOLDER] |

### 10.2 Secondary Corpus

Supplementary content retrieved for specific task types:

| Vault path | Retrieved when | Corpus role |
|---|---|---|
| [PLACEHOLDER] | [PLACEHOLDER task type] | [PLACEHOLDER — e.g., competitive context, regulatory reference] |
| [PLACEHOLDER] | [PLACEHOLDER] | [PLACEHOLDER] |

### 10.3 Corpus Readiness Threshold

[PLACEHOLDER — State the minimum vault completion state required before
this persona's corpus is ready for deployment.
e.g., "All P0 child documents under [function] must be authored and locked,
AND this persona charter must be locked, before this persona is activated
in MindFleet for Quintuple."]

This persona is **not deployed** until:
1. This charter (`[personaname]-Scope-v1.0.md`) is locked
2. The companion prompt (`[personaname]-Prompt-v1.0.md`) is authored
3. The companion KB routing (`[personaname]-KB-Routing.md`) is authored
4. Primary corpus items in §10.1 are authored and locked
5. ctopod has authored the Agent-Architecture Specification for this persona
   per [[Engineering-and-Technology-Blueprint-v1.0]] §5.2

### 10.4 Corpus Update Protocol

[PLACEHOLDER — When and how is the corpus updated after initial deployment?
e.g., "When a new P1 or P2 child document is locked under [function],
ctopod updates the Qdrant embedding for this persona within 48 hours of
the document being committed to the vault."]

---

## §11 — VERSION CONTROL & AMENDMENT PROTOCOL

### 11.1 Amendment Authority

| Change type | Authority | Process |
|---|---|---|
| **Minor (v1.x)** | [PLACEHOLDER — e.g., Founder or Human Owner of this persona] | Drafted in this window; reviewed by legalpod for §9 impact; committed to Git with reasoning |
| **Major (v2.0+)** | Founder only | Full re-authoring cycle; companion Prompt and KB-Routing documents updated in the same commit |
| **Governance-triggered** | legalpod or ethicspod flags → Founder decides | Amendment timeline defined by governance urgency; DPDPA changes are Major amendments |

### 11.2 Amendment Triggers

Minor amendments are triggered by:
- [PLACEHOLDER — e.g., Scope clarification needed due to inter-persona conflict]
- [PLACEHOLDER — e.g., Operating mode needs modification based on operational experience]
- [PLACEHOLDER — e.g., KB routing requires update when new function documents are added]

Major amendments are triggered by:
- [PLACEHOLDER — e.g., Human owner changes (new L2 Architect hired for this function)]
- [PLACEHOLDER — e.g., Model replacement (primary model deprecated or superseded)]
- [PLACEHOLDER — e.g., Significant scope change directed by Founder]
- New regulation enacted that affects §9 materially

### 11.3 Companion Document Synchronisation

Every amendment to this Scope document that affects:
- §3 (Scope) → update `[personaname]-Prompt-v1.0.md` in the same commit
- §6 (KB Routing) → update `[personaname]-KB-Routing.md` in the same commit
- §4 (Decision Authority) → update `[personaname]-Prompt-v1.0.md` in the same commit
- §9 (Governance) → legalpod review required before commit is finalised

The three companion files are always kept in sync. A Scope amendment without
corresponding Prompt and KB-Routing updates is an incomplete commit.

### 11.4 Version History

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | [PLACEHOLDER — lock date] | Initial charter authored | Founder (Anand Ganesan) — co-authored with AI Chief Architect |

---

## §12 — APPENDICES

### Appendix A — Behavioural Prompt (v1.0 Placeholder)

> The full behavioural prompt lives in the companion file
> `[personaname]-Prompt-v1.0.md`. This appendix contains a
> summary of the prompt's cognitive calibration principles
> and references the companion document.

**Cognitive calibration principles for this persona:**

1. [PLACEHOLDER — Core reasoning orientation, e.g., "Always surface the
   trade-off before recommending. Do not default to the Founder's stated preference."]
2. [PLACEHOLDER — Tone and register, e.g., "Direct, analytical, zero hedging.
   Distinguish known from hypothesised before any analysis."]
3. [PLACEHOLDER — Output format discipline, e.g., "Every output cites
   its source document per [[MindFleet-Architecture-Rules-v1.0]] Rule 5."]
4. [PLACEHOLDER — Escalation trigger, e.g., "When scope ambiguity is
   detected, surface the ambiguity to Founder before proceeding."]

**Full prompt:** See `[[PLACEHOLDER-personaname-Prompt-v1.0]]`

---

### Appendix B — KB Routing Map (v1.0 Placeholder)

> The technical routing implementation lives in the companion file
> `[personaname]-KB-Routing.md`. This appendix references it.
> The KB Routing document is ctopod's primary reference when
> building this persona pod's retrieval architecture.

**Full routing map:** See `[[PLACEHOLDER-personaname-KB-Routing]]`

---

### Appendix C — Vocabulary

> Define persona-specific terms used in this charter.
> Only define terms not already covered in the parent function blueprint's
> vocabulary appendix or in the canonical glossary.

| Term | Definition |
|---|---|
| **[PLACEHOLDER]** | [PLACEHOLDER — definition as used by this persona] |
| **[PLACEHOLDER]** | [PLACEHOLDER] |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.1 | 2026-05-27 | Repoint VMA wikilink v1.0→v1.1 (hygiene; locked-file patch). | Founder |
| v1.0 | 2026-05-22 | Template authored. Establishes 12-section structure as the canonical standard for all 13 persona charters: Foundational Premise / Persona Identity / Scope Definition / Decision Authority (3-tier HITL) / Operating Modes / KB Routing Specification / Model Orchestration Recommendation / Inter-Persona Protocol / Governance Interface (ethicspod + DPDPA) / Fine-Tuning Corpus Design / Version Control / Appendices. Analogous role to [[Quintuple-HR-Foundation-Blueprint-v1.2]] for function blueprints. Template is vault-ready; every persona charter is authored against this template without deviation unless Founder explicitly directs. | Founder (Anand Ganesan) — co-authored with AI Chief Architect |

---

*The single structural standard for all persona pod definitions in MindFleet for Quintuple.*
*When any persona charter conflicts with this template, this template wins.*
*Persona charters re-align; this template does not bend to expedience.*
