---
title: "Academy — Level 4 Founder decisions and design status bulk batch"
version: "1.3"
status: locked
supersedes: "[[academy-level4-founder-decision-and-status-bulk]]"
---

# Level 4 bulk batch C: decisions and honest design status

> **D-547 controlled clarification:** invitation expiry is exactly 168 elapsed hours after Academy issue/queue, not confirmed delivery. Exact inclusivity, event evidence and recovery remain open. [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547]] governs; no test or build is authorised.

> **D-546 controlled clarification:** In direct or sponsored AG + FDE bundles, FDE validity begins when the eligible learner deliberately initiates FDE. First paid-activity access alone was not selected as the trigger. Interaction, evidence and exact clock details remain open; [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] governs over older conflicting wording. No build or test is authorised.

> **D-541 clock reconciliation:** controlled successor applies the approved clock rules at stated scope. Other source approvals and unresolved options remain; no implementation or test is authorised. [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]] governs.


> **Founder-approved working design (D-539), at stated scope.** D-541 clarifies the specific direct AG, sponsored AG, FDE bundle and invitation anchors. The options below only concern unresolved details; [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]] prevails. No implementation, test or release authorised.

## What is decided and what is not

The Founder approved the working Level 4 model and successive **scoped working designs**, most recently D-538: [[academy-level4-relationship-and-integrity-design-bulk|relationships]], [[academy-level4-additional-operation-contracts-bulk|14 operation proposals]] and [[academy-level4-end-to-end-evidence-scenarios-bulk|16 unexecuted scenarios]]. Approving a working design does **not** select its explicitly unselected business options, approve the underlying draft communications, settle legal/security/financial choices, authorise SQL/development/testing/release or establish a complete physical schema. Onboarding remains reserved for a separate frontend/product discussion.

The **184 Level 2 groups** are covered at their grouped wording in the Level 3 working baseline; that is not exhaustive atomic coverage or proof the communications and all data/contract detail are finished. We will not reopen the 184 groups merely to do Level 4. Resolve a real requirement or architecture conflict through the appropriate controlled amendment/ADR, not silently.

## Decision package — recommendations for explicit Founder discussion

The FDE start action in section A and elapsed invitation duration in section B are selected by D-546 and D-547; other options remain unselected. Some are business policy choices; others require expert analysis and should not be put to the Founder as if a decision is already made. Alternative wording may be needed after source, operational and legal review. UI and onboarding details are deferred.

### A. What counts as the learner starting bundle FDE? — decided

**Already approved (D-541):** direct AG starts at purchase; sponsored AG at that learner’s invitation acceptance; FDE in either AG + FDE bundle when that learner starts FDE. Each is one year. Preview does not start validity; access and eligibility remain independent.

- **Selected by D-546 — learner-initiated start:** the learner consciously initiates FDE after eligibility is confirmed; the system records the actual authorised FDE start.
- **Not selected — first paid activity:** the first authorised access to a paid FDE activity records the start, after the learner has been appropriately informed.
- **Remaining design:** Define the interaction and trustworthy evidence of deliberate initiation, and handle accidental actions, accessibility, retries, notification and interruptions. The separate frontend discussion decides presentation; timestamp proof, timezone and exceptions remain open.

### B. How should the seven-day invitation deadline be calculated? — decided

**Already approved:** invitation expires seven days after Academy issue/queue, not provider acceptance or delivery; cancellation/expiry before acceptance releases its reservation, and resend is a new invitation with fresh checks.

- **Selected by D-547 — elapsed time:** seven elapsed 24-hour periods from the actual recorded issue instant.
- **Not selected — calendar-day boundary:** seven calendar days using a disclosed business timezone and defined cutoff.
- **Remaining design:** D-547 selects 168 elapsed hours from issue/queue. Define trustworthy issue-event evidence, timezone display, edge inclusivity, acceptance/expiry races and exception handling; independent legal and operational review remains.

### C. Version transition and correction

**Already approved:** keep the learner's enrolled version unless an approved transition or necessary approved correction is recorded and appropriately notified. Do not assume every asset must be regenerated.

**Working direction:** keep version by default, allow individually authorised transition/correction only after impact assessment. Define the accountable approver, affected learners, progress and formal evidence, notice and binding representation; source amendments require their own authority. This applies the existing boundary rather than offering silent migration as an equally permissible default.

### D. Programme credit calculation and financial terms

**Already approved:** per-programme weighted paid-content progress at formal removal: ≤20% full credit; >20–50% half; >50% none; same-programme halves may combine. Suspension is not removal.

**Still required:** actual approved AG/FDE paid-content weights, numerical precision/rounding, treatment of authorised corrections, accounting, validity/value/expiry, refunds and tax/legal handling. Prepare proposed weights from programme authorities and options with financial/legal review; do not invent a rate, promise or adjustment.

### E. Identity continuity and operational authority

**Already approved:** separate accounts, current proof and recovery restrictions, authorised organisation withdrawal notices and no assumed support override; unavailable-owner replacement requires Quintuple verification and a separate decision.

**Still required:** safe verified human-reviewed pathways for withdrawal of an active/only accessible sponsored address and a genuinely unavailable owner, with appropriate learner access, evidence, privacy, scope and notice. Assess options with security/legal specialists; no blanket bypass is approved.

### F. Human capacity, assessment window and incident recovery

**Already approved:** independent authorised human assessment, challenge, per-actual-persona-denial Founder review, required-trace failure boundary and Founder-approved restart. Show an established expected assessment window; if none is established say it is not yet known and route for authorised human determination.

**Still required:** actual reviewer/support capacity, realistic window when known, accessible challenge and human escalation, durable individual-denial recovery, incident responsibility and qualified privacy/retention review. Do not invent staff, deadline, SLA, working queue or kill switch.

## Design work status — grouped, not a completion percentage

| Area | Present baseline | What remains before a complete applicable design / separately governed use |
|---|---|---|
| Records and fields | Five existing data families contain 39 record candidates plus four shared candidates; field/lifecycle and policy leads are mapped. | Final necessary fields, programme/version linkage, state-specific constraints, exact physical relationships, retention and access. Those 43 are not a guaranteed production table count. |
| Operations and interfaces | 29 existing operation proposals traced; 14 further logical candidates described; source-role matrix of 59 actions mapped to resource leads. | Complete actual required operations and field/action/role policies including file, tools, privileged/background paths, precise retry/failure handling and independent review. Counts are proposals, not exhaustive APIs or implemented controls. |
| Communications | 48 candidates consolidated from ten topic drafts; common delivery contract and templates are also draft. | Source-linked review, approve needed requirements/fields and messages separately, legal/accessibility/provider/operational review; no delivery mechanism or SLA presumed. |
| Privacy, security, safety and recovery | Data categories, selected cases, trace and denial/withdrawal/uncertainty boundaries documented. | Lawful basis, data location/provider terms, retention/disposal, operational owners/capacity, incident/recovery and independent security/privacy/financial review. |
| Verification and delivery | 16 connected scenarios plus other candidate positive/negative/race cases drafted. | Actual fixtures and tests, independent human review and remediation when separately authorised; programme/assessment capacity, build and release gates remain. None of the scenarios has been run. |
| Onboarding/frontend | Founder deferred the user-specific, post-signup and payment-stage onboarding discussion. | Handle experience, required vs optional user information and payment-stage collection in that separate discussion; do not silently add fields or screens here. |

## Current next action

Continue bounded detailed design in bulk, using the [[academy-level4-relationship-constraints-bulk|relationship constraint register]] and [[academy-level4-operation-input-output-bulk|operation input/output proposals]] as a working package. Prepare explicit A/B decisions above with the implications and expert dependencies when the Founder chooses to discuss them, while completing remaining concrete field/state, communication and cross-boundary work in parallel. No blanket approval of options is implied by approval of this status document. Level 4 is not yet certified complete; no development, tests or release are authorised by these review aids.


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.1 | 2026-11-23 | Apply D-541 clock clarification at stated scope; preserve predecessor and independent design/review gates. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.2 | 2026-11-23 | Apply D-546 deliberate FDE start clarification; preserve predecessor and independent design and review gates. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.3 | 2026-11-23 | Apply D-547 elapsed invitation duration at stated scope; preserve predecessor and independent review gates. |


## Filename consolidation record

The approved latest revision is preserved at its existing version. Its earlier working-tree revision files were removed after their approved contents were incorporated into this latest revision; their histories remain available in Git. This filename consolidation does not change any decision, approval scope, or authority.
