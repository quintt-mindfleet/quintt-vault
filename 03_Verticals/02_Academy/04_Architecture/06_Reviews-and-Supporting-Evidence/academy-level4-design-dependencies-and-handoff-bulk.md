---
title: "Academy — Level 4 design dependencies and future delivery handoff"
version: "1.2"
status: locked
supersedes: "[[academy-level4-design-dependencies-and-handoff-bulk]]"
---

# Level 4 bulk batch: design dependencies and future delivery handoff

> **D-547 clock reconciliation:** invitations expire 168 elapsed hours from Academy issue/queue, not confirmed delivery. Evidence, exact boundary inclusivity and recovery remain open. [[academy-invitation-seven-elapsed-days-controlled-amendment-v1.0|D-547]] and [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] prevail over older conflicting wording. No implementation or test is authorised.

> **D-546 controlled clarification:** The eligible learner deliberately initiates FDE to start its one-year bundle period. First paid-activity access alone was not selected; interaction and trustworthy event evidence remain open. [[academy-fde-bundle-deliberate-start-controlled-amendment-v1.0|D-546]] governs over conflicting older wording; no implementation or testing is authorised.

> **Founder-approved working design (D-544), at stated scope.** Candidate operations and structures remain proposals, scenarios unexecuted and unresolved options unselected. No implementation, test or release is authorised.

## Purpose and status

This approved working design consolidates the minimum decision and design work needed to carry the approved Level 1–3 sources and scoped Level 4 working designs into a future PMO/development discussion. It does not reopen the 184 grouped Level 3 baseline, claim exhaustive requirements or completion, approve options, create a project schedule, start implementation or waive expert review. [[academy-level4-cross-boundary-execution-and-recovery-bulk|Cross-boundary execution draft]] is the companion. Onboarding is explicitly deferred to its separate frontend/product-experience discussion.

## 1. Present design baseline and honest status

| Domain | Existing working source | Substantive boundary still to resolve |
|---|---|---|
| Identity / organisation | [[academy-data-design-identity-organisation|Identity data]], [[academy-contract-design-identity-policy|identity contracts]], source role/action index. | Precise authentication/provider mapping, recovery/delegation, object/service enforcement and privileged/background path controls. Accounts remain separate. |
| Payment / entitlement | [[academy-data-design-entitlement-payment|Entitlement data]], [[academy-contract-design-organisation-payment|organisation/payment contracts]], [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541]]. | Purchase/acceptance evidence, FDE start event and clock arithmetic, provider uncertainty, financial terms and detailed contract design. Activation is independent. |
| Learning / content | [[academy-data-design-content-learning|Learning/content data]], [[academy-content-learning-delivery-detailed-specification|delivery specification]]. | Actual approved content/assets, programme/version binding and transitions, publication/object access, rights, operational quality and availability. |
| Assessment / qualification | [[academy-level4-assessment-evidence-handoffs-bulk|Assessment handoffs]], [[fde-independent-human-decision-standards|FDE standard]]. | Assessment window and actual human capacity; evidence receipt, assignment/conflict and challenge mechanisms, storage/access and accessibility. |
| Personas / AI / safety | [[academy-data-design-persona-safety|Persona/safety data]], [[academy-contract-design-persona-safety|persona/safety contracts]]. | Independently enforce context, data and tool boundaries; design reliable denial review, incident recovery and operational oversight without presuming an implemented queue or kill switch. |
| Cross-domain / communications | [[academy-level4-communications-message-consolidation-bulk|message consolidation]] and [[academy-level4-cross-boundary-execution-and-recovery-bulk|execution and recovery draft]]. | The message catalogue and delivery contracts remain drafts. Need source-linked message/recipient/event/notice policy, provider/recovery review and accessibility before approval. |
| Data rights / evidence | [[academy-level4-data-rights-and-evidence-controls-bulk|Data rights and protected evidence]]. | Qualified lawful-basis, retention/disposal, disclosure, individual requests and access controls by category; no blanket deadline or perpetual retention. |

Existing 39 domain plus four shared candidate records, 29 original traced operations and 14 additional operation proposals are design leads, not guarantees of exhaustive data/API inventory or production table counts. The 184 covered groups are a working baseline, not exhaustive atomic coverage. Candidate checks are unexecuted.

## 2. Decisions and inputs, grouped by dependency

| Dependency | Established rule | Remaining question or input | Who / when to route; no decision assumed |
|---|---|---|---|
| Programme clock evidence | Direct AG: purchase; sponsored AG: learner acceptance; bundle FDE: learner starts FDE; invitation: Academy issue/queue. Each applicable programme period is one year; D-547 selects 168 elapsed hours for invitations. | Which trustworthy facts and timestamps establish purchase/acceptance/issue and the deliberate FDE start after eligibility is confirmed? | Prepare candidate event evidence and operational impact with payment/security input; the FDE interaction and screen remain for the deferred experience discussion. D-546 selects deliberate learner initiation, not a particular click. |
| Clock arithmetic and change | Approved anchors and durations above. | Timezone, annual anniversary/leap-year treatment, invitation boundary inclusivity, delivery failure, corrections, migration/retroactivity and exceptions. | Financial/legal/operations review and Founder decision where required before binding terms or test expectations. |
| Weighted removal credit | Formal removal per programme: ≤20% full, >20–50% half, >50% none; same-programme halves combine. Suspension is not removal. | Actual approved paid-content weights, numerical precision, value/expiry, refunds, tax and correction handling. | Programme owners develop source-based weights; financial/legal and Founder review as applicable. Do not calculate values without inputs. |
| Human assessment and challenge | Independent human decision; FDE project ZIP and recorded review together, actual relevant run/test, FC1–FC8; no mandatory live demo or automatic average. | Actual review capacity/window, reviewer/conflict procedure, accessibility, receipt and appeal/correction operations. | Route unknown assessment window for authorised human determination; assessment/operations and relevant expert review before service commitments. |
| Content/version and FDE prerequisites | Preserve enrolled version by default; FDE later study and AG FQP study require verified full AG completion; certificate may be pending. | Version and standard binding, authorised transitions and notices, production content readiness and asset QC. | Programme/content ownership and human approval; no silent migration or replacement of source standards. |
| Identity continuity | Separate personal and sponsored accounts; no automatic cross-account transfer. | Current actor verification, address release, inaccessible sponsored address and unavailable-owner recovery without bypassing controls. | Security/privacy/operations and authorised governance review. No general support override. |
| Privacy and data handling | Least necessary scoped disclosure; separately protect objects, services and tools; authorised traceable corrections and lawful disposal are distinct. | Category-specific purpose, lawful basis, storage/provider flow, retention, individual rights and disclosure. | Qualified privacy/legal/security review before data use; do not invent retention durations or provider approval. |
| Communication and delivery | Essential notices remain distinct from optional prompts; invitation issue/queue starts its clock, not delivery. | Approve actual message content, events, recipients, delivery failure/recovery, accessibility and provider terms. | Product/operations with privacy/legal/accessibility review; message consolidation is not template approval. |
| Safety and incident operations | Every actual persona denial routes via Nex/Masterpod to Founder; failed required trace blocks affected work; Founder approves restart. | Durable individual-event capture/recovery, human coverage, incident ownership, external-effect reconciliation and safe restart. | Governance/security/operations design and independent review; no assumption of a running queue or kill switch. |
| Independent technical control | Existing source roles and protected resource boundaries apply, including separate data and object checks. | Physical schema and migrations, precise constraints, privileged/bypass paths, auth context, idempotency/transactions, service and tool enforcement. | Later implementation design and independent security review. Candidate pseudostructures do not authorise code. |
| Onboarding / experience | User-specific onboarding will be discussed separately, with one part after signup and another during payment. | Fields, screens, requirements, optionality and sequencing remain unselected. | Separate product/experience discussion; no collection requirements introduced here. |

## 3. Future delivery handoff: minimal connected packages

These are preparation packages, not an approved delivery order, timeline or permission to build. A future PMO can combine or sequence them after dependencies and ownership are established.

| Package | Source inputs / design outputs needed | Independent completion evidence for a future review |
|---|---|---|
| A. Authority and account context | Source action/role cells; direct vs sponsored account and organisation scope; recovery decisions. | Reviewed actor/action/resource policies, current-context and privileged-path design, authorised exception handling. |
| B. Purchase, seats and clock | D-541, payment and invitation lifecycles, independently selected evidence/arithmetic. | Reviewed payment, reservation, acceptance, validity and delivery contracts including failure/reconciliation and financial/legal sign-off where applicable. |
| C. Programme and content | Approved programme/version and asset sources, eligibility/preview rules, evidence of rights and QC. | Reviewed version-binding and content/object access design plus approved source and asset readiness. |
| D. Assessment and qualification | AG and FDE standards, evidence/assignment/handoff design, actual operational capacity and challenge route. | Reviewed human authority, evidence receipt and protection, standard/version, independent completion/certificate flows and accessible operations. |
| E. Persona, safety and trace | Persona classifications, least-context handoffs, per-denial review and pause/restart policy. | Reviewed independent data/tool controls, trace/incident and recovery ownership, actual operating capability and specialist assurance. |
| F. Communications, rights and governance | Source events, message drafts, notice preferences, data categories and legal/retention decisions. | Approved communications requirements and recipient rules, qualified privacy/legal review, policy and operational process per category. |
| G. Verification and release | Approved precise decisions and designs, synthetic test scenarios and separately authorised environment. | Documented actual execution and independent review/remediation across security, functional, accessibility, financial/operational and release gates; unexecuted scenarios are not results. |

## 4. Future build-chat intake and change discipline

The later assistant should read current vault navigation, the controlled decisions and current successors, then instruct the Founder in plain language for relay to the implementing agent. The implementer reports through the Founder; the assistant validates against sources and evidence. Before an affected action, identify the relevant approved source, scoped actor/action/resource, prerequisite and open dependency. Do not fill unresolved choices with assumptions, implement an old clock rule, treat a draft message as approved, or conflate a documented scenario with a passing test. If implementation reveals a genuine gap or conflict, record it as a controlled amendment or ADR through the authorised process; do not restart an audit of all grouped requirements.

## 5. Completion boundary

Founder approval covers its use as a working handoff, not close every decision or approve the remaining implementation, expert review, live operation, test or release. Level 4 closure must be assessed against the actually required source-linked outputs and outstanding decisions, not a percentage inferred from file or scenario counts. The permanent Level 3 review-evidence destination also remains open.


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.1 | 2026-11-23 | Apply D-546 FDE start clarification at stated scope; predecessor and separate review gates preserved. |


## Controlled amendment record

| Version | Date | Change |
|---|---|---|
| v1.2 | 2026-11-23 | Apply D-547 elapsed invitation duration; preserve predecessor and independent review gates. |


## Filename consolidation record

This canonical file retains the latest locked revision and its approved in-file version metadata. Earlier working-tree revisions in this topic family were removed after comparison; their prior contents remain available in Git history. Filename consolidation does not change the recorded decision, approval scope, or authority.
