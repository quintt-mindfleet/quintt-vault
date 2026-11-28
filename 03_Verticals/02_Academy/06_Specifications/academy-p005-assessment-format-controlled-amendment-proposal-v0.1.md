---
title: "Academy — P005 Assessment Format Controlled Amendment Proposal"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-a12-legacy-adr-reconciliation-completed-review-v1.0]]", "[[Academy-Platform-ADR-P005-Assessment-Integrity-Model-v1.0]]", "[[Academy-Platform-Assessment-Engine-v1.0]]", "[[MindFleet-Academy-Platform-Blueprint]]", "[[ag-assessment-complete-content-proposal-v0.1]]", "[[fde-assessment-and-certification-blueprint-v0.1]]", "[[academy-assessment-faculty-certificate-detailed-specification-v1.8]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/academy-p005-assessment-format-controlled-amendment-proposal-v0.1.md"
tags: [academy, a12, assessment, adr, controlled-amendment, draft]
---

# Academy — P005 Assessment Format Controlled Amendment Proposal

> **Draft amendment for review; not applied.** Follows [[academy-a12-legacy-adr-reconciliation-completed-review-v1.0|the approved selected P005–P010 review]] (D-434). It proposes replacement wording for P005's historical certification format, traces the separate 95% question and identifies dependent clauses. No source is amended, no assessment or test run and no implementation or release authorised.


> **D-435 correction:** [[academy-fresh-build-legacy-applicability-decision-v1.0|Old Academy legacy is void by default for the fresh build]]. This document is retained as historical authoring evidence; any statement below treating legacy-only constraints or amendments as necessary must be read subject to D-435. Approved fresh-baseline requirements remain applicable.

## 1. Recommendation

The Founder has already chosen the AG and FDE assessment directions; do not ask those questions again. Recommend explicitly replacing the old mandatory **capstone plus recorded viva** format with references to the approved, programme-specific Applied Project and Professional Review requirements. Preserve the distinction between learning/practice and formal assessment, disclosed assistance, protected evidence, independent human decisions and fair challenge.

**Separate issue:** the historical **95%** appears in inconsistent places. AG's approved formal assessment has no numerical mark, and its approved practice-completion rule does not add an undisclosed pass mark. That does not by itself establish what every historical programme-level progression clause means or set FDE's standards. Do not impose 95% on current AG or FDE simply because an old source states it; do not silently delete or declare every old numerical rule revoked either. Resolve the exact authority and affected clauses as a further controlled decision.

## 2. Source comparison — different questions, not one score

| Source / exact provision | What it says | Assessment for current authoring |
|---|---|---|
| [[MindFleet-Academy-Platform-Blueprint|Historical Blueprint]] §2 D7 and §5 | D7 is “95% mastery on final assessment + all modules complete”; §5 says completion requires all modules plus final assessment ≥95%. | Historical completion/certificate formulation, not evidence that it is a present AG formal pass mark. Trace any later specific supersession or amendment; do not rewrite the Blueprint in this proposal. |
| [[Academy-Platform-ADR-P005-Assessment-Integrity-Model-v1.0|P005]] Decision 1–3 | Decision 1 describes a 95% MCQ **module progression** gate, not a certificate gate; 2–3 require capstone plus recorded viva for the certificate. P005 describes itself as accepted and Founder-ruled. | The progression formulation differs from Blueprint D7. Decision 2–3 conflict with approved current programme-specific formal formats. The latter are the **only** P005 clauses proposed for replacement below. |
| [[Academy-Platform-Assessment-Engine-v1.0|Historical Assessment Engine]] §§2, 4–6 and changelog | Formative MCQ module mastery is calculated from best attempt per item and ≥0.95 advances progress; Foundations certificate is issued after all modules ≥95%, Practitioner after mastery plus capstone/viva. Changelog calls AE-D2/D3 Founder-ruled. | Multiple historical programme-tiered provisions must be reconciled individually. Do not treat a P005-only amendment as amending this source, its certificate rules, or Blueprint D7. |
| [[ag-assessment-complete-content-proposal-v0.1|Approved AG assessment content]] §1; [[ag-formal-assessment-combined-review-v0.2|AG approval record]] | Required learning and practice are undertaken, with no undisclosed practice pass mark; Applied Project and Professional Review together meet six non-numeric dimensions; no numerical formal mark or automatic AI result. | Carry those approved AG-specific rules exactly. A threshold for formative module progression cannot be inferred from the formal six-dimension standard. |
| [[fde-assessment-and-certification-blueprint-v0.1|Approved FDE blueprint]] §1 and subsequent direction; [[academy-assessment-faculty-certificate-detailed-specification-v1.8|Assessment requirements]] AF-02–06 | Continuing-project ZIP and asynchronous AI-conducted Professional Review; at least one relevant actual run or test is required for certification; no mandatory live demo; assigned human decides. FDE audit ratings 0–4 are advisory. | Keep FDE-specific evidence and standards separate from AG. The blueprint's earlier status/open wording is historical; remaining expressly open standards do not authorise a new percentage gate. |

## 3. Exact controlled change proposed for P005

**Target:** [[Academy-Platform-ADR-P005-Assessment-Integrity-Model-v1.0|P005]] `## Decision`, numbered items 2 and 3 only. Original:

> 2. **Summative (the credential):** two parts — (a) an individual **capstone** on a novel governance scenario, AI-permitted with a **mandatory AI-use disclosure**; (b) a **recorded oral defense (viva)** scored against a **published rubric**.
> 3. **Two distinct gates:** module progression (formative MCQ mastery) vs. certification (summative capstone + viva).

**Proposed replacement:**

> 2. **Formal assessment and certification:** Apply the approved requirements, evidence and standards for the learner's particular programme and version. For AG, the approved Applied Project and Professional Review are both required and assessed together against the approved non-numeric standards. For FDE, apply the approved continuing-project ZIP evidence and asynchronous Professional Review; certification requires evidence of at least one relevant actual application run or test, not a mandatory live demonstration. For each programme, an independently authorised and assigned qualified human assessor makes the formal decision. AI advice or an AI-conducted initial review is not itself a pass, failure or certificate.
> 3. **Learning and formal assessment are distinct:** Programme-specific learning, formative practice and any properly approved progression requirements are separate from formal assessment, verified completion and certificate issuance. Apply the approved programme-specific eligibility, permitted assistance, evidence protection, disclosures, accommodations, feedback and challenge arrangements. Do not treat practice completion, purchase, an AI output or a programme-independent assumed threshold as a certificate.

**No change proposed here** to P005 Decision 1's historical 95% wording, Decision 4's historical AI disclosure, Decision 5's proctoring review thresholds, or any other document. Leaving them untouched is not an assertion they govern all redesigned programmes. The proposed clause does not create a replacement percentage, new FDE rubric, faculty assignment, or automatic issuance.

## 4. Dependency and authority checks before any application

| ID | Dependency | Required follow-on and interim treatment |
|---|---|---|
| PA-01 | P005 is accepted/Founder-ruled; authority and amendment process must be established. | Obtain the applicable authorised/co-authoring route, preserve original bytes, record exact precedence and identify controlling version/instrument. Founder approval of this proposal alone does not prove any required human co-author participated. |
| PA-02 | P005 Decision 1 and Blueprint D7 disagree in scope; Assessment Engine AE-D2/D3 add module and programme-tiered certificate rules. | Treat as open source authority and applicability question. Produce a separate exact-clause proposal if a changed rule is needed; do not silently change or globally import 95%. |
| PA-03 | P005 title/summary, rationale, consequences and alternatives repeatedly mention capstone/viva; Assessment Engine §§5–7, historical data model and contracts reflect those structures. | Inventory exact accompanying clauses and impacts and seek approval for additional substantive changes. The two-item replacement alone does not reconcile those other statements. Preserve protected assessment, assignment and independent human determination. |
| PA-04 | Current AG approved content and FDE blueprint have historical caveats and programme-specific evidence requirements. | Preserve content and separate authority. Any material teaching change needs impact review; do not amend programme content or conflate AG and FDE eligibility. FQP qualification and role assignment remain distinct. |
| PA-05 | Current review, proposed wording and historical source all describe non-operational authoring. | Keep candidate tests unexecuted. Authoring may proceed to A12 without waiting for learner access, implementation or release evidence. |

## 5. Candidate checks — not executed

| ID | Candidate scenario | Expected rule / evidence if a later authorised test occurs |
|---|---|---|
| PA-T01 | AG learner completes the approved required practice and enters formal assessment. | Apply approved AG activity/eligibility rules; do not add an undisclosed practice mark or treat practice as formal evidence. Review expected and actual rule application. |
| PA-T02 | AG project and Professional Review assessed together. | Assigned human assesses all six dimensions, no numerical formal mark or automatic AI verdict; missing required component cannot be compensated by the other. |
| PA-T03 | FDE ZIP contains a walkthrough but no evidence of an actual relevant run/test. | No FDE certification until that approved requirement is satisfied; a live demo is not automatically required. |
| PA-T04 | A consumer attempts to use Blueprint D7, P005 Decision 1 or old AE-D2/D3 as one universal AG/FDE rule. | Flag the source/authority conflict for controlled resolution; do not silently convert it into a current universal 95% threshold or invent a substitute. |

No scenario has been run. Actual authorised testing requires synthetic fixtures where possible, expected/actual results and human review. This proposal does not change earlier approved programme content or the P005 source by publication.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted narrow P005 format replacement and traced distinct 95% progression/completion formulations and dependencies. |
| v0.1 | 2026-11-23 | Added D-435 applicability correction; historical content retained for trace. |
