---
title: "Academy Build Design — API operation envelope and result matrix"
version: "0.1"
status: draft
---

# API operation envelope and result matrix

> Connected working draft following [[academy-operation-level-platform-design-batch-approval-v1.0|D-559]]. Approved requirements prevail; unresolved choices, candidate records and unexecuted tests are not implementation, operational or release authority.

## Shared request and outcome contract

Client supplies an operation-specific payload, request correlation and, where required, an idempotency key. The server authenticates independently and injects trusted human/persona/service identity, active account, current relationship/organisation, task and purpose. These are logical fields, not an approved JSON format or HTTP API. Never trust a client-supplied identity, role, scope, price, entitlement or clock value as authority. For each operation validate → establish context → enforce specific resource/action policy → call owner → persist eligible local state and trace → return only authorised minimal outcome. Failed required policy or trace does not allow protected effects. Recheck at delayed execution and before consequential effect.

Outcome vocabulary follows [[academy-developer-design-shared-conventions-v1.1|approved shared conventions]]: `confirmed` (named local or evidenced effect only), `pending`, `denied`, `needs_context`, `unavailable`, `uncertain`; not all are approved wire codes. Responses must not reveal account existence or private policy facts to an unauthorised party. Separate correlation from an idempotency identity; bind applicable keys to actor, operation, scope and payload fingerprint, and authorise access to previously stored outcomes.

| Candidate operation | Minimal logical request | Ownership / confirmed effect | Needs context / uncertain case |
|---|---|---|---|
| `context.select` | account selection and purpose | Auth resolves an actually linked context; no history transfer | Inactive or ambiguous context blocks dependent action. |
| `role.assign` | target, approved template version, scope | Auth/organisation validates human delegator and records scoped assignment | Scope or authority missing → no assignment; persona suggestion alone cannot assign. |
| `invitation.issue` | organisation, address reference, selected programmes | Organisations confirms reservation and issue/queue clock locally | Failed/unknown email delivery does not undo issuance or restart clock. |
| `invitation.accept` | invitation and invited account | Organisations accepts before 168h boundary; sponsored AG acceptance anchor | Expiry/cancel race must yield one valid transition. |
| `payment.verify` | purchase and evidence reference | Payments verifies evidence; entitlements evaluate access independently | Provider uncertainty or conflicting evidence → pending/review, not forced purchase. |
| `programme.start` | account, programme/version and deliberate start | Entitlements confirms eligible FDE/FQP start and anchor | Unmet eligibility is not a start; do not infer from preview. |
| `lesson.read` / `progress.record` | lesson/version and permitted activity | Curriculum/Learning enforce entitlement and record attributable activity | Missing authority blocks protected content; progress ≠ formal pass. |
| `persona.request` / `task.status` | persona, purpose and request | Persona coordination returns authorised factual task outcome | Denied persona access routes via Nex to Founder; a failed check differs from denial. |
| `assessment.submit` / `human.review` | permitted evidence version / authorised human decision | Assessment records submission and human outcome | Missing evidence, reviewer or unclear window → human determination, no invented pass. |
| `credit.remove` / `credit.apply` | authorised allocation/removal or credit references | Entitlements computes approved bands and prevents duplicate consumption | Missing original expiry, valuation, transaction race remain open; no guessed use. |

Exact transport, endpoint names, status codes, pagination, representation and provider signatures remain design decisions. Candidate tests: spoofed claims, duplicate key with changed payload, inaccessible prior result, cross-org reads, remote effect timeout and unsafe error. None executed.

**Further working detail:** [[academy-api-interaction-contracts-batch-v0.1|25 API interaction contracts]] are approved at working scope (D-626) and detail consumer requests, authorised responses, current guards and uncertainty handling; no protocol, endpoints or product tests are selected.
