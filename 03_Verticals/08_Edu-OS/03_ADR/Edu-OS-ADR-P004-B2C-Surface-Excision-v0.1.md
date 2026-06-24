---
title: "Edu OS — B2C-Surface Excision (Institutional-Subject Conformance)"
type: vertical-adr
status: locked
version: v0.3
last_updated: 2026-06-24
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod]
related:
  - "[[Edu-OS-Product-Definition-and-Vision-v0.1]]"
  - "[[Edu-OS-ADR-P002-Tenancy-and-Role-Model-v0.1]]"
  - "[[Edu-OS-ADR-P001-Data-Governance-and-Fiduciary-v1.0]]"
  - "[[Edu-OS-Scope-and-Build-Status-Map-v0.1]]"
  - "[[Edu-OS-Consolidated-Schema-and-ERD-v0.1]]"
  - "[[Edu-OS-Migration-and-Drift-Reconciliation-Plan-v0.1]]"
  - "[[Edu-OS-Contract-Registry-v0.1]]"
  - "[[Edu-OS-Refactor-Plan-v0.1]]"
  - "[[Edu-OS-PMO-and-Master-Index-v0.1]]"
vault_path: Quintuple-KB/03_Verticals/08_Edu-OS/03_ADR/Edu-OS-ADR-P004-B2C-Surface-Excision-v0.1.md
tags: [edu-os, adr, b2c-excision, institutional-subject, data-fiduciary, capstone-regrain, stage-3]
---

# Edu OS — B2C-Surface Excision (Institutional-Subject Conformance)

## 1. Status & Scope

**LIVING** (v0.1). This ADR rules the excision of the residual **B2C surface** the absorbed MindFleet Academy substrate carried into the Edu OS target design, and conforms the scope and data layers to the **institution-as-subject** model already locked in R02 (Locked #4) and ADR-P002 (§3, §7).

It **confirms** — it does not introduce — the institutional subject: `tenant = institution = Data-Fiduciary boundary` is already canon (R02 §5, ADR-P002 §7, R04 §4), and the student already exists only as a tenant-scoped role inside the institution (ADR-P002 §3 D1), never as a B2C self-service identity. What this ADR removes is the residual B2C *mechanics* — student self-onboarding, the **B2C coupling** of the completion certificate, the B2C enrolment/payment surface — that contradict that locked model and surfaced in Stage-3 execution as the api contract-integrity fault line.

It is a **Stage-3 feasibility-reconciliation decision**: the vault was authored as vision-expansion; execution discovered the absorbed substrate still carried B2C surfaces the institutional subject excludes. This ADR rules the excision and **names the conforming amendments** (§4); it does **not** author migration DDL (→ R23) or re-author the subject (already locked). It is the citable decision root the conforming edits reference.

Scope boundary: this ADR governs the **Edu OS target design** and the `edu-os-*` refactor. The `academy-*` reference repos (Persona-1's Phase-1 substrate) are **untouched** — excision is a forward-design ruling, not a rewrite of the historical substrate.

## 2. Context

The MindFleet Academy platform — Persona-1's BUILT substrate — was a **B2C** product: students self-enrolled, self-onboarded (a self-assessment flow), paid via a `payments`/Razorpay surface, and earned completion certificates. Edu OS absorbed this substrate (tagged BUILT, per the single-source-of-truth rule) and refactors it toward the institutional product.

The vision and authorization layers were authored institution-first and are already correct: R02 defines Edu OS as the institutional-intelligence layer with the institution as Data Fiduciary; ADR-P002 scopes every role within `institution = tenant`. **But the scope map (R03) and target schema (R21) still carried the absorbed B2C mechanics** as in-scope/BUILT:

- R03 §4 (P1) lists a student-completion **`certificate`** as `BUILT | operational | in`.
- R21 §3 (C8) carries a **`payments`** table (`amount_cents, currency, provider_reference`) and a student **onboarding** surface.
- R21 §3/§10 records the live divergence `deployed profiles has no dob; orphan student_profile ALTER exists` — the academy B2C `student_profile` (carrying `email`, `onboarding_completed`, `onboarding_data`) versus the thin institutional `profiles`.

In Stage-3 the last item surfaced concretely: it is the `student_profile ↔ profiles` identity-model mismatch holding the api contract-integrity gate (`npm run ci`) red. The B2C surface is therefore not merely vestigial design — it is an active build fault line. This ADR rules its excision.

## 3. Decision — The Excision & Conformance Rulings

The institution is the subject and the tenant (confirmed). The following dispositions are ruled (founder-ratified, S-10, 2026-06-24):

| # | Concept | Ruling | Note |
|---|---|---|---|
| D1 | Institutional subject + tenant | **CONFIRMED** | Already locked (R02 Locked #4, ADR-P002 §7). Recorded here explicitly post-absorption. |
| D2 | Student SELF-onboarding | **VOID** | Student self-assessment is the forbidden profiling surface under the data-fiduciary posture (ADR-P001). Onboarding applies to institutions only; institution-onboarding is itself deferred (§8). |
| D3 | Student as provisioned user | **STAYS** | Institution-**rostered** via provisioning, not self-service. The void is self-onboarding only — students exist and use the tutor. Provisioning is not onboarding. |
| D4 | Completion certificate | **B2C coupling VOID; institution-issued record RETAINED (reframed)** | The B2C *product* — paid, self-service, Quintuple-as-issuer — is void (the payment-gate and self-onboarding path are removed). An **institution-issued completion record** to a rostered student is **retained**, reframed: operational/factual (same governance class as `completions`), institution-as-issuer (R14 §6), NEP/accreditation-aligned; not a profiling surface and outside the intelligence line. Distinct from D5 (governance certification). |
| D5 | Governance / institutional certification (go-live gate) | **STAYS** | A **distinct** concept (the council/minister certification). Must not be swept up with D4. |
| D6 | B2C enrolment + payment (Razorpay / `payments`) | **VOID** (technical surface) | Deleted from the target design now. **How institutions procure** is a commercial-model question, deferred to Stage-4 (out of vault scope). Do not invent institutional commerce in code. |
| D7 | Capstone | **STAYS, RE-GRAINED** | To the student **work-submission** lane (project / assignment / homework / workshop / any artifact) + teacher verification/validation. `ai_use_disclosure` is **retained** as an academic-integrity governance artifact. |
| D8 | P5 admissions enrolment / lifecycle | **CONFIRMED institutional** | The application -> enrolment -> exit lifecycle (R03 P5) is institutional and **stays** — it is **not** the voided B2C payment-enrolment (D6). Decompose-the-void: do not conflate. |
| D9 | Persona-1 | **= institution-rostered student** | MindFleet Academy was the B2C substrate the code came from; Persona-1 is the rostered student within the institution. |

## 4. Conforming Amendments (the cascade)

This ADR is the root the following edits cite. Each is a separate, assert-gated unit; each is read verbatim (STEP-0) before its write. **No edit re-decides; each conforms a doc to D1-D9.** Sequence leads with the R21+R23 api-ci unblock (the institutional subject is already locked upstream, so data-layer conformance need not wait on scope/spec edits).

**Executed 2026-06-24 (this session); each row its own assert-gated, sha-pinned, STEP-0-verbatim commit.**

| Order | Doc | Conformance | Commit |
|---|---|---|---|
| 1 | R21 Schema | Voided `payments` (C8); stripped B2C `enrollments.status` states; ruled thin `profiles` canonical + voided academy onboarding columns (the api-ci unblock); `certificates`/`capstone_submissions` retained (D4 fork-B / D7). | `7686b9b` |
| 2 | R23 Migration | M10 orphan `student_profile` = void dead code + payments-drop safeguard; M2 enrollment-state reconcile. No certificate drop. | `e4e975e` |
| 3 | R03 Scope Map | P1 `capstone` -> work-submission; `certificate` -> institution-issued (D4); P5 confirmed institutional (D8). | `888d0e2` |
| 4 | R24 Contracts | C1: `payments` VOID; `profile` thin-institutional (B2C self-onboarding fields excluded); `certificate` institution-issued. | `4e5cb38` |
| 5 | R13 Learning-Experience | State machine -> `rostered -> enrolled -> active -> completed`; B2C `account`/`plan`/`payment` void; `governed_record`+guardian-consent activation gate retained (re-attributed institutional). | `246f70b` |
| 6 | R22 RLS | STUDENT-SELF policy class: dropped `payments`; `certificates` retained. | `804c4f4` |
| 7 | R14 Gamification-Viva-Capstone | `capstone` re-grained to the work-submission lane + teacher verify, `ai_use_disclosure` retained (D7); certificate B2C-residue fixed, institution-as-issuer (D4 fork-B). **R11 Assessment: verified no-op** (delegates issuance to R14; already conformant). | `1be77b9` |
| 8 | R19 P5 Admissions | **Verified no-op** — P5 already institutional (D8); state machine `prospect->applicant->admitted->enrolled->active->completed`, zero B2C residue. | (no-op) |
| 9a | R28 Refactor-Plan | `payments` deployed surface tagged VOID (CODIFY-2 demolition, D6); orphan `student_profile` REBUILD/cleanup -> VOID/drop; api `auth.ts` fabricated-tenant fallback named for M3 removal (see §5). | `1b77abf` |
| 9b | R29 Fresh-Build-Guide | Coverage check: `payments` KEEP -> VOID (load-bearing); `certificates`/`enrollments`/`capstone_submissions` KEEP annotated (D4/D6/D7). R28/R29 coverage agree post-excision. | `4028e90` |

**Verified no-op (STEP-0, 2026-06-24):** R02 (sha `53173b3c...`) and R04 (sha `b9ad3803...`) carry zero B2C tokens — vision and glossary were authored institution-first; struck from the cascade. **Retained, verify-only:** R15, ADR-P002 §8, R26 reference `certificates` in the guardian comprehension-only read scope — retained under D4 fork-B, no edit. The R21+R23 edits (orders 1-2) release the stuck api lane; the `edu-os-api` reconciliation may proceed in parallel once they land. The residency Tier-A/Tier-B refinement is a **separate** data-governance decision (an ADR-P001 amendment + R09 §9 edit), not part of this excision.



## 5. Consequences

- **Risk-reducing.** Removes two DPDP liabilities from the target design at the cheapest possible moment: the payment-PII surface (`payments`/Razorpay) and the student-self-assessment profiling surface (self-onboarding). Both strengthen the institution-as-fiduciary moat by subtraction.
- **Unblocks Stage-3.** Resolves the `student_profile ↔ profiles` divergence holding the api contract gate red (R21 §10 — ruled, not deferred).
- **Defers, does not decide, commerce.** Institutional procurement is a Stage-4 commercial question; no institutional-commerce surface is invented in code here.
- **Substrate untouched.** The `academy-*` reference repos remain the Phase-1 substrate; excision is a target-design ruling.
- **Cascade complete; ADR locked.** The §4 cascade landed in full (9 orders, 10 documents, 2026-06-24); the scope/data/contract/plan layers are now internally consistent with this ADR. Promoted to `locked`.
- **Code-execution tail.** The design ruling has a code tail in `edu-os-api`: **CODIFY-1 done** (profile surface conformed to thin institutional `profiles`, B2C onboarding/email/quiz fields dropped, keyed on `id`) — local, ci-green for its scope. **CODIFY-2 mandated** (R28 §3): demolish the deployed `payments`/Razorpay/webhook surface + `force-rebuild-schema.ts`, strip the fat `profileSchema`; unblocked by orders 4/9. api-ci-green (full) depends on CODIFY-2 + the M3 fix below.
- **Execution-discovered isolation finding (M3, security-critical).** CODIFY-1 surfaced a hardcoded fabricated-tenant fallback in the api `auth.ts` (assigns a default tenant when a JWT carries none) — a code path that fabricates the fiduciary boundary this product is sold on. It is the api-side instance of the platform `user_metadata.tenant_id` isolation-hole already mandated for closure (R28 §3, M3). Both surfaces close at M3 (Phase-1, security-critical); synthetic-data-only until then. Named in R28, carried as an R36 lesson (a deployed path violating an already-ruled design line, normalized as 'default-tenant design').

## 6. Alternatives Considered

- **Retain B2C optionality** (keep payments/self-onboarding for a possible future B2C lane). Rejected: it carries standing DPDP liability, contradicts the B2G-primary subject, and leaves the api-ci fault line unresolved. A future B2C lane, if ever pursued, is a deliberate new decision — not a reason to carry dead surface now.
- **A full subject-rewrite ADR.** Rejected: the institutional subject is already locked (R02, ADR-P002); this is excision + conformance, not a subject change. A rewrite would imply the vision layer was wrong — it was not.

## 7. Cross-Reference

- **Confirms:** R02 (institution = Data Fiduciary; tenant = fiduciary boundary), ADR-P002 §3/§7 (student as tenant-scoped role; `tenant = institution`), R04 §4 (tenant = institution).
- **Governed by:** ADR-P001 (the fiduciary posture that makes student self-assessment a forbidden surface).
- **Cascades into:** R03, R21, R23, R24, R11, R14, R19, R28, R02, R04 (§4).

## 8. Open Questions

- **Institution onboarding** — the institution-provisioning/onboarding flow is **deferred** (too early; no flow built). Not in scope of this ADR; flagged for a later window.
- **Institutional procurement model** — how institutions procure Edu OS -> **Stage-4** (commercial project, out of vault scope).

## 9. Amendment Protocol

This ADR is `living` while its §4 cascade is in flight; it increments in place as the cascade surfaces detail. It promotes to `locked` when the cascade completes and the R28/R33 dispositions are reconciled. Subsequent change is by patch-bump or supersession per the Authoring-Protocol §8. A reversal of the B2C-excision (re-introducing a B2C lane) is a new decision superseding this ADR, not an in-place edit.

## 10. CHANGELOG

| Version | Date | Change | Author |
|---|---|---|---|
| v0.3 | 2026-06-24 | **Cascade complete; ADR LOCKED.** §4 rewritten to the executed 9-order sequence with real commit hashes (`7686b9b`-`4028e90`); R11/R19 recorded as verified no-ops; R02/R04 the earlier no-ops. §5: CODIFY-1-done / CODIFY-2-mandated tail + the M3 api `auth.ts` fabricated-tenant-fallback isolation finding recorded. **Repaired a v0.2 (`5be8b20`) authoring corruption discovered at lock-time:** the §3 decision table had D7 truncated mid-row and fused to the §4 header, and **D8 (P5-institutional) + D9 (Persona-1 = institution-rostered student) were erased**; both recovered byte-exact from the v0.1 blob (`3052f81`) and restored (live fork-B D4 preserved, not regressed); two stale old-§4 fragments removed. status living -> locked (§9). | Founder (AG) — with Chief Product Architect |
| v0.2 | 2026-06-24 | Cascade scope corrected from STEP-0 verbatim reads (founder-ruled, fork-B). D4 refined: the B2C certificate *coupling* (paid, self-service, Quintuple-as-issuer) is VOID, but an institution-issued completion record is RETAINED, reframed (operational/factual, same class as `completions`, institution-as-issuer per R14 §6) — not a blanket void. §4 re-sequenced to lead with the R21+R23 api-ci unblock; added R13 (B2C learning state-machine reframe), R22 (STUDENT-SELF `payments` drop), R29 (Fresh-Build dispositions); R02/R04 struck as verified no-ops (zero B2C tokens); R15/ADR-P002 §8/R26 certificate read-scope retained (verify-only). | Founder (AG) — with Chief Product Architect |
| v0.1 | 2026-06-24 | Initial. Rules the B2C-surface excision and conforms scope/data layers to the locked institution-as-subject model (R02, ADR-P002). Dispositions D1–D9 (founder-ratified, S-10): self-onboarding / certificate / B2C-payment VOID; student-as-rostered, governance-certification, P5-enrolment STAY; capstone RE-GRAINED to work-submission. Names the conforming cascade (§4); the R21+R23 edits are the api-ci unblock. Authored as the Stage-3 feasibility-reconciliation decision root. Register transition R37 planned->living (PMO v0.48). | Founder (AG) — with Chief Product Architect |
