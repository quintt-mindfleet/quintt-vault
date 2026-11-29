---
title: "Academy Level 2 — Persona Foundation architecture view"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-level2-view-persona-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-persona-foundation-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/01_Architecture-Views/03_Persona-Foundation/academy-level2-view-persona-v1.0.md"
tags: [academy, architecture, navigation, level-2, locked]
---

# Persona Foundation — Level 2 view

This **Founder-approved Level 2 architecture view** synthesises existing source-linked system and component responsibilities at stated scope (D-481); its linked grouped trace is not exhaustive reconciliation or evidence of implementation.

**Related Level 2 architecture documents:** [[academy-l2-persona-authority-and-handoff-v1.0]], [[academy-l2-trace-pause-and-recovery-v1.0]].

**Approved architecture (D-474):** [[academy-l2-support-disclosure-and-human-review-v1.0]], [[academy-l2-data-service-and-operational-boundaries-v1.0]].

**Approved Level 2 lifecycle architecture (D-475):** [[academy-l2-persona-denial-decision-and-recheck-v1.0]], [[academy-l2-learner-memory-and-record-boundaries-v1.0]].

**Approved Level 2 architecture (D-478):** [[academy-l2-persona-tool-admission-and-action-boundary-v1.0]], [[academy-l2-persona-model-selection-and-fallback-boundary-v1.0]].

**Approved Level 2 architecture (D-480):** [[academy-l2-persona-charter-change-and-review-v1.0]], [[academy-l2-trace-access-correction-and-disposal-v1.0]], [[academy-l2-sensitive-support-access-and-review-v1.0]].

## Level 2 persona architecture — approved at stated scope

The [[academy-persona-foundation-architecture-v1.0|Persona Foundation]] defines governed AI identities. This view connects existing component responsibilities rather than introducing a new persona, hierarchy, agent or production service.

| Boundary | Logical responsibility | Authority and failure |
|---|---|---|
| Identity and charter | CMP-11 identifies Lumi, Orbi, Pris and Nex, their approved purpose, charter/version, prohibitions and human reviewer; CMP-02 separately identifies persona, model, human requester and credential. | Founder is current reviewer. A future unavailable reviewer routes through Masterpod to Founder. A nickname is the same persona, and a charter alone is not enforcement or a credential. |
| Knowledge and memory | CMP-14 retrieves only independently authorised programme or support material for the actor/task; CMP-13 uses relevant revisable learner preferences. | Approved programme content is primary for Tutor; permitted general knowledge is not automatically Academy policy. No unrestricted vault, protected keys, unrelated organisation data, automatic full-chat memory or cross-persona memory sharing. |
| Work and handoff | CMP-12 identifies request, user, task, purpose and context; CMP-03 and the target boundary separately authorise reads, advice and actions. | Handoff transfers minimum authorised information, not privilege. Tell users AI identity and relevant handoffs. Routine authorised work need not be individually preapproved. |
| Denial and human decision | CMP-19 routes every actual denied persona request via Nex to Founder; CMP-20 links minimised decision and outcome evidence. | Keep the original request denied while pending; group related retries without erasing events, not unrelated requests. Request-specific approval does not waive privacy, consent, context or independently authorised execution. |
| Tools, models and change | Human-controlled CMP-11 governance assesses charter, tools and models for specific task/persona; CMP-24 exposes controlled interfaces. | No self-grant or self-edit. Evaluate each fallback separately, minimise data, check location/privacy and do not train on learner data without explicit approval. No production model or tool is selected. |
| Pause, recovery and release | CMP-21 supports Founder pause at capability/persona/all scope, identifies stopped versus completed/unstoppable work and rechecks controls. | Other operators need separate authorisation; none appointed. Founder approves restart after kill-switch pause. Failed required safety tests block affected capability pending correction, retest and approval. |

**Scoped collaboration:** Lumi may request advice on a disclosure; Pris receives only independently authorised material for its designated task and gives advice, while independent controls and accountable humans decide. If access is actually denied, it remains denied and goes via Nex for Founder review. This does not authorise a live interaction or a blanket audit of learner conversations. The approved [[academy-l2-persona-charter-change-and-review-v1.0|charter lifecycle]], [[academy-l2-persona-tool-admission-and-action-boundary-v1.0|tool boundary]] and [[academy-l2-persona-model-selection-and-fallback-boundary-v1.0|model boundary]] carry detail.

**Open:** reviewer and support capacity, precise tool permissions and inventory, model/provider, legal/retention basis, review evidence, release thresholds and queue recovery. The broader 13-persona vision does not grant another vertical automatic access. Candidate tests are not executed.

## Foundational inputs and draft traces

- [[academy-persona-foundation-architecture-v1.0|Persona source]] → [[academy-foundation-l2-l4-trace-persona-v0.1|Level 2/4 trace and open findings]]

## Mapped responsibilities

| Source section | Requirement grouping | Logical systems and component navigation |
|---|---|---|
| [[academy-persona-foundation-architecture-v1.0|Persona]] §2–3 | Separate personas, humans, models, service identities and credentials; scope action, human control and AI disclosure. | [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-02, CMP-03]]; [[academy-level2-system-02-index-v0.1|SYS-02]] / [[academy-level2-components-system-02-index-v0.1|CMP-11]]; [[academy-level2-system-08-index-v0.1|SYS-08]] / [[academy-level2-components-system-08-index-v0.1|CMP-19]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §3 | Allow routine authorised work; independently check reads, advice, handoffs and action, with no self-grant. | [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-03]]; [[academy-level2-system-02-index-v0.1|SYS-02]] / [[academy-level2-components-system-02-index-v0.1|CMP-11, CMP-12]]; [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-24]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §4 | Use approved knowledge and relevant, optional, learner-controlled memory; do not automatically share private context. | [[academy-level2-system-06-index-v0.1|SYS-06]] / [[academy-level2-components-system-06-index-v0.1|CMP-13, CMP-14]]; [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-09]]; [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-03]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §5 | Handoffs require fresh recipient authorisation; every actual denial remains denied and goes to Founder via Nex. | [[academy-level2-system-02-index-v0.1|SYS-02]] / [[academy-level2-components-system-02-index-v0.1|CMP-12]]; [[academy-level2-system-08-index-v0.1|SYS-08]] / [[academy-level2-components-system-08-index-v0.1|CMP-19]]; [[academy-level2-system-09-index-v0.1|SYS-09]] / [[academy-level2-components-system-09-index-v0.1|CMP-20]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §6–7 | Tool/model access, sensitive processing and location require independent checks; pause safely and Founder approves restart. | [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-24, CMP-25]]; [[academy-level2-system-02-index-v0.1|SYS-02]] / [[academy-level2-components-system-02-index-v0.1|CMP-11, CMP-12]]; [[academy-level2-system-09-index-v0.1|SYS-09]] / [[academy-level2-components-system-09-index-v0.1|CMP-21]] |
| [[academy-persona-foundation-architecture-v1.0|Persona]] §7–8 | Human-controlled persona changes, scoped trace, corrective action and proportionate evidence underpin oversight. | [[academy-level2-system-02-index-v0.1|SYS-02]] / [[academy-level2-components-system-02-index-v0.1|CMP-11]]; [[academy-level2-system-09-index-v0.1|SYS-09]] / [[academy-level2-components-system-09-index-v0.1|CMP-20, CMP-21]]; [[academy-level2-system-08-index-v0.1|SYS-08]] / [[academy-level2-components-system-08-index-v0.1|CMP-19]] |

The corpus boundary and lesson blueprint appear in all applicable views without copying their source files. Level 4 requirements remain in their current authoritative locations, referenced from the linked traces; Level 4 organisation is not performed in this Level 2 work. Any genuinely missing responsibility or conflict is an open finding to discuss with the Founder, not permission to redraft.

## Approved logical system architecture files

The actual approved files are stored once in their respective Level 2 system folders; these links do not imply exclusive ownership by this foundation.

- [[academy-sys-01-identity-access-architecture-v1.0|SYS-01 system architecture]]
- [[academy-sys-02-persona-workforce-architecture-v1.0|SYS-02 system architecture]]
- [[academy-sys-05-content-delivery-architecture-v1.0|SYS-05 system architecture]]
- [[academy-sys-06-ai-teaching-knowledge-architecture-v1.0|SYS-06 system architecture]]
- [[academy-sys-08-support-governance-architecture-v1.0|SYS-08 system architecture]]
- [[academy-sys-09-trace-safety-architecture-v1.0|SYS-09 system architecture]]
- [[academy-sys-11-infrastructure-operations-architecture-v1.0|SYS-11 system architecture]]

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created navigation to existing approved sources and draft trace; no source amended or approval implied. |
| v0.1 | 2026-11-23 | Added direct links to relocated approved system architecture files. |
| v0.1 | 2026-11-23 | Linked additional source-derived Level 2 drafts for review. |
| v0.1 | 2026-11-23 | Linked next batch of source-derived Level 2 drafts. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 lifecycle drafts. |
| v0.1 | 2026-11-23 | Linked tool/model Level 2 drafts. |
| v0.1 | 2026-11-23 | Linked new source-derived Level 2 boundary drafts. |
| v0.1 | 2026-11-23 | Expanded this navigation into a substantive source-linked Level 2 architecture view for Founder review. |
| v1.0 | 2026-11-23 | Founder approved this view at stated scope (D-481); open decisions and unexecuted checks remain. |
