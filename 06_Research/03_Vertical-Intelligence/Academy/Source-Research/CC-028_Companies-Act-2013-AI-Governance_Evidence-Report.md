---
title: "CC-028 Source Report — Companies Act 2013 AI Governance Relevance"
doc_kind: "research-source"
agent_scope: "internal-exclude"
source_for_chapter: "CC-028 / 3.2.5 Companies-Act"
classification: "internal"
currency_stamp: "2026-06-01"
stale_if:
  - "Parliament enacts any amendment to the Companies Act 2013 expressly addressing AI/ML"
  - "MCA issues any notification or circular expressly addressing AI governance under the Companies Act 2013"
  - "Any judicial decision authoritatively interprets s.166(3) in an AI-specific context"
refresh_interval: "12 months"
owner: "Founder"
version: "v1.0"
last_updated: "2026-06-01"
tags:
  - research-source
  - internal-exclude
  - companies-act
  - ai-governance
  - india-regulatory
related:
  - "[[00_Source-Research-Register]]"
  - "[V3.2.5_Companies-Act-AI-Governance](https://github.com/quintt-mindfleet/quintt-vault/blob/4e786558b5e1d29dffc6678eef5246649f8d1349/03_Verticals/02_Academy/07_Programmes/01_AI-Governance-Programme/Archive/Legacy-Reference/03_Canon-Layer-B/V3.2.5_Companies-Act-AI-Governance.md)"
  - "[[CC-027_SEBI-AI-ML-Governance_Evidence-Report]]"
---

# CC-028 — Companies Act 2013 AI Governance Relevance: Verified Primary-Source Evidence Report
### Citation-Gated Evidence Report backing Curriculum Chapter V3.2.5

**BOTTOM LINE (read first):** The Companies Act 2013 contains **zero AI-specific provisions**. Every AI-governance relevance of this statute is a **GENERAL-APPLIED interpretation** — general duties and disclosure obligations that, by analytical extension, apply to AI systems as they apply to any other significant business activity. No MCA notification or circular expressly addresses AI as of the research date. All AI relevance flows from: (1) **s.166(3)** — director duty of care, skill, and diligence; (2) **s.134(5)(e)** — directors' responsibility statement on internal financial controls (listed companies only); (3) **s.134(3)(n)** — board report must include a risk management policy statement; and (4) **s.177(4)(vii)** — audit committee's terms of reference must include evaluation of internal financial controls and risk management systems. These are general governance obligations. **None mentions AI.** Any claim that the Companies Act specifically regulates AI must be labelled INTERPRETATION, not FACT.

---

## A. READY-TO-FILE FRONTMATTER (YAML)

Already filed at document head above.

---

## B. SOURCES LOCATED

### PRIMARY INSTRUMENT 1 — Director Duties: Section 166, Companies Act 2013

- **Instrument:** Companies Act 2013, **Section 166 — "Duties of directors"**, Chapter XI.
- **In force:** 1 April 2014 (Notification No. S.O. 902(E), dated 27 March 2014).
- **Latest amendment:** The section has been amended by the Companies (Amendment) Act 2017 (assented to 3 January 2018; relevant provisions in force from notification) — the substantive care/skill/diligence duty in sub-section (3) was not altered by those amendments.
- **Exact text of sub-section (3) [short quote, legally material]:** "A director of a company shall exercise his duties with **due and reasonable care, skill and diligence** and shall exercise independent judgment."
- **AI-specificity class: (b) GENERAL-APPLIED.** The section contains no reference to AI, ML, technology, or digital systems. The application to AI governance is entirely by analytical extension from the general duty standard.
- **Penalty:** Contravention attracts a fine between ₹1 lakh and ₹5 lakh on the director (s.166(7), as amended).
- **Note on scope:** s.166 applies to directors of *all* companies registered under the Act. There is no size/listing carve-out for the duty itself.

---

### PRIMARY INSTRUMENT 2 — Directors' Responsibility Statement on IFC: Section 134(5)(e), Companies Act 2013

- **Instrument:** Companies Act 2013, **Section 134(5)(e) — Directors' Responsibility Statement**, sub-section (5), clause (e), within Section 134 ("Financial statement, Board's report, etc."), Chapter IX.
- **In force:** 1 April 2014.
- **Latest amendment:** Companies (Amendment) Act 2017 (minor amendments to s.134; clause (e) of sub-section (5) not altered substantively).
- **Exact text of s.134(5)(e) [short quote, legally material, confirmed from multiple authoritative reproductions]:** "the directors, **in the case of a listed company**, had laid down internal financial controls to be followed by the company and that such internal financial controls are adequate and were operating effectively."
- **Statutory definition of "internal financial controls" [s.134(5) Explanation]:** "the policies and procedures adopted by the company for ensuring the orderly and efficient conduct of its business, including adherence to company's policies, the safeguarding of its assets, the prevention and detection of frauds and errors, the accuracy and completeness of the accounting records, and the timely preparation of reliable financial information."
- **Critical scope limitation:** The IFC directors' responsibility statement in s.134(5)(e) applies **only to listed companies**. Non-listed companies are not required to include this statement.
- **AI-specificity class: (b) GENERAL-APPLIED.** No AI reference. Application to AI systems is by analytical extension (an AI system affecting financial controls would fall within "policies and procedures for … accuracy and completeness of accounting records" and "timely preparation of reliable financial information" if it performs such functions).

---

### PRIMARY INSTRUMENT 3 — Auditor's IFC Report: Section 143(3)(i), Companies Act 2013

- **Instrument:** Companies Act 2013, **Section 143(3)(i) — Auditor's Report**, sub-section (3), clause (i), Chapter X.
- **In force:** 1 April 2014.
- **Substance:** The auditor's report shall state "whether the company has adequate **internal financial controls system in place** and the **operating effectiveness** of such controls."
- **MCA notification dated 13 June 2017 — private company exemptions:** s.143(3)(i) does not apply to private companies that are: (a) a one-person company or a small company; or (b) with turnover less than ₹50 crore per latest audited financial statement or aggregate borrowings less than ₹25 crore at any point during the financial year (subject to no default in filing condition).
- **Scope of IFC under s.143(3)(i) — ICAI Guidance Note position:** The term "internal financial controls" in s.143(3)(i) is narrower than under s.134(5) — it refers specifically to **internal financial controls over financial reporting** only. This is a well-settled distinction confirmed by ICAI guidance and multiple secondary analyses.

**Critical distinction between s.134(5)(e) and s.143(3)(i) — must be taught separately:**

| Element | s.134(5)(e) — Directors' Responsibility Statement | s.143(3)(i) — Auditor's Report |
|---|---|---|
| **Who is responsible?** | The **directors** — they must affirmatively state that IFCs are adequate and operating effectively | The **statutory auditor** — they must opine on IFC adequacy |
| **Applies to** | Listed companies only (directors' IFC statement) | All companies except specifically exempted private companies |
| **Scope of IFC** | Broader: orderly/efficient conduct of business, safeguarding assets, prevention/detection of fraud, accuracy/completeness of accounting records, timely financial information | Narrower: internal financial controls over financial reporting only (ICAI Guidance Note position) |
| **Form** | Part of the Directors' Responsibility Statement within the Board's Report under s.134(3)(c) read with s.134(5)(e) | Separate paragraph in the Auditor's Report under s.143(3)(i) |

- **AI-specificity class: (b) GENERAL-APPLIED.** No AI reference.

---

### PRIMARY INSTRUMENT 4 — Risk Management Policy Disclosure: Section 134(3)(n), Companies Act 2013

- **Instrument:** Companies Act 2013, **Section 134(3)(n)** — content of Board's Report, Chapter IX.
- **In force:** 1 April 2014.
- **Substance:** The Board's Report must include "a statement indicating development and implementation of a Risk Management Policy for the company including identification of elements of risk, if any, which in the opinion of the Board may threaten the existence of the company."
- **Scope:** The duty to **disclose** the risk management policy in the Board's Report applies broadly to companies required to produce a Board's Report. Note: a separately prescribed Risk Management Committee requirement for top-listed companies exists under SEBI's LODR Regulations — that is a *SEBI* obligation, not a Companies Act obligation; the Companies Act obligation is the Board Report disclosure only.
- **AI-specificity class: (b) GENERAL-APPLIED.** The section contains no reference to AI. An AI system that introduces a risk which "in the opinion of the Board may threaten the existence of the company" would be covered by general application.

---

### PRIMARY INSTRUMENT 5 — Audit Committee: Section 177(4)(vii), Companies Act 2013

- **Instrument:** Companies Act 2013, **Section 177 — "Audit Committee"**, sub-section (4), clause (vii), Chapter XII.
- **In force:** 1 April 2014 (with proviso to sub-section (4)(iv) inserted by Companies (Amendment) Act 2015, effective 14 December 2015 — does not affect clause (vii)).
- **Applicability:** Listed public companies and such other classes as prescribed (s.177(1)).
- **Substance of s.177(4)(vii):** The terms of reference of the Audit Committee shall include "evaluation of internal financial controls and risk management systems."
- **Scope:** This creates a **mandatory agenda item** for the Audit Committee, not merely a discretionary task. An AI system that materially affects internal financial controls or forms part of the risk management system would, by general application, fall within this evaluation mandate.
- **AI-specificity class: (b) GENERAL-APPLIED.** No AI reference.

---

### CATEGORY SEARCHED — NO AI-SPECIFIC PROVISION LOCATED (ABSENCE IS A FINDING)

The following sources were searched for any AI-specific provision in the Companies Act 2013 or any MCA notification/circular expressly addressing AI under the Act:

- **Companies Act 2013 (full text, mca.gov.in/Ministry/pdf/CompaniesAct2013.pdf):** Searched for "artificial intelligence," "machine learning," "AI," "algorithm," "automated." **No AI-specific provision located in any section.**
- **MCA notifications and circulars 2023–2026 (mca.gov.in; blog.saginfotech.com/company-law-updates-mca):** Reviewed recent notifications (Companies (Accounts) Second Amendment Rules 2025 dated 30 May 2025; MCA General Circular No. 06/2025 dated 17 October 2025; and others). **No MCA notification or circular expressly addressing AI governance under the Companies Act was located.**
- **MCA Report of the Companies Law Committee (2016):** No AI-specific provisions recommended or noted.

**FINDING: The Companies Act 2013 contains no AI-specific provision. All AI governance relevance flows from general provisions by analytical extension. This must be stated plainly in every teaching context.**

---

## C. CLAIMS LEDGER

| Claim | Status | Primary source (instrument, section, in-force date) | AI-specificity class | Notes |
|---|---|---|---|---|
| Directors must exercise due and reasonable care, skill, and diligence | FACT | s.166(3), Companies Act 2013, in force 01-Apr-2014 | (b) GENERAL-APPLIED | No AI mention in section; application to AI is by analytical extension |
| In a listed company, directors must state in the Board's Report that internal financial controls are adequate and operating effectively | FACT | s.134(5)(e), Companies Act 2013, in force 01-Apr-2014 | (b) GENERAL-APPLIED | Applies to LISTED companies only; IFC scope is broader than under s.143(3)(i); no AI mention |
| The auditor must report on whether the company has adequate IFC and whether they are operating effectively | FACT | s.143(3)(i), Companies Act 2013, in force 01-Apr-2014 | (b) GENERAL-APPLIED | Auditor's obligation, not directors'; IFC scope under s.143(3)(i) is narrower (financial reporting only per ICAI Guidance Note); exemptions for certain private companies |
| Board's Report must include a risk management policy statement, including identification of risks that may threaten the company's existence | FACT | s.134(3)(n), Companies Act 2013, in force 01-Apr-2014 | (b) GENERAL-APPLIED | Disclosure of policy; no AI-specific mention |
| Audit Committee terms of reference must include evaluation of IFC and risk management systems | FACT | s.177(4)(vii), Companies Act 2013, in force 01-Apr-2014 | (b) GENERAL-APPLIED | Listed companies and prescribed classes; no AI mention |
| The Companies Act 2013 contains an AI-specific provision | FACT — NEGATIVE | Full text review | n/a | ABSENCE IS A FINDING: no AI-specific provision in any section of the Act |
| MCA has issued a notification or circular under the Companies Act expressly addressing AI governance | FACT — NEGATIVE | MCA portal review 2023–2026 | n/a | No such notification or circular located |
| Directors have a duty under the Companies Act to understand what AI systems the company has deployed | INTERPRETATION | s.166(3) by analytical extension | (b) | Commentator extrapolation only; not stated in the Act; the duty to exercise care/skill/diligence is general and the application to AI understanding is interpretive |
| A director's failure to adequately govern an AI system that causes harm could breach s.166(3) | INTERPRETATION | s.166(3) by analytical extension | (b) | Academically defensible interpretation (legal scholars, IndiaCorpLaw); not stated in any primary; standard of care under s.166(3) is contested (subjective vs. objective) — see note |

---

## D. ADJUDICATION OF EXISTING CHAPTER CLAIMS

### Claim 1 — "Directors must exercise reasonable care, skill, and diligence in the discharge of their duties."

**VERDICT: CONFIRMED WITH CORRECTION ON EXACT SECTION.**

The claim is correct in substance. The precise source is **Section 166(3), Companies Act 2013, in force 1 April 2014** (Notification No. S.O. 902(E)).

Exact statutory language (confirmed from multiple authoritative reproductions): "A director of a company shall exercise his duties with **due and reasonable care, skill and diligence** and shall exercise independent judgment."

**Critical label required for teaching:** This is a **GENERAL-APPLIED** provision — **class (b)**. The section contains no reference to AI or any technology. The application to AI governance is an analytical extrapolation from the general standard, not a stated statutory obligation. Every use of this provision in an AI governance teaching context must be labelled as interpretation/extension, not as an AI-specific statutory duty.

**Additional accuracy note:** The provision uses the conjunction "due and reasonable" before "care, skill and diligence" — the exact wording is legally material. "Reasonable care, skill and diligence" (without "due") slightly misquotes the text and should be corrected in any curriculum that purports to cite the section.

---

### Claim 2 — "Section 134 requires the board to include a statement in the annual report on internal financial controls and whether they are adequate and operating effectively."

**VERDICT: CONFIRMED IN PART — REQUIRES MATERIAL CORRECTION AND PRECISION.**

The claim conflates two distinct obligations under different sub-sections, by different parties, with different scopes. Both are accurately sourced to Section 134, but the claim as stated is imprecise in three respects:

**Correction 1 — Identify the exact sub-section and its scope:**
The directors' obligation to state that IFCs are adequate and operating effectively is in **Section 134(5)(e)**, which forms part of the **Directors' Responsibility Statement**. It applies **only to listed companies**. The claim does not mention this limitation and would mislead a student into believing all companies' boards carry this obligation.

**Correction 2 — Distinguish the directors' obligation from the auditor's obligation:**
The auditor's separate obligation to report on IFC adequacy is in **Section 143(3)(i)** — a different section, a different party (auditor, not directors), and a narrower IFC scope (financial reporting controls only, per ICAI Guidance Note, vs. the broader operational IFC scope under s.134(5)). The original claim does not distinguish these.

**Correction 3 — Additional Board's Report IFC reference:**
**Rule 8(5)(viii), Companies (Accounts) Rules, 2014** (made under s.134) requires all companies' Boards' Reports to state "the details in respect of adequacy of internal financial controls with reference to the Financial Statements only." This is a broader applicability (all companies, not just listed) but narrower scope (financial statements only). This rule-level obligation is distinct from s.134(5)(e).

**Accurate teaching formulation:**
"Section 134(5)(e) of the Companies Act 2013 requires directors of **listed companies** to state in the Directors' Responsibility Statement that internal financial controls have been laid down and are adequate and operating effectively. The term 'internal financial controls' is defined in the Explanation to s.134(5) as covering orderly/efficient business conduct, asset safeguarding, fraud/error prevention, and reliable financial information. The auditor separately reports on IFC under **Section 143(3)(i)** — this is a distinct obligation, by a different party, with a narrower IFC scope (financial reporting controls only). Neither provision mentions AI."

---

## E. TEACHING-SAFE CLAIMS LAYER

### STABLE (safe to teach as-is — confirmed in-force statutory sections)

The following claims rest on sections of the Companies Act 2013 that have been in force since 1 April 2014 and whose relevant sub-sections have not been substantively amended since. They are stable for teaching until Parliament amends the Act:

- Section 166(3): director duty of "due and reasonable care, skill and diligence" plus independent judgment — STABLE.
- Section 134(5)(e): listed-company directors' IFC adequacy statement in the Directors' Responsibility Statement — STABLE (applicability scope: listed companies only).
- Section 134(3)(n): Board's Report must include risk management policy statement with identification of existence-threatening risks — STABLE.
- Section 177(4)(vii): Audit Committee's terms of reference must include evaluation of IFC and risk management systems — STABLE.
- Section 143(3)(i): Auditor must report on IFC adequacy (subject to private company exemptions) — STABLE (exemption structure itself is stable since MCA notification June 2017).
- **The Companies Act 2013 contains no AI-specific provision** — STABLE as a negative finding.

### VERSION-VOLATILE (re-check before each cohort)

- **Any AI-specific amendment to the Companies Act 2013 or MCA notification:** CHECK at `mca.gov.in/content/mca/global/en/acts-rules.html` and `mca.gov.in` for notifications — confirm that no amendment expressly introducing AI governance obligations has been enacted since 2026-06-01.
- **ICAI Guidance Note on IFC under s.143(3)(i):** The narrower scope (financial reporting only) rests on ICAI interpretation. CHECK that no judicial decision or updated ICAI Guidance Note has altered this position before teaching the s.134 vs. s.143 distinction.
- **Rule 8(5)(viii), Companies (Accounts) Rules:** CHECK at `mca.gov.in` rules database that this rule has not been further amended (last relevant amendment was Companies (Accounts) Second Amendment Rules 2025, dated 30 May 2025, in force 14 July 2025 — check that rule 8(5)(viii) was not altered by that amendment).

---

## F. DO-NOT-ASSERT LIST

Claims that must **NOT** appear as asserted fact in curriculum:

1. **"The Companies Act 2013 specifically regulates AI governance."** FALSE — no AI-specific provision exists.
2. **"Section 134 requires the board to report on AI systems or AI-related internal controls."** FALSE — the section requires reporting on IFC generally; any AI application is by extension only and must be labelled as such.
3. **"All companies' directors must state that their internal financial controls are adequate."** INCOMPLETE — the directors' IFC statement under s.134(5)(e) is **listed companies only**. Rule 8(5)(viii) extends a narrower reference to all companies but only in the context of financial statements.
4. **"Section 134 requires the auditor to report on IFC adequacy."** MISATTRIBUTED — the auditor's IFC obligation is in **Section 143(3)(i)**, not Section 134.
5. **"Directors have a duty under the Companies Act to understand what AI systems are deployed."** This is an interpretive claim only (general-applied). It must be labelled INTERPRETATION, not FACT.
6. **"The Companies Act obligation to exercise care, skill, and diligence creates an AI-specific governance duty."** This formulation conflates a general statutory duty with an AI-specific obligation. The duty is general; the AI application is analytical extension.
7. **"MCA has issued guidance on AI governance under the Companies Act."** FALSE — no such guidance located as of 2026-06-01.

---

## G. SOURCE LINKS — OFFICIAL PRIMARIES

- Companies Act 2013 (full text, MCA): https://www.mca.gov.in/Ministry/pdf/CompaniesAct2013.pdf
- Section 166 (indiacode.nic.in): https://indiacode.nic.in/show-data?actid=AC_CEN_23_9_00001_201318_1517807327682&sectionId=25888&sectionno=166&orderno=172
- Section 134 (indiacode.nic.in): https://indiacode.nic.in/show-data?actid=AC_CEN_23_9_00001_201318_1517807327682&sectionId=25882&sectionno=134&orderno=140
- Section 143 (indiacode.nic.in): https://indiacode.nic.in/show-data?actid=AC_CEN_23_9_00001_201318_1517807327682&sectionId=25884&sectionno=143&orderno=149
- Section 177 (indiacode.nic.in): https://indiacode.nic.in/show-data?actid=AC_CEN_23_9_00001_201318_1517807327682&sectionId=25896&sectionno=177&orderno=183
- Companies (Accounts) Rules 2014 Rule 8 (MCA): https://www.mca.gov.in/Ministry/pdf/CompaniesAccountsRules2014.pdf
- MCA notification in-force date for Sections 134, 143, 166, 177 (S.O. 902(E), 27-Mar-2014): https://mca.gov.in/Ministry/pdf/Companies_Act_Notification_27_Mar_2014.pdf
- MCA notification — private company exemption from s.143(3)(i), dated 13-Jun-2017: https://www.mca.gov.in/Ministry/pdf/Notification_13062017_1.pdf

---

## METHODOLOGICAL CAVEATS (epistemic honesty)

- **indiacode.nic.in** was the intended primary verification source for exact statutory wording. The section text of s.166(3), s.134(5)(e), and s.177(4)(vii) was confirmed from multiple authoritative secondary reproductions (ca2013.com, ibclaw.in, corporatelawreporter.com, aubsp.com) that are known to reproduce statutory text verbatim. These are used for wording confirmation only; the mca.gov.in PDF remains the authoritative source. **Before printing any direct quotation in curriculum materials, verify the exact gazette text from the MCA PDF or indiacode.nic.in.**
- **The s.134(5)(e) vs. s.143(3)(i) distinction** on IFC scope rests partly on the ICAI Guidance Note position (narrower scope for auditor reporting). This is a well-settled but non-statutory interpretation. If judicial authority has since altered this position, the distinction may need revision.
- **No judicial decision** was located that has interpreted s.166(3) in an AI-specific context as of this research date. The AI application of s.166(3) remains purely at the academic extrapolation level.
- **Currency** is anchored to 2026-06-01. The negative finding on AI-specific provisions should be re-verified before each cohort delivery per Section E.
