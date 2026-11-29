---
title: "Academy — Model and external-integration boundaries"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-infrastructure-models-and-integrations-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-infrastructure-design-batch-v1.0]]", "[[academy-infrastructure-operations-detailed-specification-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/14_Infrastructure/Design-Requirements/academy-infrastructure-models-and-integrations-v1.0.md"
tags: [academy, infrastructure, design-requirements, locked]
---

# Model and external-integration boundaries

> **Founder-approved design requirements at stated scope (D-469); not authority to implement.** Existing approved sources govern. Candidate checks are unexecuted. No AWS/Supabase or other external resource was inspected or changed, and no service, infrastructure, database, repository, credentials, test, migration or deployment was created.

**Sources:** [[academy-persona-foundation-architecture-v1.0]]; [[academy-infrastructure-operations-detailed-specification-v1.1]] IO-03/04; [[academy-component-spec-payments-operations-v1.0]].

| Integration | Requirement | Open / failure |
|---|---|---|
| Persona/model | Check persona, task, user, scope and permitted context; disclose AI/handoff. Independently assess provider/model/fallback for location, terms, data handling and safety. | No production model selected; LiteLLM is local testing direction, not proof processing stays local. No learner-data provider training without explicit approval. |
| Payment | Verify trusted provider evidence independently; apply idempotent reconciliation. | Razorpay is a direction; client success or queued callback does not grant access. Uncertain outcome must not trigger duplicate charge or automatic entitlement. |
| Notifications | Check recipient, purpose, current active address and minimum content; distinguish queued/provider accepted/delivered/unknown. | Provider, response time, optional notice frequency and recovery are open. |
| External tools | Define written purpose, actor, action, data, credential, checks, duplicate prevention, safe failure and human-controlled changes. | Handoff is not a privilege transfer; no automatic new tool, cross-vertical reuse or provider fallback. |

India target covers learner-data storage/AI processing, including related handling; US/EU exception is limited to fictional educational projects. Provider and backup/log geography must be verified. **Candidate checks:** forged callback, duplicate callback, missing approval, unsafe fallback, location mismatch and tool credential excess. None executed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded infrastructure design requirements; decisions and execution remain separate. |
| v1.0 | 2026-11-23 | Founder approved the selected design requirements at stated scope (D-469); open choices and unexecuted checks remain. |
