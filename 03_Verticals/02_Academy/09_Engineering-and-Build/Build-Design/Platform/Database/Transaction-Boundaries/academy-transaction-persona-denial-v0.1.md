---
title: "Academy Logical Transaction Boundary — Persona request denial and human review"
version: "0.1"
status: draft
---

# Persona request denial and human review

**Scope:** selected logical design for DT-03, DT-04, DT-12, DT-15; sources [[academy-walkthrough-revocation-persona-v0.1]]; [[academy-build-data-persona-safety-integrity-v0.1]] and [[academy-cross-domain-walkthrough-batch-approval-v1.0|D-571]]. Controlled requirements prevail. This is not a physical schema, approved isolation strategy or executable instruction.

**Operation and authority:** a persona attempts a scoped data or tool operation on behalf of a user. Independently evaluate current user, persona, purpose, relationships, skills and policy at every boundary. Founder is the human decision-maker for denied persona requests under the existing direction.

**Logical invariant:** every actual persona denial stays blocked and routes through Nex to Founder; a model, reporting line or previous approval does not self-authorise. Each event is retained even if related retries are grouped. A specific human decision does not bypass current learner consent, privacy or organisation restrictions.

**Proposed local commit boundary:** on denial, preserve the protected event and durable review-routing intent together where applicable; no denied action is performed. The exact audit store, queue and notification mechanism are unselected. If required trace or routing is unavailable, fail the protected action safely and record/recover according to a separately approved procedure rather than suppress the denial.

**Race/recovery:** a permission may be revoked while waiting for review; after a specific approval, recheck current authority before any later action. A timeout to an external tool must remain unknown until reconciled. Separate human review and remote action records prevent a review decision from being mistaken for successful execution.

**Candidate checks / open:** retries, unavailable trace/queue, scope changed during review, other Super Admin attempting Founder decision, action timeout. Decide correlation, routing recovery, escalation and retention; cases unexecuted.

## Common design boundary

No cross-repository, provider or file system effect is presumed atomic with PostgreSQL. Exact ownership, approved authority, schema, isolation/ordering, recovery, test criteria and ADR decisions must be finalised in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]]. Candidate checks have not run. No development, services or release is authorised.
