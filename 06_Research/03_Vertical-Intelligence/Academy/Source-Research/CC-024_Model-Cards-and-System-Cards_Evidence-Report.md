---
title: "Source Report — Model Cards and System Cards for AI Transparency"
doc_kind: "research-source"
agent_scope: "internal-exclude"
source_for_chapter: "CC-024 / 3.2.1 Model-Cards-and-System-Cards"
classification: "internal"
currency_stamp: "2026-05-31"
stale_if:
  - "New lab model/system card release after those cited (newer OpenAI, Anthropic, or Google model card)"
  - "Emergence of a single standardised/definitional source for 'system card' (none exists as of this report)"
  - "Revision of NIST AI RMF, ISO/IEC 42001, or EU AI Act technical-documentation provisions"
  - "EU AI Act high-risk obligations phase in (1 August 2026 and 1 August 2027)"
  - "New Anthropic Responsible Scaling Policy version (current: v3.0, effective 24 February 2026)"
refresh_interval: "3 months for Section 3 (lab practice); 12 months for Sections 1–2 and 5 (foundational and regulatory)"
owner: "Founder"
version: "v1.0"
last_updated: "2026-05-31"
tags:
  - research-source
  - internal-exclude
  - model-cards
  - system-cards
  - transparency
related:
  - "[[CC-002_NIST-AI-RMF-1.0_Evidence-Report]]"
  - "[[CC-012_ISO-IEC-42001-2023_Evidence-Report]]"
  - "[[CC-025_Datasheets-for-Datasets_Evidence-Report]]"
---

# CC-024: Model Cards and System Cards for AI Transparency — Verified Primary-Source Evidence Report

## 0. CURRENCY STAMP
Status as of **Sunday 31 May 2026.** All primary sources cited below were accessed Sunday 31 May 2026. The originating academic facts in Section 1 (the Model Cards paper: authorship, venue, year, arXiv ID, DOI, proposed sections) are **STABLE and settled**. The lab system-card facts in Section 3 are **VERSION-VOLATILE** and change within months — the newest cards cited here reflect releases up to roughly February 2026.

**Events that would make this report STALE:**
- (a) Any new lab model/system card release after those cited here (e.g., a newer OpenAI, Anthropic, or Google model card).
- (b) Emergence of a single standardised/definitional source for "system card" (none currently exists — see Sections 1 and 4).
- (c) Revision of NIST AI RMF, ISO/IEC 42001, or the EU AI Act technical-documentation provisions.
- (d) Entry into application of further EU AI Act provisions (high-risk obligations phasing in through 1 August 2026 and 1 August 2027).
- (e) A new Anthropic Responsible Scaling Policy version (current: v3.0, effective 24 February 2026), since Anthropic's documentation practice is changing fastest.

**Recommended refresh interval:** every **3 months** for Section 3 (lab practice); every **12 months** for Sections 1–2 and 5 (foundational and regulatory facts).

---

## 1. AUTHORITATIVE IDENTIFICATION

### The Model Cards paper — CONFIRMED, STABLE
- **Title:** "Model Cards for Model Reporting."
- **Full author list and order (confirmed identical on arXiv and the ACM Digital Library):** Margaret Mitchell, Simone Wu, Andrew Zaldivar, Parker Barnes, Lucy Vasserman, Ben Hutchinson, Elena Spitzer, Inioluwa Deborah Raji, Timnit Gebru. [Source: Mitchell et al., "Model Cards for Model Reporting," arXiv:1810.03993 v2, 14 Jan 2019, https://arxiv.org/abs/1810.03993, accessed Sunday 31 May 2026]
- **arXiv identifier:** arXiv:1810.03993. Version 1 submitted **5 October 2018**; version 2 (last revised) **14 January 2019**. Subjects: Machine Learning (cs.LG); Artificial Intelligence (cs.AI). [Source: arXiv, https://arxiv.org/abs/1810.03993, accessed Sunday 31 May 2026]
- **Venue:** Proceedings of the Conference on Fairness, Accountability, and Transparency (**FAT\* '19**), 29–31 January 2019, Atlanta, GA, USA; **pages 220–229**. [Source: ACM Digital Library, https://dl.acm.org/doi/10.1145/3287560.3287596, accessed Sunday 31 May 2026]
- **DOI:** **10.1145/3287560.3287596**. ISBN 978-1-4503-6125-5/19/01. [Source: ACM Digital Library, https://dl.acm.org/doi/10.1145/3287560.3287596, accessed Sunday 31 May 2026]

INTERPRETATION/clarification: the paper was first posted to arXiv in **2018** and formally **published at FAT\* in January 2019**; both are correct depending on whether one cites the preprint or the proceedings. This matches the task's stated expectation.

### System Cards — no single canonical origin (FLAGGED)
There is **no single authoritative academic paper** that defines "system card" the way Mitchell et al. defines "model card." The term has multiple, independently developed primary uses:
- OpenAI's **GPT-4 System Card** (2023) states it "takes inspiration from the concepts of model cards and system cards" and adopts "the system level of analysis, with that system including non-model mitigations such as use policies, access [controls]." [Source: OpenAI, GPT-4 System Card, 2023, https://cdn.openai.com/papers/gpt-4-system-card.pdf, accessed Sunday 31 May 2026]
- **Meta** publishes "system cards" that describe an AI *system* composed of multiple machine-learning models. [Source: Meta AI, "System Cards," https://ai.meta.com/tools/system-cards/, accessed Sunday 31 May 2026]

The conceptual model-vs-system distinction is confirmable from these primary sources, but a clean standardised definition does not exist. **UNVERIFIED:** that any single source is the canonical origin of "system card." (Secondary commentary attributes early use to a 2022 DALL·E 2 system card and earlier Meta usage, but I could not confirm a definitional primary origin.)

---

## 2. STRUCTURAL OVERVIEW

### What a Model Card is (FACT, from the paper)
A model card is a short document — the paper recommends roughly **one to two pages** — accompanying a trained machine-learning model that documents its provenance, intended use, and benchmarked, **disaggregated** performance "across different cultural, demographic, or phenotypic groups … and intersectional groups." The paper positions model cards as **complements to "Datasheets for Datasets"** and related dataset-documentation work, and as **one transparency tool among many** (alongside third-party auditing and adversarial testing). [Source: Mitchell et al., arXiv:1810.03993 v2, 14 Jan 2019, https://arxiv.org/abs/1810.03993, accessed Sunday 31 May 2026]

### Proposed section schema — CONFIRMED verbatim from Section 4 / Figure 1
The paper proposes a schema described in its own structure as roughly **30 disclosures organised across 9 categories** (top-level sections):
1. **Model Details** 2. **Intended Use** 3. **Factors** 4. **Metrics** 5. **Evaluation Data** 6. **Training Data** 7. **Quantitative Analyses** 8. **Ethical Considerations** 9. **Caveats and Recommendations**

The paper explicitly states these sections "are not intended to be complete or exhaustive, and may be tailored depending on the model, context, and stakeholders." [Source: Mitchell et al., arXiv:1810.03993 v2, Section 4 "Model Card Sections," 14 Jan 2019, https://arxiv.org/abs/1810.03993, accessed Sunday 31 May 2026]

### What a System Card is (FACT + INTERPRETATION)
A system card documents an AI **system** rather than a single trained model. Per OpenAI's and Meta's own framing, a system may comprise multiple models plus non-model components — use policies, content classifiers, access controls, deployment context, and safety mitigations. INTERPRETATION: the structural difference is **scope** — a model card documents one model's characteristics; a system card documents the assembled system and its surrounding safeguards. Meta's primary materials state that "each system card describes a single AI system, and several AI systems may work together to deliver an overall product experience." [Source: Meta Transparency Center, "Our approach to explaining ranking," updated 31 Dec 2023, https://transparency.meta.com/features/explaining-ranking/, accessed Sunday 31 May 2026]

### Stated purposes
- **Model card (per the paper):** transparency; standardised disaggregated evaluation; informing diverse stakeholders (practitioners, developers, policymakers, impacted individuals) about a model's suitability for an intended context.
- **System card (per labs):** communicate capabilities, limitations, safety evaluations, and responsible deployment decisions for a deployed system. Anthropic states its system cards "document the capabilities, safety evaluations, and responsible deployment decisions for Claude models." [Source: Anthropic, "Model system cards," https://www.anthropic.com/system-cards, accessed Sunday 31 May 2026]

---

## 3. SUBSTANTIVE CONTENT

### 3.1 Model Card sections explained (faithful summary in own words)
[All from Source: Mitchell et al., arXiv:1810.03993 v2, Section 4, https://arxiv.org/abs/1810.03993, accessed Sunday 31 May 2026]
- **Model Details** — basic facts: developing person/organization, model date, version, model type/architecture, training algorithm/parameters, citation, license, and contact for questions.
- **Intended Use** — primary intended uses, primary intended users, and explicitly **out-of-scope** uses (the paper likens this to warning labels on food/toys and electronic datasheets).
- **Factors** — relevant and evaluation factors: **groups** (demographic/phenotypic), **instrumentation** (e.g., camera/recording hardware), and **environment** (e.g., lighting).
- **Metrics** — model performance measures, decision thresholds, and approaches to uncertainty/variability, chosen to reflect real-world impact (the paper discusses confusion-matrix metrics for classifiers and distributional metrics for score-based systems).
- **Evaluation Data** — datasets used, motivation for choosing them, and preprocessing.
- **Training Data** — ideally mirrors Evaluation Data; where proprietary, at minimum distributional details over relevant factors.
- **Quantitative Analyses** — disaggregated **unitary** results (per factor) and **intersectional** results (combinations of factors).
- **Ethical Considerations** — sensitive data, human-life impact, mitigations, risks/harms, and especially fraught use cases.
- **Caveats and Recommendations** — remaining concerns, recommendations for further testing, and unrepresented groups.

The paper provides two worked example cards — a **smiling-detection classifier** (CelebA) and the **Perspective API TOXICITY classifier** (Jigsaw) — to demonstrate the schema in practice.

### 3.2 Model Card vs System Card distinction (FACT + INTERPRETATION)
FACT: a model card centers on one trained model's characteristics and disaggregated evaluation (Mitchell et al.). FACT: a system card, as used by OpenAI and Meta, centers on a deployed system that may bundle several models with non-model mitigations and policies. INTERPRETATION: the distinction is **not standardised** across the field and usage varies by organization — Anthropic, for instance, now applies "system card" to documents that are functionally model-release safety reports for a single model family.

### 3.3 How major labs implement these (VERSION-VOLATILE; dated)

**OpenAI — "system cards" (CONFIRMED).** OpenAI began publishing system cards with the **GPT-4 System Card (2023)**, which states it takes inspiration from model and system cards and analyzes at the system level. Representative cards confirmed from OpenAI's own publications:
- **GPT-4 System Card** (2023). [Source: OpenAI, GPT-4 System Card, https://cdn.openai.com/papers/gpt-4-system-card.pdf, accessed Sunday 31 May 2026]
- **GPT-4o System Card** — dated **August 8, 2024** on the document; also posted as arXiv:2410.21276. [Source: OpenAI, GPT-4o System Card, https://cdn.openai.com/gpt-4o-system-card.pdf, accessed Sunday 31 May 2026]
- **OpenAI o1 System Card** — dated **December 5, 2024**; arXiv:2412.16720. [Source: OpenAI, o1 System Card, https://cdn.openai.com/o1-system-card-20241205.pdf, accessed Sunday 31 May 2026]
- **GPT-4.5 System Card** — dated **February 27, 2025**. [Source: OpenAI, GPT-4.5 System Card, https://cdn.openai.com/gpt-4-5-system-card-2272025.pdf, accessed Sunday 31 May 2026]

OpenAI ties system cards to its **Preparedness Framework**, described in the cards as "a living document that describes our procedural commitments to track, evaluate, forecast, and protect against catastrophic risks from frontier models," covering categories such as cybersecurity, CBRN, persuasion, and model autonomy. [Source: OpenAI, GPT-4o System Card, August 8 2024, https://cdn.openai.com/gpt-4o-system-card.pdf, accessed Sunday 31 May 2026]

**Anthropic — model cards and system cards (CONFIRMED).** Anthropic published **"The Claude 3 Model Family: Opus, Sonnet, Haiku"** model card (Claude 3 announced **March 2024**), with later addenda (e.g., an October 2024 addendum covering the upgraded Claude 3.5 Sonnet and Claude 3.5 Haiku). [Source: Anthropic, "The Claude 3 Model Family" model card, https://www-cdn.anthropic.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627/Model_Card_Claude_3.pdf, accessed Sunday 31 May 2026] Anthropic has since adopted **"System Card"** terminology for newer releases — e.g., **Claude Opus 4.5 (November 2025)** and **Claude Opus 4.6 (February 2026)**. [Source: Anthropic, "System Card: Claude Opus 4.5," November 2025, https://www.anthropic.com/claude-opus-4-5-system-card, accessed Sunday 31 May 2026]

Anthropic links deployment decisions to its **Responsible Scaling Policy (RSP)** and AI Safety Levels (ASL). **RSP Version 3.0 is effective 24 February 2026** and introduced **Frontier Safety Roadmaps** and **Risk Reports**; per the policy, Risk Reports "will be published online (with some redactions) every 3-6 months," "have significant content in common with system cards" but add "additional structure and process," and require external review in certain circumstances. [Source: Anthropic, "Responsible Scaling Policy Version 3.0," effective 24 Feb 2026, https://www.anthropic.com/news/responsible-scaling-policy-v3, accessed Sunday 31 May 2026]

INTERPRETATION (primary-sourced): Anthropic frames safety frameworks as an industry-convergent practice, stating that "within a few months of announcing our RSP, both OpenAI and Google DeepMind adopted broadly similar frameworks." [Source: Anthropic, "Responsible Scaling Policy Version 3.0," https://www.anthropic.com/news/responsible-scaling-policy-v3, accessed Sunday 31 May 2026]

**Google / Google DeepMind — model cards (CONFIRMED; Google pioneered model cards).** The originating Model Cards paper was authored largely by Google researchers (corresponding emails @google.com), and Google publishes model cards for Gemini and Gemma. Google DeepMind hosts a model-cards index and notes cards "were previously hosted on modelcards.withgoogle.com." A representative current example is the **Gemini 3 Pro Model Card (model card update dated December 2025)**, which ties safety evaluation to Google's **Frontier Safety Framework (FSF)** and **Critical Capability Levels (CCLs)**. [Source: Google DeepMind, "Gemini 3 Pro Model Card," update December 2025, https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf, accessed Sunday 31 May 2026; and Google DeepMind, "Model cards," https://deepmind.google/models/model-cards/, accessed Sunday 31 May 2026]

**Microsoft — Transparency Notes (CONFIRMED; distinct format).** Microsoft uses **"Transparency Notes"** rather than model/system card terminology for its Azure AI / Microsoft Foundry services (e.g., the "Transparency Note for Azure OpenAI in Microsoft Foundry Models"). Microsoft frames these around "thinking about the whole system, including the technology, the people, and the environment" — an explicitly system-level orientation — and ties them to its AI Principles. [Source: Microsoft Learn, "Transparency Note for Azure OpenAI in Microsoft Foundry Models," https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/transparency-note, accessed Sunday 31 May 2026] Microsoft also reports its AI systems undergo third-party **ISO/IEC 42001** audits. [Source: Microsoft Learn, "ISO/IEC 42001:2023 Artificial Intelligence Management System Standards," https://learn.microsoft.com/en-us/compliance/regulatory/offering-iso-42001, accessed Sunday 31 May 2026]

---

## 4. WHAT IS CONTESTED, EVOLVING, OR UNVERIFIED
- **"System card" has no single standardised definition.** Usage varies: OpenAI (system-level safety document for a deployed model + mitigations), Meta (product-level AI-system explainer covering ranking systems), Anthropic (model-release safety document, now also "Risk Reports"). **UNVERIFIED:** any single canonical origin of the term.
- **Exact printed date of OpenAI's GPT-4 System Card is contested.** Secondary listings show "March 14," "March 15," and "March 23," 2023. **COULD NOT CONFIRM** a printed date string at the top of OpenAI's own current GPT-4 System Card PDF; the document opens with only "GPT-4 System Card / OpenAI / Abstract" and contains operational dates (e.g., internal adversarial testing on "March 10, 2023") but no visible title-page publication date. The best-supported associated date is GPT-4's public release, **14 March 2023**, but this is not visibly printed on the current PDF. [Source: OpenAI, GPT-4 System Card, https://cdn.openai.com/papers/gpt-4-system-card.pdf, accessed Sunday 31 May 2026]
- **Lab practice changes very rapidly** — terminology (Anthropic moving from "model card" to "system card"/"Risk Report"), structure, and which card is "latest" all shift within months. Treat all Section 3.3 specifics as snapshots.
- **Criticism (primary-sourced).** The Mozilla Foundation published a critique — "This is not a System Card: Scrutinising Meta's Transparency Announcements" (authored by Claire Pershan, Ramak Molavi Vasse'i, and Jesse McCrosky) — assessing Meta's set of 22 system cards and concluding that "the 'system cards' now provided by Meta do not fit the description provided in their own technical paper." [Source: Mozilla Foundation, "This is not a System Card," https://www.mozillafoundation.org/en/blog/this-is-not-a-system-card-scrutinising-metas-transparency-announcements/, accessed Sunday 31 May 2026]

---

## 5. RELEVANCE TO AI GOVERNANCE EDUCATION
Model cards and system cards are the foundational, concrete artifacts of AI transparency: they translate abstract governance principles (transparency, accountability) into structured documentation that students can read, critique, and produce. Factual relationships to major governance instruments:

- **NIST AI RMF (AI 100-1, version 1.0, January 2023):** lists trustworthiness characteristics including "valid and reliable, safe, secure and resilient, **accountable and transparent**, explainable and interpretable, privacy-enhanced, and fair with harmful bias managed," and emphasises that documentation counters "inscrutability." Model/system cards are a practical instrument for the transparency/accountability characteristics across the Govern–Map–Measure–Manage functions. [Source: NIST, "AI Risk Management Framework (AI RMF 1.0)," NIST AI 100-1, https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf, accessed Sunday 31 May 2026]
- **ISO/IEC 42001:2023:** the first AI management-system (AIMS) standard, built on documented information and lifecycle controls using a Plan-Do-Check-Act methodology. Cards can serve as AI-system-level documentation artifacts within an AIMS, though the standard governs the management system rather than prescribing card formats. [Source: ISO, "ISO/IEC 42001:2023 — AI management systems," https://www.iso.org/standard/42001, accessed Sunday 31 May 2026]
- **EU AI Act (Regulation (EU) 2024/1689):** **Article 11** requires providers of high-risk AI systems to draw up and maintain technical documentation; **Annex IV** specifies its minimum content (general description; detailed development/design and data governance; monitoring/functioning/control including accuracy for specific groups; appropriateness of performance metrics; the Article 9 risk-management system; lifecycle changes; applied standards; EU declaration of conformity; post-market monitoring plan). **Annex XI** covers technical documentation for general-purpose AI models. INTERPRETATION: cards are a partial input to — but not a substitute for — this regulatory documentation. [Source: EU Artificial Intelligence Act, Article 11 and Annex IV, https://artificialintelligenceact.eu/annex/4/, accessed Sunday 31 May 2026]
- **Datasheets for Datasets (the dataset analogue; subject of separate report CC-025):** the paper Mitchell et al. cite as the dataset complement to model cards. CONFIRMED primary facts: authors **Timnit Gebru, Jamie Morgenstern, Briana Vecchione, Jennifer Wortman Vaughan, Hanna Wallach, Hal Daumé III, Kate Crawford**; **arXiv:1803.09010** (first posted 23 March 2018; v8 revised 1 December 2021); published in **Communications of the ACM, December 2021, Vol. 64, No. 12, pp. 86–92**; **DOI 10.1145/3458723**. [Source: Gebru et al., "Datasheets for Datasets," arXiv:1803.09010, https://arxiv.org/abs/1803.09010, and CACM 2021, DOI 10.1145/3458723, accessed Sunday 31 May 2026]

---

## 6. SOURCE LEDGER
1. Mitchell, Wu, Zaldivar, Barnes, Vasserman, Hutchinson, Spitzer, Raji, Gebru, "Model Cards for Model Reporting," arXiv:1810.03993 v2, 14 Jan 2019 — **original paper (preprint).** https://arxiv.org/abs/1810.03993 — accessed Sunday 31 May 2026.
2. Same, FAT\* '19 proceedings, pp. 220–229, DOI 10.1145/3287560.3287596 — **original paper (published venue).** https://dl.acm.org/doi/10.1145/3287560.3287596 — accessed Sunday 31 May 2026.
3. OpenAI, "GPT-4 System Card," 2023 — **lab primary publication.** https://cdn.openai.com/papers/gpt-4-system-card.pdf — accessed Sunday 31 May 2026.
4. OpenAI, "GPT-4o System Card," 8 Aug 2024 — **lab primary.** https://cdn.openai.com/gpt-4o-system-card.pdf — accessed Sunday 31 May 2026.
5. OpenAI, "OpenAI o1 System Card," 5 Dec 2024 — **lab primary.** https://cdn.openai.com/o1-system-card-20241205.pdf — accessed Sunday 31 May 2026.
6. OpenAI, "GPT-4.5 System Card," 27 Feb 2025 — **lab primary.** https://cdn.openai.com/gpt-4-5-system-card-2272025.pdf — accessed Sunday 31 May 2026.
7. Anthropic, "The Claude 3 Model Family: Opus, Sonnet, Haiku" model card, 2024 — **lab primary.** https://www-cdn.anthropic.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627/Model_Card_Claude_3.pdf — accessed Sunday 31 May 2026.
8. Anthropic, "System Card: Claude Opus 4.5," Nov 2025 — **lab primary.** https://www.anthropic.com/claude-opus-4-5-system-card — accessed Sunday 31 May 2026.
9. Anthropic, "Responsible Scaling Policy Version 3.0," effective 24 Feb 2026 — **lab primary.** https://www.anthropic.com/news/responsible-scaling-policy-v3 — accessed Sunday 31 May 2026.
10. Google DeepMind, "Gemini 3 Pro Model Card," update Dec 2025 — **lab primary.** https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-Pro-Model-Card.pdf — accessed Sunday 31 May 2026.
11. Google DeepMind, "Model cards" index — **lab primary.** https://deepmind.google/models/model-cards/ — accessed Sunday 31 May 2026.
12. Meta AI, "System Cards" — **lab primary.** https://ai.meta.com/tools/system-cards/ — accessed Sunday 31 May 2026.
13. Microsoft Learn, "Transparency Note for Azure OpenAI in Microsoft Foundry Models" — **lab primary.** https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/transparency-note — accessed Sunday 31 May 2026.
14. NIST, "AI Risk Management Framework (AI RMF 1.0)," NIST AI 100-1, Jan 2023 — **regulator/standards body.** https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf — accessed Sunday 31 May 2026.
15. EU Artificial Intelligence Act (Regulation (EU) 2024/1689), Article 11 and Annex IV — **regulator (text via official-text aggregator).** https://artificialintelligenceact.eu/annex/4/ — accessed Sunday 31 May 2026.
16. ISO, "ISO/IEC 42001:2023 — AI management systems" — **standards body.** https://www.iso.org/standard/42001 — accessed Sunday 31 May 2026.
17. Gebru, Morgenstern, Vecchione, Vaughan, Wallach, Daumé III, Crawford, "Datasheets for Datasets," arXiv:1803.09010 / CACM 2021, DOI 10.1145/3458723 — **original paper (CC-025 subject).** https://arxiv.org/abs/1803.09010 — accessed Sunday 31 May 2026.
18. Mozilla Foundation, "This is not a System Card: Scrutinising Meta's Transparency Announcements" — **civil-society critique (secondary, used for documented criticism only).** https://www.mozillafoundation.org/en/blog/this-is-not-a-system-card-scrutinising-metas-transparency-announcements/ — accessed Sunday 31 May 2026.

---

## 7. TEACHING-SAFE CLAIMS LAYER

### (A) STABLE facts — safe for teaching slides
| Claim | Basis |
|---|---|
| The Model Cards paper authorship and order (Mitchell, Wu, Zaldivar, Barnes, Vasserman, Hutchinson, Spitzer, Raji, Gebru). | arXiv:1810.03993; ACM DL. |
| Venue FAT\* '19; arXiv posted 2018, published January 2019; DOI 10.1145/3287560.3287596. | arXiv + ACM. |
| The nine proposed model-card sections (Model Details; Intended Use; Factors; Metrics; Evaluation Data; Training Data; Quantitative Analyses; Ethical Considerations; Caveats and Recommendations). | Section 4 of the paper. |
| The conceptual model-card-vs-system-card distinction (single trained model vs assembled system + non-model mitigations). | OpenAI/Meta primary framing. |
| Google pioneered model cards (originating paper authored largely by Google researchers). | arXiv author affiliations. |
| Major labs publish model/system cards (OpenAI, Anthropic, Google/DeepMind, Meta); Microsoft uses "Transparency Notes." | Each lab's primary publications. |
| "System card" has no single standardised cross-industry definition. | Comparison of OpenAI/Meta/Anthropic primary usage. |

### (B) VERSION-VOLATILE facts — refresh before each cohort, with the specific check to run
| Volatile item | Check a curriculum author should run |
|---|---|
| Which specific card is each lab's **latest**. | Open each lab's official cards index: openai.com (system cards), anthropic.com/system-cards, deepmind.google/models/model-cards/. |
| **Exact titles/dates** of current cards. | Open the actual PDF/page and read the printed date; do not rely on secondary listings (see the GPT-4 date discrepancy in Section 4). |
| Any **"newest model"** claim. | Verify against the lab's official announcement page on the access date. |
| **Anthropic RSP version** and ASL determinations (currently v3.0, eff. 24 Feb 2026; introduces Risk Reports). | Check anthropic.com/responsible-scaling-policy for the current version and effective date. |
| **OpenAI Preparedness Framework** risk categories/thresholds. | Check OpenAI's current Preparedness Framework document. |
| **Google FSF / Critical Capability Levels** referenced in Gemini cards. | Check the current Gemini model card and Frontier Safety Framework. |
| **EU AI Act application milestones** (high-risk obligations phasing 2026–2027). | Check the official EUR-Lex text / AI Act implementation timeline. |

---

*Prepared as a canonical source document for an AI-governance education curriculum. Every factual claim traces to a primary source with an inline citation and access date of Sunday 31 May 2026. Items that could not be verified from a primary source are explicitly marked UNVERIFIED or COULD NOT CONFIRM. No copyrighted passages are reproduced beyond short attributed phrases.*
