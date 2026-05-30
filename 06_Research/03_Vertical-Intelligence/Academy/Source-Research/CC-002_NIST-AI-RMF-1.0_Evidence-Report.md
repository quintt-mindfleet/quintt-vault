---
title: "Source Report — NIST AI RMF 1.0 (AI 100-1)"
doc_kind: "research-source"
agent_scope: "internal-exclude"
source_for_chapter: "CC-002 / 1.1.2 Trustworthy-AI-Characteristics"
classification: "internal"
currency_stamp: "2026-05-31"
stale_if:
  - "NIST publishes AI RMF 1.1 or 2.0, or revises functions/categories/subcategories"
  - "NIST revises, withdraws, or re-issues the GenAI Profile (600-1) or its 12 risk categories"
  - "NIST acts on the EO-review directive and amends RMF guidance or terminology"
  - "Critical Infrastructure profile or any new sectoral profile is finalised"
refresh_interval: "6 months, plus immediate on any NIST AI announcement or federal AI executive action"
owner: "Founder"
version: "v1.0"
last_updated: "2026-05-31"
tags:
  - research-source
  - internal-exclude
  - nist-ai-rmf
  - trustworthy-ai
  - standards
related:
  - "[[CC-012_ISO-IEC-42001-2023_Evidence-Report]]"
---

# Verified Primary-Source Evidence Report: NIST AI Risk Management Framework (AI RMF 1.0)

*Subject block CC-002. Companion to CC-012 (ISO/IEC 42001:2023). Prepared as a canonical curriculum source document — accuracy is non-negotiable.*

---

## 0. CURRENCY STAMP

Status as of **Sunday, 31 May 2026**.

AI RMF 1.0 (NIST AI 100-1) remains the current and only generational edition; no version 1.1 or 2.0 has been published. The Generative AI Profile (NIST AI 600-1) remains the published companion. Both documents are live on NIST's official AI RMF page as of its last-confirmed update (28 April 2026).

**Primary sources accessed 31 May 2026:**
- The full text of NIST AI 100-1, AI RMF 1.0 — https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf (and DOI https://doi.org/10.6028/NIST.AI.100-1)
- NIST publication landing page for AI RMF 1.0 — https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10
- NIST "AI Risk Management Framework" programme page — https://www.nist.gov/itl/ai-risk-management-framework
- NIST AI 600-1 (Generative AI Profile) — https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf (DOI https://doi.org/10.6028/NIST.AI.600-1)
- NIST page on EO 14110 — https://www.nist.gov/artificial-intelligence/executive-order-safe-secure-and-trustworthy-artificial-intelligence
- NIST "AI Congressional Mandates, Executive Orders and Actions" — https://www.nist.gov/artificial-intelligence/ai-congressional-mandates-executive-orders-and-actions

**This report becomes STALE if:** (a) NIST publishes AI RMF 1.1 or 2.0, or any update to the four functions, categories, or subcategories; (b) NIST revises, withdraws, or re-issues the GenAI Profile (600-1), or its 12 risk categories change; (c) NIST acts on the standing federal directive to review materials produced under the now-rescinded EO 14110 and amends or withdraws RMF-related guidance or terminology; (d) the forthcoming Critical Infrastructure profile or any new sectoral/cross-sectoral profile is finalised. Recommended refresh interval: **every 6 months**, plus an immediate check whenever a NIST AI announcement or a federal AI executive action is reported.

---

## 1. AUTHORITATIVE IDENTIFICATION

**Exact official name (FACT, primary):** "Artificial Intelligence Risk Management Framework (AI RMF 1.0)", document identifier **NIST AI 100-1** [Source: NIST, *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*, NIST AI 100-1, January 2023, https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf, accessed 31 May 2026].

**Publication date (FACT, primary):** January 2023; released **26 January 2023**. DOI 10.6028/NIST.AI.100-1. The recommended citation names **E. Tabassi** as author [Source: NIST, AI RMF 1.0 publication record, 26 Jan 2023, https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10, accessed 31 May 2026].

**Issuing body (FACT, primary):** National Institute of Standards and Technology (NIST), U.S. Department of Commerce [Source: NIST, AI RMF 1.0, cover page, Jan 2023, same URL, accessed 31 May 2026].

**Legal/regulatory status (FACT, primary):** Voluntary guidance — not law and not a certifiable standard. The framework states it is intended to be "voluntary, rights-preserving, non-sector-specific, and use-case agnostic" [Source: NIST, AI RMF 1.0, Executive Summary, Jan 2023, same URL, accessed 31 May 2026]. (INTERPRETATION: unlike ISO/IEC 42001, there is no certification or conformity-assessment scheme; one cannot be "certified" against the AI RMF. One NIST document note also confirms no maturity model or scoring approach is provided.)

**Statutory basis (FACT, primary):** Development was directed by the **National Artificial Intelligence Initiative Act of 2020 (P.L. 116-283)** [Source: NIST, AI RMF 1.0, Executive Summary, Jan 2023, same URL, accessed 31 May 2026]. This statutory origin is important: the core framework does **not** depend on any executive order (see §4 on EO 14110).

**Jurisdiction and scope (FACT, primary):** No jurisdictional force of its own. It is designed for "organizations of all sizes and in all sectors and throughout society"; it is technology- and sector-agnostic and applies across the full AI lifecycle (design, development, deployment, evaluation, decommissioning) [Source: NIST, AI RMF 1.0, Executive Summary, Jan 2023, same URL, accessed 31 May 2026].

**Supersession history (FACT, primary):** AI RMF 1.0 is a first generation and replaced no prior framework. As of 31 May 2026 it has not been superseded. The standard explicitly describes itself as a **living document** using a **two-number versioning system** (first number = generation, e.g. 1.0; ".n" = minor revision, e.g. 1.1), with a formal community review "expected to take place no later than 2028" [Source: NIST, AI RMF 1.0, "Update Schedule and Versions", Jan 2023, same URL, accessed 31 May 2026].

---

## 2. STRUCTURAL OVERVIEW

**Two-part structure (FACT, primary):**
- **Part 1 — Foundational Information:** framing risk, intended audience, AI risks and trustworthiness (the seven characteristics), and effectiveness of the AI RMF.
- **Part 2 — Core and Profiles:** the four-function Core (GOVERN, MAP, MEASURE, MANAGE) plus the concept of Profiles.
[Source: NIST, AI RMF 1.0, Table of Contents and Executive Summary, Jan 2023, same URL, accessed 31 May 2026].

**The Core — four functions (FACT, primary, named exactly as NIST names them):** **GOVERN, MAP, MEASURE, MANAGE**. Each function is broken into **categories** and **subcategories**, which are further subdivided into specific actions and outcomes. NIST is explicit that the actions "do not constitute a checklist, nor are they necessarily an ordered set of steps" [Source: NIST, AI RMF 1.0, §5 AI RMF Core, Jan 2023, same URL, accessed 31 May 2026].

**GOVERN is cross-cutting (FACT, primary):** GOVERN "applies to all stages of organizations' AI risk management processes and procedures" and is "designed to be a cross-cutting function to inform and be infused throughout the other three functions." MAP, MEASURE, and MANAGE are applied in AI-system-specific contexts and at specific lifecycle stages [Source: NIST, AI RMF 1.0, Executive Summary and §5.1, Jan 2023, same URL, accessed 31 May 2026].

**Problem it exists to solve (FACT, primary — paraphrased):** AI systems pose risks that are in many ways unique versus traditional software: they may be trained on data that changes over time, they are deployed in complex contexts where failures are hard to detect, and they are "inherently socio-technical" — shaped by societal dynamics and human behaviour as well as technical factors. The framework's stated goal is to help organisations manage these risks and to "promote trustworthy and responsible development and use of AI systems" [Source: NIST, AI RMF 1.0, Executive Summary and §1, Jan 2023, same URL, accessed 31 May 2026].

**Note on PDCA (INTERPRETATION / DISTINCTION FROM ISO 42001):** The AI RMF does **not** use a Plan-Do-Check-Act cycle. Its organising device is the four functions, not PDCA. (This is a meaningful contrast with ISO/IEC 42001, which is PDCA-based — see CC-012. A curriculum should not describe the AI RMF as PDCA-structured.)

---

## 3. SUBSTANTIVE CONTENT

All clause/section descriptions below are paraphrased from the primary text; section numbers are taken verbatim from the standard's table of contents.

### 3.1 Definition of "AI system" (FACT, primary)
The AI RMF defines an AI system as an engineered or machine-based system that can, for a given set of objectives, generate outputs such as predictions, recommendations, or decisions influencing real or virtual environments, and that is designed to operate with varying levels of autonomy. NIST notes this is adapted from the OECD Recommendation on AI (2019) and ISO/IEC 22989:2022 [Source: NIST, AI RMF 1.0, Executive Summary, Jan 2023, same URL, accessed 31 May 2026]. (NOTE: this is the same OECD/ISO lineage that ISO/IEC 22989 — the normative terminology reference for ISO 42001 — sits in; the two frameworks therefore share a definitional root.)

### 3.2 Definition of "risk" (FACT, primary)
Risk is "the composite measure of an event's probability of occurring and the magnitude or degree of the consequences of the corresponding event." For negative impact, risk is a function of (1) the magnitude of harm and (2) the likelihood of occurrence. The framing draws on ISO 31000:2018 and OMB Circular A-130 [Source: NIST, AI RMF 1.0, §1.1, Jan 2023, same URL, accessed 31 May 2026].

### 3.3 The seven characteristics of Trustworthy AI (FACT, primary — this is the CC-002 core target)
The framework enumerates seven characteristics of trustworthy AI, each with its own subsection (3.1–3.7). Stated verbatim by NIST as: **valid and reliable; safe; secure and resilient; accountable and transparent; explainable and interpretable; privacy-enhanced; and fair – with harmful bias managed** [Source: NIST, AI RMF 1.0, §3 and Fig. 4, Jan 2023, same URL, accessed 31 May 2026].

Key structural relationships NIST states among them:
- **Valid & Reliable** is "a necessary condition of trustworthiness" and is the **base** for the other characteristics (Fig. 4). Validity and reliability draw on ISO 9000:2015 and ISO/IEC TS 5723:2022; *accuracy* and *robustness/generalizability* are sub-properties [Source: NIST, AI RMF 1.0, §3.1 and Fig. 4, Jan 2023, same URL, accessed 31 May 2026].
- **Accountable & Transparent** is shown as a vertical box because "it relates to all other characteristics"; NIST states "accountability presupposes transparency" [Source: NIST, AI RMF 1.0, §3 and §3.4, Jan 2023, same URL, accessed 31 May 2026].
- **Safe** draws on ISO/IEC TS 5723:2022 (a system should not, under defined conditions, lead to a state endangering human life, health, property, or the environment) [Source: NIST, AI RMF 1.0, §3.2, Jan 2023, same URL, accessed 31 May 2026].
- **Secure & Resilient:** NIST distinguishes them — resilience is the ability to return to normal function after an adverse event; security includes resilience but adds protection against, response to, and recovery from attacks (e.g., adversarial examples, data poisoning, model exfiltration). It cross-references the NIST Cybersecurity Framework and NIST Risk Management Framework [Source: NIST, AI RMF 1.0, §3.3, Jan 2023, same URL, accessed 31 May 2026].
- **Explainable & Interpretable:** NIST frames the trio of transparency/explainability/interpretability as answering "what happened" (transparency), "how" a decision was made (explainability), and "why" / its meaning to the user (interpretability) [Source: NIST, AI RMF 1.0, §3.5, Jan 2023, same URL, accessed 31 May 2026].
- **Privacy-Enhanced:** references the NIST Privacy Framework; notes privacy-enhancing technologies (PETs) and data-minimisation methods, and the accuracy tradeoff under data sparsity [Source: NIST, AI RMF 1.0, §3.6, Jan 2023, same URL, accessed 31 May 2026].
- **Fair – with Harmful Bias Managed:** NIST states managing harmful bias does not by itself make a system fair, and identifies **three major categories of AI bias — systemic, computational and statistical, and human-cognitive** — each of which can occur without prejudice or discriminatory intent. Cross-references NIST Special Publication 1270 [Source: NIST, AI RMF 1.0, §3.7, Jan 2023, same URL, accessed 31 May 2026].

NIST is explicit that these are subject to **tradeoffs**: "rarely do all characteristics apply in every setting," trustworthiness "is only as strong as its weakest characteristics," and balancing them is a contextual, socio-technical judgment [Source: NIST, AI RMF 1.0, §3, Jan 2023, same URL, accessed 31 May 2026].

### 3.4 The four Core functions in detail (FACT, primary — paraphrased)
- **GOVERN** (§5.1): cultivates a risk-management culture; establishes policies, accountability structures, roles and responsibilities, workforce diversity considerations, and third-party/supply-chain processes. Contains **6 categories** (GOVERN 1–6) and their subcategories per Table 1 (e.g., GOVERN 1.1 legal/regulatory requirements; GOVERN 2 accountability structures; GOVERN 6 third-party risks) [Source: NIST, AI RMF 1.0, §5.1 and Table 1, Jan 2023, same URL, accessed 31 May 2026].
- **MAP** (§5.2): establishes the context to frame risk; categorises the AI system; maps risks/benefits including third-party components; characterises impacts to individuals, groups, communities, organisations, and society. Outcomes in MAP are the basis for MEASURE and MANAGE, and inform an initial **go/no-go** decision. Contains **5 categories** (MAP 1–5) per Table 2 [Source: NIST, AI RMF 1.0, §5.2 and Table 2, Jan 2023, same URL, accessed 31 May 2026].
- **MEASURE** (§5.3): employs quantitative, qualitative, or mixed methods to analyse, benchmark, and monitor AI risk; evaluates AI systems for the trustworthy characteristics; tracks risks over time; uses TEVV (test, evaluation, verification, and validation). Contains **4 categories** (MEASURE 1–4) per Table 3, including subcategories mapped to specific trustworthiness characteristics (e.g., MEASURE 2.6 safety, 2.7 security/resilience, 2.10 privacy, 2.11 fairness/bias) [Source: NIST, AI RMF 1.0, §5.3 and Table 3, Jan 2023, same URL, accessed 31 May 2026].
- **MANAGE** (§5.4): allocates resources to mapped and measured risks; prioritises and responds to risks (mitigate, transfer, avoid, accept); manages third-party risk; documents and monitors risk treatments, response, recovery, and communication plans. Contains **4 categories** (MANAGE 1–4) per Table 4 [Source: NIST, AI RMF 1.0, §5.4 and Table 4, Jan 2023, same URL, accessed 31 May 2026].

(INTERPRETATION: the recommended ordering after establishing GOVERN is MAP → MEASURE → MANAGE, but NIST states functions may be performed in any order and the process should be iterative.)

### 3.5 Profiles (FACT, primary)
The framework defines three profile types: **use-case profiles** (e.g., a hiring or fair-housing profile), **temporal profiles** (Current Profile vs Target Profile, compared to reveal gaps), and **cross-sectoral profiles** (risks of models/applications used across sectors, e.g., large language models). NIST does not prescribe profile templates [Source: NIST, AI RMF 1.0, §6, Jan 2023, same URL, accessed 31 May 2026].

### 3.6 Appendices (FACT, primary)
- **Appendix A:** descriptions of AI Actor tasks (AI Design, Development, Deployment, Operation & Monitoring, TEVV, Human Factors, Domain Experts, AI Impact Assessment, Procurement, Governance & Oversight; plus third-party entities, end users, affected individuals/communities). "AI actor" follows the OECD definition.
- **Appendix B:** how AI risks differ from traditional software risks.
- **Appendix C:** AI risk management and human-AI interaction.
- **Appendix D:** attributes of the AI RMF.
[Source: NIST, AI RMF 1.0, Appendices A–D, Jan 2023, same URL, accessed 31 May 2026].

### 3.7 Companion resources (FACT, primary)
The AI RMF is supported by the **NIST AI RMF Playbook** (voluntary, suggested tactical actions), an **AI RMF Roadmap**, an **AI RMF Crosswalk**, an explainer video, and the **NIST Trustworthy and Responsible AI Resource Center (AIRC)** which hosts these materials. Playbook comments are reviewed semi-annually [Source: NIST, AI RMF 1.0, §5 and "Update Schedule and Versions", Jan 2023, same URL, accessed 31 May 2026; NIST, AI RMF programme page, accessed 31 May 2026, https://www.nist.gov/itl/ai-risk-management-framework].

---

## 4. WHAT IS CONTESTED, EVOLVING, OR UNVERIFIED

### 4.1 The Generative AI Profile — NIST AI 600-1 (FACT, primary)
Released **26 July 2024** as **NIST AI 600-1**, "Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile" (DOI 10.6028/NIST.AI.600-1). It is a **cross-sectoral profile** of AI RMF 1.0, developed in part to fulfil **Section 4.1(a)(i)(A) of Executive Order 14110**. It does not replace AI RMF 1.0; it extends it [Source: NIST, AI RMF programme page, 28 Apr 2026 state, https://www.nist.gov/itl/ai-risk-management-framework, accessed 31 May 2026; NIST AI 600-1 cover, July 2024, https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf, accessed 31 May 2026]. The initial public draft (29 April 2024) was formally withdrawn and superseded by the final July 2024 version [Source: NIST, NIST.AI.600-1 GenAI Profile initial public draft (withdrawn), withdrawal date 26 July 2024, https://airc.nist.gov/docs/NIST.AI.600-1.GenAI-Profile.ipd.pdf, accessed 31 May 2026].

**The 12 GenAI risk categories (FACT — from NIST AI 600-1 §2; verbatim labels corroborated across multiple independent reproductions):** CBRN Information or Capabilities; Confabulation; Dangerous, Violent, or Hateful Content; Data Privacy; Environmental Impacts; Harmful Bias or Homogenization; Human-AI Configuration; Information Integrity; Information Security; Intellectual Property; Obscene, Degrading, and/or Abusive Content; and Value Chain and Component Integration. *(Verify exact §2 wording against the 600-1 PDF before quoting — see §7.)*

### 4.2 Rescission of EO 14110 — status of the framework (FACT, primary, EVOLVING — flag prominently)
EO 14110 ("Safe, Secure, and Trustworthy Development and Use of Artificial Intelligence," 30 Oct 2023) was **rescinded on 20 January 2025** [Source: NIST, EO 14110 page, https://www.nist.gov/artificial-intelligence/executive-order-safe-secure-and-trustworthy-artificial-intelligence, accessed 31 May 2026]. It was replaced on **23 January 2025** by EO 14179, "Removing Barriers to American Leadership in Artificial Intelligence," which directs a review of actions taken pursuant to EO 14110 that may conflict with the new policy. NIST is named in many actions of "Winning the Race: America's AI Action Plan" (23 July 2025) [Source: NIST, "AI Congressional Mandates, Executive Orders and Actions," https://www.nist.gov/artificial-intelligence/ai-congressional-mandates-executive-orders-and-actions, accessed 31 May 2026].

**What this does and does not change (FACT + INTERPRETATION):**
- **AI RMF 1.0 (100-1) stands independent of the EO.** It was mandated by statute (P.L. 116-283), not by EO 14110, so the rescission does not negate it. As of 31 May 2026 it remains published, unchanged, on NIST's site.
- **The GenAI Profile (600-1) was tied to EO 14110** (its §4.1(a)(i)(A) authority). The rescission does not automatically withdraw it — it remains published — but it is within the scope of the standing review directive and **could** be amended or withdrawn. Treat its long-term status as open. (INTERPRETATION, supported by the NIST EO-actions page noting the review directive.)
- Both documents are voluntary tools; their practical industry use as benchmarks continues regardless of EO status.

### 4.3 Forthcoming NIST profile (FACT, primary)
On **7 April 2026**, NIST released a **concept note for an AI RMF Profile on Trustworthy AI in Critical Infrastructure** [Source: NIST, AI RMF programme page, https://www.nist.gov/itl/ai-risk-management-framework, accessed 31 May 2026]. Status: concept note (not a finalised profile) as of this report.

### 4.4 UNVERIFIED in this report (honest gaps)
- **Possible NIST organisational/terminology changes (2025):** Secondary reporting in 2025 described a renaming of the U.S. AI Safety Institute (to a "Center for AI Standards and Innovation") and changes to NIST AI terminology/agreements under the new administration. **COULD NOT CONFIRM from a primary NIST source within this research pass.** This is materially relevant because the RMF's vocabulary ("trustworthy," "fair," "safe") could in principle be affected by any terminology review. A curriculum author should verify current NIST naming and any RMF-terminology changes directly against nist.gov before teaching this point. Marked **UNVERIFIED**.
- **Exact verbatim §2 wording of the 12 GenAI risk categories:** corroborated across multiple reproductions and consistent, but not lifted line-by-line from the 600-1 PDF in this pass. Verify before quoting.

---

## 5. RELEVANCE TO AI GOVERNANCE EDUCATION

The AI RMF is the **dominant voluntary AI-governance vocabulary in the United States** and a natural teaching anchor for the "risk + trustworthiness" half of an AI-governance curriculum (where ISO/IEC 42001 anchors the "management system" half). Factual relationships:

- **ISO/IEC 42001 (CC-012):** Complementary, not competing. 42001 is a certifiable management-system standard (PDCA, Annex A controls, Statement of Applicability); the AI RMF is a voluntary, non-certifiable risk-management framework (four functions, no certification). NIST publishes an **official crosswalk** mapping AI RMF (GOVERN/MAP/MEASURE/MANAGE) to ISO/IEC 42001 clauses and controls [Source: NIST, *NIST AI RMF to ISO/IEC 42001 Crosswalk*, https://airc.nist.gov/docs/NIST_AI_RMF_to_ISO_IEC_42001_Crosswalk.pdf, accessed 31 May 2026]. A common teaching framing: 42001 = *what management system to build*; AI RMF = *how to reason about and measure the risk*.
- **ISO/IEC 22989 and the OECD AI Recommendation:** The AI RMF's definition of "AI system" derives from OECD (2019) and ISO/IEC 22989:2022 — the same lineage as ISO 42001's terminology base — giving the two frameworks a shared definitional root (FACT, primary).
- **EU AI Act:** The AI Act is binding law with risk *tiers* and mandatory obligations; the AI RMF is voluntary and risk-*process*-based. They are different instruments (one regulatory, one advisory) and are frequently taught as the law-vs-voluntary contrast (FACT/INTERPRETATION).
- **NIST's own family:** The AI RMF explicitly cross-references the NIST Cybersecurity Framework, the NIST Risk Management Framework, the NIST Privacy Framework, and NIST SP 1270 (bias) — useful for showing students how AI governance integrates with existing enterprise risk, security, and privacy programmes (FACT, primary).
- **Teaching caution:** Because the GenAI Profile is EO-linked and the broader federal posture shifted in 2025, the AI RMF is a good case study in *how AI governance instruments are politically and legally contingent* — but the core 100-1 framework should be taught as stable and statute-backed, distinct from the EO-dependent 600-1 profile.

---

## 6. SOURCE LEDGER

1. **NIST, AI RMF 1.0 (NIST AI 100-1), full text** — https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf — accessed 31 May 2026. *Authority: PRIMARY (the official published framework; verbatim text of all sections, functions, categories, subcategories, and appendices).*
2. **NIST, AI RMF 1.0 publication landing page** — https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-ai-rmf-10 — accessed 31 May 2026. *Authority: PRIMARY (issuing body; release date, DOI, recommended citation/author).*
3. **NIST, "AI Risk Management Framework" programme page** — https://www.nist.gov/itl/ai-risk-management-framework — accessed 31 May 2026. *Authority: PRIMARY (current programme status; GenAI Profile release; 7 Apr 2026 Critical Infrastructure concept note; Playbook/AIRC).*
4. **NIST, AI 600-1 Generative AI Profile, full text** — https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf — accessed 31 May 2026. *Authority: PRIMARY (the official GenAI Profile; cover, authors, July 2024 date).*
5. **NIST, AI 600-1 initial public draft (withdrawn)** — https://airc.nist.gov/docs/NIST.AI.600-1.GenAI-Profile.ipd.pdf — accessed 31 May 2026. *Authority: PRIMARY (withdrawal notice; draft→final supersession record).*
6. **NIST, EO 14110 page** — https://www.nist.gov/artificial-intelligence/executive-order-safe-secure-and-trustworthy-artificial-intelligence — accessed 31 May 2026. *Authority: PRIMARY (confirms EO 14110 rescission date, 20 Jan 2025).*
7. **NIST, "AI Congressional Mandates, Executive Orders and Actions"** — https://www.nist.gov/artificial-intelligence/ai-congressional-mandates-executive-orders-and-actions — accessed 31 May 2026. *Authority: PRIMARY (EO chain: 14110 rescinded; "Removing Barriers" 23 Jan 2025; "America's AI Action Plan" 23 Jul 2025).*
8. **NIST, NIST AI RMF → ISO/IEC 42001 Crosswalk** — https://airc.nist.gov/docs/NIST_AI_RMF_to_ISO_IEC_42001_Crosswalk.pdf — accessed 31 May 2026. *Authority: PRIMARY (NIST-published mapping; used for the 42001 relationship).*

*Secondary sources (used only to locate/corroborate, not as authority): multiple independent reproductions of the 600-1 12-category list (converging and consistent); law-firm analyses of the EO 14110 rescission. None relied upon for any factual claim except the corroboration of the 12-category labels, which trace to NIST AI 600-1 §2.*

---

## 7. TEACHING-SAFE CLAIMS LAYER

### (A) STABLE — safe for slides (unlikely to change)
- Official name and ID: **AI RMF 1.0 / NIST AI 100-1**, issued by **NIST (U.S. Dept. of Commerce)**, **January 2023** (released 26 Jan 2023).
- **Voluntary, non-certifiable** framework; mandated by the **National AI Initiative Act of 2020 (P.L. 116-283)** — statute-backed, not EO-dependent.
- **Four Core functions: GOVERN, MAP, MEASURE, MANAGE**; GOVERN is cross-cutting; functions contain categories and subcategories; actions are not a checklist.
- **Seven trustworthy-AI characteristics:** valid and reliable; safe; secure and resilient; accountable and transparent; explainable and interpretable; privacy-enhanced; fair – with harmful bias managed. (Valid & Reliable = base; Accountable & Transparent spans all.)
- **Three categories of AI bias:** systemic, computational and statistical, human-cognitive (NIST SP 1270).
- **Three profile types:** use-case, temporal (Current/Target), cross-sectoral.
- The AI RMF is **not** PDCA-structured (contrast with ISO 42001).
- A **NIST-published crosswalk** maps the AI RMF to ISO/IEC 42001.
- Category counts per function: **GOVERN 6, MAP 5, MEASURE 4, MANAGE 4** (per Tables 1–4).

### (B) VERSION-VOLATILE — refresh before each cohort (with the specific check)
- **"Current version is 1.0 / no 1.1 or 2.0 yet"** → CHECK: NIST AI RMF programme page (https://www.nist.gov/itl/ai-risk-management-framework) and the AIRC for any new generation or minor revision. NIST has signalled a community review no later than 2028.
- **GenAI Profile (600-1) status and its 12 categories** → CHECK: confirm 600-1 is still published/unwithdrawn and that the 12 §2 category labels are unchanged, directly against https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf. Its EO-14110 linkage makes its status genuinely contingent.
- **Federal executive-order context** → CHECK: the NIST EO-actions page for the current state (EO 14110 rescinded Jan 2025; "Removing Barriers" Jan 2025; "America's AI Action Plan" Jul 2025) — this landscape is moving and dates matter.
- **NIST organisational naming / AI-terminology** → CHECK (currently UNVERIFIED): verify current institute naming and whether any RMF terminology was revised, directly on nist.gov, before asserting anything on this point in class.
- **Forthcoming profiles** → CHECK: status of the Critical Infrastructure profile (concept note as of 7 Apr 2026) and any new sectoral profiles.
- **Any "X organisations use the AI RMF" adoption figure** → CHECK: require a named, dated primary source; adoption claims circulate widely without primary backing.

---

*End of CC-002 report. Pairs with CC-012 (ISO/IEC 42001:2023). Next stable Tier-1 targets in queue: CC-004 (OWASP Top 10 for LLM Applications + agentic), CC-005 (MITRE ATLAS), CC-024 (Model/System Cards), CC-025 (Datasheets for Datasets), CC-026 (AIBOM).*
