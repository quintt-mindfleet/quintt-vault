---
title: "Edu OS — Consent & Guardian Authorization"
type: vertical-kb
status: living
version: v0.1
last_updated: 2026-06-21
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-RLS-Policy-Design-v0.1]]"
  - "[[Edu-OS-Migration-and-Drift-Reconciliation-Plan-v0.1]]"
  - "[[Edu-OS-SPEC-P005-Parent-Teacher-Alerts-v0.1]]"
  - "[[Edu-OS-SPEC-P009-Admissions-and-Student-Lifecycle-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/07_Governance-and-Compliance/Edu-OS-Consent-and-Guardian-Authorization-v0.1.md
tags: [edu-os, governance, consent, dpdp, guardian, minor, withdrawal, lawful-basis]
---

# Edu OS — Consent & Guardian Authorization

> The DPDP consent architecture for Edu OS: institution-as-Fiduciary consent, verifiable guardian
> consent for minors, the lawful-basis matrix, the consent event-ledger, and withdrawal semantics.
> Gates P5 admissions of minors (R19), the P1 guardian surface (R15), and notification delivery.
> The lawful-basis matrix (§3) requires compliance-counsel sign-off (§11).

## §1 — Scope & Placement
R26 owns the consent mechanism. It inherits the fiduciary model (ADR-P001, Locked #1), roles and
guardianships (ADR-P002), the `consents` substrate (R21) and its event-ledger migration (R23 M4),
and is consumed by R15 (guardian surface), R19 (minor admissions), and any consent-based processing.
It does **not** own the audit hash-chain (R27, planned) or the persona surfaces themselves.

## §2 — The DPDP Consent Architecture
The **institution is the Data Fiduciary**; **Quintuple is the Data Processor**; consent flows
through the institution. The **Data Principal** is the student, or the verified guardian acting for a
minor. The institution captures and attests consent; Quintuple records consent **events** and
enforces them at the processing boundary. DPDP §9 additionally prohibits tracking, behavioural
monitoring, and targeted advertising directed at children — the legal root of Locked #2, enforced
here by the absence of any behavioural-inference capability, not merely by consent text.

## §3 — Lawful-Basis Matrix (counsel sign-off required — §11)

> **BUILD-HOLD** — counsel sign-off pending (§11). This section is living for design completeness, but the lawful-basis matrix below is a DPDP-grounded architectural mapping, not legal advice. Do not build consent-flow, lawful-basis, or DPDP-processing logic against this section until compliance-counsel sign-off is recorded. Lock (→ frozen) is gated on that sign-off. This is the children's-data penalty surface.

Each processing purpose is mapped to its DPDP basis; this determines what withdrawal affects.
| Purpose | Lawful basis | Consent-gated? |
|---|---|---|
| Enrollment, admissions records, transcripts | Legal/contractual (educational service + record-keeping) | No |
| Certificate issuance & verification | Contractual/service | No |
| AI tutor, learning analytics, personalisation | Consent (guardian consent for minors) | **Yes** |
| Parent/teacher communications & notifications (R15) | Consent (separate notification consent) | **Yes** |
| Cross-institutional aggregate government channel (ADR-P001 L1) | De-identified/aggregate — outside personal-data scope | No (gated by de-identification + k-anon, not consent) |
Consent withdrawal affects only the **consent-gated** rows; the others persist under their own basis.

## §4 — Verifiable Guardian Consent for Minors
For a minor, processing of consent-gated purposes requires **verifiable guardian consent** (DPDP §9).
**Mechanism (default — institution-attested):** the institution verifies guardianship through its
enrollment KYC and attests it; the system records the consent event with the attestation reference
and sets `guardianships.verified` (R21/ADR-P002). Quintuple does not handle Aadhaar/identity directly
(data-minimisation). *Aadhaar/DigiLocker-based verification is a Phase-2 option.* Minor-data
processing is gated on `guardianships.verified` **and** an active, purpose-scoped consent event.

## §5 — Consent Lifecycle & Event-Ledger
Consent is an **append-only event-ledger** (replacing the BUILT `dpdpa_consents` boolean; migrated
via R23 M4). Event types: `granted`, `scope_modified`, `withdrawn`, `expired`, `re_granted`. Each
event records: principal, guardian (if minor), purpose, scope, timestamp, lawful basis,
attestation-ref, and a hash-chain link into the audit trail (R27). **Current consent state** is
derived as the latest event per (principal, purpose). Withdrawal must be **as easy as granting**
(DPDP) — a single guardian/principal action.

## §6 — Withdrawal Semantics
On withdrawal of a consent-gated purpose: (1) processing for that purpose **stops**; (2) data
processed *solely* under that consent is erased or anonymised; (3) data held under a **separate
lawful basis** (transcripts, issued certificates) **persists** under that basis. A withdrawal →
stop-processing → retention-review flow runs per data class (§3 matrix). *Default adopted;
erasure-vs-retention per class is a flagged judgment call (§11).*

## §7 — Notification Consent
Communications/notifications (R15 parent/teacher alerts) require a **separate, purpose-scoped**
consent, opt-in and withdrawable **independently** of learning-data consent. No notification is
delivered absent an active notification consent.

## §8 — Enforcement & Integration
Consent state is enforced at the processing boundary: P5 minor-admissions gated on verified guardian
consent (R19); the R15 guardian surface gated on `guardianships.verified` + active consent; tutor/
analytics gated on learning-data consent. CapBAC tokens for personas touching governed data carry/
check consent scope. Every consent event is hash-chained into the audit trail (R27). Fail-closed:
absent or withdrawn consent denies the gated processing.

## §9 — Domain Data Model (FRESH; replaces BUILT boolean)
Spec-grain (DDL → R29):
- `consent_purposes` — purpose catalogue + lawful basis (the §3 matrix, machine-readable).
- `consent_events` — **append-only** ledger (principal, guardian, purpose, scope, type, basis,
  attestation-ref, hash-link).
- `guardianship_verifications` — attestation references for verified guardianships.
- (derived) current-consent-state materialised view per (principal, purpose).
`BUILT` `dpdpa_consents` boolean is absorbed and migrated (R23 M4). RLS: principal/guardian read own
consent; compliance role manages; append-only; minor-consent rows consent-and-relationship gated.

## §10 — Comprehension-Only & Governance Alignment
The consent system stores only consent **facts** — no behavioural inference, no profiling. It is the
enforcement substrate for Locked #2 (DPDP §9 child protections) and feeds, but does not bypass, the
de-identified aggregate channel (ADR-P001). Audit of consent events lives in R27.

## §11 — Open Flags
- **Counsel sign-off (load-bearing):** the §3 lawful-basis matrix is DPDP-grounded but is an
  architectural mapping, not legal advice. Compliance counsel must ratify it before it is
  authoritative — this is the children's-data penalty surface.
- Verification mechanism: institution-attested (default) vs Aadhaar/DigiLocker (Phase-2).
- Withdrawal erasure-vs-retention per data class (default: legal-obligation records persist).
- Consent-state derivation performance (materialised current-state view) → R23/R30; DDL → R29;
  consent-event audit hash-chain detail → R27.

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial Consent & Guardian Authorization governance spec. Institution-as-Fiduciary consent; lawful-basis matrix (counsel sign-off flagged); verifiable guardian consent (institution-attested default, Aadhaar/DigiLocker Phase-2); append-only consent event-ledger replacing BUILT dpdpa_consents boolean (R23 M4); withdrawal semantics with per-class retention; separate notification consent. Aggregate government channel confirmed de-identification-gated, not consent-gated (ADR-P001) — moat independent of consent rates. FRESH domain model via R21 §8 pattern. | Founder (AG) — drafted with Chief Product Architect |
