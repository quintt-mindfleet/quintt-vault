---
title: "Edu OS — P1 Gamification / Viva / Capstone / Anti-Piracy (SPEC-P004)"
type: vertical-kb
status: locked
version: v0.1.1
last_updated: 2026-06-24
owner: Anand Ganesan (Founder & MD)
classification: Internal — Authoritative
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-SPEC-P001-Assessment-and-Remediation-v0.1]]"
  - "[[Edu-OS-SPEC-P003-Learning-Experience-and-Progression-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-Contract-Registry-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/02_Specs/Edu-OS-SPEC-P004-Gamification-Viva-Capstone-Anti-Piracy-v0.1.md
tags: [edu-os, spec, p1, gamification, summative, capstone, viva, certificate, anti-piracy]
---

# Edu OS — P1 Gamification / Viva / Capstone / Anti-Piracy (SPEC-P004)

> The completion-and-credential cluster: gamification, the summative viva/capstone path,
> certificate issuance, and content protection. Built Academy substrate (Trophy.so gamification,
> the AE program-tiered summative path, the two-gate model, the 7-layer protection hierarchy) is
> restated here tagged `BUILT`; never cross-referenced. Formative mastery is R11; learning
> experience R13; tutor R12; schema R21.

## §1 — Scope & Placement
R14 governs the P1 endgame surfaces: gamification, the summative (capstone + viva) credential gate,
certificate issuance, and anti-piracy. It **inherits** the two-gate model + formative mastery (R11),
completion eligibility (R13), comprehension-only + fiduciary (ADR-P001), the assessor role / ASSESSOR
RLS class (ADR-P002), the `gamification_events/capstone_submissions/viva_records/rubrics/
assessor_*/certificates` schema (R21), and C1 contracts. It does **not** own formative mastery (R11),
learning experience (R13), the tutor (R12), or DDL (R21).

## §2 — Gamification (`BUILT` + `FRESH`)
Trophy.so SaaS; **pseudonymous IDs + learning-checkpoint/XP events only, no PII** (Blueprint D4);
fire-and-forget via C1 `POST /v1/events`; `gamification_events` table. **`FRESH` (Locked #2):**
gamification is operational engagement mechanics only — pseudonymous, never behavioural profiling
of a minor, and never a ranking that infers or exposes individual behavioural traits.

## §3 — Summative Path: Viva & Capstone (`BUILT` + `FRESH`)
The **second gate**, distinct from formative mastery (R11). Program-tiered (AE-D3): **Foundations**
= formative-only (no capstone); **Practitioner** = formative + capstone/viva; **Builder** out of
scope. Tables: `capstone_submissions` (student, versioned append; STUDENT-SELF + ASSESSOR),
`viva_records` (assessor-written, immutable), `rubrics` (published scoring, TENANT-READ),
`assessor_assignments` (ASSESSOR scope), `assessor_certifications` (the MA-### registry; status ∈
active|suspended|revoked; backs `is_assessor()`). Certification gate = capstone submitted + viva
`result = pass`. **`FRESH`:** assessor is a tenant-scoped Role/Skill (ADR-P002); assessment is of
**competence/comprehension only** — no behavioural inference.

**`FRESH` (ADR-P004 D7 — capstone re-grain):** `capstone` is re-grained from a Practitioner-only summative gate to the general **student work-submission lane** — project / assignment / homework / workshop / any artifact + **teacher verification**. The mechanism is unchanged: `capstone_submissions` (student, versioned append; STUDENT-SELF + ASSESSOR) is the substrate for **both** the Practitioner summative artifact (retained BUILT) and the general teacher-verified work submission. `ai_use_disclosure` is **retained**, now an **academic-integrity governance artifact** (institution-facing). This widens the grain (what a capstone *is*), not the storage shape.

## §4 — Certificate Issuance (`BUILT` + `FRESH`)
The certification gate (summative pass, program-tiered) triggers issuance: PDF + unique
`verify_code` + DB credential record (Phase-1); public verify endpoint (C1 `GET /v1/certificates/
verify/{code}`, **no PII**); Open Badges 3.0 / W3C Verifiable Credentials (Phase-2).
`governed_record` consent is required to issue (R21 `consents`). **`FRESH`:** the **institution is
the credential issuer** (Data Fiduciary, ADR-P001); Quintuple is processor. Institutional
credentialing (course/chapter completion + program credentials) is the credential surface — it
**replaces** the voided B2C tiers (ADR-P004 D4 fork-B: the B2C product is void; the institution-
issued completion record stays). The `verify_code` + public verify endpoint carry **no PII**.

## §5 — Content Protection / Anti-Piracy (`BUILT` + `FRESH`)
Seven-layer hierarchy (strongest→weakest): **L1** auth + enrollment gate, **L2** session-scoped
JWT on the content API, **L3** canon/delivery physical split (answer keys never reachable via the
tutor — the Two-Consumer Split, R12/R11), **L4** pseudonym watermark (frontend, traceable), **L5**
text-selection/right-click disable, **L6** print-CSS block, **L7** devtools-detection + blur.
L1–L3 are backend/architectural (the real protection); L4–L7 are frontend deterrents. **`FRESH`
(Locked #2):** the watermark and devtools detection collect **no PII and feed no behavioural
inference** about a minor — they are anti-piracy deterrents only; the watermark is a pseudonymous
trace, not profiling.

## §6 — Comprehension-Only Alignment
Gamification, summative assessment, and protection are all operational/competence signals; no
behavioural or predictive inference on minors (Locked #2). De-identified aggregate completion and
credential rates feed ADR-P001's aggregate-only government channel — never individual records.

## §7 — BUILT vs FRESH map
| Element | BUILT | FRESH |
|---|---|---|
| Gamification (Trophy.so, pseudonymous, no PII) | Yes | operational-only guardrail (Locked #2) |
| Summative capstone/viva, program-tiered, ASSESSOR class | Yes | assessor as ADR-P002 Role/Skill; competence-only; **capstone re-grained to the work-submission lane + teacher verify, `ai_use_disclosure` retained (D7)** |
| Two-gate model | Yes | — |
| Certificate (PDF + verify; VC Phase-2) | Yes | institution-as-issuer; institutional credentialing **replaces voided B2C tiers (D4 fork-B)** |
| 7-layer anti-piracy | Yes | no-PII / no-behavioural guardrail on L4/L7 |

## §8 — Cross-References
Depends on: R11 (two-gate/mastery), R13 (completion eligibility), R21 (tables), ADR-P001/P002,
C1. Feeds: R15 (parent–teacher alerts on completion/credential), R27 (audit of issuance), R26
(consent for issuance).

## §9 — Open Flags
- Verifiable-Credentials (Open Badges 3.0 / W3C VC) is Phase-2; Phase-1 is PDF + verify_code.
- Builder program tier is out of P1 scope (AE-D3); revisit if institutional demand appears (Phase-2).

## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v0.1.1 | 2026-06-24 | ADR-P004 B2C-excision conformance. §3: `capstone` re-grained (D7) from a Practitioner-only summative gate to the general student **work-submission lane** (project/assignment/artifact + teacher verification) — same `capstone_submissions` mechanism, widened grain; `ai_use_disclosure` retained as an academic-integrity governance artifact. §4: institutional credentialing **replaces** the voided B2C tiers (D4 fork-B; institution-as-issuer already ruled, residue phrasing corrected); verify endpoint no-PII restated. §7 map rows updated. Gamification/anti-piracy/two-gate/assessor unchanged. Patch-bump (Authoring-Protocol §8). | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-20 | Initial P1 Gamification/Viva/Capstone/Anti-Piracy spec. BUILT: Trophy.so pseudonymous gamification (no PII); program-tiered summative capstone/viva (AE-D3) with ASSESSOR class + assessor registry; two-gate certification + PDF/verify certificate (VC Phase-2); 7-layer content-protection hierarchy. FRESH: gamification/watermark/devtools reframed operational-only & no-PII/no-behavioural (Locked #2); assessor as ADR-P002 Role/Skill; institution-as-credential-issuer (ADR-P001). | Founder (AG) — drafted with Chief Product Architect |
