---
title: "Academy — Detailed operation contracts — personas, support and safety"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-contract-design-persona-safety-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-operation-contracts-persona-safety-v1.0]]", "[[academy-data-design-persona-safety-v1.1]]", "[[academy-developer-design-shared-conventions-v1.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/08_Contracts/academy-contract-design-persona-safety-v1.1.md"
tags: [academy, developer-design, authoring, locked]
---

# Detailed operation contracts — personas, support and safety

> **Founder-approved design at stated scope (D-463); not approved executable SQL, API protocol, physical topology or authority to build.** Approved requirements govern; proposed structures and open decisions retain their stated qualifications. Candidate checks are unexecuted. No real data, environment, services or programme/script files were accessed or changed.

## Scope, types and envelope

The approved [[academy-operation-contracts-persona-safety-v1.0|logical operation contract]] remains authoritative. The [[academy-developer-design-shared-conventions-v1.1|shared conventions]] define the proposed envelope, status meanings, trusted context, privacy and retry rules. `!` means required for the operation; `?` conditional. `uuid`, `instant`, `text`, `uuid[]` and enum values describe candidate shape only. Transport, routes, versioning and status mappings remain open. `idempotency_key` applies to state-changing operations under those conventions even where not repeated in the row.

| Operation | Proposed payload (untrusted) | Sender → recipient and independent checks | Proposed result / effect | Failure / retry boundary |
|---|---|---|---|---|
| `persona.task` | `persona_id uuid!`, `purpose text!`, `account_id uuid?`, `organisation_id uuid?`, `input_ref uuid?` | Authorised requester → persona service; establish actual human/persona/service/task and independently check task and data. | `task_id uuid`, state and minimal authorised response. | Missing required scope → `needs_context`; unavailable policy/trace blocks affected interaction; actual denial routed. PW-05–07. |
| `persona.handoff` | `task_id uuid!`, `recipient_id uuid!`, `purpose text!`, `context_ref uuid?` | Sending persona → recipient; independent recipient identity/action/data checks; disclose handoff. | Scoped handoff reference and factual status, not inherited permission. | No automatic full chat/credential transfer; denied recipient request remains denied and goes via Nex. SC-09. |
| `denial.capture` | `task_id uuid!`, `denial_reason_code text!`, `correlation_id uuid!` | Enforcement boundary → trace/review; record each actual denial and route. | Distinct event reference and related review correlation when established. | Unrelated requests cannot merge; queue outage blocks affected work and does not erase duty to route; no unproved durability. SC-19. |
| `denial.decide` | `review_item_id uuid!`, `decision approve/reject/more_info!`, `reason_ref uuid?` | Authenticated Founder → authorised decision recorder; request-specific scope. | Attributed decision; more-info leaves denied; separately authorised execution still rechecks all conditions. | Withdrawing original request stops its execution even after approval; still retain required review. SC-10/19. |
| `support.request` | `purpose text!`, `account_id uuid?`, `summary_ref uuid?` | Learner directly or Orbi → human support; minimise disclosed context, seek approval where needed. | Factual request state, never claim human handling unless confirmed. | Orbi or humans unavailable → explain and offer appropriate available route. No guaranteed deadline or automatic chat export. SC-11. |
| `safety.pause` | `scope_kind capability/persona/all!`, `scope_ref uuid?`, `reason_ref uuid?`, `idempotency_key text!` | Founder or separately authorised human → safety; check scope and authority. | Record pause and scope, stop stoppable work and report completed/unstoppable effects. | Unavailable required trace blocks affected protected work; no persona self-activates pause by recommendation. SC-12/20. |
| `safety.restart` | `pause_id uuid!`, `founder_approval_ref uuid!`, `idempotency_key text!` | Separately authorised recovery process → safety; verify Founder approval and current safeguards/context. | Restart only approved scope when checks succeed. | No auto-replay withdrawn/denied requests; unavailable checks leave affected capability paused. D-310; SC-12. |
| `tool.execute` | `task_id uuid!`, `tool_ref uuid!`, `action text!`, `authorised_input_ref uuid?`, `idempotency_key text!` | Persona → separately authorised tool executor; independent actor, purpose, data/action, current context and tool contract. | Confirm only verifiable outcome; record minimum trace. | Timeout after possible external effect → `uncertain`; reconcile before retry, do not blindly replay. TC-T10. |

## Examples, boundaries and verification

**Request example:** `{"operation":"safety.pause","request_id":"<uuid>","idempotency_key":"<opaque-key>","payload":{"scope_kind":"persona","scope_ref":"<uuid>"}}`. A `pending` or `uncertain` response is not proof every in-flight effect stopped; report confirmed, stopped and unconfirmed outcomes honestly. No user-asserted Founder ID is trusted.

**Boundary:** required trace/check failure blocks affected protected work absent an approved alternative; denial capture and outage recovery need explicit durable design and cannot be assumed solved by an idempotency key. Lawful retention and incident notices require qualified review.

**Unexecuted checks:** related versus unrelated denials, withdrawal during outage, privacy/consent changes before execution, completed and unstoppable actions on pause, no restart without Founder, uncertain tool action not repeated. SC-T11/13/20/21, TC-T10.

## Status and dependencies

Type choices, authority context, transaction/transport mechanics and access policies require Founder design discussion and qualified security/privacy review. Do not implement unresolved decisions by guessing, and do not silently amend locked sources. The separately pending [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] is not part of this proposal. No local environment, provider contact, testing, production access or release is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted developer-facing design proposal; not implemented or tested. |
| v1.0 | 2026-11-23 | Founder approved the selected design at its stated scope (D-463); candidate checks and open choices remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
