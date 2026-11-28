---
title: "FDE Module 1 — Source and Lesson Review"
type: vertical-kb
status: locked
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-programme-source-and-review-register-v0.2]]"
  - "[[fde-m01-module-overview-v0.1]]"
  - "[[fde-m01-u01-l01-python-as-an-integration-language-v0.1]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|F1.1.1_Python-as-an-Integration-Language]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|F1.1.2_TypeScript-and-JSON-Contracts]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|F1.1.3_Git-Tests-and-Repeatability]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|F1.2.1_HTTP-Service-Basics]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|F1.2.2_Async-and-Production-Hygiene]]"
  - "[[fde-legacy-removal-and-history-index-v0.1|F1.2.3_Model-Internals-and-Selection]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/01_Modules/Module-01-Foundations-and-Core-Engineering/fde-m01-source-and-lesson-review-v0.1.md"
tags: [academy, fde, lesson-review, source-lineage, locked]
---

# FDE Module 1 — Source and Lesson Review

> Historical FDE source references in this document now link to the pre-removal Git snapshot. This pointer update does not amend the substantive content. See [[fde-legacy-removal-and-history-index-v0.1]].


**Founder-approved and locked F1 content.** The Founder reviewed and approved F1. Earlier references to draft review describe the pre-approval stage; technical/source checks, practice authoring, tutor scripts, audio and learner-release gates remain separate.


**Draft review and migration record.** The Founder approved FDE's programme definition and requested AG-style organisation with minimal improvements, not blanket rewriting. The first pilot was accepted by the Founder; five additional lesson adaptations are now drafted. Source observations below are a bounded review, not an independent technical or legal audit.

## Organising without breaking source lineage

The existing `01_Canon/F1-Foundations-and-Core-Engineering/` files remain in place, with existing filenames, references and generated learner packs unchanged. The organised `01_Modules/Module-01-Foundations-and-Core-Engineering/Unit-01-Integration-Programming-Foundations/` contains a **new draft adaptation** with a distinct name and explicit source link. It is not a move or silent supersession. Original learner packs are derived from earlier content, not automatically updated or suitable for release. A complete source-to-target mapping, references, derivative packs and treatment of originals must be agreed before physical migration or retirement.

## Source-level observations

| Source | Useful content to preserve | Initial finding and next action |
|---|---|---|
| [F1.1.1_Python-as-an-Integration-Language](https://github.com/quintt-mindfleet/quintt-vault/blob/436e513518d78701440f36d52e6a0a2b5344f632/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/Archive/Legacy-Reference/01_Canon/F1-Foundations-and-Core-Engineering/F1.1.1_Python-as-an-Integration-Language.md) | Functions, dictionaries, exceptions, type hints, runtime validation, reproducibility and an eight-case normaliser exercise. | [[fde-m01-u01-l01-python-as-an-integration-language-v0.1|Pilot adaptation]] adds beginner explanation, agent-assisted checking and a fictional example. It retains the eight test categories, contract reasoning and repository safety as educational content, while omitting unverified live-platform claims. This is an adaptation with meaningful changes; Founder review is needed, not a claim of identical lesson substance. Check original detailed code examples and exercise against the adaptation before approval. |
| [F1.1.2_TypeScript-and-JSON-Contracts](https://github.com/quintt-mindfleet/quintt-vault/blob/436e513518d78701440f36d52e6a0a2b5344f632/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/Archive/Legacy-Reference/01_Canon/F1-Foundations-and-Core-Engineering/F1.1.2_TypeScript-and-JSON-Contracts.md) | TypeScript contracts, JSON at boundaries and runtime validation; safe-parser exercise. | Existing chapter is substantial; verify beginner scaffolding, agent-assisted execution, environment assumptions and fictitious examples before adaptation. |
| [F1.1.3_Git-Tests-and-Repeatability](https://github.com/quintt-mindfleet/quintt-vault/blob/436e513518d78701440f36d52e6a0a2b5344f632/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/Archive/Legacy-Reference/01_Canon/F1-Foundations-and-Core-Engineering/F1.1.3_Git-Tests-and-Repeatability.md) | Repository history, test behaviour, secret handling and reproducibility. | Source lab refers to a TypeScript parser from F1.1.2 but shows a Python `parse.py` layout; reconcile languages and test commands, not merely rename it. The listed test counts total 16, but their applicability to both languages and the source's requirement for each category for each module need to be checked when the exercise is adapted. Existing capstone and fixed assessment statements are not approved FDE rules. |
| [F1.2.1_HTTP-Service-Basics](https://github.com/quintt-mindfleet/quintt-vault/blob/436e513518d78701440f36d52e6a0a2b5344f632/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/Archive/Legacy-Reference/01_Canon/F1-Foundations-and-Core-Engineering/F1.2.1_HTTP-Service-Basics.md) | Requests/responses, status codes, validation, errors and testable service contracts. | Preserve technical content; explain the HTTP/HTTPS distinction and basic request flow for beginners. Existing lab assumes a specific environment and assessment; verify instead of promising it. |
| [F1.2.2_Async-and-Production-Hygiene](https://github.com/quintt-mindfleet/quintt-vault/blob/436e513518d78701440f36d52e6a0a2b5344f632/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/Archive/Legacy-Reference/01_Canon/F1-Foundations-and-Core-Engineering/F1.2.2_Async-and-Production-Hygiene.md) | Concurrency, timeouts, retries, idempotency and reliability. | Preserve the technical ideas, give beginners the vocabulary and avoid treating agent-generated code or illustrative latency as production evidence. Review lab instructions and safe execution. |
| [F1.2.3_Model-Internals-and-Selection](https://github.com/quintt-mindfleet/quintt-vault/blob/436e513518d78701440f36d52e6a0a2b5344f632/03_Verticals/02_Academy/07_Programmes/02_Forward-Deployed-Engineer-Programme/Archive/Legacy-Reference/01_Canon/F1-Foundations-and-Core-Engineering/F1.2.3_Model-Internals-and-Selection.md) | Model selection, trade-offs, evaluation, routing and limits. | Contains extensive historical Academy platform claims and internal teaching-instance assumptions in addition to a live-platform section. Assess each in context and replace with authorised fictional or generally applicable examples where appropriate; do not expose internal configurations or infer live infrastructure. |

The table reflects heading and targeted section inspection, not a complete correctness review of all five pending chapters. All six source chapters contain an old `MindFleet Integration Map` asserting live platform details or learner access. Learners must not be promised access to an internal system, and unverified internal implementation claims must not simply be renamed; retain teaching methods with suitable fictional or independently verified examples. Source citations, legal/data claims, language/tool versions and licensing need checks before learner release.

## Approved direction and outstanding work

The English written lessons remain substantive: teach the concept first, then use a coding agent as an aid in formative practice. The single continuing fictional project and GitHub repository are separately authored practice; this pilot's fictional record is illustrative and is not yet that approved project. Internal tutor guidance and separately approved English voice scripts follow written-lesson review. No source deletion, external repository access, sandbox build, audio, live delivery or change to locked Academy architecture occurs here.

The five remaining lessons and module overview are ready for Founder review. Both units now have adapted lesson drafts; the original sources remain in place. Detailed practice and physical source migration are unfinished; programme timing and assessment remain open. The adaptations condense portions of the original technical chapters and should be checked against the originals for substantive omissions before approval; this is not a claim that every example or lab was retained.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Recorded F1 source inspection, non-destructive organisation, first lesson adaptation and remaining work. |
| v0.1 | 2026-11-23 | Added five draft lesson adaptations and flagged content condensation, remaining source review and unchanged original materials. |
| v0.1 | 2026-11-23 | Founder reviewed and approved F1; learner release and operational gates remain separate. |

| v0.1 | 2026-11-23 | Repointed removed FDE legacy source references to the preserved Git snapshot; substantive content unchanged. |
