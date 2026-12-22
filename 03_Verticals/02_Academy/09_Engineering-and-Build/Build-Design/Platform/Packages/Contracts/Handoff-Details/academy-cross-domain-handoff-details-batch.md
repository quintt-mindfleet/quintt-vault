---
title: "Academy — Cross-Domain Handoff Details"
version: "0.1"
status: draft
---

# Cross-domain handoff details — eight drafts

Following [[academy-technical-options-batch-approval-v1.0|D-573]], these eight connected designs, approved at working scope under [[academy-cross-domain-handoff-details-approval-v1.0|D-574]], expand existing [[academy-cross-domain-contract-packs-batch|approved working contract packs]] with owner responsibilities, logical facts, outcomes, failure handling and examples. They are not a new protocol or a complete requirements catalogue.

| Handoff | Logical owners |
|---|---|
| [[academy-handoff-context-policy|Trusted context to policy decision]] | Auth → domain owners / policy enforcement |
| [[academy-handoff-verified-payment|Payment verification to entitlement]] | Payments → Entitlements / Organisations |
| [[academy-handoff-invitation-accept|Invitation acceptance to programme clock]] | Organisations → Entitlements / Communications |
| [[academy-handoff-completion-eligibility|Verified AG completion to FDE eligibility]] | Assessment / Qualifications → Entitlements / Learning |
| [[academy-handoff-progress-removal|Progress snapshot to formal removal and credit]] | Learning → Organisations / Entitlements |
| [[academy-handoff-source-retrieval|Published source to persona retrieval]] | Curriculum / source owners → Persona / tools |
| [[academy-handoff-assessment-outcome|Evidence and human decision to qualification]] | Assessment → Qualifications / role assignment |
| [[academy-handoff-event-dispatch|Business event to communications and recovery]] | Domain event owner → Communications / support |

Each handoff requires independent current authority, appropriate evidence and truthful pending/unknown results. Full frontend, physical schemas, tools, contracts, test plans and Tech PMO remain to be finalised. No selected tools, development, tests or release follow from this batch.

**Further working detail:** [[academy-domain-event-contracts-batch|25 domain event contracts]] are approved at working scope (D-629) and specify source facts, minimal payload references, consumers, independent current checks and recovery; no broker, wire schema or tests are selected.
