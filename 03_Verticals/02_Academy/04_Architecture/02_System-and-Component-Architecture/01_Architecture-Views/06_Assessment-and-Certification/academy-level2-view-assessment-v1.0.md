---
title: "Academy Level 2 — Assessment and Certification architecture view"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-level2-view-assessment-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-system-and-component-architecture-v1.1]]", "[[academy-assessment-and-certification-architecture-v1.2]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/01_Architecture-Views/06_Assessment-and-Certification/academy-level2-view-assessment-v1.0.md"
tags: [academy, architecture, navigation, level-2, locked]
---

# Assessment and Certification — Level 2 view

This **Founder-approved Level 2 architecture view** synthesises source-linked responsibilities at stated scope (D-482); the grouped trace is not exhaustive reconciliation or evidence of implementation.

**Related Level 2 architecture documents:** [[academy-l2-formal-assessment-and-certification-v1.0]], [[academy-l2-faculty-qualification-and-assignment-v1.0]].

**Approved architecture (D-474):** [[academy-l2-governed-learner-journey-v1.0]].

**Approved action-level architecture (D-474):** [[academy-l2-teaching-assessment-and-entitlement-authorisation-v1.0]]. The source role cells remain authoritative.

**Approved Level 2 lifecycle architecture (D-475):** [[academy-l2-reviewed-learning-session-evidence-v1.0]].

**Approved Level 2 architecture (D-477):** [[academy-l2-assessment-evidence-rights-and-certificate-review-v1.0]].

**Approved Level 2 architecture (D-479):** [[academy-l2-ag-completion-and-fde-study-gates-v1.0]], [[academy-l2-assessment-fairness-and-review-handoffs-v1.0]].

**Approved Level 2 architecture (D-480):** [[academy-l2-content-release-dependency-and-withdrawal-v1.0]].

## Level 2 assessment and certification architecture — approved at stated scope

The [[academy-assessment-and-certification-architecture-v1.2|Assessment Foundation]] governs this view; [[academy-l2-formal-assessment-and-certification-v1.0|formal assessment]] and [[academy-l2-assessment-fairness-and-review-handoffs-v1.0|fairness and review handoffs]] provide shared detail. This is a logical synthesis, not an assessment bank or operating service.

| Transition | Logical responsibility and handoff | Protection or unresolved boundary |
|---|---|---|
| Define and disclose | SYS-04 and SYS-07 relate approved programme capabilities, evidence and standards; SYS-05 delivers notices and learning material. | Tell learners before evidence counts, including the formal purpose, recording where applicable, standards, permitted help and human role. Practice is not formal by default. |
| Reviewed learning session | SYS-06 conducts the designated session; SYS-07 routes relevant responses, AI observations and uncertainty to assigned faculty for review. | The faculty member can inspect underlying evidence and challenge the brief. It counts formally only with advance notice, defined evidence and standards, an assigned approved assessor and a feedback/challenge route. Ordinary private tutoring is not automatically shared. |
| Submit formal evidence | SYS-07 receives programme-defined work, checks the applicable submission and assignment context and protects evidence; SYS-01 independently authorises access. | A pre-expiry submission may be assessed later without granting ongoing general access. Interruption is not automatic failure. Sponsor reporting does not by default expose answers, private chats or faculty notes. |
| Independent decision | Quintuple approves and assigns the human assessor, who considers relevant evidence and applies the programme standard; AI observations are advisory. | Manage conflicts and provide feedback and an appropriate challenge/reassessment route. Misconduct requires human review. FDE requires evidence of at least one relevant actual run or test, not necessarily a live demo; 0–4 technical audit ratings are not an automatic pass. AG requires its approved project and Professional Review standard. Both initial Professional Reviews are asynchronous recorded AI conversations, followed by independent human assessment. |
| Completion and certificate | SYS-07 records the accountable decision and separately authorised certificate action; SYS-04 uses verified full AG completion for applicable FDE access even if certificate issuance is pending. | Neither purchase, content progress, a single run, AI score nor a certificate request itself proves completion. A departing sponsored learner retains an independently retainable earned certificate through a separately defined process. |
| Challenge, correction and retention | SYS-08 routes permitted support; SYS-07 retains relevant evidence and decision history under the applicable approved process; SYS-09 traces actions with minimum necessary detail. | Record access, corrections and lawful disposal remain subject to privacy, legal and retention review. Do not erase a decision trail or promise indefinite retention. |

**Failure boundary:** If identity, permission or required trace cannot be established, block the affected evidence access or decision; do not bypass controls during an outage. Recovery rechecks assignment and scope. Exact review windows, appeals, certificate authority, retention, capacity and operational procedures remain open. No assessment, review, test or issuance is claimed. See [[academy-l2-assessment-evidence-rights-and-certificate-review-v1.0|evidence and certificate review]] and [[academy-l2-faculty-qualification-and-assignment-v1.0|faculty qualification and assignment]].

## Foundational inputs and draft traces

- [[academy-assessment-and-certification-architecture-v1.2|Assessment source]] → [[academy-foundation-l2-l4-trace-assessment-v0.1|Level 2/4 trace and open findings]]

## Mapped responsibilities

| Source section | Requirement grouping | Logical systems and component navigation |
|---|---|---|
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §2–4 | Distinguish practice, reviewed Tutor session and formal assessment; notify beforehand when evidence counts. | [[academy-level2-system-06-index-v0.1|SYS-06]] / [[academy-level2-components-system-06-index-v0.1|CMP-13]]; [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15]]; [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-26]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §5–7 | Programme standards and evidence support explicitly assigned human decisions; AI advice is not a pass. | [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15, CMP-16]]; [[academy-level2-system-04-index-v0.1|SYS-04]] / [[academy-level2-components-system-04-index-v0.1|CMP-08]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §5 | FDE ZIP evidence includes at least one relevant actual run/test; asynchronous AI Professional Review followed by human decision. | [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15, CMP-17]]; [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-24]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §6 | Separate paid-content progress and B2B credit bands from mastery, practice and assessment. | [[academy-level2-system-05-index-v0.1|SYS-05]] / [[academy-level2-components-system-05-index-v0.1|CMP-10]]; [[academy-level2-system-04-index-v0.1|SYS-04]] / [[academy-level2-components-system-04-index-v0.1|CMP-07]]; [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §8–9 | Protect assessment material; feedback, challenges, fair treatment and human-controlled certificates. | [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15, CMP-17]]; [[academy-level2-system-01-index-v0.1|SYS-01]] / [[academy-level2-components-system-01-index-v0.1|CMP-03]]; [[academy-level2-system-08-index-v0.1|SYS-08]] / [[academy-level2-components-system-08-index-v0.1|CMP-18]] |
| [[academy-assessment-and-certification-architecture-v1.2|Assessment]] §10–11 | Govern assessment changes, evidence retention, reviewer capacity, location and release evidence. | [[academy-level2-system-07-index-v0.1|SYS-07]] / [[academy-level2-components-system-07-index-v0.1|CMP-15, CMP-16, CMP-17]]; [[academy-level2-system-09-index-v0.1|SYS-09]] / [[academy-level2-components-system-09-index-v0.1|CMP-20]]; [[academy-level2-system-11-index-v0.1|SYS-11]] / [[academy-level2-components-system-11-index-v0.1|CMP-24, CMP-25]] |

The corpus boundary and lesson blueprint appear in all applicable views without copying their source files. Level 4 requirements remain in their current authoritative locations, referenced from the linked traces; Level 4 organisation is not performed in this Level 2 work. Any genuinely missing responsibility or conflict is an open finding to discuss with the Founder, not permission to redraft.

## Approved logical system architecture files

The actual approved files are stored once in their respective Level 2 system folders; these links do not imply exclusive ownership by this foundation.

- [[academy-sys-01-identity-access-architecture-v1.0|SYS-01 system architecture]]
- [[academy-sys-04-programme-entitlements-architecture-v1.0|SYS-04 system architecture]]
- [[academy-sys-05-content-delivery-architecture-v1.0|SYS-05 system architecture]]
- [[academy-sys-06-ai-teaching-knowledge-architecture-v1.0|SYS-06 system architecture]]
- [[academy-sys-07-assessment-faculty-architecture-v1.0|SYS-07 system architecture]]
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
| v0.1 | 2026-11-23 | Linked action-level authorisation architecture drafts. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 lifecycle drafts. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 boundary drafts. |
| v0.1 | 2026-11-23 | Linked source-derived Level 2 lifecycle drafts. |
| v0.1 | 2026-11-23 | Linked new source-derived Level 2 boundary drafts. |
| v0.1 | 2026-11-23 | Expanded navigation into a substantive source-linked Level 2 architecture draft. |
| v1.0 | 2026-11-23 | Founder approved this view at stated scope (D-482); open decisions and unexecuted checks remain. |
