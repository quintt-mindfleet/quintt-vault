---
title: "Academy — Platform authorisation source-role cell check"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-l2-platform-administration-and-sensitive-access-v1.0]]", "[[academy-level2-authorisation-role-cell-reconciliation-v0.1]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/06_Reviews-and-Supporting-Evidence/Level-2-Semantic-Review/academy-level2-authorisation-platform-role-cell-check-v0.1.md"
tags: [academy, architecture, level-2, authorization, review, draft]
---

# Platform authorisation — source-cell comparison

This checks **17 action rows / 68 source role cells** in [[academy-authorization-architecture-v1.2|Authorization]] §§4.1–4.2 against [[academy-l2-platform-administration-and-sensitive-access-v1.0|Platform administration Level 2]] and, where indicated, [[academy-l2-progress-disclosure-and-correction-v1.0|progress correction]]. Each cell below is transcribed directly from the locked source, with its boundary, and is **not a new grant**. Symbols retain the source's meaning: ✓ allowed within scope; C conditional; A approval not execution; — no grant by that role by default. Separately held roles are assessed independently.

**Restated** means the reviewed Level 2 action wording explicitly captures the role distinctions as a group, including exclusion through “only” wording; the source still controls exact interpretation and conditions. **Source-dependent** means Level 2 explicitly instructs CMP-03 to apply the exact source cells and maps the action, but does not independently restate every role distinction in its action row. This is not automatically a conflict or missing document: compare all consuming design and implementation later. It is also **not independent proof of semantic equivalence** or a test of enforcement. For rows with conditions, only source §4 and later approved decisions settle permission.

| No. / source action | F | SA | OP | AU | Source condition | Comparison of Level 2 action row |
|---|---|---|---|---|---|---|
| 01 / §4.1: Appoint or revoke Super Admin | ✓ | — | — | — | Strong authentication, reason and audit. | **Restated:** Founder-only and strong authentication/reason/audit; SA, OP and AU excluded by Founder-only wording. |
| 02 / §4.1: Appoint or revoke Operations Admin | ✓ | ✓ | — | — | Super Admin operates within approved delegation; audited. | **Restated:** Founder or SA only; SA subject to delegation; audit. OP and AU excluded by only wording. |
| 03 / §4.1: Appoint or revoke Auditor | ✓ | — | — | — | Founder appointment supports independence. | **Restated:** Founder-only auditor appointment; SA, OP and AU excluded by Founder-only wording. |
| 04 / §4.1: Change platform authorization policy | A | C | — | — | High-risk changes require Founder approval; execution must be separately authorised. | **Restated:** Founder approval distinct from execution, SA conditional, OP/AU not granted. |
| 05 / §4.1: View platform operational reporting | C | ✓ | C | ✓ | Operations is duty-limited; Auditor is read-only and limited to approved surfaces. | **Source-dependent:** Operations duty-limited and auditor read-only are explicit; exact F, SA and all role cells are directed to the source, not fully restated. |
| 06 / §4.1: View audit records | C | C | — | ✓ | Access limited to purpose; audit access itself is recorded. | **Source-dependent:** Access and audit of access are stated, but the table only says the source distinguishes roles; OP denial must be read from source. |
| 07 / §4.1: Modify or delete audit history | — | — | — | — | No ordinary role may alter audit history. Retention and lawful handling remain to be defined. | **Restated:** All four ordinary roles denied modification/deletion; lawful disposal and correction are separate. |
| 08 / §4.1: Suspend a platform administrator | ✓ | C | — | — | Founder or specifically authorised authority decides with recorded reason and review; Super Admin cannot suspend Founder. Delegation and safeguards remain to be defined. | **Source-dependent:** Founder/authorised authority, review and no SA suspension of Founder are explicit; exact SA conditional and OP/AU denials remain source-dependent. |
| 09 / §4.1: Activate emergency access | C | — | — | — | Founder only by default; time-limited, reason recorded and reviewed. | **Restated:** Founder-only by default and limited scope/time, reason and review; remaining roles excluded by only wording. |
| 10 / §4.1: Access learner-private content | C | C | C | — | No blanket access; controlled, case-specific process in §8. | **Source-dependent:** Case-specific access and no blanket access are stated; exact F/SA/OP conditional and AU denial rely on source. |
| 11 / §4.2: Search user or organisation and view account status | C | ✓ | C | C | Minimum information needed for operational or audit purpose. | **Source-dependent:** Minimum operational/audit information is stated; exact F/SA/OP/AU cells are not individually restated. |
| 12 / §4.2: Assist with account access | C | ✓ | C | — | Verified support process; no credential disclosure. | **Source-dependent:** Verified recovery and no credential disclosure are stated; exact F/SA/OP conditionality and AU denial remain source-dependent. |
| 13 / §4.2: View private tutor conversation | C | C | C | — | Case-specific need and controlled approval/basis; not a standing permission. | **Source-dependent:** Case-specific access, controlled approval and no blanket grant are stated; exact role cells rely on source. |
| 14 / §4.2: Correct learner progress | — | C | C | — | Evidence, reason and audit required; not a routine privilege. | **Source-dependent:** Evidence, reason and audit stated; source role cells govern F denial, SA/OP conditions and AU denial. See also progress architecture. |
| 15 / §4.2: Grant temporary support exception | C | C | — | — | Scoped, time-bound, justified and audited. | **Source-dependent:** Scope, time, reason and audit stated; specific conditional roles and excluded roles are referred to source. |
| 16 / §4.2: View support-access history | C | C | — | ✓ | Approved evidence only; event visibility does not imply content access. | **Source-dependent:** Approved evidence and no underlying-content implication stated; exact F/SA/OP/AU distinctions referred to source. |
| 17 / §4.2: Manage platform programme entitlements | C | ✓ | C | — | Operations only within delegated limits; see §4.6. | **Source-dependent:** Delegation, specific §4.6 action and payment confirmation are stated; exact §4.2 role cells referenced rather than reproduced. |

## Findings and limits

- Six source actions are classified **restated** and eleven **source-dependent**. The latter remain open for role-by-role downstream semantic verification; an approved source reference must not be misrepresented as independently reproduced role logic.
- No direct conflict was identified in the 17 reviewed Level 2 action rows. This does not establish that other downstream documents, policy expressions, designs or code implement the same decisions. Where a role is not explicitly repeated, use the original source cell and its full condition; do not infer a new grant or interpret absence in Level 2 as an automatic source prohibition beyond the source matrix.
- Correction of progress is a particularly important negative case: source §4.2 denies the Founder role by default, with SA and OP conditional, AU denied. [[academy-l2-progress-disclosure-and-correction-v1.0|Progress correction]] explicitly says Founder role alone is not a grant. Audit access is separate from access to underlying private content.
- §4.3–§4.6 (42 actions / 204 role cells) remain outside this review; subsequent comparisons are linked from the [[academy-level2-nine-foundation-coverage-baseline-v0.1|coverage baseline]]. The complete 272-cell count is a transcription count, not proof of downstream semantic equivalence. Candidate checks in the approved sources remain **unexecuted**.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared 17 platform action boundaries and their source cells against approved Level 2 wording, recording explicit versus source-dependent role handling. |
