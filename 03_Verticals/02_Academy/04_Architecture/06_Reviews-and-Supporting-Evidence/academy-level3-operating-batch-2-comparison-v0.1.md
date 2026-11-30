---
title: "Academy — Level 3 Operating grouped comparison, batch 2"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-level3-scope-and-inventory-plan-v0.1]]", "[[academy-level3-grouped-coverage-inventory-v0.1]]", "[[academy-level2-operating-requirement-coverage-review-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/academy-level3-operating-batch-2-comparison-v0.1.md"
tags: [academy, level-3, operating, review, draft]
---

# Level 3 Operating comparison — batch 2

Compared the **named grouped concerns**, their cited approved Level 2 boundaries and the actual named locked Level 3 specification requirements. Coverage below is a working match for each grouped statement, not a claim that every condition in the entire Level 2 documents, all linked programme materials or all implementation details have been independently audited. One evidence source may serve multiple groups; cross-foundation duplication remains to be reconciled before counting unique requirements. An unchosen operational detail is not necessarily a missing Level 3 requirement. Candidate checks have not been executed.

| Group | Approved Level 2 boundary | Approved Level 3 evidence | Responsible systems/components | Comparison and open detail |
|---|---|---|---|---|
| OP-03 | [[academy-l2-governed-learner-journey-v1.0|Approved Level 2 boundary]] | [[academy-content-learning-delivery-detailed-specification-v1.3|CD-06, CD-07 and learning-activity handoff]]; [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-01]] | SYS-05/07; CMP-10/15–17 | CD-06 joins teaching, audio, activities and Tutor; CD-07 says a page view or audio end alone is not competence, its learning-activity handoff separates practice/progress from a formal decision, and AF-01 distinguishes practice, formal evidence and passing. Programme-specific transitions remain open. |
| OP-04 | [[academy-l2-governed-learner-journey-v1.0|Approved Level 2 boundary]] | [[academy-content-learning-delivery-detailed-specification-v1.3|CD-07]]; [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-04]] | SYS-05/06; CMP-10/13/26 | CD-07 keeps approved forward order and permits revisits within entitlement; TK-04 adapts explanation/practice without curriculum redesign. Programme prerequisites and style evaluation remain open. |
| OP-06 | [[academy-l2-organisation-authority-and-reporting-v1.0|Sponsor privacy]]; [[academy-l2-current-context-and-revocation-v1.0|Separate accounts]] | [[academy-identity-account-access-detailed-specification-v1.8|IA-01]]; [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-04]] | SYS-01/03/07; CMP-01/03/04/15 | IA-01 requires separate direct and sponsored accounts and different addresses without automatic transfer; AF-04 excludes raw answers, chats and private notes from sponsor access by default. |
| OP-07 | [[academy-l2-current-context-and-revocation-v1.0|Approved Level 2 boundary]] | [[academy-identity-account-access-detailed-specification-v1.8|IA-15]]; [[academy-component-spec-policy-enforcement-v1.0|policy-enforcement component specification]] | SYS-01/04; CMP-03/06 | IA-15 assesses actor, action, resource, purpose, scope, role, relationship, entitlement and conditions at each protected boundary; the component specification independently checks consent/privacy, default denial and current facts. Technical policy mechanisms remain open. |
| OP-11 | [[academy-l2-organisation-verification-and-registrant-authority-v1.0|Approved Level 2 boundary]] | [[academy-identity-account-access-detailed-specification-v1.8|IA-03, IA-11]]; [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-01]] | SYS-01/03; CMP-03/04/05 | IA-11/OE-01 distinguish verified organisation and registrant authority from verified learner email; IA-03 scopes separately held roles/relationships. Evidence and lawful handling remain open. |
| OP-15 | [[academy-l2-persona-authority-and-handoff-v1.0|Approved Level 2 boundary]] | [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-01]]; [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-04]]; [[academy-sys-06-ai-teaching-knowledge-specification-v1.0|SPEC-06-R05]] | SYS-06/08; CMP-03/12/13/18 | TK-01 and SPEC-06-R05 require current paid Tutor entitlement and appropriate scope; SG-04 prevents Orbi as a teaching-entitlement workaround and requires independent recipient checks. |
| OP-16 | [[academy-l2-orbi-support-allowance-and-human-route-v1.0|Approved Level 2 boundary]] | [[academy-support-governance-trace-safety-detailed-specification-v1.8|SG-01, SG-02]] | SYS-08; CMP-18 | SG-01 permits direct human request without exhausting AI; SG-02 leaves free Orbi daily amount/reset/capacity undecided and retains the human route. It does not promise immediate availability. |
| OP-17 | [[academy-l2-paid-programme-start-validity-and-expiry-v1.0|Approved Level 2 boundary]] | [[academy-organisation-programme-entitlement-detailed-specification-v1.3|OE-10]]; [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-01, AF-29]] | SYS-04/07; CMP-06/08/15/16 | OE-10 starts each paid programme’s own validity at that programme’s start, not purchase/free preview; AF-01/29 distinguish access, completion, qualification and assignment. Exact start event and other policy detail remain open. |
| OP-21 | [[academy-sys-07-assessment-faculty-architecture-v1.0|Local tooling and actual run/test]]; [[academy-l2-fde-project-evidence-intake-and-review-v1.0|Evidence and independent decision]]; [[academy-l2-ordered-lesson-content-boundaries-v1.0|No assumed hosted sandbox]] | [[academy-sys-07-assessment-faculty-specification-v1.0|SPEC-07-R02, SPEC-07-R04]]; [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-06, AF-20]] | SYS-07; CMP-15/16/24 | SPEC-07-R04 and AF-06 require local VS Code/OpenCode, ZIP and actual run/test for certification; AF-20 and SPEC-07-R02 keep AI audit advisory and human decision independent, with no Academy coding agent or mandatory live demo implied. Secure intake remains open. |
| OP-23 | [[academy-l2-faculty-qualification-and-assignment-v1.0|Approved Level 2 boundary]] | [[academy-assessment-faculty-certificate-detailed-specification-v1.8|AF-11, AF-27, AF-29]]; [[academy-sys-07-assessment-faculty-specification-v1.0|SPEC-07-R03]] | SYS-04/07; CMP-08/15/16 | AF-11/27 require verified full AG completion before AG FQP study while certificate may be pending; AF-29 distinguishes qualification and assignment. Verification evidence, review capacity and safe demonstrations remain open. |
| OP-26 | [[academy-l2-persona-denial-decision-and-recheck-v1.0|Approved Level 2 boundary]] | [[academy-persona-workforce-coordination-detailed-specification-v1.1|PW-07, PW-08, PW-09]] | SYS-01/02/08/09; CMP-03/12/19/20 | PW-07 routes every actual denial through Nex to Founder while retaining each event; PW-08 makes decision request-specific; PW-09 requires separately authorised execution and fresh privacy/consent/organisation checks. |
| OP-28 | [[academy-l2-trace-pause-and-recovery-v1.0|Approved Level 2 boundary]] | [[academy-persona-workforce-coordination-detailed-specification-v1.1|PW-15]] | SYS-09; CMP-21 | PW-15 permits Founder pause at capability/persona/all scope, other operators only if separately authorised and Founder restart approval. Stop/flag/notify handling is described; no operator or operational switch is assumed. |
| OP-30 | [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|Approved Level 2 boundary]] | [[academy-ai-teaching-knowledge-detailed-specification-v1.5|TK-02, TK-03]] | SYS-05/06/07; CMP-03/09/13–15 | TK-02 uses approved curriculum as primary and distinguishes model general knowledge; TK-03 limits retrieval to authorised material and excludes protected assessment, private guidance and unrelated organisation records. Source filtering mechanisms remain open. |

## Cross-group and unresolved checks

- OP-03, OP-04 and OP-30 are connected to Learning, Tutor and Corpus groups; retain different sequence, evidence and retrieval conditions rather than counting the overlap as separate unique requirements automatically.
- OP-11 and OP-06 share identity/organisation boundaries with Authorisation; verification of an organisation, a person and a role are separate. OP-15 and OP-16 share support/Tutor boundaries but entitlement and human-support availability remain distinct.
- OP-17 and OP-23 concern paid access, qualification and assignment, not one combined lifecycle. OP-21 concerns actual FDE assessment evidence; an actual requirement does not mean a test or learner run was performed.
- OP-26 and OP-28 concern different Founder controls: a denial decision does not authorise execution, and a paused capability cannot restart without the applicable Founder decision. Broader role-cell-by-role-cell Level 3 equivalence remains unchecked.
- Later architecture in full, detailed interfaces, legal/privacy review, safe execution, reviewer capacity and actual acceptance results require separate examination. No new Level 3 specification, amendment, implementation or release is approved by this review.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared thirteen named Operating groups to approved Level 2 boundaries and specific approved Level 3 requirements. |
