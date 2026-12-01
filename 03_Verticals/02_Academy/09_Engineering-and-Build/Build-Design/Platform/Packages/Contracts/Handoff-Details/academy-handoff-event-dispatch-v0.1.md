---
title: "Academy Handoff Detail — Business event to communications and recovery"
version: "0.1"
status: draft
---

# Business event to communications and recovery

**Logical owner handoff:** Domain event owner → Communications / support. Sources: [[academy-build-contract-payment-dispatch-v0.1]]; [[academy-transaction-dispatch-recovery-v0.1]]; [[academy-technical-options-batch-approval-v1.0|D-573]] approves technical comparison at preparation scope only. The previous [[academy-cross-domain-contract-packs-batch-v0.1|cross-domain contract packs]] and controlled requirements remain authoritative; this draft adds detail without changing their status.

**Purpose and initiating event:** an approved business event calls for a permitted communication to an appropriate recipient.

**Required logical facts:** attributable business event and revision, allowed recipient/scope and purpose, approved content/template reference when selected, local intent and distinct provider attempt/response/delivery evidence. Do not put secret values or unnecessary private content into general traces.

**Owner obligations:** the domain owner records the actual event; Communications verifies current recipient permission and separately authorised channels/templates/provider. Support investigates only within permitted scope and applicable sensitive-access safeguards. A local intent is not proof of provider acceptance or delivery.

**Outcome and failure:** represent intended, attempted, verified outcome and unknown honestly; reconcile potentially successful remote effects before unsafe retry. Duplicate attempts must not cause duplicate business effects; invitation expiry remains anchored to Academy issue/queue, not provider delivery.

**Candidate review:** permission revoked before dispatch, provider timeout after acceptance, replay, late email, support request for private chats. Exact template, provider, deduplication, retry and retention decisions remain open.

## Delivery boundary

Facts are logical information needs, not a physical schema, wire protocol, blanket data-access grant or permission to execute. Versioning, error representation, exact decision points and evidence storage remain to be designed. Examples are unexecuted; the [[academy-tech-pmo-authoring-and-delivery-register-v0.1|Tech PMO]] and separate release gates remain in force.
