---
title: "Academy — Organisation administration source-role cell check"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-l2-organisation-authority-and-reporting-v1.0]]", "[[academy-level2-authorisation-role-cell-reconciliation-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-authorisation-organisation-role-cell-check-v0.1.md"
tags: [academy, architecture, level-2, authorization, review, draft]
---

# Organisation administration — source-cell comparison

This compares **14 action rows / 56 source role cells** from [[academy-authorization-architecture-v1.2|Authorization]] §4.3 with [[academy-l2-organisation-authority-and-reporting-v1.0|Organisation action architecture]]. Values and boundaries below come from the locked source and do not grant new authority. ✓ means within scoped role; C conditional; — not permitted by that role by default. A separately held role is evaluated separately, never inherited.

**Restated** indicates the Level 2 wording explicitly captures the full grouped role distinctions for the action, including exclusions expressed through “only”; **source-dependent** means an action is mapped and CMP-03 must apply the exact original source cells, but not every role cell is restated in the action row. This classification is a textual comparison, not proof of downstream policy or implementation. Source conditions and later applicable decisions remain authoritative.

| No. / source action | OO | OA | OC | L | Source condition | Level 2 comparison |
|---|---|---|---|---|---|---|
| 18: View organisation profile | ✓ | ✓ | C | — | Coordinator requires relevant delegation. | **Source-dependent:** Coordinator conditionality and organisation scope are stated; exact owner, admin and learner cells are not all independently restated. |
| 19: Update organisation profile | ✓ | ✓ | — | — | Sensitive legal and billing changes may require separate authority. | **Restated:** Authorised owner/admin, coordinator and learner denied by this row; sensitive changes require separate authority. |
| 20: Transfer organisation ownership | ✓ | — | — | — | Verification, recipient acceptance and audit. Owner can delegate access without transferring ownership; if truly unavailable, Quintuple verifies before a replacement decision. Recovery procedure remains open. | **Source-dependent:** Checks current owner, acceptance, verification and audit; exact default role cells remain governed by source and separate owner-unavailable exception. |
| 21: Appoint or remove Organisation Admin | ✓ | — | — | — | Owner only initially; no self-escalation. | **Restated:** Owner-only initially with no self-escalation; other organisation roles excluded. |
| 22: Appoint or remove Coordinator | ✓ | ✓ | — | — | Delegated capabilities must be bounded. | **Restated:** Owner or admin appoints coordinator; a coordinator cannot appoint another; authorised source role row governs. |
| 23: Invite sponsored learners | ✓ | ✓ | C | — | Verified organisation and applicable payment approval; coordinator requires specific delegation. Invitation reserves an available learner seat with selected entitlements. | **Source-dependent:** Verified organisation, payment, available seat and specific coordinator delegation are stated; read exact role cells from source. |
| 24: Create/manage cohorts and assign learners | ✓ | ✓ | C | — | Coordinator restricted to delegated scope. | **Source-dependent:** Current organisation and delegated coordinator cohort scope are stated; exact owner/admin/learner cells remain source-dependent. |
| 25: Remove a learner from a programme | ✓ | ✓ | — | — | Credit is determined under §5; access ends under programme terms. | **Source-dependent:** Owner/admin authority and coordinator exclusion are stated; learner exclusion and full role distinction remain source-governed. |
| 26: View approved organisation reports | ✓ | ✓ | C | — | Coordinator is limited to delegated reporting and scope. | **Source-dependent:** Approved fields and delegated coordinator scope are stated; exact role cells remain source-dependent. |
| 27: Export approved reports | ✓ | C | C | — | Authorised approved fields and scope only; record the export. Delegation, retention and contract rules apply. | **Source-dependent:** Conditional OA/OC, approved fields, scope, record and retention stated; owner and learner distinctions remain in source. |
| 28: Approve organisation secondary-email policy | ✓ | — | — | — | Verified owner; any later delegation is controlled. Individual additions need authorised organisation approval. | **Source-dependent:** Verified owner and controlled later delegation stated; exact other-role exclusions remain in source. |
| 29: Close organisation account | C | — | — | — | Subject to contract, retention and learner-access rules. | **Source-dependent:** Owner action conditional on contract, retention and learner-access rules; exact other-role exclusions remain in source. |
| 30: Appoint, approve or assign Quintuple faculty/assessors for AI Governance or FDE | — | — | — | — | Quintuple retains programme and assessment control. | **Restated:** All organisation roles denied faculty/assessor appointment through organisation authority; Quintuple retains control. |
| 31: Access any B2C account or other organisation's learners | — | — | — | — | Prohibited through organisation authority. | **Restated:** All organisation roles denied access to another organisation or B2C accounts through organisation authority. |

## Findings and limitations

- Five rows are classified **restated**; nine remain **source-dependent** for at least one role distinction. The approved action boundary explicitly requires current source cells and never grants additional organisation authority. No direct contradiction was identified in the reviewed 14 action rows.
- Transfer/replacement and closure are further developed in [[academy-l2-organisation-owner-transfer-and-closure-v1.0|ownership and closure]]. Precise recovery, delegation, contractual retention and closure operations remain open; neither a source reference nor this audit executes a transfer.
- This comparison does not itself cover learner reporting §4.4, teaching §4.5 or entitlements §4.6; subsequent comparisons are linked from the [[academy-level2-nine-foundation-coverage-baseline-v0.1|coverage baseline]]. Technical policy/code equivalence and security testing remain open. It is not a substitute for 56 separately verified downstream enforcement results.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared organisation administration source rows and role cells to approved Level 2 action wording, distinguishing explicit and source-dependent cells. |
