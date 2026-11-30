---
title: "Academy Logical Transaction Boundary — Communication intent, remote dispatch and recovery"
version: "0.1"
status: draft
---

# Communication intent, remote dispatch and recovery

**Scope:** selected logical design for DT-06, DT-08, DT-15, DT-16; sources [[academy-walkthrough-uncertain-action-release-v0.1]]; [[academy-build-contract-payment-dispatch-v0.1]] and [[academy-cross-domain-walkthrough-batch-approval-v1.0|D-571]]. Controlled requirements prevail. This is not a physical schema, approved isolation strategy or executable instruction.

**Operation and authority:** an approved business event produces a permitted communication to an authorised recipient under later-approved templates, channels and provider. Human support investigates uncertain outcomes with only the applicable scope and sensitive-data permissions.

**Logical invariant:** a local communication intent, provider acceptance and actual delivery are different facts. A delivery timeout is not evidence of failure or success. An invitation clock uses Academy issue/queue, not remote delivery, and is not silently restarted on failure.

**Proposed local commit boundary:** persist an attributable event/dispatch intent with the relevant local business transition when their approved design requires consistency. A worker can later recheck recipient and scope and contact the provider; a provider call cannot be made atomic with the local commit. An outbox-like handoff is a candidate, not an approved queue, library or physical schema.

**Race/recovery:** duplicate processing must not create uncontrolled duplicate communications or related business effects. Record attempt and observed response separately; where an outcome is unknown, reconcile before non-idempotent retry. If recipient authorisation changes before dispatch, do not send protected content without current permission. Preserve prior invitation and clock through delivery failure.

**Candidate checks / open:** crash before/after remote call, replay, scope revocation, provider outage, late delivery and manual recovery. Decide provider idempotency, permitted business events, delivery evidence, templates and retention. All unexecuted.

## Common design boundary

No cross-repository, provider or file system effect is presumed atomic with PostgreSQL. Exact ownership, approved authority, schema, isolation/ordering, recovery, test criteria and ADR decisions must be finalised in the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]]. Candidate checks have not run. No development, services or release is authorised.
