---
title: "Academy Build Design — Cross-module contracts and shared conventions"
version: "0.1"
status: draft
---

# Cross-module contracts and shared conventions

> **Working draft, not approved design or implementation.** This expands the D-557 working-design cohort and prior approved requirements. It does not authorise code, services, database changes, test execution, production data or release. All candidate tests are unexecuted.

## Contract boundary

Interfaces describe module responsibilities without assuming network deployment. Contracts may be implemented as in-process interfaces initially; a future service split requires separately approved authentication, transport, versioning, failure handling and data-ownership decisions. The contract package holds stable interface definitions, not shared unrestricted data access or a place to centralise every domain rule.

| Contract | Provider → consumer | Required input / output | Invariant |
|---|---|---|---|
| Evaluate policy | Auth → API / modules / tools | Trusted actor and purpose, scope, exact resource and operation → allow, deny, needs context or unavailable | No client-provided claims become authority; denial differs from failed check. |
| Resolve entitlement | Entitlements → Learning / persona / API | Account, programme, operation, current context → eligible state and evidence reference | Paid access and programme clock are programme-specific; cannot create permission by knowledge of a record. |
| Resolve published curriculum | Curriculum → Learning / persona | Approved version and permitted purpose → authorised content reference | Independent protected source and file checks; no unapproved or withdrawn content bypass. |
| Submit evidence / outcome | Assessment → Qualifications | Submission version, authorised independent human decision → recorded outcome | AI output and learning progress do not grant qualification. |
| Check payment | Payments → Entitlements | Order/reference and verified provider evidence → verified/pending/uncertain | Reconciliation does not make remote effects locally atomic. |
| Persona handoff / denial | Persona/Governance → authorised recipient | Defined task, minimum context, current policy outcome → result or denial evidence | Recipient reauthorised; actual persona denial remains routed to Nex and Founder. |
| Business event intent | Domain → Communications | Approved event and permitted scope → traceable dispatch intent/outcome | Intent is not delivery; user consent/privacy rules independently apply. |

## Contract evolution and candidate checks

Keep domain meaning, provider, consumer, data sensitivity, authoritative source, required actor/purpose, side effects, idempotency, validation and safe errors explicit per operation. Recommend versioned contracts with compatibility review and tests across provider and consumer; exact versioning scheme, wire protocol and types are not yet selected. A field used for correlation is not a permission or idempotency key. Candidate checks: incompatible version, changed payload under same key, missing context, partial dependency failure and duplicate event. Unexecuted.
