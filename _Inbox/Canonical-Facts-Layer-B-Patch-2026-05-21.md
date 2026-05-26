---
title: Canonical-Facts-v2026-05 — Layer B Patch
type: vault-patch
status: pending-application
last_updated: 2026-05-21
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
purpose: >
  Surgical patch to Canonical-Facts-v2026-05. Apply manually in Obsidian.
  Instructions in §PATCH INSTRUCTIONS below.
  Once applied, delete this patch file from _Inbox.
  Increment Canonical-Facts canon_version from v2026-05 to v2026-05.1.
vault_path: Quintuple-KB/_Inbox/Canonical-Facts-Layer-B-Patch-2026-05-21.md
tags: [patch, canonical-facts, layer-b, operational-state]
---

# Canonical-Facts-v2026-05 — Layer B Patch (2026-05-21)

> Apply this patch to `Canonical-Facts-v2026-05.md` in Obsidian.
> This patch closes the Layer B operational state gap identified in Session 2 (2026-05-21).
> It does not alter any other section of Canonical-Facts.

---

## PATCH INSTRUCTIONS

### Step 1 — Frontmatter update
In the YAML frontmatter of `Canonical-Facts-v2026-05.md`, change:
```
canon_version: v2026-05
```
to:
```
canon_version: v2026-05.1
```

---

### Step 2 — Add new section after the existing §7 (Verticals) or §8 (Customer State) section

Insert the following section as a new top-level section. Place it immediately after whichever section currently describes customer or product state. If no such section exists, add it as the final section before the Changelog.

---

## §[N] — LAYER A / LAYER B OPERATIONAL STATE

> This section exists to enforce the three-layer separation ([[Strategy-Blueprint-v1.0]] §1.3) within the Canonical-Facts source of truth. Confusion between Layer A and Layer B has produced incorrect assumptions in earlier working sessions. This section is the single authoritative clarification.

### [N].1 The Three Layers — Operational Definitions

| Layer | Definition | Canonical Scope |
|---|---|---|
| **Layer A — Platform Reality (External)** | MindFleet as deployed externally. Thaarai governing Distributor OS. MYLK Factory as Distributor OS Tenant 1. The commercial, customer-facing operation. | External MindFleet engineering workspace. Not this vault's primary scope. |
| **Layer B — Operational Reality (Internal)** | MindFleet for Quintuple. Quintuple Technology operating on its own MindFleet installation as the first internal tenant. **This is the scope of the Quintuple-KB vault and every document in it.** | This vault. Every blueprint, persona charter, canonical document, and child document in Quintuple-KB is Layer B. |
| **Layer C — Vision (Strategic Horizon)** | Autonomous Enterprise category. 13 personas at scale. Multi-vertical platform. Series A trajectory. Year-10 vision. | Frames strategy. Does not drive immediate build actions. |

### [N].2 MYLK Factory — Layer A Asset, Not Layer B Scope

**MYLK Factory is a Layer A fact.**

- MYLK Factory = Quintuple client; Distributor OS Tenant 1 (dedicated resource assigned).
- MYLK Factory operates on the external MindFleet platform (Layer A).
- MYLK Factory does not appear as a user, customer, or tenant of the MindFleet for Quintuple internal installation (Layer B).
- References to MYLK Factory in Layer B documents (e.g., Engineering & Technology Blueprint §2.2, Strategy Blueprint §2.3) are point-in-time contextual facts about Quintuple's commercial state — not indications that MYLK Factory is a Layer B build target or internal user.

**When a Layer B document references MYLK Factory:** it is referencing the commercial reality of Quintuple's operation, not the scope of the internal MindFleet build.

### [N].3 MindFleet for Quintuple — Layer B State at 2026-05-21

| Field | Value | Notes |
|---|---|---|
| Internal MindFleet for Quintuple users | 0 deployed | Vault authoring and architecture design phase. No persona pods deployed. |
| Internal tenants on Layer B MindFleet installation | 0 | Quintuple itself is the intended first internal tenant; installation not yet live. |
| Customers in scope for Layer B | 0 | Layer B scope = internal Quintuple team. Customer acquisition is a Layer A / commercial concern. |
| Layer B build phase at lock date | Phase 2 — Function Blueprints in progress | Per build sequence: vault foundation complete; blueprints 1 of 9 locked (HR), 2 authored (Strategy, Research), 1 in progress (Engineering). |
| First three personas targeted for Layer B deployment | masterpod, chropod, researchpod | After corresponding persona charters are locked. |
| Target deployment environment | Intranet — Quintuple team only | No external access in v1.0 deployment. |

### [N].4 Active Customer Acquisition Tracks (Layer A / Commercial)

These tracks are commercial operations — they are Layer A facts relevant to the company's strategic context. They are NOT Layer B build targets. researchpod (Layer B) provides intelligence *supporting* these tracks; it does not operate them.

| Track | Status | Best-Case First Customer | Layer B Relevance |
|---|---|---|---|
| **MindFleet Academy** (colleges as high-ticket customers) | Active — sales outreach imminent | First week of June 2026 | researchpod Domain 4 (Customer Intelligence — Academy slice) and Domain 5 (Edu-OS Reconnaissance) provide intelligence support |
| **Distributor OS** (new commercial pipeline) | Active — pipeline forming | First week of June 2026 | researchpod Domain 4 (Distributor-Customer-Intelligence-Index) provides intelligence support |

### [N].5 Archived Context — Old Agent Specifications

The following artefacts produced approximately one year prior to lock date are **archived context only**:

- `personas.csv` — early persona specification
- `leads.csv` — early lead-tier specification
- `specialists.csv` — early specialist-tier specification

These files are not build targets and do not represent the current MindFleet for Quintuple architecture. The vault we are building (Quintuple-KB) is the new foundation. Agent specifications will be derived from persona charters (which are derived from function blueprints) — top-down from vault doctrine. The old CSVs are retained for archival reference only and live in `09_Archive/`.

---

### Step 3 — Update the Changelog

Add the following entry to the Changelog table in `Canonical-Facts-v2026-05.md`:

```
| v2026-05.1 | 2026-05-21 | Layer B operational state patch applied. Added §[N] — Layer A / Layer B Operational State, clarifying MYLK Factory as Layer A only, MindFleet for Quintuple Layer B state (0 deployed users, 0 internal tenants, build Phase 2 in progress), active customer acquisition tracks as Layer A commercial facts, and archived agent specifications as non-build-targets. Patch triggered by Layer B scope confusion identified in Session 2 (2026-05-21). | Founder (Anand Ganesan) |
```

---

### Step 4 — Delete this patch file

Once all three steps above are applied, delete this patch file from `_Inbox/`. It has served its purpose. The canonical record is now `Canonical-Facts-v2026-05.1.md` (or the same file with the updated canon_version in frontmatter — do not rename the file unless you are creating a new version file per the VMA amendment protocol).

---

*Patch authored: 2026-05-21.*
*Triggered by: Session 2 Layer B scope gap identification.*
*Closes: Pending Action 7.1 from Session 2 recap.*
