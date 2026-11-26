---
title: "FDE M02-U02-L03 — English Master Voice Script"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-m02-u02-l03-grounded-generation-and-citations-v0.1]]"
  - "[[fde-m02-u02-l03-english-master-script-register-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Tutor-Scripts/FDE/EN/Approved-Scripts/Module-02-Applied-AI-and-Agentic-Systems/fde-m02-u02-l03-english-master-script-v0.1.md"
tags: [academy, fde, tutor, english, locked]
---

# FDE M02-U02-L03 — English Master Voice Script

**Founder-approved English master text.** Copy only the spoken words under a selected segment or branch heading. Audio generation, pronunciation checks and learner release remain separate.


## Segment 01

A fictional application answers, “A missing case identifier is accepted,” and attaches a citation to the case-creation procedure. The cited document exists, but it actually says to request the identifier before creating the case. A citation can look convincing while failing to support the claim.

## Segment 02

Distinguish retrieved evidence from a generated claim, identify missing, misplaced and fabricated citations, describe structural and substantive verification, and explain when an application should abstain or escalate. A citation is a claim about provenance, not a guarantee that the answer is true.

## Segment 03

In a grounded response, the application uses authorised source material as evidence for relevant claims and indicates where a reviewer can check them. Retrieval supplies candidate passages; generation produces a response. The application still has to decide whether the passages are suitable, whether the response is supported and whether the user may access the source.

A model instruction such as “only use sources” is not by itself enforcement. A design can limit which passages are supplied, require source references and validate their identifiers, but its actual controls must be implemented and tested before anyone claims they operate. An attached citation is evidence to inspect, not a substitute for inspection.

## Segment 04

A citation may be absent, point to a real passage that does not support the claim, or name a source that was never supplied. Check the specific claim, actual passage and authorised source set.


An answer may also combine several passages into a synthesis. Each material conclusion must be supported by the relevant sources and should not hide conflicting or missing information. A correct source title does not prove that the cited span supports the conclusion, and a real passage can be outdated or outside its authorised scope.

## Segment 05

Structural checks can test whether a citation is present, whether its identifier points to an item actually supplied, and whether the answer follows the required format. Substantive checks ask whether the cited passage really supports the claim, including its qualifiers, negation and conditions. The second is harder: keyword overlap can be a useful diagnostic but cannot establish entailment or factual truth. Automated judges can assist only within an evaluated process; a human reviewer may need to inspect the actual passage.

Consider this source: “If a case identifier is missing, request the identifier before creating a case.” A response that says “A case may be created with no identifier” shares many words but reverses the condition. A source-identifier check may pass even though the conclusion is unsupported. Distinguish a source exists result from claim supported.

## Segment 06

Abstention means the application communicates that it cannot safely answer from the available evidence rather than pretending to know. A suitable response may say what is missing, request clarification or route to an authorised human under a defined process. Possible triggers include no relevant source, conflicting passages, a missing required citation, or an unsupported material claim. Exact triggers and escalation rules depend on the use and must be tested and disclosed where appropriate.

Grounding does not guarantee correctness: the source itself can be wrong, out of date or inapplicable; the retrieval set can be incomplete; and the model can misinterpret it. Source verification, access control and current qualified review are separate from citation formatting.

## Segment 07

Ask the tutor to compare a fabricated citation with a displaced citation. Use the fictional identifier rule to explain why matching keywords is not enough. What evidence would you want a human to see before accepting the answer?

## Segment 08

Prepare three short fictional source passages and four answer fixtures: one supported answer, one missing a citation, one citing the wrong passage and one citing a nonexistent identifier.
Ask a coding agent for a small mock structural validator and tests. Predict what a source-identifier check can detect and what needs substantive review.
Include a negated claim and an answer whose source text is present but does not support the conclusion. Inspect why a keyword-only approach may fail; do not call it proof of support.
In an authorised environment, run the mock checks and record the actual results and limitations. Decide what should be reported when there is no relevant authorised source. Do not send confidential sources to external tools.

## Segment 09

What does a real source identifier establish, and what does it not establish? When is abstention more honest than a confident answer? Why is source access separate from citation validity? Next we investigate retrieval measures and whether reranking earns its cost.

## Branch 01 — Alternative explanation

A citation is a pointer to inspect. Verify both that the source exists and that the cited passage supports the particular claim.

A valid source identifier establishes that a named source exists in the supplied set. It does not establish that the cited passage supports the answer, reflects the right version or may be shown to this user.

## Branch 02 — Different analogy

A footnote that leads to the wrong page does not support the sentence, even if that page is real.

The page can be authentic and still contradict the sentence that cites it. A reviewer needs to compare the claim with the actual passage and its conditions, not merely check that a link opens.

## Branch 03 — Additional example

A fictional answer cites an authorised passage, but the passage says an approval is required while the answer says approval is unnecessary.

The source says a human must approve the action. The generated answer says approval is automatic. Correct or withhold that claim, and identify the actual evidence rather than accepting the reference as a stamp of truth.

## CHANGELOG

Version zero point one, 2026-11-23: Drafted from approved lesson for review; no audio or learner release.

Version zero point one, 2026-11-23: Founder approved the scripts and authorised quality improvements; branch teaching expanded. Audio and learner release remain separate.
