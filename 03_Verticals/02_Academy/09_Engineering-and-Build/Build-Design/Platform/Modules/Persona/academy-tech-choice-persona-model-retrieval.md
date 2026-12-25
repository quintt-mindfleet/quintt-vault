---
title: "Academy Build Design — Persona model and retrieval decision preparation"
version: "0.1"
status: draft
---

# Persona model and retrieval decision preparation

> **Decision-preparation draft, not an approved stack, package selection or development authority.** Applies [[academy-record-integrity-design-packs-approval-v1.0|D-563]] at its stated scope. Previously approved Academy requirements and later controlled amendments remain authoritative.

## Decision to make

A persona is a Quintuple AI identity; a model is a provider/runtime capability, not the persona or authoriser. No model, provider, embedding model, vector store, prompt framework or external data sharing is selected. Compare candidates **per permitted task and data classification**, not a single model for every job.

| Requirement | Evidence needed before selecting a provider/model |
|---|---|
| Data location and handling | India learner-data storage and AI-processing target; verify actual region, routing, retention, terms, subprocessors and permitted use. The US/EU exception is limited to fictional educational project processing, not general learner data. |
| Capability and cost | Relevant authorised language/task quality, latency, token/usage limits, error behaviour and actual costs under a planned workload. |
| Security and oversight | Independently enforced tool/data permissions, scoped context, no unapproved training on learner data, prompt-injection defence and observable outcomes. |
| Availability and portability | Version lifecycle, stable API, fallback permissions and location, ability to recover and test without exposing protected data. |
| Retrieval | Authorised published source/version and permitted purpose; independently check each database/object/tool. Index similarity does not grant access or replace source lineage. |

A provider-independent adapter is a **candidate design**, not an instruction to make an unnecessary separate service or hide provider-specific limitations. If an external call times out, do not invent a successful action; reconcile where applicable. Candidate failure/negative tests include cross-org data, withdrawn content, denied persona request → Nex → Founder, provider outage and stale embedding. All unexecuted. Quantified evaluation, consent/notice and model/provider approval remain open.
