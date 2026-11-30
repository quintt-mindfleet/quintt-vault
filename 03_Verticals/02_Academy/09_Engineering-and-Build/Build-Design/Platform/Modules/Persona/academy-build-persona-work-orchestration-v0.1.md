---
title: "Academy Build Design — 02 — Persona, lead, specialist and governed work"
version: "0.1"
status: draft
---

# 02 — Persona, lead, specialist and governed work

> **Connected working design — not approved implementation.** Drafted from approved requirements, current controlled amendments and the Founder-approved pre-product mental model. Proposed operations and states are not physical schemas, services or evidence of completed tests. Where specifics are open, do not invent them. No development or release authorised.

**Source anchors:** [[academy-persona-foundation-architecture-v1.0]], [[academy-persona-workforce-coordination-detailed-specification-v1.4]], [[academy-persona-denial-review-lifecycle-v1.0]], [[academy-pre-product-experience-and-quint-oversight-decision-v1.0]]. Follow later controlled amendments where they apply; linkages here are scoped inputs, not an atomic completeness audit.

### Boundary and responsibilities
Persona owns conversational interpretation, its scoped charter and presentation of task results; it is not the authoriser. A lead is a bounded coordination responsibility and a specialist performs an approved task; either could be a deterministic function, approved tool or AI component, not necessarily a separate process. Each recipient is independently authorised and receives minimum needed context. QUINT is the governed technology/Founder-controlled oversight direction, not an AI human approver. Nex prepares actual persona denials for Founder decision; no organisation owner or other admin acquires that reserved power by role alone.

### Proposed task lifecycle
Record a request reference, actor/context, persona identity, intent and purpose; validate inputs; independently decide permitted read/prepare/act; only then dispatch authorised bounded work. A task reports accepted, working, awaiting authorised decision, completed, failed or uncertain; those are candidate technical states, not an approved user-facing design. A lead aggregates verified results, including missing/failed portions, and the persona clearly distinguishes proposed from executed work. A timeout after an external action is uncertain until reconciled, not success or automatic retry. Use idempotency for safe retries separately from correlation.

### Denial, handoff and governance
An actual persona access denial remains denied; create linked minimum evidence, route via Nex to Founder, and retain individual events even if repeated related attempts are grouped. Founder approval is request-specific; privacy, consent and other rules still apply, and an independently authorised executor rechecks context. Human requests that are simply unavailable and check failures require separate classification; never suppress a true denial. Pris can advise or explain only with independently authorised context; she is not the enforcement authority. No routine sharing of whole private conversations.

### Candidate verification and open decisions
Test each agent handoff scope, prompt injection, tool denial, action approval, repeated denial, withdrawal, pause and Founder-approved restart, provider outage and external unknown outcome. None executed. Open: agent inventory, tool contracts, models/providers, conversation retention, retry classifier, disclosure, denial queue capacity and implementation.

**Build and handoff:** Define concrete interfaces, ownership, safe failure modes, schema, package versions, test cases and sequence in the coordinated Tech PMO after design decisions. Interfaces between modules cannot bypass independent authorisation. Infrastructure requirements follow the approved design.
