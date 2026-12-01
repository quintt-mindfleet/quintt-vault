---
title: "Academy Communications Delivery — Event-to-delivery contract"
version: "0.1"
status: draft
---

# Event-to-delivery contract

**Status and authority:** candidate design linked to [[academy-communications-event-detail-batch-v0.1|49 event details]] and [[academy-communication-delivery-contract-v0.1|delivery contract]]. Controlled decisions prevail over copied historical wording. A recipient class below is a *candidate*, not an access grant or an approved legal basis, channel, message template or timing. Authoritative domain records decide facts; communication cannot create them. Probe cases are design examples, not executed tests.

## Logical inputs and ownership
The producing domain commits an attributable business fact, its version, effective time and a stable opaque event reference with its state change, or provides an equivalent reliably recoverable transaction boundary. It owns correction and factual meaning. Communications consumes only an approved event contract: event ID and version, scope references, target-purpose category and minimum fact references needed to select/render the permitted notice. Opaque references are not permissions. No raw assessment evidence, payment provider payload, private chat, token or unnecessarily sensitive data enters a generic notice queue.

A notice intent is separate from the business event: identity is based on event occurrence, recipient identity, purpose and controlled notice version, with an explicit semantic rule for whether a correction is a replacement or a new notice. The owner publishes only after commit; loss of a dispatcher cannot lose a committed eligible intent. A duplicate event is matched to the same intent, while genuinely different occurrences and corrected facts remain traceable. Exact schema, identity, deduplication horizon and transaction implementation are open.

## Decision and execution lifecycle
1. **Candidate:** bind source event/version, subject and scope; resolve intended audience under the relevant event rules. A verified account is not itself a grant to every fact; address-verification requests have their own narrowly bounded route. An unavailable fact, basis or required policy causes hold and investigation, not guesswork or disclosure.
2. **Eligibility:** authorised policy evaluates purpose, destination, relationship and lawful/consent conditions where applicable. Resolve the current approved address or permitted in-experience destination only through the owning service. Preserve an auditable reason code without recording private content unnecessarily.
3. **Prepare and revalidate:** fetch current authoritative state and recipient authority immediately before external dispatch or presentation. Apply event-specific staleness rules; if no longer appropriate, suppress or replace with a current fact when independently allowed. Permission changes or policy failure must fail closed; retries do not bypass this check. Some factual historical events may still be valid after later state changes, but cannot be relabelled as current state.
4. **Attempt:** pin approved content/version and minimal destination for a single attempt; retain attempt identity independently from business-event and notice identity. A worker lease prevents concurrent ordinary processing, but a lease alone cannot prove one external send. Provider idempotency is conditional on a selected provider and verified contract.
5. **Reconcile:** record separately not attempted, attempt started, provider acceptance, confirmed delivery, confirmed failure and outcome unknown. Callback input must be authenticated, deduplicated and correlated before status update; late contradictory callbacks are reconciled without downgrading established facts by arrival order alone. Provider acceptance is not delivery or proof of human reading. If the effect is unknown, reconcile before a retry that may duplicate an external effect; log any authorised manual resolution. Do not imply exactly-once delivery.
6. **Operate:** provide a limited authorised view of current status and remediation; do not expose destination or details to an unrelated sponsor. Holds, stale notices and unresolved unknowns require accountable operational ownership and monitoring. Retention, minimisation and deletion/hold rules require approved policy and legal review; logs are not a replacement for domain records.

## Failure and recovery cases — unexecuted
- Domain transaction rolls back after preparing an intent: no externally visible message. Replay after committed event yields one logical intent for the same recipient/purpose/version.
- Worker crashes after provider accepts but before local confirmation: state is unknown; reconciliation, not blind resend, determines the next safe action. A second worker must not assume lease expiry proves non-delivery.
- Recipient authority revoked while waiting: suppress restricted facts even with valid event ID. In-app reads also re-evaluate current authority; disclosure already delivered cannot be recalled by changing local state.
- Provider failure after invitation issue does not restart its 168-hour clock. Accepting or delivering any message does not mutate payment, review, entitlement or qualification.

**Open:** accountable owners and staffing, lawful basis, channels, provider and callback verification, content/version approval, staleness thresholds, retention and deletion, accessibility, scheduling and consistency/reconciliation mechanism. No use of a provider or implementation is authorised by this document.
