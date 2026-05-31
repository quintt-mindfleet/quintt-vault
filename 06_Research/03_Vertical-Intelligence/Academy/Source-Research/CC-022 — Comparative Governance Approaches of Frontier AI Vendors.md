# CC-022 — Comparative Governance Approaches of Frontier AI Vendors: A Verified, Primary-Source Evidence Report

## 0. CURRENCY STAMP

**Status as of Sunday, 31 May 2026.** This report compares the current published self-governance frameworks of four frontier AI vendors — Anthropic, OpenAI, Google DeepMind, and Microsoft — using each vendor's own primary publications. **This is a descriptive comparison, not an endorsement of any vendor or ranking of whose safety approach is "best," "strongest," or "most responsible."** All four frameworks are voluntary, self-published, and self-enforced. Identical analytical depth and identical skepticism are applied to every vendor, including Anthropic.

**Primary sources accessed Sunday 31 May 2026:**
- Anthropic Responsible Scaling Policy page and version archive (anthropic.com)
- OpenAI Preparedness Framework v2 (cdn.openai.com) and Frontier Governance Framework announcement (openai.com)
- Google DeepMind Frontier Safety Framework v3.1 PDF (storage.googleapis.com) and blog (deepmind.google)
- Microsoft Frontier Governance Framework v1 PDF and Responsible AI pages (microsoft.com)
- Seoul Frontier AI Safety Commitments (gov.uk); EU GPAI Code of Practice (europa.eu); NIST AI RMF (nist.gov)

**What would make this report STALE (HIGH probability within weeks):** Any vendor publishing a new framework version (Anthropic revised its RSP three times between February and May 2026 alone); any new model/system card (Anthropic's flagship moved from Opus 4.5 to 4.6 to 4.8 within roughly six months); any new governance commitment or regulatory filing. **Recommended refresh interval: 30 days, verified against each vendor's version-history page before every cohort.** Rationale: in the ~3 months before this report, Anthropic published RSP v3.0, v3.1, v3.2, and v3.3; DeepMind moved FSF from v3.0 to v3.1; and OpenAI published an entirely new Frontier Governance Framework. The version churn is faster than a semester — treat every version number below as perishable.

## TL;DR
- **As of 31 May 2026, all four vendors publish a voluntary, self-enforced frontier-safety/governance framework with no external regulator certifying compliance**, and they share a common architecture: capability thresholds → escalating safeguards → oversight bodies → public model/system documentation.
- **Current versions (date-stamped, volatile):** Anthropic **Responsible Scaling Policy v3.3** (eff. 26 May 2026); OpenAI **Preparedness Framework v2** (15 Apr 2025) *plus* a new **Frontier Governance Framework** (28 May 2026); Google DeepMind **Frontier Safety Framework v3.1** (17 Apr 2026); Microsoft **Frontier Governance Framework v1** (Feb 2025). **The briefing premise that Anthropic's RSP v3.0 of 24 Feb 2026 is current is OUTDATED — it has been superseded three times.**
- **The single greatest teaching risk is staleness**: cite each vendor's own current document with a date stamp, and present the comparison descriptively — not as an endorsement of any vendor, especially Anthropic given the delivery relationship.

## Key Findings
- The four frameworks converge structurally but differ in scope and maturity. Anthropic, OpenAI, and Google DeepMind operate detailed, frequently-revised, capability-threshold frameworks aimed at catastrophic/severe risks; Microsoft's frontier-specific framework (v1, Feb 2025) is comparatively static and sits within a broader Responsible AI program.
- Version volatility is the defining feature of this topic, concentrated in 2026. This is not background noise — it is the central fact a curriculum must convey.
- All four are voluntary self-commitments. External instruments they relate to (Seoul Commitments; EU GPAI Code of Practice; NIST AI RMF) are themselves largely voluntary; ISO/IEC 42001:2023 is the one certifiable standard among them.
- Independent critiques exist (notably of OpenAI's Preparedness Framework and of Anthropic's removal of its "pause" commitment) and are reported here even-handedly, traced to primary sources where possible.

## Details

### 1. AUTHORITATIVE IDENTIFICATION
All four are **voluntary, self-published commitments**. None is certified by an external regulator.

- **Anthropic — Responsible Scaling Policy (RSP), Version 3.3, effective 26 May 2026.** Supersedes v3.2 (29 Apr 2026), v3.1 (2 Apr 2026), and v3.0 (24 Feb 2026). [Source: Anthropic, "Anthropic's Responsible Scaling Policy," version page last updated 26 May 2026, https://www.anthropic.com/responsible-scaling-policy, accessed Sunday 31 May 2026]. **Accuracy note: the premise that v3.0 (24 Feb 2026) is current is OUTDATED — v3.0 has been superseded three times.**
- **OpenAI — Preparedness Framework, Version 2, last updated 15 April 2025**; plus a separate **Frontier Governance Framework, published 28 May 2026** (a regulatory-compliance document). [Source: OpenAI, "Preparedness Framework Version 2," 15 April 2025, https://cdn.openai.com/pdf/18a02b5d-6b67-4cec-ab64-68cdfbddebcd/preparedness-framework-v2.pdf; OpenAI, "OpenAI's Frontier Governance Framework," 28 May 2026, https://openai.com/index/openai-frontier-governance-framework/, accessed Sunday 31 May 2026].
- **Google DeepMind — Frontier Safety Framework (FSF), Version 3.1, published 17 April 2026.** Supersedes v3.0 (22 Sep 2025), v2.0 (4 Feb 2025), and v1.0 (May 2024). [Source: Google DeepMind, "Frontier Safety Framework Version 3.1," published 17 April 2026, https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf, accessed Sunday 31 May 2026].
- **Microsoft — Frontier Governance Framework, Version 1, February 2025** (current; no later version located). Microsoft also maintains the broader **Responsible AI Standard, Version 2 (June 2022)** and **Transparency Notes**. [Source: Microsoft, "Frontier Governance Framework," Version 1 (February 2025), https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/final/en-us/microsoft-brand/documents/Microsoft-Frontier-Governance-Framework.pdf, accessed Sunday 31 May 2026].

### 2. STRUCTURAL OVERVIEW
Across all four vendors, the self-governance architecture follows a common pattern, described neutrally:
1. **Capability thresholds** — pre-defined levels of dangerous capability (e.g., in CBRN, cybersecurity, autonomy/AI R&D) that, absent mitigation, the vendor judges could enable severe harm.
2. **Escalating safeguards** — security measures (to protect model weights) and deployment measures (to prevent misuse) that intensify as a model approaches or crosses a threshold.
3. **Governance/oversight bodies** — internal roles and committees that review evidence and approve or block development/deployment.
4. **Public documentation** — model cards / system cards / framework reports published around model releases.

Per the vendors' own framing, these frameworks address risks that are **not yet present** when the policy is written but could emerge rapidly as capabilities scale — what Anthropic calls a "living document" approach. The Seoul Frontier AI Safety Commitments (May 2024) catalysed the publication of such frameworks. Per METR's tally, "Currently, twelve companies have published frontier AI safety policies: Anthropic, OpenAI, Google DeepMind, Magic, Naver, Meta, G42, Cohere, Microsoft, Amazon, xAI, and NVIDIA," and "In May of 2024, sixteen companies agreed to do so as part of the Frontier AI Safety Commitments at the AI Seoul Summit, with an additional four companies joining since then." [Source: METR, "Common Elements of Frontier AI Safety Policies (December 2025 Update)," 9 December 2025, https://metr.org/blog/2025-12-09-common-elements-of-frontier-ai-safety-policies/, accessed Sunday 31 May 2026].

### 3. SUBSTANTIVE CONTENT (equal depth per vendor)

#### 3.1 Anthropic — Responsible Scaling Policy v3.3 (effective 26 May 2026)
*Fact (what the document says):* The RSP is described as Anthropic's voluntary framework for managing catastrophic risks. It is built on **AI Safety Levels (ASL)** — escalating sets of **Required Safeguards** (an ASL-3 Security Standard and ASL-3 Deployment Standard are currently operative). **Capability Thresholds** (e.g., CBRN weapons-related capabilities and AI R&D capability levels) trigger upgraded safeguards. Anthropic states it activated ASL-3 protections in May 2025. [Source: Anthropic RSP version page, 26 May 2026, accessed 31 May 2026].

The v3.0 rewrite (24 Feb 2026) introduced: a **Frontier Safety Roadmap** (public, gradable goals across Security, Alignment, Safeguards, and Policy — explicitly framed as non-binding goals, not hard commitments); and **Risk Reports** (published every 3–6 months, quantifying risk across deployed models, with content overlapping system cards, and external third-party review in defined high-risk cases). Governance roles include a **Responsible Scaling Officer (RSO)** and oversight by the Board and the **Long-Term Benefit Trust (LTBT)**. Subsequent updates: v3.1 (2 Apr 2026) clarified the AI R&D capability threshold definition; v3.2 (29 Apr 2026) gave the LTBT power to request external review of Risk Reports and to approve external reviewers; v3.3 (26 May 2026) revised the novel chemical/biological weapons production threshold and refined off-cycle update procedures. [Source: Anthropic RSP changelog, accessed 31 May 2026].

*Interpretation:* The v3.0 rewrite removed the earlier "hard" unilateral pause commitment, reframing some mitigations as "industry-wide recommendations" contingent on peer adoption — Anthropic's stated rationale being a collective-action problem. This is Anthropic's own characterisation; the RSP is a self-commitment with no external enforcement.

*System/model cards:* Anthropic publishes system cards (e.g., Claude Opus 4.5, November 2025; Claude Opus 4.6, February 2026) documenting capabilities, safety evaluations, and RSP-mandated assessments, and maintains a system-cards index. Its current flagship is Claude Opus 4.8. [Source: Anthropic, "Model system cards," https://www.anthropic.com/system-cards, accessed 31 May 2026].

#### 3.2 OpenAI — Preparedness Framework v2 (15 April 2025) + Frontier Governance Framework (28 May 2026)
*Fact:* The Preparedness Framework v2 tracks frontier capabilities that could create "severe harm," defined in the document as the death or grave injury of thousands of people or hundreds of billions of dollars of economic damage. It focuses on three **Tracked Categories**: Biological and Chemical capabilities; Cybersecurity capabilities; and AI Self-improvement. It defines **two capability thresholds — "High" and "Critical"**: systems reaching High capability must have safeguards sufficiently minimising risk before deployment; Critical capability also requires safeguards during development. It also defines **Research Categories** (areas under development, e.g., Long-range Autonomy, Autonomous Replication and Adaptation, Sandbagging, Undermining Safeguards, Nuclear/Radiological). **Persuasion was removed** as a tracked category in the April 2025 update and handled outside the framework. [Source: OpenAI, "Preparedness Framework Version 2," 15 April 2025, accessed 31 May 2026].

*Governance bodies:* The framework names a **Safety Advisory Group (SAG)**, **OpenAI Leadership (the CEO or a designee)**, and the **Safety and Security Committee (SSC)** of the Board. OpenAI produces **Capabilities Reports** and **Safeguards Reports**, reviewed by the SAG. The framework states that if another frontier developer releases a high-risk system without comparable safeguards, OpenAI "may adjust" its requirements (after stated verification steps). [Source: OpenAI Preparedness Framework v2, accessed 31 May 2026].

*Newer document:* On 28 May 2026 OpenAI published a separate **Frontier Governance Framework** mapping its practices to California's Transparency in Frontier AI Act and the EU AI Act's GPAI Code of Practice, covering cyber offense, CBRN, harmful manipulation, and loss of control. OpenAI states the Preparedness Framework "remains the foundation." [Source: OpenAI, "OpenAI's Frontier Governance Framework," 28 May 2026, accessed 31 May 2026].

*System cards:* OpenAI publishes system cards per frontier release (e.g., GPT-5.3-Codex System Card, 5 February 2026 — the first OpenAI launch treated as "High" capability in Cybersecurity). [Source: OpenAI, "GPT-5.3-Codex System Card," 5 February 2026, accessed 31 May 2026].

#### 3.3 Google DeepMind — Frontier Safety Framework v3.1 (17 April 2026)
*Fact:* The FSF is built around **Critical Capability Levels (CCLs)** — capability levels at which, absent mitigation, models may pose heightened risk of severe harm. v3.1 added **Tracked Capability Levels (TCLs)** — a lower threshold capturing "significant but not severe" harm — and **Alert Thresholds** set marginally earlier than CCLs. Risk domains covered: **CBRN, cybersecurity, harmful manipulation, and machine learning R&D, plus an exploratory approach to misalignment.** The v3.0 release (22 Sep 2025) introduced the Harmful Manipulation CCL and expanded internal-deployment safety-case reviews. [Source: Google DeepMind, "Frontier Safety Framework Version 3.1," 17 April 2026, accessed 31 May 2026].

*Mitigations & governance:* Two mitigation categories — **security mitigations** (preventing weight exfiltration) and **deployment mitigations** (countering misuse). For security levels, the FSF references RAND's report **"Securing AI Model Weights" (RRA2849-1)**; per METR's December 2025 summary of the frameworks, the RAND security levels are defined such that "SL2 is intended to 'thwart most professional opportunistic efforts,' SL3 to 'thwart cybercrime syndicates or insider threats,' SL4 to 'thwart most standard operations by leading cyber-capable institutions,' and SL5 to 'thwart most top-priority operations by the top cyber-capable institutions.'" DeepMind's FSF v3.1 specifies it is "referring to the security goals and principles in the RAND framework, rather than the benchmarks." [Sources: Google DeepMind FSF v3.1, https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf; METR, "Common Elements of Frontier AI Safety Policies (December 2025 Update)," 9 December 2025; both accessed 31 May 2026]. The framework uses **early-warning evaluations** and holistic risk assessments; oversight references the Google DeepMind AGI Safety Council and the Responsibility and Safety Council. [Source: FSF v3.1, accessed 31 May 2026].

*Model/FSF reports:* DeepMind publishes per-model FSF reports (e.g., the Gemini 3 Pro Frontier Safety Framework Report, November 2025), which document CCL evaluations. [Source: Google DeepMind, "Gemini 3 Pro Frontier Safety Framework Report," November 2025, accessed 31 May 2026].

#### 3.4 Microsoft — Frontier Governance Framework v1 (February 2025) + Responsible AI Standard v2
*Fact:* Microsoft's **Frontier Governance Framework v1** manages potential national-security and at-scale public-safety risks from increasingly capable models. It traces its origin to the May 2024 Seoul Frontier AI Safety Commitments. It tracks high-risk capabilities including **CBRN weapons** and **advanced autonomy**, and classifies capability at **Low / Medium / High / Critical** risk levels, with deeper assessment informing mitigations and deployment. Updates are reviewed by Microsoft's **Chief Responsible AI Officer**, and Microsoft commits to an explicit review every six months. Microsoft's own document states this is "the first version of a framework that we expect will be revised significantly over time." [Source: Microsoft, "Frontier Governance Framework," Version 1 (February 2025), accessed 31 May 2026].

*Broader governance:* The **Responsible AI Standard v2 (June 2022)** operationalises Microsoft's six AI principles (accountability, transparency, fairness, reliability & safety, privacy & security, inclusiveness) into requirements, including mandatory Impact Assessments, administered by the Office of Responsible AI. **Transparency Notes** (published since 2019) document capabilities/limitations of Microsoft AI building-block technologies; Microsoft also publishes a **Responsible AI Transparency Report**. [Source: Microsoft, "Microsoft's framework for building AI systems responsibly," 21 June 2022; Microsoft Responsible AI pages, accessed 31 May 2026].

*Model/system cards:* Microsoft's frontier-specific public documentation centres on the Frontier Governance Framework and Transparency Notes rather than the "system card" nomenclature used by the other three vendors. **The extent to which Microsoft publishes per-model frontier evaluation reports comparable to the others' system cards is PARTIALLY UNVERIFIED from its primary sources** and should be checked before teaching.

### 4. WHAT IS CONTESTED, EVOLVING, OR UNVERIFIED
- **Extreme volatility (central caveat).** Anthropic's RSP changed four times in roughly three months (v3.0 → v3.3, Feb–May 2026). DeepMind's FSF moved from v3.0 to v3.1 in seven months. OpenAI added a wholly new Frontier Governance Framework on 28 May 2026. **Any version number in this report may be outdated within weeks.**
- **All voluntary, self-enforced.** No external regulator certifies compliance with any of these four frameworks. The Seoul Commitments and the EU GPAI Code of Practice are themselves voluntary (the Code offers a "presumption of conformity," but signing is optional).
- **Anthropic's removed pause commitment.** The v3.0 rewrite dropped the earlier unilateral pause and reframed certain mitigations as industry-wide recommendations. Independent analysts (e.g., GovAI) noted this could prompt peers to lower commitments; this is interpretation, primary-sourced to Anthropic's own announcement that the RSP is a living document.
- **OpenAI's documented criticisms.** Independent commentary (Fortune, April 2025) and an arXiv affordance analysis (Coggins et al., 2025) argued the Preparedness Framework v2 "does not guarantee any AI risk mitigation practices" and that persuasion was downgraded. These are secondary analyses; the primary fact is that OpenAI's own document removed persuasion as a tracked category and states it "may adjust" requirements in response to competitors.
- **Microsoft frontier framework currency — UNVERIFIED beyond v1.** No Version 2 of Microsoft's Frontier Governance Framework could be located from a microsoft.com primary source as of 31 May 2026; v1 (February 2025) appears current. Microsoft committed to six-monthly review, so an update may be imminent — verify before teaching.
- **Version-numbering confusion.** Third-party trackers number DeepMind's FSF idiosyncratically (e.g., eto.tech labels the Feb 2025 update "v2.0"); DeepMind's own current PDF reads "Version 3.1." Always cite the vendor's own label.

### 5. RELEVANCE TO AI GOVERNANCE EDUCATION
For students, comparing these four frameworks illustrates the core dynamic of contemporary AI governance: **voluntary corporate self-governance operating ahead of (and alongside) external regulation.** Three teachable concepts:
1. **Capability-threshold logic** — the shared idea that escalating capabilities trigger escalating safeguards (ASL; High/Critical; CCL/TCL; Low/Medium/High/Critical).
2. **Transparency via documentation** — model/system cards and framework reports as the public-facing accountability mechanism.
3. **The voluntary-vs-mandatory boundary** — these are self-commitments, contrasted with binding law.

**Factual relationships to external frameworks (primary-sourced):**
- **Seoul Frontier AI Safety Commitments (AI Seoul Summit, 21–22 May 2024):** 16 companies committed. The verified roster includes **Amazon, Anthropic, Google, IBM, Microsoft, OpenAI, Meta, Samsung, Naver, xAI, Zhipu.ai, G42, the Technology Innovation Institute, Mistral AI, Cohere,** and **Inflection AI**. GOV.UK states signatories "undertake to develop and deploy their frontier AI models and systems responsibly… by publishing a safety framework focused on severe risks by the upcoming AI Summit in France." [Sources: GOV.UK, "Frontier AI Safety Commitments, AI Seoul Summit 2024," https://www.gov.uk/government/publications/frontier-ai-safety-commitments-ai-seoul-summit-2024/; corroborated by Computer Weekly, 21 May 2024; both accessed 31 May 2026].
- **EU AI Act GPAI Code of Practice (published 10 July 2025; GPAI obligations applied from 2 August 2025):** signatories of the full Code include **Amazon, Anthropic, Google, IBM, Microsoft, OpenAI, Mistral AI, Cohere, Aleph Alpha**; **xAI signed only the Safety and Security chapter**; **Meta declined**. The Safety & Security chapter applies only to GPAI models with systemic risk (>10^25 FLOP). [Source: European Commission, "The General-Purpose AI Code of Practice," accessed 31 May 2026].
- **NIST AI Risk Management Framework (AI RMF 1.0, published 26 January 2023; voluntary; Generative AI Profile NIST-AI-600-1 published 26 July 2024)** and **ISO/IEC 42001:2023 (first AI management-system standard, published December 2023, certifiable).** Microsoft states it contributed to ISO/IEC 42001 and achieved certification for Microsoft 365 Copilot in early 2025. [Source: NIST.gov; Microsoft OECD transparency report; both accessed 31 May 2026].

**This comparison is descriptive, not an endorsement of any vendor.**

### 6. SOURCE LEDGER (grouped by vendor; all accessed Sunday 31 May 2026)

**Anthropic (vendor primary publications):**
1. Anthropic, "Anthropic's Responsible Scaling Policy" (version archive & changelog), last updated 26 May 2026 — https://www.anthropic.com/responsible-scaling-policy — *vendor primary publication.*
2. Anthropic, "Responsible Scaling Policy Version 3.0" announcement, 24 Feb 2026 — https://www.anthropic.com/news/responsible-scaling-policy-v3 — *vendor primary publication.*
3. Anthropic, "Frontier Safety Roadmap" — https://www.anthropic.com/responsible-scaling-policy/roadmap — *vendor primary publication.*
4. Anthropic, "System Card: Claude Opus 4.5," Nov 2025 — https://www.anthropic.com/claude-opus-4-5-system-card — *vendor primary publication.*
5. Anthropic, "Model system cards" index — https://www.anthropic.com/system-cards — *vendor primary publication.*

**OpenAI (vendor primary publications):**
6. OpenAI, "Preparedness Framework Version 2," 15 Apr 2025 — https://cdn.openai.com/pdf/18a02b5d-6b67-4cec-ab64-68cdfbddebcd/preparedness-framework-v2.pdf — *vendor primary publication.*
7. OpenAI, "Our updated Preparedness Framework," 15 Apr 2025 — https://openai.com/index/updating-our-preparedness-framework/ — *vendor primary publication.*
8. OpenAI, "OpenAI's Frontier Governance Framework," 28 May 2026 — https://openai.com/index/openai-frontier-governance-framework/ — *vendor primary publication.*
9. OpenAI, "GPT-5.3-Codex System Card," 5 Feb 2026 — https://cdn.openai.com/pdf/23eca107-a9b1-4d2c-b156-7deb4fbc697c/GPT-5-3-Codex-System-Card-02.pdf — *vendor primary publication.*

**Google DeepMind (vendor primary publications):**
10. Google DeepMind, "Frontier Safety Framework Version 3.1," 17 Apr 2026 — https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/strengthening-our-frontier-safety-framework/frontier-safety-framework_3-1.pdf — *vendor primary publication.*
11. Google DeepMind, "Google DeepMind strengthens the Frontier Safety Framework" blog — https://deepmind.google/blog/strengthening-our-frontier-safety-framework/ — *vendor primary publication.*
12. Google DeepMind, "Gemini 3 Pro Frontier Safety Framework Report," Nov 2025 — https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_fsf_report.pdf — *vendor primary publication.*

**Microsoft (vendor primary publications):**
13. Microsoft, "Frontier Governance Framework," Version 1 (Feb 2025) — https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/final/en-us/microsoft-brand/documents/Microsoft-Frontier-Governance-Framework.pdf — *vendor primary publication.*
14. Microsoft, "Microsoft's framework for building AI systems responsibly" (Responsible AI Standard v2), 21 Jun 2022 — https://blogs.microsoft.com/on-the-issues/2022/06/21/microsofts-framework-for-building-ai-systems-responsibly/ — *vendor primary publication.*
15. Microsoft, "Responsible AI Principles and Approach" — https://www.microsoft.com/en-us/ai/principles-and-approach — *vendor primary publication.*

**External frameworks / multi-party commitments:**
16. GOV.UK, "Frontier AI Safety Commitments, AI Seoul Summit 2024" — https://www.gov.uk/government/publications/frontier-ai-safety-commitments-ai-seoul-summit-2024 — *multi-party commitment (UK/ROK governments).*
17. European Commission, "The General-Purpose AI Code of Practice" — https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai — *external regulatory instrument (EU).*
18. NIST, "AI Risk Management Framework" — https://www.nist.gov/itl/ai-risk-management-framework — *external framework (US government).*
19. METR, "Common Elements of Frontier AI Safety Policies (December 2025 Update)," 9 Dec 2025 — https://metr.org/blog/2025-12-09-common-elements-of-frontier-ai-safety-policies/ — *independent third-party analysis (used to locate/cross-check primary sources, not as the basis for any single-vendor policy claim).*

### 7. TEACHING-SAFE CLAIMS LAYER

**(A) STABLE facts (safe for slides):**
- Each of the four vendors publishes a voluntary frontier-safety/governance framework.
- The common architecture is: capability thresholds → escalating safeguards → oversight bodies → public documentation (model/system cards).
- Framework names: Anthropic = **Responsible Scaling Policy (RSP)**; OpenAI = **Preparedness Framework** (plus a **Frontier Governance Framework**); Google DeepMind = **Frontier Safety Framework (FSF)**; Microsoft = **Frontier Governance Framework** (plus the **Responsible AI Standard**).
- All four are voluntary self-commitments; none is certified by an external regulator.
- Anthropic, OpenAI, Google, and Microsoft all signed the Seoul Frontier AI Safety Commitments (May 2024) and the full EU GPAI Code of Practice (2025).

**(B) VERSION-VOLATILE facts (refresh before EVERY cohort — check the vendor URL):**
- Anthropic RSP current version & date → https://www.anthropic.com/responsible-scaling-policy (was v3.3, 26 May 2026)
- OpenAI Preparedness Framework + Frontier Governance Framework versions → https://openai.com/safety/ (Preparedness was v2, 15 Apr 2025; FGF published 28 May 2026)
- Google DeepMind FSF version & date → https://deepmind.google/blog/strengthening-our-frontier-safety-framework/ (was v3.1, 17 Apr 2026)
- Microsoft Frontier Governance Framework version → the microsoft.com PDF (was v1, Feb 2025)
- Latest model/system card for each vendor; specific thresholds/risk categories (these change with each framework revision).

**(C) WHAT AN INSTITUTIONAL DECISION-MAKER MIGHT CHALLENGE:**
The two biggest risks are (1) **citing a stale version number** — e.g., presenting Anthropic RSP v3.0 as current when it was superseded three times within three months, or presenting DeepMind FSF v3.0 instead of v3.1; and (2) **appearing to favour one vendor**, especially Anthropic, given that this curriculum is delivered through a relationship involving Anthropic's Claude. **Defensible, vendor-neutral phrasing:** *"As of [date], per [vendor]'s own published framework version [X]…"* — always date-stamp, always cite the vendor's own document, apply identical depth and identical skepticism to all four (including noting that all four are voluntary and self-enforced), and explicitly state that the comparison is descriptive and not an endorsement.

## Recommendations
1. **Before each cohort (mandatory, ~30-day cadence):** Re-verify all four version numbers/dates against the vendor URLs in §7(B). Treat §1 as a checklist. Benchmark that changes the cadence: if any vendor ships ≥2 revisions in a single month (as Anthropic did April 2026), shorten the refresh to weekly during that window.
2. **Teach the volatility itself as content.** Use the Anthropic v3.0→v3.3 sequence and OpenAI's two-document split (Preparedness Framework + Frontier Governance Framework) as the worked example of why self-governance is a moving target.
3. **Lock the stable layer (§7A) into slides; keep the volatile layer (§7B) on a single "last verified on [date]" reference slide** so a stale number is corrected in one place, not many.
4. **Resolve the Microsoft gap before relying on it:** confirm whether a Frontier Governance Framework v2 has appeared (six-monthly review was promised) and whether Microsoft publishes per-model frontier evaluation reports. If unconfirmed, teach it as "UNVERIFIED / v1 Feb 2025 current."
5. **Apply the §7(C) neutral phrasing rule everywhere.** Never use comparative superlatives about safety. If a vendor's own document uses such language (e.g., a system card calling a model "best-aligned"), attribute it explicitly as the vendor's own claim, not the curriculum's judgment.

## Caveats
- **Perishability:** every version number, date, and "current flagship model" statement here is accurate only as of 31 May 2026 and is expected to age within weeks.
- **Fact vs interpretation:** statements introduced as "*Fact*" reflect what a vendor's own document says; statements introduced as "*Interpretation*" or attributed to analysts (GovAI, METR, Fortune, Coggins et al.) are characterisations, not vendor commitments.
- **Microsoft asymmetry:** Microsoft's frontier-specific documentation is less granular and less frequently updated than the other three; this is a factual observation about document scope, not a judgment about safety quality.
- **No verification of real-world compliance:** these frameworks describe what vendors say they will do. This report does not — and from public primary sources cannot — verify operational adherence; all four are self-enforced with no external regulator certifying compliance.
- **Even-handedness:** identical analytical depth and skepticism were applied to all four vendors, including Anthropic. The comparison is descriptive and is not an endorsement or ranking of any vendor.