---
title: "Academy Source-to-Design Trace T02-21 — Optional persona memory boundaries"
version: "0.1"
status: draft
---

# T02-21 — Optional persona memory boundaries

**Controlled source:** [[academy-persona-foundation-architecture-v1.0|Persona foundation §4 knowledge and memory]]. **Existing design evidence:** [[academy-persona-source-learning-personal-v0.1|Learning-personal source design]]. Scoped working trace; approved source rules and later decisions prevail. Not an implemented endpoint, new entitlement or a completed detailed-design approval.

## Interface and owning responsibility
`InspectOrCorrectMemory` resolves the learner account, persona, purpose and optional saved context; provide an authorised route to inspect, request correction/removal and stop optional personalisation. Keep memory references separate from progress, formal assessment and audit.

## Permission and data boundary
No automatic durable sensitive circumstances, full-conversation storage or cross-persona/account sharing; every access and correction checks subject and purpose. A model’s inference is revisable context, not a diagnosis.

## Failure and recovery design
If authority or applicable retention/legal hold is unclear, stop optional personalisation and route the request without promising that distinct formal records have been erased.

## Verification example — unexecuted
A learner stops optional memory: the personalisation path stops under approved rules, but required assessment and audit records are not falsely claimed erased.

## Remaining dependencies
Notice, lawful basis, exact deletion/hold, provider copies and retention need qualified review.

The named logical operations and data are proposed interface requirements, not an approved physical schema or technology. Product tests, legal compliance, development and release are not claimed.
