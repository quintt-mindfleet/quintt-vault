---
title: "Academy Exception Handling — Clock, eligibility and credit exceptions"
version: "0.1"
status: draft
---

# Clock, eligibility and credit exceptions

> **Decision update:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]], [[academy-prestart-sponsored-credit-decision-v1.0|D-604]], [[academy-credit-redemption-boundary-decision-v1.0|D-605]] and [[academy-api-platform-repository-decision-v1.0|D-606]] supersede any earlier open statements below only within their stated scopes. Other unresolved cases and implementation details remain open.

**Selected operational design, not a live process.** Sources: [[academy-handoff-completion-eligibility-v0.1]]; [[academy-handoff-progress-removal-v0.1]]; [[academy-cross-domain-handoff-details-approval-v1.0|D-574]] approves selected handoff details at working scope only. Existing controlled policies prevail.

| Trigger | Safe immediate treatment | Information to affected people | Ownership and evidence / open work |
|---|---|---|---|
| AG completion verified but certificate pending | Do not treat the pending certificate alone as failure of the full-AG completion prerequisite for bundled FDE. | Eligible learner can understand completion and certificate as distinct states. | Authoritative completion owner supplies verified evidence; FDE begins only at deliberate eligible learner initiation. |
| Required eligibility or start evidence unavailable | Hold the affected start or calculation; never invent a date or use an allow-by-default completion substitute. | Explain that eligibility/evidence is pending or unavailable as appropriate. | Entitlements and source owner investigate; recording and correction of authoritative time remain open. |
| Formal removal or progress evidence disputed | Do not silently calculate from an unverified fraction; distinguish suspension from formal removal. | Authorised actors see that the particular credit result requires evidence resolution. | Retain applicable weight/version, progress and removal evidence; standard eligible credit remains automatic once its conditions are established. |
| Credit expiry or pathway unclear | Apply known original same-programme expiry and FQP same-pathway restriction; hold cases where a necessary rule is unresolved. | Explain only evidenced available credit; no invented cash valuation or pre-start FQP expiry. | Each half retains its own expiry; combining needs both eligible and valid. Valuation and exact expiry-race handling remain open. |

## Boundaries

These are draft logical treatments, not a promise of response time, a complete incident catalogue, notification templates or permission to access personal data. Role names describe functional ownership, not pre-approved individuals or blanket rights. Final human authority, escalation, retention and user experience require approval; examples remain unexecuted. No development or deployment is authorised.
