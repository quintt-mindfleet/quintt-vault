---
title: "Source Report — Datasheets for Datasets"
doc_kind: "research-source"
agent_scope: "internal-exclude"
source_for_chapter: "CC-025 / 3.2.2 Datasheets-for-Datasets"
classification: "internal"
currency_stamp: "2026-05-31"
stale_if:
  - "New arXiv revision beyond v8 (last revised 1 Dec 2021)"
  - "Corrected, errata-flagged, or retracted CACM record (DOI 10.1145/3458723)"
  - "Material changes in EU AI Act, NIST AI RMF, or ISO/IEC 42001 provisions referenced in Section 5"
refresh_interval: "24–36 months; immediately upon any arXiv v9+ or CACM record change — core artifact stable since Dec 2021"
owner: "Founder"
version: "v1.0"
last_updated: "2026-05-31"
tags:
  - research-source
  - internal-exclude
  - datasheets-for-datasets
  - dataset-documentation
  - transparency
related:
  - "[[CC-024_Model-Cards-and-System-Cards_Evidence-Report]]"
  - "[[CC-002_NIST-AI-RMF-1.0_Evidence-Report]]"
  - "[[CC-012_ISO-IEC-42001-2023_Evidence-Report]]"
---

# CC-025 — DATASHEETS FOR DATASETS: Verified Primary-Source Evidence Report

## 0. CURRENCY STAMP
This is a settled academic artifact and is largely stable. Status as of **Sunday 31 May 2026**.

Primary sources accessed Sunday 31 May 2026:
- arXiv abstract/version-history page for arXiv:1803.09010 [Source: Gebru, Morgenstern, Vecchione, Vaughan, Wallach, Daumé III, Crawford, "Datasheets for Datasets", arXiv:1803.09010 (abstract page, v8), last revised 1 Dec 2021, https://arxiv.org/abs/1803.09010, accessed Sunday 31 May 2026].
- arXiv full text via ar5iv [Source: Gebru et al., "Datasheets for Datasets", arXiv:1803.09010 full text, v8/1 Dec 2021, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].
- ACM Digital Library record [Source: Gebru et al., "Datasheets for datasets", Communications of the ACM, DOI 10.1145/3458723, online published 19 Nov 2021, https://dl.acm.org/doi/10.1145/3458723, accessed Sunday 31 May 2026].
- CACM article page [Source: Gebru et al., "Datasheets for Datasets", Communications of the ACM 64(12), December 2021, https://cacm.acm.org/research/datasheets-for-datasets/, accessed Sunday 31 May 2026].

**What would make this report STALE:** a new arXiv revision beyond v8; a corrected, errata-flagged, or retracted CACM record; or material changes in the external governance frameworks referenced in Section 5 (EU AI Act, NIST AI RMF, ISO/IEC 42001). Because the core artifact has not changed since December 2021, the factual core (authorship, venue, year, DOI, the seven categories, the analogy) is stable. **Recommended refresh interval:** every 24–36 months, or immediately upon notice of any arXiv revision (v9+) or CACM record change.

---

## 1. AUTHORITATIVE IDENTIFICATION

**Exact title:** "Datasheets for Datasets."

**Full author list, in order (confirmed identical across arXiv and CACM):** Timnit Gebru; Jamie Morgenstern; Briana Vecchione; Jennifer Wortman Vaughan; Hanna Wallach; Hal Daumé III; Kate Crawford [Source: Gebru et al., "Datasheets for Datasets", arXiv:1803.09010 abstract page, v8/1 Dec 2021, https://arxiv.org/abs/1803.09010, accessed Sunday 31 May 2026]. The CACM byline matches exactly: "BY TIMNIT GEBRU, JAMIE MORGENSTERN, BRIANA VECCHIONE, JENNIFER WORTMAN VAUGHAN, HANNA WALLACH, HAL DAUMÉ III, AND KATE CRAWFORD" [Source: Gebru et al., "Datasheets for Datasets", CACM 64(12):86, December 2021, https://dl.acm.org/doi/pdf/10.1145/3458723, accessed Sunday 31 May 2026].

**arXiv identifier and version history:** arXiv:1803.09010 [cs.DB] (cross-listed cs.AI, cs.LG). Submitted 23 Mar 2018 (v1); last revised 1 Dec 2021 (v8). The complete submission history is eight versions [Source: Gebru et al., arXiv:1803.09010 submission history, https://arxiv.org/abs/1803.09010, accessed Sunday 31 May 2026]:
- v1 — Fri, 23 Mar 2018
- v2 — Sat, 19 May 2018
- v3 — Mon, 9 Jul 2018
- v4 — Sun, 14 Apr 2019
- v5 — Thu, 9 Jan 2020
- v6 — Tue, 14 Jan 2020
- v7 — Thu, 19 Mar 2020
- v8 — Wed, 1 Dec 2021

**CACM publication:** Communications of the ACM, **Volume 64, Issue 12, pages 86–92**, cover-dated **December 2021** [Source: Gebru et al., "Datasheets for datasets", CACM 64(12):86–92, https://dl.acm.org/doi/10.1145/3458723, accessed Sunday 31 May 2026]. The ACM Digital Library "Publication History" lists the online-published date as **19 November 2021**, while the issue cover date is December 2021 — both are genuine and should be cited together to avoid confusion [Source: ACM Digital Library record, "Published: 19 November 2021", https://dl.acm.org/doi/10.1145/3458723, accessed Sunday 31 May 2026].

**DOI:** 10.1145/3458723 (CACM). The arXiv-issued DOI via DataCite is 10.48550/arXiv.1803.09010 [Source: Gebru et al., arXiv:1803.09010 abstract page, https://arxiv.org/abs/1803.09010, accessed Sunday 31 May 2026].

*Note (FACT):* arXiv lists the paper's comment field as "Published in CACM in December, 2021," confirming the arXiv v8 corresponds to the CACM version [Source: Gebru et al., arXiv:1803.09010 abstract page, https://arxiv.org/abs/1803.09010, accessed Sunday 31 May 2026].

---

## 2. STRUCTURAL OVERVIEW

**What a datasheet is (FACT, reported):** The authors propose that every dataset be accompanied by a short document — a datasheet — that documents "its motivation, composition, collection process, recommended uses, and so on" [Source: Gebru et al., "Datasheets for Datasets", arXiv:1803.09010 full text §1, v8, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026]. (The v1 2018 draft described it as a "short (typically 3-5 page) document"; the final version does not fix a page length.)

**The electronics-datasheet analogy (FACT, reported):** "In the electronics industry, every component, no matter how simple or complex, is accompanied with a datasheet describing its operating characteristics, test results, recommended usage, and other information. By analogy, we propose that every dataset be accompanied with a datasheet…" [Source: Gebru et al., arXiv:1803.09010 full text §1, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].

**Stated purpose/objectives (FACT, reported):** Datasheets are intended to (a) facilitate better communication between dataset creators and consumers; (b) encourage creators to reflect carefully on the process of creating, distributing, and maintaining a dataset, including assumptions, risks, and harms; (c) help consumers make informed decisions and select appropriate datasets while avoiding unintentional misuse; (d) increase transparency and accountability; (e) mitigate unwanted societal biases; and (f) facilitate greater reproducibility [Source: Gebru et al., arXiv:1803.09010 full text §1 and §1.1, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].

**The seven question categories, named exactly as the paper names them, ordered to match "the key stages of the dataset lifecycle" (FACT, reported):**
1. **Motivation**
2. **Composition**
3. **Collection Process**
4. **Preprocessing/Cleaning/Labeling**
5. **Uses**
6. **Distribution**
7. **Maintenance**

[Source: Gebru et al., arXiv:1803.09010 full text §3 and §§3.1–3.7, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026]. The paper's own framing: "The questions are grouped into sections that roughly match the key stages of the dataset lifecycle: motivation, composition, collection process, preprocessing/cleaning/labeling, uses, distribution, and maintenance" [Source: Gebru et al., arXiv:1803.09010 full text §3, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].

---

## 3. SUBSTANTIVE CONTENT

Each category below is summarized **faithfully in my own words** (no verbatim question lists reproduced). Statements report what the paper says; explanatory inferences are marked as interpretation.

**3.1 Motivation (FACT).** Intended to make creators articulate why the dataset was created (purpose, the specific task or gap addressed), who created it and on whose behalf (team/research group; company/institution/organization), and who funded it (including grant names/numbers). The paper notes these prompts are partly aimed at promoting transparency about funding interests [Source: Gebru et al., arXiv:1803.09010 §3.1, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].

**3.2 Composition (FACT).** Covers what the instances represent and whether there are multiple instance types; total counts; whether the data is a sample of a larger set and its representativeness; what each instance consists of (raw data vs. features); labels/targets; missing information; explicit relationships between instances; recommended data splits; errors/noise/redundancy; whether the dataset is self-contained or relies on external resources; and whether it contains confidential, offensive, or sensitive content. A grouped subset of questions applies only to datasets relating to people (subpopulations, direct/indirect re-identifiability, sensitive categories such as race, health, biometric, or criminal-history data). The paper notes some questions are designed to surface information relevant to GDPR or comparable regulations [Source: Gebru et al., arXiv:1803.09010 §3.2, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].

**3.3 Collection Process (FACT).** Covers how data for each instance was acquired (directly observable, reported by subjects, or inferred/derived); the mechanisms/procedures used and how they were validated; sampling strategy; who was involved in collection and how they were compensated; the collection timeframe; and whether ethical review (e.g., IRB) occurred. People-specific questions cover whether data was collected directly or via third parties, notification, consent, mechanisms to revoke consent, and data-protection impact analysis [Source: Gebru et al., arXiv:1803.09010 §3.3, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].

**3.4 Preprocessing/Cleaning/Labeling (FACT).** Covers whether any preprocessing/cleaning/labeling was done; whether the raw data was also saved (to support unanticipated future uses); and whether the processing software is available [Source: Gebru et al., arXiv:1803.09010 §3.4, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].

**3.5 Uses (FACT).** Covers whether the dataset has already been used; whether there is a repository linking to works using it; other tasks it could serve; aspects of composition or collection that could affect future uses (including risks of unfair treatment or other harms, and possible mitigations); and tasks for which the dataset should not be used [Source: Gebru et al., arXiv:1803.09010 §3.5, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].

**3.6 Distribution (FACT).** Covers whether/how/when the dataset will be distributed to third parties; the distribution mechanism and whether it has a DOI; copyright/IP licenses and terms of use; third-party IP restrictions; and export controls or other regulatory restrictions [Source: Gebru et al., arXiv:1803.09010 §3.6, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].

**3.7 Maintenance (FACT).** Covers who will host/maintain the dataset and how to contact them; whether there is an erratum; whether and how the dataset will be updated; retention limits for data relating to people; whether older versions will continue to be supported; and mechanisms for others to extend or contribute [Source: Gebru et al., arXiv:1803.09010 §3.7, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026]. Each of the seven sections ends with an "Any other comments?" prompt [Source: Gebru et al., arXiv:1803.09010 §§3.1–3.7, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].

**Key points on process, accountability, and non-rigidity (FACT, reported):**
- The questions "are not intended to be prescriptive," and datasheets "will necessarily vary depending on factors such as the domain or existing organizational infrastructure and workflows" [Source: Gebru et al., arXiv:1803.09010 §1.1, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].
- The process is deliberately **not** automated: "Although automated documentation processes are convenient, they run counter to our objective of encouraging dataset creators to carefully reflect…" [Source: Gebru et al., arXiv:1803.09010 §1.1, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].
- Inapplicable questions should be skipped; creators unable to answer all questions should "answer as many questions as possible rather than skipping the datasheet creation process entirely" [Source: Gebru et al., arXiv:1803.09010 §3, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].
- The paper supplies worked example datasheets for two well-known datasets — Labeled Faces in the Wild and Pang & Lee's polarity dataset — plus a workflow for creators [Source: Gebru et al., arXiv:1803.09010 §2 and Appendix A, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].

---

## 4. WHAT IS CONTESTED, EVOLVING, OR UNVERIFIED

- **The "~57 questions" total — UNVERIFIED as the paper's own claim.** The original paper does **not** state any numeric total of questions; it lists questions as bullet points under the seven sections and explicitly states it "added and removed questions" during development, with the set deliberately non-prescriptive [Source: Gebru et al., arXiv:1803.09010 §§1.1, 2, 3, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026]. The "57 questions" figure is a **third-party compilation**. Named secondary sources that assert it: MDSD4Health states "Datasheets for Datasets are comprised of 57 questions across 7 categories" [Source: MDSD4Health, "Datasheets for Datasets" module, undated, https://www.mdsd4health.com/modules/module-3-mdsd-methods-mediums-pt-i/datasheets-for-datasets, accessed Sunday 31 May 2026]; and British Library workshop materials state "The workflow they present includes a total of 57 questions to answer about a dataset" [Source: British Library, "Describing collections with Datasheets for Datasets workshop materials", undated, https://bl.iro.bl.uk/concern/generic_works/3347b9ed-5fca-4634-839b-cf591b5f92c4, accessed Sunday 31 May 2026]. **Recommendation: do not attribute "57 questions" to the paper.** The seven *categories* ARE the paper's; the count is not.
- **The seven categories themselves are confirmed and stable** (Section 2).
- **Version evolution (FACT, reported by the authors):** The v1 (March 2018) draft had a different abstract and included a "Legal and Ethical Considerations" section. In refining the paper, the authors "added a section on 'Uses,' and deleted a section on 'Legal and Ethical Considerations,'" integrating legal/ethical questions into the relevant lifecycle sections, and removed questions explicitly asking about regulatory compliance in favor of factual questions [Source: Gebru et al., arXiv:1803.09010 §2 (Development Process), https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026]. CACM vs. arXiv v8: no material substantive divergence was found; the CACM version numbers the questions sequentially but the textual content matches arXiv v8 [Source: ACM full-text, "Datasheets for Datasets", CACM 64(12), https://dl.acm.org/doi/fullHtml/10.1145/3458723, accessed Sunday 31 May 2026].
- **Datasheets are voluntary, not standardized or mandated** by the paper. The paper opens by noting the ML community "has no standardized process for documenting datasets" and proposes datasheets as a remedy, not as an enforced standard [Source: Gebru et al., arXiv:1803.09010 abstract and §1, https://arxiv.org/abs/1803.09010, accessed Sunday 31 May 2026].
- **Limitations the paper itself states (FACT):** datasheets "do not provide a complete solution to mitigating unwanted societal biases"; creators "cannot anticipate every possible use"; identifying biases may require demographic labels that are unavailable; and creating datasheets "will necessarily impose overhead on dataset creators." The paper also flags challenges for dynamic datasets [Source: Gebru et al., arXiv:1803.09010 §4 (Impact and Challenges), https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].

---

## 5. RELEVANCE TO AI GOVERNANCE EDUCATION

For a student of AI governance, "Datasheets for Datasets" is the canonical primary text on **dataset-level documentation** — the data-governance counterpart to model-level documentation. It operationalizes transparency, bias mitigation, reproducibility, and informed dataset selection as concrete documentation practice across the dataset lifecycle (interpretation, grounded in the paper's stated objectives in Section 2).

**Factual relationships:**

- **Model Cards (the model analogue; report CC-024).** Model cards were proposed by Mitchell, Wu, Zaldivar, Barnes, Vasserman, Hutchinson, Spitzer, Raji, and Gebru, published at the ACM FAT* 2019 conference [Source: Mitchell et al., "Model Cards for Model Reporting", arXiv:1810.03993, v2/14 Jan 2019, https://arxiv.org/abs/1810.03993, accessed Sunday 31 May 2026]. The datasheets paper itself cites this as follow-up work: "Researchers at Google published follow-up work on model cards that document machine learning models" [Source: Gebru et al., arXiv:1803.09010 §4, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026]. Datasheets document datasets; model cards document trained models — they are complementary, not interchangeable.

- **NIST AI Risk Management Framework (data-related trustworthiness).** The AI RMF 1.0 (NIST AI 100-1) was released **26 January 2023** and is "intended for voluntary use" to incorporate trustworthiness — including transparency and accountability — into AI [Source: NIST, "AI Risk Management Framework", https://www.nist.gov/itl/ai-risk-management-framework, accessed Sunday 31 May 2026]. The companion NIST AI RMF Playbook cites this paper directly in its reference list: "Timnit Gebru et al., 'Datasheets for Datasets,' Communications of the ACM 64, No. 12, 2021" [Source: NIST, AI RMF Playbook, https://airc.nist.gov, accessed Sunday 31 May 2026].

- **ISO/IEC 42001:2023 (data for AI systems / documented information).** ISO/IEC 42001 is the first international AI management-system standard, specifying requirements for establishing and maintaining an AI Management System, including "documented information" (Clause 7) and data-governance/data-management controls in its annexes [Source: ISO, "ISO/IEC 42001:2023 — AI management systems", https://www.iso.org/standard/42001, accessed Sunday 31 May 2026]. Datasheets are a practical artifact that can help satisfy such documentation expectations (interpretation).

- **EU AI Act, Article 10 (data governance).** Under Regulation (EU) 2024/1689, Article 10(1): "High-risk AI systems which make use of techniques involving the training of AI models with data shall be developed on the basis of training, validation and testing data sets that meet the quality criteria referred to in paragraphs 2 to 5" [Source: EU AI Act, Article 10(1), Regulation (EU) 2024/1689, https://artificialintelligenceact.eu/article/10/, accessed Sunday 31 May 2026]. High-risk obligations become enforceable **2 August 2026**, with non-compliance fines up to **€35 million or 6% of global annual turnover** [Source: "EU AI Act Article 10: Data Governance Requirements", DEV Community analysis, https://dev.to/gregorio_vonhildebrand_a/eu-ai-act-article-10-data-governance-requirements-explained-4o4k, accessed Sunday 31 May 2026 — secondary; verify against the Regulation text before teaching dates/fines]. Datasheet-style documentation supports the Article 10 expectations on dataset provenance, representativeness, and bias examination (interpretation).

- **Sibling documentation frameworks (FACT relationships):**
  - **Data Statements for NLP** — Bender & Friedman, TACL 6:587–604, 2018; the datasheets paper explicitly notes their "proposal similar to datasheets for datasets specifically intended for language-based datasets" [Source: Bender & Friedman, "Data Statements for Natural Language Processing", DOI 10.1162/tacl_a_00041, https://aclanthology.org/Q18-1041/, accessed Sunday 31 May 2026; and Gebru et al., arXiv:1803.09010 §1.1, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].
  - **Dataset Nutrition Label** — Holland, Hosny, Newman, Joseph, Chmielinski, arXiv:1805.03677, 2018; the datasheets paper notes "The Data Nutrition Project incorporated some of the questions provided in the previous section into the latest release of their Dataset Nutrition Label" [Source: Holland et al., "The Dataset Nutrition Label", arXiv:1805.03677, https://arxiv.org/abs/1805.03677, accessed Sunday 31 May 2026; and Gebru et al., arXiv:1803.09010 §4, https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026].
  - **Data Cards** — Pushkarna, Zaldivar, Kjartansson, ACM FAccT 2022, DOI 10.1145/3531146.3533231; a later dataset-documentation framework that lists datasheets among its related work [Source: Pushkarna et al., "Data Cards", arXiv:2204.01075 / DOI 10.1145/3531146.3533231, https://dl.acm.org/doi/10.1145/3531146.3533231, accessed Sunday 31 May 2026].
  - **Conference adoption (FACT):** NeurIPS's Datasets and Benchmarks Track lists "datasheets for datasets" among recommended documentation frameworks for dataset submissions [Source: NeurIPS, "2021 Datasets and Benchmarks Track" call, https://neurips.cc/Conferences/2021/CallForDatasetsBenchmarks, accessed Sunday 31 May 2026].

---

## 6. SOURCE LEDGER

1. **Gebru, Morgenstern, Vecchione, Vaughan, Wallach, Daumé III, Crawford — "Datasheets for Datasets", arXiv:1803.09010 abstract/version page, v8, last revised 1 Dec 2021** — https://arxiv.org/abs/1803.09010, accessed Sunday 31 May 2026. *Authority: original paper (preprint of record; version history).*
2. **Gebru et al. — "Datasheets for Datasets", arXiv full text (ar5iv rendering), v8** — https://ar5iv.labs.arxiv.org/html/1803.09010, accessed Sunday 31 May 2026. *Authority: original paper full text.*
3. **Gebru et al. — "Datasheets for datasets", Communications of the ACM 64(12):86–92, Dec 2021, online 19 Nov 2021, DOI 10.1145/3458723** — https://dl.acm.org/doi/10.1145/3458723 (and full text https://dl.acm.org/doi/fullHtml/10.1145/3458723; PDF https://dl.acm.org/doi/pdf/10.1145/3458723), accessed Sunday 31 May 2026. *Authority: peer-reviewed publication of record.*
4. **Mitchell, Wu, Zaldivar, Barnes, Vasserman, Hutchinson, Spitzer, Raji, Gebru — "Model Cards for Model Reporting", arXiv:1810.03993 (FAT* 2019)** — https://arxiv.org/abs/1810.03993, accessed Sunday 31 May 2026. *Authority: related primary source (model analogue; CC-024).*
5. **Bender, Friedman — "Data Statements for Natural Language Processing", TACL 6:587–604, DOI 10.1162/tacl_a_00041, 2018** — https://aclanthology.org/Q18-1041/, accessed Sunday 31 May 2026. *Authority: related primary source.*
6. **Holland, Hosny, Newman, Joseph, Chmielinski — "The Dataset Nutrition Label", arXiv:1805.03677, 2018** — https://arxiv.org/abs/1805.03677, accessed Sunday 31 May 2026. *Authority: related primary source.*
7. **Pushkarna, Zaldivar, Kjartansson — "Data Cards", ACM FAccT 2022, DOI 10.1145/3531146.3533231 / arXiv:2204.01075** — https://dl.acm.org/doi/10.1145/3531146.3533231, accessed Sunday 31 May 2026. *Authority: related primary source.*
8. **NIST — "AI Risk Management Framework" (AI RMF 1.0, NIST AI 100-1, released 26 Jan 2023) and AI RMF Playbook** — https://www.nist.gov/itl/ai-risk-management-framework and https://airc.nist.gov, accessed Sunday 31 May 2026. *Authority: U.S. standards body (regulator-adjacent).*
9. **European Union — EU AI Act, Article 10, Regulation (EU) 2024/1689** — https://artificialintelligenceact.eu/article/10/, accessed Sunday 31 May 2026. *Authority: regulator (statutory text portal).*
10. **ISO — ISO/IEC 42001:2023 (AI management systems)** — https://www.iso.org/standard/42001, accessed Sunday 31 May 2026. *Authority: international standards body.*
11. **NeurIPS — 2021 Datasets and Benchmarks Track call for papers** — https://neurips.cc/Conferences/2021/CallForDatasetsBenchmarks, accessed Sunday 31 May 2026. *Authority: primary venue documentation (adoption evidence).*
12. **MDSD4Health — "Datasheets for Datasets" educational module** — https://www.mdsd4health.com/modules/module-3-mdsd-methods-mediums-pt-i/datasheets-for-datasets, accessed Sunday 31 May 2026. *Authority: secondary/educational (cited ONLY as the named origin of the unverified "57 questions" claim).*
13. **British Library — "Describing collections with Datasheets for Datasets workshop materials"** — https://bl.iro.bl.uk/concern/generic_works/3347b9ed-5fca-4634-839b-cf591b5f92c4, accessed Sunday 31 May 2026. *Authority: secondary (cited ONLY for the named "57 questions" claim).*

---

## 7. TEACHING-SAFE CLAIMS LAYER

| (A) STABLE — safe for teaching slides | (B) VERSION-VOLATILE / CHECK BEFORE USE — and the specific check |
|---|---|
| **Authorship & order:** Gebru; Morgenstern; Vecchione; Vaughan; Wallach; Daumé III; Crawford. | **The "57 questions" total.** This is NOT stated in the paper. *Check:* never attribute the number to the paper; if a count is needed, count questions in the specific version cited and label it as your own count, noting the figure originates in third-party material (MDSD4Health, British Library). |
| **Venue & year:** Communications of the ACM, Vol. 64, Issue 12, pp. 86–92, December 2021 (online 19 Nov 2021). | **The online-vs-issue date nuance.** *Check:* cite "online 19 Nov 2021; issue December 2021" together so the dates don't appear contradictory. |
| **arXiv ID:** arXiv:1803.09010; first posted 23 Mar 2018; last revised v8, 1 Dec 2021. | **Adoption statistics / citation counts.** *Check:* re-pull current numbers from ACM DL, Google Scholar, or NeurIPS calls before quoting any figure; they change continuously. |
| **DOI:** 10.1145/3458723 (CACM); arXiv DOI 10.48550/arXiv.1803.09010. | **Claims of influence on later frameworks.** *Check:* verify each relationship (Model Cards, Data Statements, Dataset Nutrition Label, Data Cards) against the cited primary source; the paper itself confirms model cards, the Dataset Nutrition Label, and the Bender & Friedman link in §1.1 and §4. |
| **The seven categories:** Motivation; Composition; Collection Process; Preprocessing/Cleaning/Labeling; Uses; Distribution; Maintenance. | **Regulatory framework specifics (EU AI Act dates/fines, NIST/ISO clause details).** *Check:* confirm Article 10 enforcement date (2 Aug 2026), fine ceilings (€35M/6%), and ISO/NIST clause references against the current official texts before teaching. |
| **The electronics-datasheet analogy** as the paper's stated inspiration. | **The "3–5 page" length.** *Check:* this appears in the v1 (2018) draft, not the final version; do not present it as a current/fixed requirement. |
| **The model-card relationship:** datasheets = dataset analogue; model cards = model analogue (CC-024). | **Whether datasheets are "standard/mandated."** *Check:* they are voluntary and non-prescriptive per the paper; verify any claim of mandatory status against the specific venue/regulator citing them. |
| **Datasheets are voluntary, non-prescriptive, and deliberately non-automated** (per the paper). | |
