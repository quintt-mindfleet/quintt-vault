---
title: College Customer Intelligence Index v1.0
type: standing-index
domain: 4
status: draft
canon_version: v1.0
last_updated: 2026-05-26
owner: researchpod (Founder-held until Edu OS Researcher in seat)
classification: Hybrid IP
access: full-read-all-team
priority: P0
cadence: weekly
maintenance_status: active
last_maintained: 2026-05-26
next_due: 2026-06-02
consumers:
  - salespod
  - masterpod
parent_document:
  - "[[Research-and-Intelligence-Blueprint-v1.0]]"
governed_by:
  - "[[Standing-Index-Registry-v1.0]]"
related:
  - "[[Research-and-Intelligence-Blueprint-v1.0]]"
  - "[[Standing-Index-Registry-v1.0]]"
  - "[[researchpod-Scope-v1.0]]"
  - "[Edu-OS-Reconnaissance-Methodology](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Edu-OS-Reconnaissance-Methodology.md)"
  - "[[Business-Sales-and-GTM-Blueprint-v1.0]]"
vault_path: Quintuple-KB/06_Research/04_Customer-Intelligence/College-Customer-Intelligence-Index-v1.0.md
tags: [standing-index, customer-intelligence, college, academy, domain-4, researchpod, salespod, p0]
---
# College Customer Intelligence Index v1.0
> The canonical pre-acquisition intelligence store for MindFleet Academy college customers. The compounding record of which institutions to pursue, who decides, how well they fit, and when the window is open — feeding [[salespod]] researched, qualified leads.
**Domain:** 4 — Customer Intelligence (pre-acquisition mode) · **Cadence:** Weekly (active Academy sales cycle) · **Owner:** researchpod (Founder-held until Edu OS Researcher in seat) · **Consumers:** [[salespod]] (primary), [[masterpod]] · **Last maintained:** 2026-05-26 · **Next due:** 2026-06-02 · **Maintenance status:** 🟢 Active
---
## §0 — HOW TO USE THIS INDEX
**What this is.** The single source of truth for *intelligence about colleges as Academy customers* — institutional profiles, decision-maker maps, fit assessments, intent/timing signals, and channel intelligence. It is the pre-acquisition (Domain 4) compounding asset per [[Research-and-Intelligence-Blueprint-v1.0]] §3A.
**What this is NOT.** It is not the sales pipeline tracker. Pipeline stage, activity logging, and close tracking live in salespod's CRM per [[Business-Sales-and-GTM-Blueprint-v1.0]] §3A (S1). This Index *feeds* salespod qualified leads; salespod runs the motion.
| This Index owns (researchpod) | salespod / CRM owns |
|---|---|
| Institutional profile, decision-maker map, fit, intent/timing signals, channel intelligence | Pipeline stage, activity log, qualification-to-close, revenue |
The Index carries a single **read-only** pointer to the current CRM stage per college, for context only. It never updates or owns pipeline state.
**Schema.** This Index uses the **profile-oriented variant** of the common schema in [[Standing-Index-Registry-v1.0]] §3: Current State (§2) is organized as one profile block per college, and every attribute within a profile carries the §3 quality discipline — fact/hypothesis labelled, confidence declared, source cited and dated.
**Data handling.** Decision-maker contact details are personal data, held as Hybrid IP and processed on a legitimate-interest basis for B2B outreach per [[researchpod-Scope-v1.0]] §9.2 and [[AI-Governance-Framework-v1.0]]. Not shared outside the team.
---
## §1 — COLLEGE-PROFILE SCHEMA
Every college profile in §2 carries these field groups. This is the College-specific instantiation of the Registry §3 schema.
**A. Institution Profile**
Name · Type (Engineering / Arts & Science / University / Autonomous / Deemed) · Location (City, State) · Approx. student count · Accreditation (NAAC grade + cycle/expiry, NBA status, autonomous status) · Affiliation (university / board)
**B. Decision-Maker Map**
For each contact: Role (Principal/Director · Dean · HoD CS/IT · TPO · IQAC Coordinator · Management/Trustee · CSR contact) · Name · Contact · Authority (Decider / Influencer / Gatekeeper) · Relationship (Cold / Warm / Engaged) · Source · Date
**C. Institutional Fit Assessment**
Fit (High / Medium / Low) · Rationale (student profile relevance, AI-governance interest, budget capacity, CSR access) · Confidence · Source
**D. Intent / Timing Signals**
Accreditation cycle window (NAAC visit upcoming → high intent for AI-governance credentials) · Placement season · Budget cycle · Expressed interest · each with confidence, source, date
**E. Channel Intelligence**
CSR-sponsorship channel (corporate sponsor available?) · Referral / warm-intro path · Faculty co-facilitator angle per [Edu-OS-Reconnaissance-Methodology](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/_system/Edu-OS-Reconnaissance-Methodology.md)
**F. Pipeline Reference (READ-ONLY)**
Current CRM stage per [[Business-Sales-and-GTM-Blueprint-v1.0]] Academy B2B stages (Institution Identified → Decision-maker Mapped → Initial Meeting → Proposal Sent → MoU Negotiation → MoU Signed → Onboarding). **Mirror from CRM only. Not maintained here.**
---
## §2 — CURRENT STATE (PER-COLLEGE PROFILES)
> 🔧 **TEMPLATE PROFILE BELOW — illustrative structure only, not a real prospect.** When populating, replace with real colleges; delete this template once at least one real profile exists. Real population is operational (Founder / Edu-OS Researcher) on the weekly cadence.
### 🔧 [TEMPLATE] Example Institute of Technology
**A. Institution Profile**
- Name: Example Institute of Technology *(template)*
- Type: Engineering (Autonomous)
- Location: [City], Tamil Nadu
- Student count: ~3,500
- Accreditation: NAAC A · next cycle [YYYY] · NBA (select programmes) · Autonomous since [YYYY]
- Affiliation: [University]
**B. Decision-Maker Map**
| Role | Name | Contact | Authority | Relationship | Source | Date |
|---|---|---|---|---|---|---|
| Principal | [Name] | [contact] | Decider | Cold | [source] | YYYY-MM-DD |
| TPO | [Name] | [contact] | Influencer | Warm | [source] | YYYY-MM-DD |
| IQAC Coordinator | [Name] | [contact] | Gatekeeper | Cold | [source] | YYYY-MM-DD |
**C. Institutional Fit Assessment**
- Fit: High *(template)* — Confidence: Medium — Source: [source, dated]
- Rationale: large CS/IT cohort; NAAC cycle approaching (governance-credential intent); autonomous status enables curriculum flexibility.
**D. Intent / Timing Signals**
- NAAC visit window: [window] — High intent — Confidence: Medium — [source, dated]
- Placement season: [months] — [source]
- Expressed interest: [none yet / details] — [source, dated]
**E. Channel Intelligence**
- CSR-sponsorship channel: [corporate sponsor / none known] — [source]
- Warm-intro path: [referral path / none] — [source]
**F. Pipeline Reference (read-only, from CRM)**
- CRM stage: Institution Identified *(mirror only — maintained in salespod CRM)*
---
*(Real college profiles are appended here, one block per institution, following the §1 schema. Each profile's claims carry source, date, and confidence per Registry §3.)*
---
## §3 — CHANGE LOG
The temporal record of what changed in this Index — profiles added, fit reassessments, decision-maker changes, intent-signal shifts. This is what makes the Index a compounding asset rather than a snapshot.
| Date | Change | Superseded | Source |
|---|---|---|---|
| 2026-05-26 | Index authored — structure, schema, template profile. No real profiles yet. | — | Batch 3 authoring |
---
## §4 — OPEN QUESTIONS / WATCH ITEMS
- NAAC accreditation-cycle calendar for target states (TN first) — needed to time outreach to high-intent windows. *(structural watch item)*
- CSR-sponsorship channel map — which corporates fund AI/education CSR in target geographies (feeds Channel Intelligence). *(structural watch item)*
- Confirm with [[salespod]] the CRM field that this Index's Pipeline Reference mirrors, to avoid drift.
---
## §5 — SOURCES REGISTRY
Every source cited in any profile is listed here, dated. No profile claim references a source absent from this registry.
| Source ID | Source | Date accessed | Notes |
|---|---|---|---|
| *(populated as profiles are added)* | | | |
---
## §6 — MAINTENANCE NOTE
**Cadence:** Weekly during the active Academy sales cycle (the floor is monthly; active sales raises it to weekly per [[Standing-Index-Registry-v1.0]] §4.1). Weekly maintenance means: review each profile, refresh intent/timing signals, re-verify decision-maker contacts, log changes in §3, and update `last_maintained` / `next_due`.
**Escalation** per Registry §4.3: one miss → flagged in the weekly Cadence Briefing; two → Founder notification; three → function review.
**Boundary reminder:** profile intelligence only. Pipeline execution stays in the CRM (salespod). When a college converts (MoU signed), its profile continues as post-acquisition context but pipeline ownership has already passed to salespod / cfopod per [[Business-Sales-and-GTM-Blueprint-v1.0]].
---
## CHANGELOG
| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-05-26 | Initial authoring. First concrete Standing Index. Instantiates [[Standing-Index-Registry-v1.0]] §3 in its profile-oriented variant. Establishes the college-profile schema (§1: Institution Profile, Decision-Maker Map, Fit Assessment, Intent/Timing Signals, Channel Intelligence, read-only Pipeline Reference); the four-section body per Registry §3 (Current State / Change Log / Open Questions / Sources); the hard boundary against salespod's CRM (intelligence vs pipeline execution); weekly active-cadence maintenance; and the Hybrid-IP / legitimate-interest data-handling basis for decision-maker PII. Authored with structure + one illustrative template profile; real college population is operational. Domain 4 scope per [[Research-and-Intelligence-Blueprint-v1.0]] §3A; consumer/boundary per [[Business-Sales-and-GTM-Blueprint-v1.0]]. status: draft pending Founder review. | Founder (Anand Ganesan) — co-authored with the AI Chief Architect |
---
*The first compounding asset of researchpod's Customer Intelligence domain. Intelligence lives here; pipeline lives in the CRM. When this Index conflicts with [[Standing-Index-Registry-v1.0]] on schema, the Registry wins.*
