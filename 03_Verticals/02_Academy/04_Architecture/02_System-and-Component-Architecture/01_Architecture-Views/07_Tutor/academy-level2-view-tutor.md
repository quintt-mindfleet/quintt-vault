---
title: "Academy Level 2 — Tutor architecture view"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-level2-view-tutor]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-tutor-architecture]]", "[[academy-corpus-and-persona-knowledge-boundary]]", "[[academy-lesson-experience-and-content-blueprint]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/01_Architecture-Views/07_Tutor/academy-level2-view-tutor.md"
tags: [academy, architecture, navigation, level-2, locked]
---

# Tutor — Level 2 view

This **Founder-approved Level 2 architecture view** synthesises source-linked responsibilities at stated scope (D-482); the grouped trace is not exhaustive reconciliation or evidence of implementation.

**Level 2 architecture:** [[academy-l2-tutor-teaching-and-context]] supplements the existing system architecture.

**Related Level 2 architecture documents:** [[academy-l2-corpus-admission-and-scoped-retrieval]], [[academy-l2-persona-authority-and-handoff]].

**Approved architecture (D-474):** [[academy-l2-payment-status-and-learner-communications]], [[academy-l2-programme-content-change-and-localisation]].

**Approved Level 2 lifecycle architecture (D-475):** [[academy-l2-learner-memory-and-record-boundaries]], [[academy-l2-reviewed-learning-session-evidence]].

**Tutor Level 2 architecture (D-476):** [[academy-l2-tutor-style-selection-and-safeguards|Style selection and safeguards]].

**Approved Level 2 architecture (D-477):** [[academy-l2-ordered-lesson-content-boundaries]].

**Approved Level 2 architecture (D-478):** [[academy-l2-persona-model-selection-and-fallback-boundary]].

**Approved Level 2 architecture (D-479):** [[academy-l2-learning-continuity-and-media-recovery]].

**Approved Level 2 architecture (D-480):** [[academy-l2-content-release-dependency-and-withdrawal]], [[academy-l2-sensitive-support-access-and-review]].

## Level 2 Tutor architecture — approved at stated scope

The [[academy-tutor-architecture|Tutor Foundation]], [[academy-corpus-and-persona-knowledge-boundary|Corpus Boundary]] and [[academy-lesson-experience-and-content-blueprint|Lesson Blueprint]] remain authoritative. This view brings their logical responsibilities together; it is not a new service, model selection or implementation.

| Stage | Logical handoff | Boundary and response |
|---|---|---|
| Begin | SYS-01 verifies actor and current context; SYS-04 establishes programme entitlement; SYS-06 provides Lumi for an authorised learning purpose. | First two AG/FDE lessons are free in written and prepared English audio after email verification, without teaching Tutor. Paid Tutor access is entitlement-dependent; FDE study beyond preview requires verified full AG completion, certificate may be pending. Disclose that Lumi is AI. |
| Ground the response | SYS-05 supplies the approved lesson/version and SYS-06 retrieves only material authorised for the purpose and actor. | Approved teaching content is primary; permitted general knowledge may support it but does not rewrite curriculum. Protect assessment keys and private faculty material. Signal uncertainty and refer possible errors for human review, not silent correction. |
| Teach | SYS-06 selects appropriate behaviour from the seven families and 16 styles, subject to learner preferences and context. | Learners may ask to change approach; do not impersonate a human or override instructions and safeguards. Style selection is not proof of competence, consent or permission. [[academy-l2-tutor-style-selection-and-safeguards|Style safeguards]] gives the approved detail. |
| Remember and record | SYS-06 distinguishes revisable relevant learning preferences from conversations, progress, reviewed-session evidence and formal assessment records; SYS-09 records appropriate decisions and actions. | Do not automatically store whole chats, sensitive circumstances or share memory between personas. The learner can inspect, correct or remove applicable saved context and stop optional personalisation; assessment and audit records have separate purposes and rules. |
| Milestone or assessment | SYS-06 conducts designated learning sessions and passes relevant responses, observations and uncertainty to SYS-07 for assigned faculty review. | Tell the learner beforehand; only specifically designated sessions meeting formal notice, standards, evidence, assigned assessor and feedback conditions can count formally. AI never independently decides certification. Underlying authorised evidence remains available for human review. |
| Handoff or act | SYS-08 routes support and persona denials; SYS-01 and the target independently check each requested read, advice, handoff or action. | Denied persona requests remain denied and go via Nex/Masterpod to Founder. A request-specific decision is followed by fresh privacy, consent, organisation, context and execution checks. Handoff transfers no authority. |
| Continuity | SYS-05 may offer authorised written reading when Tutor or audio is unavailable; SYS-08 explains support options. SYS-09 coordinates controlled pause and recovery. | If required permission or trace fails, block the affected interaction absent an approved safe alternative. Do not claim saved progress if not confirmed; recheck permissions on recovery and obtain Founder approval to restart after a kill switch. |

**Open:** minimal risk-focused test cases and acceptance criteria, session schedules and reviewer capacity, privacy/retention, provider and processing location verification, support limits, and production model/fallback selection. Unlimited Tutor is planned for entitled learners; cost aggregation must not require full chats, and no extra fee or cap has been selected. No model, audio, tests, infrastructure or release is authorised by this view. See [[academy-l2-tutor-teaching-and-context|teaching and context]], [[academy-l2-learner-memory-and-record-boundaries|memory boundaries]] and [[academy-l2-persona-model-selection-and-fallback-boundary|model boundary]].

## Foundational inputs and draft traces

- [[academy-tutor-architecture|Tutor source]] → [[academy-foundation-l2-l4-trace-tutor|Level 2/4 trace and open findings]]
- [[academy-corpus-and-persona-knowledge-boundary|Corpus source]] → [[academy-foundation-l2-l4-trace-corpus|Level 2/4 trace and open findings]]
- [[academy-lesson-experience-and-content-blueprint|Blueprint source]] → [[academy-foundation-l2-l4-trace-blueprint|Level 2/4 trace and open findings]]

## Mapped responsibilities

| Source section | Requirement grouping | Logical systems and component navigation |
|---|---|---|
| [[academy-tutor-architecture|Tutor]] §3–6 | Lumi uses seven behaviour families and 16 styles as appropriate; learners can ask for alternative explanations. | [[academy-level2-system-06-index|SYS-06]] / [[academy-level2-components-system-06-index|CMP-13]]; [[academy-level2-system-05-index|SYS-05]] / [[academy-level2-components-system-05-index|CMP-26]] |
| [[academy-tutor-architecture|Tutor]] §7 | Use approved materials and permitted general knowledge; label assumptions and uncertainty and escalate appropriately. | [[academy-level2-system-06-index|SYS-06]] / [[academy-level2-components-system-06-index|CMP-13, CMP-14]]; [[academy-level2-system-08-index|SYS-08]] / [[academy-level2-components-system-08-index|CMP-18, CMP-19]] |
| [[academy-tutor-architecture|Tutor]] §8 | Separate private tutoring from disclosed faculty-reviewed sessions and formal assessment with human decision. | [[academy-level2-system-06-index|SYS-06]] / [[academy-level2-components-system-06-index|CMP-13]]; [[academy-level2-system-07-index|SYS-07]] / [[academy-level2-components-system-07-index|CMP-15, CMP-16]] |
| [[academy-tutor-architecture|Tutor]] §9 | Keep private conversation, optional memory, progress, formal evidence and audit distinct; authorised learner controls. | [[academy-level2-system-06-index|SYS-06]] / [[academy-level2-components-system-06-index|CMP-13]]; [[academy-level2-system-05-index|SYS-05]] / [[academy-level2-components-system-05-index|CMP-10]]; [[academy-level2-system-07-index|SYS-07]] / [[academy-level2-components-system-07-index|CMP-15]]; [[academy-level2-system-09-index|SYS-09]] / [[academy-level2-components-system-09-index|CMP-20]] |
| [[academy-tutor-architecture|Tutor]] §10 | Reminders and re-engagement should be balanced, contextual and under learner control. | [[academy-level2-system-06-index|SYS-06]] / [[academy-level2-components-system-06-index|CMP-13]]; [[academy-level2-system-10-index|SYS-10]] / [[academy-level2-components-system-10-index|CMP-23]]; [[academy-level2-system-05-index|SYS-05]] / [[academy-level2-components-system-05-index|CMP-26]] |
| [[academy-tutor-architecture|Tutor]] §11–12 | Evaluate safety, teaching quality and recovery with authorised content, human review and appropriate evidence. | [[academy-level2-system-06-index|SYS-06]] / [[academy-level2-components-system-06-index|CMP-13, CMP-14]]; [[academy-level2-system-09-index|SYS-09]] / [[academy-level2-components-system-09-index|CMP-20, CMP-21]]; [[academy-level2-system-11-index|SYS-11]] / [[academy-level2-components-system-11-index|CMP-25]] |
| [[academy-corpus-and-persona-knowledge-boundary|Corpus]] §1–2 | Tutor uses authorised programme material and permitted general knowledge with appropriate source boundaries. | [[academy-level2-system-05-index|SYS-05]] / [[academy-level2-components-system-05-index|CMP-09]]; [[academy-level2-system-06-index|SYS-06]] / [[academy-level2-components-system-06-index|CMP-13, CMP-14]] |
| [[academy-corpus-and-persona-knowledge-boundary|Corpus]] §2 | Exclude unapproved, unpublished and protected assessment materials from ordinary Tutor knowledge. | [[academy-level2-system-01-index|SYS-01]] / [[academy-level2-components-system-01-index|CMP-03]]; [[academy-level2-system-05-index|SYS-05]] / [[academy-level2-components-system-05-index|CMP-09]]; [[academy-level2-system-06-index|SYS-06]] / [[academy-level2-components-system-06-index|CMP-14]]; [[academy-level2-system-07-index|SYS-07]] / [[academy-level2-components-system-07-index|CMP-15]] |
| [[academy-corpus-and-persona-knowledge-boundary|Corpus]] §2 | Persona knowledge, independent tool permissions, and Founder review of every denied request. | [[academy-level2-system-02-index|SYS-02]] / [[academy-level2-components-system-02-index|CMP-11, CMP-12]]; [[academy-level2-system-08-index|SYS-08]] / [[academy-level2-components-system-08-index|CMP-19]]; [[academy-level2-system-09-index|SYS-09]] / [[academy-level2-components-system-09-index|CMP-20]] |
| [[academy-corpus-and-persona-knowledge-boundary|Corpus]] §2–4 | Human-approved corrections, withdrawal, version lineage and scoped allow/deny safety evidence. | [[academy-level2-system-05-index|SYS-05]] / [[academy-level2-components-system-05-index|CMP-09]]; [[academy-level2-system-09-index|SYS-09]] / [[academy-level2-components-system-09-index|CMP-20]]; [[academy-level2-system-11-index|SYS-11]] / [[academy-level2-components-system-11-index|CMP-25]] |
| [[academy-lesson-experience-and-content-blueprint|Blueprint]] §2–6 | Use governed lesson phases and fixed programme sequence with appropriate practice and learner control. | [[academy-level2-system-05-index|SYS-05]] / [[academy-level2-components-system-05-index|CMP-09, CMP-10, CMP-26]]; [[academy-level2-system-06-index|SYS-06]] / [[academy-level2-components-system-06-index|CMP-13]] |
| [[academy-lesson-experience-and-content-blueprint|Blueprint]] §7–9 | Examples are illustrative; FDE activity and ordered content follow approved curriculum, not dynamic redesign. | [[academy-level2-system-05-index|SYS-05]] / [[academy-level2-components-system-05-index|CMP-09, CMP-10]]; [[academy-level2-system-06-index|SYS-06]] / [[academy-level2-components-system-06-index|CMP-13]]; [[academy-level2-system-07-index|SYS-07]] / [[academy-level2-components-system-07-index|CMP-15]] |
| [[academy-lesson-experience-and-content-blueprint|Blueprint]] §10 | Keep written English, Tutor script and audio lineage, preserving versions and continuity. | [[academy-level2-system-05-index|SYS-05]] / [[academy-level2-components-system-05-index|CMP-09, CMP-10]]; [[academy-level2-system-11-index|SYS-11]] / [[academy-level2-components-system-11-index|CMP-24]] |
| [[academy-lesson-experience-and-content-blueprint|Blueprint]] §11–13 | Distinguish learner context, protected assessment and authorised content publication. | [[academy-level2-system-01-index|SYS-01]] / [[academy-level2-components-system-01-index|CMP-03]]; [[academy-level2-system-05-index|SYS-05]] / [[academy-level2-components-system-05-index|CMP-09, CMP-26]]; [[academy-level2-system-07-index|SYS-07]] / [[academy-level2-components-system-07-index|CMP-15]] |

The corpus boundary and lesson blueprint appear in all applicable views without copying their source files. Level 4 requirements remain in their current authoritative locations, referenced from the linked traces; Level 4 organisation is not performed in this Level 2 work. Any genuinely missing responsibility or conflict is an open finding to discuss with the Founder, not permission to redraft.

## Approved logical system architecture files

The actual approved files are stored once in their respective Level 2 system folders; these links do not imply exclusive ownership by this foundation.

- [[academy-sys-01-identity-access-architecture|SYS-01 system architecture]]
- [[academy-sys-02-persona-workforce-architecture|SYS-02 system architecture]]
- [[academy-sys-05-content-delivery-architecture|SYS-05 system architecture]]
- [[academy-sys-06-ai-teaching-knowledge-architecture|SYS-06 system architecture]]
- [[academy-sys-07-assessment-faculty-architecture|SYS-07 system architecture]]
- [[academy-sys-08-support-governance-architecture|SYS-08 system architecture]]
- [[academy-sys-09-trace-safety-architecture|SYS-09 system architecture]]
- [[academy-sys-10-payments-communications-architecture|SYS-10 system architecture]]
- [[academy-sys-11-infrastructure-operations-architecture|SYS-11 system architecture]]

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Created navigation to existing approved sources and draft trace; no source amended or approval implied. |
| v0.1 | 2026-11-23 | Added direct links to relocated approved system architecture files. |
| v0.1 | 2026-11-23 | Linked newly drafted Level 2 architecture detail. |
| v0.1 | 2026-11-23 | Linked additional source-derived Level 2 drafts for review. |
| v0.1 | 2026-11-23 | Linked next batch of source-derived Level 2 drafts. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 lifecycle drafts. |
| v0.1 | 2026-11-23 | Linked style-specific Level 2 architecture draft. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 boundary drafts. |
| v0.1 | 2026-11-23 | Linked tool/model Level 2 drafts. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 lifecycle drafts. |
| v0.1 | 2026-11-23 | Linked new source-derived Level 2 boundary drafts. |
| v0.1 | 2026-11-23 | Expanded navigation into a substantive source-linked Level 2 architecture draft. |
| v1.0 | 2026-11-23 | Founder approved this view at stated scope (D-482); open decisions and unexecuted checks remain. |
