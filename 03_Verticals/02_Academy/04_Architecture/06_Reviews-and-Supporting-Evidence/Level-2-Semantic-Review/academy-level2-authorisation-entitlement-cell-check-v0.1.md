---
title: "Academy — Entitlements, payment and seats source-role cell check"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-l2-teaching-assessment-and-entitlement-authorisation-v1.0]]", "[[academy-l2-complimentary-access-and-administrative-override-v1.0]]", "[[academy-level2-authorisation-role-cell-reconciliation-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-authorisation-entitlement-cell-check-v0.1.md"
tags: [academy, architecture, level-2, authorization, review, draft]
---

# Entitlements, payment and seats — source-cell comparison

This compares **10 actions / 70 source role cells** from [[academy-authorization-architecture-v1.2|Authorization]] §4.6 against [[academy-l2-teaching-assessment-and-entitlement-authorisation-v1.0|the approved action boundary]], with [[academy-l2-complimentary-access-and-administrative-override-v1.0|related approved Level 2 detail]]. Source values and conditions below are exact transcriptions, not additional grants. ✓ means allowed within scope, C conditional, A approval rather than execution, Assigned only explicitly assigned work, Own own account or work, — no grant by that role by default. A separately held role must be independently checked.

**Restated** means the reviewed action wording captures all role distinctions for that row, including exclusion by explicit “only” wording. **Source-dependent** means the approved action architecture maps the action and requires the exact source cells, but at least one role distinction is not independently stated in the reviewed wording. Source-dependence is not in itself a conflict or missing document; it is not proof of semantic equivalence or enforcement. Full source conditions and later applicable decisions govern.

| No. / source action | F | SA | OP | OO | OA | OC | L | Source condition | Level 2 comparison |
|---|---|---|---|---|---|---|---|---|---|
| 50: Access preview | — | — | — | — | — | — | Own | Subject to published preview policy. | **Source-dependent:** Eligible learner preview and no administrative entitlement stated; exact seven source-role cells require source. |
| 51: Start B2C purchase | — | — | — | — | — | — | Own | Individual programme purchase, currently intended through Razorpay. | **Source-dependent:** Learner own purchase and no automatic activation stated; role-by-role exclusions require source. |
| 52: Activate paid access | — | C | C | — | — | — | — | Verified payment event or controlled reconciliation; never a client assertion alone. | **Source-dependent:** Trusted payment or controlled reconciliation and authorised source cells stated; exact conditional SA/OP and other-role denials require source. |
| 53: Allocate available learner seat and programme entitlements | — | C | C | ✓ | ✓ | C | — | Within organisation and delegated scope, with valid programme entitlements or credits; platform staff only by controlled authority. | **Source-dependent:** Current organisation, delegation, seat and entitlement checked; precise F/SA/OP/OO/OA/OC/L distinctions require source. |
| 54: Accept sponsored invitation | — | — | — | — | — | — | Own | Separate B2B account and email; no transfer of B2C history. | **Source-dependent:** Recipient and separate B2B account stated; exact other-role exclusions require source. |
| 55: Grant complimentary access | C | ✓ | C | — | — | — | — | Delegated policy limits, reason and validity. | **Source-dependent:** Source-role authority, delegation, reason and validity stated; exact F/SA/OP and organisation/learner cells require source. |
| 56: Grant administrative override | C | C | — | — | — | — | — | Scoped, justified, time-bound and audited. | **Source-dependent:** Source-role authority, scope, justification, time and audit stated; exact F/SA conditional and all other denials require source. |
| 57: Suspend or revoke programme access | C | ✓ | C | C | C | — | — | Platform authority and organisation seat withdrawal are distinct processes; suspension is not removal or a credit event. | **Source-dependent:** Platform action distinct from organisation withdrawal and suspension distinct from removal; exact seven role cells require source. |
| 58: Restore suspended access | C | C | C | C | C | — | — | Authorised organisation owner/admin or Quintuple through controlled support, within scope and with recorded action. | **Source-dependent:** Organisation owner/admin or controlled Quintuple support within scope and recorded action stated; exact conditional platform/organisation cells and denials require source. |
| 59: View own entitlement status | — | — | — | — | — | — | Own | Programme and access status. | **Source-dependent:** Learner own status and no cross-account access stated; other role exclusions need exact source row. |

## Findings and limitations

- 0 rows are classified **restated** and 10 **source-dependent**. This is an action-text comparison, not a test of individually enforced permissions. No direct contradiction was identified in the reviewed action wording; other downstream specifications and implementations are not exhaustively checked.
- Source roles are not interchangeable: apply actual assignment, scope, purpose and separately held grants, including the conditions in the locked source. Candidate checks remain **unexecuted**; no actual access, policy configuration or operations are authorised.
- Other authorisation matrices and cross-document semantics require separate verification; a source reference is not evidence that downstream design or code enforces every source cell.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared source action cells with approved Level 2 wording and identified which distinctions still depend on the original matrix. |
