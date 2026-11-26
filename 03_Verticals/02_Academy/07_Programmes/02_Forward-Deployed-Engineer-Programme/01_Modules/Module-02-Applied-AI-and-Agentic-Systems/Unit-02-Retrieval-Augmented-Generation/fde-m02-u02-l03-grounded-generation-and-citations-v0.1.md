---
title: "FDE M2 U2 L3 — Grounded Generation and Citations"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m02-module-overview-v0.1]]"
  - "[[fde-m02-source-and-lesson-review-v0.1]]"
  - "[[fde-graduate-capability-map-v0.1]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|F2.2.3_Grounded-Generation-and-Citations]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Modules/Module-02-Applied-AI-and-Agentic-Systems/Unit-02-Retrieval-Augmented-Generation/fde-m02-u02-l03-grounded-generation-and-citations-v0.1.md"
tags: [academy, fde, applied-ai, learner-lesson, locked]
---

# Grounded Generation and Citations

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


**Founder-reviewed and approved written lesson.** The Founder approved all FDE lessons as authored. This is not learner-release approval, a tutor script, a provided coding agent or an implemented practice environment. The linked original source and its detailed labs are retained in the FDE archive; technical/source checks and other release gates remain separate.

## Step 01 — The citation that points somewhere else | Opening hook

A fictional application answers, “A missing case ID is accepted,” and attaches a citation to the case-creation procedure. The cited document exists—but it actually says to request the ID before creating the case. A citation can look convincing while failing to support the claim.

## Step 02 — What you will learn | Learning purpose

Distinguish retrieved evidence from a generated claim, identify missing, misplaced and fabricated citations, describe structural and substantive verification, and explain when an application should abstain or escalate. A citation is a claim about provenance, not a guarantee that the answer is true.

## Step 03 — What grounding requires | Content

In a grounded response, the application uses authorised source material as evidence for relevant claims and indicates where a reviewer can check them. Retrieval supplies **candidate** passages; generation produces a response. The application still has to decide whether the passages are suitable, whether the response is supported and whether the user may access the source.

A model instruction such as “only use sources” is not by itself enforcement. A design can limit which passages are supplied, require source references and validate their identifiers, but its actual controls must be implemented and tested before anyone claims they operate. An attached citation is evidence to inspect, not a substitute for inspection.

## Step 04 — Three ways citations can fail | Content and example

| Failure | Fictional example | What to check |
|---|---|---|
| Absent | “A missing ID is allowed,” with no source. | Is the claim supported by any authorised supplied passage? |
| Displaced | The answer cites a real case-ID section that says the opposite. | Does the cited passage support this specific claim and its conditions? |
| Fabricated | The answer cites `Policy-99`, which was not supplied. | Does the source identifier exist in the actual authorised evidence set? |

An answer may also combine several passages into a **synthesis**. Each material conclusion must be supported by the relevant sources and should not hide conflicting or missing information. A correct source title does not prove that the cited span supports the conclusion, and a real passage can be outdated or outside its authorised scope.

## Step 05 — Structural and substantive checks | Content

**Structural checks** can test whether a citation is present, whether its identifier points to an item actually supplied, and whether the answer follows the required format. **Substantive checks** ask whether the cited passage really supports the claim, including its qualifiers, negation and conditions. The second is harder: keyword overlap can be a useful diagnostic but cannot establish entailment or factual truth. Automated judges can assist only within an evaluated process; a human reviewer may need to inspect the actual passage.

Consider this source: “If a case ID is missing, request the ID before creating a case.” A response that says “A case may be created with no ID” shares many words but reverses the condition. A source-ID check may pass even though the conclusion is unsupported. Distinguish a **source exists** result from **claim supported**.

## Step 06 — When evidence is missing | Content

**Abstention** means the application communicates that it cannot safely answer from the available evidence rather than pretending to know. A suitable response may say what is missing, request clarification or route to an authorised human under a defined process. Possible triggers include no relevant source, conflicting passages, a missing required citation, or an unsupported material claim. Exact triggers and escalation rules depend on the use and must be tested and disclosed where appropriate.

Grounding does not guarantee correctness: the source itself can be wrong, out of date or inapplicable; the retrieval set can be incomplete; and the model can misinterpret it. Source verification, access control and current qualified review are separate from citation formatting.

## Step 07 — Tutor interaction | Guided thought

Ask the tutor to compare a fabricated citation with a displaced citation. Use the fictional ID rule to explain why matching keywords is not enough. What evidence would you want a human to see before accepting the answer?

## Step 08 — Build a citation audit | Formative activity

1. Prepare three short fictional source passages and four answer fixtures: one supported answer, one missing a citation, one citing the wrong passage and one citing a nonexistent identifier.
2. Ask a coding agent for a small **mock** structural validator and tests. Predict what a source-ID check can detect and what needs substantive review.
3. Include a negated claim and an answer whose source text is present but does not support the conclusion. Inspect why a keyword-only approach may fail; do not call it proof of support.
4. In an authorised environment, run the mock checks and record the actual results and limitations. Decide what should be reported when there is no relevant authorised source. Do not send confidential sources to external tools.

## Step 09 — Understanding check and continuation | Check

What does a real source ID establish, and what does it not establish? When is abstention more honest than a confident answer? Why is source access separate from citation validity? Next we investigate retrieval measures and whether reranking earns its cost.

## Source and release notes

The original chapter, source citations and historical examples are retained in the legacy archive for attribution and comparison. This approved adaptation does not claim word-for-word equivalence or reproduce every original lab detail. Check accuracy, source currency, rights, accessibility and suitability for beginners before learner release. No external AI service, live dataset, coding agent, sandbox, voice or learner access is authorised by this document.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Adapted existing F2 teaching into ordered English-lesson steps, with technical explanation and safe formative practice for review. |
| v0.1 | 2026-11-23 | Founder reviewed and approved the written lesson as authored; source, practice, scripts and release gates remain separate. |

| v0.1 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
