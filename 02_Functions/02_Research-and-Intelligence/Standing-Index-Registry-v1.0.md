---
title: Standing Index Registry v1.0
type: registry
status: living
version: v1.0.1
canon_version: v1.0.1
last_updated: 2026-05-27
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
access: full-read-all-team
priority: P0
persona_routing:
  - researchpod
  - masterpod
parent_document:
  - "[[Research-and-Intelligence-Blueprint-v1.0]]"
related:
  - "[[Research-and-Intelligence-Blueprint-v1.0]]"
  - "[[researchpod-Scope-v1.0]]"
  - "[[Vault-Master-Architecture-v1.2]]"
  - "[[I-equals-MC2]]"
  - "[[Domain-Intelligence-Council-v1.0]]"
vault_path: Quintuple-KB/02_Functions/02_Research-and-Intelligence/Standing-Index-Registry-v1.0.md
tags: [registry, standing-index, research-intelligence, researchpod, compounding-intelligence, p0]
---
# Standing Index Registry v1.0
> The governing instrument for every Standing Index researchpod maintains. It fixes the authoritative index set and its live state, locks the common schema each index inherits, and codifies the maintenance law that prevents silent staleness.
## Table of Contents
1. [Purpose & Role in the Compounding Mechanism](#1--purpose--role-in-the-compounding-mechanism)
2. [The Registry](#2--the-registry)
3. [The Common Standing-Index Schema](#3--the-common-standing-index-schema)
4. [Maintenance Protocol](#4--maintenance-protocol)
5. [Index Lifecycle](#5--index-lifecycle)
6. [Domain 6 Exclusion](#6--domain-6-exclusion)
7. [Version Control & Amendment](#7--version-control--amendment)
---
## §1 — PURPOSE & ROLE IN THE COMPOUNDING MECHANISM
A Cadence Briefing is a snapshot. A Standing Index is a compounding asset. This distinction, established in [[Research-and-Intelligence-Blueprint-v1.0]] §1.5, is the reason this Registry exists.
researchpod is the primary **builder** of the C layer of [[I-equals-MC2]] — the institutional context that, when M (the model) is held constant, is the variable that compounds. The eight Standing Indexes are the structural mechanism by which that compounding happens: each is a living document accumulating what is true in its domain, when it became true, what changed it, and which sources support each claim. Without disciplined indexes, C across the company is whatever the Founder happens to recall in a given session — brittle, resetting, and un-auditable at Series A diligence. With them, C is an institutional asset that grows on a committed cadence.
This Registry does three things and only three:
1. **Names** the authoritative set of Standing Indexes and tracks their live state (§2).
2. **Locks** the common schema every index inherits, so the corpus stays coherent and queryable rather than drifting into eight incompatible shapes (§3).
3. **Codifies** the maintenance law that keeps indexes from silently going stale and degrading the vault's signal quality (§4).
**Authority relationship.** The parent is the Blueprint. The Blueprint's Appendix B is the architecture authority for *which* indexes exist; when the Registry and Appendix B diverge on the index set, Appendix B wins and the Registry re-aligns. The Registry is the authority for live **state** (status, last-maintained, next-due) and for the common **schema**.
---
## §2 — THE REGISTRY
The authoritative set is eight Standing Indexes across six of the seven intelligence domains. Domain 6 carries no Standing Index by design (§6).
This table is a **live tracker.** researchpod updates the Status, Last Maintained, and Next Due columns continuously as indexes are authored and maintained. Such updates are not version bumps (§7.2).
| # | Standing Index | Domain | Cadence Floor | Priority | Owner / Consumers | Status | Last Maintained | Next Due |
|---|---|---|---|---|---|---|---|---|
| 1 | Market-Intelligence-Index-v1.0 | 1 — Market Intelligence | Monthly | — | researchpod / [[masterpod]], [[cmopod]], [[salespod]] | 🟡 Not yet authored | — | — |
| 2 | India-AI-Governance-Index-v1.0 | 2 — Regulatory Monitoring | Monthly | most-urgent regulatory | researchpod / [[legalpod]] (consumer) | 🟡 Not yet authored | — | — |
| 3 | Vertical-Intelligence-Index — Distribution | 3 — Vertical Intelligence | Quarterly (monthly when active) | — | researchpod / [[masterpod]], [[salespod]] | 🟡 Not yet authored | — | — |
| 3b | Vertical-Intelligence-Index — Agri-OS | 3 — Vertical Intelligence | Quarterly (monthly when in active sales motion) | New candidate vertical, not yet in Canonical-Facts §7 vertical roster — flagged for masterpod review, see note below | researchpod / [[masterpod]], [[salespod]] | 🔵 Authored — awaiting activation trigger | 2026-09-17 | 2026-12-17 |
| 4 | Vertical-Intelligence-Index — Education | 3 — Vertical Intelligence | Quarterly (monthly when active) | partly captured in [Edu-OS-Reconnaissance-Methodology](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Edu-OS-Reconnaissance-Methodology.md) | researchpod | 🟡 Not yet authored | — | — |
| 5 | College-Customer-Intelligence-Index-v1.0 | 4 — Customer Intelligence | Weekly (active Academy sales cycle) | P0 — gated to before Academy sales outreach | researchpod / [[salespod]] | 🔵 Authored — awaiting trigger | — | — |
| 6 | Distributor-Customer-Intelligence-Index-v1.0 | 4 — Customer Intelligence | Biweekly (active Distributor OS sales) | P1 | researchpod / [[salespod]] | 🟡 Not yet authored | — | — |
| 7 | State-Level-Education-Intelligence-Index-v1.0 | 5 — Edu-OS Reconnaissance | Monthly | P1 | researchpod (Edu OS Researcher operationally) | 🟡 Not yet authored | — | — |
| 8 | Organisational-Pattern-Library-v1.0 | 7 — Organisational Learning | After each [[pmopod]] retrospective cycle | P2 — gated to first retrospective | researchpod (synthesises pmopod input) | 🟡 Not yet authored | — | — |
**Status legend:** 🟡 Not yet authored · 🔵 Authored — awaiting activation trigger (cadence not started; see §5.1–§5.2) · 🟢 Active (authored, maintained on cadence) · 🟠 Overdue (cadence missed — see §4.3) · ⚪ Dormant (domain/vertical de-activated — §5.4).
All indexes live under `06_Research/<domain-folder>/` per Blueprint Appendix B. This Registry, being the governing protocol rather than an intelligence artefact, lives in the Research function folder.

> **Note on Agri-OS (added 2026-09-17):** This entry covers a newly
> authored, locked Vertical Intelligence Brief for a candidate
> "Agri-OS" vertical (`06_Research/03_Vertical-Intelligence/Agri/`).
> Agri-OS does not currently appear in [[Canonical-Facts-v2026-05]]
> §7's vertical roster (Distributor OS, Academy, Pharma-OS,
> Logistics-OS, Collections-OS, Clinic-OS, Edu-OS). Per the canon-
> write gate, researchpod cannot add it to that roster — this
> registry entry documents that research work exists, not that the
> vertical is canonically activated. If the research findings warrant
> promotion, a PROPOSAL packet to masterpod/Strategy is the correct
> next step, separate from this registry update.
>
> **Also flagged for masterpod attention:** this registry's Domain 3
> section does not currently list Pharma-OS, Logistics-OS, or
> Collections-OS, despite locked Vertical Intelligence Briefs existing
> for all three since 2026-05-30. This predates this session and is
> not corrected here — surfaced for a decision on whether a registry
> cleanup pass is warranted.
---
## §3 — THE COMMON STANDING-INDEX SCHEMA
Every Standing Index inherits the structure below. The schema is not optional house style — it is the precondition for the eight indexes to function as one coherent, queryable, fine-tunable corpus rather than eight divergent documents. An index that does not follow this schema is returned for alignment.
### 3.1 Index Frontmatter
Every Standing Index carries standard [[Vault-Master-Architecture-v1.2]] §8 frontmatter, plus these index-specific fields:
```yaml
type: standing-index
domain: [1-7]
cadence: [weekly | biweekly | monthly | quarterly | event-triggered]
maintenance_status: [active | overdue | dormant]
last_maintained: YYYY-MM-DD
next_due: YYYY-MM-DD
consumers:
  - [persona]
```
### 3.2 Index Body Structure
Every Standing Index body has four mandatory sections in this order:
**Header block** — domain, cadence, owner, consumers, last maintained, next due, maintenance status. A consumer reading the top of the file knows immediately how fresh the intelligence is.
**§A — Current State.** The canonical claims table. This is the heart of the index: what is true in the domain right now. Customer and entity indexes may organise §A as a set of entity profiles rather than a flat claims table — the profile-oriented variant defined in §3.5. Both organisations satisfy the per-claim quality rules in §3.3.
| Claim | Type | Confidence | Source | Date Established | Last Verified |
|---|---|---|---|---|---|
| [the claim] | Fact / Hypothesis | High / Medium / Low | [cited, dated source] | YYYY-MM-DD | YYYY-MM-DD |
**§B — Change Log.** The temporal record — what changed, when, and what it superseded. This is what makes the index a *compounding* asset rather than a snapshot: it preserves not just current state but the history of how that state evolved.
| Date | Change | Superseded | Source |
|---|---|---|---|
**§C — Open Questions / Watch Items.** Known unknowns and signals being monitored but not yet resolved into Current-State claims.
**§D — Sources Registry.** Every source cited anywhere in the index, dated, with link or citation. No claim references a source absent from this registry.
### 3.3 Per-Claim Quality Rules
Each Current-State claim and each Change Log entry must satisfy all five output quality standards from Blueprint §5.4, applied at the claim level:
1. **Fact vs hypothesis labelled** — the Type column is mandatory, never blank.
2. **Sourced and dated** — an unsourced claim is invalid by construction and must not be entered.
3. **Confidence declared** — High / Medium / Low on every non-trivial claim.
4. **Recommendation explicit** where one is warranted (carried in §C or surfaced to the relevant consumer, not buried in a claim).
5. **Length calibrated** — claims are stated tightly; the index is not padded, and stale material is moved to the Change Log rather than left to inflate Current State.
### 3.4 Why a Shared Schema
The alternative — letting each index define its own structure — was considered and rejected. Divergent structures make the eight indexes un-queryable as a set, fragment the retrieval pattern researchpod's KB routing depends on, and corrupt the Phase 6 fine-tuning corpus, where structural consistency is what lets a model learn the *shape* of Quintuple intelligence rather than memorising eight idiosyncratic formats. The schema is a one-time discipline that pays compounding returns.

### 3.5 Current-State Organisation — Two Valid Variants

The §A Current-State section admits two organisations. Both are canonical and both satisfy §3.3 in full; the choice is determined by what the index accumulates, not by author preference.

**Claim-oriented (default).** §A is a single flat claims table per §3.2. Used by domain-state indexes — Market Intelligence, India-AI-Governance, Vertical Intelligence — where the index accumulates claims about an evolving external domain and no natural entity partitions the state.

**Profile-oriented (variant).** §A is organised as a set of entity profiles — one per tracked entity (a college, a distributor, an institution) — each carrying its own claims block that satisfies §3.3 in full: every claim labelled Fact/Hypothesis, sourced, dated, confidence-declared. Used by Customer and entity indexes — College-Customer-Intelligence, Distributor-Customer-Intelligence — where the index accumulates intelligence about discrete, enumerable entities and the entity is the natural unit of retrieval and consumption by [[salespod]].

The variant changes only the organisation of §A. The per-claim discipline (§3.3), the frontmatter (§3.1), the §B Change Log, §C Open Questions, §D Sources Registry, and the maintenance law (§4) are identical across both. An index using the profile-oriented organisation while preserving §3.3 at the claim level is schema-compliant.

This variant was surfaced by the first concrete index authored under this Registry ([[College-Customer-Intelligence-Index-v1.0]]) and is folded in here so the schema documents both organisations rather than forcing entity intelligence into a flat table that fragments retrieval.
---
## §4 — MAINTENANCE PROTOCOL
### 4.1 Cadence Floors
The cadences in §2 are **floors, not ceilings.** Active operational urgency raises them. The canonical case: College-Customer-Intelligence-Index moves from its monthly floor to **weekly** during an active Academy sales cycle, because the index is being actively consumed by [[salespod]] and stale data costs real pipeline. Cadence-raising is logged (§5.3).
### 4.2 What "Maintained" Means
An index is maintained when, on its cadence, researchpod: (a) reviews every Current-State claim and re-verifies or updates it; (b) records any change in §B Change Log with source and date; (c) updates `last_maintained` and `next_due` in the header and frontmatter; and (d) confirms the §D Sources Registry covers every cited source. A "touch" that does not re-verify claims is not maintenance.
### 4.3 Escalation Ladder
Per Blueprint §3B Output Type 2. An unmaintained index degrades the vault's signal quality because consumers read it assuming current state without knowing the state is stale — the exact failure researchpod exists to prevent.
| Condition | Consequence |
|---|---|
| One missed cadence | Flagged in the next weekly Cadence Briefing; index marked 🟠 Overdue. |
| Two consecutive misses | Explicit Founder notification. |
| Three consecutive misses | Function review under Blueprint §7 — the function itself is failing, not just a deliverable. |
### 4.4 Staleness Disclosure
Every index header displays `last_maintained` and `next_due`. An overdue index is visibly flagged 🟠 so no consumer mistakes stale intelligence for current. Freshness is never implicit.
---
## §5 — INDEX LIFECYCLE
### 5.1 Authoring Gate
An index is authored when its Blueprint §6 trigger fires — operational, not calendar-only. College-Customer-Intelligence-Index is gated to *before Academy sales outreach begins*; Distributor-Customer-Intelligence-Index to *before the Distributor OS pipeline formalises*; and so on per the Blueprint. The Registry's Status column reflects which gates have fired.
### 5.2 Activation
On authoring, the index moves `status: draft → active`, `maintenance_status: active`, the cadence clock starts, and `next_due` is set per the floor cadence. The Registry table row updates to 🟢.
### 5.3 Cadence-Raising
When an index enters active consumption (e.g., an active sales motion), its cadence rises from floor to active rate. The change is logged in the index's §B Change Log and reflected in the Registry's Cadence column with the active rate noted. It reverts to floor when the active motion ends.
### 5.4 Retirement / Dormancy
When a domain or vertical de-activates, its index moves to ⚪ Dormant — **not deleted.** It is preserved (and, if superseded, archived per [[Vault-Master-Architecture-v1.2]] supersession rules), because the accumulated intelligence retains value and the vertical may reactivate. A dormant index carries no live cadence and triggers no escalation.
---
## §6 — DOMAIN 6 EXCLUSION
Domain 6 (Academic & Technical Research) has **no Standing Index by design.** It produces flag-level handoffs — Awareness / Assess / Act — to [[ctopod]] per Blueprint §5.6. The canonical store of technical-adoption decisions sits in `02_Functions/03_Engineering-and-Technology/`, not in a research index.
The rationale is structural: Domain 6 signals are consumed as *decisions* (adopt this technique, defer that one), not accumulated as standing domain *state*. A Standing Index is the right vessel for "what is true in this domain over time"; a flag handoff is the right vessel for "this development requires an engineering decision." Forcing Domain 6 into the index pattern would duplicate Engineering's decision record and blur the researchpod/ctopod ownership boundary.
---
## §7 — VERSION CONTROL & AMENDMENT
### 7.1 Amendment Authority
Founder only, consistent with [[Research-and-Intelligence-Blueprint-v1.0]] §7.
### 7.2 Minor vs Major
| Increment | Trigger |
|---|---|
| **Not a version change** | Routine live-state updates to the §2 table — marking an index authored, updating Last Maintained / Next Due / Status. This is the document performing its function as a live tracker. |
| **Minor (v1.x)** | Schema clarification (§3) that does not change the mandatory structure; addition of a status-legend value; escalation-ladder wording refinement. |
| **Major (v2.0+)** | Adding or removing an index from the authoritative set (requires Blueprint Appendix B sync first); changing the mandatory common-schema structure (§3.2); changing the escalation ladder (§4.3). |
### 7.3 Companion Synchronisation
The Registry's index set (§2) must stay synchronised with Blueprint Appendix B. On divergence, Appendix B is the architecture authority and the Registry re-aligns. The Registry remains authoritative for live state and the common schema. When an index is authored, its Registry row updates and the index's own frontmatter must declare this Registry as governing.
---
## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-05-26 | Initial authoring. Establishes the authoritative eight-index registry as a live-state tracker (§2); locks the common Standing-Index schema — frontmatter, four-section body (Current State / Change Log / Open Questions / Sources), and per-claim quality rules (§3); codifies the maintenance protocol with cadence-floors, the maintained-definition, the miss→notify→review escalation ladder, and staleness disclosure (§4); defines the index lifecycle from authoring gate through dormancy (§5); documents the Domain 6 no-index design and rationale (§6); sets Founder-only amendment authority with the live-state-update-is-not-a-version-bump rule (§7). Index set and cadences sourced from [[Research-and-Intelligence-Blueprint-v1.0]] Appendix B and §5.2. Authored draft pending Founder review for promotion to active. | Founder (Anand Ganesan) — co-authored with the AI Chief Architect |
| v1.0.1 | 2026-05-27 | Repoint VMA wikilink v1.0→v1.1 (hygiene; no content change). | Founder |
| v1.0 | 2026-05-27 | Activated (draft→active). (1) Folded in §3.5 (Current-State Organisation — Two Valid Variants), acknowledging the profile-oriented §A organisation used by Customer/entity indexes (surfaced authoring [[College-Customer-Intelligence-Index-v1.0]]) alongside the default claim-oriented organisation; §3.3 per-claim rules and §3.2 four-section body unchanged; added a §3.2 §A pointer to §3.5. (2) Added 🔵 status-legend value (Authored — awaiting activation trigger) closing the gap between 🟡 and 🟢; updated §2 College row 🟡→🔵 to reflect that the index is authored as a template with activation gated to Academy outreach per §5.1–§5.2. canon_version held at v1.0 as first activation. | Founder (Anand Ganesan) — co-authored with the AI Chief Architect |
---
*The governing instrument for researchpod's compounding C-layer contribution. When this Registry conflicts with [[Research-and-Intelligence-Blueprint-v1.0]] on the index set, the Blueprint wins; the Registry re-aligns.*
