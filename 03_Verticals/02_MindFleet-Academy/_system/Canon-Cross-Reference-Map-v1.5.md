# Canon-Cross-Reference-Map
> **Version:** 1.5
> **Status:** LIVE — Updated post-Wave 3.6 and legal/operational document production
> **Owner:** Founder (strategic) + Sharmila (operational use)
> **Vault path:** `MindFleet-Academy/_system/Canon-Cross-Reference-Map.md`
> **Previous version:** v1.4 (Wave 3.5 Batch 6 state)
> **Purpose:** Single reference for: which chapters depend on which, which workstream documents govern which programme components, and how legal documents connect to operational documents

---

## HOW TO USE THIS MAP

**For curriculum design:** Use the dependency columns to understand which chapters must precede which. Never deliver a chapter to students before its prerequisites have been taught.

**For trainer preparation:** Use the "Tier 1 session" and "Tier 2 tier/pathway" columns to know which chapters are delivered when and at what depth.

**For legal/compliance:** Use the Legal Document Connections table to identify which legal agreement governs which programme activity.

**For Sharmila:** The Operations Quick Reference at the bottom (Section 4) is the day-to-day guide.

---

## SECTION 1 — CURRICULUM CHAPTER MAP

### Tier 1 Chapters (13 chapters + 3 Priority 1 frameworks)

| Chapter ID | Title | Layer | Tier 1 Session | Tier 2 Pathway(s) | Prerequisites | Primary connections |
|---|---|---|---|---|---|---|
| V1.1.1 | AI Risk Periodic Table | C Foundational | S02 + S03 | All pathways Phase 1 + T2.V1.1.1 | None — first content chapter | → V3.1.1 (data risks); → G2 (risk gates); → V3.2.1 (regulatory risk) |
| V1.2.1 | OWASP Top 10 LLM | A External | S08 (intro only) | T2.V1.2.1 | V1.1.1 | → V3.1.1 (pillar responses); → G3 (TAP/AGORA) |
| V2.2.1 | NIST AI RMF | A External | S06 (intro) | T2.V2.2.1 | V1.1.1 + V3.1.1 | → G2 (GOVERN/MAP/MEASURE/MANAGE alignment) |
| V2.2.2 | EU AI Act | A External | S08 (intro) | T2.V2.2.2 | V1.1.1 + V2.3.1 | → V3.2.1 (DPDPA parallel); → V2.3.1 (India trajectory) |
| V2.3.1 | Indian AI Policy | B Regulatory | S07 (overview) | T2.V2.3.1 | V1.1.1 | → V3.2.1 (DPDPA); → V3.2.6 (sector summary) |
| V2.4.1 | Autonomous Enterprise | C Foundational | S01 (intro) + S09 (full) | T2.V2.4.1 | V1.1.1 + V3.1.1 | → G2 (governance as AE enabler); → I=MC² |
| V3.1.1 | Eight Pillars Data Governance | C Foundational | S04 + S05 | All pathways Phase 1 + T2.V3.1.1 | V1.1.1 | → G2 (data quality gates); → V3.2.1 (Pillars 4,7,8 = DPDPA) |
| V3.2.1 | DPDPA 2023 | B Regulatory | S07 (primary) | T2.V3.2.1 | V3.1.1 | → V3.2.6 (DPDPA in landscape); → Pillar 4, 7, 8 |
| V3.2.2 | RBI Master Direction | B Regulatory | S07 (mention) | T2.V3.2.2 | V3.2.1 | → V3.2.6; → Pillar 8 (audit trail requirement) |
| V3.2.3 | IRDAI Guidelines | B Regulatory | S07 (mention) | T2.V3.2.3 | V3.2.1 | → V3.2.6; → Pillar 4, 5 (security/access) |
| V3.2.4 | SEBI AI Governance | B Regulatory | S07 (mention) | Not Tier 2 dedicated — within T2.V3.2.2 BFSI | V3.2.1 + V3.2.2 | → V3.2.6; → G2 (model validation) |
| V3.2.5 | Companies Act | B Regulatory | S07 (mention) | Not Tier 2 dedicated — within T2.V2.3.1 | V3.2.1 | → V3.2.6; → V2.4.1 (board accountability) |
| V3.2.6 | Indian Regulatory Sector Summary | B Synthesis | S07 (frame) | T2.V2.3.1 (reference) | V3.2.1 + V3.2.2 + V3.2.3 + V3.2.4 + V3.2.5 | Synthesis chapter — all Layer B chapters |
| G1 | Quintuple Persona Mesh | C Priority 1 | Not in Tier 1 | T2.G1 Pathway 3 only | G2 | → G3 (protocols govern personas) |
| G2 | Quintuple Governance Cycle | C Priority 1 | S06 (Tier 1 intro) | All pathways Phase 1 (Tier 2 depth) + T2.G2 | V1.1.1 + V3.1.1 | → G1 (personas governed by cycle); → G3 (protocols within cycle) |
| G3 | Quintuple Protocol Stack | C Priority 1 | Not in Tier 1 | T2.G3 Pathway 3 only | G2 + G1 | → V1.2.1 (OWASP TR-4 = AGORA; LLM07 = TAP) |

### Tier 2 Expansion Chapters (12 chapters)

| Chapter ID | Source | Tier 2 Pathway | Authoring discipline | Prerequisites |
|---|---|---|---|---|
| T2.V1.1.1 | V1.1.1 | All pathways Phase 1 | Layer C foundational | V1.1.1 + all Phase 1 Tier 1 sessions |
| T2.V1.2.1 | V1.2.1 | Not pathway-specific — taught in Tier 2 security context | Layer A framework-operational | V1.2.1 + G3 |
| T2.V2.2.1 | V2.2.1 | Not pathway-specific | Layer A framework-operational | V2.2.1 + G2 |
| T2.V2.2.2 | V2.2.2 | Not pathway-specific (EU expansion context) | Layer A framework-operational | V2.2.2 + V3.2.1 + T2.V2.2.1 |
| T2.V2.3.1 | V2.3.1 | Pathway 4 (primary) + Pathway 1 (reference) | Layer B policy-anchored | V2.3.1 + V3.2.6 |
| T2.V2.4.1 | V2.4.1 | Pathway 4 primary content | Layer C foundational | V2.4.1 + all Phase 1 Tier 2 |
| T2.V3.1.1 | V3.1.1 | All pathways Phase 1 | Layer C foundational | V3.1.1 + T2.V1.1.1 |
| T2.V3.2.1 | V3.2.1 | Pathway 1 primary + Pathway 2 reference | Layer B statutory-anchored | V3.2.1 + T2.V3.1.1 |
| T2.V3.2.2 | V3.2.2 | Pathway 2 primary | Layer B statutory-anchored | V3.2.2 + T2.V3.2.1 |
| T2.V3.2.3 | V3.2.3 | Pathway 2 (IRDAI variant) | Layer B statutory-anchored | V3.2.3 + T2.V3.2.1 |
| T2.G1 | G1 | Pathway 3 Phase 2 | Layer C Priority 1 deployment | G1 + T2.G2 |
| T2.G2 | G2 | All pathways Phase 1 (Tier 2 depth) | Layer C Priority 1 deployment | G2 + T2.V1.1.1 + T2.V3.1.1 |
| T2.G3 | G3 | Pathway 3 Phase 2 | Layer C Priority 1 deployment | G3 + T2.G1 |

---

## SECTION 2 — WORKSTREAM DOCUMENTS MAP

| Document ID | Title | Governs | References | Supersedes |
|---|---|---|---|---|
| WS2.4 | Delivery Model | Programme delivery format, FDP structure, Playground architecture | College MoU Schedule B | — |
| WS2.5 | Capstone Architecture (original) | Tier 1 and Tier 3 capstone design | WS3.6.D1–D4 (Tier 2 superseded) | Superseded for Tier 2 by WS3.6.D1 |
| WS2.6 | Platform Hooks | Live System Walkthrough design, Quintuple deployment access | G2, G1, G3 chapters | — |
| WS3.6.D1 | Tier 2 Capstone Integration Architecture | Four-pathway system, 15-session Tier 2 delivery structure | All Tier 2 chapters, WS3.6.D2–D4 | Supersedes WS2.5 for Tier 2 |
| WS3.6.D2 | Capstone Selection Pathways | Student pathway selection, mentor assignment, cohort management | WS3.6.D1, WS3.6.D3–D4 | — |
| WS3.6.D3 | Examiner Training Material | Scoring rubric, canonical question sets, calibration | WS3.6.D1, WS3.6.D4 | — |
| WS3.6.D4 | Capstone Defence Protocol | 25-minute defence structure, large-cohort logistics, result communication | WS3.6.D2, WS3.6.D3 | — |

---

## SECTION 3 — DELIVERY TOOLKIT AND OPERATIONAL DOCUMENTS MAP

### Tier 1 Delivery Toolkit

| Document ID | Title | Governs | References |
|---|---|---|---|
| WS-T1-DT-00 | Master Programme Architecture | Full Tier 1 programme design, 10-session map, trainer standards | All WS-T1-S01 through S10 |
| WS-T1-S01 | S01: AI in the Real World | Session 1 delivery | V2.4.1 intro, WS-T1-DT-00 |
| WS-T1-S02 | S02: Risk Periodic Table Part 1 | Session 2 delivery | V1.1.1 (Categories 1–4) |
| WS-T1-S03 | S03: Risk Periodic Table Part 2 | Session 3 delivery | V1.1.1 (Categories 5–8 + severity) |
| WS-T1-S04 | S04: Data Foundation | Session 4 delivery | V3.1.1 (Pillars 1–4) |
| WS-T1-S05 | S05: Data Governance in Practice | Session 5 delivery | V3.1.1 (Pillars 5–8) |
| WS-T1-S06 | S06: AI Governance Lifecycle | Session 6 delivery | G2 (Tier 1) + V2.2.1 (intro) |
| WS-T1-S07 | S07: India's AI Regulatory Landscape | Session 7 delivery | V3.2.1 + V2.3.1 + V3.2.6 |
| WS-T1-S08 | S08: Global AI Governance | Session 8 delivery | V2.2.2 + V1.2.1 (intro) |
| WS-T1-S09 | S09: Autonomous Enterprise + Careers | Session 9 delivery | V2.4.1 (full) |
| WS-T1-S10 | S10: Integration + Assessment | Session 10 delivery + assessment | Synthesis of S01–S09 |

### FDP Curriculum

| Document ID | Title | Governs |
|---|---|---|
| WS-FDP-00 | FDP Master Architecture | Full 6-day FDP design, faculty profile, certification criteria |
| WS-FDP-D01 | Day 1: AI Governance Foundations | FDP Day 1 delivery (Risk Periodic Table) |
| WS-FDP-D02-D04 | Days 2–4: Data, Architecture, Regulation, Co-facilitation | FDP Days 2–4 delivery |
| WS-FDP-D05-D06 | Days 5–6: Assessor Training + Certification | FDP Days 5–6 + certification assessment |

### Trainer Certification Programme

| Document ID | Title | Governs |
|---|---|---|
| WS-TC-00 | Trainer Certification Programme | Full 10-day certification design, four profiles, assessment |
| WS-TC-01 | Anchor Paper Specification | 8 anchor papers specification for Founder authoring |

---

## SECTION 4 — LEGAL DOCUMENTS MAP

| Document ID | Title | Governs | Connects to |
|---|---|---|---|
| Sharmila_Offer-Letter | Sharmila Offer Letter | Sharmila engagement | Employment Agreement |
| Sharmila_Employment-Agreement | Sharmila Employment Agreement | Sharmila full terms | Role Charter |
| Sharmila_Role-Charter | Sharmila Role Charter | Day-to-day operations reference | All operational documents |
| College-MoU-Template (.docx + .md) | College MoU Template | Institutional partnership | MoU Schedule B = WS2.4 |
| IP-Doctrine | IP Doctrine | All IP classification and protection | All curriculum documents |
| Trainer-Employment-Agreement | Trainer Employment Agreement | Full-time trainers | WS-TC-00 |
| Trainer-Contractor-Agreement | Trainer Contractor Agreement | Contract trainers | WS-TC-00 |
| Student-Enrolment-Terms | Student Enrolment Terms + Privacy Notice | Student direct consent | DPDPA compliance |
| Tier3-Internship-Agreement | Tier 3 Internship Agreement | Builder Cohort interns | WS3.6.D1 (Tier 3 pathway) |
| Accreditation-Recognition-Roadmap | Accreditation + Recognition Roadmap | Government scheme strategy | Naan Mudhalvan file |
| Faculty-Cofacilitator-Agreement | Faculty Co-facilitator Agreement | Individual faculty IP/access | WS-FDP-00 |
| Capstone-IP-Consent-Form | Capstone IP and Consent Form | Student capstone work product rights | WS3.6.D1–D4 |
| CSR-Sponsorship-Agreement | CSR Sponsorship Agreement | Corporate CSR funders | College MoU |

---

## SECTION 5 — SYSTEM DOCUMENTS MAP

| Document ID | Version | Content | Action required |
|---|---|---|---|
| Canon-Decisions-Log | v2.2 (pending v2.3) | All strategic decisions through Wave 3.6 + legal session | Append v2.3 entries from WS3.6 legal session pending entries file |
| Canon-Cross-Reference-Map | v1.5 (this document) | Full map of all canonical documents | Replace v1.4 in vault |
| AG-Persona-Prompt | v2.0 | Founder cognitive profile and operating parameters | Live — no update needed |
| Canonical-Facts | April 2026 | Company, product, traction facts | Review against current state before SIASC pitch |
| Emotional-Pattern-Index | April 2026 | Founder emotional pattern tracking | Live — updated by Founder |
| Founder-Risk-Model | April 2026 | Founder collapse vector monitoring | Live — updated by Founder |

---

## SECTION 6 — DEPENDENCY HIERARCHY (TEACHING ORDER)

The following dependency hierarchy ensures no content is taught before its prerequisites are in place. This governs both Tier 1 session sequencing and Tier 2 phase design.

```
FOUNDATION (no prerequisites):
  └── V1.1.1 AI Risk Periodic Table

SECOND LAYER (requires V1.1.1):
  ├── V3.1.1 Eight Pillars of Data Governance
  ├── V2.3.1 Indian AI Policy (overview level)
  └── V2.4.1 Autonomous Enterprise (intro level)

THIRD LAYER (requires V1.1.1 + V3.1.1):
  ├── G2 Quintuple Governance Cycle
  ├── V2.2.1 NIST AI RMF
  └── V3.2.1 DPDPA 2023

FOURTH LAYER (requires DPDPA + G2):
  ├── V3.2.2 RBI Master Direction
  ├── V3.2.3 IRDAI Guidelines
  ├── V3.2.4 SEBI AI Governance
  └── V3.2.5 Companies Act

FIFTH LAYER (requires all Layer B):
  └── V3.2.6 Indian Regulatory Sector Summary

PRIORITY 1 FRAMEWORKS (requires G2 as prerequisite):
  ├── G1 Persona Mesh (requires G2)
  └── G3 Protocol Stack (requires G2 + G1)

EXTERNAL FRAMEWORKS (require strong foundation):
  ├── V1.2.1 OWASP (requires V1.1.1 + G3)
  ├── V2.2.2 EU AI Act (requires V1.1.1 + V2.3.1 + V3.2.1)
  └── V2.4.1 Full (requires all Layer B + G2)

TIER 2 EXPANSIONS (require corresponding Tier 1 + cross-references):
  See Section 1 Tier 2 table above
```

---

## SECTION 7 — OPERATIONS QUICK REFERENCE (SHARMILA)

**Before each college engagement:**
1. Check College MoU is executed — Schedule A completed, Founder reviewed, signed on stamp paper
2. Confirm FDP delivered and faculty co-facilitator roster confirmed for this institution
3. Confirm Trainer Certification Programme completers assigned to this institution's sessions (Profile match per WS3.6.D2)
4. Add institution to Naan Mudhalvan pre-qualification file

**Before each Tier 1 session delivery:**
1. Session guide distributed to lead trainer (WS-T1-S01 through S10 per session)
2. Attendance sheet printed (one per session)
3. Geo-tagged photo taken at session start
4. Session delivery log submitted by trainer within 24 hours

**Before each Tier 2 cohort:**
1. Pathways confirmed per WS3.6.D2
2. Mentor assignments confirmed (mentor profiles match pathways)
3. Capstone IP Consent Forms distributed at Session 13
4. Anchor Papers distributed to examiner panel (sealed — 12 hours before calibration)
5. Examiner calibration session conducted — 1 week before first defence

**Before any college signing (legal checklist):**
- College MoU Schedule A fully populated ✓
- Founder reviewed ✓
- Stamp paper value confirmed with CA ✓
- Signatory authority confirmed (can the Principal sign alone?) ✓
- Sharmila's outstanding SIASC dues resolved (SIASC only) ✓

---

> **Document version:** v1.5
> **Canon production status:** Complete
> **Vault path:** `MindFleet-Academy/_system/Canon-Cross-Reference-Map.md`
> **Previous version (v1.4):** Replace with this document
