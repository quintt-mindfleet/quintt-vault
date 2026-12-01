---
title: "Academy — Learner home, progress and expiry"
type: vertical-kb
status: locked
version: v1.1
supersedes: "https://github.com/quintt-mindfleet/quintt-vault/blob/60b60c9f323a93808ff62d018aeaf03b4fc5a596/03_Verticals/02_Academy/02_Product-and-Experience/Interaction-Specifications/academy-experience-learner-home-v1.0.md"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related: ["[[academy-experience-interaction-batch-v1.0]]", "[[academy-user-experience-and-journeys-v0.5|academy-user-experience-and-journeys-v0.4 (current file; historical reference v0.4)]]", "[[academy-component-spec-enrolment-eligibility-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/02_Product-and-Experience/Interaction-Specifications/academy-experience-learner-home-v1.1.md"
tags: [academy, product-experience, interaction-specification, locked]
---

# Learner home, progress and expiry

> **D-541 controlled clock update.** Direct learner AG validity begins at AG purchase, including the AG component of a direct AG + FDE bundle. For sponsored prepaid learners, AG begins when that learner accepts the invitation, not at the organisation’s earlier bulk purchase. FDE in an AG + FDE learner bundle, direct or sponsored, begins when the learner starts FDE. Each remains one year; free preview does not start a clock. Apply payment verification, acceptance, access authority and FDE prerequisites independently. The seven-day invitation period begins when Academy issues/queues the invitation, not at confirmed delivery. Earlier clock statements in predecessor documents are historical. Details and separate gates: [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541 clock amendment]].


> **Founder-approved interaction requirements at stated scope (D-468).** Source documents prevail. These are not approved UI, visual designs, exact fields, technical stack, implemented screens, tests or permission to build. Outstanding decisions are not silently selected.

**Users:** direct or sponsored learner in the active authorised account. **Sources:** [[academy-user-experience-and-journeys-v0.5|academy-user-experience-and-journeys-v0.4 (current file; historical reference v0.4)]] §3–4; [[academy-component-spec-enrolment-eligibility-v1.0]].

| State | What is shown / action | Boundary / exception |
|---|---|---|
| No programme | Appropriate permitted discovery, support and next action; no fabricated enrolment. | Access requires actual verified account and entitlement. |
| Free preview | Identify the available first two AG and two FDE lessons and continue from permitted progress. | Written and prepared audio only; no teaching Tutor. Free FDE preview does not require AG completion. |
| Paid and started | Show authorised programme version, next eligible lesson and factual progress/status. | Free progress carries forward only within same account and programme version; no cross-account transfer or changed curriculum order. |
| FDE beyond preview blocked | Explain that full verified AG completion, including formal requirements, is needed; offer appropriate verification/support route. | Do not require the certificate to be issued after completion is verified; no external substitute. |
| Near expiry / expired | Present actual paid access status and any available renewal route without asserting unapproved renewal terms. | D-541: Direct learner AG validity begins at AG purchase, including the AG component of a direct AG + FDE bundle. For sponsored prepaid learners, AG begins when that learner accepts the invitation, not at the organisation’s earlier bulk purchase. FDE in an AG + FDE learner bundle, direct or sponsored, begins when the learner starts FDE. Each remains one year; free preview does not start a clock. Apply payment verification, acceptance, access authority and FDE prerequisites independently. Earned certificates remain independently accessible under applicable rules. |
| Unknown or interrupted | Explain that state cannot be confirmed and offer a safe retry/support. | No optimistic success or automatic extension; timing/timezone edge and notice schedule remain open. |

**Candidate checks:** free progress moves only within same account/version; two bundle clocks start separately; certificate pending but verified AG complete; stale entitlement blocks affected action. Unexecuted. **Open:** precise expiry boundary, dashboard layout, reminder timing and renewal terms.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted bounded interaction states and unexecuted acceptance examples. |
| v1.0 | 2026-11-23 | Founder approved this selected interaction authoring at stated scope (D-468); open choices and checks remain. |
| v1.1 | 2026-11-23 | D-541 controlled programme/invitation clock clarification at stated scope; predecessor preserved. Access, review, test and release gates remain separate. |
| Consolidation | Founder direction | Kept this current file; removed redundant revision files and repaired Academy links. Approved wording and scope are unchanged. Historical exact text: [v1.0 historical snapshot](https://github.com/quintt-mindfleet/quintt-vault/blob/60b60c9f323a93808ff62d018aeaf03b4fc5a596/03_Verticals/02_Academy/02_Product-and-Experience/Interaction-Specifications/academy-experience-learner-home-v1.0.md). Prior source references retain their cited version in link labels; this file may include later amendments. |
