---
title: "Academy — Founder Non-Frontend Discussion Handoff"
version: "0.1"
status: draft
---

# Founder discussion handoff — Academy non-frontend design

**Working approval:** [[academy-founder-discussion-handoff-approval-v1.0|D-650]] records Founder approval to use this as the discussion starting point. Remaining authoring and decisions are not complete; P35 and development remain separately unapproved.

## Checkpoint and how to use this package

This is a **discussion handoff**, assembled after the Founder approved the previous [[academy-learning-persona-privacy-handoff-v0.1|learning/persona/privacy packet]] at working scope ([[academy-learning-persona-privacy-handoff-approval-v1.0|D-649]]). It gives the Founder one starting point for frontend, infrastructure and remaining non-frontend decisions. It is **not a claim that the build design or Tech PMO is complete**, a final approval request, a technology/provider selection, or authority to develop or release. Its D-650 working approval does not resolve the open items or approve the separate P35 draft.

The [[academy-tech-pmo-authoring-and-delivery-register-v0.1|canonical register]] has **34 provisional items: 34 in progress, zero finally approved**. The [[academy-non-frontend-consolidation-handoff-baseline-v0.1|item crosswalk]] partitions them into 24 core, four cross-cutting, five infrastructure and one frontend; each appears once. The 28 core/cross-cutting rows include Tech PMO dependencies on frontend and infrastructure. Five infrastructure rows contain preliminary inputs, not final designs. These counts do not establish completeness or an overall completion percentage, and the scope inventory is not an exhaustive atomic requirements audit. Product development and product tests have not started.

**Reading order:** (1) decisions and holds below; (2) discussion briefs; (3) open-dependency ledger; (4) [[academy-identity-commercial-decision-packet-v0.1|identity/commercial detail]] and [[academy-learning-persona-privacy-handoff-v0.1|learning/persona/privacy detail]]; (5) [[academy-communications-remaining-event-reconciliation-v0.1|24-event reconciliation]] and [[academy-communications-event-coverage-handoff-v0.1|49-event crosswalk]]; (6) linked controlled sources and detailed-design criteria. A source link is an evidence starting point, not a claim that all clauses are reviewed.

## Settled decisions to preserve — not questions to repeat

- **Accounts and authority:** B2C and each sponsored B2B relationship use separate accounts and distinct associated addresses; no automatic history transfer. Up to two associated addresses and one active/default; secondary addition requires A-first proof, B's own proof and applicable organisation approval. Each human, persona, service, tool and recipient has independent scope. A role, sender permission, domain or resource ID alone is not authority.
- **Programme clocks:** [[academy-programme-calendar-boundary-decision-v1.0|D-603]] uses `Asia/Kolkata` calendar anniversaries for programme years, same local date/time next year and 29 February → 28 February in a non-leap year; access is strictly before expiry. The distinct invitation clock is 168 elapsed hours from Academy issue/queue, not provider delivery. Direct AG starts at purchase; sponsored prepaid AG at invitation acceptance; bundle FDE and paid FQP at deliberate eligible learner initiation.
- **Credit:** [[academy-prestart-sponsored-credit-decision-v1.0|D-604]] grants full same-programme credit for the specified paid sponsored FDE bundle or paid sponsored FQP removed before its programme starts with no paid unit completed. FQP stays on the same programme and original faculty/assessor/combined pathway; no fictional start or cash refund. [[academy-prestart-credit-india-calendar-decision-v1.0|D-646]] makes expiry the India-local anniversary of removal, mapping 29 February to 28 February in a non-leap following year. Other cases and terms are not decided by analogy.
- **Redemption:** [[academy-credit-redemption-boundary-decision-v1.0|D-605]] requires actual committed redemption strictly before **every** contributing credit's expiry; a valid later half survives an earlier expired unused half. [[academy-credit-redemption-capability-hold-decision-v1.0|D-647]] holds affected time-limited redemption until prevention of an invalid committed effect can be demonstrated. It is not cancellation of existing rights or approval of a reservation. A pre-commit clock read, optimistic margin or after-the-fact detection is not sufficient proof.
- **Architecture:** [[academy-api-platform-repository-decision-v1.0|D-606]] keeps the API inside Platform at `apps/api` initially; Platform and Infra are separate repositories, vault separate. Initial single PostgreSQL, reviewed curriculum publication and S3 direction for suitable cloud files are architecture directions, not a chosen version, deployed topology or final service configuration.
- **Assessment and privacy:** AG and FDE require the project and recorded AI-conducted Professional Review to be considered **together** by an independently assigned authorised human; FDE needs at least one relevant actual run/test, neither automatic pass nor fail. Programme completion, FQP qualification, credential issue/delivery and operational assignment are separate. Sponsor access does not automatically include raw evidence or private chats. India is the learner-data storage and AI-processing target; the limited US/EU fictional-project exception does not automatically include learner records or review conversations.
- **Governance:** Every actual persona denial remains denied and routes individually via Nex to Founder, even when related retries are grouped. Missing context/technical indeterminate is distinct. Required permission or trace failure blocks affected protected work; a Founder review does not override other independent checks. Restart after a scoped pause requires Founder approval and fresh checks.

## Frontend discussion brief — can begin now

The Founder-led, screen-by-screen frontend/onboarding discussion is **separate**, not an approval of this handoff. Use [[academy-experience-requirements-batch-v0.1|experience requirements]] as input. For each screen capture actor and account/organisation context, purpose, backend owner/operation, permitted data, available/pending/unknown/denied states, accessible route and any open decision; do not invent final screens here.

Priority walkthroughs: separate B2C/B2B identity and address recovery; invitation acceptance and its unresolved commit-time boundary; verified preview versus eligible paid study; a saved/unsaved progress state; formal assessment disclosure, submission and independent result; credential retrieval after sponsorship; payment unknown versus entitlement pending; credit determination with **redemption held**; account-scoped memory and support; denial/pause and safe human route. Any visible status must be backed by its owning fact, not a notification, cached label or AI answer. Resolve current authority again when a protected action occurs. A usable discussion may begin with unknown fields/flows documented; complete UI decisions remain a development prerequisite.

## Infrastructure discussion brief — can begin now

Use the eight [[academy-infra-requirements-batch-v0.1|preliminary requirements packs]] and the [[academy-technical-options-batch-v0.1|technical option discussions]] as starting points, not selected cloud services or versions. Gather actual workload and data-flow requirements, environment separation, India processing/storage constraints, authenticated actor and privileged access, network/file boundaries, protected evidence and monitoring, availability, backup/restore and failover, provider terms, cost and release controls. Compare supported, mutually compatible versions and licences, including the reported Intel macOS/OrbStack local environment, before selection. Verify any claimed provider region, AI processing, training terms and fallback independently.

The expiry-at-commit hold needs an enforceable mechanism under the **actual** database durability, failover and clock topology, not just a timestamp column. Invitation acceptance's strict boundary needs its own analysis. Mandatory trace loss and ordinary metrics loss are different; restored data must be quarantined and reconciled with current access/deletion/holds before exposure. No infrastructure is deployed, no vendor has been qualified and no user's local machine is modified by this package.

## Open-dependency ledger — next evidence and responsible role category

These are the existing [[academy-non-frontend-consolidation-handoff-baseline-v0.1|G01–G25 groups]], not new requirements, rounds or appointed staff. An entry remains open unless its evidence is reviewed and an appropriate authority closes it. `H` is needed for a meaningful discussion handoff and may be represented by a transparent unknown; `D` must be resolved or explicitly scoped/held before dependent development. Applicable legal/security and assessment safeguards independently gate release.

| ID | Milestone | Responsible role category | Concrete next decision/evidence or hold |
|---|---|---|---|
| G01 | H | PMO / source owners | Review source-family-to-item scope and exclusions against actual controlled sources; 34 rows and 184 grouped coverage are not an exhaustive clause audit. |
| G02 | D | Auth / policy | Decide address equivalence, pending-claim lifetime, secondary timing and active/only-address withdrawal; prove recovery/uniqueness without enumeration. |
| G03 | D | Auth / Governance | Complete action/role/scope and direct DB/file/worker/tool enforcement and revocation consistency; no new grants inferred. |
| G04 | D | Organisations / operations | Specify review evidence, authority and India working calendar/capacity; 24 working hours is direction, not an automatic verification or guaranteed service level. |
| G05 | D | Organisations / Entitlements | Prove last-seat/acceptance/cancellation ownership and separately enforce invitation's strict acceptance boundary under delay/failover; no clock reset on delivery. |
| G06 | D | Entitlements / policy | Apply D-646 to D-604 scope; establish authoritative removal event, trusted time/precision, correction and applicable terms. Calendar convention is decided. |
| G07 | D | Entitlements / database / Founder | **Held under D-647:** demonstrate actual committed-effect prevention, trustworthy time/durability, atomic consumption and unknown recovery; otherwise retain hold. |
| G08 | D | Commercial / finance / legal | Decide actual offers, complimentary FQP timing, credit valuation/settlement and lawful terms or explicitly hold dependent offers; do not infer customer-rights outcomes. |
| G09 | D | Payments / finance / privacy | Verify provider contract, merchant identity, callbacks, idempotency, settlement and reconciliation; Razorpay direction is not completed provider due diligence. |
| G10 | H | Curriculum / source owners | Approve exact source/version publication and withdrawal, derivative lineage and enrolled-version continuity; source publication is not automatic AI admission. |
| G11 | H | Learning / Curriculum | Map programme/version progress, preview, qualifying activities, corrections and required evidence; progress is not formal result. |
| G12 | H | Assessment / programme owners | Operationalise independent AG/FDE human assessment and FDE safe actual-run evidence, disclose requirements and resolve assignment, correction and capacity. |
| G13 | H | Qualifications / Auth | Complete FQP-specific qualification, issuer and former-sponsored-learner credential retrieval; preserve completion/qualification/issue/role distinctions. |
| G14 | H | Persona / Governance / data owners | Review exact source/task/recipient admission and permissions; separately review P35. No model, index, provider or training permission selected. |
| G15 | D | Governance / Auth / Founder | Define durable individual denial review, unavailable-policy distinction, mandatory trace, pause and Founder-approved restart; no staffing assumed. |
| G16 | D | Persona / Support / privacy | Define account-scoped optional memory, learner control and independently authorised human support exception, retention and deletion. |
| G17 | H | Communications / owners / legal | See the [[academy-communications-remaining-event-reconciliation-v0.1|24-event reconciliation]]: all 49 IDs match earlier working delivery packs; exact recipients, lawful basis, copy/channel and real delivery still need review. |
| G18 | D | Data owners / qualified privacy and legal | Review data-flow/purpose, lawful basis/consent where applicable, India processing, subprocessor, retention, deletion/restore and relevant holds. |
| G19 | D | Database / domain owners | Select physical ownership, migrations/corrections and durability/failover safeguards after stack review; no claim of implemented RLS or G07 proof. |
| G20 | D | Platform / domain owners | Specify occurrence identity, recoverable intent, authority recheck, fencing and unknown external-effect reconciliation; no exactly-once promise. |
| G21 | H | API / module owners | Complete operation coverage, trusted context, compatibility and current owner/recipient checks; D-606 already decides initial repository location. |
| G22 | D | Engineering / Founder as applicable | Compare actual supported compatible versions, licences, security and local/platform/provider support; document choices and approvals rather than inventing pins. |
| G23 | D | Engineering / user for environment facts | Prepare isolated synthetic-only Intel Mac/OrbStack setup and collision/verification steps; no installation or existing-service changes implied. |
| G24 | H | QA / security / domain owners | Complete source-to-test coverage, fixtures and independent evidence plan; candidate positive/negative/race checks are not product test results. |
| G25 | D | Tech PMO / Founder | Reconcile canonical tasks/slices with reviewed scope, owners, frontend/infra decisions and release gates; present completed Tech PMO for explicit Founder decision before development. |

## Communications reconciliation — what actually changed this round

The D-551 review has 49 unique approved business-event IDs. The prior crosswalk found 25 matching IDs in each of H03 and N34 and 24 without those specific matches. This round checked all 24 against the earlier D-599 working event packs: **each has an exact matching earlier row**, including candidate source owner, recipient and current-state guard, documented in the [[academy-communications-remaining-event-reconciliation-v0.1|24-event table]]. The overall earlier packs collectively contain 49 exact IDs. This resolves the document-location question only; it does **not** establish approved wording, channel, lawful basis, exhaustive recipient review, provider, implementation, delivered messages or executed tests. H03/N34 still cover only their original 25 IDs. The D-647 hold and later clock amendments override older historical wording.

## Completion and approval gates

1. **Discussion handoff:** Under D-650 the Founder approved this package for starting/structuring frontend and infrastructure discussions with unresolved dependencies visible. That is not final item approval, provider selection, development or release.
2. **Detailed design and Tech PMO:** review each applicable item against its [[academy-completion-criteria-batch-v0.1|completion criteria]], controlled source and scoped decisions; resolve or explicitly hold dependent features, reconcile omissions, task sequencing, actual ownership, safety/privacy, version choices and frontend/infra outcomes. Current working approvals are not final item approvals.
3. **Development:** completed Tech PMO and explicit Founder approval in a separate chat are required. A planned scenario or proof obligation is not an executed test. D-647 is not lifted by a general readiness decision without the required compliant mechanism and applicable review.
4. **Release:** separately decide after actual applicable verification, operational evidence and mandatory legal/security/privacy and independent human-assessment safeguards. D-550 defers optional external assurance, not mandatory duties.

## Founder checkpoint and next focused work

- **Checkpoint resolved:** Founder approved the package as a working discussion handoff (D-650), with open ledger and holds intact. The 34 items are not marked complete, and development is not approved.
- **Separate pending review:** [[academy-retrieval-projection-contracts-batch-v0.1|P35 retrieval projection contracts]] have not received their own working-scope approval. Please review them separately; even approval would not admit individual sources, select a provider, close G14 or authorise development.
- **Next:** begin the Founder-led frontend or requirements-led infrastructure discussion when useful; in parallel prioritise actual blocking decision cases (identity withdrawal/canonicalisation, invitation timing, G07 prevention and offers/provider/legal). Complete the non-frontend source/requirement inventory and individual item evidence, rather than manufacturing a completion percentage. The original 3–5 focused-round estimate was a planning target, not a guarantee; this is the fourth including consolidation, and the open ledger shows why full detailed design is not yet complete.
