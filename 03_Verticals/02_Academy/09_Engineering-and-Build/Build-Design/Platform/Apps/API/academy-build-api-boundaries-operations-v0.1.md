---
title: "Academy Build Design — API boundary and operation catalogue"
version: "0.1"
status: draft
---

# API boundary and operation catalogue

> **Working draft, not approved design or implementation.** This expands the D-557 working-design cohort and prior approved requirements. It does not authorise code, services, database changes, test execution, production data or release. All candidate tests are unexecuted.

## Boundary and request pipeline

The API is an app inside the approved Platform repository, not a separate repository. It accepts requests from authorised clients and coordinates module operations; it does not trust client claims about actor, organisation, role, persona or entitlement. Recommended sequence: validate request shape → authenticate and build trusted server context → establish current account/purpose/resource → independently check the exact operation and scope → invoke the owning module → persist permitted local effects and evidence → report only the confirmed outcome. Unknown or unavailable permission/required trace fails closed for the affected operation. Recheck current authority when an action is delayed or occurs after approval. DB, file, service, model and tool boundaries require independent checks.

## Candidate operation catalogue — semantic, not endpoints

| Operation | Owning module and essential input | Outcome / non-negotiable boundary |
|---|---|---|
| Select account context | Auth: authenticated actor, selected account/organisation | Current permitted context or needs-context/deny; no implicit B2C↔B2B history transfer. |
| Issue / accept invitation | Organisations: organisation, selected programme entitlement, candidate reference / token | Issued/accepted only after scoped verification, payment and seat checks; 168 hours from issue/queue, invalid at or after expiry; do not reset for delayed delivery. |
| Obtain access / initiate paid FDE or FQP | Entitlements: actor, programme, current trusted evidence, explicit eligible start where applicable | Scoped allow/deny/pending and accurate separate clock; deliberate FDE bundle and paid FQP start after eligibility. |
| Read published lesson / record progress | Curriculum + Learning: lesson/version, account, action | Authorised published content or safe denial; free first-two-lesson and FDE prerequisite rules; progress is not a formal pass. |
| Start persona work / inspect its status | Persona: request, purpose, scoped context | Accepted/working/awaiting/confirmed/failed/uncertain as supported; check each recipient/tool; never claim action occurred without evidence. |
| Receive payment evidence | Payments: verified provider event/reference, order context | Confirmed/review/uncertain; independently reconcile access; duplicates do not create duplicate effects. |
| Submit / review assessment | Assessment: evidence reference, eligible learner / authorised independent human reviewer | Versioned submission or human outcome; model recommendation is not a pass; secure files separately. |
| Request Founder review of actual persona denial | Governance + persona: denial event, minimum necessary context | Pending until Founder request-specific decision; recheck privacy and authorisation before execution. |
| Send support / inspect status | Support: user-scoped case and approved context | Case state or handoff without automatic exposure of private chats, assessment answers or sensitive data. |

## Failure, privacy and verification

Follow [[academy-developer-design-shared-conventions-v1.1|shared conventions]] for proposed outcomes and retry semantics; expose a safe error without revealing account existence or sensitive security detail. Correlation is not idempotency. For a state-changing operation, bind an idempotency key to authorised actor, operation, scope and payload fingerprint; repeated changed payload conflicts, and viewing prior results still requires current permission. Local commit and external effects are separate. Candidate checks: actor spoofing, cross-org reads, denied-vs-unavailable policy, payment replay, invitation expiry edge, response timeout after side effect and current context revocation. **Not executed.** API protocol, wire schemas, exact route structure, pagination, limits and applicable OpenAPI tooling remain open; do not invent contracts or approve packages here.
