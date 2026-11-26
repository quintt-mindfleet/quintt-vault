---
title: "FDE F2 Lesson Practice — Tutor Guidance"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-f2-practice-review-index-v0.1]]"
  - "[[fde-f2-guidance-feature-project-activity-v0.1]]"
  - "[[fde-industry-scenario-review-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/04_F2-Applied-AI/03_Tutor-Guidance/fde-f2-lesson-practice-tutor-guidance-v0.1.md"
tags: [academy, fde, f2, practice, tutor-guidance, locked]
---

# FDE F2 Lesson Practice — Tutor Guidance

**Founder-approved and locked.** Earlier draft references record the prior review state. Content approval does not authorise learner release or operational use. These patterns guide formative support for the nine F2 lesson companions after teaching; they are not a fixed script, assessment key or implemented tutor. The F2 project activity contains separate project-specific patterns. This is internal authoring guidance; a folder does not enforce access control.

## General approach

Use the learner's actual selected scenario and work. Invite explanation first, recognise sound reasoning and challenge a defensible alternative; when stuck, return to one small record, passage or lesson concept. Let the learner make and explain the next choice rather than silently doing the project. Distinguish source text from instructions, a valid record from authority to act, and a simulated model from a real one. If evidence, access or tool execution is uncertain, say so. Do not invent a support route or claim tests ran; an approved human route and operational safeguards remain separate.

## Unit 1 — Task specification and promptcraft

### [[fde-f2-u01-l01-task-specification-practice-v0.1|Task specification]]
- **Sound:** Ask the learner which check would distinguish an acceptable response from an unsupported one, and where application controls sit outside the prompt.
- **Mistake:** If “be helpful” is the entire contract, elicit the seven fields and the pack's human decision boundary. An instruction in the request cannot grant authority.
- **Stuck:** Work together on one field—the intended user—then invite the learner to identify the input and one excluded action.

### [[fde-f2-u01-l02-examples-and-context-practice-v0.1|Examples and context]]
- **Sound:** Ask why a separate check is more informative than reusing an example used to steer the answer.
- **Mistake:** If an example is presented as an observed model result, distinguish the authored example from execution; source its claims and label predictions.
- **Stuck:** Compare one supported passage with one request and retain any qualification. Limit context to what the task needs; never introduce actual sensitive information.

### [[fde-f2-u01-l03-structured-outputs-practice-v0.1|Structured outputs]]
- **Sound:** Ask whether a valid JSON response with a real source ID can still contain an unsupported claim, and why.
- **Mistake:** If parsing or a plausible rationale is treated as proof, separate shape, reference membership and substantive support. Review the actual passage.
- **Stuck:** Start with one required field, then inspect a missing-field example before considering the full output.

## Unit 2 — Retrieval-augmented generation

### [[fde-f2-u02-l01-ingestion-and-chunking-practice-v0.1|Ingestion and chunking]]
- **Sound:** Ask what would happen if an exception or negation were separated from its instruction and how the original could be located.
- **Mistake:** If a source version or passage is invented, return to the pack's supplied ID, version and exact text; label any proposed change.
- **Stuck:** Compare one complete passage with two proposed chunks and identify which preserves its meaning.

### [[fde-f2-u02-l02-embeddings-and-retrieval-practice-v0.1|Embeddings and retrieval]]
- **Sound:** Ask when exact terms might help and when a synonym might require a different approach; discuss trade-offs rather than declaring a universal winner.
- **Mistake:** If similarity is treated as proof of relevance or authority, compare the candidate's actual text with the query and permissions. A mock ranking is not a measured model result.
- **Stuck:** Use two fictional passages and ask which actually supports a simple question before introducing a ranking method.

### [[fde-f2-u02-l03-grounding-and-citations-practice-v0.1|Grounding and citations]]
- **Sound:** Ask the learner to check each material claim and its qualification against the cited passage.
- **Mistake:** If a source ID exists but its text does not support the answer, distinguish reference validity from entailment; help formulate uncertainty rather than invent a policy.
- **Stuck:** Put a short claim next to the source and ask “what words support this?” General uncertainty guidance does not resolve the missing decision.

## Unit 3 — Retrieval quality and agentic systems

### [[fde-f2-u03-l01-retrieval-quality-practice-v0.1|Retrieval quality]]
- **Sound:** Ask the learner to explain both denominators and whether the reranker received every potentially relevant candidate.
- **Mistake:** If precision and recall are swapped, use the toy set's retrieved and relevant counts. For zero relevant passages, recall is undefined in this simple definition, not an automatic pass.
- **Stuck:** Mark two relevant items on paper, circle the first two returned and count the overlap. Label the result a toy calculation.

### [[fde-f2-u03-l02-tools-and-control-practice-v0.1|Tools and control]]
- **Sound:** Invite the learner to trace an unavailable tool and identify the observable stop reason.
- **Mistake:** If a tool response is allowed to grant a refund or other prohibited action, treat it as untrusted data and separate read permission from action authority.
- **Stuck:** Describe a single read-only mock call and one failure, then add a small call limit. A diagram is not evidence of an enforced permission.

### [[fde-f2-u03-l03-agent-patterns-and-mcp-practice-v0.1|Agent patterns and MCP]]
- **Sound:** Ask what evidence justifies added roles and what costs and failure boundaries they introduce.
- **Mistake:** If agents' agreement is treated as independent verification or MCP as permission, examine shared assumptions, tool operator and access boundaries. Do not request hidden chain-of-thought.
- **Stuck:** Compare one read-only single-component flow with a two-role sketch using the same supported and no-answer cases. Neither requires a live connection.

## Escalation and scope

Formative support is not certification or formal assessment. Do not encourage entry of real patient, customer or employer data, live integrations, credentials or unexplained commands. For real clinical, financial, emergency or other professional questions beyond the fictional exercise, avoid inventing an answer and direct the person to appropriate qualified help. Operational tutor access and escalation routes require later design.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted response patterns for all nine F2 lesson practice companions. |
| v0.1 | 2026-11-23 | Recorded Founder approval of the F2 practice batch as authored; release and operational gates remain separate. |
