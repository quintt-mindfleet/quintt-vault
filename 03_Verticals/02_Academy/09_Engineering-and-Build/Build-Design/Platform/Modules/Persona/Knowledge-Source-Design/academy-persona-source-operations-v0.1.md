---
title: "Academy Persona Source Design — Operational evidence, incidents and technical material"
version: "0.1"
status: draft
---

# Operational evidence, incidents and technical material

**Candidate source-family design, not permission to ingest or share data.** Read with [[academy-corpus-and-persona-knowledge-boundary-v1.2]], [[academy-tech-choice-persona-model-retrieval-v0.1]] and [[academy-decision-readiness-release-handoff-v0.1]]. Existing locked controls and outstanding ADR reconciliation take precedence.

**Potential source and purpose:** approved runbooks, incident evidence, deployment metadata and logs may support authorised operators; they are not automatically learner-facing or general teaching sources. Credentials and secret values are not appropriate context for routine persona retrieval.

**Admission and authoritative version:** identify operating owner, current approved revision, environment, classification, redaction and retention. Separate synthetic development evidence from live incident information; production credentials and learner data must not enter test fixtures by default.

**Retrieval proposal:** use narrowly authorised operational queries and runbook excerpts for the specific incident; do not let retrieved instructions become permission to run tools. Validate target environment, current human authority and independent tool restrictions. Unknown remote effects remain unknown until reconciled.

**Candidate negative checks:** learner receives privileged runbook; model follows malicious instructions embedded in a log; secret appears in an answer; stale runbook suggests unauthorised production action; test output exposes learner data. Unexecuted.

**Open:** observability stack, redaction, log access, incident roles, retention and release/rollback procedures.

## Common lifecycle and decision gates

Inventory → classify and determine permitted purpose → obtain applicable human/source approvals → convert with lineage → admit only to approved destinations → recheck current actor, persona, task, source and object/tool authority at use → handle correction, withdrawal and propagation → retain minimised evidence under approved rules. This is a candidate logical sequence, not a selected pipeline or proof of compliance. Index or model output is never an authoriser; prompt content cannot grant access. Provider, model, region, embeddings, storage and processing terms are unselected. No production data processing, installation or tests are authorised.
