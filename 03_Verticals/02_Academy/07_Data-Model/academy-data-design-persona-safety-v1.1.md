---
title: "Academy — Physical data proposal — personas, support, trace and safety"
type: vertical-kb
status: locked
version: v1.1
supersedes: "[[academy-data-design-persona-safety-v1.0]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-data-dictionary-persona-safety-v1.0]]", "[[academy-developer-design-shared-conventions-v1.1]]", "[[academy-postgresql-enforcement-policy-design-v1.2]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/07_Data-Model/academy-data-design-persona-safety-v1.1.md"
tags: [academy, developer-design, authoring, locked]
---

# Physical data proposal — personas, support, trace and safety

> **Founder-approved design at stated scope (D-463); not approved executable SQL, API protocol, physical topology or authority to build.** Approved requirements govern; proposed structures and open decisions retain their stated qualifications. Candidate checks are unexecuted. No real data, environment, services or programme/script files were accessed or changed.

## Proposed PostgreSQL-oriented records

Notation, common types and trust boundaries are defined in [[academy-developer-design-shared-conventions-v1.1|shared conventions]]. These are candidate structures, not executable DDL; names, keys and state values are proposals. All references represent relationships, not permission to read. Source authority remains [[academy-data-dictionary-persona-safety-v1.0|approved logical dictionary]].

| Proposed record | Fields and types | Key constraints / rules |
|---|---|---|
| `persona_charter` | `id uuid PK!`; `persona_ref text!`; `version text!`; `state text!`; `human_reviewer_id uuid?`; `approved_ref uuid?` | Named persona, human, model and technical credential distinct; charter is not a grant. Human-controlled changes. |
| `task_request` | `id uuid PK!`; `persona_id uuid FK!`; `requester_actor_id uuid?`; `service_actor_id uuid!`; `purpose text!`; `account_id uuid FK?`; `organisation_id uuid FK?`; `state text!`; `created_at timestamptz!` | Relevant scope conditional on task; missing necessary context blocks. Handoff independently reauthorises, no full chat or privileges inherited. |
| `handoff` | `id uuid PK!`; `task_id uuid FK!`; `sender_actor_id uuid!`; `recipient_actor_id uuid!`; `purpose text!`; `minimal_context_ref uuid?`; `outcome text!`; `created_at timestamptz!` | Each recipient checked; only separately authorised minimum context. Missing context/failed dependency is not automatically an actual denial. |
| `trace_event` | `id uuid PK!`; `correlation_id uuid!`; `actor_id uuid!`; `purpose text!`; `scope_ref uuid?`; `decision text!`; `outcome text!`; `occurred_at timestamptz!`; `correction_of uuid FK?` | Minimise metadata; no default transcripts. No persona edit/delete of own events; controlled correction and lawful disposal remain possible. |
| `denial_event` | `id uuid PK!`; `trace_event_id uuid FK!`; `task_id uuid FK!`; `reason_code text!`; `review_item_id uuid FK?`; `created_at timestamptz!` | One record for every actual persona denial; retain each event even when grouping related retries. Trace failure blocks affected action; queue recovery not assumed. |
| `denial_review` | `id uuid PK!`; `state text!`; `request_scope_ref uuid!`; `founder_decision text?`; `decision_actor_id uuid?`; `decided_at timestamptz?`; `withdrawn_at timestamptz?` | Only related events may group. Specific Founder decision; withdrawal stops underlying work but preserves review. No auto approval or automatically executed action. |
| `support_request` | `id uuid PK!`; `requester_actor_id uuid!`; `account_id uuid FK?`; `purpose text!`; `status text!`; `handoff_ref uuid FK?`; `created_at timestamptz!` | Human route without exhausting AI steps; handoff context separately authorised. No assumed staffed queue or response time. |
| `safety_pause` | `id uuid PK!`; `scope_kind text!`; `scope_ref uuid?`; `paused_by uuid!`; `paused_at timestamptz!`; `reason_ref uuid?`; `restart_approved_by uuid?`; `restart_at timestamptz?`; `state text!` | Scope capability/persona/all; other pause operator separately authorised, Founder approves restart. Safely stop/flag effects and recheck before continuation; no replay of withdrawn/denied work. |

## Transactions, access and validation

**Transitions and durability:** capture denial and necessary trace as part of an authorised safe flow; do not claim all denials durable during a failed store. A queue outage blocks affected interaction and retains the obligation to recover individual actual-denial review under a separately designed process. A later request-specific decision requires current independent checks; withdrawal blocks underlying action. Exact recovery atomicity, event correlation, data minimisation and incident workflows need design.

**Access / retention:** only authorised human reviewers receive minimum scoped events, never blanket cross-org conversation access. Persona cannot alter its own event; qualified lawful retention/disposal review required. Separate pause authorization from trace write and from restart. No indefinitely retained content or already functioning kill switch is implied.

**Unexecuted checks:** related vs unrelated denial grouping preserves each event; withdrawal precedes later approval; required trace failure blocks protected interaction; Founder restart approval does not auto-replay withdrawn work. SC-T11/13/20/21.

## Status and dependencies

Type choices, authority context, transaction/transport mechanics and access policies require Founder design discussion and qualified security/privacy review. Do not implement unresolved decisions by guessing, and do not silently amend locked sources. The separately pending [[academy-ag-formal-assessment-controlled-amendment-proposal-v0.1|AG assessment amendment]] is not part of this proposal. No local environment, provider contact, testing, production access or release is authorised.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted developer-facing design proposal; not implemented or tested. |
| v1.0 | 2026-11-23 | Founder approved the selected design at its stated scope (D-463); candidate checks and open choices remain. |
| v1.1 | 2026-11-23 | Applied Founder-approved metadata-only lineage correction (D-469); v1.0 preserved; substantive requirements and open choices unchanged. |
