---
title: "Academy — Operating foundation Level 2 requirement coverage review"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, pmopod]
related: ["[[academy-operating-architecture-v1.1]]", "[[academy-level2-view-operating-v1.0]]", "[[academy-level2-completion-inventory-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-operating-requirement-coverage-review-v0.1.md"
tags: [academy, architecture, level-2, review, requirement-coverage, draft]
---

# Operating foundation — Level 2 requirement coverage review

Working review of [[academy-operating-architecture-v1.1|Operating Architecture v1.1]], sections 1–8, against approved Level 2 architecture, starting with [[academy-level2-view-operating-v1.0|Operating view]] and the specific evidence below. Scope is **logical Level 2 coverage**, not software implementation, test execution, legal review or later-layer completeness. The source is a narrative foundation without numbered requirements: the 37 review units below are **reviewer-defined groupings**, not a canonical atomic requirement count. Units combine related source statements, may overlap and cannot be added to other foundations as unique Academy-wide requirements. Section 8 approval history and background vision are not treated as additional product requirements. All source sections are considered, but **some grouped units still need detailed verification**; do not treat this review as a sign-off.

A = matched to the cited locked, Founder-approved Level 2 document at its stated scope; U = needs further verification against the whole wording and later decisions. A is a documentation judgment, not evidence of implemented functionality, exhaustive cross-source role-cell equivalence, a closed operational choice, or readiness. A single evidence link is a starting point, not necessarily the only Level 2 document supporting that requirement. An unverified unit is not a confirmed missing requirement or amendment. Drafted includes approved material, rather than being a mutually exclusive status. No gap or change is counted as zero until the U units are examined.

| ID | Source | Requirement grouping | Level 2 evidence | Finding |
|---|---|---|---|---|
| OP-01 | §1, §6 | Academy is one education vertical; shared principles or infrastructure do not confer cross-vertical access. | [[academy-l2-data-service-and-operational-boundaries-v1.0|Approved Level 2 boundary]] | A |
| OP-02 | §1, §3 | The architecture connects programmes, learners, organisations, teaching, assessment, personas and human governance without imposing a new hierarchy over approved sources. | [[academy-system-and-component-architecture-v1.1|approved Level 2 evidence]]; [[academy-level2-view-operating-v1.0|approved Level 2 evidence]] | A |
| OP-03 | §2.1, §3–4 | Learning joins teaching, practice and evidence; content viewing or practice alone is not competence or formal assessment. | [[academy-l2-governed-learner-journey-v1.0|Approved Level 2 boundary]] | A |
| OP-04 | §2.2, §3–4 | The approved programme sequence governs; adapt explanation and practice, not curriculum order. | [[academy-l2-governed-learner-journey-v1.0|Approved Level 2 boundary]] | A |
| OP-05 | §2.3, §3 | Quintuple controls current curriculum, faculty and assessment; an assigned approved human decides formal outcomes, not AI. | [[academy-l2-faculty-qualification-and-assignment-v1.0|Approved Level 2 boundary]] | A |
| OP-06 | §2.4, §3 | Direct and sponsored relationships use separate accounts and emails; sponsorship does not grant private chats, raw answers or faculty notes. | [[academy-l2-organisation-authority-and-reporting-v1.0|Sponsor privacy]]; [[academy-l2-current-context-and-revocation-v1.0|Separate accounts]] | A |
| OP-07 | §2.5, §3 | Identity, entitlement, purpose, privacy and scope are checked throughout protected learner interactions. | [[academy-l2-current-context-and-revocation-v1.0|Approved Level 2 boundary]] | A |
| OP-08 | §2.6, §3 | Private conversation, optional memory, learning activity, formal evidence and audit trace have separate purposes and access boundaries. | [[academy-l2-learner-memory-and-record-boundaries-v1.0|Approved Level 2 boundary]] | A |
| OP-09 | §2.7, §7 | Preserve approved teaching and decisions; do not assume legacy MVP repositories or audits are a fresh-build blueprint. | [[academy-l2-data-service-and-operational-boundaries-v1.0|Approved Level 2 boundary]] | A |
| OP-10 | §3 | Programme purpose, ownership, versions and impact review must be governed; first scope is AG and FDE, not the entire future portfolio. | [[academy-l2-programme-content-change-and-localisation-v1.0|Content governance]]; [[academy-sys-07-assessment-faculty-architecture-v1.0|Quintuple programme authority]]; [[academy-level2-view-operating-v1.0|First-scope operating view]] | A |
| OP-11 | §3–4 | Verify organisation and representative authority separately from the learner identity and independently scope roles and relationships. | [[academy-l2-organisation-verification-and-registrant-authority-v1.0|Approved Level 2 boundary]] | A |
| OP-12 | §3–4 | Payment, seat, programme entitlement, validity and programme-specific credits are separate, with one learner seat able to carry multiple programme entitlements. | [[academy-l2-organisation-seats-and-entitlements-v1.0|Approved Level 2 boundary]] | A |
| OP-13 | §3–4 | Provide approved written teaching and prepared audio, relevant activities and revisits under the programme sequence; prepared audio is not live conversational voice. | [[academy-l2-lesson-delivery-and-content-lineage-v1.0|Lesson delivery and revisit]]; [[academy-l2-programme-content-change-and-localisation-v1.0|Prepared audio is not live voice]] | A |
| OP-14 | §3–4 | Give verified users first two AG and FDE lessons in text and prepared audio, without teaching Tutor. | [[academy-l2-governed-learner-journey-v1.0|Approved Level 2 boundary]] | A |
| OP-15 | §3–4 | Paid teaching Tutor requires entitlement and programme rules; free Orbi support cannot bypass Tutor entitlement. | [[academy-l2-persona-authority-and-handoff-v1.0|Approved Level 2 boundary]] | A |
| OP-16 | §3–4 | Free users retain a direct human support route; the free Orbi daily limit remains undecided. | [[academy-l2-orbi-support-allowance-and-human-route-v1.0|Approved Level 2 boundary]] | A |
| OP-17 | §3–4 | Each paid programme has its own activation and validity; purchase or sponsorship is not completion, FQP qualification or assignment. | [[academy-l2-paid-programme-start-validity-and-expiry-v1.0|Approved Level 2 boundary]] | A |
| OP-18 | §3–4 | Formal assessment discloses rules, assistance and evidence use; protect answers and support feedback, challenge, accommodations and interruptions. | [[academy-l2-formal-assessment-and-certification-v1.0|Disclosure and protected evidence]]; [[academy-l2-assessment-fairness-and-review-handoffs-v1.0|Feedback, challenges and interruption]] | A |
| OP-19 | §3–4 | An assigned approved human reviews and decides formal assessment; authorised certificate issuance is a separate outcome. | [[academy-l2-formal-assessment-and-certification-v1.0|Approved Level 2 boundary]] | A |
| OP-20 | §3–4 | Valid evidence submitted before expiry can be reviewed after expiry without extending general learning access. | [[academy-l2-paid-programme-start-validity-and-expiry-v1.0|Approved Level 2 boundary]] | A |
| OP-21 | §3–4 | FDE learners work locally with VS Code and OpenCode and submit ZIP/evidence; an actual run/test supports qualification, with advisory AI and independent human decision; no hosted agent or compulsory live demonstration is assumed. | [[academy-sys-07-assessment-faculty-architecture-v1.0|Local tooling and actual run/test]]; [[academy-l2-fde-project-evidence-intake-and-review-v1.0|Evidence and independent decision]]; [[academy-l2-ordered-lesson-content-boundaries-v1.0|No assumed hosted sandbox]] | A |
| OP-22 | §3–4 | An earned B2B certificate may be retained independently after sponsorship ends without transferring organisation learning records. | [[academy-l2-organisation-seats-and-entitlements-v1.0|Approved Level 2 boundary]] | A |
| OP-23 | §3–4, §7 | AG FQP study requires verified full AG completion including formal requirements; certificate issuance may follow; qualification and assignment are separate. | [[academy-l2-faculty-qualification-and-assignment-v1.0|Approved Level 2 boundary]] | A |
| OP-24 | §3–4 | Orbi handles routine support and an appropriate human route exists; authorised human staff handle complex support and incidents under access rules. | [[academy-l2-support-disclosure-and-human-review-v1.0|Approved Level 2 boundary]] | A |
| OP-25 | §3, §5 | Lumi, Orbi, Pris and Nex have distinct functions; Pris advises while independent controls enforce, and Nex prepares denials for Founder review. | [[academy-l2-persona-authority-and-handoff-v1.0|Approved Level 2 boundary]] | A |
| OP-26 | §3, §5 | Every actual denied persona request remains blocked and routes through Nex/Masterpod for Founder decision; any approval is request-specific and cannot waive independent controls. | [[academy-l2-persona-denial-decision-and-recheck-v1.0|Approved Level 2 boundary]] | A |
| OP-27 | §5 | The Founder owns reserved persona decisions; human staff work within explicit delegation, while Quintuple rather than organisations appoints current faculty and assessors. | [[academy-l2-faculty-qualification-and-assignment-v1.0|Approved Level 2 boundary]] | A |
| OP-28 | §5 | Founder may pause a capability, persona or all personas; only separately authorised named people may also pause, and Founder approval is needed for restart. | [[academy-l2-trace-pause-and-recovery-v1.0|Approved Level 2 boundary]] | A |
| OP-29 | §5 | Trace is minimised, scoped and protected against silent alteration; required permission or trace failure blocks affected interactions absent a separately approved safe process. | [[academy-l2-trace-access-correction-and-disposal-v1.0|Approved Level 2 boundary]] | A |
| OP-30 | §6 | Tutor teaching is grounded in approved Academy content; permitted general knowledge is distinguished from Academy policy; protected assessment, private and cross-organisation data are not automatically available. | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Approved Level 2 boundary]] | A |
| OP-31 | §6 | The vault is an authoring source, not assumed runtime; approved lessons, scripts, audio and files have controlled production lineage and correction. | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Approved Level 2 boundary]] | A |
| OP-32 | §6 | Use AWS-first and PostgreSQL-centred direction without assuming live resources or a production selection; S3 is intended for files/audio and local PostgreSQL is the fresh local direction. | [[academy-l2-data-service-and-operational-boundaries-v1.0|Approved Level 2 boundary]] | A |
| OP-33 | §6 | India is the learner-data storage and AI-processing target; the US/EU exception for fictional projects does not extend automatically to learner records or review conversations. | [[academy-l2-data-service-and-operational-boundaries-v1.0|Approved Level 2 boundary]] | A |
| OP-34 | §7 | Verify full AG completion before FDE study beyond the preview; a certificate may be pending and no external substitute is approved; the FDE FQP experienced-entry route is separate. | [[academy-l2-ag-completion-and-fde-study-gates-v1.0|Approved Level 2 boundary]] | A |
| OP-35 | §7 | Required evidence, notice, recovery, capacity, free support limit, privacy/retention and provider decisions remain open; unlimited entitled Tutor intention does not select a new cap or charge. | [[academy-l2-tutor-usage-and-cost-attribution-v1.0|Tutor costs and terms]]; [[academy-l2-orbi-support-allowance-and-human-route-v1.0|Support capacity and allowance]]; [[academy-l2-data-service-and-operational-boundaries-v1.0|Provider, privacy and recovery]] | A |
| OP-36 | §7 | Reconciliation of applicable current obligations and non-legacy canon must precede relevant technical choices; old Academy technical ADRs are historical by default under later D-435. | [[academy-l2-data-service-and-operational-boundaries-v1.0|Approved Level 2 boundary]] | A |
| OP-37 | §7–8 | Drafting and approval alone do not authorise implementation, infrastructure, migration, deployment or release; later layers and readiness need their own authority. | [[academy-l2-data-service-and-operational-boundaries-v1.0|Approved Level 2 boundary]] | A |

## Working counts and unresolved work

| Measure | Count | Interpretation |
|---|---:|---|
| Reviewer-defined requirement groupings | 37 | A pragmatic working decomposition, not an authoritative count of atomic requirements. |
| Matched to approved Level 2 (A) | 37 | Approved logical coverage at stated scope. This is also the minimum known drafted count, since approved material was drafted. |
| Needs further verification (U) | 0 | Coverage or exact wording still requires comparison; not yet classed missing or needing change. |
| Confirmed missing | Not established | U units must be resolved first; no inference of zero. |
| Confirmed changes required | Not established | No amendment is approved by this review. |

**Follow-up:** OP-02 has a grouped match in the integrated architecture’s current-foundation precedence and controlled-conflict rule. A finer-grained pass remains necessary even for matched grouped rows. The detailed [[academy-level2-targeted-coverage-checks-v0.1|targeted coverage checks]] records the evidence used for OP-10, OP-13, OP-18, OP-21 and OP-35, and outstanding conditions.

The other eight Level 1 foundations are **not reviewed by this document**; the [[academy-level2-persona-requirement-coverage-review-v0.1|Persona]] and [[academy-level2-corpus-requirement-coverage-review-v0.1|Corpus]] reviews are separately in progress. Authorisation's 272 role/action cells require semantic comparison, not merely transcribing them. This review creates no product, database, infrastructure or release authority and does not alter a locked source. Findings are draft pending review.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Began source-to-Level-2 operating coverage review with explicit matched and unresolved units; no approval or implementation claimed. |
| v0.1 | 2026-11-23 | Rechecked five operating groupings against complementary approved Level 2 sources; finer-grained and cross-foundation verification remain open. |
| v0.1 | 2026-11-23 | Mapped OP-02 to approved evidence after direct grouped comparison; individual conditions remain subject to finer-grained review. |
