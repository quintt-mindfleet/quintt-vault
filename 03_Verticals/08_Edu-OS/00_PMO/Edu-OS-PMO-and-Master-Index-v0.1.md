---
title: "Edu OS — PMO & Master Index"
type: vertical-kb
status: living
version: v0.75
last_updated: 2026-07-11
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod]
related:
  - "[[Edu-OS-Vault-Authoring-Protocol-v0.1]]"
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[Vault-Architecture-ADR-v1.0]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/00_PMO/Edu-OS-PMO-and-Master-Index-v0.1.md
tags: [edu-os, pmo, index, register, vault-creation, governance]
---

# Edu OS — PMO & Master Index

> Control surface for Edu OS vault creation. The single register of every document the
> Edu OS vault must contain to be development-ready, and the mechanism that keeps actual
> work aligned to plan. If this index and a registered document disagree on status, the
> document's own frontmatter is authoritative and this index is corrected to match.

## §1 — Charter & Scope Boundary

**In scope (this project):** Author and lock the **complete** Edu OS vault to a
development-ready state — every domain fully specified so engineering can build with no
missing design.

**Amended scope (2026-07-09, founder ruling — S-58 D11):** The six-stage portfolio map
collapses to four. Stage 3 (Development) remains isolated — it was the only stage carrying a
build surface. Stages 4 (Commercial), 5 (Outreach) and 6 (Proposal) **merge into a single
authoring stage**, because all three emit vault prose from one dependency graph: unit
economics constrain pricing, pricing constrains what the narrative may claim, and the
narrative determines how the proposal argues. Isolating them would force three passes over
one graph and guarantee drift between them.

**Consequently the commercial, narrative, and proposal layers are IN SCOPE for this vault**
and governed by this index. This supersedes the original v0.1 charter clause that placed
GTM, pricing, and commercial sequencing in a separate project.

**Out of scope (founder-owned, not this index):** runway, capital structure, fundraise
sequencing, and signed-contract execution.

**Gates carry verbatim** — the condition attached to the collapse and accepted at ratification.
Registers, session recaps, assert-gated writes, per-repo isolation, and the two-register
narrative discipline are unchanged.

**Carried Stage-3 END-bar (OPEN, parallel, Brain-owned):** ≥100 real test users; DD-true
from-zero hosted rebuild (`db push` clean 0001→head + re-runnable seeds); credential
rotation Phase-2; the technical/infra tail. This track gates the **emission** of the minister
proposal, not its **authoring**. Authoring proceeds now; the proposal does not leave the
building until the bar is met.

**Single-source-of-truth rule:** The Edu OS vault is **self-contained**. A developer,
auditor, or due-diligence reviewer opens this one vertical and finds the whole technical
design. The MindFleet Academy Platform folder (`03_Verticals/03_MindFleet-Academy-Platform/`)
is **historical reference only**; its built design is **absorbed** into Edu OS documents
(restated, tagged `BUILT`), never cross-referenced to explain the go-forward system.

**Build-status discipline:** Academy is Phase-1-complete and is Edu OS **Persona 1's
substrate** — nothing more. Every Edu OS requirement is tagged: `BUILT` (exists in the
`academy-*` repos → refactor target) or `FRESH` (MVP requirement → build). Some Persona-1
requirements are themselves `FRESH` (Academy Phase 1 never built them).

**Sequencing principle:** Authoring order is **dependency-driven**, not runway-driven.
Completeness governs.

## §2 — Definition of Development-Ready

A domain is development-ready when it carries: (1) a functional spec, (2) a technical
design, (3) a data model + RLS design, (4) its contracts, (5) governing ADR(s) at
`locked`, (6) explicit `BUILT`/`FRESH` tagging, and (7) no open decision or unresolved
cross-reference blocking build.

The **vault** is development-ready when every MVP-scope register item is at `living` or
`locked`, the Drift Register (§7) is closed, and the Refactor Plan + Fresh-Build Guides
exist.

### §2.1 — Definition of Commercial-Ready

A commercial domain is commercial-ready when it carries: (1) a stated model; (2) quantified
unit economics with every assumption declared and confidence-tagged `High | Medium | Low`;
(3) a procurement-pathway fit — how a government or institutional buyer actually transacts it;
(4) a link to at least one falsifiable proof rung (the five-rung PMF ladder, S-58 D9); and
(5) **no open input masked as a fact.**

The **commercial layer** is commercial-ready when every `09_Commercial` register item is at
`living` or `locked`, and no artifact cites a number whose precondition is unmet.

### §2.2 — Definition of Proposal-Ready

A `10_Narrative-and-Proposal` artifact is proposal-ready when: (1) every claim resolves to a
`09_Commercial` or technical vault document via the Evidence Pack Index (R55); (2) it
**originates no number of its own**; (3) its narrative register (A = internal / B = external)
is declared in frontmatter; and (4) each unmet proof is named, owned, and dated — never
omitted.

### §2.3 — Track Firewall (structural, not stylistic)

`09_Commercial` is **authoritative**: the single source of every commercial number.
`10_Narrative-and-Proposal` is **derived**: it may cite `09_`, and may never originate a claim.

A number invented inside a deck is the single most likely way this company loses credibility
in front of a procurement officer or an economic advisor. The firewall is topological so that
it holds when discipline lapses.

## §3 — Documentation Architecture (physical folder scheme)

Folders are non-colliding and additive. Existing documents are **not** relocated; ADRs
(including data-governance and tenancy) live in `03_ADR` regardless of thematic track. The
register's Track column names the folder a document lives in.

| Folder | Holds | "Complete" means |
|---|---|---|
| 00_PMO | This index, sequence, drift register | Control surface live |
| 01_Vision-and-Scope | Product definition, MVP Scope & Build-Status Map, forcing functions, glossary | The *what* is bounded |
| 02_Specs | Per-domain functional + technical specs (P1 first; then P2–5 + Orchestrator) | Every behaviour specified |
| 03_ADR | Architectural decision records (A1, A2, forward) | Decisions traceable |
| 04_Architecture | System architecture, 8-layer mapping, AI/RAG/tutor, data & governance architecture | The *how* is coherent |
| 05_Data-Model | Consolidated schema/ERD, RLS design, migration & drift-reconciliation plan | Buildable schema |
| 06_Contracts | API / service / governance contracts | Interfaces pinned |
| 07_Governance-and-Compliance | DPDP/consent/guardian, audit & observability | Audit/DD-grade |
| 08_Build-Guides | Refactor plan, fresh-build guides, env/config/deploy, build sequencing | Dev can start |
| 09_Commercial | Unit economics, pricing, business model, competitive position, GTM/procurement, sales motion, support/SLA, commercial risk | Every number sourced, assumption-tagged, procurement-fitted |
| 10_Narrative-and-Proposal | Message architecture, positioning, outreach asset specs, minister proposal, objection handbook, evidence-pack index | Every claim cites `09_` or a technical vault doc; nothing originates here |

## §4 — Master Register

`Stage` ∈ `planned | drafting | draft | living | locked` — the PMO authoring-pipeline axis,
distinct from the closed frontmatter status enum. For documents that exist on disk,
`draft | living | locked` MIRROR the document's own frontmatter `status:` (the canonical enum
`{draft, living, locked, superseded, archived}` is authoritative). `planned | drafting` are
pre-document pipeline states with no on-disk frontmatter. Superseded/archived documents are
tracked via the §7 supersession convention, not this column. `Coverage` = whether the doc
addresses `BUILT`, `FRESH`, or `BOTH`. `Ref` = canonical doc stem where it exists.

| ID | Title | Track | Coverage | Stage | Ref / Location |
|---|---|---|---|---|---|
| R01 | PMO & Master Index | 00_PMO | — | living | this doc |
| R02 | Product Definition & Vision | 01_Vision-and-Scope | BOTH | locked | Edu-OS-Product-Definition-and-Vision-v0.1 |
| R03 | MVP Scope & Build-Status Map (5+1) | 01_Vision-and-Scope | BOTH | locked | Edu-OS-Scope-and-Build-Status-Map-v0.1 |
| R04 | Glossary / Canonical Terminology | 01_Vision-and-Scope | BOTH | locked | Edu-OS-Glossary-and-Canonical-Terminology-v0.1 |
| R05 | System Architecture | 04_Architecture | BOTH | locked | Edu-OS-System-Architecture-v0.1 |
| R06 | 8-Layer Architecture Mapping | 04_Architecture | — | locked | Edu-OS-8-Layer-Mapping-v0.1 |
| R07 | Tenancy, Role & Authorization Model | 03_ADR | BOTH | locked | Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1 |
| R08 | AI / RAG / Tutor Architecture | 04_Architecture | BOTH | locked | Edu-OS-AI-RAG-Tutor-Architecture-v0.1 |
| R09 | Data Architecture | 04_Architecture | BOTH | locked | Edu-OS-Data-Architecture-v0.1 |
| R10 | Governance Architecture (5-stage cycle) | 04_Architecture | BOTH | locked | Edu-OS-Governance-Architecture-v0.1 |
| R11 | P1 — Assessment & Remediation | 02_Specs | BOTH | locked | Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1 |
| R12 | P1 — Tutor / Retrieval / Corpus | 02_Specs | BOTH | locked | Edu-OS-SPEC-P002-Tutor-Retrieval-Corpus-v0.1 |
| R13 | P1 — Learning Experience / Progression | 02_Specs | BOTH | locked | Edu-OS-SPEC-P003-Learning-Experience-and-Progression-v0.1 |
| R14 | P1 — Gamification / Viva / Capstone / Anti-piracy | 02_Specs | BOTH | locked | Edu-OS-SPEC-P004-Gamification-Viva-Capstone-Anti-Piracy-v0.1 |
| R15 | P1 — Parent–Teacher Alerts | 02_Specs | BOTH | locked | Edu-OS-SPEC-P005-Parent-Teacher-Alerts-v0.1 |
| R16 | P2 — Faculty Operations Intelligence | 02_Specs | FRESH | locked | Edu-OS-SPEC-P006-Faculty-Operations-Intelligence-v0.1 |
| R17 | P3 — Institutional Compliance Intelligence | 02_Specs | FRESH | locked | Edu-OS-SPEC-P007-Institutional-Compliance-Intelligence-v0.1 |
| R18 | P4 — Management Decision Intelligence | 02_Specs | FRESH | locked | Edu-OS-SPEC-P008-Management-Decision-Intelligence-v0.1 |
| R19 | P5 — Admissions & Student Lifecycle | 02_Specs | FRESH | locked | Edu-OS-SPEC-P009-Admissions-and-Student-Lifecycle-v0.1 |
| R20 | Master Orchestrator | 02_Specs | FRESH | locked | Edu-OS-SPEC-P010-Master-Orchestrator-v0.1 |
| R21 | Consolidated Schema & ERD | 05_Data-Model | BOTH | locked | Edu-OS-Consolidated-Schema-and-ERD-v0.1 |
| R22 | RLS Policy Design | 05_Data-Model | BOTH | locked | Edu-OS-RLS-Policy-Design-v0.1 |
| R23 | Migration & Live-DB Drift-Reconciliation Plan | 05_Data-Model | BUILT | locked | Edu-OS-Migration-and-Drift-Reconciliation-Plan-v0.1 |
| R24 | Contract Registry (Edu OS) | 06_Contracts | BOTH | locked | Edu-OS-Contract-Registry-v0.1 |
| R25 | Data Governance & Fiduciary | 03_ADR | BOTH | locked | Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0 |
| R26 | DPDP / Consent / Minor-Guardian Design | 07_Governance-and-Compliance | FRESH | locked | Edu-OS-Consent-and-Guardian-Authorization-v0.1 |
| R27 | Audit & Observability Design | 07_Governance-and-Compliance | BOTH | locked | Edu-OS-Audit-Observability-and-Risk-Governance-v0.1 |
| R28 | Refactor Plan (BUILT inventory → scope) | 08_Build-Guides | BUILT | locked | Edu-OS-Refactor-Plan-v0.1 |
| R29 | Fresh-Build Guides | 08_Build-Guides | FRESH | locked | Edu-OS-Fresh-Build-Guide-v0.1 |
| R30 | Environment / Config / Deployment | 08_Build-Guides | BOTH | locked | Edu-OS-Environment-Config-Deployment-v0.1 |
| R31 | Build Sequencing | 08_Build-Guides | BOTH | locked | Edu-OS-Build-Sequencing-v0.1 |
| R32 | Coordination & Master Orchestrator Architecture (Layer 7) | 03_ADR | FRESH | locked | Edu-OS-ADR-P003-Coordination-and-Master-Orchestrator-v0.1 |
| R33 | Tech PMO & Execution Register | 08_Build-Guides | BOTH | active | Edu-OS-Tech-PMO-and-Execution-Register-v0.1 |
| R37 | B2C-Surface Excision & Institutional-Subject Conformance | 03_ADR | BOTH | locked | Edu-OS-ADR-P004-B2C-Surface-Excision-v0.1 |
| R38 | Institution Provisioning & Student Identity | 03_ADR | FRESH | locked | Edu-OS-ADR-P005-Institution-Provisioning-and-Student-Identity-v0.1 |
| R39 | Frontend Experiential Design Invariants | 08_Build-Guides | BOTH | locked | Edu-OS-Frontend-Experiential-Design-Invariants-v0.1 |
| R40 | Frontend Design & Spec Inventory | 08_Build-Guides | BOTH | living | Edu-OS-Frontend-Design-and-Spec-Inventory-v0.1 |
| R41 | Commercial, Narrative & Proposal Execution Register | 00_PMO | n/a | draft | Edu-OS-Commercial-Narrative-and-Proposal-Execution-Register-v0.1 |
| R42 | Unit Economics & COGS Model | 09_Commercial | n/a | living | Edu-OS-Unit-Economics-and-COGS-Model-v0.1 |
| R43 | Pricing Model & Packaging | 09_Commercial | n/a | living | Edu-OS-Pricing-Model-and-Packaging-v0.1 |
| R44 | Business Model & Path to ₹100Cr | 09_Commercial | n/a | living | Edu-OS-Business-Model-and-Path-to-100Cr-v0.1 |
| R45 | Competitive & Category Position | 09_Commercial | n/a | living | Edu-OS-Competitive-and-Category-Position-v0.1 |
| R46 | GTM & Procurement Pathway | 09_Commercial | n/a | living | Edu-OS-GTM-and-Procurement-Pathway-v0.1 |
| R47 | Sales Motion & Proof-Ladder Operationalization | 09_Commercial | n/a | living | Edu-OS-Sales-Motion-and-Proof-Ladder-v0.1 |
| R48 | Support, Implementation & SLA | 09_Commercial | n/a | living | Edu-OS-Support-Implementation-and-SLA-v0.1 |
| R49 | Commercial Risk Register | 09_Commercial | n/a | living | Edu-OS-Commercial-Risk-Register-v0.1 |
| R50 | Message Architecture & Two-Register Doctrine | 10_Narrative-and-Proposal | n/a | living | Edu-OS-Message-Architecture-and-Two-Register-Doctrine-v0.1 |
| R51 | Positioning & Narrative Spine | 10_Narrative-and-Proposal | n/a | living | Edu-OS-Positioning-and-Narrative-Spine-v0.1 |
| R52 | Enterprise Narrative & Investment Thesis | 10_Narrative-and-Proposal | n/a | living | Edu-OS-Enterprise-Narrative-and-Investment-Thesis-v0.1 |
| R53 | Minister Proposal | 10_Narrative-and-Proposal | n/a | draft | Edu-OS-Minister-Proposal-v0.1 |
| R54 | Objection Handbook | 10_Narrative-and-Proposal | n/a | draft | Edu-OS-Objection-Handbook-v0.1 |
| R55 | Evidence Pack Index | 10_Narrative-and-Proposal | n/a | draft | Edu-OS-Evidence-Pack-Index-v0.1 |
| R56 | Deployment Topologies & Custody of the Governance Guarantee | 03_ADR | BOTH | living | Edu-OS-ADR-P006-Deployment-Topologies-and-Custody-v0.1 |

## §4.1 — Source & Legacy Assets (not register deliverables)

Pre-schema files in the Edu OS tree root that are **not** development-ready deliverables and
are **not** tracked in §4. Listed for census completeness — every file in the tree has a
disposition. No relocation (additive-only); the brief is archived once R02 absorbs it.

| File | Nature | Disposition | Register deliverable? |
|---|---|---|---|
| edu-os-vertical-intelligence-brief-v1.0.md | Vision/market source brief (non-canonical type) | **Superseded by R02** (locked 2026-06-21, R02 §8); status: superseded; retained reference-only — behavioural language superseded by R03 §2, GTM out of vault scope | No |
| edu-os-website-content-spec-v1.0.md | Marketing page content spec | **Out of scope** — website/commercial project; not absorbed into the technical vault | No |
| edu-os-developer-integration-spec.md | Frontend wiring for the /mindfleet/edu-os marketing page (no frontmatter, pre-schema) | **Out of scope** — pairs with the website content spec; not absorbed | No |

## §4.2 — Stage-4 Authoring Sequence & Register Conventions

**Coverage column.** `BUILT | FRESH | BOTH` is a build-layer axis and does not apply outside
tracks `01_`–`08_`. Rows R41–R55 carry `n/a` by definition, not by omission.

**Number assignment.** R41 is the next free ID above the highest ID in §4. Known pre-existing
drift: R34 and R36 exist on disk but are absent from the §4 table (flagged in R40 §9, deferred
to the vault-wide VMA sweep). That drift is **not** repaired by this amendment — folding an
unrelated repair into a charter amendment would make the packet unauditable. R41 is safe
regardless, being above the maximum in either set.

**Authority.** R41 is **the Stage-4 plan** (the analog of R33 in the build layer): living,
advancing at milestone gates, not re-litigated mid-stage once set. The vault remains **the
design**. A commercial need beyond R41 is a REGISTER gap; a design need beyond the vault is a
VAULT gap. Neither is papered over inside a pricing sheet, a narrative doc, or a proposal.

**Dependency-ordered sequence** (unit economics precede pricing — a price band whose cost
precondition is unbuilt is a hypothesis, and is labelled as one):

1. **R41** — register skeleton (governs the rest).
2. **Track 09, authoritative:** R42 → R43 → R44; R45 in parallel; then R46 → R47 → R48; R49 last (consumes all).
3. **Track 10, derived:** R50 first (governs the track) → R51 → R52 → R53 → R54 → R55.
4. **R55 closes the stage.** Every claim in R53 resolves to a vault document and a proof, or is
   marked unmet with an owner and a date. This is the artifact that separates a proposal from a pitch.

**Declared open inputs** (written into their artifacts confidence-tagged, never smuggled in):
exact TN ICP via UDISE+ management×grade cut, classes 7–12 (working 20–25 lakh, **Medium**) —
blocks R43 *lock*; optimized COGS actuals (₹20–25 is a design target, not a measurement) —
blocks R42 *lock*; governance-demand signal from a real buyer conversation — feeds R45;
B2B anchor proof, 2–3 transacted schools — blocks *external use* of R43, not its authoring.

## §5 — Authoring Sequence (dependency-ordered)

1. **R01** PMO (this) — done.
2. **Foundation:** R03 Scope & Build-Status Map, R04 Glossary. Everything hangs off scope.
3. **Architecture spine:** R05, R32 (Coordination / Layer-7 ADR — gates multi-agent), R09, R08, R10, R06 (R07 already living).
4. **Data layer:** R21, R22, R23.
5. **Contracts:** R24.
6. **Persona 1 complete:** R11 → living, R12 (A4 resumes here), R13, R14, R15.
7. **Personas 2–5 + Orchestrator:** R16–R20 (depend on R32 — Layer-7 coordination architecture must be decided first).
8. **Governance/compliance detail:** R26, R27 (R25 locked).
9. **Build guides:** R28, R29, R30, R31.

Within a tier, order is flexible. The Refactor Plan (R28) may be pulled earlier if a
spec needs the BUILT inventory to tag accurately.

## §6 — Status & Monitoring Protocol

- Each document moves through the `Stage` axis `planned → drafting → draft → living → locked`;
  the `draft → living → locked` tail mirrors the document's frontmatter `status:`. This
  register is updated to match on every transition.
- Authoring obeys the gated Brain/Hands loop and [[Edu-OS-Vault-Authoring-Protocol-v0.1]]:
  one logical unit per cycle; verify the committed diff; never batch unverified changes.
- The register, not memory or session context, is the authority on "what is planned and
  where each item stands."

## §7 — Drift Register

| # | Drift | Resolution | Status |
|---|---|---|---|
| D1 | Intelligence brief's predictive student-modelling vs A1 no-behavioural-inference-on-minors | R03 confirms no-behavioural-inference design; drift resolved by architecture, reconciliation with R02 deferred as non-blocking | resolved |
| D2 | Built code vs specs (cross-repo audit findings) | Feeds R28 Refactor Plan | open |
| D3 | Academy specs vs Edu OS consolidation (absorb-not-link) | Resolved per-doc as Edu OS docs absorb design | open |
| D4 | Edu OS docs use type tokens `vertical-kb` (×29) + `vertical-adr` (×3) absent from the canonical VMA §6.2 enum; 2 legacy one-offs (`vertical-intelligence-brief`, `website-content-spec`) also unsanctioned | Tokens intentional and consistent, not erroneous. Fix = VMA §6.2 amendment (add `vertical-kb` + `vertical-adr`; grandfather the one-offs) — deferred to a vault-governance pass (canonical/cross-vault scope, outside this project) | open (deferred) |
| D5 | PMO track names collided on number with existing folders (`02_Specs`, `03_ADR`) | Resolved 2026-06-20: adopted non-colliding physical scheme (Option D) — new folders 04–08 added; `02_Specs`/`03_ADR` retained; no migration; §3 + register aligned | resolved |
| D6 | Register Status column used planned/drafting, outside the closed frontmatter status enum {draft, living, locked, superseded, archived}| Resolved 2026-06-20 (PMO v0.3): renamed columnStatus → Stage, defined as the pipeline axis distinct from frontmatter status; §4 + §6 aligned | resolved |

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.75 | 2026-07-11 | **G3 gate passed (S-61).** R50/R51/R52 promoted `draft`→`living`; §4 registry rows mirrored. R53/R54/R55 remain `draft` (emission-gated, G4). Reconciled R51 §4 label to authored title 'Positioning & Narrative Spine' (R52 label was already reconciled in a prior commit). No new artifact authored. | Founder (AG) — with Chief Product Architect |
| v0.74 | 2026-07-11 | **G2 gate passed (S-61).** R45 (Competitive), R46 (GTM/Procurement), R47 (Sales Motion), R48 (Support/SLA) promoted `draft`→`living`; §4 registry rows mirrored (R49 already living). R41 §2.2 amendment (D7 pillar re-weighting) applied. No new artifact authored. | Founder (AG) — with Chief Product Architect |
| v0.73 | 2026-07-11 | **G1 gate passed (S-61).** R43 (Pricing) + R44 (Business Model) promoted `draft`→`living`; §4 registry rows mirrored. R41 §2.1 amendments applied (D3/D5/A4); D7 pillar-1 held pending Arm B. No new artifact authored. | Founder (AG) — with Chief Product Architect |
| v0.72 | 2026-07-11 | R55 authored (draft) — Evidence Pack Index. FINAL Stage-4 artifact; closes Track 10. The branded/printable DD hand-over surface: every external claim + objection-answer mapped to the exact vault artifact + demonstration behind it, each proof marked with its emission-readiness state. Enforces R50 §3.2 (every external claim resolves to source+proof) and makes R53 §9 concrete. Proves depth (15 Stage-4 governed artifacts on the full design vault) without exposing a Register-A number. Vault present/openable, never surrendered as paper. Register B; emission-gated. With R55, Stage-4 authoring is COMPLETE (R42–R55). Atomic transition R55 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.71 | 2026-07-11 | R54 authored (draft) — Objection Handbook. The founder's armour for R53's questions, derived from R49's honest risk register under R50 §3.3 (honest-if-asked). Each objection maps to a real R49 risk; each answer is proof-anchored, truthful, non-defensive, and sanitized of internal risk scores + opsec lines. The Register-B document closest to Register A. Operationalizes the mock-tested move: hard question → exact governing answer + the file behind it. Register B. Atomic transition R54 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.70 | 2026-07-11 | R53 authored (draft) — Minister Proposal. The full-narrative minister-audience document; branded + emission-gated hand-over artifact. Register B, derived from R51 minister-cut + R52 category framing, leading with sovereignty and public value. Every clause traces to Track 09; no Register-A number; detection clause honest-if-asked never headlined. Carries its OWN emission gate (frontmatter emission_gate: G4-blocked + opening statement): ships only when ≥100 users + DD-survivability true (R49 §6). Strictest firewall discipline of the vault — the doc most likely to leave the building. Register B. Atomic transition R53 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.69 | 2026-07-11 | R52 authored (draft) — Enterprise Narrative & Investment Thesis. Register-B investor narrative — the audience mirror-image of R51/R53, where capital efficiency inverts from liability to asset (R50 §1). Category size (one state = ₹100Cr-class; India = ₹1,500Cr-class) stated as size not forecast (R44). Capital efficiency narrated as *shape* — default-alive, capital-buys-speed, software-margin-by-architecture, capital-light-preserves-multiple (R42 §10.1) — with exact margins/COGS held in Register A for an NDA data room, not published. The moat as pricing power (custody + spec-authorship, D1 commoditization validated by a competitor). Why-now convergence externally dated (Annadurai window + DIKSHA EOI + DPDP May-2027 + proven commoditization, one 12-month window). The ask positioned proof-led (Axiom 8); terms/valuation held Register-A/founder-owned. Firewall drop-table (investor-cut: shape kept, numbers→NDA). Register B (derived). Atomic transition R52 planned→draft (row name updated from "Outreach Asset Specification" to the authored title). | Founder (AG) — with Chief Product Architect |
| v0.68 | 2026-07-11 | R51 authored (draft) — Positioning & Narrative Spine. First Register-B application of the R50 doctrine. Core positioning story from the three-claim spine (real+today / only-governed+verify-yourself / proves-learning), audience-segmented across the five stakeholders. Category line ("Intelligence as a Governed System" for education), the one-sentence positioning, the elevator/paragraph/page ladder. Every claim traceable to a Track-09 source; margins dropped, value kept. Register B (derived). Atomic transition R51 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.67 | 2026-07-11 | R50 authored (draft) — Message Architecture & Two-Register Doctrine. Opens Track 10 (derived; cites Track 09, never originates). Fixes the A/B register firewall (R41 §2.3) as the rule R51–R55 are written under: Register A (internal, complete, honest — margins/demo-substrate/detection-clause/founder-solo) never crosses to audience-facing artifacts; Register B (derived, sanitized, claim→proof-traceable). This is the doctrine that makes the DD-Index-to-minister submission safe. Register A. Atomic transition R50 planned→draft. Track-10 directory opened. | Founder (AG) — with Chief Product Architect |
| v0.66 | 2026-07-11 | R49 authored (living) — Commercial Risk Register. Last Track-09 artifact; authored directly to `living` per R41 §5 (a closed risk register is a lie). Consolidates every declared falsifier + open input across R42–R48 into one register, scored (likelihood × impact), owned, mitigated. Carries the structural risks surfaced during authoring but outside any single doc: openclaw opsec exposure (S-59 A2), executor-discipline lessons (A8/A9/A10/A11), the carried Stage-3 END-bar dependencies, and the Arm B pending experiment. G2 GATE: R45–R49 authored. Register-row transition R49 planned→living. | Founder (AG) — with Chief Product Architect |
| v0.65 | 2026-07-11 | R48 authored (draft) — Support, Implementation & SLA. Answers D13's named residual gap (contractual continuity: SLA org + incident response). Bus-factor made contractual: continuity as a system property (vault + gated model) with named incident-response and escalation independent of founder availability. Government-grade SLA (uptime, response, DPDP 72hr breach notification per ADR-P006 D4.2). Implementation model that makes "implement today" keepable at scale: institution onboarding, teacher training (five-stakeholder map), from-zero DD-true rebuild as deployment guarantee. Honest current-state: SLA org is a funded build-out milestone, not a present fact. Register A. Atomic transition R48 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.64 | 2026-07-11 | R47 authored (draft) — Sales Motion & Proof-Ladder Operationalization. The credential-handover "try to break it" demo operationalized (customer engineer runs the ADR-P006 D7 Conformance Suite against the live instance; DB returns 0 rows on cross-tenant query). "Implement today, in-India, ≥100 users" as a commercial instrument. The D9 five-rung proof ladder as the sales script — each rung a gate the buyer watches us clear on their own data. Relationship-heavy, proof-gated motion for the 12–24mo cycle. Register A. Atomic transition R47 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.63 | 2026-07-11 | R46 authored (draft) — GTM & Procurement Pathway. B2G motion: champion (SCERT/Annadurai committee) → pilot MOU → GeM/tender/direct-nomination → district→state, 12–24mo mapped. DIKSHA PAL EOI named as a live procurement surface (R45 sourcing). Five-stakeholder value map (student→parent→teacher→school→minister), each with job-to-be-done + what Edu OS gives + what it contributes to the procurement case. B2B-secondary as faster-cash + reference engine. Register A. Atomic transition R46 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.62 | 2026-07-11 | R45 authored (draft) — Competitive & Category Position. First G2 artifact. Sourced competitive intelligence (2026-07-11): DIKSHA is a content repository whose adaptive layer (PAL) is unbuilt/multi-year/out-for-EOI — we are the layer it is procuring, not its tutor-competitor. Project Indus (Tech Mahindra, 8B, NVIDIA) is a Hindi-first education MODEL — confirms D1 model-commoditization at a competitor's expense, and is politically radioactive in the TVK two-language beachhead. Moat post-OI-1: custody (ADR-P006, market-validated by DPDP-as-tablestakes) + spec-authorship (Annadurai window live) + compounding context; cost-floor in price-below-COGS binary, causal pillar pending Arm B. D8 category verdict carried. Register A. Atomic transition R45 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.61 | 2026-07-11 | R44 authored (draft) — Business Model & Path to ₹100Cr. Three-leg revenue model (D5) on R42 + R43. Re-derives the ₹100Cr path from a stated denominator (TN govt classes 7–12 ≈ 20–25 lakh): saturation @ ₹30/40/50 blended = ₹79/106/132 Cr/yr; ₹100Cr clears at ₹40 blended on the TN government ICP alone. Pan-India ₹1,500 Cr-class TAM as category, not plan. Expansion economics in three separated layers (D6 + A3 correction). Capital thesis: default-alive at ₹4,000/mo; capital buys speed not survival. PMF as the five-rung D9 ladder. Register A; not externally citable. Atomic register transition R44 `planned`→`draft`, Ref set. | Founder (AG) — with Chief Product Architect |
| v0.60 | 2026-07-11 | R43 authored (draft) — Pricing Model & Packaging. Three-SKU ladder (₹30 Core / ₹50 Institution / ₹100 Platform) per D16 as the persona-activation architecture priced. Value spine (D23/D10) over cost; 80–97% modelled margin at optimized COGS, with the A-7 caveat stated. Deployment-priced variants (T0/T1 OpEx, T3 customer CapEx per ADR-P006 D6); GeM-listable per-student unit. B2B anchor (₹150–200, citable only after 2–3 transacted schools, D3); state channel (₹5–15 Cr/state/yr, D5). Pilot-to-scale path as scope expansion at a fixed rate. No externally citable at any status (Register A). Atomic register transition R43 `planned`→`draft`, Ref set. | Founder (AG) — with Chief Product Architect |
| v0.59 | 2026-07-11 | ADR-P006 (R56) draft→living — CPA decide-and-inform; architectural rulings pressure-tested, no vision change; unblocks R43 (Pricing) + R48 (Support/SLA). | Founder (AG) — with Chief Product Architect |
| v0.58 | 2026-07-10 | R42 v0.2→v0.3, corrective. No register-status transition (R42 remains `living`). Closes A9: the v0.2 vault packet left three edits described rather than dictated and the Vault Agent authored §13.3, §14, and both CHANGELOG rows. §13.3's executor text reinstated a causal chain that §6.1 Finding 4 refutes in the same commit; §14's executor text asserted external citability for a Register-A artifact. Both corrected forward — no amend, no revert; a vault whose corrections are invisible is a vault due diligence cannot audit, for the same reason the learning ledger has no reset seam. Also: §11 renumbered and a new §11.4 derives OI-9 (throughput ceiling `44 × req/min`; Business tier ≈44,000 students, ≈4× a rented H100 at zero capex); §3 A-4 corrected for Sarvam's 40% cache discount; F-7 added. Lesson A8+A9 consolidated to R36 Tier-1: **a packet that describes an edit instead of dictating it has not been written yet.** | Founder (AG) — with Chief Product Architect |
| v0.57 | 2026-07-10 | R42 promoted `draft`→`living`. OI-1 closed (Sarvam rate: ₹2.5/₹1.5/₹10 per 1M). §1 updated, §5 Sarvam rows filled, §6.1 Finding 4, OI-3 informational/OI-8 closed/OI-6 dissolved/OI-9 added, §11.1 corrected, §11.2 A4 resolved, §11.4 added, §13 amendments 3–4, §14 status `living`. Register transition R42 `draft`→`living`. `last_updated` drifted stale; corrected in this commit. | Founder (AG) — with Chief Product Architect |
| v0.56 | 2026-07-10 | R42 authored (draft) — Unit Economics & COGS Model. Atomic register transition R42 `planned`→`draft`, Ref set. First artifact in track `09_Commercial` (directory created). Establishes confidence-tag discipline and models COGS as a function of ADR-P006 topology × D16 price-ladder tier, never as a scalar. Measured: fixed infrastructure ₹4,000/mo (`High`); turn shape p50 2.8K in / 1.0K out from a 31–37-request window (`High` on shape, `Low` on volume). Findings: the deployed Mistral-Large-class architecture costs ≈₹551/student-month and clears no price in the ladder (named a demo substrate); "Haiku-class default" does not clear ₹30–50; the ₹20–25 target is reachable at Mistral-Small/Nova-Lite class. Levers re-ranked (model class 30–100× dominant, output discipline 2–3×, caching third), correcting the S-58 optimization ladder. Isolates the single load-bearing experiment (small-model quality behind the substrate) on which D1/D3/D4/D7/R44 jointly depend, and derives the amended D7 pillar-1: cost floor is a consequence of substrate governance, not an independent moat. Corrects D5 (fixed cost ₹4,000/mo not ₹4L; break-even ~26 students not 3 schools; D5 re-tagged Year-2). Fixes the own-vs-rent crossover as a five-condition trigger, zero currently satisfied. Eight open inputs incl. OI-1 (Sarvam-30B rate — blocks lock) and OI-7 (Sarvam DPA — blocks all real-student traffic, per ADR-P006 C7); six falsifiers; three amendments owed to R41 §2 at the G1 gate, recorded rather than silently applied. R42 is not externally citable at `draft`. | Founder (AG) — with Chief Product Architect |
| v0.55 | 2026-07-10 | R56 authored (draft) — ADR-P006 Deployment Topologies & Custody of the Governance Guarantee. Atomic register transition R56 `planned`(implicit)→`draft`, Ref set; row added to §4. Authored under amendment discipline (PMO §1): Stage-4 commercial authoring surfaced a vault gap — the load-bearing claim "the database makes it impossible" assumed Quintuple operates both the database and the model layer, and both premises are now false (Sarvam managed API places a third-party processor in the student-turn path; the B2G motion points at state-hosted and school-on-prem databases where the customer holds superuser, and Postgres superuser bypasses RLS). ADR-P006 closes it: closed topology enum T0–T3; the Custody Invariant (prevention vs detection); FORCE ROW LEVEL SECURITY mandatory + the honest T3 restatement of the claim; the model-processor boundary (five-term DPA precondition, hard boundary data-minimisation, two-provider slot rule with Apache-2.0 self-host fallback); fail-closed abstention; customer-hosted hardware outside the Quintuple BOM; and the customer-runnable Governance Conformance Suite as the attestation seam. Blocks R43 + R48 until `living`; feeds R49; elevates the carried Stage-3 from-zero hosted rebuild to a T3 prerequisite. Cascade C1–C7 open; C7 gates all real-student traffic through any managed inference API. | Founder (AG) — with Chief Product Architect |
| v0.54 | 2026-07-09 | R41 authored (draft) — Commercial, Narrative & Proposal Execution Register, the Stage-4 plan (build-layer analog: R33). Atomic register transition R41 `planned`→`draft`, Ref set. R41 binds the thirteen S-58 ratified inputs (D1–D13) and anomalies A2–A4 with provenance, defines Track-09 (R42–R49, authoritative) and Track-10 (R50–R55, derived) dependency graphs, four milestone gates G1–G4 with exit criteria, and seven confidence-tagged open inputs. G4 (Proposal) is additionally EMISSION-gated by the carried Stage-3 END-bar; the END-bar is referenced by pointer only (R33 + recaps authoritative — no duplication). Opens the Stage-4 authoring sequence per §4.2. | Founder (AG) — with Chief Product Architect |
| v0.53 | 2026-07-09 | **Charter amendment (S-58 D11, founder ruling): the six-stage map collapses to four.** Stages 4/5/6 merge into one authoring stage; commercial, narrative, and proposal layers move IN SCOPE for this vault and are governed by this index, superseding the v0.1 clause that placed GTM/pricing/commercial sequencing in a separate project. Runway/capital/fundraise/contract-execution remain founder-owned and out of scope. Gates carry verbatim (registers, recaps, assert-gated writes, two-register discipline). Carried Stage-3 END-bar recorded as an OPEN parallel Brain-owned track gating proposal EMISSION, not authoring. §2 gains §2.1 Commercial-Ready bar, §2.2 Proposal-Ready bar, §2.3 Track Firewall (09_ authoritative / 10_ derived; 10_ may cite, never originate). §3 gains tracks `09_Commercial` and `10_Narrative-and-Proposal` (additive; nothing relocated). §4 opens rows R41–R55 at `planned` (R41 register; R42–R49 commercial; R50–R55 narrative/proposal), Coverage `n/a` per the new §4.2 convention. §4.2 added: coverage convention, R41 number-assignment rationale (R34/R36 §4-absence drift explicitly NOT repaired here), R41-as-Stage-4-plan authority, dependency-ordered sequence (unit economics before pricing), and the four declared open inputs with their lock-blocking scope. No folders created in this packet; no register document authored yet. | Founder (AG) — with Chief Product Architect |
| v0.52 | 2026-07-01 | Register R39 (Frontend Experiential Design Invariants, 08_Build-Guides, locked) + R40 (Frontend Design & Spec Inventory, 08_Build-Guides, living) — the S-46 frontend design-authoring set. R39 locks the seven experiential design invariants (cinematic-for-comprehension-never-engagement, self-narrating, motion-as-meaning, invisible-pacing/no-timer, component-contract firewall, Emergent 400-credit discipline, governance-rendered) + three founder vision rulings (full-6-built product target, OpenCode-foundation-first Emergent workflow, Quintuple-internal out of DD envelope); each invariant inherits authority from a locked parent (SPEC-P003/P002, ADR-P001/P002/P004). R40 is the living per-surface frontend inventory (7-axis vault sweep) with the demo live-vs-stubbed filter. Registry Stage cells mirror each doc's frontmatter status per the §4 convention. R33 (Tech PMO) NOT edited — its Phase-6 pointer-amendment is owed at the Phase-6 GATE per the phase-gate cadence, not mid-phase. Note: R34/R36 remain absent from this table (pre-existing drift, deferred to the VMA sweep, out of scope here). | Founder (AG) — with Chief Product Architect |
| v0.51 | 2026-06-28 | R38 status `draft` → `locked` — ADR-P005 (Institution Provisioning & Student Identity) ratified and frozen (S-35; vault `cc9c61b` registered it draft, this promotes). Registry cell mirrors the ADR frontmatter `status:` per the §-convention. Freeze-in-place (Authoring-Protocol §8 — no version bump, no rename; content unchanged from the reviewed draft). The build dependency 'R38 locked' (R33 T-6.6 depends-on) is now satisfied — Gate-0 provisioning code may execute against a locked design. | Founder (AG) — with Chief Product Architect |
| v0.50 | 2026-06-28 | Register R38 — ADR-P005 (Institution Provisioning & Student Identity, 03_ADR) added; status draft (registry mirrors frontmatter per the §-convention; promotes to living/locked on ratification). Closes the institution-provisioning design gap ADR-P004 §8 (R37) deferred by name — admin-scoped DEFINER rostering chokepoint (`provision_membership`, substitute-not-drop predicate, adversarial-proof-binding), atomic rostering transaction (auth.admin.createUser pre-confirmed → users mirror → membership → profile → enrollment), explicit Admin-API privilege sanction, roll-number-as-email student identity (name-out, pre-confirmed) + demo/production split. Authored Stage-3 Phase-6 pre-build per amendment discipline (vault `4ab9b00`). Consumed by R33 v1.20 T-6.6/6.7/6.8 (Phase-6 provisioning rows); GAP-6 re-pointed to close via T-6.6. ADR-P004 §8 deferral closure recorded in R38 §1/§7 + the R33 GAP-6 re-point (not PMO-D-tracked — D-table covers drift, not section-level ADR deferrals). | Founder (AG) — with Chief Product Architect |
| v0.49 | 2026-06-24 | R37 status `living` -> `locked` — ADR-P004 v0.3 cascade complete and document locked (vault `7860e30`); the §4 B2C-excision cascade landed across 10 documents (R21/R23/R03/R24/R13/R22/R14/R28/R29 + R11/R19 verified no-ops). Registry now mirrors the ADR's frontmatter `status:` per the §-convention. | Founder (AG) — with Chief Product Architect |
| v0.48 | 2026-06-24 | Register R37 — ADR-P004 (B2C-Surface Excision & Institutional-Subject Conformance, 03_ADR) added; status living. Stage-3 feasibility-reconciliation decision anchoring the B2C-excision cascade; R02/ADR-P002 already lock the institutional subject, this ADR excises the contradicting B2C surface. | Founder (AG) — with Chief Product Architect |
| v0.46 | 2026-06-22 | Register R33 — Tech PMO & Execution Register (Stage-2 execution lane) added; status draft. | AG |
| v0.45 | 2026-06-21 | Counsel clock closed: compliance-counsel sign-off recorded (2026-06-21) for R26 §3 lawful-basis matrix and R27 §4 framework crosswalk + §5 per-persona AI-risk register. Three BUILD-HOLD build-fences lifted; §11/§9 counsel flags converted to dated ratification records; counsel-language de-staled across headers + description blockquotes. R26 (FRESH) + R27 (BOTH) living→locked (freeze-in-place: frontmatter-only, no version bump, no rename). Vault now 31 locked / 1 living (PMO). | Founder (AG) — with Chief Product Architect |
| v0.44 | 2026-06-21 | Authoring-Protocol finalized — §5 folder-column=physical + §8 freeze-in-place codified; promoted draft→living. Closes the VMA hygiene bundle (Ref-norm, folder-drift, conventions all done; D4 deferred). **Edu OS vault authoring complete:** 29 locked / 3 living / 0 draft / 0 planned, governance protocol live. Remaining threads outside this stream: R26/R27 counsel-gated lock; D4 canonical VMA enum pass. | Founder (AG) — with Chief Product Architect |
| v0.43 | 2026-06-21 | VMA hygiene — (1) folder-column drift fixed: R07/R25/R32 (all 3 ADRs) folder cells → 03_ADR (physical semantics; column now uniformly true). (2) Drift D4 characterized precisely (vertical-kb ×29, vertical-adr ×3 absent from canonical VMA §6.2) and deferred to a vault-governance pass; 2 legacy one-offs grandfathered. | Founder (AG) — with Chief Product Architect |
| v0.42 | 2026-06-21 | VMA hygiene (1/2) — PMO Ref-column normalization: R07/R11/R25 abbreviated Refs expanded to full filename stems (Ref == filename == wikilink). Register metadata only; no doc content touched (locked docs unaffected). | Founder (AG) — with Chief Product Architect |
| v0.41 | 2026-06-21 | Vertical Intelligence Brief v1.0 retired — status locked→superseded (R02 having locked; R02 §8 clause fired). Non-register (§4.1), retained reference-only; behavioural language already superseded by R03 §2, GTM out of scope. §4.1 disposition updated to completion. | Founder (AG) — with Chief Product Architect |
| v0.40 | 2026-06-21 | LOCK PASS — 27 design documents (R02–R24, R28–R31) living→locked, freeze-in-place (status flip only; no version bump, no rename). R01 (PMO, living master index), R26 (Consent) and R27 (Audit/Observability) deliberately held living — R26/R27 await compliance-counsel sign-off on their BUILD-HOLD sections. Vault now 29 locked / 3 living / 0 draft / 0 planned. | Founder (AG) — with Chief Product Architect |
| v0.39 | 2026-06-21 | R23 M8 clarified pre-lock — government-aggregate lane (core infra, Phase-2/needs M2) separated from surfacing views (post-persona, Phase-5), aligning R23 with R31's two-phase realisation. Closes the queued M8-wording item; no R23 version bump (freeze-in-place). | Founder (AG) — with Chief Product Architect |
| v0.38 | 2026-06-21 | Pre-lock staleness sweep — stale forward-ref status labels corrected (R20/R26/R27 planned→living; R32/ADR-P003 planned→locked) across R05, R16–R19, R26 to match current production statuses. Errata only; no design change; document versions unchanged (filename-encoded, no rename). | Founder (AG) — with Chief Product Architect |
| v0.37 | 2026-06-21 | Promote pass — R02 (Vision), R04 (Glossary), R30 (Env/Config/Deploy), R31 (Build Sequencing) draft→living, validated against the complete authoring set (R31 walk re-checked, unchanged by R02/R04). All non-locked documents now living. | Founder (AG) — with Chief Product Architect |
| v0.36 | 2026-06-21 | R04 Glossary & Canonical Terminology authored (draft). Seven-group domain vocabulary index — each term a one-line canonical definition + owning doc; scope = domain + domain-facing classification tags, authoring-mechanics vocab (status/type/Stage) deferred to the Authoring-Protocol; reference-down with supremacy clause; 8-layer entry uses canonical neutral roles. Closes the authoring set — zero planned items remain. Atomic register transition R04 planned→draft (Coverage BOTH, Ref set). | Founder (AG) — with Chief Product Architect |
| v0.35 | 2026-06-21 | R02 Product Definition & Vision authored (draft, apex vision-tier doc). Absorbs the product-vision half of the Vertical Intelligence Brief v1.0; applies three locked fixes (govt aggregate-only, concept-grain remediation, comprehension-only line); brief's behavioural-language reconciliation made explicit, deferring enumerated exclusions to R03 §2; GTM excluded; reference-down discipline (no scope/architecture/mechanics re-authored); records brief supersession (archives at R02 lock) + closure of Drift D1's R02 leg on lock. Register: R02 planned→draft (Coverage BOTH, Ref set); R30 Ref backfilled (Packet 5 omission corrected). | Founder (AG) — with Chief Product Architect |
| v0.34 | 2026-06-21 | R31 Build Sequencing authored (draft, design grain). End-to-end dependency walk → Phase 0–6 roadmap (baseline/freeze → security spine M1–M3 → core domain M4–M8-lane → personas → RLS regen M9-last → govt surfacing → frontend-flagged); per-phase contract-freeze + QA gates (compliance-invariant + RAGAS + contract-tests); Redis at Phase 3. Walk findings surfaced: M9 after personas; govt channel in two phases (R23 M8 wording fix → VMA pass). Atomic register transition R31 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.33 | 2026-06-21 | R30 Environment, Config & Deployment authored (draft, design grain). Three parity environments; Postgres-of-record + Redis-ephemeral with boundary rules (Mongo excluded); LiteLLM→Bedrock config-driven swap seam; per-repo deploy + mandatory test-gates; observability minimised + audit-distinct (R27 §3); scale-by-infra-upgrade invariant; India-region residency; instantiation deferred to Stage-2 technical PMO. Opens env/deploy lane. Atomic register transition R30 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.32 | 2026-06-21 | R26 + R27 promoted draft→living with BUILD-HOLD annotations on the counsel-gated sections (R26 §3 lawful-basis matrix; R27 §4 crosswalk + §5 AI-risk register) — dev-ready-but-build-fenced, lock-gated on compliance-counsel sign-off. Review pass complete: 23/23 drafts now living. Remaining for dev-ready: author synthesis docs R30→R31→R02→R04. | Founder (AG) — with Chief Product Architect |
| v0.31 | 2026-06-21 | R05 + R03 stale-ref sweep (resolved-but-stale forward-refs corrected: R05 R32-status + scope-isolation; R03 Drift-D5) and promoted draft→living. 21/23 drafts now living; R26/R27 (counsel BUILD-HOLD) remain. | Founder (AG) — with Chief Product Architect |
| v0.30 | 2026-06-21 | Bulk promotion: 19 documents draft→living (R06, R08–R10, R12–R24, R28, R29). D1 drift reconciled. Tier-7 persona specs + architecture + data-model + contracts + build-guides all at living. 22/31 items now living. | Founder (AG) — with Hands |
| v0.29 | 2026-06-20 | Design tier complete (27/31 drafted). R30 coverage BUILT→BOTH. Session wrapped; design-complete recap authored. Next session: draft→lock review + synthesis docs R30→R31/R02/R04 (gated on counsel sign-off for R26/R27). | Founder (AG) — with Chief Product Architect |
| v0.28 | 2026-06-20 | R29 Fresh-Build Guide packet 1/3 authored (draft): scope + joint R28/R29 KEEP/FRESH coverage check + standard column/RLS convention; 3 dispositions resolved to R28; R28 inventory amendment flagged. DDL in packets 2–3. Atomic register transition R29 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.27 | 2026-06-20 | R28 Refactor Plan authored (draft); deployed P1-substrate tagged KEEP/WIRE/EXTEND/REBUILD against R21/R22/R23 target, cross-referenced to M1–M10; FRESH routed to R29. Opens tier 9. Atomic register transition R28 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.26 | 2026-06-20 | R27 Audit, Observability & Risk Governance authored (draft); hash-chained audit + RFC-3161/WORM anchoring, audit/observability separation, DPDP+NAAC crosswalk (counsel-flagged), per-persona EU-AI-Act risk register (invariants = high-risk controls). Closes tier 8. Atomic register transition R27 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.25 | 2026-06-20 | R26 Consent & Guardian Authorization authored (draft); DPDP institution-as-Fiduciary consent, lawful-basis matrix (counsel sign-off flagged), guardian-consent gating for R15/R19, consent event-ledger replacing BUILT boolean, withdrawal semantics. Opens tier 8. Atomic register transition R26 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.24 | 2026-06-20 | R20 Master Orchestrator spec authored (draft). Four-component model (Router, Token Manager, Dispatch, Conflict-Resolution). C12 coordination contract. Per-persona routing table. Evaluator-seam dispatch for P3/P4. Fail-closed + circuit breaker + human escalation. Scope-isolation invariant (D-7) with CI-gate proof. Spec-grain request/response shapes. **Tier-7 persona spec set complete (P1–P5 + Orchestrator).** Atomic register transition R20 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.23 | 2026-06-20 | R19 P5 Admissions & Student Lifecycle authored (draft); individual-grain consent-gated persona; evaluator seam deliberately omitted (EU-AI-Act high-risk avoidance); HITL-hard admissions; grain spectrum complete. Personas P2–P5 done; only R20 Orchestrator remains. Atomic register transition R19 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.22 | 2026-06-20 | R18 P4 Management Decision Intelligence authored (draft); aggregate-only + k-anonymity floor (parameter delegated to ADR-P001) as structural control; second D-5 evaluator-seam instantiation; eight-field template holds. Atomic register transition R18 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.21 | 2026-06-20 | R17 P3 Institutional Compliance Intelligence authored (draft); first D-5 evaluator-seam instantiation; eight-field template holds with no ninth field (post-R16 lock granularity confirmed). Atomic register transition R17 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.20 | 2026-06-20 | ADR-P003 locked v1.0; D-4 reconciled to 8 fields (R16 §9 flags adopted). R32 atomic register transition draft→locked. R25/R07 Refs flagged for VMA v1.3 normalization (version-less drift). | Founder (AG) — with Chief Product Architect |
| v0.19 | 2026-06-20 | R16 P2 Faculty Operations Intelligence authored (draft); first tier-7 persona; atomic register transition R16 planned→draft. Surfaces proposed ADR-P003 D-4 extension (3 fields) pending reconciliation before ADR lock. | Founder (AG) — with Chief Product Architect |
| v0.18 | 2026-06-20 | R15 P1 Parent–Teacher Alerts authored (draft); atomic register transition R15 planned→draft. Persona 1 spec set complete (R11–R15). | Founder (AG) — with Chief Product Architect |
| v0.17 | 2026-06-20 | R14 P1 Gamification/Viva/Capstone/Anti-Piracy authored (draft); atomic register transition R14 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.16 | 2026-06-20 | R13 P1 Learning Experience & Progression authored (draft); atomic register transition R13 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.15 | 2026-06-20 | R11 remediated to living v0.2 (single-source: Academy wikilinks removed/absorbed; pre-PMO IDs renumbered; AR-Q2 resolved). Register transition R11 draft→living. | Founder (AG) — with Chief Product Architect |
| v0.14 | 2026-06-20 | R12 P1 Tutor/Retrieval/Corpus authored (draft); parked decision spine resolved (audit→R10/R21, drift→C5, synthetic→out-of-scope; section-scoped retrieval wired). Atomic register transition R12 planned→draft, Ref → Edu-OS-SPEC-P002-Tutor-Retrieval-Corpus-v0.1. | Founder (AG) — with Chief Product Architect |
| v0.13 | 2026-06-20 | R24 Contract Registry authored (draft); atomic register transition R24 planned→draft, Ref → Edu-OS-Contract-Registry-v0.1. Contracts tier closed. | Founder (AG) — with Chief Product Architect |
| v0.12 | 2026-06-20 | R23 Migration & Drift-Reconciliation Plan authored (draft); atomic register transition R23 planned→draft. Data-model tier closed. | Founder (AG) — with Chief Product Architect |
| v0.11 | 2026-06-20 | R22 RLS Policy Design authored (draft); atomic register transition R22 planned→draft, Ref → Edu-OS-RLS-Policy-Design-v0.1. | Founder (AG) — with Chief Product Architect |
| v0.10 | 2026-06-20 | R21 Consolidated Schema & ERD authored (draft); atomic register transition R21 planned→draft, Ref → Edu-OS-Consolidated-Schema-and-ERD-v0.1. Data-model tier opened. | Founder (AG) — with Chief Product Architect |
| v0.9 | 2026-06-20 | R06 8-Layer Mapping authored (draft); atomic register transition R06 planned→draft, Ref → Edu-OS-8-Layer-Mapping-v0.1. Architecture tier closed. | Founder (AG) — with Chief Product Architect |
| v0.8 | 2026-06-20 | R10 Governance Architecture authored (draft); atomic register transition R10 planned→draft, Ref → Edu-OS-Governance-Architecture-v0.1. | Founder (AG) — with Chief Product Architect |
| v0.7 | 2026-06-20 | R08 AI/RAG/Tutor Architecture authored (draft); atomic register transition R08 planned→draft, Ref → Edu-OS-AI-RAG-Tutor-Architecture-v0.1. | Founder (AG) — with Chief Product Architect |
| v0.6 | 2026-06-20 | R09 Data Architecture authored (draft). Register transition atomic with authoring commit: R09 planned→draft, Ref → Edu-OS-Data-Architecture-v0.1. | Founder (AG) — with Chief Product Architect |
| v0.5 | 2026-06-20 | Register sync to disk (atomic-update correction). R05 planned→draft (System Architecture authored; Ref → Edu-OS-System-Architecture-v0.1). R32 planned→draft (ADR-P003 authored; Ref → Edu-OS-ADR-P003). Going forward, Stage transitions ride with the authoring commit per §6. | Founder (AG) — with Chief Product Architect |
| v0.4 | 2026-06-20 | Added R32 — Coordination & Master Orchestrator Architecture (Layer 7; Edu-OS-ADR-P003; FRESH). Closes the dependency gap: the inherited Academy FLAG-COORD gate requires a Layer-7 ADR before any multi-agent build. Sequenced in the architecture spine after R05; R16–R20 recorded as dependent. | Founder (AG) — with Chief Product Architect |
| v0.3 | 2026-06-20 | Maintenance (post EOS-VERIFY census reconciliation). Renamed register Status → Stage, defined as pipeline axis distinct from frontmatter status enum (D6 resolved). R12 drafting→planned (no doc on disk; baseline+spine done, paused). Added §4.1 Source & Legacy Assets (3 root files dispositioned). Register certified accurate vs disk. | Founder (AG) — with Chief Product Architect |
| v0.2 | 2026-06-20 | Maintenance. Aligned §3 + register to the non-colliding physical folder scheme (D5 resolved — Option D). R03 planned→draft. | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Initial PMO & Master Index. Charter locks this project's scope (complete Edu OS vault to dev-ready; runway/GTM out of scope) and the single-source-of-truth rule. Defines development-ready bar, target documentation architecture (9 tracks), the 31-item Master Register, dependency-ordered authoring sequence, monitoring protocol, and Drift Register. | Founder (AG) — drafted with Chief Product Architect |
