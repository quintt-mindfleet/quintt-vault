---
title: "Edu OS ADR P-001 — Data Governance & Fiduciary"
type: vertical-adr
status: locked
version: v1.0.2
last_updated: 2026-06-20
locked_date: 2026-06-20
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, legalpod, ctopod]
related:
  - "[[AI-Governance-Framework-v1.0]]"
  - "[[Legal-and-Governance-Blueprint-v1.0]]"
  - "[[Edu-OS-Vault-Authoring-Protocol-v0.1]]"
  - "[[Vault-Architecture-ADR-v1.0]]"
  - "[[Academy-Platform-ADR-P001-Inference-Model-Portability-v1.0]]"
  - "[[Academy-Platform-Corpus-Boundary-and-Ingest-Contract-v1.0]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/03_ADR/Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0.md
tags: [vertical-adr, edu-os, dpdp, data-governance, fiduciary, moat, consent, minors, locked]
supersedes_scope: "Scopes (does not overturn) AI-Governance-Framework-v1.0 §2.x and Legal-and-Governance-Blueprint-v1.0 L4 — for Edu OS B2B institutional scope only. The company-wide fiduciary canon remains in 01_Canonical; this document is its Edu-OS vertical application."
---

# Edu OS ADR P-001 — Data Governance & Fiduciary

> **Placement & canon relationship.** This is a **vertical ADR** (`03_Verticals/08_Edu-OS/`), not company canon. It is the Edu-OS-specific *application* of Quintuple's data-governance posture — the structural analog of the Academy Platform's vertical governance ADRs (P-001/Corpus-Boundary). The company-wide governance canon (`AI-Governance-Framework`) stays in `01_Canonical/` and receives only a one-line cross-reference pointing here. Edu-OS-specific decisions never live in company canon.
>
> **Status: LOCKED — v1.0, 2026-06-20.** R1, R2, R3 confirmed by Founder. The inline R-markers and §9 record the confirmed rulings; this ADR is frozen and changes only by patch-bump or supersession.
> Legal positions herein are architectural decisions, not legal advice. Counsel review required before any regulatory engagement, investor diligence, or commercial contract.

---

## 1 — Context

Edu OS places Quintuple inside the personal data of **minors** (school and 12th-standard students; the live demo syllabus is 12th-standard state-board Computer Science). This is a categorically different data-governance posture from the MindFleet Academy Platform, which was deliberately scoped to **18+** specifically to avoid children's-data obligations under DPDP.

Two forces collide and must be resolved in a single decision:

1. **Moat Layer 1 — Government Data Intelligence Channel.** The thesis requires Quintuple to provide the Tamil Nadu government with real-time, cross-institutional, governed learning-outcome data. Every institution that adopts deepens this asset.
2. **Moat Layer 2 — DPDP-compliant, institution-as-Fiduciary architecture.** DPDP prohibits tracking, monitoring, profiling, and behavioural targeting of children, and requires verifiable parental consent before processing a minor's data.

A naive reading of Layer 1 ("Quintuple reads student learning data across all institutions and feeds it to government") **directly violates** Layer 2. This ADR exists to resolve that tension at the architectural level, define the fiduciary boundary, specify the minor/guardian consent pipeline, and state precisely what data crosses each boundary.

### 1.1 — Regulatory anchor (verified 2026-06-20)

- DPDP Rules 2025 notified **14 Nov 2025**; staggered enforcement.
- Substantive obligations (notice/consent, security safeguards, children's-data rules, breach notification, retention/erasure, data-principal rights) carry a **hard compliance deadline of 13 May 2027** (18-month transition).
- Children's-data violations and breach-notification failures: penalties up to **₹200 crore**.
- Children's-data rules (Rule 10 / §9 of the Act): **verifiable parental consent** required before processing a minor's data; approved verification methods include **DigiLocker**-based identity/relationship verification; **prohibition** on tracking, monitoring, profiling, behavioural targeting of children; **age-gate** obligation.
- **Educational-institution carve-out (UPSIDE — confirm with counsel):** the Rules exempt educational institutions from *some* parental-consent requirements given the nature of their services. Partial and conditional, not a blanket pass. Critically, the carve-out attaches to the **educational institution**, not to a SaaS vendor — a third independent reason the institution must be the Fiduciary. **Do not rely on this until counsel confirms scope against the final Rules' schedules.**

### 1.2 — The canon conflict this ADR resolves

`AI-Governance-Framework-v1.0` §2.2 and `Legal-and-Governance-Blueprint-v1.0` L4 state that **Quintuple is the Data Fiduciary** for student, tenant, and employee data. The Edu OS architecture requires the **institution** to be the Fiduciary. These are not in conflict once scoped by product line (see §2). This ADR **does not** overturn the existing canon globally; it scopes it.

---

## 2 — Decision: The Fiduciary Boundary (R1)

> **R1 — FOUNDER CONFIRMATION REQUIRED.** Scope the supersession to Edu OS. Do not apply it globally.

Under DPDP, the Data Fiduciary is the entity that **determines the purpose and means** of processing. That test resolves cleanly by product line:

| Product line | Determines purpose & means | DPDP role of Quintuple | Canon status |
|---|---|---|---|
| **Edu OS (B2B institutional)** | The institution | **Data Processor** | THIS ADR governs |
| Academy B2C (direct enrollment) | Quintuple | **Data Fiduciary** | AIGF §2.2 / Blueprint L4 remain correct — unchanged |
| Distributor OS | Tenant / Quintuple per existing terms | per existing terms | unchanged |

**Decision.** For Edu OS, the **institution is the Data Fiduciary** and **Quintuple is the Data Processor**. Consent flows through the institution to the data principal (student / guardian). Quintuple processes only on the institution's documented instructions, under a Data Processing Agreement (DPA).

**Why a blanket supersession is wrong.** Asserting "institution-as-Fiduciary supersedes Quintuple-as-Fiduciary" without scope would misclassify Academy B2C — where Quintuple genuinely determines purpose and means — and would itself be a DPDP misstatement. The recap's phrasing must be read as **Edu-OS-scoped**.

**Canon action (queued).** Amend `AI-Governance-Framework-v1.0` §2.2 to add a one-line cross-reference: "Fiduciary role is determined per product line. For Edu OS B2B institutional deployments, the institution is the Data Fiduciary and Quintuple is the Data Processor — see `Edu-OS-ADR-P001-Data-Governance-and-Fiduciary`." This keeps company canon consistent while the Edu-OS-specific decision stays in the vertical. R1 confirmed 2026-06-20; the AIGF amendment is authored in the next packet.

### 2.1 — The processing chain (Edu OS)

```
Data Principal (student / guardian)
        │  consent (via institution)
        ▼
Institution  ──────────────  DATA FIDUCIARY
        │  documented instructions + DPA
        ▼
Quintuple    ──────────────  DATA PROCESSOR
        │  sub-processor DPA
        ▼
AWS Bedrock (Mumbai ap-south-1, no logging/training)  ──  SUB-PROCESSOR
```

Each link requires a written DPA. The institution's notice to the data principal must disclose Quintuple (processor) and AWS Bedrock (sub-processor), and the AI processing scope, per AIGF §6.1 / §6.3. In-region inference (ap-south-1, no logging) is the reasonable-security-measure baseline already locked in `Academy-Platform-ADR-P001`.

---

## 3 — Decision: The Minor / Guardian Consent Pipeline

Edu OS processes minors' data. The Academy 18+ escape hatch does not apply. The pipeline:

1. **Age-gate at the institution boundary.** The institution classifies each student record as minor / adult at onboarding. Technical measure to prevent processing a minor's data without verified guardian consent (Rule 10 obligation).
2. **Verifiable guardian consent, institution-mediated.** Consent is obtained by the institution (Fiduciary). Design to the approved Rule 10 verification methods (DigiLocker-based identity + parent-child relationship verification as the primary path). Quintuple provides the consent-capture and audit substrate; the institution owns the consent relationship.
3. **Itemised, purpose-specific notice.** Plain-language notice listing: what is collected, each purpose (including AI tutoring, comprehension assessment, and **aggregate outcome reporting to government/accreditation bodies** — see §4/R2), retention timeline, sub-processors, and withdrawal mechanism. Notice must be compatible with the Consent Manager APIs expected to operationalise mid-2026.
4. **Separated minor-data handling, zero profiling.** Minor records are processed under the comprehension-only constraint (§5). No behavioural/psychological inference, no behavioural targeting, no tracking beyond what the institution's educational purpose requires.
5. **Consent withdrawal + erasure path.** Withdrawal propagates from institution → Quintuple → sub-processor. Erasure honoured within DPDP timelines, with 48-hour pre-erasure notice where required.
6. **Audit trail.** Every consent event (grant, scope, timestamp, verification method, withdrawal) is immutably logged — the same audit substrate that doubles as governance-proof for the moat and as NAAC-grade evidence.

**Phasing.** The pipeline must be *designed and demonstrable* before the minister meeting (it is part of the legal-defensibility spine of the infrastructure proposal) and *fully operational* before 13 May 2027. The educational-institution carve-out (§1.1) may narrow the consent burden — confirm with counsel; architect for the full obligation regardless, so the design is robust if the carve-out is narrower than hoped.

---

## 4 — Decision: What Crosses the Boundary (R2) — Moat-Tension Resolution

> **R2 — FOUNDER CONFIRMATION REQUIRED.** The Layer-1 government channel carries aggregate statistics only. This constrains the data asset to aggregate intelligence, not individual longitudinal profiles.

Three boundaries, three rules:

### 4.1 — Student ↔ Institution (inside the tenant)
All student PII and comprehension data **stays inside the institution tenant**. This is the institution's own data about its own students; Quintuple processes it as Processor under DPA. Nothing crosses *out of the institution in identified form*. RLS + tenant isolation enforce this (extends the Academy platform tenant model).

### 4.2 — Institution ↔ Quintuple (platform-operation plane)
Quintuple may operate a controlled, audited, **Quintuple-only service-role read lane** for **aggregate** platform-operation and governance metrics (adoption, engagement, mastery/completion rates, abstention rate, citation rate, audit completeness, cost-per-student) — extending the Academy C6 pattern. **Constraint for Edu OS:** this lane must read **aggregate, comprehension/outcome data only**, never individual behavioural data, and its purpose must be disclosed in the DPA + the institution's consent notice. The Academy C6 lane was built under Quintuple-as-Fiduciary / 18+; it is **not automatically valid for Edu OS minors** and must be re-scoped (see R3, §6).

### 4.3 — Quintuple ↔ Government (Layer 1 moat channel)
**Only** aggregated, de-identified, cross-institutional comprehension/outcome statistics cross to government. Hard constraints:

- **Aggregate only.** No individual student record. No individual behavioural profile. Ever.
- **Minimum-cell-size / k-anonymity threshold** on every released aggregate to prevent re-identification (small cohorts suppressed or rolled up). Because k-anonymity alone is weak on high-dimensional educational data and degrades as releases accumulate (composition/linkage attacks; learning-analytics privacy research, 2025), the channel design also carries a **differential-privacy seam** — a calibrated ε-budget, min-cell suppression, and a cumulative release-budget tracker. The DP seam is **designed-in now; implementation is Phase-2.** This **strengthens R2 (aggregate-only); it does not amend it.**
- **Comprehension/outcome only** (per §5), never behavioural or psychological inference.
- **Purpose disclosed at collection** — the institution's consent notice names aggregate government/accreditation reporting as a processing purpose. Without that disclosure, the channel is unlawful regardless of aggregation.
- **Institution-authorised.** The institution (Fiduciary) authorises the aggregate disclosure; Quintuple (Processor) performs the aggregation on instruction.
- **Institution identity vs student de-identification (R2 clarification, v1.0.2).** "De-identified, cross-institutional" governs *student* identity, not *institutional* identity. No individual student record or behavioural profile ever crosses, and every released cohort is k-floored — R2's student protection is fully preserved. The institution itself is **named** in its own aggregate disclosure: a government school's named, student-de-identified aggregate released to its own education department is the Fiduciary (per "Institution-authorised", above) disclosing its own data, squarely within R2. The government channel may therefore surface per-institution aggregates with the institution identified and students k-floored within, alongside cross-institution rollups above k. R2's "not an individual-surveillance asset" refers to **students/persons**, never to institutions. **Disclosure-authority carve (production-flagged).** This named-institution disclosure is clean for **government schools** (the education department is the legitimate controller of its own schools); for **private / B2B institutions** a named-aggregate disclosure to government is NOT automatically authorised and requires the institution's own Fiduciary authorisation — a production governance item, out of scope for the synthetic government-school demo.

**This is the resolution.** Layer 1 and Layer 2 coexist *only* under these constraints. The compounding moat asset is therefore a **cross-institutional aggregate-intelligence asset**, not an individual-surveillance asset. This is the only version that survives DPDP §9 and the minister's legal advisor — and it is the stronger category position, because it makes the government a beneficiary of governed statistics rather than a recipient of children's personal data.

---

## 5 — Invariant: The Comprehension vs. Behavioural Line (inherited, locked)

Already locked elsewhere; restated here because it is the load-bearing technical guarantee for §3 and §4.

- **PERMITTED:** comprehension signals — academic performance, mastery state, assessment outcomes, learning progress against curriculum.
- **PROHIBITED:** psychological/behavioural/emotional inference about students; behavioural monitoring; profiling; behavioural targeting.

For minors under DPDP, this line is not a preference — it is the boundary between lawful educational processing and a ₹200-crore children's-data violation. Every feature, every retrieval query, every aggregate must be classifiable as comprehension-only. Anything that infers *state of mind* rather than *state of knowledge* is out of scope by architecture, not by policy.

---

## 6 — Decision: Re-scope the Cross-Tenant Read Lane for Edu OS (R3)

> **R3 — FOUNDER CONFIRMATION REQUIRED.** The Academy C6 service-role read lane does not transfer unmodified to Edu OS.

The Academy command-centre lane (`quintuple_command_ro`, ADR-P-004 / SPEC-DM-001 §10) was designed under Quintuple-as-Fiduciary, for 18+ students. For Edu OS it must be re-derived under institution-as-Fiduciary, for minors:

- The lane is permitted for **aggregate** platform-operation/governance metrics only (§4.2).
- It must be **disclosed as a processing purpose** in the institution DPA and consent notice — not merely designed into migration 1 as an internal capability.
- It must be **incapable of reading individual minor behavioural data** by construction (comprehension-only views; minimum-cell-size on any cross-tenant aggregate).
- `command_read_log` audit applies, extended with the disclosed-purpose tag.

**Open design question (Q-EduOS-1):** whether the government aggregate channel reads from the same service-role lane (with a stricter de-identification view on top) or a separate, physically distinct aggregation path. Recommendation: **separate path** — the government channel and the internal product-ops channel have different lawful bases, different recipients, and different blast radius; collapsing them invites a single misconfiguration to leak across both. Decide at spec time.

---

## 7 — Consequences

**Positive.**
- The moat is made DPDP-survivable and therefore *defensible in diligence and in the minister's room* — the only state in which it is actually a moat.
- Institution-as-Fiduciary positions Quintuple inside the educational-institution carve-out (if confirmed) and removes Quintuple from the highest-penalty exposure surface (the Fiduciary carries the ₹200-crore children's-data liability; the Processor's exposure is contractually bounded by the DPA).
- Aggregate-only government channel reframes the government relationship from "vendor handing over student data" (politically and legally toxic) to "governed statistical intelligence" (an infrastructure good).

**Negative / costs.**
- The Layer-1 asset is constrained to aggregate statistics, not individual longitudinal profiles. Any future product thesis that assumed individual cross-institutional tracking is **dead on arrival** — confront this now, not after a pivot.
- A real consent-and-DPA operational burden lands on the institution. Onboarding friction rises. The first 2–3 coaching-centre reference customers will feel this; budget sales/onboarding effort for it.
- The Academy platform's C6 lane and consent posture do **not** port to Edu OS unmodified. Re-derivation cost (§6) is real engineering, not a copy.
- Verifiable-parental-consent via DigiLocker is an integration dependency with its own failure modes (parents without DigiLocker, relationship-verification gaps). Needs a fallback consent path.

**Second-order.**
- If a competitor signs institutions as Processor-only without the Fiduciary discipline, they inherit the children's-data liability and cannot stand in the carve-out — this ADR is itself a competitive weapon, not just a compliance artifact. Say so in the moat narrative.
- The minister's officials will test the legal basis. This ADR is upstream of the infrastructure-proposal deck's legal-defensibility section; that section should be written *from* this ADR, not independently.

---

## 8 — Compliance Posture Summary (for the minister deck / investor diligence)

One paragraph, defensible with the Founder absent from the room:

> Edu OS is architected with the **institution as Data Fiduciary** and Quintuple as Data Processor under a written DPA, with verifiable guardian consent flowing through the institution and an absolute architectural prohibition on tracking, monitoring, profiling, or behavioural inference of minors. Government receives **only aggregated, de-identified, minimum-cell-size learning-outcome statistics**, a purpose disclosed to data principals at collection. The design targets full operational compliance ahead of the **13 May 2027** DPDP hard deadline. Competitors who built on a vendor-as-Fiduciary, individual-tracking model carry the ₹200-crore children's-data liability and cannot retroactively re-architect into the educational-institution consent posture.

---

## 9 — Confirmed Rulings (locked 2026-06-20)

All three confirmed by Founder on 2026-06-20; this ADR is locked on that basis.

- **R1 (§2) — CONFIRMED.** The fiduciary supersession is **scoped to Edu OS**, not global; Academy B2C / Distributor OS canon stands unchanged.
- **R2 (§4) — CONFIRMED.** The Layer-1 government channel is **aggregate-statistics-only**. The moat asset is aggregate intelligence, not individual longitudinal profiles; individual cross-institutional tracking is foreclosed by this ruling.
- **R3 (§6) — CONFIRMED.** The Academy C6 read lane is **re-scoped** for Edu OS (aggregate, comprehension-only, disclosed-purpose) rather than reused as-is.

## 10 — Open Questions (non-blocking)

- **Q-EduOS-1 — RESOLVED (v1.0.1).** The channel is a logically-isolated cross-tenant read-lane: a read-only role + de-identifying aggregation views above per-tenant RLS, under its own govt-aggregator CapBAC (ADR-P002), every read logged (R09 §8). Physical separation into a standalone read-service is deferred to Phase-2 (reversible, per the System-Architecture D1 ruling). De-identification = k-anonymity + the differential-privacy seam (§4.3).
- **Q-EduOS-2:** Educational-institution carve-out — exact scope under the final Rules' schedules. Counsel to confirm. Architect for the full obligation regardless.
- **Q-EduOS-3:** DigiLocker-consent fallback path for guardians without DigiLocker.
- **Q-EduOS-4:** Coaching centres — do they qualify as "educational institutions" for the carve-out, or only formally recognised schools/colleges? Material for the 0–90-day GTM cohort.
- **Q-EduOS-5:** Consent Manager API integration timing (framework operationalising mid-2026) vs. Edu OS launch sequence.

## 11 — Canon Inheritance & Conflict Register

| Claim | Source | Status |
|---|---|---|
| Quintuple is Data Fiduciary (student/tenant/employee) | AIGF §2.2; Legal Blueprint L4 | ⚠️ SCOPED by this ADR — true for Academy B2C / Distributor OS; for Edu OS, institution is Fiduciary. Amendment queued. |
| Institution-as-Fiduciary supersedes Quintuple-as-Fiduciary | Session recap 2026-06-19 | ⚠️ READ AS EDU-OS-SCOPED — a global reading would misclassify Academy B2C. |
| Comprehension permitted; behavioural inference prohibited | Locked (do-not-relitigate) | ✅ INHERITED — restated §5 as load-bearing invariant. |
| In-region inference, no logging, DPA with Bedrock | ADR-P-001; AIGF §2.2 | ✅ INHERITED — sub-processor link §2.1. |
| C6 Quintuple-only service-role read lane | ADR-P-004; SPEC-DM-001 §10 | ⚠️ RE-SCOPED for Edu OS — §6 / R3. |
| Institution-as-tenant model | Locked (do-not-relitigate) | ✅ INHERITED — boundary §4.1. |
| DPDP children's-data rules, 13 May 2027 deadline, ₹200cr | Web-verified 2026-06-20 (MeitY notification + practitioner analyses) | ✅ FACT — counsel to confirm application detail. |
| Educational-institution consent carve-out | Web (EY analysis of DPDP Rules 2025) | 🟡 UPSIDE — counsel to confirm scope; do not rely on yet. |

---

## CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.1 | 2026-06-20 | Initial draft. Establishes the Edu-OS fiduciary boundary (institution-as-Fiduciary, scoped — R1), the minor/guardian consent pipeline, the boundary-crossing data rules and the Layer-1/Layer-2 moat-tension resolution (aggregate-only government channel — R2), and the re-scope of the Academy C6 read lane for Edu OS minors (R3). Scopes — does not overturn — AIGF §2.x and Legal-and-Governance-Blueprint L4. Status held at `draft`: R1/R2/R3 require Founder confirmation before promotion to `locked`. Verified against DPDP Rules 2025 (notified 14 Nov 2025; hard deadline 13 May 2027). | Founder (Anand Ganesan) |
| v0.1 (corrected) | 2026-06-20 | Placement correction prior to lock: relocated from `01_Canonical/Architecture/` to `03_Verticals/08_Edu-OS/03_ADR/`; retyped `architectural-decision-record` → `vertical-adr`; added `agent_scope: internal-exclude`; renamed to Edu-OS vertical ADR P-series. Edu-OS-specific governance is a vertical application, not company canon (analog to Academy Platform vertical ADRs). Supersedes the misplaced copy committed in 73e5557. | Founder (Anand Ganesan) |
| v1.0.1 | 2026-06-20 | Patch (frozen-doc — additive). §4.3 adds a differential-privacy seam (ε-budget, min-cell suppression, release-budget tracker) on top of k-anonymity — designed-in now, implemented Phase-2 — to defend high-dimensional educational aggregates against composition attacks (LAK 2025). Q-EduOS-1 resolved (logically-isolated read-lane + own CapBAC; physical separation Phase-2). Strengthens R2 (aggregate-only); does NOT amend R1/R2/R3. | Founder (AG) — with Chief Product Architect |
| v1.0 | 2026-06-20 | Locked. R1/R2/R3 confirmed by Founder. status draft→locked; version v0.1→v1.0; file renamed -v0.1→-v1.0; §9 records confirmed rulings. ADR now frozen (patch-bump or supersession only). AIGF §2.x cross-reference amendment released to author next (separate packet, 01_Canonical). | Founder (Anand Ganesan) |
| v1.0.2 | 2026-06-28 | Patch (frozen-doc — additive; does NOT amend R1/R2/R3). §4.3 disambiguates institutional identity vs student de-identification: "de-identified, cross-institutional" governs *student* identity (no individual student record; k-floored) — NOT institutional identity. The institution is named in its own Fiduciary-authorised aggregate disclosure (government school → its own education department); the government channel may surface per-institution named aggregates with students k-floored within, plus cross-institution rollups above k. Adds a production-flagged disclosure-authority carve for private/B2B institutions. Resolves the build↔vault grain question for T-5.2 (government surfacing views; named-school grain; k=10 government floor, distinct from the persona k=5 internal floor per SPEC-P008). Clarifies, does not reverse R2 — student aggregate-only protection fully preserved. | Founder (AG) — with Chief Product Architect |
