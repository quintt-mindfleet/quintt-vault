---
title: "Academy — Data dictionary — Content, progress, audio and memory"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-data-dictionary-content-learning-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-content-learning-delivery-detailed-specification-v1.3]]", "[[academy-ai-teaching-knowledge-detailed-specification-v1.5]]", "[[academy-logical-data-lifecycle-specification-v1.2]]", "[[academy-component-specification-authoring-plan-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Data-Model/academy-data-dictionary-content-learning-v1.0.md"
tags: [academy, developer-requirements, data-dictionary, locked]
---

# Data dictionary — Content, progress, audio and memory

> **Founder-approved selected requirements authoring (D-461), not permission to build or use systems.** Existing approved sources take precedence; this document records approved bounded details, not amendments to other locked sources. Candidate checks are unexecuted. Component/record names are logical, not mandated services or tables. The completed programme and tutor-script files remain locked inputs, not subject to routine re-review.

## Logical record dictionary

R means a logically necessary fact for the named record or transition; C means conditional when applicable. These are functional needs, not physical column choices, a legal basis, or permission to collect data.

| Logical record and relationships | Facts and conditionality | Invariants, lifecycle and access |
|---|---|---|
| Programme/lesson version | R: programme, lesson/sequence, version, approval/publication state; C: authorised correction/dependencies. | Written English authoritative, fixed programme order; metadata is not content permission. CD-01/02/05. |
| Script and audio revision | R: approved script/version linked to written source; C: audio revision, QC/approval and upload facts only when actually generated. | Preserve previous versions, no overwrite; a planned path is not a recording. CD-12–19; LD-07. |
| Content access context | R: account, requested lesson/version/type, permission and applicable entitlement; C: verified AG completion for later FDE. | Free first two lessons text/audio, no teaching Tutor; later FDE requires full AG completion. SC-06/07. |
| Learning progress | R: account, programme/version and authorised activity/progress; C: saved position and correction provenance. | Same-account/version preview progress preserved after purchase; no implicit cross-account history transfer. OE-11/20. |
| Optional preference | R: account scope, relevant preference and authorised purpose; C: programme scope, provenance, correction/removal or opt-out. | Not full chat, formal evidence or audit; no automatic cross-account transfer. TK-06/07. |
| Tutor interaction reference | R: attributable actor, purpose, scoped outcome and required trace; C: content only if separately justified and authorised. | No default full conversation capture; model output cannot rewrite approved lessons. TK-11/13; SG-08/09. |

## Relationships, lifecycle and safeguards

Lesson, script and audio have independent version relationships. Progress, memory, chat and assessment are separate categories with independently authorised access and handling. No actual audio, provider approval, storage or publication is assumed. Notice, lawful basis, retention, deletion, accessibility and publication mechanics require review.

**Unexecuted scenarios:** new audio preserves older revision and links source version (LD-T07); stopping optional memory does not erase required evidence (LD-T08); metadata does not grant protected lesson (SC-T08).

## Remaining decisions and authority

Open technical, privacy, retention, operating and provider choices cannot be settled by these logical descriptions. Obtain the relevant decisions and qualified review before operational use. No real records, provider, environment, model, database, tests or learner activity were accessed or run. The earlier [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] remains separately pending.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded developer-facing requirements; no operational activity. |
| v1.0 | 2026-11-23 | Founder approved this selected authoring artifact (D-461); open technical choices and later operational authority remain separate. |
