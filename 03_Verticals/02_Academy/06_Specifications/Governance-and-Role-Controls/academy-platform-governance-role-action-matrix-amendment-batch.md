---
title: "Academy — platform governance role-action matrix amendment batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Governance-and-Role-Controls/academy-platform-governance-role-action-matrix-amendment-batch.md"
tags: [academy, level-3, authorisation, platform-governance, locked]
---

# Platform governance role-action matrix — proposed Level 3 batch

> **Founder-approved exact batch (D-496), not implemented.** Ten source actions are transcribed from already approved matrices as a proposed explicit Level 3 boundary, not ten new grants or ten missing files. A row included for completeness may already be explicit in existing specifications. The source rules and conditions remain authoritative; no appointment, access, execution, technical control or release is authorised.

## Scope and method

Compared each of the ten platform-governance actions in §4.1 of [[academy-authorization-architecture|approved Authorization architecture]] against the same row of the [[academy-l2-authorisation-exact-source-matrix-boundary|approved Level 2 source matrix]] and the relevant current Level 3 clauses in [[academy-identity-account-access-detailed-specification|Identity IA-03/15/17/23/24]] and [[academy-support-governance-trace-safety-detailed-specification|Safety SG-09 and L3B-07–09]]. This is a **ten-action, forty-cell transcription and bounded clause comparison**, not a claim that every cell has been independently implemented, tested or fully compared against every downstream file. The earlier [[academy-level2-authorisation-platform-role-cell-check|platform source-cell review]] records prior Level 2 comparisons.

F = Founder; SA = Platform Super Admin; OP = Platform Operations Admin; AU = Platform Auditor. **✓** means allowed within role scope, **C** conditional under the source, **A** approval not execution, and **—** no default grant for that role. A person holding a separate authorised role must have that role checked independently; a dash is not an automatic denial of every other role. The actual actor, purpose, resource, current role and relationship, scope, applicable privacy/consent, separation, restrictions and trace must still be checked. A request-specific approval does not independently execute an action. Qualified legal/security review, controlled exceptions and operational design remain open.

## Ten proposed source-faithful actions

| ID / source action | Source role cells | Source condition | Current Level 3 comparison |
|---|---|---|---|
| L3H-01 / Appoint or revoke Super Admin | F=✓; SA=—; OP=—; AU=— | Strong authentication, reason and audit. | IA-15/17: Current general scope, stronger authentication and reason are expressed; Founder-only appointment of Super Admin not explicitly restated in these rows. |
| L3H-02 / Appoint or revoke Operations Admin | F=✓; SA=✓; OP=—; AU=— | Super Admin operates within approved delegation; audited. | IA-15: Current default-deny and scoped authority are general; Founder and delegated Super Admin appointment cells are not explicit here. |
| L3H-03 / Appoint or revoke Auditor | F=✓; SA=—; OP=—; AU=— | Founder appointment supports independence. | IA-15: General controls do not themselves restate Founder-only appointment of the Auditor. |
| L3H-04 / Change platform authorization policy | F=A; SA=C; OP=—; AU=— | High-risk changes require Founder approval; execution must be separately authorised. | IA-24: High-risk Founder approval and independently authorised execution are explicit; exact matrix role cells and general policy-change distinctions need the source. |
| L3H-05 / View platform operational reporting | F=C; SA=✓; OP=C; AU=✓ | Operations is duty-limited; Auditor is read-only and limited to approved surfaces. | IA-03/15: Scoped roles and purpose are general; individual reporting role cells and duty/read-only limitations need explicit source application. |
| L3H-06 / View audit records | F=C; SA=C; OP=—; AU=✓ | Access limited to purpose; audit access itself is recorded. | SG-09, L3B-07: Independent access, purpose, recorded audit access, Operations denial under the row and scoped Auditor reading are explicit; Founder/Super Admin conditionality still needs source application. |
| L3H-07 / Modify or delete audit history | F=—; SA=—; OP=—; AU=— | No ordinary role may alter audit history. Retention and lawful handling remain to be defined. | L3B-08/09: No ordinary role edits/deletes history; traceable correction and separately authorised lawful disposal are already explicit. Included for the complete action set, not a newly discovered gap. |
| L3H-08 / Suspend a platform administrator | F=✓; SA=C; OP=—; AU=— | Founder or specifically authorised authority decides with recorded reason and review; Super Admin cannot suspend Founder. Delegation and safeguards remain to be defined. | IA-23: Founder or specifically authorised suspension, reason/review and no Super Admin suspension of Founder are explicit; exact row cells and delegation need source application. |
| L3H-09 / Activate emergency access | F=C; SA=—; OP=—; AU=— | Founder only by default; time-limited, reason recorded and reviewed. | IA-17: Founder emergency access is limited, documented and reviewed where feasible; exact source role exclusions and time-limit wording require source application. |
| L3H-10 / Access learner-private content | F=C; SA=C; OP=C; AU=— | No blanket access; controlled, case-specific process in §8. | IA-17, SG-09: Sensitive access is independently checked and no blanket access implied; exact role cells and the separate learner-private case-specific process require source application. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3H-T01 | Super Admin attempts to appoint another Super Admin using only that role. | No default grant under this row; apply separate actual roles and required Founder authority, strong authentication, reason and audit. |
| L3H-T02 | Super Admin attempts to appoint Operations Admin without required approved delegation. | Do not grant from the role alone; require applicable delegation and audit. |
| L3H-T03 | Operations Admin attempts to appoint an Auditor. | No default grant under this row; Founder appointment and independent checks apply. |
| L3H-T04 | Founder approves a high-risk policy change but no actor has separate execution authority. | Approval is not execution; block action until all independent checks and authority are satisfied. |
| L3H-T05 | Operations Admin requests reporting beyond their duties, or Auditor requests an unapproved surface. | Restrict to allowed purpose and approved surfaces; Auditor remains read-only. |
| L3H-T06 | Operations Admin requests audit records solely by this row. | No default grant under this row; assess separately held roles independently and record authorised audit access. |
| L3H-T07 | An ordinary role tries to edit/delete audit history; a factual error needs correction. | Deny ordinary alteration; use a traceable authorised correction and separately controlled lawful disposal. |
| L3H-T08 | Super Admin tries to suspend the Founder. | Deny; any permitted administrator suspension requires source conditions, reason and review. |
| L3H-T09 | Operations Admin invokes Founder emergency access by default. | Deny under this row; Founder use remains conditional, time-limited, reasoned and reviewed. |
| L3H-T10 | A platform role requests learner-private material without a case-specific approved basis. | Block blanket access and route through the separately governed sensitive-access process. |

## Integration and limits

D-496 integrates this table into [[academy-identity-account-access-detailed-specification|Identity v1.9]], coordinated with support/trace and the exact Level 2 matrix. Prior identity v1.8 and the original draft remain unchanged at their historical paths. Reconcile actual §8 case-specific conditions, role definitions, other decisions and any later conflicts before design. Rows in §4.2–4.6, the remaining source cells and separate operations are **not verified by this batch**. Group AUT-08 also includes the wider §3 context; review that context independently before claiming complete grouped coverage. No test, appointment, policy change or implementation follows from a source transcription.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared ten source actions and forty cells with the approved matrix and selected current Level 3 clauses; drafted explicit source-faithful requirements and candidate checks. |
| v1.0 | 2026-11-23 | Founder approved exact wording under D-496; integrated in the controlled Identity successor. Candidate checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
