---
title: "Academy Persona Source Design — Support, sensitive cases and denial records"
version: "0.1"
status: draft
---

# Support, sensitive cases and denial records

**Candidate source-family design, not permission to ingest or share data.** Read with [[academy-corpus-and-persona-knowledge-boundary-v1.2]], [[academy-tech-choice-persona-model-retrieval-v0.1]] and [[academy-lifecycle-persona-denial-v0.1]]; [[academy-experience-requirements-support-recovery-v0.1]]. Existing locked controls and outstanding ADR reconciliation take precedence.

**Potential source and purpose:** approved support knowledge, scoped account facts and properly authorised safety/denial case records serve distinct tasks. A support article does not grant access to a private case, and case contents must not become general persona knowledge.

**Admission and authoritative version:** identify case owner, affected user, permitted support purpose, sensitivity, approval and existing limited exceptions, review state and retention. Denial records must preserve individual events and appropriate protected evidence, while minimising sensitive content.

**Retrieval proposal:** restrict case access by current authorisation, necessary purpose and applicable learner approval or existing exception; check independent object and tool access. Every actual persona denial remains blocked and routes via Nex to Founder; a scoped Founder decision does not bypass privacy or learner approval.

**Candidate negative checks:** support role used as blanket private-chat access; denial omitted from Founder routing; repeated event lost through grouping; unauthorised persona retrieves safety case; stale approval reused. Unexecuted.

**Open:** case categorisation, approval flows, urgency/fallback, lawful basis, retention, reviewer capacity and notification.

## Common lifecycle and decision gates

Inventory → classify and determine permitted purpose → obtain applicable human/source approvals → convert with lineage → admit only to approved destinations → recheck current actor, persona, task, source and object/tool authority at use → handle correction, withdrawal and propagation → retain minimised evidence under approved rules. This is a candidate logical sequence, not a selected pipeline or proof of compliance. Index or model output is never an authoriser; prompt content cannot grant access. Provider, model, region, embeddings, storage and processing terms are unselected. No production data processing, installation or tests are authorised.
