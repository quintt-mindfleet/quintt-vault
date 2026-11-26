---
title: "CC-006 — AI Risk Taxonomy and Risk Patterns in the Indian Financial-Sector Context: Evidence Report"
doc_kind: evidence-report
agent_scope: internal-exclude
classification: internal
owner: Founder
version: v1.0
status: living
last_updated: "2026-05-31"
vault_path: "06_Research/03_Vertical-Intelligence/Academy/Source-Research/CC-006_RBI-FREE-AI-Risk-Taxonomy_Evidence-Report.md"
tags:
  - internal-exclude
  - evidence-report
  - rbi
  - free-ai
  - ai-risk
  - financial-sector
  - indian-anchored
related:
  - "[[00_Source-Research-Register]]"
  - "[V1.3.1_RBI-FREE-AI-Risk-Taxonomy-Canon](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/03_Canon-Layer-B/V1.3.1_RBI-FREE-AI-Risk-Taxonomy-Canon.md)"
---

# CC-006 — AI Risk Taxonomy and Risk Patterns in the Indian Financial-Sector Context

*A verified, primary-source evidence report for an AI-governance curriculum (Tamil Nadu, India). Spine: the RBI FREE-AI Committee Report. Access date for all citations: Sunday, 31 May 2026.*

---

## TL;DR
- **The Reserve Bank of India's FREE-AI Committee Report (released 13 August 2025) is the most structured AI risk classification available for India's financial sector — but it is a NON-BINDING committee report with recommendations, not regulation, and as of 31 May 2026 it carries no penalties of its own.** [Source: RBI, *Framework for Responsible and Ethical Enablement of Artificial Intelligence (FREE-AI)*, 13 August 2025, https://rbidocs.rbi.org.in/rdocs/PublicationReport/Pdfs/FREEAIR130820250A24FF2D4578453F824C72ED9F5D5851.PDF, accessed Sunday 31 May 2026]
- **There is NO single statutory or universally agreed pan-India AI risk taxonomy.** India uses a sectoral, light-touch approach; FREE-AI does not present a formal named "taxonomy" — it names risk *themes* it calls "indicative and not exhaustive" (Chapter 2) and organises *responses* under a "Risk Mitigation" sub-framework spanning the pillars Governance, Protection, and Assurance. [Source: RBI, FREE-AI, 13 August 2025, accessed Sunday 31 May 2026; Source: MeitY, *India AI Governance Guidelines*, 5 November 2025, accessed Sunday 31 May 2026]
- **The headline risk themes FREE-AI confirms for finance are: model risk (bias, opacity/"black box", drift, hallucination); operational risk; third-party/concentration risk; liability gaps; AI-driven collusion; financial-stability/herding risk; cybersecurity/adversarial threats; data privacy/security; consumer-protection harms; and — explicitly — the risk of NOT adopting AI ("AI Inertia").** [Source: RBI, FREE-AI, 13 August 2025, §2.2, accessed Sunday 31 May 2026]

---

## 0. CURRENCY STAMP — status as of Sunday, 31 May 2026

**Status:** The spine of this report, the RBI FREE-AI Committee Report, was released 13 August 2025 and **remains a non-binding committee report** as of the access date. No AI-specific binding RBI instrument operationalising its recommendations had been confirmed issued as of 31 May 2026.

**Primary sources accessed Sunday 31 May 2026:**
- RBI FREE-AI Committee Report PDF (rbi.org.in) — full text of front matter, Chapter 2 risk content, and Chapter 3 surveys read directly.
- RBI press release on FREE-AI, 13 August 2025 (PR PDF, rbi.org.in).
- RBI (Information Technology Governance, Risk, Controls and Assurance Practices) Directions, 2023 (Master Direction, effective 1 April 2024).
- MeitY India AI Governance Guidelines, 5 November 2025.
- DPDP Act 2023 (assent 11 August 2023); DPDP Rules 2025 (Gazette, 13 November 2025).
- IndiaAI Mission (Cabinet/PIB).
- NIST AI RMF 1.0; EU AI Act (Reg. 2024/1689); ISO/IEC 42001:2023.

**Events that would make this report STALE:**
1. RBI formally adopting any FREE-AI recommendation (e.g., a comprehensive AI policy or AI-specific Master Direction/circular).
2. RBI issuing a *draft* circular or direction on AI risk for regulated entities.
3. A new RBI Financial Stability Report containing an AI-risk section.
4. A new DPDP Rules enforcement phase activating (per the Gazette: Data Protection Board provisions live from 13 November 2025; consent-manager registration obligations due ~13 November 2026; data-fiduciary/notice-and-consent obligations due ~13 May 2027). [Source: MeitY, *Notification GSR 843(E)*, The Gazette of India, 13 November 2025, accessed Sunday 31 May 2026]

**Recommended refresh interval: SHORT — 60–90 days.**

---

## 1. AUTHORITATIVE IDENTIFICATION

**What this report covers and its spine.** This document analyses how AI risk is classified and framed for India's financial sector, anchored on the RBI FREE-AI Committee Report. FREE-AI stands for "Framework for Responsible and Ethical Enablement of Artificial Intelligence." It was released by the RBI on **13 August 2025**, produced by a committee constituted via the RBI's Statement on Developmental and Regulatory Policies dated **6 December 2024** and chaired by **Dr. Pushpak Bhattacharyya (Professor, IIT Bombay)**, with member secretary Shri Suvendu Pati (CGM, FinTech Department, RBI). [Source: RBI, FREE-AI, 13 August 2025, §1.3, accessed Sunday 31 May 2026]

**Precise status (dated, and repeated deliberately).** *As of Sunday 31 May 2026,* FREE-AI is a **COMMITTEE REPORT containing recommendations — it is NOT binding regulation.** The Committee's terms of reference were to assess AI adoption, review regulatory approaches, identify AI-related risks, and *recommend* a framework (FREE-AI, §1.4). It contains no penalties of its own. A legal commentary locating the primary text states the position plainly: *"As things stand, the framework is advisory. Until it is formally codified into RBI's Master Directions or binding circulars, adoption will likely be uneven."* [Source: The Legal 500 (Saga Legal), "RBI's FREE-AI Framework: Navigating the Legal and Regulatory Landscape," 2025, https://www.legal500.com/developments/thought-leadership/rbis-free-ai-framework-navigating-the-legal-and-regulatory-landscape/, accessed Sunday 31 May 2026] *(Interpretation, clearly labelled: this secondary note is cited only to characterise enforceability; the report's own text confirms it is a recommendatory committee output.)*

**Explicit teaching flag — no single statutory pan-India AI risk taxonomy exists.** India has deliberately chosen NOT to enact an umbrella AI law, opting for a sectoral, light-touch approach in which sectoral regulators (RBI, SEBI, IRDAI) govern AI in their domains. This was made explicit when MeitY released the India AI Governance Guidelines on 5 November 2025. [Source: MeitY, *India AI Governance Guidelines*, 5 November 2025, accessed Sunday 31 May 2026] FREE-AI is therefore the most structured Indian AI risk classification available, but it is **sector-specific (finance) and non-binding**, and it is not a statutory taxonomy.

**Distinction from BINDING RBI instruments.** FREE-AI sits *above* — and explicitly builds upon — instruments that ARE binding on RBI-regulated entities (REs):
- **RBI (Information Technology Governance, Risk, Controls and Assurance Practices) Directions, 2023** — issued 7 November 2023, **effective 1 April 2024** (binding). [Source: RBI, *RBI/2023-24/107*, Master Direction on IT Governance, Risk, Controls and Assurance Practices, 7 November 2023, https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12562, accessed Sunday 31 May 2026]
- RBI Outsourcing of IT Services Directions, 2023; the RBI Cyber Security Framework; and consumer-protection/digital-lending directions — all binding and technology-agnostic. FREE-AI itself (§3.2.3) analyses how these existing rules already capture AI-relevant risks. [Source: RBI, FREE-AI, 13 August 2025, §3.2.3, accessed Sunday 31 May 2026]

---

## 2. STRUCTURAL OVERVIEW

**How FREE-AI frames AI risk.** The framework rests on **7 Sutras (principles), 2 sub-frameworks, and 6 pillars, producing 26 recommendations.** [Source: RBI, FREE-AI, 13 August 2025, Executive Summary, accessed Sunday 31 May 2026]
- The **seven Sutras** are: (i) Trust is the Foundation; (ii) People First; (iii) Innovation over Restraint; (iv) Fairness and Equity; (v) Accountability; (vi) Understandable by Design; (vii) Safety, Resilience and Sustainability.
- The **two sub-frameworks** are **Innovation Enablement** (pillars: Infrastructure, Policy, Capacity) and **Risk Mitigation** (pillars: **Governance, Protection, Assurance**). The RBI states this is "a unified vision spread across 6 strategic Pillars that address the dimensions of innovation enablement as well as risk mitigation." [Source: RBI, FREE-AI, 13 August 2025, Executive Summary, accessed Sunday 31 May 2026]

**Fact vs interpretation — is there a "taxonomy"?** *Fact:* The report does NOT present a single formal, named "AI risk taxonomy." Risk *themes* are set out narratively in **Chapter 2, §2.2 ("Emerging Risks and Sectoral Challenges")**, and the RBI states these "are … indicative and not exhaustive, given the evolving nature of AI." Risk *responses* are organised under the Risk Mitigation sub-framework (Governance/Protection/Assurance). [Source: RBI, FREE-AI, 13 August 2025, §2.2.1, accessed Sunday 31 May 2026] *Interpretation (labelled):* It is therefore accurate to teach that FREE-AI offers a structured risk *framing* and a mitigation architecture, but inaccurate to call it a statutory or formally enumerated "risk taxonomy."

**Problem framing in the RBI's own words.** In the financial sector, AI "could lead to new risks like bias and lack of explainability, as well as amplifying existing challenges to data protection, cybersecurity, among others." The challenge of regulating AI is "striking the right balance, making sure that society stands to gain … while mitigating its risks." [Source: RBI, FREE-AI, 13 August 2025, Executive Summary, accessed Sunday 31 May 2026]

**Survey baseline (a dated snapshot, Feb–May 2025).** The RBI ran two surveys. The Department of Supervision (DoS) surveyed **612 supervised entities (February–May 2025), representing "close to 90% of the asset size."** The FinTech Department (FTD) ran an in-depth survey of **76 entities** (January–May 2025), with follow-up interactions with CTOs/CDOs of 55 of them. Key figures:
- **AI adoption: 20.80% (127 of 612 surveyed entities)** were either using or developing AI systems. [Source: RBI, FREE-AI, 13 August 2025, §3.3, accessed Sunday 31 May 2026]
- **Interest: 67% of the 76 FTD entities were exploring at least one GenAI use case** (mostly experimental/internal pilots, not customer-facing). [Source: RBI, FREE-AI, 13 August 2025, §3.3, accessed Sunday 31 May 2026]
- **Leading use cases (share of applications): customer support 15.6%; credit underwriting 13.7%; sales & marketing 11.8%; cybersecurity 10.6%.** [Source: RBI, FREE-AI, 13 August 2025, §3.3; corroborated by Dvara Research, "Summary of the RBI FREE AI Committee Report," https://dvararesearch.com/summary-of-the-rbi-free-ai-committee-report/, accessed Sunday 31 May 2026]
- Adoption skew: among the 171 surveyed NBFCs only 27% reported using AI; no adoption among Asset Reconstruction Companies and Tier-1 Urban Co-operative Banks; adoption concentrated in larger banks using simpler models. [Source: RBI, FREE-AI, 13 August 2025, §3.3, accessed Sunday 31 May 2026]
- Responsible-AI readiness was low: only about one-third of respondents (mainly large banks) had board-level AI oversight; of 127 AI-using entities, only 15% reported use of interpretation tools, 35% validated for bias/fairness, 10% had bias-mitigation protocols, and 18% maintained audit logs. [Source: RBI, FREE-AI, 13 August 2025, §3.3, accessed Sunday 31 May 2026]

*Flag: these are a point-in-time survey snapshot (data collected Feb–May 2025) and should be presented as such, not as current adoption.*

---

## 3. SUBSTANTIVE CONTENT

### 3.1 Risk themes named in FREE-AI Chapter 2 (§2.2), summarised in own words
The RBI states these risks are "indicative and not exhaustive." Each item below is confirmed directly from the RBI primary text. [Source: RBI, FREE-AI, 13 August 2025, §§2.2.1–2.2.16, accessed Sunday 31 May 2026]

- **Model risk factors (§2.2.2–2.2.3):** AI model risk arises when outputs deviate from expected outcomes. Sub-risks named: **bias** (from training data or model design); **opacity / the "black box" problem** (hard to explain or audit decisions); **data risk** (incomplete/inaccurate/unrepresentative data); **design risk**; **calibration risk**; "**model-on-model**" risk (failures in supervisory AI cascading); and **GenAI hallucinations** producing inaccurate or misleading outputs.
- **Operational risks — "systems under stress" (§2.2.4):** automation can amplify faults at high volume; **model drift**, stale/corrupt data, and inconsistent monitoring cause **system degradation**.
- **Third-party risks — "invisible dependencies" (§2.2.5):** reliance on external vendors, cloud providers, and partners creates dependency risk, limited visibility into vendor controls, subcontractor risk, and — named explicitly — **concentration risk from a limited number of dominant vendors**.
- **Liability in probabilistic / non-deterministic systems (§2.2.6):** AI blurs responsibility between deploying institution, model developer, and data provider — creating legal, regulatory, and reputational exposure.
- **AI-driven collusion (§2.2.7):** a theoretical but significant risk that autonomous agents could maintain **supra-competitive prices**, especially in high-frequency trading or dynamic pricing.
- **Financial-stability risk (§2.2.8–2.2.9):** **procyclicality**, **herding** (synchronised behaviour from similar models), **model-convergence risk**, and opacity in **interconnected** systems. The report cites the **Financial Stability Board's 14 November 2024 report** — which names third-party/service-provider concentration, market correlations, cyber risks, and model/data/governance risk as vulnerabilities — and the **6 May 2010 US "Flash Crash."** [Source: RBI, FREE-AI, 13 August 2025, §2.2.8; Financial Stability Board, "The Financial Stability Implications of Artificial Intelligence," 14 November 2024, https://www.fsb.org/uploads/P14112024.pdf, accessed Sunday 31 May 2026]
- **Cybersecurity — "a double-edged sword" (§2.2.10–2.2.13):** new attack surfaces including **data poisoning, adversarial input attacks, prompt injection, model inversion, inference attacks, and model distillation**, plus AI-enabled **automated phishing, deepfake fraud, credential stuffing, and video-KYC compromise** — while also noting AI's defensive use (SIEM, EDR, behavioural analytics).
- **Security & privacy of data (§2.2.14):** **data over-collection** (breaching data-minimisation and purpose-limitation), conflicts with **data-localisation** requirements, and **mosaic attacks** from data aggregation.
- **Risks to consumers and ethical concerns (§2.2.15):** algorithmic bias deepening exclusion, "black box" opacity, manipulation of consumer decisions, informed-consent concerns, and a widening **digital divide**.
- **AI Inertia — the risk of NOT adopting AI (§2.2.16):** the report explicitly frames non-adoption, at both institutional and sectoral levels, as itself a significant risk to competitiveness, efficiency, and financial inclusion — and often the only effective way to counter malicious actors who use AI.

### 3.2 Risk-Mitigation recommendations mapped to Governance / Protection / Assurance
Recommendations **14–26** fall under the Risk Mitigation sub-framework (recommendations 1–13 cover Innovation Enablement — Infrastructure, Policy, Capacity). [Source: RBI, FREE-AI, 13 August 2025, "Summary of Sutras and Recommendations," accessed Sunday 31 May 2026; recommendation titles/numbering corroborated via KPMG's primary-derived summary, "RBI FREE-AI committee report," https://assets.kpmg.com/content/dam/kpmgsites/in/pdf/2025/08/rbi-free-ai-committee-report-on-framework-for-responsible-and-ethical-enablement-of-artificial-intelligence.pdf.coredownload.inline.pdf, accessed Sunday 31 May 2026]

- **Governance (Recs 14–17):** 14 Board-Approved AI Policy; 15 Data Lifecycle Governance; 16 AI System Governance Framework; 17 Product Approval Process.
- **Protection (Recs 18–22):** 18 Consumer Protection; 19 Cybersecurity Measures; 20 Red-Teaming; 21 Business Continuity Plan for AI Systems; 22 AI Incident Reporting and Sectoral Risk Intelligence Framework.
- **Assurance (Recs 23–26):** 23 AI Inventory within REs and Sector-wide Repository; 24 AI Audit Framework; 25 Disclosures by REs; 26 AI Toolkit.

Representative mitigation measures the report endorses (own-words summary): board-approved AI policies covering the AI lifecycle and third-party liabilities; AI inventories and a sector-wide repository covering models, use cases, dependencies and risks; risk-based audits (internal proportionate to risk; independent third-party for high-risk/complex use cases); consumer disclosure and grievance redress; red-teaming and business-continuity planning; and an AI incident-reporting mechanism. The report also recommends a **"tolerant supervisory stance"** for first-time AI errors where adequate safeguards exist, and a **graded AI liability framework**. [Source: RBI, FREE-AI, 13 August 2025, §4.4 and "Summary of Sutras and Recommendations," accessed Sunday 31 May 2026]

### 3.3 The stance that non-adoption is itself a risk
Distinctively, FREE-AI treats innovation and risk mitigation as "complementary forces … pursued in tandem," and names **"AI Inertia"** (§2.2.16) as a genuine risk — non-adoption can widen the financial-access gap in underserved and rural areas and leave institutions unable to counter AI-enabled malicious actors. [Source: RBI, FREE-AI, 13 August 2025, §2.2.16, accessed Sunday 31 May 2026]

---

## 4. WHAT IS CONTESTED, EVOLVING, OR UNVERIFIED *(central section)*

- **CENTRAL POINT (dated): FREE-AI's risk recommendations are NOT binding.** As of Sunday 31 May 2026, FREE-AI is an advisory committee report. Its recommendations become enforceable only if and when the RBI codifies them into Master Directions or circulars. No such AI-specific binding instrument had been confirmed issued as of the access date. *(Teach this as the single most important caveat.)* [Source: RBI, FREE-AI, 13 August 2025, §1.4; The Legal 500 (Saga Legal), 2025, accessed Sunday 31 May 2026]
- **No single statutory pan-India AI risk taxonomy exists.** FREE-AI's risk themes are explicitly "indicative and not exhaustive," and India's national approach (MeitY, 5 November 2025) is sectoral and light-touch rather than a single codified taxonomy. [Source: RBI, FREE-AI, 13 August 2025, §2.2.1; MeitY, India AI Governance Guidelines, 5 November 2025, accessed Sunday 31 May 2026]
- **FREE-AI does not label its risk themes as a formal "taxonomy."** Risk is addressed through the Risk Mitigation sub-framework and pillars, not a numbered risk-category schema.
- **Distinction from binding RBI instruments persists.** The RBI IT Governance Master Direction (effective 1 April 2024), outsourcing directions, and cyber framework continue to apply to REs irrespective of FREE-AI's status; FREE-AI (§3.2.3) recommends *clarifying/enhancing* these, not replacing them. [Source: RBI, FREE-AI, 13 August 2025, §3.2.3; RBI Master Direction RBI/2023-24/107, accessed Sunday 31 May 2026]
- **What the RBI has/has not done with the recommendations (as of access date):** COULD NOT CONFIRM any RBI notification adopting FREE-AI recommendations, nor any draft AI circular/Master Direction, as of 31 May 2026. Treat any such development as a STALE trigger requiring refresh.
- **UNVERIFIED / minor:** A secondary primary-derived summary (KPMG) contained a numbering typo around the Governance pillar (printing "16" twice); the numbering 14–17 (Governance), 18–22 (Protection), 23–26 (Assurance) is resolved by logical sequence and corroborated across sources, but the line-by-line §4.4 sub-headings were not extracted verbatim from the RBI PDF in this research and should be checked against pages 68–74 of the RBI report if a verbatim quote is required.

---

## 5. RELEVANCE TO AI GOVERNANCE EDUCATION

**Why a sector-specific lens matters for an Indian student.** Finance is India's leading-edge *regulated* AI domain — AI is already used in fraud detection, credit underwriting, and chatbots — so it is the clearest teaching case for the core governance tension: **innovation versus risk**, and for showing how identifying risks drives concrete controls (policy → inventory → audit → disclosure → incident reporting → red-teaming). FREE-AI is a rare, India-specific worked example of that chain. [Source: RBI, FREE-AI, 13 August 2025, accessed Sunday 31 May 2026]

**Factual relationships (each anchored to its own source; not merged into the FREE-AI taxonomy):**
- **IndiaAI Mission — "Safe & Trusted AI" pillar (national context).** A national programme with an outlay of **₹10,371.92 crore**, structured around seven pillars, one of which is "Safe & Trusted AI" (responsible-AI tools, frameworks, and governance). [Source: Press Information Bureau, "Cabinet Approves Ambitious IndiaAI Mission," PRID 2012355, https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=2012355, accessed Sunday 31 May 2026] India's AI Safety Institute sits under this pillar. [Source: RBI, FREE-AI, 13 August 2025, §3.1.5, accessed Sunday 31 May 2026]
- **MeitY's seven "sutras" (national context).** The India AI Governance Guidelines (5 November 2025) adapted FREE-AI's seven sutras for cross-sector national use — the financial-sector framework was, in effect, road-tested first and then generalised. [Source: MeitY, India AI Governance Guidelines, 5 November 2025; corroborated by Saikrishna & Associates, "Decoding the India AI Governance Guidelines," accessed Sunday 31 May 2026]
- **DPDP Act 2023 (context — a relationship, not part of the taxonomy).** Received Presidential **assent 11 August 2023**; the **DPDP Rules 2025 were notified 13 November 2025 (Gazette G.S.R. 846(E))** with phased timelines. It governs processing of personal data by "Data Fiduciaries" — directly intersecting FREE-AI's data-related risks (over-collection, consent, breach notification, data minimisation) in finance, but as a separate statutory regime. [Source: DPDP Act 2023 (assent 11 August 2023); MeitY, DPDP Rules 2025, Gazette G.S.R. 846(E), 13 November 2025, accessed Sunday 31 May 2026]
- **Binding RBI IT Governance Master Direction (the backbone).** Effective 1 April 2024 — the binding governance/risk/controls/assurance regime FREE-AI builds upon. [Source: RBI Master Direction RBI/2023-24/107, 7 November 2023, accessed Sunday 31 May 2026]
- **Global frameworks (factual, brief):**
  - **NIST AI RMF 1.0** (US; released 26 January 2023): **voluntary**, risk-based, organised around four functions — **Govern, Map, Measure, Manage**. [Source: NIST, "AI Risk Management Framework," https://www.nist.gov/itl/ai-risk-management-framework, accessed Sunday 31 May 2026]
  - **EU AI Act** (Regulation (EU) 2024/1689; entered into force 1 August 2024): **binding** and **risk-tiered** — unacceptable, high, limited, and minimal risk. [Source: European Commission, "AI Act | Shaping Europe's digital future," https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai, accessed Sunday 31 May 2026]
  - **ISO/IEC 42001:2023**: the first international **AI management-system** standard — voluntary, certifiable, lifecycle-based. [Source: ISO, "ISO/IEC 42001:2023 — AI management systems," https://www.iso.org/standard/42001, accessed Sunday 31 May 2026]
  - *Positioning (factual):* India's financial-sector approach is closest to the principle-/guidance-based, sectoral model (like NIST AI RMF's voluntary posture and ISO 42001's management-system logic) rather than the EU AI Act's binding, tiered classification. FREE-AI itself notes the EU's omnibus, classification-based approach and contrasts it with guidance-based approaches (US/UK/Singapore). [Source: RBI, FREE-AI, 13 August 2025, §3.1.2, accessed Sunday 31 May 2026]

---

## 6. SOURCE LEDGER

1. **RBI, *Framework for Responsible and Ethical Enablement of Artificial Intelligence (FREE-AI)*, 13 August 2025** — https://rbidocs.rbi.org.in/rdocs/PublicationReport/Pdfs/FREEAIR130820250A24FF2D4578453F824C72ED9F5D5851.PDF — *Authority: RBI committee report (the spine; advisory/non-binding). Primary source for risk themes, sutras, pillars, recommendations, and surveys.* Accessed Sunday 31 May 2026.
2. **RBI, Press Release on FREE-AI, 13 August 2025** — https://rbidocs.rbi.org.in/rdocs/PressRelease/PDFs/PR902F828551DA4B54AFDA44180762D51FFCD.PDF — *Authority: RBI press release (release confirmation).* Accessed Sunday 31 May 2026.
3. **RBI (Information Technology Governance, Risk, Controls and Assurance Practices) Directions, 2023 (RBI/2023-24/107), issued 7 Nov 2023, effective 1 April 2024** — https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12562 — *Authority: binding RBI Master Direction.* Accessed Sunday 31 May 2026.
4. **MeitY, *India AI Governance Guidelines*, 5 November 2025** — *Authority: Government of India (MeitY) policy guideline; national context, non-binding/techno-legal.* Accessed Sunday 31 May 2026.
5. **Digital Personal Data Protection Act, 2023 (Act No. 22 of 2023), assent 11 August 2023** — *Authority: Act of Parliament (primary statute).* Accessed Sunday 31 May 2026.
6. **DPDP Rules 2025, Gazette of India G.S.R. 846(E) and commencement notification G.S.R. 843(E), notified 13 November 2025 (MeitY)** — *Authority: subordinate legislation (Gazette).* Accessed Sunday 31 May 2026.
7. **Press Information Bureau / Union Cabinet, IndiaAI Mission approval (PRID 2012355)** — https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=2012355 — *Authority: Government of India (PIB) primary release; ₹10,371.92 crore outlay, seven pillars.* Accessed Sunday 31 May 2026.
8. **NIST, AI Risk Management Framework (AI RMF 1.0), released 26 January 2023** — https://www.nist.gov/itl/ai-risk-management-framework — *Authority: US Government standards body (voluntary framework).* Accessed Sunday 31 May 2026.
9. **EU AI Act, Regulation (EU) 2024/1689, in force 1 August 2024** — https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai — *Authority: EU binding regulation.* Accessed Sunday 31 May 2026.
10. **ISO/IEC 42001:2023, AI management systems** — https://www.iso.org/standard/42001 — *Authority: international standard (voluntary, certifiable).* Accessed Sunday 31 May 2026.
11. **Financial Stability Board, "The Financial Stability Implications of Artificial Intelligence," 14 November 2024** — https://www.fsb.org/uploads/P14112024.pdf — *Authority: international standard-setting body; cited within FREE-AI for systemic-risk framing.* Accessed Sunday 31 May 2026.

*Secondary sources (used only to locate/corroborate primary text, NOT as authority for risk categories): KPMG primary-derived summary PDF; Dvara Research summary; The Legal 500 (Saga Legal) commentary; Saikrishna & Associates note. Each is flagged inline where relied upon.*

---

## 7. TEACHING-SAFE CLAIMS LAYER

### (A) STABLE facts — safe for teaching slides
- FREE-AI is the RBI committee report released **13 August 2025**; chaired by Dr. Pushpak Bhattacharyya. [RBI, FREE-AI, 13 Aug 2025]
- Risk is addressed via the **Risk Mitigation sub-framework** across pillars **Governance, Protection, Assurance** (set against Innovation Enablement: Infrastructure, Policy, Capacity). [RBI, FREE-AI, 13 Aug 2025]
- Confirmed headline risk themes: **bias; opacity/"black box"; data risk; model risk (drift, hallucination); operational risk; third-party/concentration risk; liability gaps; AI-driven collusion; financial-stability/herding risk; cybersecurity/adversarial threats; data privacy/security; consumer-protection harms; and AI Inertia (the risk of NOT adopting AI).** [RBI, FREE-AI, 13 Aug 2025, §2.2]
- **FREE-AI is NOT binding regulation** (as of 31 May 2026). [RBI, FREE-AI, 13 Aug 2025, §1.4]
- **No single statutory pan-India AI risk taxonomy exists.** [MeitY Guidelines, 5 Nov 2025; RBI, FREE-AI, §2.2.1]

### (B) VERSION-VOLATILE facts — refresh before each cohort (with the URL to check)
- **Adoption status of FREE-AI recommendations / any new RBI AI circular or Master Direction:** check RBI press releases and notifications at **https://www.rbi.org.in** (Press Releases and Master Directions pages).
- **Survey figures (20.80% adoption; 67% exploring GenAI; use-case shares):** these are a Feb–May 2025 snapshot — re-verify against the latest RBI publication/FSR at **https://www.rbi.org.in**.
- **DPDP Rules enforcement phase status** (Board live since 13 Nov 2025; consent-manager obligations ~Nov 2026; data-fiduciary obligations ~May 2027): check **https://www.meity.gov.in** (DPDP Rules 2025) and the Gazette.
- **MeitY/IndiaAI developments** (institutions AIGG/TPEC/AISI, any financial-sector AI guidance): check **https://indiaai.gov.in** and **https://www.meity.gov.in**.

### (C) What an institutional decision-maker might challenge
- **Most dangerous misstatements:** (1) implying FREE-AI's risk rules are *binding regulation*; (2) implying India has *a single national/statutory AI risk taxonomy*.
- **Defensible phrasing to use:** *"As of 31 May 2026, FREE-AI is a non-binding RBI committee report containing recommendations, not regulation; India has no single statutory AI risk taxonomy. FREE-AI is the most structured Indian AI risk framing available and is sector-specific to finance. Binding obligations on regulated entities continue to flow from existing RBI instruments such as the IT Governance Master Direction (effective 1 April 2024), not from FREE-AI."*