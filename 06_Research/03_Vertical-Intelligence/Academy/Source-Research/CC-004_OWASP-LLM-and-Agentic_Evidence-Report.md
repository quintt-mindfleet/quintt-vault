---
title: "Source Report — OWASP Top 10 for LLM Applications (2025) + Agentic Applications (2026)"
doc_kind: "research-source"
agent_scope: "internal-exclude"
source_for_chapter: "CC-004 / 1.2.2 OWASP-Top-10-Agentic-Applications"
classification: "internal"
currency_stamp: "2026-05-31"
stale_if:
  - "OWASP releases a new LLM Top 10 edition or re-orders/renames any LLM01–LLM10 entry"
  - "OWASP revises the Agentic Top 10 or its ASI01–ASI10 entries, or moves taxonomy past v1.1"
  - "OWASP project restructures its document portfolio or renaming"
refresh_interval: "3–4 months; check genai.owasp.org before each cohort"
owner: "Founder"
version: "v1.0"
last_updated: "2026-05-31"
tags:
  - research-source
  - internal-exclude
  - owasp
  - llm-security
  - agentic-security
related:
  - "[[CC-002_NIST-AI-RMF-1.0_Evidence-Report]]"
  - "[[CC-005_MITRE-ATLAS_Evidence-Report]]"
  - "[[CC-012_ISO-IEC-42001-2023_Evidence-Report]]"
---

# Verified Primary-Source Evidence Report: OWASP Top 10 for LLM Applications (2025) & OWASP Top 10 for Agentic Applications (2026)

*Subject block CC-004. Companion to CC-012 (ISO/IEC 42001) and CC-002 (NIST AI RMF). Prepared as a canonical curriculum source document — accuracy is non-negotiable. Two related-but-distinct OWASP documents are covered, kept clearly separate per the CC-004 brief.*

---

## 0. CURRENCY STAMP

Status as of **Sunday, 31 May 2026**.

Two current OWASP documents are in scope, plus their superseded/companion materials:
1. **OWASP Top 10 for LLM Applications — "Version 2025" (v2.0)**, released **18 November 2024**. Current.
2. **OWASP Top 10 for Agentic Applications — "2026" edition**, released **9–10 December 2025**. Current. (First-of-its-kind; not present when CC-004 was originally scoped.)

Both are **final, published** documents (not drafts). The earlier LLM edition (2023/24) is superseded but still hosted by OWASP for reference. The companion "Agentic AI Threats & Mitigations" taxonomy is at **v1.1** (synchronised with the Agentic Top 10).

**Primary sources accessed 31 May 2026:**
- OWASP Top 10 for LLM Applications 2025, official PDF — https://owasp.org/www-project-top-10-for-large-language-model-applications/assets/PDF/OWASP-Top-10-for-LLMs-v2025.pdf
- OWASP project landing page — https://owasp.org/www-project-top-10-for-large-language-model-applications/
- OWASP GenAI Security Project, official announcement of the Agentic Top 10 (full ASI list) — https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/
- OWASP GenAI Security Project press release — https://genai.owasp.org/2025/12/09/owasp-genai-security-project-releases-top-10-risks-and-mitigations-for-agentic-ai-security/
- OWASP GenAI Security Project home and resources index — https://genai.owasp.org/ and https://genai.owasp.org/resources/

**This report becomes STALE if:** (a) OWASP releases a new LLM Top 10 edition (a "2026/27" list) or re-orders/renames any LLM01–LLM10 entry; (b) OWASP revises the Agentic Top 10 or its ASI01–ASI10 entries, or moves the taxonomy past v1.1; (c) the project restructures its document portfolio or renaming. OWASP iterates **fast** (the LLM list went 1.0 → 1.1 → 2025 inside ~15 months). **Recommended refresh interval: every 3–4 months**, with a check of genai.owasp.org before each cohort.

---

## 1. AUTHORITATIVE IDENTIFICATION

**Issuing body (FACT, primary):** The **OWASP Foundation, Inc.**, through the **OWASP GenAI Security Project** (genai.owasp.org), formerly known as the "OWASP Top 10 for Large Language Model Applications" project [Source: OWASP, OWASP Top 10 for LLM Applications 2025, footer/branding, 18 Nov 2024, https://owasp.org/www-project-top-10-for-large-language-model-applications/assets/PDF/OWASP-Top-10-for-LLMs-v2025.pdf, accessed 31 May 2026]. (INTERPRETATION: OWASP is a not-for-profit, community-driven open-source foundation. These are **community-consensus documents**, not formal standards-development-organisation standards and not law. Their authority is de-facto/industry-adoption, not regulatory.)

**Legal status / licence (FACT, primary):** Voluntary guidance, **licensed under Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0)** — free to copy, redistribute, and adapt (including commercially) with attribution and share-alike [Source: OWASP, OWASP Top 10 for LLM Applications 2025, "License and Usage", 18 Nov 2024, same PDF, accessed 31 May 2026]. This licence is materially useful for curriculum: the lists may be reproduced and built upon with attribution. Not certifiable; no conformity-assessment scheme.

### Document 1 — OWASP Top 10 for LLM Applications
- **Exact title:** "OWASP Top 10 for LLM Applications 2025" (cover marks it "Version 2025", document version "v2.0") [Source: OWASP, same PDF, cover, 18 Nov 2024, accessed 31 May 2026].
- **Revision history (FACT, primary, verbatim from the PDF):** v1.0 released **2023-08-01**; v1.1 released **2023-10-16**; "Version 2025" released **2024-11-18** [Source: OWASP, same PDF, "Revision History", accessed 31 May 2026].
- **Project leadership (FACT, primary):** Steve Wilson (Project Lead); Ads Dawson (Technical Lead & Vulnerability Entries Lead) [Source: OWASP, same PDF, "Letter from the Project Leads", accessed 31 May 2026].

### Document 2 — OWASP Top 10 for Agentic Applications
- **Exact title:** "OWASP Top 10 for Agentic Applications" (also styled "OWASP Top 10 for Agentic AI Applications"), edition labelled **"2026"** [Source: OWASP GenAI Security Project, Agentic Top 10 announcement, 9 Dec 2025, https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/, accessed 31 May 2026].
- **Release date (FACT, primary):** announcement dated **9 December 2025**; press release dated **10 December 2025**; launched at the London Agentic Security Summit [Source: OWASP GenAI Security Project press release, 10 Dec 2025, https://genai.owasp.org/2025/12/09/owasp-genai-security-project-releases-top-10-risks-and-mitigations-for-agentic-ai-security/, accessed 31 May 2026].
- **Leadership (FACT, primary):** John Sotiropoulos (Agentic Top 10 Chair, OWASP GenAI Security Project Board Member & Agentic Security Initiative co-lead); Keren Katz and Ron F. Del Rosario (Co-Leads) [Source: OWASP GenAI Security Project, Agentic Top 10 announcement, 9 Dec 2025, same URL, accessed 31 May 2026].
- **Review (FACT, primary):** evaluated by a "Distinguished Expert Review Board" whose members include NIST's Apostol Vassilev, Cisco/CAMLIS's Hyrum Anderson, the Alan Turing Institute's Vasilios Mavroudis and Josh Collier, Oracle Cloud's Egor Pushkin, Microsoft AI Red Team's Peter Bryan and Dan Jones, AWS's Matt Saner, and Zenity's Michael Bargury [Source: OWASP GenAI Security Project, Agentic Top 10 announcement, 9 Dec 2025, same URL, accessed 31 May 2026].

**Supersession (FACT, primary):** For the LLM list, "Version 2025" supersedes the 2023/24 editions; OWASP still hosts both ("LLM Top 10 for 2025" and "LLM Top 10 for 2023/24") [Source: OWASP GenAI navigation, accessed 31 May 2026, same announcement URL]. The Agentic Top 10 is a first edition and supersedes nothing.

---

## 2. STRUCTURAL OVERVIEW

**What both lists are (FACT/INTERPRETATION):** community-voted, ranked enumerations of the most critical security risks for a class of system — LLM applications in one case, agentic (autonomous, tool-using, multi-agent) applications in the other. They play, for AI, the role the classic OWASP Top 10 for Web Applications has played for web security: a pragmatic baseline for threat modelling, mitigation prioritisation, and communication with executives/auditors. Each entry follows a consistent template — Description, Common Examples/Types, Prevention and Mitigation Strategies, Example Attack Scenarios, Reference Links, and Related Frameworks and Taxonomies [Source: OWASP, OWASP Top 10 for LLM Applications 2025, per-entry structure, 18 Nov 2024, same PDF, accessed 31 May 2026].

**Problem they exist to solve (FACT, primary — paraphrased):** As LLMs and then autonomous agents have been embedded across industries, developers and security professionals keep discovering new vulnerability classes; the lists exist to "make application security visible" so organisations can make informed risk decisions specific to LLM/agentic systems, rather than re-using web-app threat models that were never designed for these systems [Source: OWASP, OWASP Top 10 for LLM Applications 2025, "Letter from the Project Leads"; OWASP GenAI project mission, 18 Nov 2024 / accessed 31 May 2026, same sources].

**Critical distinction between the two (FACT/INTERPRETATION — this is the CC-004 disambiguation requirement):** The **LLM Top 10** addresses risks in applications that *use* an LLM (prompt handling, output handling, training-data/supply-chain integrity, information disclosure). The **Agentic Top 10** addresses risks that arise specifically from *agency* — autonomy, tool/function invocation, memory/state persistence, and multi-agent coordination. The bridge concept is **Excessive Agency (LLM06:2025)**, which the project explicitly says it chose to "go deeper" on via the Agentic work [Source: OWASP GenAI Security Project, Agentic Top 10 announcement, 9 Dec 2025, same URL, accessed 31 May 2026]. They are **distinct documents that map to each other**, not versions of one another.

---

## 3. SUBSTANTIVE CONTENT

All entry titles below are stated verbatim (they are canonical nomenclature, CC BY-SA-licensed); descriptions are paraphrased.

### 3.1 OWASP Top 10 for LLM Applications 2025 — the ten entries (FACT, primary, verbatim titles)
[Source for the full list and all descriptions: OWASP, OWASP Top 10 for LLM Applications 2025, 18 Nov 2024, https://owasp.org/www-project-top-10-for-large-language-model-applications/assets/PDF/OWASP-Top-10-for-LLMs-v2025.pdf, accessed 31 May 2026.]

- **LLM01:2025 Prompt Injection** — user (or external/indirect) input alters the model's behaviour or output in unintended ways, including bypassing safety measures; covers direct, indirect, and multimodal injection. The PDF distinguishes prompt injection (manipulating responses via input) from jailbreaking (a form of injection that makes the model disregard safety protocols entirely).
- **LLM02:2025 Sensitive Information Disclosure** — exposure of PII, credentials, proprietary algorithms, or confidential business data through model outputs; mitigations include data sanitisation, access control, federated learning, differential privacy.
- **LLM03:2025 Supply Chain** — vulnerabilities in third-party models, datasets, fine-tuning artefacts (e.g., LoRA adapters), and deployment platforms; covers model provenance, licensing risk, on-device model risk. Recommends SBOM/AI-BOM (e.g., OWASP CycloneDX) — *direct tie to CC-026 (AIBOM)*.
- **LLM04: Data and Model Poisoning** — manipulation of pre-training, fine-tuning, or embedding data to introduce backdoors, bias, or "sleeper-agent" behaviour; an integrity attack. *(Note: the PDF labels this entry "LLM04:" without the ":2025" suffix used on the others — a formatting inconsistency in the source, not a separate item.)*
- **LLM05:2025 Improper Output Handling** — insufficient validation/sanitisation/encoding of LLM outputs before they pass downstream, enabling XSS, CSRF, SSRF, SQL injection, privilege escalation, or remote code execution. (Distinct from "Overreliance," which concerns over-dependence on output accuracy.)
- **LLM06:2025 Excessive Agency** — damaging actions enabled by excessive functionality, excessive permissions, or excessive autonomy granted to an LLM/agent; the entry the Agentic Top 10 extends.
- **LLM07:2025 System Prompt Leakage** — exposure of system-prompt contents that were wrongly assumed to be secret/isolated; a new 2025 entry driven by real-world exploits.
- **LLM08:2025 Vector and Embedding Weaknesses** — vulnerabilities in RAG and embedding-based methods (embedding poisoning, malicious data injection); a new 2025 entry.
- **LLM09:2025 Misinformation** — credible-sounding but false output (hallucination/confabulation, training bias), compounded by overreliance.
- **LLM10:2025 Unbounded Consumption** — resource-exhaustion and unexpected-cost risks; expands what was previously "Denial of Service" in the 2023 list.

**What changed from 2023 → 2025 (FACT, primary):** Unbounded Consumption broadens the former Denial-of-Service entry; Vector and Embedding Weaknesses (RAG) and System Prompt Leakage are new; Excessive Agency was expanded for agentic architectures [Source: OWASP, OWASP Top 10 for LLM Applications 2025, "What's New in the 2025 Top 10", 18 Nov 2024, same PDF, accessed 31 May 2026].

### 3.2 OWASP Top 10 for Agentic Applications (2026) — the ten entries (FACT, primary, verbatim titles + the named example incident OWASP attaches to each)
[Source for the full ASI list: OWASP GenAI Security Project, Agentic Top 10 announcement (authored by Agentic Top 10 Chair John Sotiropoulos), 9 Dec 2025, https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/, accessed 31 May 2026.]

- **ASI01 – Agent Goal Hijack** (example incident cited: EchoLeak)
- **ASI02 – Tool Misuse** (example: Amazon Q)
- **ASI03 – Identity & Privilege Abuse**
- **ASI04 – Agentic Supply Chain Vulnerabilities** (example: GitHub MCP exploit)
- **ASI05 – Unexpected Code Execution** (example: AutoGPT RCE)
- **ASI06 – Memory & Context Poisoning** (example: Gemini Memory Attack)
- **ASI07 – Insecure Inter-Agent Communication**
- **ASI08 – Cascading Failures**
- **ASI09 – Human-Agent Trust Exploitation**
- **ASI10 – Rogue Agents** (example: Replit meltdown)

(INTERPRETATION: the "ASI" prefix denotes the Agentic Security Initiative. The example incidents are OWASP's own illustrative attributions; treat the incident names as OWASP's labelling, and verify specifics against the full published Agentic Top 10 document before teaching them as case studies — see §4.)

### 3.3 The wider Agentic portfolio (FACT, primary)
The Agentic Top 10 sits inside a portfolio from the Agentic Security Initiative, released from **February 2025** onward: the **Agentic AI Threats & Mitigations** taxonomy (described by OWASP as "the first of its kind," now v1.1); an **Agentic Threat Modelling Guide**; **A Practical Guide to Securing Agentic Applications**; **The State of Agentic Security and Governance 1.0**; **The Agentic Security Solutions Landscape**; the **FinBot Capture-The-Flag** reference application; and work on **MCP** (Model Context Protocol) security and **Agentic Identity** [Source: OWASP GenAI Security Project, Agentic Top 10 announcement and press release, 9–10 Dec 2025, same URLs, accessed 31 May 2026]. The project also references an **AI Vulnerability Scoring Standard (AI-VSS)** it co-leads.

---

## 4. WHAT IS CONTESTED, EVOLVING, OR UNVERIFIED

- **Velocity is the main risk to currency.** OWASP versions these documents on a roughly annual cadence and uses a year-label that *leads* the release date (the "2025" LLM list shipped Nov 2024; the "2026" Agentic list shipped Dec 2025). A new LLM edition is plausible within the report's refresh window. Treat all version/year claims as volatile (see §7).
- **Agentic Top 10 entry detail (PARTIAL VERIFICATION).** The ASI01–ASI10 **titles and example incidents** are confirmed verbatim from the official OWASP announcement authored by the Agentic Top 10 Chair. The **full descriptions, mitigations, and ordering rationale** were not read from the full published Agentic Top 10 document in this pass. Mark the per-entry detail **to be verified against the full document** before building assessable material on it.
- **Example-incident attributions (CAUTION).** OWASP attaches named real-world incidents (EchoLeak, Amazon Q, AutoGPT RCE, Gemini Memory Attack, Replit meltdown, GitHub MCP exploit) to ASI entries. These are OWASP's illustrative attributions; for teaching, present them as "OWASP cites …" and verify the underlying incident facts independently before asserting them.
- **Not a standard, not law (recurring caution).** Unlike ISO/IEC 42001 (CC-012), these are community documents with no certification and no legal force. Teach them as the de-facto control/threat baseline, not as a compliance obligation.
- **No primary item is fabricated here.** Where detail was unavailable, it is flagged rather than filled.

---

## 5. RELEVANCE TO AI GOVERNANCE EDUCATION

The OWASP lists are the **threat-and-control layer** of an AI-governance curriculum — the concrete "what can go wrong and how to mitigate it" that sits beneath the management-system and risk-framework layers. Factual relationships:

- **NIST AI RMF (CC-002):** The OWASP entries cross-reference NIST work directly — e.g., LLM04 (Data and Model Poisoning) references the NIST AI RMF, and prompt-injection references NIST's *Adversarial Machine Learning: A Taxonomy and Terminology* (FACT, primary, from the PDF's Related Frameworks sections). NIST RMF = how to *govern/measure/manage* risk; OWASP = the *specific risk catalogue* to feed into MAP/MEASURE.
- **MITRE ATLAS (CC-005):** Each LLM Top 10 entry maps to MITRE ATLAS technique IDs (e.g., prompt injection → AML.T0051.000 / .001; jailbreak → AML.T0054; model extraction → AML.T0024.002) [Source: OWASP, OWASP Top 10 for LLM Applications 2025, "Related Frameworks and Taxonomies" sections, 18 Nov 2024, same PDF, accessed 31 May 2026]. This makes OWASP↔ATLAS a natural paired teaching unit: OWASP gives the prioritised top-risk view; ATLAS gives the full adversarial tactic/technique matrix.
- **ISO/IEC 42001 (CC-012):** ISO 42001 Annex A lifecycle controls for AI systems are framed at the management level; the OWASP lists supply the concrete technical threats those controls must address. A common teaching framing: 42001 = *governance/management*; OWASP = *the engineering threat model the controls are tested against*.
- **AIBOM / SBOM (CC-026):** LLM03 (Supply Chain) and LLM04 explicitly recommend SBOM/AI-BOM/ML-BOM via OWASP CycloneDX — a direct bridge to the CC-026 research.
- **Teaching value of the two-document split:** the LLM→Agentic progression is itself a governance lesson — it shows how the threat surface expands as systems gain autonomy, and why Excessive Agency (a single LLM-list entry) had to grow into a ten-item agentic framework. Useful for teaching *why* agentic deployments need governance beyond standard LLM controls.

---

## 6. SOURCE LEDGER

1. **OWASP, OWASP Top 10 for LLM Applications 2025 (official PDF, "Version 2025"/v2.0)** — https://owasp.org/www-project-top-10-for-large-language-model-applications/assets/PDF/OWASP-Top-10-for-LLMs-v2025.pdf — accessed 31 May 2026. *Authority: PRIMARY (the official published document; verbatim revision history, licence, project leads, and all ten entries with descriptions, mitigations, scenarios, and framework mappings).*
2. **OWASP, project landing page** — https://owasp.org/www-project-top-10-for-large-language-model-applications/ — accessed 31 May 2026. *Authority: PRIMARY (OWASP Foundation project page).*
3. **OWASP GenAI Security Project, Agentic Top 10 announcement (John Sotiropoulos)** — https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/ — accessed 31 May 2026. *Authority: PRIMARY (project's own announcement; full ASI01–ASI10 list, leadership, review board, portfolio, release date).*
4. **OWASP GenAI Security Project, Agentic Top 10 press release** — https://genai.owasp.org/2025/12/09/owasp-genai-security-project-releases-top-10-risks-and-mitigations-for-agentic-ai-security/ — accessed 31 May 2026. *Authority: PRIMARY (release date, portfolio, expert-review composition).*
5. **OWASP GenAI Security Project, home and resources index** — https://genai.owasp.org/ and https://genai.owasp.org/resources/ — accessed 31 May 2026. *Authority: PRIMARY (project structure; both live LLM editions; agentic resource portfolio).*

*Secondary sources (used only to locate primary material; not relied on for any factual claim): vendor explainers (Modulos, Lasso, DeepTeam, secops.group). The 2025 LLM list and the 2026 Agentic list are cited entirely from OWASP primary sources above.*

---

## 7. TEACHING-SAFE CLAIMS LAYER

### (A) STABLE — safe for slides (unlikely to change)
- Issuing body: the **OWASP Foundation**, via the **OWASP GenAI Security Project** (formerly the OWASP Top 10 for LLM Applications project).
- Both lists are **voluntary, CC BY-SA 4.0**, community-consensus documents — not standards, not law, not certifiable. (May be reproduced/adapted with attribution.)
- There are **two distinct documents**: the **LLM Top 10** (LLM01–LLM10) for LLM applications, and the **Agentic Top 10** (ASI01–ASI10) for autonomous/agentic applications. **Excessive Agency (LLM06)** is the conceptual bridge.
- The LLM Top 10 entry **structure** (Description / Examples / Mitigations / Attack Scenarios / Reference Links / Related Frameworks) is stable across editions.
- The lists **map to MITRE ATLAS and reference the NIST AI RMF**, and recommend **SBOM/AI-BOM** for supply-chain risk.
- OWASP first published an LLM Top 10 in **2023**; it is now the de-facto AI-security baseline.

### (B) VERSION-VOLATILE — refresh before each cohort (with the specific check)
- **Current LLM edition = "2025" (v2.0), released 18 Nov 2024** → CHECK: https://genai.owasp.org/llm-top-10/ for a newer edition before each cohort. The year label leads the release date — do not assume "2025" means published in 2025.
- **The exact LLM01–LLM10 titles and ordering** → CHECK: against the current official PDF; entries get renamed/re-ranked between editions (e.g., "Denial of Service" → "Unbounded Consumption").
- **Current Agentic edition = "2026", released Dec 2025** → CHECK: genai.owasp.org for any revision; confirm the ASI01–ASI10 titles against the full published document (only titles + example incidents are verified in this report; full per-entry detail is not).
- **Agentic AI Threats & Mitigations taxonomy version (currently v1.1)** → CHECK: confirm current version, as it is synchronised with and updated alongside the Top 10.
- **Example-incident attributions (EchoLeak, Amazon Q, AutoGPT RCE, Gemini Memory Attack, Replit meltdown, GitHub MCP exploit)** → CHECK: present as "OWASP cites…" and verify the incident facts independently before teaching them as case studies.
- **MITRE ATLAS technique IDs cited in the LLM list** (e.g., AML.T0051.000) → CHECK: ATLAS is itself a living knowledge base (see CC-005); confirm IDs are current before reproducing them.
- **Portfolio/product names** (FinBot CTF, AI-VSS, Solutions Landscape, etc.) → CHECK: the project adds/renames resources frequently; verify on genai.owasp.org/resources before citing.

---

*End of CC-004 report. Pairs with CC-002 (NIST AI RMF) and CC-012 (ISO/IEC 42001); ties forward to CC-005 (MITRE ATLAS) and CC-026 (AIBOM). Remaining stable Tier-1 targets: CC-005 (MITRE ATLAS), CC-024 (Model/System Cards), CC-025 (Datasheets for Datasets), CC-026 (AIBOM — expected to return as an emerging-area landscape rather than a settled standard).*
