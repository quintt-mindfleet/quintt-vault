---
title: "Academy Persona Source Design — Learner activity, progress and conversations"
version: "0.1"
status: draft
---

# Learner activity, progress and conversations

**Candidate source-family design, not permission to ingest or share data.** Read with [[academy-corpus-and-persona-knowledge-boundary-v1.2]], [[academy-tech-choice-persona-model-retrieval-v0.1]] and [[academy-lifecycle-content-learning-v0.1]]; [[academy-experience-requirements-learning-progress-v0.1]]. Existing locked controls and outstanding ADR reconciliation take precedence.

**Potential source and purpose:** the learner’s progress, notes or conversation context may support a permitted learning or support task. A programme lesson and a learner’s personal information are different classes of source; neither a shared programme nor a reporting relationship permits broad access.

**Admission and authoritative version:** identify source owner, user/account relationship, purpose, version, collection basis, visibility, retention and applicable learner approval. Actual chat history is not automatically admitted, embedded, shared, used to train models or retained indefinitely. Unknown permission blocks use.

**Retrieval proposal:** authorised structured progress is the source for current status; retrieve minimal permitted conversation context only for the approved purpose and recipient, with a fresh check before handoffs. Progress is not assessment. Context-specific authorisation applies across personal and sponsored activity.

**Candidate negative checks:** one learner asks for another's notes; sponsor requests private chats based only on reporting; old context survives withdrawal or changed permission; a persona claims a progress percentage is a human pass. All unexecuted.

**Open:** personal-data notices/consent where applicable, actual memory scope, retention, deletion and visibility, and permitted support exceptions.

## Common lifecycle and decision gates

Inventory → classify and determine permitted purpose → obtain applicable human/source approvals → convert with lineage → admit only to approved destinations → recheck current actor, persona, task, source and object/tool authority at use → handle correction, withdrawal and propagation → retain minimised evidence under approved rules. This is a candidate logical sequence, not a selected pipeline or proof of compliance. Index or model output is never an authoriser; prompt content cannot grant access. Provider, model, region, embeddings, storage and processing terms are unselected. No production data processing, installation or tests are authorised.
