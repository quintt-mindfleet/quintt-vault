---
title: "Academy — Cross-Domain Contract Packs"
version: "0.1"
status: draft
---

# Cross-domain contract packs — connected batch

Following [[academy-operation-record-policy-evidence-batch-approval-v1.0|D-561]], these **eight working contract packs** expand 32 selected operations into request facts, trusted owner checks, factual outcomes and guards. They are not final protocol payloads, an exhaustive operation catalogue, implementation or test evidence. Preserve all earlier locked requirements and open choices.

| # | Pack | Primary ownership / dependencies |
|---|---|---|
| 1 | [[academy-build-contract-identity-role-context-v0.1|Identity, context and roles]] | Auth, Organisations, Persona |
| 2 | [[academy-build-contract-organisation-invitation-v0.1|Organisations, seats and invitations]] | Organisations, Entitlements, Communications |
| 3 | [[academy-build-contract-payment-dispatch-v0.1|Payment and communications]] | Payments, Entitlements, Communications |
| 4 | [[academy-build-contract-programme-clock-v0.1|Programme clocks and eligibility]] | Entitlements, Learning, Organisations |
| 5 | [[academy-build-contract-removal-credit-v0.1|Formal removal and credit]] | Entitlements, Learning, Organisations |
| 6 | [[academy-build-contract-content-learning-v0.1|Curriculum and learning]] | Curriculum, Learning, Persona |
| 7 | [[academy-build-contract-persona-handoff-v0.1|Persona work and Founder review]] | Persona, Auth, Governance |
| 8 | [[academy-build-contract-assessment-support-v0.1|Assessment, support and oversight]] | Assessment, Qualifications, Support, Governance |

## Example boundary trace — sponsored learner

1. Auth establishes current actor and organisation context; Organisations checks verified representation, selected entitlements, applicable payment approval and available seat.
2. Academy issues/queues the invitation with trustworthy event evidence; its 168-hour clock starts at that event, not email delivery or an uncommitted preparation. A local dispatch intent is not proof of external delivery.
3. The learner accepts strictly before expiry in an eligible separate sponsored account. Sponsored AG begins at acceptance. FDE bundle access has its own deliberate eligible start after verified full AG completion.
4. Learning requests current entitlement and the correct published lesson; persona, database and file boundaries check permissions independently. Formal assessment and later human outcome remain distinct from progress.

## Still open

Actual contracts, per-resource rules, schema/constraints, provider and package versions, precise dependency sequence, FQP pre-start removal-credit expiry, credit consumption race, retention, frontend interaction and other recorded choices remain to be designed or selected. The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO register]] tracks detailed status; the [[academy-tech-pmo-executive-dashboard-v0.1|executive dashboard]] reports its categories. Do not infer that a contract draft has executed a test or authorises development. Founder approval of the completed Tech PMO remains the development green flag.
