---
title: "D-2026-09-17 — Legal Registration Inventory Ingested"
type: decision-log
status: locked
version: v1.0
last_updated: 2026-09-17
owner: Anand Ganesan (Founder & MD)
classification: Closed IP
access: full-read-all-team
persona_routing:
  - legalpod
  - masterpod
  - cfopod
decision_date: 2026-09-17
related:
  - "[[certificate-of-incorporation-v1.0]]"
  - "[[pan-card-v1.0]]"
  - "[[tan-allotment-v1.0]]"
  - "[[moa-v1.0]]"
  - "[[aoa-v1.0]]"
  - "[[inc-20a-commencement-of-business-v1.0]]"
  - "[[dsc-anand-g-v1.0]]"
  - "[[registered-office-rental-agreement-v1.0]]"
  - "[[Legal-and-Governance-Blueprint-v1.0]]"
vault_path: Quintuple-KB/07_Operations/Decision-Log/2026/Q3/D-2026-09-17-legal-registration-inventory.md
tags: [decision-log, legal, registration, inventory, statutory]
---

# D-2026-09-17 — Legal Registration Inventory Ingested

## Context

Legal registration inventory ingested into the vault: Incorporation Certificate, PAN, TAN,
MOA, AOA, INC-20A commencement declaration, founder DSC, and registered-office rental
agreement (flagged **active-pending-renewal**, term lapsed 10-Aug-2026, renewal expected
~22-Sep-2026).

## Decision

1. All records created under `02_Functions/02_Functions/08_Legal-and-Governance/01_Registrations/` and
   attributed to **Quintuple Technology Private Limited** only (the DSC is a person-level
   Founder credential, not entity-scoped).
2. **Registration schema:** no legal-instrument record convention pre-existed in the vault.
   VMA §8.1 / ADR §6.2 closed vocabularies were applied as the mandatory frontmatter
   convention (their prescribed `type: legal-instrument`, `status: active`,
   `status: active-pending-renewal` values are **not sanctioned**). Records were written
   with sanctioned values: `type: registry` and `status: locked` for statutory records,
   `status: living` for the rental agreement, `type: personal-record` for the DSC; the
   prescribed fields (`instrument_type`, `reg_no`/`srn`, `issue_date`, `source`,
   `source_sha256`, `renewal_status`) are retained as record fields.
3. **VMA amendment flag:** the bespoke `legal-instrument` document type used in practice
   is absent from the §6.2 enum. Flagged for VMA amendment (add `legal-instrument`) before
   any further legal-instrument records are authored.
4. **Entity attribution:** Quintuple Technology Private Limited (CIN U62011TN2025PTC184587)
   and **Quintuple Solutions** are separate entities. No document in this inventory belongs
   to Quintuple Solutions.
5. **Confirmed absent, not missing-file:** no GST / MSME-Udyam / Shops-and-Establishment
   registrations exist yet.
6. Text-only Certificate of Incorporation references (GST-Registration-Checklist,
   CA-Appointment-Brief, Accreditation-Recognition-Roadmap) repointed to
   [[certificate-of-incorporation-v1.0]].

## Rationale

- Statutory registration records belong with the Legal & Governance function, where
  legalpod holds institutional legal memory.
- Preserving the closed vocabularies avoids vault drift; the sanctioned `registry` type
  best fits a standing register of registration certificates.

## Reversibility

High — all records are git-committed and reversible via revert; commits are explicit-path
and non-destructive.

## Changelog

| Version | Date | Note |
|---|---|---|
| v1.0 | 2026-09-17 | Created — legal registration inventory ingestion logged. |

---

## Correction — 2026-09-17 (same day)

Frontmatter-only correction to the same-day ingestion pass. No rename, no version bump
(per VMA §8 freeze-in-place).

### 1. `source_sha256` verification

All 8 source files were located locally at
`.../Anand/Quintuple Technology/New files/Admin/Registration/Certificate/`. SHA-256 was
recomputed from the local files for each record; **all 8 recomputed hashes match the
recorded values bit-for-bit** — the recorded hashes are accurate real hashes of the
on-disk sources, so no field was replaced and none required a
`source_verification: not-computed` marker.

| Record | Source file | Result |
|---|---|---|
| certificate-of-incorporation-v1.0 | `Incorporation Certificate.pdf` | Hash recomputed — matches, retained |
| pan-card-v1.0 | `PAN.pdf` | Hash recomputed — matches, retained |
| tan-allotment-v1.0 | `TAN.pdf` | Hash recomputed — matches, retained |
| moa-v1.0 | `MOA.pdf` | Hash recomputed — matches, retained |
| aoa-v1.0 | `AOA.pdf` | Hash recomputed — matches, retained |
| inc-20a-commencement-of-business-v1.0 | `SD_FORM_INC-20A_QUITUPLE.pdf` | Hash recomputed — matches, retained |
| dsc-anand-g-v1.0 | `AG - DSC.cer` | Hash recomputed — matches, retained |
| registered-office-rental-agreement-v1.0 | `Quintuple Rental Agreement.pdf` | Hash recomputed — matches, retained |

### 2. `dsc-anand-g-v1.0.md` frontmatter alignment

Match the other 7 records' access pattern (person-level credential now treated as company
registry entry). Changes:

- `type`: `personal-record` → `registry`
- `classification`: `Closed IP` → `Hybrid IP`
- `access`: `Founder only · legalpod (mediated)` → `full-read-all-team`
- `persona_routing`: added `masterpod`, `cfopod` alongside `legalpod`

### 3. `source` field text correction

Correction 3 — source field text corrected across all 8 records; it previously and
incorrectly stated the source file was unavailable locally, when in fact it was present
at ingestion (as Correction 1's hash verification confirms).

## Changelog

| Version | Date | Note |
|---|---|---|
| v1.0 | 2026-09-17 | Correction 1 — 8/8 `source_sha256` values verified against local certificate folder (all matched; retained unchanged). |
| v1.0 | 2026-09-17 | Correction 2 — `dsc-anand-g-v1.0` frontmatter aligned to registry standard (type, classification, access, persona_routing). |
| v1.0 | 2026-09-17 | Correction 3 — source field text corrected across all 8 records; it previously and incorrectly stated the source file was unavailable locally, when in fact it was present at ingestion (as Correction 1's hash verification confirms). |

---

## Addendum — 2026-09-17 (DD Report ingest)

**LEGAL-DD-INGEST-001** — Maruthappan & Associates Due Diligence Report ingested as a
**legal/audit-scope record only** (metadata-only): [[maruthappan-dd-report-v1.0]].

- **Full file:** `/Users/ag/Downloads/Quintuple_PreSeed_DDreport_final after DSC.pdf`
- **SHA-256:** `d278209638706baec84b413e16f06b07aa38bbdd9575e33b14fa3c2a41219bf9`
- **UDIN:** `26220523GEDVSI8796` — corroborates the 95/5 cap table per
  [[D-2026-08-28-team-cap-table-correction]]; no conflict.
- **Scope boundary:** the report's **financial/fundraising content** (tranche structure,
  burn, bank balance, investment recommendation) is **flagged for masterpod**, not
  transcribed or resolved in this pass. These are not filed in the legal record.

## Changelog

| Version | Date | Note |
|---|---|---|
| v1.0 | 2026-09-17 | Addendum — Maruthappan & Associates DD report ingested as metadata-only legal/audit-scope record; financial/fundraising content flagged for masterpod, not resolved in this pass. |

---

## Addendum — 2026-09-17 (GST/CA status; statutory-audit §3 ownership)

**STATUTORY-GST-CA-001** — Founder-stated on 2026-09-17 that **GST registration and CA
appointment have not yet been initiated**; initiation for both is targeted for
**22-Sep-2026**. Not initiated, not in progress, not complete.

- `GST-Registration-Checklist-v1.0.md`: status narrative updated — not yet initiated,
  target 22-Sep-2026; stale Wednesday-CA-onboarding reference in §2.1 removed.
- `CA-Appointment-Brief-v1.0.md`: status narrative updated — not yet initiated, target
  22-Sep-2026; stale June-2026 target rows in §7.3 replaced; §7 heading, blockquote,
  and Appendix A onboarding-meeting date references corrected.
- `statutory-compliance-audit-v1.1.md` §3: **Sharmila ownership row removed entirely**
  (non-org per [[D-2026-08-28-team-cap-table-correction]]); responsibilities retained
  under "Owner TBC" — no replacement person named. §6.1 CA-appointment deadline
  corrected to not-yet-initiated, initiation targeted 22-Sep-2026. [TO BE VERIFIED]
  rows unchanged. Single commit; changelog-only rows, no version bumps.

## Changelog

| Version | Date | Note |
|---|---|---|
| v1.0 | 2026-09-17 | Addendum — GST registration and CA appointment not yet initiated; initiation targeted 22-Sep-2026 (Founder-stated 2026-09-17). Sharmila ownership row removed from statutory-compliance-audit-v1.1 §3 (→ Owner TBC). Recorded with commit. |

---

## Addendum — 2026-09-17 (BATCH-1-ROSTER-PURGE)

**BATCH-1-ROSTER-PURGE** — residual live references to the non-org pre-governance
individuals removed across `02_Functions/04_People-and-Education/` (23 files). Pattern
applied: single-person owner/responsible slots → "Owner TBC"; roster/Team-Manifest rows
and folder-access/permission-matrix lines removed entirely; person-specific document rows
removed; prose owner/executor assignments neutralised; correction banners updated to
reflect the purge. Persona and cap-table canon per
[[D-2026-08-28-team-cap-table-correction]].

- `Quintuple-HR-Foundation-Blueprint-v1.2.md`: all hits resolved — owner/authority
  fields → "Owner TBC"; §15.5.2 POSH ICC composition rows voided with correction note;
  §21.1/§21.3 person-specific document entries removed; Appendix A/B narration purged.
- 22 child documents across Governance/, Operations/, Talent-Acquisition/, Performance/,
  Policies/, Compliance/, Learning-and-Development/, Analytics/, Culture-and-Engagement/,
  Role-Charters/, and Templates/Offer-Letters/ updated on the same pattern.
- Untouched: `_Legal-Hold/`, `09_Archive/`, `_Inbox/`; pre-existing changelog rows in
  other files; any folder outside People & Education.

## Changelog

| Version | Date | Note |
|---|---|---|
| v1.0 | 2026-09-17 | Addendum — BATCH-1-ROSTER-PURGE: residual pre-governance name references removed across 23 People & Education documents (→ Owner TBC; rows removed). Recorded with commit. |

---

## Addendum — 2026-09-17 (Roster compensation estimate)

**Roster compensation estimate record created** — [[roster-compensation-estimate-v1.0]]
(type: registry, status: draft) under `02_Functions/05_Finance-and-Capital-Operations/Compensation/`.
Founder-stated ballpark take-home figures; **explicitly unverified** — pending bank-statement
reconciliation; will be superseded (not edited in place) once actual disbursements are matched
per VMA §15.

## Changelog

| Version | Date | Note |
|---|---|---|
| v1.0 | 2026-09-17 | Addendum — Roster compensation estimate created (draft, unverified); pending bank-statement reconciliation. |