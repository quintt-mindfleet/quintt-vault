---
title: "Academy PostgreSQL Physical Design Proposal — Persona, support and audit"
version: "0.1"
status: draft
---

# Persona, support and audit

**Working design proposal, not approved SQL or authority to build.** Derived from [[academy-record-contract-persona-support-v0.1]] and its controlled sources. Names and groupings are illustrative candidates, not approved schema or independent services.

## Candidate entities and constraints

| Candidate entity | Key facts (types and nullability open) | Required semantic invariant |
|---|---|---|
| `persona_task` / `subtask` | requesting human, persona, purpose, bounded action/scope, state and correlation | Each recipient and tool independently authorised; persona/model/service/human identities differ. |
| `persona_denial` | unique event, action/resource, policy result, evidence reference and time | Every actual denial remains blocked and routes via Nex to Founder; preserve each event. |
| `founder_decision` | request/denial, Founder actor, decision, scope/time | Request-specific only; cannot override consent/privacy and is not execution. |
| `support_case` / `access_authority` | case scope, handler, purpose, learner approval or applicable exception evidence | A human support exception is not a persona permission. |
| `audit_event` / `correction` | subject/action, source, time, result, minimum evidence and linked correction | Ordinary roles cannot silently modify or delete history; lawful disposal is separately governed. |

## Transactions and enforcement

**Task/denial:** persist factual work state and minimal evidence. For an actual denied request, record unique denial plus durable review intent; routing failure must not permit the action. Group related attempts only for presentation, not by deleting individual events. On user withdrawal stop the underlying action while retaining required denial review. Founder decision and subsequent independently authorised execution are separate facts.

**Support/pause:** check current approved purpose and learner approval by default, or exact existing human exception, before accessing sensitive records. Pause may stop only safely stoppable work and reports completed/uncertain effects; restart needs Founder approval and revalidation. Audit availability and approved disposition need operational design, not assumed infinite retention. Unexecuted: unauthorised Super Admin decision, queue unavailable, withdrawn request, stale consent and audit tampering. Open: retention, queue, permitted exception proof and staffing.
