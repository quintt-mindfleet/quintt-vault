---
title: "FDE M2 U2 L1 — Ingestion and Chunking"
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
  - "[[fde-legacy-removal-and-history-index-v0.1|F2.2.1_Ingestion-and-Chunking]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/01_Modules/Module-02-Applied-AI-and-Agentic-Systems/Unit-02-Retrieval-Augmented-Generation/fde-m02-u02-l01-ingestion-and-chunking-v0.1.md"
tags: [academy, fde, applied-ai, learner-lesson, locked]
---

# Ingestion and Chunking

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


**Founder-reviewed and approved written lesson.** The Founder approved all FDE lessons as authored. This is not learner-release approval, a tutor script, a provided coding agent or an implemented practice environment. The linked original source and its detailed labs are retained in the FDE archive; technical/source checks and other release gates remain separate.

## Step 01 — The answer was in there | Opening hook

A fictional team asks an AI application, “What should happen when a support request has no case ID?” The answer is present in an approved procedure, but the application retrieves a fragment that mentions IDs without the relevant instruction. The model responds confidently and incorrectly. Was the problem only the model—or did the system lose the useful context earlier?

## Step 02 — What you will learn | Learning purpose

Explain ingestion, admission, chunking, overlap and metadata; compare chunking choices; and describe how to check that retrieved material can be traced, updated or removed. These concepts precede the next lesson's retrieval methods. A coding agent may help create an exercise, but the learner must understand the decisions and inspect the evidence.

## Step 03 — Ingestion decides what enters | Content

**Ingestion** is the process of taking source material, checking and transforming it into a form an application can later search. It can include selecting a document, extracting readable text, recording its identity and splitting it into pieces. It is not simply copying every available file into a model.

Before admission, ask: Who owns this source? Is it permitted for this purpose and audience? Is it current and accurate enough? Does it contain personal, confidential or protected information? What should be excluded, such as navigation, internal review notes or unapproved draft material? A file's presence in a repository does not grant permission to expose it to learners or an AI tool. In this lesson we use only a fictional source.

A source can be updated or withdrawn. Preserve a reference to the source and version, and decide how derived pieces will be updated or removed. Reprocessing the same unchanged source should not silently create duplicate searchable entries. This desirable repeatability is often called **idempotency**; it needs actual tests rather than a label.

## Step 04 — Chunking creates the pieces retrieval sees | Content

A **chunk** is a piece of extracted material chosen for retrieval. A system searches over these pieces; a model may see only the selected chunks, not the whole original document. A chunk that cuts a rule away from its exception can be misleading even if both fragments exist somewhere in the index.

Three common approaches are:

| Approach | How it divides text | Benefit | Risk |
|---|---|---|---|
| Fixed length | Split by a chosen number of characters, words or tokens. | Simple to implement and compare. | Can split a sentence, list or heading from its meaning. |
| Structural | Use headings, paragraphs or other document structure. | Can preserve the subject and local context. | A long section may exceed a usable limit; source structure can be unreliable. |
| Hybrid | Use structure where useful and split or combine within bounds. | Can balance context and size. | More rules to test; no universal settings. |

An **overlap** repeats some content between adjacent chunks. It can keep boundary context, but can also introduce duplicates, consume context budget and make the same statement appear more prevalent than it is. A token is a model-processing unit, not necessarily a word. Choose and measure size and overlap for the actual sources, model and task; the older chapter's platform-specific values are not universal settings or evidence of a current implementation.

## Step 05 — Compare two ways of splitting | Worked example

Imagine a fictional procedure:

> **Create a case.** A case ID is required. If the ID is missing, ask for the ID; do not create a case.\n> **Response time.** A human reviewer checks the request when available.

A fixed-length splitter might put “A case ID is required” at the end of one chunk and “If the ID is missing…” at the start of another without its heading. A structural splitter may keep the complete “Create a case” section together. If that section becomes too long, a hybrid could split at a paragraph while retaining the heading or another traceable context indicator. These are candidate designs, not a claim that one strategy always wins.

Test whether a chunk includes the rule **and** its condition; whether any fragment exceeds the agreed limit; and whether the same source produces the same identifiers on a repeat run under the chosen versioning rules. Inspect results when the text has a long section, an empty section, a list or a missing heading.

## Step 06 — Metadata and lifecycle | Content

**Metadata** is information about the chunk rather than the teaching text itself. Useful fields might include source identifier, document version, section title, position and permitted audience. Depending on an approved design, a source locator may let a reviewer find the original passage. A title alone is not a reliable unique identity, and a filename or folder does not enforce access.

Metadata also supports lifecycle actions: when a source is corrected or withdrawn, an authorised process must locate its derived chunks. Track which source and transformation produced them, and test that replacing or removing one source does not leave stale copies or affect a different source. The index is a **derived artefact**, not the source of truth. Actual access, retention, deletion and technical design are separate decisions.

## Step 07 — Tutor exploration | Interaction

Ask the tutor: “Explain why overlapping chunks might help and also cause duplicates.” Then describe one example where a small chunk loses a condition and one where a very large chunk contains unnecessary information. If your answer implies an exact chunk size is always correct, revisit the trade-off rather than memorise a number.

## Step 08 — Compare two chunkers | Guided formative activity

1. Create a short fictional document with headings, a rule and an exception. Give it a fictional source ID and version.
2. Specify two simulated splitters: fixed-length and heading-aware. Ask a coding agent to explain its proposed logic and tests before generating code.
3. Predict which chunks contain the complete rule. Check size limits, traceable metadata, empty sections, repeated processing and a simulated source change. Do not include real organisational files, private vault content or personal data.
4. When an authorised environment exists, inspect and run the tests. Record actual chunks and one trade-off; do not treat a mock result as evidence of live infrastructure.

## Step 09 — Understanding check and continuation | Check

What decisions happen before a source is admitted? Why can a chunk be accurate text yet misleading in isolation? How do metadata and idempotency help when a source changes? Revisit or ask for a different explanation as needed. The next lesson examines how a system finds candidate chunks.

## Source and release notes

The original chapter, source citations and historical examples are retained in the legacy archive for attribution and comparison. This approved adaptation does not claim word-for-word equivalence or reproduce every original lab detail. Check accuracy, source currency, rights, accessibility and suitability for beginners before learner release. No external AI service, live dataset, coding agent, sandbox, voice or learner access is authorised by this document.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Adapted existing F2 teaching into ordered English-lesson steps, with technical explanation and safe formative practice for review. |
| v0.1 | 2026-11-23 | Founder reviewed and approved the written lesson as authored; source, practice, scripts and release gates remain separate. |

| v0.1 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
