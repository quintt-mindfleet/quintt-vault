---
title: "Academy Build Design — Logical record and integrity map"
version: "0.1"
status: draft
---

# Logical record and integrity map

> Connected working draft following [[academy-operation-level-platform-design-batch-approval-v1.0|D-559]]. Approved requirements prevail; unresolved choices, candidate records and unexecuted tests are not implementation, operational or release authority.

## Logical records and constraints

Candidate facts only; not physical schema, migrations, retention schedule or permission to build. Use the current domain dictionaries, [[academy-build-postgres-ownership-enforcement-v0.1|PostgreSQL build draft]] and later controlled amendments. UUIDs and names are conceptual; identifiers alone do not establish permission.

| Owner / record | Identity and scope facts | Integrity requirement / open design |
|---|---|---|
| Auth `actor`, `account_link`, `role_assignment` | actor kind; account; template/policy version; assigned scope; effective/end evidence | Distinguish human/persona/service; no implied human/persona credentials. Temporal role update, conflicts and retention need design. |
| Organisation `membership`, `invitation`, `seat_reservation` | organisation, invited address reference, programme selection, queue instant, 168h expiry, reservation | A pending invitation has a single reservation; acceptance/cancel/expiry and last seat cannot yield conflicting winners. Protect active B2B/B2C boundaries. |
| Payments `purchase`, `payment_evidence` | order, actor/context, provider event reference, verified status, purchase-time evidence | Payment evidence has independently checked provenance; duplicate events remain traceable without duplicate effects. Pricing/money scale open. |
| Entitlements `allocation`, `programme_clock`, `credit_event`, `credit_fraction` | account/programme/pathway, start evidence and expiry, weight-version snapshot, original fraction expiry | Same-programme halves only while both valid; FQP halves same pathway. Credit-at-pre-start expiry and consumption race require decision. |
| Curriculum `content_version`, `publication`, `asset_reference` | programme/lesson/version, source/review evidence, publication state, permitted asset reference | Published source/version controlled; object access not granted by database row or possession of key. Transition/rollback rules open. |
| Learning `activity`, `progress_evidence` | account, programme/version, activity and evidence | Same account/version free progress carry-forward; progress not formal assessment or capability. |
| Assessment `submission_version`, `review_assignment`, `human_outcome`, `credential` | learner, evidence version, authorised reviewer, human decision, credential state | Separate formal completion from certificate issuance and persona output; private evidence separately protected. |
| Persona/Governance `task`, `denial_event`, `review_decision`, `audit_event` | actor/persona, purpose, scope, operation, individual event, minimum evidence | Each actual persona denial retained and routed to Founder via Nex; ordinary roles do not rewrite audit. |
| Communications `dispatch_intent`, `delivery_evidence` | event reference, permitted recipient, state, attempt and factual receipt | Local intent is not proof of external delivery; do not assume exactly-once delivery. |

Candidate implementation constraints include appropriately scoped uniqueness, referential consistency, version/temporal guards, authorised correction and race-safe conditional transitions. Decide schema, trusted DB context, SQL policies, partitioning, retention and privileged/admin paths before implementation. Test direct DB, worker and file access separately. No tests executed.
