---
title: Canonical-Facts-v2026-05 — Consolidated Patch v2
type: vault-patch
status: superseded
last_updated: 2026-08-28
superseded_by: "[[D-2026-08-28-team-cap-table-correction]]"
superseded_reason: >
  VOID — this patch referenced a fictional equity holder ("Akram", co-founder
  equity) and a pre-verified cap table state. The cap table is now corrected
  per Founder direct statement 2026-08-28 (AG 95% / Anu 5%, verified) and the
  fictional roster is removed across canon. This patch is void and must not be
  applied. See decision-2026-08-28-team-cap-table-correction.md.
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
supersedes: Canonical-Facts-Layer-B-Patch-2026-05-21.md
purpose: >
  Consolidated patch to Canonical-Facts-v2026-05. Contains all three
  updates identified across Sessions 2 and 3. Supersedes the earlier
  Layer-B-only patch. If the first patch has NOT yet been applied,
  apply only this file — it contains everything. If the first patch
  HAS already been applied, apply only §PATCH B and §PATCH C from
  this file (skip §PATCH A). Instructions in each section.
vault_path: Quintuple-KB/_Inbox/Canonical-Facts-Consolidated-Patch-v2-2026-05-21.md
tags: [patch, canonical-facts, layer-b, cap-table, ca-cs, consolidated]
---

# Canonical-Facts-v2026-05 — Consolidated Patch v2
## 2026-05-21

---

## HOW TO APPLY THIS PATCH

**Check first:** Has the earlier patch
(`Canonical-Facts-Layer-B-Patch-2026-05-21.md`) already been applied?

- **If NO (first patch not yet applied):** Apply all three sections
  below — §PATCH A, §PATCH B, and §PATCH C — then update the
  frontmatter canon_version to `v2026-05.2`.
- **If YES (first patch already applied):** Skip §PATCH A. Apply
  §PATCH B and §PATCH C only. Update canon_version from `v2026-05.1`
  to `v2026-05.2`.

After applying, delete both patch files from `_Inbox/`. The canonical
record is `Canonical-Facts-v2026-05` with `canon_version: v2026-05.2`.

---

## §PATCH A — LAYER B OPERATIONAL STATE
*(Skip if first patch already applied)*

**Where to insert:** As a new top-level section after the existing
verticals or customer state section. Place before the Changelog.

---

## §[N] — LAYER A / LAYER B OPERATIONAL STATE

> This section enforces the three-layer separation within the
> Canonical-Facts source of truth.

### [N].1 The Three Layers — Operational Definitions

| Layer | Definition | Scope |
|---|---|---|
| **Layer A — Platform Reality (External)** | MindFleet as deployed externally. Thaarai governing Distributor OS. MYLK Factory as Distributor OS Tenant 1. The commercial, customer-facing operation. | External MindFleet engineering workspace. Not this vault's primary scope. |
| **Layer B — Operational Reality (Internal)** | MindFleet for Quintuple. Quintuple Technology operating on its own MindFleet installation as the first internal tenant. **This vault's scope.** | Every blueprint, persona charter, and canonical document in Quintuple-KB is Layer B. |
| **Layer C — Vision (Strategic Horizon)** | Autonomous Enterprise category. 13 personas at scale. Multi-vertical platform. Series A trajectory. Year-10 vision. | Frames strategy. Does not drive immediate build actions. |

### [N].2 MYLK Factory — Layer A Asset, Not Layer B Scope

MYLK Factory is a Layer A fact. MYLK Factory = Quintuple client;
Distributor OS Tenant 1 (dedicated resource assigned). It operates on
the external MindFleet platform (Layer A). It is not a user, customer,
or tenant of MindFleet for Quintuple (Layer B). References to MYLK
Factory in Layer B documents are point-in-time commercial context, not
Layer B build targets.

### [N].3 MindFleet for Quintuple — Layer B State at 2026-05-21

| Field | Value |
|---|---|
| Internal MindFleet for Quintuple users | 0 deployed |
| Internal tenants on Layer B installation | 0 |
| Layer B build phase | Phase 2 — Function Blueprints in progress |
| Blueprints locked | HR Foundation Blueprint v1.2 |
| Blueprints authored (pending lock) | Strategy v1.0, Research v1.0, Engineering v1.0, Finance v1.0 |
| First three personas for Layer B deployment | masterpod, chropod, researchpod |
| Target deployment | Intranet — Quintuple team only |

### [N].4 Active Customer Acquisition Tracks (Layer A / Commercial)

| Track | Status | Best-Case First Customer |
|---|---|---|
| MindFleet Academy (colleges) | Active — sales outreach imminent | First week of June 2026 |
| Distributor OS (new commercial pipeline) | Active — pipeline forming | First week of June 2026 |

### [N].5 Archived Agent Specifications

`personas.csv`, `leads.csv`, `specialists.csv` — produced ~1 year
prior. **Archived context only. Not build targets.** The
Quintuple-KB vault is the new foundation. Agent specifications will
be derived from persona charters, top-down from vault doctrine.

---

## §PATCH B — CAP TABLE STATE
*(Apply whether or not first patch was applied)*

**Where to insert:** Find the existing capital or corporate structure
section in Canonical-Facts. Add or replace any cap table language
with the following. If no cap table section exists, add it as a
subsection under the capital section.

---

### CAP TABLE STATE — 2026-05-21

**Current shareholding (as per company records at lock date):**

| Shareholder | Holding | Relationship / Category |
|---|---|---|
| Anand Ganesan (Founder & MD) | 95% | Founder |
| Anu | 5% | Family member |

**Pending equity events (not yet reflected in records):**

| Event | Status | Action Required |
|---|---|---|
| Akram Khan co-founder equity | **Pending execution** — no equity recorded at lock date | SHA execution + board resolution + ROC filing (legalpod + cfopod) |
| ESOP pool | Not yet structured | Strategic decision required before structuring |
| External investor equity | 0% — no round closed | Post-round event |

**Canonical rules on cap table references:**

1. The summary table above is the Hybrid IP canonical reference for
   cap table state. It may appear in blueprints and strategy
   documents.
2. The detailed registry (share certificate numbers, SH-1 entries,
   transfer records, shareholder addresses) is maintained in
   `[[Cap-Table-Registry-v1.0]]` — **Closed IP, Founder access only**.
3. Any cap table change — Akram equity execution, ESOP activation,
   investor round close — must update BOTH this section (summary)
   AND the Closed IP registry, with ROC filing confirmation before
   the change is recognised.
4. Akram's equity execution is a **P0 action** before any investor
   conversation is initiated. An incomplete co-founder cap table is
   a diligence red flag that cannot be resolved mid-process.

---

## §PATCH C — CA/CS RELATIONSHIP CORRECTION
*(Apply whether or not first patch was applied)*

**Where to apply:** Find any existing language in Canonical-Facts that
references a CA/CS relationship, statutory compliance arrangement, or
existing professional services engagement. Replace or update with the
following. If no such language exists, add as a subsection under
statutory compliance or finance state.

---

### STATUTORY COMPLIANCE STATE — 2026-05-21

**Chartered Accountant (CA):** No CA appointed at lock date. Quintuple
has no existing CA or accounting firm engagement. CA appointment is a
**P0 action within 30 days** per
`[[Finance-and-Capital-Operations-Blueprint-v1.0]]` §6.1. The CA
appointment brief (`[[CA-Appointment-Brief-v1.0]]`) defines the scope:
monthly bookkeeping, TDS compliance, GST registration and filing,
advance tax, ROC coordination, and FY 2025-26 financial statements.

**Company Secretary (CS):** No CS appointed at lock date. CS
engagement will be required for: Akram equity execution (SHA,
Form SH-1, MGT-14/PAS-3 filings), ESOP scheme structuring, and
ongoing ROC compliance at scale. CS appointment is coordinated
between cfopod and legalpod when the relevant trigger event occurs.

**Known statutory gaps at lock date (from Finance Blueprint §2.5):**

| Gap | Risk Level | Action |
|---|---|---|
| Books of accounts — informal only | 🔴 HIGH | CA appointment → formal books |
| GST registration — not done | 🔴 HIGH — pre-revenue deadline | [[GST-Registration-Checklist-v1.0]] P0 |
| TDS compliance — unaudited | 🔴 HIGH | [[Statutory-Compliance-Audit-v1.0]] P0 |
| ROC filings status — unknown | 🟡 MEDIUM-HIGH | Audit at CA appointment |
| Director KYC (DIR-3) | 🟡 MEDIUM | Audit at CA appointment |
| PT, LWF, Shops Act registration | 🟡 MEDIUM | Audit at CA appointment |

**Previous canonical language correction:** Any prior reference to
"existing CA/CS arrangement" or "existing relationship for company
filings" in this document is incorrect and superseded by this section.
Quintuple has no such arrangement at lock date (2026-05-21).

---

## CHANGELOG ENTRY TO ADD

Add the following row to the Canonical-Facts Changelog table:

```
| v2026-05.2 | 2026-05-21 | Consolidated patch applied. Three updates: (1) Layer B operational state section added — clarifies MYLK Factory as Layer A only, Layer B state at 0 deployed users, build Phase 2 in progress, active acquisition tracks as Layer A commercial facts, archived agent specs as non-build-targets; (2) Cap table state section added — AG 95%, Anu 5% (family member), Akram equity pending execution (P0), ESOP not yet structured; (3) CA/CS state corrected — no existing arrangement; CA appointment is P0 within 30 days; known statutory gaps documented. Patches triggered by scope gaps identified in Sessions 2 and 3 (2026-05-21). Supersedes Canonical-Facts-Layer-B-Patch-2026-05-21.md. | Founder (Anand Ganesan) |
```

---

*Consolidated patch authored: 2026-05-21.*
*Supersedes: Canonical-Facts-Layer-B-Patch-2026-05-21.md*
*Closes: Pending Actions 7.1 (Session 2) + cap table gap (Session 3)
+ CA/CS correction (Session 3).*
*Apply, then delete both patch files from _Inbox/.*
