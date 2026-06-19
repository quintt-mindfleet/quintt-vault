---
title: Vault Architecture ADR v1.0
type: architectural-decision-record
status: locked
version: v1.0.2
canon_version: v1.0.2
last_updated: 2026-05-27
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
persona_routing:
  - masterpod
  - ctopod
  - ethicspod
  - pmopod
related:
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Vault-Index-v1.0]]"
  - "[[Vector-Memory-Architecture-ADR-v1.0]]"
  - "[[AI-Governance-Framework-v1.0]]"
  - "[[MindFleet-Architecture-Rules-v1.0]]"
  - "[[Quintuple-HR-Foundation-Blueprint-v1.2]]"
vault_path: Quintuple-KB/01_Canonical/Architecture/Vault-Architecture-ADR-v1.0.md
tags: [adr, vault-architecture, status-lifecycle, controlled-vocabulary, vertical-function-persona, frontmatter, corpus-integrity, v1.0]
---

# Vault Architecture — ADR v1.0

> **Architectural Decision Record: The Status Lifecycle, the Type Vocabulary, and the Vertical × Function → Persona Model**
>
> v1.0 DRAFT · 2026-05-27
>
> This ADR locks three things the [[Vault-Master-Architecture-v1.2]] left under-specified and that the
> first run of the [[Vault-Index-v1.0]] proved are now actively drifting:
> (1) a governed **status lifecycle** that replaces the VMA's thin four-state model with a five-state
> vocabulary plus a mutability modifier; (2) a governed **type vocabulary** that closes the gap between
> the 10 sanctioned types and the ~37 type strings the vault actually runs; (3) the **Vertical × Function
> → Persona** structural model that makes per-vertical substructure correct-by-rule.
>
> It is authored as a decision record. It **triggers** a Vault Master Architecture v1.1 amendment (§9) —
> the ADR records *why*; the VMA v1.1 carries the *law*. Without the amendment, the next author inherits
> the same drift-source. The ADR alone does not fix the law.
>
> **Authoring authority:** Founder. **Locked by:** Founder. Once locked, this ADR is frozen; the living
> vocabulary it defines lives in VMA v1.1, not here.
>
> **Why now:** VMA §8.4 builds the fine-tuning corpus by querying `status: locked`. At index time, 39
> canonical documents carry the non-canonical value `active` — and are therefore invisible to that query.
> The C in I = MC² is currently being assembled from a corpus with a 39-document hole. This is a
> corpus-integrity defect, not a cosmetic one.

---

## ADR STRUCTURE

This document follows the canonical ADR format established by [[Vector-Memory-Architecture-ADR-v1.0]]:

1. Context — why is this decision being made?
2. Decision — what was decided?
3. Rationale — why this, not the alternatives?
4. Alternatives Considered — what was evaluated and rejected?
5. The Status Lifecycle — the five-state vocabulary and its state machine
6. The Type Vocabulary — the controlled type enum and its governance rule
7. The Vertical × Function → Persona Model
8. Corpus & Retrieval Consequences — how the vocabulary drives the fine-tune and LTM corpora
9. VMA v1.1 Amendment Specification — the exact edits this ADR triggers
10. Reconciliation Sweep Specification — the class-aware migration map (enables the post-lock sweep)
11. Consequences and Trade-offs
12. Amendment Protocol

---

## §1 — CONTEXT

### 1.1 The Problem Being Solved

The [[Vault-Master-Architecture-v1.2]] (locked 2026-05-20) is the structural law of the Quintuple-KB. It
defines folders, naming, wikilinks, frontmatter, persona routing, and IP classification. It is sound on
all of those. But two of its standards have proven, at scale, to be **too thin to govern actual practice**,
and one structural relationship was never written down at all:

1. **Status (VMA §8.1)** sanctions exactly four values: `draft | locked | superseded | archived`. This
   model has no state for a document that is *legitimately living* — authoritative current truth that
   changes by design and cannot be frozen. Canonical-Facts, the Standing-Index-Registry, the Vault-Index
   itself, and Maps of Content all change continuously. With no canonical home, authors invented one:
   `active`, `live`, `living`, `live (deferred naming)`. The vocabulary fragmented.

2. **Type (VMA §8.1)** sanctions ten values:
   `canonical-document | policy | sop | template | research-briefing | role-charter | persona-charter |
   meeting-notes | decision-log | retrospective`. The vault runs ~37 distinct type strings. The blueprint
   class (`function-blueprint`), the persona triad (`persona-prompt`, `persona-kb-routing`), the ADR class
   (`architectural-decision-record` **and** a divergent `architecture-decision`), the canonical family
   (five `canonical-*` variants), and operational types (`registry`, `standing-index`, `vault-index`,
   `vault-patch`, `framework`, `playbook`, `handbook`, `protocol`, `child-document`, …) are all in active
   use and **none are sanctioned**. Type drift is wider than status drift.

3. **The Vertical ↔ Function ↔ Persona relationship** is implied by the folder structure (`02_Functions`,
   `03_Verticals`, `04_Personas`) but never stated as a model. Without it, the question "may a vertical
   carry its own internal substructure / its own README?" has no canonical answer — and the Academy
   vertical has already grown a heterogeneous substructure that the VMA neither blesses nor forbids.

### 1.2 What Surfaced This — the Vault Index

The drift was invisible while the vault was reasoned about from the **spine** (project knowledge —
blueprints and canonical docs Chat can see) and from **recap assumptions** (which reported the build by
"authored," not "promoted"). The [[Vault-Index-v1.0]] — a generated frontmatter projection of all 210
`.md` files, run for the first time on 2026-05-27 — made the ground truth legible:

```
By status: active 39 · draft 46 · live 3 · live (deferred naming) 1 · living 6 ·
           locked 21 · locked-append-only 1 · migrated-review-pending 10 ·
           pending-application 2 · — 81
```

Nine status strings against a sanctioned four; `active` dominant at 39; `living` already organically in use
at 6 (plus 4 sloppy variants). And in the type axis, ~37 strings against a sanctioned ten. The index is the
instrument; this ADR is the correction.

### 1.3 Why the Stakes Are Corpus Integrity, Not Hygiene

VMA §8.4 states the fine-tuning corpus is constructed by querying frontmatter — its worked example is
*"all locked canonical documents."* VMA §12.4 ranks persona retrieval with `locked` weighted above `draft`.
Both downstream mechanisms key on the status value. Therefore:

- The 39 `active` documents are **excluded from the §8.4 fine-tune corpus query** as written. The corpus
  that becomes the model's weights — the C that compounds — is missing them.
- A persona retrieving context (per [[Vector-Memory-Architecture-ADR-v1.0]]) ranks `active` documents
  ambiguously, because `active` has no defined retrieval weight.

The status vocabulary is not a label. It is the selector that decides what becomes institutional
intelligence. Getting it wrong corrupts the fine-tune at the most expensive layer.

### 1.4 Scope Boundary

This ADR governs the **vault's structural vocabulary and topology** (status, type, vertical model) and the
**principle** by which that vocabulary drives corpus membership. It does **not** specify Qdrant schema,
embedding, chunking, or retrieval implementation — that is [[Vector-Memory-Architecture-ADR-v1.0]]'s
territory, and this ADR references it rather than restating it. The line: this ADR decides *what status and
type mean*; the Vector-Memory ADR decides *how a chunk is stored and retrieved*.

---

## §2 — DECISION

Three locks and one trigger.

**DECISION A — The status lifecycle is a five-state controlled vocabulary plus a mutability modifier:**

```
draft | living | locked | superseded | archived          (+ mutability: append-only)
```

`active`, `live`, and `live (deferred naming)` are **retired** — they map to `living` or `locked` per
document class (§10). `locked-append-only` is retired as a status and re-expressed as `status: locked` +
`mutability: append-only`. `migrated-review-pending` and `pending-application` are **not** canonical-document
statuses — they are transient/own-lifecycle states governed separately (§5.4).

**DECISION B — The type field is a controlled vocabulary owned by the VMA, extended only by amendment.**
The enum is expanded from 10 to the curated set in §6.2 (which absorbs the legitimate types now in use),
and the governance rule is locked: **no author introduces a new `type` or `status` value without a VMA
amendment.** Inventing a value is the drift mechanism; closing the vocabularies closes the mechanism.

**DECISION C — The vault operates on the Vertical × Function → Persona model (§7):** Verticals store the
*WHAT* (product-specific knowledge, each with its own internal substructure); Functions define the *HOW*
(execution doctrine, applied across all verticals); Personas are the *executors* (operating across
verticals, using functions). This makes per-vertical substructure and per-vertical `_system`/README
correct-by-rule — operating *within* `03_Verticals/`, never fragmenting the locked 11-folder top-level
hierarchy.

**TRIGGER — This ADR amends the VMA to v1.1 (§9).** The decision is recorded here; the law is updated
there. The VMA v1.0 is superseded to `09_Archive/Superseded-Versions/2026/` per its own §15 — the first
exercise of the very lifecycle this ADR defines.

---

## §3 — RATIONALE

**Why a fifth state (`living`) rather than forcing everything into the four.** The four-state model assumes
every canonical document eventually freezes. That is false for an institutional-memory vault. Canonical-Facts
is *defined* by changing — it is the company's state of record. Freezing it to `locked` would be a lie
(the locked version is immediately stale); leaving it `draft` would be a lie (it is authoritative, not
provisional). The vault already proved this by inventing `living` six times before any rule sanctioned it.
We are ratifying observed necessity, not adding speculative machinery.

**Why retire `active`.** `active` is the single most damaging value precisely because it reads as
"finished and authoritative" while being invisible to every query that selects `locked`. It is a false
friend. It must resolve into either `locked` (frozen doctrine) or `living` (cadence truth) — there is no
legitimate third meaning.

**Why one ADR for both status and type.** The governance failure is identical in both axes: an open
vocabulary that any author can extend silently. The fix is identical: close the vocabulary, own it in the
VMA, gate extension behind amendment. Splitting this into two ADRs would mean returning for the type
backlog — the exact pattern the agreed plan ("fix the rule, not the backlog") rejects. The type enum is
curatable now, from the index, in one pass.

**Why version-increments-in-place for `living`.** The index shows living documents already version
themselves by incrementing in place (Canonical-Facts `v1.1.1`, AG-Second-Brain-Index `v2.1`) — not by
freezing. A living document is continuously released, like running software. A locked document is a
frozen release that changes only by supersession. Both carry a version; the difference is whether the
number is frozen (`locked`) or rolling (`living`). This matches practice and requires no behavioural
change — only legalisation.

**Why the vertical model now.** It is the rule that answers the multi-README / per-vertical-substructure
question without case-by-case adjudication, and it is the precondition for routing personas correctly
across heterogeneous verticals (Academy's substructure ≠ Distributor-OS's). [[Vector-Memory-Architecture-ADR-v1.0]]
§1.3 already routes personas across both `02_Functions/*` and `03_Verticals/*` — the model is implicit in
the build; this writes it down before it is contradicted.

---

## §4 — ALTERNATIVES CONSIDERED

**Alt 1 — Amend the VMA directly; author no ADR.** *Rejected.* Loses the dated, rationale-bearing decision
record — the precise Series-A audit artifact the lifecycle exists to produce. An ADR + amendment preserves
both the *why* (frozen, here) and the *law* (living, in VMA v1.1).

**Alt 2 — Author the ADR; do not amend the VMA.** *Rejected.* VMA §8.1 would still read "four states." The
next author reads the VMA, not the ADR, and reintroduces the drift. The ADR without the amendment is a
decision with no enforcement surface.

**Alt 3 — Keep the four-state model; add a separate `corpus: include|exclude` flag for living docs.**
*Rejected.* Adds a second source of truth alongside `status`, which is itself the drift pathology (two
fields that can disagree). Cleaner to make `status` express the document's real lifecycle and derive corpus
membership from it (§8).

**Alt 4 — Status-only ADR; defer type to a later ADR.** *Rejected.* See §3. Type drift is wider than
status drift; deferring it guarantees a return trip and lets the type vocabulary fragment further in the
interim.

**Alt 5 — Keep `locked-append-only` as a distinct status value.** *Rejected (recommendation; see §10
ratification point 3).* Append-only is a *mutability* property orthogonal to lifecycle state — a document
can be append-only while `living` (an audit log) or while `locked` (the founding narrative). Encoding it as
a status value multiplies the enum combinatorially. A `mutability` modifier is the minimal expression.

---

## §5 — THE STATUS LIFECYCLE

### 5.1 The Five States

| Status | Meaning | Version semantics | Mutability |
|---|---|---|---|
| `draft` | In authoring. Provisional; not yet authoritative. | Optional (placeholder `v1.0` permitted). | Freely edited. |
| `living` | Authoritative **current truth** that changes by design (state of record, cadence-updated trackers, indexes). | **Present; increments in place** on material update (`v1.1.1` → `v1.1.2`). No supersession on increment. | Edited in place. |
| `locked` | **Frozen** canonical reference. The authoritative version of a doctrine that does not change until replaced. | Present; **frozen** until supersession. | Not edited; change ⇒ supersede. |
| `superseded` | Replaced by a newer version. Retained for decision archaeology. | Present (the old frozen number); `superseded_by` points forward. | Immutable. |
| `archived` | End-of-life / deprecated entirely. Retained for audit. | Present (historical). | Immutable. |

Modifier (optional, any state): `mutability: append-only` — content may be added but existing content is
never edited or removed (e.g., [[The-Founding-Moment]]; audit logs implementing
[[MindFleet-Architecture-Rules-v1.0]] Rule 1).

### 5.2 The State Machine

```
            ┌──────────────────────────── promote (freezable doctrine) ──────────────────────────┐
            │                                                                                     ▼
        draft ──── activate (cadence truth) ────► living ──[version increments in place]──► living
            │                                        │                                            │
            │                                        │ freeze (rare: a living doc stops changing)  │
            │                                        ▼                                            │
            └──────────────────────────────────► locked ◄───────────────────────────────────────┘
                                                    │
                                          new version authored
                                                    ▼
                                  old version: superseded ──► moved to 09_Archive/
                                                    │
                                          deprecated entirely
                                                    ▼
                                                archived
```

### 5.3 "Promote" Has Two Targets — the Rule

The build sequence uses the verb *promote* (e.g., "promote the Research children out of draft"). Under the
five-state model, *promote* resolves by **document class**:

- **Freezable doctrine** (blueprints, persona charters/prompts/routing, ADRs, policies, SOPs, frameworks,
  playbooks, handbooks, protocols, child-documents, role-charters): **promote → `locked`.**
- **Cadence truth** (canonical-facts, registries, standing-indexes, maps-of-content, the vault-index):
  **promote → `living`** (i.e., *activate*).

A document is never promoted to the wrong target. The reconciliation sweep (§10) is therefore class-aware,
not a blind find-replace.

### 5.4 Transient and Own-Lifecycle States (Out of the Canonical Vocabulary)

Two values in the index are **not** canonical-document statuses and are governed by their own type
lifecycle, not by §5.1:

- `pending-application` (2 docs, `type: vault-patch`) — a patch awaiting application to its target. Patch
  lifecycle: `pending-application` → applied → archived. Patches are corpus-excluded by type (§8).
- `migrated-review-pending` (10 docs) — a **triage marker** for bulk-imported documents not yet assessed
  against canon. It is not a sanctioned canonical status. On review, each resolves to `draft` (re-author),
  `locked`/`living` (accept as-is), or `archived` (reject). In-scope migrated docs are triaged in the sweep;
  Academy-vertical migrated docs are **parked** (out of project scope — Academy workstream owns them).

`generated` (the Vault-Index's own status) is likewise an own-lifecycle value: the index is machine-emitted,
hand-edit-prohibited, and corpus-excluded by type. It is exempt from §5.1.

---

## §6 — THE TYPE VOCABULARY

### 6.1 The Governance Rule (the durable fix)

`type` is a **closed controlled vocabulary owned by the VMA.** An author selects from the enum; an author
does **not** coin a new type. A genuinely new document class requires a VMA amendment that adds the value to
the enum with a one-line definition. This single rule — applied to both `type` and `status` — is the
mechanism that ends the drift. Everything else in this ADR is the one-time reconciliation of the drift that
accumulated before the rule existed.

### 6.2 The Curated Type Enum (locked by VMA v1.1)

Grouped by class. Each absorbs the legitimate in-use strings the index revealed; divergent spellings
normalise to the canonical value.

**Canonical / architecture (frozen or living doctrine):**
`canonical-document` · `canonical-identity-document` · `canonical-architecture-document` ·
`canonical-framework-document` · `canonical-facts` · `architectural-decision-record`

> Normalisations: `canonical-architecture` → `canonical-architecture-document`; `architecture-decision`
> → `architectural-decision-record`. (Five `canonical-*` variants → four sanctioned; two ADR spellings → one.)

**Function & persona doctrine:**
`function-blueprint` · `persona-charter` · `persona-prompt` · `persona-kb-routing` · `role-charter`

**Operational doctrine (children of blueprints):**
`policy` · `sop` · `framework` · `playbook` · `handbook` · `protocol` · `child-document` ·
`operational-runbook` · `session-recap`

**Research:**
`research-briefing` · `standing-index` · `registry` · `strategic-intel` · `brief`

> Normalisation: `brief` → `research-briefing` unless it is a standing reference, in which case `strategic-intel`.

**Operational / system (mostly corpus-excluded — see §8):**
`meeting-notes` · `decision-log` · `retrospective` · `project-tracking` · `plan` · `audit` ·
`map-of-content` · `system-document` · `template` · `vault-index` · `vault-patch`

**Vertical:**
`vertical-kb` · `brand-design` · `personal-record`

> `personal-record` (05_People individual records) and `brand-design` retain distinct types because their
> access and routing differ materially. `vertical-kb` is the default type for product-specific knowledge
> inside `03_Verticals/<vertical>/`.

### 6.3 Type Is Orthogonal to Status

A document's `type` says *what kind of document it is*; its `status` says *where it is in its lifecycle*.
A `function-blueprint` may be `draft` or `locked`; a `canonical-facts` is `living`. Corpus membership (§8)
is computed from the pair (`type`, `status`) plus `classification`, never from one alone.

---

## §7 — THE VERTICAL × FUNCTION → PERSONA MODEL

### 7.1 The Model

```
   VERTICAL (WHAT)        ×        FUNCTION (HOW)        →        PERSONA (EXECUTOR)
   product-specific KB             execution doctrine            operates across verticals,
   03_Verticals/<v>/               02_Functions/<f>/             using functions
   own internal substructure       applies to ALL verticals      04_Personas/<p>/
```

- **Verticals store the WHAT.** Each vertical (MindFleet Academy, Distributor OS, future Pharma/Logistics/…)
  is a product-specific knowledge base with its **own internal architecture**. Academy's substructure
  (`00_Foundation`, `01_Workstreams`, `02_Canon-Layer-A`, …) need not mirror Distributor-OS's. Each vertical
  carries its own `_system`/README describing its internal convention.
- **Functions define the HOW.** The nine functions are execution doctrine that applies across *every*
  vertical. A function blueprint does not belong to a vertical; it governs how personas execute regardless
  of which vertical they are operating in.
- **Personas are the executors.** A persona operates **across** verticals, **using** functions. masterpod
  reasoning about the vertical roadmap, salespod running the Academy *and* Distributor-OS sales motions —
  these are personas applying functions across verticals.

### 7.2 The Structural Consequence (correct-by-rule)

Because a vertical owns its WHAT, **per-vertical substructure and a per-vertical `_system`/README are
correct by rule, not by exception.** This is bounded by one hard guard: it operates **within**
`03_Verticals/<vertical>/`. It does **not** touch the locked 11-folder top-level hierarchy (VMA §6). The
vertical's freedom is internal to its own folder; the top-level spine is invariant.

### 7.3 Routing Consequence

Persona KB routing (VMA §12) therefore spans both axes: a persona reads the **function** folders for its
HOW and the **vertical** folders for the WHAT of whichever product it is executing against. This is already
the de facto pattern in [[Vector-Memory-Architecture-ADR-v1.0]] §1.3; §7 makes it doctrine.

---

## §8 — CORPUS & RETRIEVAL CONSEQUENCES

The vocabulary exists to drive two distinct corpora. The ADR specifies the **principle**; implementation
lives in [[Vector-Memory-Architecture-ADR-v1.0]].

### 8.1 Two Corpora, Two Inclusion Rules

| Corpus | Purpose | Inclusion rule |
|---|---|---|
| **Fine-tuning corpus** (model weights) | Stable doctrine baked into the model — the durable C. | `status ∈ {locked, living}` **AND** `type ∈ {doctrine classes}` (canonical/architecture, function & persona doctrine, operational doctrine, standing research) **AND** `classification ≠ Closed IP`. **Excludes** operational/system types (meeting-notes, decision-log, project-tracking, plan, audit, vault-index, vault-patch, template) and all transients. |
| **Retrieval corpus / LTM** (Qdrant) | Context retrieved at inference — broader, fresher, situational. | `status ∈ {locked, living}` (and recent `draft` where a persona's charter permits) **AND** `classification ≠ Closed IP` (Rule 7) **AND** `type ∉ {generated manifests, patches}`. **Includes** decision-logs and briefings (personas must retrieve recent decisions and intelligence). |

The distinction matters: decision-logs are high-value *retrieval* context (the "why we decided X") but poor
*fine-tune* material (situational, not doctrinal). Baking them into weights would teach the model
situational artefacts as doctrine. Retrieving them gives the model the reasoning when relevant. Keep them
out of weights, in Qdrant.

### 8.2 Retrieval Weight (VMA §12.4 amendment)

VMA §12.4 currently weights `locked` above `draft`. Amended ordering, expressed as priority tiers fed into
the existing `semantic + recency + frontmatter-priority` ranking:

- **Tier 1 (highest frontmatter-priority):** `living` and `locked` — both authoritative canon. The existing
  **recency** component naturally surfaces `living` documents for state-of-record queries (a fresh
  Canonical-Facts beats a stale locked doc on "current cap table") without needing a categorical
  living-over-locked rule.
- **Tier 2:** `draft` — provisional; retrievable where a charter permits, de-prioritised.
- **Excluded by default:** `superseded`, `archived` (retrievable only on explicit decision-archaeology
  request).

This requires **no new ranking mechanism** — `living` simply joins `locked` in the top tier, and recency
(already in the algorithm) does the rest.

---

## §9 — VMA v1.1 AMENDMENT SPECIFICATION

This ADR triggers the following edits to [[Vault-Master-Architecture-v1.2]], producing **v1.1**. VMA v1.0
is superseded to `09_Archive/Superseded-Versions/2026/` per VMA §15.

| VMA section | Current | Amended (v1.1) |
|---|---|---|
| **§8.1 `status` enum** | `[draft \| locked \| superseded \| archived]` | `[draft \| living \| locked \| superseded \| archived]` |
| **§8.1 `version` rule** | "only if status is locked or superseded" | "present for `living`, `locked`, `superseded`, `archived`; optional for `draft`. `living` increments in place; `locked` is frozen until supersession." |
| **§8.1 `type` enum** | 10 values | The curated enum in §6.2 of this ADR. |
| **§8.2 optional fields** | (existing) | Add `mutability: [append-only]`. |
| **§8.4 corpus query** | example: "all locked canonical documents" | Replace with the two-corpus rule in §8.1 of this ADR (fine-tune vs retrieval; status × type × classification). |
| **§8.x (new) Governance rule** | — | "`status` and `type` are closed controlled vocabularies. New values require a VMA amendment. Authors select from the enum; authors do not coin values." |
| **§12.4 retrieval ranking** | `locked` > `draft` | The tier model in §8.2 of this ADR (`living`+`locked` Tier 1; `draft` Tier 2; superseded/archived excluded by default). |
| **§6 / new §** Vertical model | implied by folders | State the Vertical × Function → Persona model (§7) and the per-vertical-substructure-within-`03_Verticals` rule with the 11-folder-invariance guard. |

VMA v1.1's own frontmatter becomes the first reference implementation of the new vocabulary
(`type: canonical-document`, `status: locked`, frozen version `v1.1`).

---

## §10 — RECONCILIATION SWEEP SPECIFICATION

The sweep is a **separate, post-lock execution step** (run in Cowork against the live vault, committed as
its own batch). This ADR specifies the **mapping**; it does not perform the edits. The sweep is class-aware
per §5.3.

### 10.1 Migration Map

| Current status | Count | Target | Rule |
|---|---|---|---|
| `draft` | 46 | `draft` | Keep. Canonical. |
| `locked` | 21 | `locked` | Keep. Canonical. |
| `living` | 6 | `living` | Keep. Legalised by this ADR. |
| `live` | 3 | `living` | Spelling normalisation. |
| `live (deferred naming)` | 1 | `living` | De-hedge + normalise. |
| `active` | 39 | `locked` **or** `living` | **Class-aware (§5.3):** doctrine types → `locked`; cadence types (registry, standing-index, map-of-content, dashboards that refresh) → `living`. |
| `locked-append-only` | 1 | `locked` + `mutability: append-only` | Collapse status→modifier (The-Founding-Moment). |
| `migrated-review-pending` | 10 | per-doc on review | In-scope → triage to draft/locked/living/archived. Academy → **park** (out of scope). |
| `pending-application` | 2 | (patch lifecycle) | Not a canonical status; apply patches, then archive. Out of the §5.1 vocabulary. |
| `—` (no frontmatter) | 81 | frontmatter remediation | §8 compliance, not status. ~all Academy (out of scope); **3 Sharmila Closed-IP files are a carve-out** for the Closed-IP-in-git ADR before any GitHub push. |

### 10.2 The `active` 39 — Default Split

Default mapping for the 39 (sweep applies, Founder spot-checks):

- **→ `locked`:** function blueprints typed pre-convention, child-documents, frameworks, playbooks,
  handbooks, SOPs, protocols, policies, and the 4 Research close-out docs from recap §6.2
  (researchpod-Scope = charter → `locked`; Research-Cadence-and-Outputs = protocol → `locked`).
- **→ `living`:** Standing-Index-Registry (registry — updates as indexes change); any HR dashboard/plan
  that refreshes on cadence.

### 10.3 Founder Ratification Points (lock or override before the sweep)

1. **Scope — type vocabulary included in this ADR?** *Recommendation: yes (this draft includes it).* The
   index proves type drift is wider than status drift and the governance rule is identical.
2. **`MindFleet-Architecture-Rules-v1.0` and `AI-Governance-Framework-v1.0` (both `active v1.0.2`):
   `living` or `locked`?** *Recommendation: `living`* — both have already patched twice in place
   (v1.0.1 → v1.0.2), which is living behaviour; a ruleset that gains rules is definitionally living. The
   counter-case: these are foundational keystones and arguably should freeze-and-supersede like blueprints.
   This draft assumes `living`. One word from you settles it.
3. **`locked-append-only`: modifier or distinct status value?** *Recommendation: modifier* (`status: locked`
   + `mutability: append-only`), per §4 Alt 5.
4. **`migrated-review-pending`: retire (this draft) or sanction as a transitional status?** *Recommendation:
   retire* — keep the canonical vocabulary at five states; treat migration triage as a workflow, not a
   lifecycle state.

---

## §11 — CONSEQUENCES AND TRADE-OFFS

### 11.1 Accepted Trade-offs

**A larger type enum to maintain.** Closing the type vocabulary at ~30 values is more to govern than 10.
The trade-off: a slightly larger enum versus unbounded drift. The governance rule (§6.1) makes the enum
self-limiting — it grows only by deliberate amendment.

**A one-time sweep cost.** Reconciling ~50 in-scope documents (39 `active` + variants) is manual work in
Cowork. The trade-off: one bounded sweep now versus a permanently corrupt corpus query. The sweep is
sequenced *after* the lock so it runs once against a settled rule.

**`living` complicates the "is this frozen?" intuition.** A reader must now check `mutability` and `status`
together to know whether a doc can be edited. The trade-off: two fields versus a vocabulary that cannot
express the vault's actual document population.

### 11.2 Known Risks

**Risk:** The sweep mis-classifies an `active` doc (locks something that should live, or vice-versa).
**Mitigation:** §10.2 default split + Founder spot-check; the Vault-Index re-run after the sweep makes any
mis-classification immediately visible (it is, after all, the instrument that surfaced the original drift).

**Risk:** VMA v1.1 amendment and this ADR diverge over time (the law drifts from its record).
**Mitigation:** The ADR is `locked`-frozen at authoring; it is a historical record, not a living standard.
All future vocabulary changes happen in the VMA (living standard) via amendment, and each such amendment is
its own dated ADR. The ADR is never edited to "keep up."

**Risk:** Academy's parked `migrated-review-pending` / no-frontmatter backlog (≈81 exceptions) is read as
this project's debt. **Mitigation:** §5.4 and §10.1 explicitly assign it to the Academy workstream; it is
bounded and out of scope, not growing under this project.

---

## §12 — AMENDMENT PROTOCOL

### 12.1 Authority

Founder. This ADR records a structural decision over the canonical vault; the Founder holds sole authority
to amend it. In practice this ADR is **frozen on lock** — see §11.2. The living vocabulary lives in the VMA.

### 12.2 What Amends This ADR vs the VMA

- A change to *the vocabulary itself* (add/retire a status or type value) → a **new dated ADR** that amends
  the **VMA** (the living standard). This ADR is not edited.
- A correction to *this record* (a factual error in the rationale or map) → a `v1.0.1` patch to this ADR
  with a changelog row, before lock. After lock, corrections are themselves superseding records.

### 12.3 Reversibility

High at draft; low after lock + sweep. Once the 39 `active` docs are reconciled and VMA v1.1 is locked, the
vocabulary is the operating reality and reverting would re-corrupt the corpus query. The reversible window
is *now* — which is why the ratification points (§10.3) are surfaced before, not after, the sweep.

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0.2 | 2026-06-19 | Added `session-recap` to §6.2 type enum — recurring session-continuity class for the chat-window handoff workflow. | Founder (Anand Ganesan) |
| v1.0.1 | 2026-05-27 | Repoint VMA wikilink v1.0→v1.1 (hygiene; locked-file patch). | Founder |
| v1.0 | 2026-05-27 | Initial ADR authored. Locks (A) the five-state status lifecycle `draft \| living \| locked \| superseded \| archived` + `mutability: append-only` modifier, retiring `active`/`live`/`live (deferred naming)`/`locked-append-only`; (B) the controlled type vocabulary (§6.2) absorbing the ~37 in-use strings into a curated enum, with the governance rule that status and type are closed vocabularies extended only by VMA amendment; (C) the Vertical × Function → Persona model with per-vertical-substructure-within-`03_Verticals` correct-by-rule and the 11-folder-invariance guard. Specifies the two-corpus inclusion rule (fine-tune vs retrieval) and the §12.4 retrieval-tier amendment. Triggers the VMA v1.0 → v1.1 amendment (§9) and specifies the class-aware reconciliation sweep (§10) with four Founder ratification points. Authored from the Vault-Index-v1.0 ground-truth baseline (210 files). | Founder (Anand Ganesan) |

---

*This ADR closes the drift mechanism, not just the drift. The status and type vocabularies are now closed;*
*the corpus query is now whole; the vertical model is now law. The vault precedes the build — and a vault*
*whose state is governed is a vault whose corpus can be trusted to fine-tune the C in I = MC².*
