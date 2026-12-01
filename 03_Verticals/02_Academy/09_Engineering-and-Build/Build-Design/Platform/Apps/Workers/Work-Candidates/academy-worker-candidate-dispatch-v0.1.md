---
title: "Academy Background Work Candidate — Approved communications dispatch and reconciliation"
version: "0.1"
status: draft
---

# Approved communications dispatch and reconciliation

**Logical functional owner(s):** Communications / event-owning domains. Sources: [[academy-communications-event-detail-batch-v0.1]]; [[academy-transaction-dispatch-recovery-v0.1]]; [[academy-application-operations-batch-approval-v1.0|D-582]] approves selected application operations at working scope only. Prior controlled decisions and [[academy-build-workers-dispatch-recovery-v0.1|worker boundary design]] prevail.

**Work intent:** Process an approved business-event communication intent for a currently permitted recipient once channels, templates and providers have been separately decided. The 49 approved business-event requirements are not themselves delivery instructions.

**Minimum inputs and current checks:** attributable business event and version, intended recipient, permitted purpose and minimal approved content/template reference, current scope and provider configuration after approval. Source event state, local intent, provider attempt, provider acceptance and actual delivery remain distinct.

**Safe result and evidence:** record each attempt and actual known response; communicate only factual verified or explicitly pending/unknown status. Preserve Academy issue/queue as the invitation validity anchor even if delivery is delayed or fails. Avoid raw answers, private chats and provider payload in routine notifications.

**Failure and retry:** recheck recipient scope before sending; duplicated processing must not cause repeated business effects. A timeout after a possible remote effect requires reconciliation before unsafe retry; do not claim delivery based only on queueing. The mechanism, idempotency contract and supported channels remain open.

**Unexecuted review:** permission revoked while queued, crash after provider acceptance, replay, late invitation email and unavailable channel. Open: templates, provider, mandatory/optional classification where undecided, retention and retry ownership.

## Planning boundary

This is a logical work candidate, not a scheduled job, queue or worker implementation, chosen provider, physical schema or new authority. Decide workload, identity, current permissions, failure handling, evidence, retention and test plan before the completed Tech PMO receives Founder approval. Candidate checks are unexecuted; no development or release is authorised.
