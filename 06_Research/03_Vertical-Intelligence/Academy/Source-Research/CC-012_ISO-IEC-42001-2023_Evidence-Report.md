---
title: "Source Report — ISO/IEC 42001:2023 AIMS"
doc_kind: "research-source"
agent_scope: "internal-exclude"
source_for_chapter: "CC-012 / 2.x ISO-IEC-42001"
classification: "internal"
currency_stamp: "2026-05-31"
stale_if:
  - "New edition, amendment, or corrigendum to ISO/IEC 42001 published"
  - "ISO/IEC 42001 cited as harmonized EN standard in EU Official Journal"
  - "New 4200x-series standard published or 42005/42006 status change"
  - "Certified-organization count materially changes"
refresh_interval: "6 months, or on any SC 42 / CEN-CENELEC JTC 21 announcement"
owner: "Founder"
version: "v1.0"
last_updated: "2026-05-31"
tags:
  - research-source
  - internal-exclude
  - iso-42001
  - standards
related:
  - "[[CC-002_NIST-AI-RMF-1.0_Evidence-Report]]"
---

# Verified Primary-Source Evidence Report: ISO/IEC 42001:2023 (Artificial Intelligence Management System / AIMS)

## 0. CURRENCY STAMP
Status as of Sunday, 31 May 2026. ISO/IEC 42001:2023 remains the current, first, and only edition; no new edition, amendment, or corrigendum was found in any primary source as of this date. The standard was published 2023-12.

Primary sources accessed 31 May 2026:
- Official ISO/IEC 42001:2023 sample PDF (foreword, introduction, full table of contents, Scope, Normative references, Clause 3 definitions, Clause 4) via iTeh Standards reseller sample, https://cdn.standards.iteh.ai/samples/81230/4c1911ebc9a641fcb6ee21aa09c28ad3/ISO-IEC-42001-2023.pdf
- ISO catalogue/landing page, https://www.iso.org/standard/42001 and ISO "ISO 42001 explained", https://www.iso.org/home/insights-news/resources/iso-42001-explained-what-it-is.html
- ISO/IEC JTC 1/SC 42 committee page, https://www.iso.org/committee/6794475.html
- NIST AI RMF → ISO/IEC 42001 official crosswalk PDF, https://airc.nist.gov/docs/NIST_AI_RMF_to_ISO_IEC_42001_Crosswalk.pdf
- ISO pages for 42005, 42006, 38507, 23894, 22989

Events that would make this report STALE: (a) publication of a second edition or an amendment/corrigendum to 42001; (b) adoption of 42001 as a harmonized EN standard cited in the EU Official Journal (presumption of conformity under the AI Act); (c) new related standards in the 4200x series, or formal publication of the EU AI Act harmonized standards (prEN 18286 / prEN 18228); (d) any cited count of certified organizations changing. Recommended refresh interval: every 6 months, or immediately upon any SC 42 or CEN-CENELEC JTC 21 publication announcement.

## 1. AUTHORITATIVE IDENTIFICATION
**Exact official title (FACT, primary):** "ISO/IEC 42001:2023 — Information technology — Artificial intelligence — Management system" (French: "Technologies de l'information — Intelligence artificielle — Système de management"). The title block of the standard reads "INTERNATIONAL STANDARD ISO/IEC 42001 First edition 2023-12" [Source: ISO/IEC, ISO/IEC 42001:2023 sample PDF, First edition 2023-12, https://cdn.standards.iteh.ai/samples/81230/4c1911ebc9a641fcb6ee21aa09c28ad3/ISO-IEC-42001-2023.pdf, accessed 31 May 2026].

**First edition / publication date (FACT):** First edition, dated 2023-12. Secondary commentary commonly cites "December 2023."

**Issuing body (FACT, primary):** Jointly ISO (International Organization for Standardization) and IEC (International Electrotechnical Commission). The foreword states the document "was prepared by Joint Technical Committee ISO/IEC JTC 1, Information technology, Subcommittee SC 42, Artificial intelligence" [Source: ISO/IEC, ISO/IEC 42001:2023 sample PDF, Foreword, 2023-12, same URL, accessed 31 May 2026].

**SC 42 remit (FACT, primary):** ISO/IEC JTC 1/SC 42's scope is "Standardization in the area of Artificial Intelligence; Serve as the focus and proponent for JTC 1's standardization program on Artificial Intelligence; Provide guidance to JTC 1, IEC, and ISO committees developing Artificial Intelligence applications" [Source: ISO, ISO/IEC JTC 1/SC 42 committee page, accessed 31 May 2026, https://www.iso.org/committee/6794475.html].

**Legal/regulatory status (FACT + INTERPRETATION):** It is a voluntary international management-system standard, not law. ISO states "ISO does not certify organizations" and that certification is carried out by independent certification bodies which may be accredited by national accreditation bodies [Source: ISO, "ISO 42001 explained", accessed 31 May 2026, https://www.iso.org/home/insights-news/resources/iso-42001-explained-what-it-is.html]. It is certifiable: it is written in requirements ("shall") form as a management-system standard, and a dedicated certification-body standard (ISO/IEC 42006:2025) now exists.

**Jurisdiction and scope (FACT, primary):** "This document is applicable to any organization, regardless of size, type and nature, that provides or uses products or services that utilize AI systems." It is "intended for use by an organization providing or using products or services that utilize AI systems" [Source: ISO/IEC, ISO/IEC 42001:2023 sample PDF, Clause 1 Scope, 2023-12, same URL, accessed 31 May 2026]. It is therefore size-neutral and sector-neutral; it has no jurisdictional force of its own.

**Supersession history (FACT):** It is a first edition and replaced no prior standard. As of 31 May 2026 it has not been superseded or amended; no corrigendum was found in primary sources.

## 2. STRUCTURAL OVERVIEW
**Top-level clause structure (FACT, primary — verbatim clause titles from the standard's table of contents):**
- 1 Scope
- 2 Normative references
- 3 Terms and definitions
- 4 Context of the organization
- 5 Leadership
- 6 Planning
- 7 Support
- 8 Operation
- 9 Performance evaluation
- 10 Improvement
- Annex A (normative) Reference control objectives and controls
- Annex B (normative) Implementation guidance for AI controls
- Annex C (informative) Potential AI-related organizational objectives and risk sources
- Annex D (informative) Use of the AI management system across domains or sectors
- Bibliography
[Source: ISO/IEC, ISO/IEC 42001:2023 sample PDF, Contents pp. v–vi, 2023-12, same URL, accessed 31 May 2026].

**Harmonized Structure (FACT, primary):** The standard states it "applies the harmonized structure (identical clause numbers, clause titles, text and common terms and core definitions) developed to enhance alignment among management system standards (MSS)," which "facilitates implementation and consistency with other management system standards, e.g. related to quality, safety, security and privacy" [Source: ISO/IEC, ISO/IEC 42001:2023 sample PDF, "Compatibility with other management system standards", 2023-12, same URL, accessed 31 May 2026]. This is what was formerly called Annex SL / the High-Level Structure (HLS). (INTERPRETATION: Clauses 4–10 are the auditable management-system requirements common to all modern ISO MSS.)

**PDCA alignment (FACT, secondary/ISO landing):** ISO describes implementation as "using the Plan‐Do‐Check‐Act methodology" [Source: ISO, ISO/IEC 42001 catalogue page, accessed 31 May 2026, https://www.iso.org/standard/42001]. (INTERPRETATION: Clauses 4–7 ≈ Plan; Clause 8 ≈ Do; Clause 9 ≈ Check; Clause 10 ≈ Act — the standard text itself does not label clauses with PDCA letters in the sample, so this mapping is interpretive.)

**Problem it exists to solve (FACT, primary — paraphrased):** The introduction states AI is expected to be a main economic driver but that certain applications "can give rise to societal challenges." It cites three AI-specific considerations warranting management beyond classical IT: non-transparent/non-explainable automatic decision-making; reliance on data analysis and machine learning rather than human-coded logic; and continuously-learning systems that change behaviour during use [Source: ISO/IEC, ISO/IEC 42001:2023 sample PDF, Introduction, 2023-12, same URL, accessed 31 May 2026].

## 3. SUBSTANTIVE CONTENT
All clause/annex descriptions below are paraphrased; no copyrighted text is reproduced. Sub-clause numbers are taken verbatim from the standard's table of contents [Source: ISO/IEC, ISO/IEC 42001:2023 sample PDF, Contents, 2023-12, same URL, accessed 31 May 2026].

**Clause 4 — Context of the organization** (4.1 understanding the organization and its context; 4.2 needs/expectations of interested parties; 4.3 determining the scope of the AIMS; 4.4 AI management system). Requires the organization to determine internal/external issues, to consider whether climate change is a relevant issue, to consider the intended purpose of its AI systems and determine its role(s) (e.g., AI provider, producer, customer, partner, subject, or relevant authority — roles drawn from ISO/IEC 22989), to determine interested parties and their requirements, to set the AIMS scope as documented information, and to establish/maintain the AIMS. (FACT, primary — these requirements appear in the Clause 4 text of the sample PDF.)

**Clause 5 — Leadership** (5.1 leadership and commitment; 5.2 AI policy; 5.3 roles, responsibilities and authorities). Requires top-management commitment, establishment of an AI policy, and assignment of roles/responsibilities/authorities. (FACT for clause/sub-clause titles, primary; detail paraphrased from the harmonized-structure pattern and corroborated by NIST crosswalk mappings to 5.1/5.2/5.3.)

**Clause 6 — Planning** (6.1 actions to address risks and opportunities, comprising 6.1.1 General, 6.1.2 AI risk assessment, 6.1.3 AI risk treatment, 6.1.4 AI system impact assessment; 6.2 AI objectives and planning to achieve them; 6.3 planning of changes). This is the risk core: organizations perform an AI risk assessment, an AI risk treatment process (selecting controls and producing a Statement of Applicability), and an AI system impact assessment, and set AI objectives. (FACT, primary — sub-clause titles verbatim from Contents.)

**Clause 7 — Support** (7.1 resources; 7.2 competence; 7.3 awareness; 7.4 communication; 7.5 documented information, with 7.5.1 General, 7.5.2 creating and updating documented information, 7.5.3 control of documented information). Covers resources, competence, awareness, communication and documented-information control. (FACT, primary — titles verbatim.)

**Clause 8 — Operation** (8.1 operational planning and control; 8.2 AI risk assessment; 8.3 AI risk treatment; 8.4 AI system impact assessment). Operationalizes the Clause 6 planning: the organization executes the AI risk assessment, risk treatment and impact assessment as ongoing operational processes. (FACT, primary — titles verbatim.)

**Clause 9 — Performance evaluation** (9.1 monitoring, measurement, analysis and evaluation; 9.2 internal audit, with 9.2.1 General and 9.2.2 internal audit programme; 9.3 management review, with 9.3.1 General, 9.3.2 management review inputs, 9.3.3 management review results). (FACT, primary — titles verbatim.)

**Clause 10 — Improvement** (10.1 continual improvement; 10.2 nonconformity and corrective action). (FACT, primary — titles verbatim. NOTE: the sub-clause ordering — continual improvement listed first — is as printed in the standard's Contents.)

**Annex A (normative) — "Reference control objectives and controls."** (FACT, primary — title and "normative" status verbatim from Contents.) It provides a reference set of controls that organizations consider during Clause 6.1.3 risk treatment and document in the Statement of Applicability. The control groups are numbered A.2 through A.10. Based on the NIST official crosswalk (which quotes the matching B-clause control titles verbatim) plus consistent secondary sources, the nine control objective groups are: A.2 Policies related to AI; A.3 Internal organization; A.4 Resources for AI systems; A.5 Assessing impacts of AI systems; A.6 AI system life cycle; A.7 Data for AI systems; A.8 Information for interested parties of AI systems; A.9 Use of AI systems; A.10 Third-party and customer relationships. (FACT for the existence/numbering and for the individual control sub-titles confirmed in the NIST crosswalk; the group HEADER wording is corroborated across many sources but the exact header text sits behind ISO's paywall, so treat the precise wording as HIGH-CONFIDENCE rather than directly quoted from the standard.)

Individual controls confirmed verbatim in the NIST primary crosswalk (which quotes the parallel Annex B titles, B.2.x–B.10.x) include, e.g.: AI policy; Alignment with other organizational policies; Review of the AI policy; AI roles and responsibilities; Reporting of concerns; Resource documentation; Data / Tooling / System and computing / Human resources; AI system impact assessment process; Documentation of AI system impact assessments; Assessing AI system impact on individuals and groups of individuals; Assessing societal impacts of AI systems; Objectives and Processes for responsible development of AI systems; AI system verification and validation; AI system deployment; AI system operation and monitoring; AI system technical documentation; recording of event logs; Data for development and enhancement; Acquisition of data; Quality of data for AI systems; Data provenance; Data preparation; System documentation and information for users; External reporting; Communication of incidents; Information for interested parties; Processes and Objectives for responsible use of AI systems; Intended use of the AI system; Allocating responsibilities; Suppliers; Customers [Source: NIST, NIST AI RMF to ISO/IEC 42001 Crosswalk PDF, accessed 31 May 2026, https://airc.nist.gov/docs/NIST_AI_RMF_to_ISO_IEC_42001_Crosswalk.pdf].

The total is 38 controls across the 9 objective groups (A.2–A.10). This count was not directly visible in the free ISO sample (the Annex A table is paywalled), but it is corroborated by Schellman — the first ANAB-accredited ISO 42001 certification body — which states certification "requirements include compliance with 38 distinct controls organized into 9 control objectives" [Source: Schellman, "Lessons Learned from Auditing & Implementing ISO 42001", updated 10 Mar 2026 — SECONDARY but authoritative accredited certifier]. Multiple independent practitioner sources (Vanta, ISMS.online, reconn.io, Sprinto) converge on the same 38/9 figure; the small number of secondary sources citing 39 or 42 appear to be miscounts.

**Annex B (normative) — "Implementation guidance for AI controls."** (FACT, primary — title and normative status verbatim from Contents.) Provides implementation guidance for the Annex A controls.

**Annex C (informative) — "Potential AI-related organizational objectives and risk sources."** (FACT, primary — title and informative status verbatim.) A reference for risk assessment.

**Annex D (informative) — "Use of the AI management system across domains or sectors."** (FACT, primary — title and informative status verbatim.)

**Key defined terms (FACT, primary — paraphrased; Clause 3 of 42001 normatively references ISO/IEC 22989:2022 and adds its own definitions):**
- The single normative reference is ISO/IEC 22989:2022 (AI concepts and terminology) [Source: ISO/IEC, ISO/IEC 42001:2023 sample PDF, Clause 2, same URL, accessed 31 May 2026]. Clause 3 states the terms in ISO/IEC 22989 apply plus those listed.
- "AI system impact assessment" (3.24) is defined in 42001 itself as a formal, documented process by which impacts on individuals, groups of individuals, and societies are identified, evaluated and addressed by an organization developing, providing or using AI products/services (paraphrased) [Source: ISO/IEC, ISO/IEC 42001:2023 sample PDF, 3.24, same URL, accessed 31 May 2026].
- "Statement of applicability" (3.26) is defined as documentation of all necessary controls and justification for inclusion or exclusion of controls (paraphrased) [same source, 3.26].
- "management system" (3.4), "policy" (3.5), "objective" (3.6), "risk" (3.7, "effect of uncertainty"), "control" (3.21, "<risk> measure that maintains and/or modifies risk"), "data quality" (3.25) and others are defined in Clause 3 [same source].
- The term "AI system" itself is defined in the normatively referenced ISO/IEC 22989:2022 (3.1.4) as an engineered system that generates outputs such as content, forecasts, recommendations or decisions for a given set of human-defined objectives (paraphrased) [Source: secondary citations of ISO/IEC 22989:2022, 3.1.4 — UNVERIFIED against an ISO primary copy in this research; verify the verbatim wording before teaching].

**Core AIMS obligations (FACT/INTERPRETATION summary):** AI policy (5.2); roles/responsibilities (5.3); AI risk assessment and treatment (6.1.2/6.1.3, 8.2/8.3); AI system impact assessment (6.1.4/8.4); objectives (6.2); resources/competence/awareness/communication (7.1–7.4); documented information including the Statement of Applicability (7.5, 3.26); operational control and lifecycle/data/third-party management via Annex A controls (Clause 8 + Annex A); monitoring and internal audit (9.1/9.2); management review (9.3); continual improvement and corrective action (10).

## 4. WHAT IS CONTESTED, EVOLVING, OR UNVERIFIED
**UNVERIFIED / lower-confidence items:**
- Exact verbatim Annex A control-group HEADER titles (A.2–A.10): corroborated by the NIST crosswalk's parallel control titles and many secondary sources, but not lifted directly from the paywalled standard text. Treat as high-confidence, not directly quotable.
- The "38 controls" total: not visible in the free primary sample; corroborated by an ANAB-accredited certifier (Schellman) and multiple practitioners. Verify against a primary ISO copy before stating a precise number in assessable material.
- Verbatim ISO/IEC 22989 definition of "AI system": paraphrase confirmed via secondary sources; verify against an ISO primary copy before quoting.

**Related/forthcoming standards (FACT):**
- ISO/IEC 22989:2022 — AI concepts and terminology; first published 2022; the sole normative reference of 42001 [Source: ISO/IEC 42001:2023 sample PDF, Clause 2].
- ISO/IEC 23894:2023 — "Information technology — Artificial intelligence — Guidance on risk management"; guidance (non-certifiable), builds on ISO 31000 [Source: ISO, ISO/IEC 23894 page, accessed 31 May 2026, https://www.iso.org/standard/77304.html].
- ISO/IEC 38507:2022 — "Governance of IT — Governance implications of the use of artificial intelligence by organizations"; first edition 2022-04; guidance for governing bodies [Source: ISO, ISO/IEC 38507 page, accessed 31 May 2026, https://www.iso.org/standard/56641.html].
- ISO/IEC 42005:2025 — "AI system impact assessment"; published 2025 (guidance) [Source: ISO, ISO/IEC 42005 page, accessed 31 May 2026, https://www.iso.org/standard/42005].
- ISO/IEC 42006:2025 — "Requirements for bodies providing audit and certification of artificial intelligence management systems"; published 2025-07-07 (status 60.60); supplements ISO/IEC 17021-1 [Source: ISO, ISO/IEC 42006 page, accessed 31 May 2026, https://www.iso.org/standard/42006].

**Certification-market maturity (FACT/INTERPRETATION):** Certification against 42001 is offered by accredited certification bodies, but the formal accreditation infrastructure is recent: ISO/IEC 42006:2025 only published 2025-07-07, so accreditation criteria are newly settled and still maturing. The certified population is small: BCG announced on 27 January 2026 that it was "Among [the] First 100 Organizations Globally Certified for ISO/IEC 42001," indicating on the order of ~100 or fewer certified organizations worldwide in early 2026 [Source: BCG press release, "BCG Among First 100 Organizations Globally Certified for ISO/IEC 42001," 27 Jan 2026 — SECONDARY/corporate]. No official ISO register of certified organizations exists for 42001; treat any precise count with caution.

**Criticism (FACT, peer-reviewed secondary):** A European Commission Joint Research Centre (JRC) evaluation, reported in peer-reviewed analysis, concluded ISO/IEC 42001 provides only "limited coverage of logging and recordkeeping, treating both as optional risk controls," whereas the EU AI Act mandates considerably more [Source: Taylor & Francis Online, "Standards and the EU AI act", 2025, accessed 31 May 2026, https://www.tandfonline.com/doi/full/10.1080/13600834.2025.2570966].

## 5. RELEVANCE TO AI GOVERNANCE EDUCATION
ISO/IEC 42001 is the first certifiable international management-system standard for AI, making it the organizational backbone students should understand. Factual relationships:
- **ISO/IEC 27001 (information security):** Both use the same Harmonized Structure (Clauses 4–10) and both employ an Annex A reference-control set with a Statement of Applicability, enabling integrated management systems. Scope differs: 27001 covers information security; 42001 covers AI management broadly — trustworthiness, transparency, safety, fairness, data quality, and impacts on individuals and society (FACT/INTERPRETATION; 42001's introduction lists trustworthiness concerns including "security, safety, fairness, transparency, data quality") [Source: ISO/IEC 42001:2023 sample PDF, Introduction].
- **ISO/IEC 23894 and 22989:** 22989 is 42001's normative terminology reference; 23894 provides AI risk-management guidance that organizations can use to implement 42001's Clause 6/8 risk processes (42001 deliberately avoids prescribing a specific risk method) (FACT).
- **NIST AI RMF:** NIST publishes an official crosswalk mapping AI RMF (Govern/Map/Measure/Manage) to 42001 clauses and controls; AI RMF is voluntary and non-certifiable, whereas 42001 is certifiable [Source: NIST crosswalk PDF, same URL].
- **EU AI Act:** The AI Act is binding law; 42001 is voluntary. The EU AI Act's harmonized standards are being developed by CEN-CENELEC Joint Technical Committee 21 (JTC 21), established 1 June 2021, which "unites over 300 experts from more than 20 countries"; the European Commission issued its standardisation request to CEN-CENELEC in May 2023 covering ten areas (including risk management, record-keeping, human oversight) [Source: CEN-CENELEC, Artificial Intelligence page, accessed 31 May 2026, https://www.cencenelec.eu/areas-of-work/cen-cenelec-topics/artificial-intelligence/; European Commission, "Standardisation of the AI Act", accessed 31 May 2026, https://digital-strategy.ec.europa.eu/en/policies/ai-act-standardisation]. ISO/IEC 42001 is positioned as a governance anchor rather than itself a planned harmonized standard: the first dedicated AI Act risk-management harmonized standard is prEN 18228, with prEN 18286 the first deliverable to reach public enquiry, and an expected CEN-CENELEC vote on adopting an EN version of 42001 in 2024 did not occur [Source: Taylor & Francis Online, 2025, same URL; Cloud Security Alliance research note, 28 Apr 2026, https://labs.cloudsecurityalliance.org/research/csa-research-note-eu-ai-act-pren-18286-iso-42001-20260428-cs/ — SECONDARY]. As of 31 May 2026, ISO/IEC 42001 is not cited in the EU Official Journal and therefore does not by itself confer presumption of conformity under the AI Act.

## 6. SOURCE LEDGER
1. ISO/IEC 42001:2023 official sample PDF (iTeh Standards reseller sample) — https://cdn.standards.iteh.ai/samples/81230/4c1911ebc9a641fcb6ee21aa09c28ad3/ISO-IEC-42001-2023.pdf — accessed 31 May 2026. Authority: PRIMARY (verbatim foreword, introduction, full table of contents, Scope, Normative references, Clause 3 definitions, Clause 4) reproduced from the published ISO/IEC standard.
2. ISO catalogue page, ISO/IEC 42001:2023 — https://www.iso.org/standard/42001 — accessed 31 May 2026. Authority: PRIMARY (issuing body's catalogue; PDCA statement, scope summary).
3. ISO "ISO 42001 explained" — https://www.iso.org/home/insights-news/resources/iso-42001-explained-what-it-is.html — accessed 31 May 2026. Authority: PRIMARY (ISO's own explainer; "ISO does not certify organizations").
4. ISO/IEC JTC 1/SC 42 committee page — https://www.iso.org/committee/6794475.html — accessed 31 May 2026. Authority: PRIMARY (committee scope/remit).
5. NIST AI RMF → ISO/IEC 42001 official crosswalk PDF — https://airc.nist.gov/docs/NIST_AI_RMF_to_ISO_IEC_42001_Crosswalk.pdf — accessed 31 May 2026. Authority: PRIMARY (US government; verbatim 42001 clause and control titles).
6. ISO/IEC 23894:2023 page — https://www.iso.org/standard/77304.html — accessed 31 May 2026. Authority: PRIMARY.
7. ISO/IEC 38507:2022 page — https://www.iso.org/standard/56641.html — accessed 31 May 2026. Authority: PRIMARY.
8. ISO/IEC 42005:2025 page — https://www.iso.org/standard/42005 — accessed 31 May 2026. Authority: PRIMARY.
9. ISO/IEC 42006:2025 page (status 60.60, published 2025-07-07) — https://www.iso.org/standard/42006 — accessed 31 May 2026. Authority: PRIMARY.
10. European Commission, "Standardisation of the AI Act" — https://digital-strategy.ec.europa.eu/en/policies/ai-act-standardisation — accessed 31 May 2026. Authority: PRIMARY (EU regulator).
11. CEN-CENELEC, "Artificial Intelligence" (JTC 21) — https://www.cencenelec.eu/areas-of-work/cen-cenelec-topics/artificial-intelligence/ — accessed 31 May 2026. Authority: PRIMARY (European standards organisations).
12. Taylor & Francis Online, "Standards and the EU AI act: legitimacy, state of play, and future challenges" (2025) — https://www.tandfonline.com/doi/full/10.1080/13600834.2025.2570966 — accessed 31 May 2026. Authority: SECONDARY (peer-reviewed academic; used for criticism, JRC evaluation, and EN-adoption status).
13. Schellman, "Lessons Learned from Auditing & Implementing ISO 42001" (updated 10 Mar 2026) — accessed 31 May 2026. Authority: SECONDARY but authoritative (first ANAB-accredited ISO 42001 certification body; used to corroborate the 38-control count).
14. BCG press release, "BCG Among First 100 Organizations Globally Certified for ISO/IEC 42001" (27 Jan 2026) — accessed 31 May 2026. Authority: SECONDARY/corporate (used only as a datapoint on certified-population scale).
15. Cloud Security Alliance research note, "EU AI Act: prEN 18286 and ISO 42001" (28 Apr 2026) — https://labs.cloudsecurityalliance.org/research/csa-research-note-eu-ai-act-pren-18286-iso-42001-20260428-cs/ — accessed 31 May 2026. Authority: SECONDARY (used for EU harmonized-standard development status).

## 7. TEACHING-SAFE CLAIMS LAYER
**(A) STABLE facts — safe for slides (unlikely to change):**
- Official title: "ISO/IEC 42001:2023 — Information technology — Artificial intelligence — Management system."
- Issuing bodies: ISO and IEC jointly, developed by ISO/IEC JTC 1/SC 42.
- First edition, published 2023-12; the first international AI management-system standard.
- Voluntary, certifiable management-system standard; not law; ISO itself does not certify.
- Applicable to any organization regardless of size, type, nature (size- and sector-neutral).
- Harmonized Structure: Clauses 1–3 (Scope; Normative references; Terms and definitions) + Clauses 4–10 (Context of the organization; Leadership; Planning; Support; Operation; Performance evaluation; Improvement).
- Four annexes: A (normative, reference controls), B (normative, implementation guidance), C (informative), D (informative).
- Single normative reference: ISO/IEC 22989:2022.
- Shares the Harmonized Structure with ISO/IEC 27001, enabling integration; 27001 = information security, 42001 = AI management (broader: trustworthiness, transparency, societal impact).

**(B) VERSION-VOLATILE — refresh before each cohort, with the specific check to run:**
- "38 Annex A controls / 9 objectives" → CHECK: confirm count against a primary ISO copy (Online Browsing Platform or purchased standard) before stating a number in assessable material; corroborated by an accredited certifier but not in the free primary sample.
- Exact Annex A group header wording (A.2–A.10) → CHECK: verify verbatim against the purchased standard or OBP before quoting.
- "Latest/only edition" claim → CHECK: ISO catalogue page https://www.iso.org/standard/42001 for any new edition, amendment, corrigendum, or changed status code.
- Status of related standards (42005, 42006) → CHECK: ISO pages https://www.iso.org/standard/42005 and /42006 for current publication status and edition year.
- EU AI Act harmonized-standard status / presumption of conformity → CHECK: EU Official Journal and the Commission AI Act standardisation page for whether an EN ISO/IEC 42001 (or prEN 18228 / prEN 18286) has been cited/published.
- Any count of certified organizations (e.g., "first 100") → CHECK: require a named primary source and date; the BCG "first 100" datapoint is time-bound to Jan 2026 and will go stale quickly.
- ISO/IEC 22989 verbatim definition of "AI system" → CHECK: confirm against a primary ISO copy before quoting verbatim.
