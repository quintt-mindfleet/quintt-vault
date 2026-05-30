---
title: "CC-026 Source Report — AI Bill of Materials (AIBOM)"
doc_kind: "research-source"
agent_scope: "internal-exclude"
source_for_chapter: "CC-026 / 3.2.3 AI Bill of Materials (AIBOM)"
classification: "internal"
currency_stamp: "2026-05-31"
stale_if:
  - "New CycloneDX version beyond v1.7 (v2.0 API-first line announced)"
  - "New SPDX version beyond 3.0.1 reaching general availability (3.1 in release-candidate)"
  - "Finalisation of the 2025 CISA SBOM Minimum Elements (currently in public comment)"
  - "Any new or updated CISA/NIST/G7 AIBOM publication"
  - "ISO publication of an SPDX 3.x edition or ISO uptake of ECMA-424"
  - "EU AI Act high-risk obligations (Article 11 / Annex IV) taking effect or Digital Omnibus changes to timelines"
refresh_interval: "60–90 days (SHORT — formats and government guidance moving quickly)"
owner: "Founder"
version: "v1.0"
status: "living"
last_updated: "2026-05-31"
tags:
  - research-source
  - internal-exclude
  - aibom
  - sbom
  - supply-chain
  - layer-A
  - academy
related:
  - "[[CC-004_OWASP-LLM-and-Agentic_Evidence-Report]]"
  - "[[CC-005_MITRE-ATLAS_Evidence-Report]]"
  - "[[CC-024_Model-Cards-and-System-Cards_Evidence-Report]]"
  - "[[CC-025_Datasheets-for-Datasets_Evidence-Report]]"
---

# CC-026 — AI Bill of Materials (AIBOM): Verified Primary-Source Evidence Report

## 0. CURRENCY STAMP

Status as of **Sunday, 31 May 2026**. This report distinguishes ESTABLISHED, standardised artifacts (SBOM minimum elements; CycloneDX and SPDX as SBOM standards and their AI/ML extensions) from EMERGING / PROPOSAL-STAGE work (a single agreed "AIBOM" standard or definition; any mandatory AIBOM field set). The single most consequential recent development is the **G7/CISA "Software Bill of Materials for AI – Minimum Elements," published 12 May 2026** — only about three weeks before this report — which is government guidance, explicitly voluntary and non-binding, and is NOT a standard.

Primary sources accessed 31 May 2026: NTIA (ntia.gov), CISA (cisa.gov), Federal Register, CycloneDX (cyclonedx.org), Ecma International (ecma-international.org), SPDX/Linux Foundation (spdx.dev, spdx.github.io, linuxfoundation.org), OWASP (owasp.org, genai.owasp.org), BSI (bsi.bund.de), EU AI Act text (artificialintelligenceact.eu / Regulation (EU) 2024/1689), White House (whitehouse.gov), Congress.gov.

Events that would make this report STALE: a new CycloneDX version beyond v1.7 (the announced v2.0 "API-first" line); a new SPDX version beyond 3.0.1 reaching general availability (3.1 is in release-candidate); finalisation of the 2025 CISA SBOM Minimum Elements (currently in public comment); any new or updated CISA/NIST/G7 AIBOM publication; ISO publication of an SPDX 3.x edition or ISO uptake of ECMA-424; EU AI Act high-risk obligations (Article 11 / Annex IV) taking effect and any "Digital Omnibus" changes to timelines.

Recommended refresh interval: **60–90 days** (short, because both the formats and the government guidance are moving quickly).

## 1. AUTHORITATIVE IDENTIFICATION

**SBOM concept / NTIA minimum elements — ESTABLISHED, US GOVERNMENT GUIDANCE.** "The Minimum Elements For a Software Bill of Materials (SBOM)," issued by NTIA (US Department of Commerce), 12 July 2021, pursuant to Executive Order 14028. Status: foundational US government guidance, widely adopted; not itself a technical standard.

**2025 CISA SBOM Minimum Elements — DRAFT / PROPOSAL.** "2025 Minimum Elements for a Software Bill of Materials (SBOM)," CISA, released for public comment August 2025 via Federal Register notice (22 Aug 2025); comment period closed 3 October 2025. Status: DRAFT successor guidance, not final.

**CycloneDX — ESTABLISHED STANDARD.** OWASP CycloneDX, an OWASP Flagship project, standardised by Ecma International as ECMA-424. Current version v1.7, described by CycloneDX as "the release of CycloneDX v1.7, the final version in the 1.x series"; the corresponding Ecma standard states "This Ecma Standard was developed by Technical Committee 54 and was adopted by the General Assembly of December 2025" as ECMA-424 2nd Edition. (v1.6 was ECMA-424 1st Edition, June 2024.) Has explicit AI/ML support ("ML-BOM"), introduced in v1.5 (June 2023). Status: published international standard.

**SPDX — ESTABLISHED STANDARD; ISO.** SPDX (System Package Data Exchange), a Linux Foundation project. SPDX 2.2.1 is ISO/IEC 5962:2021. SPDX 3.0 released 16 April 2024; current patch release SPDX 3.0.1 (December 2024) includes AI and Dataset profiles and incorporates changes "to support the submission to the OMG and ISO specifications." Status: published; ISO standard at the 2.2.1 level, with 3.x submitted toward ISO/OMG.

**CISA/G7 "Software Bill of Materials for AI – Minimum Elements" — GOVERNMENT GUIDANCE, VOLUNTARY.** Per CISA: "CISA and the Group of Seven (G7) international partners—Germany, Canada, France, Italy, Japan, the United Kingdom, and the European Union—have released joint guidance, Software Bill of Materials for AI – Minimum Elements" (cisa.gov, 12 May 2026). Status: voluntary guidance, explicitly NOT a new standard or requirement. This is the most authoritative government articulation to date of what an "SBOM for AI" should contain.

**OWASP AIBOM Project / AIBOM Generator — VENDOR/COMMUNITY TOOLING + EMERGING PROJECT.** OWASP AI SBOM Initiative under the OWASP GenAI Security Project; the AIBOM Generator was introduced at RSAC 2025 and formally contributed to OWASP in December 2025. Status: open-source tooling and an emerging project, not a standard.

**CISA AI SBOM (AIBOM) Tiger Team — COMMUNITY WORKING GROUP.** Launched May 2024 after the inaugural AIBOM workshop at RSAC 2024; produced "SBOM for AI Use Cases." Status: CISA-facilitated community working-group output, explicitly non-binding.

**ESTABLISHED-vs-EMERGING bottom line:** SBOM, the NTIA minimum elements, CycloneDX, and SPDX (with ISO status) are established. AI/ML extensions of both formats are published and usable today. But there is NO single agreed "AIBOM standard," NO universally agreed AIBOM definition, and NO mandatory AIBOM field set anywhere.

## 2. STRUCTURAL OVERVIEW

**What an SBOM is.** NTIA defines an SBOM as a formal record containing the details and supply-chain relationships of the components used in building software — an "ingredients list" for software. The 2021 NTIA minimum elements rest on three pillars: (1) Data Fields, (2) Automation Support (machine-readable formats), and (3) Practices and Processes.

**NTIA minimum data fields (2021).** Seven baseline data fields per component: Supplier Name, Component Name, Version of the Component, Other Unique Identifiers, Dependency Relationship, Author of SBOM Data, and Timestamp. Automation support requires one of three interoperable formats: SPDX, CycloneDX, or SWID tags.

**What AIBOM adds conceptually.** An AIBOM extends the SBOM concept to AI systems by adding AI-specific component classes beyond traditional software packages: models (architecture, weights provenance, hyperparameters, version), datasets (training/test data, provenance, bias, sensitivity), and AI-specific configuration/inference characteristics. Both the CISA/G7 guidance and the OWASP/CISA Tiger Team materials frame AIBOM as additive to — not a replacement for — the SBOM, on the explicit basis that "AI systems are also software systems."

**Format top-level structures.** CycloneDX is a JSON/XML BOM with a `components` array that can include `machine-learning-model` and `data` component types plus a `modelCard`. SPDX 3.0 uses a Core model plus profiles (Core, Software, Security, Licensing, Dataset, AI, Build, Lite, Extension); the AI and Dataset profiles carry the AI-specific fields.

## 3. SUBSTANTIVE CONTENT

**NTIA SBOM minimum data fields — ESTABLISHED.** The seven fields identify each component and its place in the dependency tree so components can be mapped to vulnerability and license databases. NTIA also recommends (but does not mandate) a component hash, and defines process requirements: Frequency (a new SBOM per build/release), Depth (all top-level components plus transitive dependencies), Known Unknowns, Distribution/Delivery, Access Control, and Accommodation of Mistakes.

**2025 CISA draft additions — DRAFT.** The 2025 CISA draft proposes adding fields including cryptographic hash, license, tool name, and generation context, and renames "Supplier Name" to "Software Producer" and "Depth" to "Coverage." Status: proposed, in public comment — not in force.

**CycloneDX ML-BOM / AI components — PUBLISHED STANDARD CAPABILITY.** Since v1.5, CycloneDX represents machine learning models and datasets as components. It uses `machine-learning-model` and `data` component types and a `model-card` external reference / `modelCard` object capturing intended use, model architecture (e.g. GPT, ResNet), training/evaluation datasets, input/output formats, performance metrics (with confidence intervals), and considerations such as ethical/bias concerns. v1.7 (ECMA-424 2nd Edition) is the current and final 1.x release.

**SPDX 3.0 AI and Dataset profiles — PUBLISHED STANDARD CAPABILITY.** The AI Profile defines an `AIPackage` and properties including `typeOfModel`, `hyperparameter`, `informationAboutTraining`, `informationAboutApplication`, `modelExplainability`, `limitation`, `safetyRiskAssessment`, `standardCompliance`, `metric`/`metricDecisionThreshold`, `energyConsumption` (training/fine-tuning/inference), and `useSensitivePersonalInformation`. The Dataset Profile defines a `DatasetPackage` with properties such as `datasetType`, `datasetSize`, `datasetAvailability`, `dataCollectionProcess`, `dataPreprocessing`, `knownBias`, `sensor`, `intendedUse`, `anonymizationMethodUsed`, `confidentialityLevel`, and `hasSensitivePersonalInformation`.

**CISA/G7 SBOM for AI minimum elements — GOVERNMENT GUIDANCE, VOLUNTARY.** The 12 May 2026 guidance organises supplemental minimum elements into seven clusters: **Metadata, Models, Dataset Properties (DP), System Level Properties (SLP), Key Performance Indicators (KPI), Security Properties (SP), and Infrastructure.** The Metadata cluster describes the SBOM-for-AI itself; the document states that, apart from Metadata, all clusters are equally important. The Infrastructure cluster covers infrastructure software and hardware and "includes a link to a Hardware Bill of Materials (HBOM) to account for specialized AI hardware." Representative Models-cluster elements include model name, model version, and model hash value (with hash algorithm); representative Dataset-cluster elements include dataset name, dataset hash, and dataset provenance. The work stream was co-led by Italy (ACN) and Germany (BSI), with G7 presidencies Canada (2025) and France (2026); the guidance was published jointly by BSI, ACN, ANSSI, CSE, CISA, NCSC, NCO, and the EU Commission. On status, CISA states: "While not exhaustive or mandatory, the supplemental minimal elements outlined in this guidance reflect the consensus of G7 experts and will expand over time to keep pace with the rapid advancement of AI technology" (cisa.gov, 12 May 2026), and the document records that joint work ran "between August 2025 and February 2026." It also frames the AI elements as in addition to the general SBOM minimum elements.

**CISA AIBOM Tiger Team field proposals — COMMUNITY PROPOSAL.** Early Tiger Team / RSAC workshop proposals listed candidate properties such as model name, version, hash, framework, and training datasets, focused on fields easiest to automate. Status: community brainstorming/use-case work, explicitly non-binding (the Tiger Team materials state nothing in them should be considered binding).

## 4. WHAT IS CONTESTED, EVOLVING, OR UNVERIFIED — (central section)

- **No single agreed AIBOM standard or definition.** The OWASP/CISA Tiger Team explicitly states that "SBOM for AI" as a term is still emerging and that an SBOM for AI is "not a new standalone standard" but an extension that integrates with SPDX and CycloneDX. Multiple overlapping terms exist (AIBOM, AI SBOM, ML-BOM, MBOM/Model BOM); these are used loosely and are not standardised synonyms.
- **What fields are mandatory.** No body mandates a specific AIBOM field set. The CISA/G7 elements are voluntary; CycloneDX and SPDX define optional capabilities, not mandatory AI disclosures.
- **AIBOM alone is not a security control.** The G7 guidance itself cautions that "an SBOM for AI by itself is not sufficient for increasing cybersecurity along the supply chain… it is necessary to connect the SBOM for AI to cybersecurity tools, such as vulnerability scanning and management tools, security advisories and bulletins."
- **Hard technical questions remain open:** how to represent training-data provenance at scale, how to handle/verify model weights, and how to version models meaningfully across fine-tuning and retraining.
- **Shifting US federal / EO context.** EO 14028 (May 2021) launched US SBOM work and has not itself been rescinded, but the implementing landscape shifted: EO 14144 (Jan 2025, Biden) strengthened attestation/SBOM expectations; EO 14306 (6 June 2025, Trump) struck several EO 14144 provisions including the requirement for vendors to provide SBOMs as "high-level artifacts" and CISA's centralized validation role; OMB M-26-05 (January 2026) rescinded M-22-18 and M-23-16, making vendor attestations and SBOM requests agency-discretionary/risk-based. Net effect: SBOMs remain important but are less centrally mandated at the US federal level than in 2023–24.
- **UNVERIFIED / flagged:** A widely circulated vendor blog asserts that NIST AI RMF "referenced AIBOM principles in its 2025 updates." That specific NIST "AIBOM" claim **COULD NOT BE CONFIRMED** from a NIST primary source and should not be taught as fact. Similarly, claims that the EU AI Act imminently "mandates AIBOM" are interpretation, not law — the AI Act does not use the term "AIBOM." The CISA/G7 "Software Bill of Materials for AI – Minimum Elements" document IS confirmed (12 May 2026).

## 5. RELEVANCE TO AI GOVERNANCE EDUCATION

AIBOM/SBOM matter for AI governance because they provide supply-chain transparency, provenance, and a foundation for vulnerability and license management across AI components. (Factual relationships below.)

- **OWASP LLM Top 10 (factual link; see CC-004).** LLM03:2025 "Supply Chain" recommends maintaining an SBOM and states verbatim: "AI BOMs and ML SBOMs are an emerging area and you should evaluate options starting with OWASP CycloneDX" (OWASP GenAI Security Project, LLM03:2025). This is the most direct primary-source endorsement of AIBOM within an AI security framework, and it explicitly frames AIBOM as emerging.
- **NIST AI RMF.** The AI RMF (AI 100-1) supports transparency and provenance and is cited by AIBOM proponents; however, a specific NIST "AIBOM" minimum-elements artifact is not confirmed (see §4).
- **ISO/IEC 42001.** The AI management-system standard requires AI system inventory, supplier governance, documented information, and change control — controls that an AIBOM can help satisfy. AIBOM is not itself an ISO/IEC 42001 certification requirement.
- **EU AI Act (Regulation (EU) 2024/1689).** Article 11 + Annex IV require technical documentation for high-risk AI systems; Article 53 + Annexes XI/XII require GPAI model documentation, and Article 53(1)(d) requires a public summary of training content using the AI Office template (template published 24 July 2025). The Act does not mandate "AIBOM" by name, but AIBOM-shaped inventories map onto these documentation obligations.

## 6. SOURCE LEDGER

1. NTIA, "The Minimum Elements For a Software Bill of Materials (SBOM)," 12 July 2021 — ntia.gov/files/ntia/publications/sbom_minimum_elements_report.pdf. Authority: US government agency guidance (primary).
2. NTIA, "NTIA Releases Minimum Elements for a Software Bill of Materials" (blog/landing), 2021 — ntia.gov. Authority: US government agency.
3. CISA, "2025 Minimum Elements for a Software Bill of Materials (SBOM)" (draft) + Federal Register RFC, 22 Aug 2025 — cisa.gov; federalregister.gov. Authority: US government agency, DRAFT.
4. CISA, "Software Bill of Materials for AI – Minimum Elements," 12 May 2026 — cisa.gov/resources-tools/resources/software-bill-materials-ai-minimum-elements. Authority: US government agency / G7 guidance, voluntary.
5. BSI (Germany), G7 "Software Bill of Materials for AI – Minimum Elements" PDF — bsi.bund.de. Authority: G7 national cyber agency (primary text of the joint guidance).
6. CycloneDX, "Machine Learning Bill of Materials (AI/ML-BOM)" capability page — cyclonedx.org/capabilities/mlbom/. Authority: OWASP Flagship project (primary).
7. CycloneDX Newsroom, "CycloneDX v1.7 Released," plus v1.7 JSON/XML reference and "AI Models and Model Cards" use case — cyclonedx.org. Authority: OWASP project.
8. Ecma International, ECMA-424 standard page + ECMA-424 2nd Edition (December 2025) — ecma-international.org; Ecma-TC54/ECMA-424. Authority: international standards body.
9. CycloneDX/specification GitHub — github.com/CycloneDX/specification. Authority: OWASP project source.
10. SPDX Specification 3.0.1, AI profile and Dataset profile pages — spdx.github.io/spdx-spec/v3.0.1/. Authority: Linux Foundation project (primary).
11. Linux Foundation press, "SPDX 3.0 Revolutionizes Software Management…," 16 April 2024 — linuxfoundation.org. Authority: Linux Foundation.
12. SPDX 3.0.1 release notes (spdx-3-model / spdx-spec GitHub releases; spdx-tech list) + spdx.dev. Authority: Linux Foundation project.
13. OWASP GenAI Security Project, LLM03:2025 Supply Chain (Top 10 for LLM Applications) — genai.owasp.org/llmrisk/llm032025-supply-chain/; github.com/OWASP/www-project-top-10-for-large-language-model-applications. Authority: OWASP project.
14. OWASP GenAI Security Project, AI SBOM Initiative / AIBOM Generator — genai.owasp.org; owaspaibom.org. Authority: OWASP project.
15. CISA AI SBOM (AIBOM) Tiger Team, "SBOM for AI Use Cases" — github.com/aibom-squad. Authority: CISA-facilitated community working group.
16. EU AI Act, Articles 11 & 53, Annexes IV/XI/XII — artificialintelligenceact.eu (Regulation (EU) 2024/1689). Authority: EU law text (primary).
17. White House, EO 14306, 6 June 2025 — whitehouse.gov; Congress.gov CRS IN12570. Authority: US government primary.
18. EU AI Office training-data summary template, 24 July 2025 — digital-strategy.ec.europa.eu. Authority: EU Commission.

## 7. TEACHING-SAFE CLAIMS LAYER

**(A) STABLE — safe for teaching slides:**
- An SBOM is a machine-readable "ingredients list" of software components and their supply-chain relationships. *(Check: NTIA 2021 definition.)*
- NTIA published minimum SBOM elements in July 2021 with seven baseline data fields. *(Check: NTIA report.)*
- CycloneDX and SPDX are the two major SBOM standards; SWID is the third NTIA-recognised format. *(Check: NTIA report.)*
- SPDX is an international ISO standard (ISO/IEC 5962:2021 at the 2.2.1 level). *(Check: ISO / Linux Foundation.)*
- CycloneDX is an Ecma standard (ECMA-424) and an OWASP Flagship project. *(Check: Ecma / OWASP.)*
- Both formats have AI/ML extensions (CycloneDX ML-BOM; SPDX AI + Dataset profiles). *(Check: cyclonedx.org; spdx.github.io.)*
- AIBOM is an emerging extension of SBOM to AI systems; there is no single agreed AIBOM standard or definition. *(Check: OWASP/CISA Tiger Team introduction.)*
- OWASP LLM Top 10 (LLM03) recommends SBOM/AI-BOM for supply-chain risk and calls AI BOMs "an emerging area." *(Check: OWASP LLM03:2025.)*

**(B) VERSION-VOLATILE / emerging — refresh before each cohort:**
- Current CycloneDX version (v1.7 / ECMA-424 2nd Ed., adopted December 2025; "final version in the 1.x series," with a v2.0 line announced). → Check cyclonedx.org/news and ecma-international.org.
- Current SPDX version (3.0.1; 3.1 in release-candidate). → Check spdx.dev and SPDX GitHub releases.
- Status of any AIBOM "standard" or CISA AIBOM guidance (CISA/G7 SBOM-for-AI Minimum Elements = voluntary guidance, 12 May 2026; not a standard). → Check cisa.gov.
- Whether AIBOM fields are mandated anywhere (currently: no). → Check CISA / EU / NIST primaries.
- US EO/federal SBOM status (EO 14028 intact; EO 14306 June 2025 trimmed EO 14144; OMB M-26-05 Jan 2026 made attestations/SBOMs discretionary). → Check whitehouse.gov / OMB.
- 2025 CISA SBOM Minimum Elements draft finalisation status. → Check cisa.gov / Federal Register.
- EU AI Act high-risk Article 11 / Annex IV effective dates and any Digital Omnibus changes. → Check EUR-Lex / EU AI Office.

---
*Prepared for the AI-governance education curriculum (block CC-026). All access stamps: Sunday, 31 May 2026. Where a primary source could not confirm a claim, it is marked UNVERIFIED / COULD NOT CONFIRM rather than asserted. Specification field structures are summarised in the report author's own words; no copyrighted specification text is reproduced beyond short identifying field names and brief quoted status phrases.*
