---
title: "Source Report — MITRE ATLAS (Adversarial Threat Landscape for AI Systems)"
doc_kind: "research-source"
agent_scope: "internal-exclude"
source_for_chapter: "CC-005 / 1.2.3 MITRE-ATLAS-Adversarial-Threat-Landscape"
classification: "internal"
currency_stamp: "2026-05-31"
stale_if:
  - "New ATLAS data release changes tactic/technique/sub-technique/case-study counts"
  - "In-progress ML→AI terminology rename of tactics/techniques completes or changes IDs"
  - "New agent/LLM tactics or techniques are formally added"
  - "Tooling (Navigator, Arsenal, AI Risk Database) renamed or restructured"
refresh_interval: "2–3 months; always verify counts against atlas-data Releases page before each cohort — do not cite a technique count from memory"
owner: "Founder"
version: "v1.0"
last_updated: "2026-05-31"
tags:
  - research-source
  - internal-exclude
  - mitre-atlas
  - adversarial-ml
  - threat-taxonomy
related:
  - "[[CC-002_NIST-AI-RMF-1.0_Evidence-Report]]"
  - "[[CC-004_OWASP-LLM-and-Agentic_Evidence-Report]]"
  - "[[CC-012_ISO-IEC-42001-2023_Evidence-Report]]"
---

# Verified Primary-Source Evidence Report: MITRE ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems)

*Subject block CC-005. Companion to CC-012 (ISO/IEC 42001), CC-002 (NIST AI RMF), and CC-004 (OWASP). Prepared as a canonical curriculum source document — accuracy is non-negotiable. ATLAS is a fast-moving living knowledge base; all counts are dated and flagged.*

---

## 0. CURRENCY STAMP

Status as of **Sunday, 31 May 2026**.

ATLAS is a **living knowledge base** updated continuously via a public Git repository, so its contents grow between formal data releases. The last **primary-confirmed** content snapshot in this research is the data release dated **26 November 2025** (the v5.1.0-era release), which MITRE's own repository states contains **1 matrix, 16 tactics, 84 techniques, 56 sub-techniques, 32 mitigations, and 42 case studies**. A February 2026 update (reported as v5.4.0) added further agent-focused techniques; the exact current totals are almost certainly higher than the November 2025 figures and **must be re-checked at the source**.

**Primary sources accessed 31 May 2026:**
- MITRE ATLAS Fact Sheet (official) — https://atlas.mitre.org/pdf-files/MITRE_ATLAS_Fact_Sheet.pdf
- MITRE `atlas-data` repository — Releases page (authoritative current counts) — https://github.com/mitre-atlas/atlas-data/releases
- MITRE `atlas-data` repository — README and CHANGELOG (data schema, structure) — https://github.com/mitre-atlas/atlas-data and https://github.com/mitre-atlas/atlas-data/blob/main/CHANGELOG.md
- MITRE ATLAS GitHub organisation — https://github.com/mitre-atlas
- Original MITRE Adversarial ML Threat Matrix repository (origin/history) — https://github.com/mitre/advmlthreatmatrix
- ATLAS data release notes mirror documenting the "Technique Maturity" field (Oct 2025) — https://www.mbgsec.com/archive/2025-10-22-updates-mitre-atlastm/

**This report becomes STALE if:** (a) a new ATLAS data release changes the tactic/technique/case-study counts (expect this within weeks, not months); (b) the in-progress **"ML" → "AI" terminology rename** of tactics/techniques completes or changes IDs; (c) new agent/LLM tactics or techniques are added; (d) tooling (Navigator, Arsenal, AI Risk Database) is renamed or restructured. **Recommended refresh interval: every 2–3 months**, and always verify counts against the `atlas-data` Releases page before a cohort — do not cite a technique count from memory.

---

## 1. AUTHORITATIVE IDENTIFICATION

**Exact name (FACT, primary):** **MITRE ATLAS™ — Adversarial Threat Landscape for Artificial-Intelligence Systems** (the Fact Sheet also expands the acronym as "Adversarial Threat Landscape for AI Systems") [Source: MITRE, MITRE ATLAS Fact Sheet, © 2023 MITRE #23-3956, https://atlas.mitre.org/pdf-files/MITRE_ATLAS_Fact_Sheet.pdf, accessed 31 May 2026].

**Issuing body (FACT, primary):** **The MITRE Corporation** — a not-for-profit operating federally funded R&D centers, the same organisation behind MITRE ATT&CK®. ATLAS is "a collaboration across industry, academia, and government" [Source: MITRE, MITRE ATLAS Fact Sheet, 2023, same URL, accessed 31 May 2026].

**What it is (FACT, primary):** "A globally accessible, living knowledge base of adversary tactics and techniques based on real-world attack observations and realistic demonstrations from artificial intelligence (AI) red teams and security groups" [Source: MITRE, MITRE ATLAS Fact Sheet, 2023, same URL, accessed 31 May 2026].

**Legal/regulatory status (FACT/INTERPRETATION):** Not a standard and not law. It is a freely available, community-contributed knowledge base; ATLAS data releases are marked "Approved for public release. Distribution unlimited" [Source: MITRE, atlas-data Releases, dist. 25-02579-5, 26 Nov 2025, https://github.com/mitre-atlas/atlas-data/releases, accessed 31 May 2026]. Its authority is de-facto/industry-adoption — the Fact Sheet quotes a Microsoft collaborator calling it the "de facto Rosetta Stone" for AI security professionals (a third-party characterisation, not a MITRE self-claim) [Source: MITRE, MITRE ATLAS Fact Sheet, 2023, same URL, accessed 31 May 2026].

**Current version / contents (FACT, primary — date-stamped):** The data release dated 26 November 2025 contains **1 matrix, 16 tactics, 84 techniques, 56 sub-techniques, 32 mitigations, and 42 case studies** [Source: MITRE, atlas-data Releases page, dist. 25-02579-5, 26 Nov 2025, https://github.com/mitre-atlas/atlas-data/releases, accessed 31 May 2026]. (See §4 — secondary sources cite divergent counts; this MITRE repository figure is the authoritative anchor.)

**Supersession history (FACT, primary):** ATLAS originated in **2020 as the "Adversarial ML Threat Matrix,"** a collaboration that began with MITRE, Microsoft, and a partnership of 12 industry and academic research groups, seeded with vulnerabilities Microsoft and MITRE vetted against production ML systems. It was **re-branded and relaunched as ATLAS** (with the interactive atlas.mitre.org matrix, case studies, and the ATLAS Navigator) — the original repository announces the rename explicitly [Source: MITRE, Adversarial ML Threat Matrix / ATLAS repository, https://github.com/mitre/advmlthreatmatrix, accessed 31 May 2026]. No successor framework has superseded ATLAS; it is the current, actively maintained version.

---

## 2. STRUCTURAL OVERVIEW

**Modeled on MITRE ATT&CK (FACT, primary):** "ATLAS is modeled after the MITRE ATT&CK® framework and its tactics, techniques, and procedures (TTPs) are complementary to those in ATT&CK" [Source: MITRE, MITRE ATLAS Fact Sheet, 2023, same URL, accessed 31 May 2026]. ATLAS uses the same matrix paradigm familiar to ATT&CK users [Source: MITRE, atlas-data README, https://github.com/mitre-atlas/atlas-data, accessed 31 May 2026].

**The matrix structure (FACT/INTERPRETATION):**
- **Tactics** = the adversary's high-level goals / phases of the attack lifecycle (the "why" — the column headers of the matrix).
- **Techniques** = the specific methods used to achieve a tactic (the "how"); **sub-techniques** are more granular variants.
- **Procedures / case studies** = real-world or demonstrated instances.
- **Mitigations** = security concepts and technology classes that prevent successful execution.
[Source for object types: MITRE, atlas-data README — the data schema's top-level keys are `matrices`, `tactics`, `techniques` (including sub-techniques), `mitigations`, and `case-studies`, https://github.com/mitre-atlas/atlas-data, accessed 31 May 2026.]

**ID conventions (FACT, primary + corroborated):** Tactics use IDs of the form **AML.TAxxxx**; techniques **AML.Txxxx**; sub-techniques **AML.Txxxx.xxx**. ATLAS objects adapted from ATT&CK carry an explicit `ATT&CK-reference` key linking to the parent ATT&CK technique [Source: MITRE, atlas-data CHANGELOG, https://github.com/mitre-atlas/atlas-data/blob/main/CHANGELOG.md, accessed 31 May 2026]. (Example IDs corroborated across MITRE-referencing sources and the CC-004 OWASP report: Prompt Injection = AML.T0051, with direct = AML.T0051.000 and indirect = AML.T0051.001; LLM Jailbreak = AML.T0054; ML Model Inference API Access ≈ AML.T0040; model-extraction/inversion under AML.T0024.x.)

**The two AI-specific tactics (FACT/INTERPRETATION — the key structural difference from ATT&CK):** ATLAS inherits most tactics from ATT&CK (e.g., Reconnaissance, Resource Development, Initial Access, Execution, Persistence, Privilege Escalation, Defense Evasion, Credential Access, Discovery, Collection, Exfiltration, Impact) but **excludes Lateral Movement and Command-and-Control** as less applicable, and **adds two AI-specific tactics**: **ML Model Access (AML.TA0004)** and **ML Attack Staging (AML.TA0012)**. *(Terminology note: MITRE is renaming "ML" to "AI" across these — e.g., "ML Attack Staging" → "AI Attack Staging" — so both forms appear in current tooling; verify the current tactic names/IDs at the source.)* [Tactic IDs corroborated across MITRE-referencing sources; the ML→AI rename is reflected in current red-teaming tool configs.]

**Technique Maturity field (FACT, primary):** An October 2025 data release added a **"Technique Maturity"** field rating the evidence level behind each technique: **Feasible** (shown to work in research/academic settings), **Demonstrated** (effective in a red-team exercise/demonstration on a realistic AI system), and **Realized** (used by a threat actor in a real-world incident) [Source: ATLAS data release notes, dist. 25-02579-1, Oct 2025, https://www.mbgsec.com/archive/2025-10-22-updates-mitre-atlastm/, accessed 31 May 2026]. (This is pedagogically valuable — it tells a student how much real-world evidence stands behind any given technique.)

**Problem it exists to solve (FACT, primary):** "There are a growing number of vulnerabilities in AI-enabled systems as the incorporation of AI increases the attack surfaces of existing systems beyond those of traditional cyberattacks. We developed ATLAS to raise community awareness and readiness for these unique threats, vulnerabilities, and risks in the broader AI assurance landscape" [Source: MITRE, MITRE ATLAS Fact Sheet, 2023, same URL, accessed 31 May 2026].

---

## 3. SUBSTANTIVE CONTENT

### 3.1 Stated uses (FACT, primary)
ATLAS is intended to: inform security analysts and AI developers/implementers of realistic threats to AI-enabled systems; enable threat assessments and internal red teaming; help understand real-world adversary behaviours and mitigation pathways; and provide a channel to report real-world adversary attacks on AI-enabled systems [Source: MITRE, MITRE ATLAS Fact Sheet, 2023, same URL, accessed 31 May 2026].

### 3.2 Case studies (FACT, primary)
ATLAS documents real-world and demonstrated incidents as case studies. The Fact Sheet cites, as an example submitted to ATLAS, an adversarial attack on a facial-recognition system used by a foreign tax authority that resulted in losses exceeding **$77 million** [Source: MITRE, MITRE ATLAS Fact Sheet, 2023, same URL, accessed 31 May 2026]. The November 2025 release documents 42 case studies in total (see §0) [Source: MITRE, atlas-data Releases, 26 Nov 2025, same URL, accessed 31 May 2026].

### 3.3 Coverage across the AI lifecycle (FACT/INTERPRETATION)
ATLAS spans the full AI lifecycle — from data collection and model training through deployment and operation — covering attack surfaces ATT&CK does not model: training pipelines, datasets, model weights/artifacts, inference APIs, and ML-specific software dependencies (FACT that these surfaces are in scope, per the Fact Sheet's "attack surfaces beyond traditional cyberattacks"; the lifecycle framing is an accurate INTERPRETATION supported by the matrix structure).

### 3.4 Associated tools and initiatives (FACT, primary)
- **ATLAS Navigator** — web-based matrix visualisation for threat modelling and coverage mapping (export to JSON/Excel/SVG). [Fact of existence per MITRE; data repo `atlas-navigator-data` confirms.]
- **Arsenal** — a CALDERA™ plugin (developed collaboratively, including with Microsoft) that implements ATLAS techniques for adversary emulation of AI-enabled systems [Source: MITRE, MITRE ATLAS Fact Sheet, 2023; MITRE ATLAS GitHub org `arsenal` repo, https://github.com/mitre-atlas, accessed 31 May 2026].
- **Almanac** — adversary-profile plugin released alongside Arsenal for CALDERA [Source: MITRE, MITRE ATLAS Fact Sheet, 2023, same URL, accessed 31 May 2026].
- **AI Risk Database** — an open-source tool for discovering vulnerabilities associated with public AI models [Source: MITRE, MITRE ATLAS Fact Sheet, 2023, same URL, accessed 31 May 2026].
- **AI incident sharing** — ATLAS supports protected/anonymised incident and vulnerability reporting; the team kicked off a **NATO Exploratory Team** in March 2023 on threats to AI-enabled systems [Source: MITRE, MITRE ATLAS Fact Sheet, 2023, same URL, accessed 31 May 2026].

### 3.5 Data format and contribution model (FACT, primary)
ATLAS data is maintained in the public `mitre-atlas/atlas-data` GitHub repository in **YAML** (human-authored) and distributed in **STIX 2.1** (machine-readable) form; the website consumes the repo as a Git submodule. The community contributes techniques/case studies via **pull requests**, each expected to include a name, description, procedure examples from observed/demonstrated incidents, platform scope, detection guidance, and at least one mitigation [Source: MITRE, atlas-data README, https://github.com/mitre-atlas/atlas-data, accessed 31 May 2026].

---

## 4. WHAT IS CONTESTED, EVOLVING, OR UNVERIFIED

- **Secondary counts diverge sharply — anchor only on MITRE's repository.** As of early–mid 2026, third-party guides variously cite 14 tactics/66 techniques, 15 tactics/66 techniques (the Oct 2025 figure), 16 tactics/84 techniques (the Nov 2025 figure), and one outlier claiming "16 tactics/167 techniques." The **authoritative figure is whatever the `atlas-data` Releases page currently states**; this report uses the 26 Nov 2025 release (16/84/56/32/42). Treat all counts as version-volatile (see §7).
- **Confirmed growth trajectory (primary):** Oct 2025 release = 15 tactics, 66 techniques, 46 sub-techniques, 26 mitigations, 33 case studies; Nov 2025 release = 16 tactics, 84 techniques, 56 sub-techniques, 32 mitigations, 42 case studies. A Feb 2026 update reportedly (secondary) added agent techniques such as "Publish Poisoned AI Agent Tool" and "Escape to Host." [Oct/Nov figures: MITRE primary sources above; Feb 2026 specifics: SECONDARY, verify.]
- **"ML" → "AI" terminology migration (EVOLVING).** Tactic/technique names are transitioning from "ML" to "AI" (e.g., "ML Attack Staging" → "AI Attack Staging"). Older configs/IDs may still resolve. Verify the current canonical names before reproducing them.
- **Agentic-coverage gaps (debated, primary-sourced critique).** A Cloud Security Alliance research note (Apr 2026) argues ATLAS's exclusion of Lateral Movement and Command-and-Control leaves coverage gaps for multi-agent systems (agent-to-agent lateral movement, orchestrator hijacking, MCP-server pivoting, cross-session memory persistence) and proposes additional techniques via the public contribution process [Source: Cloud Security Alliance, ATLAS Agentic Gap Analysis research note, 27 Mar 2026, https://labs.cloudsecurityalliance.org/agentic/csa-research-note-atlas-agentic-gap-analysis-20260327/ — SECONDARY/expert]. This is an active area, not a settled one.
- **No item fabricated.** Where a current count or a Feb-2026 detail could not be confirmed from MITRE primary data in this pass, it is flagged.

---

## 5. RELEVANCE TO AI GOVERNANCE EDUCATION

ATLAS is the **adversary-TTP layer** of the curriculum — the structured "how AI systems are actually attacked" catalogue that complements the management-system, risk-framework, and top-risk-checklist layers. Factual relationships:

- **MITRE ATT&CK (parent):** ATLAS is modeled on ATT&CK, is complementary to it, and cross-references ATT&CK technique IDs via the `ATT&CK-reference` key. Attack chains routinely span both (e.g., an ATT&CK initial-access technique followed by an ATLAS inference-API access technique) (FACT, primary).
- **OWASP LLM Top 10 / Agentic Top 10 (CC-004):** The OWASP LLM list explicitly maps each entry to ATLAS technique IDs (e.g., prompt injection → AML.T0051.x; jailbreak → AML.T0054; model extraction → AML.T0024.x) (FACT, from CC-004's primary PDF). Teaching framing: **OWASP = prioritised top-risk checklist; ATLAS = the comprehensive adversary-technique matrix** those risks live inside. Cross-link of note: Zenity's Michael Bargury appears both on the OWASP Agentic Top 10 review board (CC-004) and in ATLAS's agentic-technique contributions — the communities overlap.
- **NIST AI RMF + NIST Adversarial ML taxonomy (CC-002):** NIST's adversarial-ML work (NIST AI 100-2) classifies attacks into evasion, poisoning, privacy, and abuse; ATLAS organises real-world TTPs that instantiate those categories. NIST RMF's MEASURE/MANAGE functions are where ATLAS feeds in operationally — NIST tells you *to* measure adversarial risk; ATLAS gives you the *catalogue of what to test for* (FACT/INTERPRETATION).
- **ISO/IEC 42001 (CC-012):** ATLAS supplies the concrete adversarial threat model that an ISO 42001 AI-risk assessment (Clause 6/8) and its security-related Annex A controls must address (FACT/INTERPRETATION).
- **MITRE D3FEND:** the defensive-countermeasures counterpart in the MITRE family — useful to pair with ATLAS so students see both offence (ATLAS) and defence (D3FEND) (FACT that D3FEND is MITRE's defensive framework; SECONDARY for the explicit pairing).
- **Teaching value:** ATLAS's case-study basis and the new **Technique Maturity** ratings (Feasible / Demonstrated / Realized) let a curriculum teach not just *what* attacks exist but *how much real-world evidence* stands behind each — a rare, governance-relevant distinction between theoretical and realised risk.

---

## 6. SOURCE LEDGER

1. **MITRE, MITRE ATLAS Fact Sheet (official)** — https://atlas.mitre.org/pdf-files/MITRE_ATLAS_Fact_Sheet.pdf — accessed 31 May 2026. *Authority: PRIMARY (MITRE's own fact sheet; definition, ATT&CK lineage, uses, tools, case-study example, NATO ET, collaboration model). Dated © 2023.*
2. **MITRE, `atlas-data` repository — Releases page** — https://github.com/mitre-atlas/atlas-data/releases — accessed 31 May 2026. *Authority: PRIMARY (MITRE-maintained data repo; authoritative current counts: 16 tactics, 84 techniques, 56 sub-techniques, 32 mitigations, 42 case studies; dist. 25-02579-5, 26 Nov 2025).*
3. **MITRE, `atlas-data` README** — https://github.com/mitre-atlas/atlas-data — accessed 31 May 2026. *Authority: PRIMARY (data schema/object types, STIX 2.1 + YAML, contribution model, ATT&CK modeling statement).*
4. **MITRE, `atlas-data` CHANGELOG** — https://github.com/mitre-atlas/atlas-data/blob/main/CHANGELOG.md — accessed 31 May 2026. *Authority: PRIMARY (ID conventions, `ATT&CK-reference` key, schema/version history).*
5. **MITRE ATLAS GitHub organisation** — https://github.com/mitre-atlas — accessed 31 May 2026. *Authority: PRIMARY (repos: atlas-data, arsenal/CALDERA plugin, atlas-navigator-data, atlas-website).*
6. **MITRE, Adversarial ML Threat Matrix / ATLAS origin repository** — https://github.com/mitre/advmlthreatmatrix — accessed 31 May 2026. *Authority: PRIMARY (2020 origin, 12-org partnership, MITRE+Microsoft vetting, rename to ATLAS).*
7. **ATLAS data release notes (mirror) documenting the Technique Maturity field** — https://www.mbgsec.com/archive/2025-10-22-updates-mitre-atlastm/ — accessed 31 May 2026. *Authority: SECONDARY MIRROR of MITRE release notes (Oct 2025; dist. 25-02579-1) — used for the Technique Maturity definitions and the Oct 2025 counts; figures corroborated by the GitHub Releases progression.*
8. **Cloud Security Alliance, ATLAS Agentic Gap Analysis research note** — https://labs.cloudsecurityalliance.org/agentic/csa-research-note-atlas-agentic-gap-analysis-20260327/ — 27 Mar 2026, accessed 31 May 2026. *Authority: SECONDARY/expert — used only for the documented agentic-coverage-gap critique.*

*Other secondary sources (Vectra, Practical DevSecOps, Repello, Astra, BeyondScale, ARMO, Promptfoo, balancedsec) were used to locate primary material and to surface the divergence in reported counts; none is relied on for a primary factual claim. Where their counts conflicted, MITRE's `atlas-data` repository governs.*

---

## 7. TEACHING-SAFE CLAIMS LAYER

### (A) STABLE — safe for slides (unlikely to change)
- Name/expansion: **MITRE ATLAS — Adversarial Threat Landscape for Artificial-Intelligence Systems**, by **The MITRE Corporation** (same body as ATT&CK).
- It is a **living, freely available knowledge base** of adversary tactics and techniques against AI/ML systems — **not a standard, not law**.
- **Modeled on MITRE ATT&CK**, matrix-structured, and complementary to it (cross-references ATT&CK IDs).
- Structure: **tactics** (adversary goals) → **techniques** (+ **sub-techniques**) → **procedures/case studies**, plus **mitigations**.
- It **adds two AI-specific tactics** not in ATT&CK — **(AI/ML) Model Access** and **(AI/ML) Attack Staging** — and **excludes Lateral Movement and Command-and-Control**.
- ID format: tactics **AML.TAxxxx**, techniques **AML.Txxxx**, sub-techniques **AML.Txxxx.xxx** (e.g., Prompt Injection = **AML.T0051**).
- Origin: launched **2020 as the Adversarial ML Threat Matrix** (MITRE + Microsoft + ~12 partners), relaunched as **ATLAS**.
- It is **data-driven** (public GitHub `atlas-data` repo; YAML + STIX 2.1) and accepts **community pull-request contributions**.
- A **"Technique Maturity"** field rates evidence as **Feasible / Demonstrated / Realized**.
- Tooling: **ATLAS Navigator**, **Arsenal** (CALDERA plugin), **AI Risk Database**.

### (B) VERSION-VOLATILE — refresh before each cohort (with the specific check)
- **Any count of tactics/techniques/sub-techniques/mitigations/case studies** → CHECK: the `atlas-data` Releases page (https://github.com/mitre-atlas/atlas-data/releases) or atlas.mitre.org for the current release. This report's figures (16/84/56/32/42) are the **26 Nov 2025** snapshot and are likely already exceeded. **Never cite a count from memory or from a vendor blog.**
- **Current data-release version number** (e.g., v5.1.0 Nov 2025; v5.4.0 reported Feb 2026) → CHECK: the Releases page.
- **Tactic/technique names mid-rename ("ML" → "AI")** → CHECK: confirm the current canonical name and ID before reproducing (e.g., "AI Attack Staging" vs "ML Attack Staging").
- **Specific technique titles/IDs cited in slides** (e.g., AML.T0051 Prompt Injection, AML.T0054 Jailbreak, AML.T0040 inference-API access) → CHECK: confirm the ID still maps to that technique at atlas.mitre.org, since the catalogue is re-curated frequently.
- **Newest agent-focused techniques** (e.g., "Publish Poisoned AI Agent Tool," "Escape to Host") → CHECK: confirm against the current data release (these are recent and secondary-sourced here).
- **Case-study specifics** (e.g., the $77M facial-recognition incident) → safe to attribute to the MITRE Fact Sheet, but verify any newer case-study claims against the live site.
- **Tool names/availability** (Navigator, Arsenal, Almanac, AI Risk Database) → CHECK: the MITRE ATLAS GitHub org, as tooling is periodically renamed/restructured.

---

*End of CC-005 report. Pairs tightly with CC-004 (OWASP entries map to ATLAS IDs), CC-002 (NIST RMF + NIST adversarial-ML taxonomy), and CC-012 (ISO 42001 risk/controls). Remaining Tier-1 targets: CC-024 (Model/System Cards), CC-025 (Datasheets for Datasets), CC-026 (AIBOM — expected to return as an emerging-area landscape rather than a settled standard).*
