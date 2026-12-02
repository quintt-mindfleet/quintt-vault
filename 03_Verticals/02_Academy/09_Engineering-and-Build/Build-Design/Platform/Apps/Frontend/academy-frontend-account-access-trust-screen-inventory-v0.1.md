---
title: "Academy Frontend — Account, Access and Trust Screen Inventory"
version: "0.1"
status: draft
classification: Hybrid IP
agent_scope: internal-exclude
---

# S13/S14 — Shared account, access and trust workspace: proposed screen inventory

The Founder directed a shared Nex and Pris workspace encompassing S13 account, preferences and optional memory together with S14 privacy, governance and notices, and clarified that it must also function as **the user's account**. Nex guides users about their permitted access; Pris helps explain privacy and governance. This is a joint experience, not an amalgamation of personas or a grant of authority. The existing [[academy-frontend-major-pages-and-persona-navigation-v0.1|major-page inventory]] retains S13 and S14 as separate source references; this discussion proposes a shared destination without silently renumbering or merging locked requirements.

The view families below are a **discussion draft**, not a fixed page count, exhaustive requirements trace, functioning service, approved persona access change, implementation or release. A family may be a screen, panel or state; the suggested order is for design discussion, not a mandatory user journey. The shared home should visibly present both Nex and Pris as guides while giving the user a usable account overview and direct accessible paths to their tasks.

## Proposed view families

| ID | View | User purpose and boundary |
|---|---|---|
| T01 | **Account & Trust home** | See an appropriately scoped account overview and direct access to account, access, preferences, memory, privacy and notices, with Nex and Pris visibly present as distinct guides. Do not invent account state or require conversation to reach tasks. |
| T02 | **Account and profile** | View permitted account information and appropriate correction routes; collect only purpose-explained approved fields. Avoid disclosing whether another account exists. |
| T03 | **My access and account context** | Understand the active account, any permitted organisation/role context and actual authorised access; explain known restrictions and appropriate next steps without granting privileges. |
| T04 | **Preferences** | Inspect and adjust applicable experience and communication preferences where permitted. Optional preferences are distinct from essential notices or required processing. |
| T05 | **Optional memory** | Inspect, request correction/removal and stop optional personalisation under applicable policy; distinguish optional memory from progress, assessment and required audit records. |
| T06 | **Privacy and information use** | Explain applicable use, sharing, choices and limits in understandable language with appropriately scoped information; do not imply blanket access to conversations or controls not yet approved. |
| T07 | **Notices and policies** | Present applicable policies and essential or optional notices in their correct state and context; exact channels, schedules and preferences remain open. |
| T08 | **Privacy or account request** | Offer appropriate routes to raise an account/privacy concern and show actual request status where authorised. Describe what will be shared and with whom; no invented service, response time or automatic outcome. |

These families can share components with S05 account/access contexts and S12 Orbi support; S09–S11 retain separate assessment and evidence boundaries. S16 onboarding follows login as directed but remains last in the design sequence. B2C and B2B interfaces may be reused, while a person's direct and sponsored accounts, emails, roles, records and permissions remain separately governed. Founder, platform admin and organisation admin experiences require role-specific design rather than inheriting learner or Founder privileges.

## Experience and governance boundaries

- **Distinct personas:** Nex helps explain account context and access; Pris helps explain privacy, information use and governance. They identify as AI and may guide or recommend within authorised scope; neither becomes the user, an independent policy enforcement engine, or final legal or human decision-maker. Orbi support or other handoffs require independently checked authority and only necessary permitted context. QUINT is distinct from Nex and Pris; independent controls enforce access. Routine permitted AI work does not require manual approval of every response.
- **Charter reconciliation:** the Founder's contextual all-user-type direction and the proposed joint learner workspace are broader than the audiences in the current [[academy-nex-persona-charter-v1.0|Nex charter]] and [[academy-pris-persona-charter-v1.0|Pris charter]]. A controlled reconciliation of locked charters and related requirements is needed before implementation; no silent amendment, new tool permission, blanket data access or inherited privilege follows.
- **Account and access truth:** show the active account, role or organisation only from authorised current records, and distinguish permitted, restricted and unknown states. Changing or viewing context does not grant a role. Do not reveal another account's existence or transfer personal and sponsored records; persona access and each action are checked independently.
- **Privacy and memory:** provide meaningful, understandable explanations and routes for applicable choices. Optional personalisation, memory and communications choices must not imply that necessary processing, assessment evidence or audit records are erased. Do not monitor or share full private chats by default. Sensitive access, handoffs and privacy requests need purpose, independent authority and approval where applicable; do not invent a consent mechanism, deletion deadline or automatic fulfilment.
- **Notices and continuity:** essential account and assessment notices are distinct from optional engagement messages; schedule and channel remain open. Unknown or unavailable status is not a confirmed setting, success or denial. Required permission/trace failure blocks affected interaction without an approved safe alternative. Design direct human help where appropriate without promising availability or turnaround.
- **Accessible, user-centred design:** a persona-led shared home should still be a real account workspace with direct navigation, readable labels, non-colour status cues, keyboard and screen-reader paths and reduced-motion equivalents. Individual screens may emphasise the relevant persona without excluding the other; figures are placeholders, not approved identity. Accessibility, responsive behaviour and validation remain open.

## Source basis and open questions

- [[academy-experience-identity-onboarding-v1.0|Identity, verification and onboarding]] and [[academy-experience-tutor-memory-v1.0|Tutor interaction and optional memory]]: account separation, context and memory boundaries.
- [[academy-experience-support-notices-continuity-v1.0|Support, notices and continuity]], [[academy-nex-persona-charter-v1.0|Nex charter]], [[academy-pris-persona-charter-v1.0|Pris charter]] and [[academy-authorization-architecture-v1.6|authorization architecture]]: distinct authority, notices and independent checks.
- [[academy-frontend-orbi-support-screen-inventory-v0.1|S12 support inventory]]: human assistance, factual request status and minimal handoff.

Open for discussion: how the two personas share the home and deeper screens, account fields and actions, identity/context change, permission explanation, precise privacy controls and request handling, notices and communication preferences, optional memory UX, B2B and staff adaptations, accessibility, operational security and release. No actual account data, new persona authority, privacy notice, legal position, implementation or production capability is established by this inventory.

**Design progress:** under selection-as-approval, the chosen [[academy-s13-s14-account-trust-home-visual-study.png|T01 shared Account & Trust home]], [[academy-s13-s14-account-profile-visual-study.png|T02 account and profile]], [[academy-s13-s14-my-access-visual-study.png|T03 My access]], [[academy-s13-s14-preferences-visual-study.png|T04 Preferences]], [[academy-s13-s14-optional-memory-visual-study.png|T05 Optional memory]], [[academy-s13-s14-privacy-information-use-visual-study.png|T06 Privacy and information use]] and [[academy-s13-s14-notices-policies-visual-study.png|T07 Notices and policies]] desktop visuals are approved at static scope. Both persona appearances, personal-account context, example fields, memory, destinations and controls are illustrative, not final identities, approved required fields, real records, verified entitlements, saved preferences, a privacy notice or a functioning service. T03 does not yet present factual access or organisation/role states; T04 does not present editable choices or save states. T05 contains garbled example labels, essential explanatory text and footer, plus duplicated personalisation navigation; correct these before use. T06 navigates privacy topics but does not yet provide actual use, sharing or choices; its lock and shield do not demonstrate security or compliance. T07 shows categories, not actual notices, policy text or delivery states. See [[academy-experience-design-start-v0.1|the work area]] for authority, privacy and implementation boundaries. T08 and further states remain for screen-by-screen discussion.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Mapped eight proposed shared account/access/trust view families and distinct Nex/Pris, privacy, memory and contextual-access boundaries. | Founder directed a joint Nex/Pris workspace that functions as the user's account; inventory is a discussion draft, not approval of fields, persona authority or implementation. |
| T01 visual | Linked the selected joint persona-led account home; documented placeholder identities, example account and independent authority checks. | Selected static visual approved under selection-as-approval; actual account, persona access, functionality and release remain separate. |
| T02 visual | Linked the selected account/profile layout; documented illustrative fields, correction route and personal/sponsored account boundaries. | Selected static visual approved under selection-as-approval; actual fields, correction process, functionality and release remain separate. |
| T03 visual | Linked the selected My access layout; documented example account, navigational overview and missing factual access/organisation states. | Selected static visual approved under selection-as-approval; actual entitlement, context and independent authority checks remain separate. |
| T04 visual | Linked the selected preferences layout; documented essential versus optional notices and missing editable choices/save states. | Selected static visual approved under selection-as-approval; actual choices, channels, functionality and release remain separate. |
| T05 visual | Linked the selected optional-memory layout; documented garbled explanatory copy, duplicated navigation and separation from progress, assessment and required audit records. | Selected static visual approved under selection-as-approval; actual memory, removal and stop flows, policy, permissions and release remain separate. |
| T06 visual | Linked the selected privacy and information-use layout; documented illustrative navigation and help, missing factual content and limits of security icons. | Selected static visual approved under selection-as-approval; actual privacy notice, applicable choices, permissions, functionality and release remain separate. |
| T07 visual | Linked the selected notices and policies layout; documented essential versus optional categories and missing actual notices and delivery states. | Selected static visual approved under selection-as-approval; actual policies, channels, states, functionality and release remain separate. |
