---
title: "Academy Persona Source Design — Identity, membership and organisation facts"
version: "0.1"
status: draft
---

# Identity, membership and organisation facts

**Candidate source-family design, not permission to ingest or share data.** Read with [[academy-corpus-and-persona-knowledge-boundary-v1.2]], [[academy-tech-choice-persona-model-retrieval-v0.1]] and [[academy-lifecycle-identity-context-v0.1]]. Existing locked controls and outstanding ADR reconciliation take precedence.

**Potential source and purpose:** current user, account, organisational membership, role assignment and permitted scope may be needed to fulfil an authorised request. Identity information and private reporting data are not general knowledge for every persona.

**Admission and authoritative version:** treat live membership and policy status as authoritative operational facts; a cached or indexed profile is not a current grant. Determine source owner, trust, access purpose, change/revocation signals and retention before any representation is admitted.

**Retrieval proposal:** derive trusted actor/context through the authorised identity and policy boundary; request the minimum needed fact from the owner. Recheck before delayed action or a downstream handoff. Personal and sponsored contexts remain distinct. Role templates apply on authorised assignment; reporting lines do not inherit private communications or full rights.

**Candidate negative checks:** previous employer's membership after revocation; manager asks for private report conversation; user supplies another organisation ID in a prompt. A matching record cannot authorise itself. No checks executed.

**Open:** identity provider, precise delegation/relationship matrix, permitted persona fields, revocation propagation and audit detail.

## Common lifecycle and decision gates

Inventory → classify and determine permitted purpose → obtain applicable human/source approvals → convert with lineage → admit only to approved destinations → recheck current actor, persona, task, source and object/tool authority at use → handle correction, withdrawal and propagation → retain minimised evidence under approved rules. This is a candidate logical sequence, not a selected pipeline or proof of compliance. Index or model output is never an authoriser; prompt content cannot grant access. Provider, model, region, embeddings, storage and processing terms are unselected. No production data processing, installation or tests are authorised.
