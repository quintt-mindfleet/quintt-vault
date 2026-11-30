---
title: "Academy — Level 4 Founder decisions and design status bulk batch"
version: "1.0"
status: locked
supersedes: "[[academy-level4-founder-decision-and-status-bulk-v0.1]]"
---

# Level 4 bulk batch C: decisions and honest design status


> **Founder-approved working design (D-539), at stated scope.** The Founder subsequently directed that paid validity starts at purchase and the invitation period from sending (D-540). Earlier start/clock options in this document are historical; source amendments and unresolved application details are tracked in [[academy-level4-purchase-and-invitation-clock-change-impact-v0.1|clock change impact]]. No implementation, test or release authorised.

## What is decided and what is not

The Founder approved the working Level 4 model and successive **scoped working designs**, most recently D-538: [[academy-level4-relationship-and-integrity-design-bulk-v1.0|relationships]], [[academy-level4-additional-operation-contracts-bulk-v1.0|14 operation proposals]] and [[academy-level4-end-to-end-evidence-scenarios-bulk-v1.0|16 unexecuted scenarios]]. Approving a working design does **not** select its explicitly unselected business options, approve the underlying draft communications, settle legal/security/financial choices, authorise SQL/development/testing/release or establish a complete physical schema. Onboarding remains reserved for a separate frontend/product discussion.

The **184 Level 2 groups** are covered at their grouped wording in the Level 3 working baseline; that is not exhaustive atomic coverage or proof the communications and all data/contract detail are finished. We will not reopen the 184 groups merely to do Level 4. Resolve a real requirement or architecture conflict through the appropriate controlled amendment/ADR, not silently.

## Decision package — recommendations for explicit Founder discussion

None of the following options has been selected. Some are business policy choices; others require expert analysis and should not be put to the Founder as if a decision is already made. Alternative wording may be needed after source, operational and legal review. UI and onboarding details are deferred.

### A. When does the paid programme year start?

**Already approved:** each programme's one-year validity starts when the learner starts that paid programme; buying, accepting a sponsored invitation and free preview do not start it. Sponsored acceptance and applicable eligibility remain independent prerequisites.

- **Option A — learner-initiated start:** the learner consciously initiates the paid programme after eligibility is confirmed; the system records the actual authorised start.
- **Option B — first paid activity:** the first authorised access to a paid activity records the start, after the learner has been appropriately informed.
- **Recommendation for discussion:** A makes the clock easier to explain and attribute. Define what counts as initiation and handle accidental action, accessibility, retries, notification and interruptions; the separate frontend discussion will decide presentation. No event, timezone or exception is chosen yet.

### B. How should the seven-day invitation deadline be calculated?

**Already approved:** invitation expires seven days after issue; cancellation/expiry before acceptance releases its reservation, and resend is a new invitation with fresh checks.

- **Option A — elapsed time:** seven elapsed 24-hour periods from the actual recorded issue instant.
- **Option B — calendar-day boundary:** seven calendar days using a disclosed business timezone and defined cutoff.
- **Recommendation for discussion:** evaluate A for a consistent, readily attributable interval, subject to checking the exact approved wording, fairness and legal/operational implications. Define the authoritative issue event, edge inclusivity and acceptance/expiry race. Neither option is selected by D-538.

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

Continue bounded detailed design in bulk, using the [[academy-level4-relationship-constraints-bulk-v0.1|relationship constraint register]] and [[academy-level4-operation-input-output-bulk-v0.1|operation input/output proposals]] as a working package. Prepare explicit A/B decisions above with the implications and expert dependencies when the Founder chooses to discuss them, while completing remaining concrete field/state, communication and cross-boundary work in parallel. No blanket approval of options is implied by approval of this status document. Level 4 is not yet certified complete; no development, tests or release are authorised by these review aids.
