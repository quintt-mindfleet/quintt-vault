---
title: "Academy Persona Source Design — Payments, invitations, entitlement and credit"
version: "0.1"
status: draft
---

# Payments, invitations, entitlement and credit

**Candidate source-family design, not permission to ingest or share data.** Read with [[academy-corpus-and-persona-knowledge-boundary-v1.2]], [[academy-tech-choice-persona-model-retrieval-v0.1]] and [[academy-lifecycle-payment-invitation-v0.1]]; [[academy-lifecycle-removal-credit-v0.1]]. Existing locked controls and outstanding ADR reconciliation take precedence.

**Potential source and purpose:** authorised support or representative operations may need particular order, invitation, entitlement or credit facts. Financial evidence, recipient data and other organisations’ transactions are not a general-purpose corpus.

**Admission and authoritative version:** separate claimed purchase, verified payment, Academy invitation issue/queue, delivery outcome, programme start and credit origin/expiry. Define source owner and approved purpose for each; records may change or be reconciled, so a static embedding must not determine present eligibility or balance.

**Retrieval proposal:** use a permission-checked current structured operation for the specific user and transaction; a persona may explain approved rules but cannot infer a verified payment or create an entitlement from a document match. A provider timeout remains unknown. Invitation expiry is anchored to Academy issue/queue; credit keeps the original same-programme expiry and FQP pathway restrictions.

**Candidate negative checks:** cross-organisation order lookup; paid claim from a forged event; stale invitation state; two half credits with different expiries; an uncertain payment presented as success. No tests have run.

**Open:** provider and event verification, credit valuation/pre-start expiry, transaction/retention policy and permitted support fields.

## Common lifecycle and decision gates

Inventory → classify and determine permitted purpose → obtain applicable human/source approvals → convert with lineage → admit only to approved destinations → recheck current actor, persona, task, source and object/tool authority at use → handle correction, withdrawal and propagation → retain minimised evidence under approved rules. This is a candidate logical sequence, not a selected pipeline or proof of compliance. Index or model output is never an authoriser; prompt content cannot grant access. Provider, model, region, embeddings, storage and processing terms are unselected. No production data processing, installation or tests are authorised.
