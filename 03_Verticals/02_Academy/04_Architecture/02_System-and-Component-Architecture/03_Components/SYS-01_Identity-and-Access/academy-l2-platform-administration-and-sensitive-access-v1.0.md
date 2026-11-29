---
title: "Academy Level 2 — Platform administration and sensitive access"
type: vertical-kb
status: locked
version: v1.0
supersedes: "[[academy-l2-platform-administration-and-sensitive-access-v0.1]]"
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, pmopod]
related: ["[[academy-authorization-architecture-v1.2]]", "[[academy-l2-scoped-authorisation-boundaries-v1.0]]", "[[academy-sys-01-identity-access-architecture-v1.0]]", "[[academy-sys-09-trace-safety-architecture-v1.0]]"]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/02_System-and-Component-Architecture/03_Components/SYS-01_Identity-and-Access/academy-l2-platform-administration-and-sensitive-access-v1.0.md"
tags: [academy, architecture, level-2, authorisation, locked]
---

# Platform administration and sensitive access

> **Founder-approved at stated scope (D-474).** Source-derived logical architecture only; existing approved permissions and locked sources remain authoritative. No implementation, tested enforcement or new approval is implied.

## Source and purpose

[[academy-authorization-architecture-v1.2|Authorization]] §§4.1–4.2 and §8 contains the authoritative platform-role matrix. [[academy-l2-scoped-authorisation-boundaries-v1.0|Scoped authorisation]] establishes the common decision path but does not assign the detailed administration and support actions to their logical enforcement boundaries. This draft gives that missing Level 2 action architecture. It does **not** replace, paraphrase away or expand any role cell; evaluate the matrix's F, SA, OP and AU cells and their exact conditions separately for each action. A separate role held by the same person is independently checked.

## Per-action decision and action boundary

Every operation first establishes trusted actor, current role/grant, exact action, resource, purpose and scope; CMP-03 enforces the relevant matrix rule. CMP-20 provides minimised protected accountability, and a protected trace outage blocks affected work. Component names designate responsibilities, not privileges or service topology.

| Approved source action | Proposed principal logical responsibility | Additional guard or outcome |
|---|---|---|
| Appoint/revoke Super Admin; appoint/revoke Auditor | CMP-03 governs platform grant change; CMP-20 records authorised actor, reason and outcome. | Each is Founder-only under its separate source row; strong authentication applies to privileged actions, appointment of Auditor protects independence. |
| Appoint/revoke Operations Admin | CMP-03 controls platform delegation and grant change. | Founder or Super Admin only as the source specifies; Super Admin acts within approved delegation, with audit. No self-escalation. |
| Change platform authorisation policy | CMP-03 policy governance; separate authorised change/execution process. | Founder approval of high-risk change is not automatic execution; SA is conditional, OP/AU not granted by that row. Retain prior policy and justified change evidence. |
| View operational reporting | CMP-03 checks report action and field scope; producing system returns approved operational fields. | Operations access duty-limited, Auditor read-only and restricted to approved surfaces; a reporting permission is not access to private content. |
| View audit records | CMP-20 applies purpose-limited evidence access after CMP-03 decision. | Source distinguishes Founder, Super Admin, Operations and Auditor; audit the access itself. Evidence visibility is not a right to underlying private content. |
| Modify/delete audit history | CMP-20 prevents ordinary-role alteration or deletion. | All four source roles are denied by default for that action; traceable correction and lawful disposal remain governed separately, not silent deletion or indefinite retention. |
| Suspend a platform administrator | CMP-03 evaluates authorised suspension and target identity; CMP-20 records reason and review. | Founder or specifically authorised authority under matrix conditions; Super Admin cannot suspend Founder. Detailed delegation/safeguards remain open. |
| Activate emergency access | CMP-03 separately checks emergency authority, scope, time and purpose. | Founder-only by default with recorded reason and review; not a standing or self-granted privilege. Exact policy and operation remain open. |
| Access learner-private content; view private Tutor conversation | CMP-03 checks the specific content, current case, appropriate authorisation and legal/privacy conditions; CMP-18/20 support the case and evidence. | Both rows require case-specific conditions; sensitive support defaults to learner approval with controlled exceptions. No blanket access for support, administrative title, sponsor or Auditor. Grounds and lawful basis remain open. |
| Search user/organisation and view account status | CMP-03 authorises the operation; CMP-01/CMP-04 expose only required account or organisation status. | Minimise results to operational/audit purpose; source role distinctions govern. A search is not access to lessons, chats or assessment evidence. |
| Assist with account access | CMP-01 follows verified account-support and eligible recovery pathways; CMP-03 independently checks staff action. | Never disclose credentials or invent support override if no eligible verified address exists. |
| Correct learner progress | CMP-10 supplies correction context and CMP-03 checks the appropriately authorised actor; CMP-20 preserves evidence, reason and audit. | Source row, not generic admin status, governs. Correction does not itself change formal assessment or entitlement rules. |
| Grant temporary support exception | CMP-03 applies the separately authorised exception; CMP-18 manages the support purpose. | Scope, time, reason and audit required; source permits only its conditional roles. Exact exception grounds and notice remain open. |
| View support-access history | CMP-20 provides approved audit evidence after access decision. | Source distinguishes roles; audit-event visibility does not imply access to the conversation or other content. |
| Manage platform programme entitlements | CMP-03 checks platform authority and delegation; CMP-06 manages the relevant entitlement under SYS-04. | Apply the specific §4.6 action and context as well as §4.2; entitlement is not a role and untrusted payment assertion is not confirmation. |

## Candidate verification and open matters

Unexecuted decision cases: distinguish grant approval from execution; SA cannot suspend Founder; OP cannot view audit history under the source row; administrator cannot access a private chat merely by title; permitted support exception expires; progress correction requires evidence and reason; auditor can see authorised evidence but not content merely through its audit role. Check each test against the current source matrix and separate grants. Source rows, delegation details, emergency policy, retention and lawful access process remain authoritative/open as stated; no implementation or expert review is claimed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Level 2 action boundaries from the approved authorisation matrix; proposed checks remain unexecuted. |
| v1.0 | 2026-11-23 | Founder approved this architecture at stated scope (D-474); open decisions and unexecuted checks remain. |
