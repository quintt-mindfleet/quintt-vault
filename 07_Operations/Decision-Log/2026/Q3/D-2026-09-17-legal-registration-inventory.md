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

1. All records created under `02_Functions/08_Legal-and-Governance/Registrations/` and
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