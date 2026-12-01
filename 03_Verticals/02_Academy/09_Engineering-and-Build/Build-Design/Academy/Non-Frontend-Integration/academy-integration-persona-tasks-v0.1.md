---
title: "Academy — Persona tasks, delegation and result integrity"
version: "0.1"
status: draft
---

# Persona tasks, delegation and result integrity

**Existing PMO items advanced:** BD-M02. Sources: [[academy-build-persona-task-policy-review-detail-v0.1]]; [[academy-persona-foundation-architecture-v1.0]]. Controlled authorities and later amendments prevail. This is a working design, not final design approval or implementation authority.

**Proposed task envelope:** request ID, authenticated human and distinct persona identity, purpose, account/organisation scope, bounded requested action, source/consent references where applicable, current authorisation decision reference, expiry where relevant and correlation. Store only necessary context. A lead is a coordination function, not an automatic privilege or necessarily a separate service; a specialist receives only the context needed for its independently authorised subtask.

**Transitions:** receive → context-needed or policy-evaluation → authorised work / denied / indeterminate. A permitted task may be queued, working, awaiting an authorised human, completed, failed, cancelled or uncertain. A task result records the actual effect and source evidence, not just a model's assertion. Each handoff and tool call checks current recipient, action, resource and purpose; a human approval of a specific action does not pre-approve additional actions. Withdrawal stops work where possible and reports any effect already completed or uncertain. User-facing states and retry semantics are not yet approved.

**Fault boundary:** missing context is not automatically a denial, but classification must not hide a real persona denial. A failed check cannot authorize access. External timeout after an action is uncertain until reconciled; don't repeat an irreversible action blindly. Test cases (unexecuted): prompt injection, delegated specialist wider than requester, task resumed after revocation, fabricated completed result. Open: inventory, tool contracts, model/provider, retention and human-action thresholds.
