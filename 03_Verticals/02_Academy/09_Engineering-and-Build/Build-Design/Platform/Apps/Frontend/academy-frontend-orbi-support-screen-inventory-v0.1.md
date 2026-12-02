---
title: "Academy Frontend — Orbi Support and Request Status Screen Inventory"
version: "0.1"
status: draft
classification: Hybrid IP
agent_scope: internal-exclude
---

# S12 — Orbi support and request status: proposed screen inventory

The Founder directed S12 support design after the S05 representative learning-workspace visuals, and agreed to the recommended balanced Orbi workspace: a prominent conversation entry, quick help, request status and a direct route to human support. Orbi is Quintuple's support persona, distinct from Lumi's learning/teaching role; persona visibility is not a permission grant. This is a **discussion inventory**, not a fixed page count, comprehensive requirements trace, deployed service, policy amendment, implementation or release. A family can be a screen, panel or state; the sequence is a design suggestion, not a mandatory user journey.

## Proposed view families

| ID | View | Purpose and boundary |
|---|---|---|
| O01 | **Orbi support home** | A visibly present Orbi guides the user to text conversation, permitted help topics, factual relevant request status and a direct human-support request route. Balance the persona with readable content and provide direct accessible navigation. |
| O02 | **Conversation with Orbi** | Explain an issue, receive approved information and next steps, and see uncertainty or the need for human involvement. Identify Orbi as AI; do not imply it can execute unauthorised account, payment or assessment decisions. |
| O03 | **Help topic / guided resolution** | Read relevant approved information and possible next steps without requiring an extended conversation; no invented knowledge-base content or operational capability. |
| O04 | **Human support request and handoff** | Describe the issue; show the intended recipient and necessary context, explain sharing and seek approval where required. A request need not follow AI exhaustion. Do not transmit whole private conversations by default. |
| O05 | **My requests** | Show only authorised requests in the active account and permitted organisation context, with truthful, separately defined states; empty and unavailable states need design. |
| O06 | **Request detail and updates** | Explain actual known status, any next action and confirmed update; do not equate creation, queueing, human handling, resolution and delivery. Do not invent a response time. |
| O07 | **Support unavailable or interrupted** | Explain the affected function and known or uncertain request state; offer an appropriate available human route and safe next step without claiming success, loss or automatic recovery. |

These families are proposals, not seven mandatory pages. S09–S11 govern assessment evidence, challenge, feedback and outcomes; support can address process or accessibility without answering assessment questions or deciding an outcome. S14 covers privacy/governance, and other persona handoffs depend on independent authorisation. B2C and B2B can share components while account, organisation and role boundaries remain intact. Later organisation and platform support views need their own design.

## Experience and safeguards

- **Orbi and choice:** Orbi identifies as AI, explains its support role and uncertainty, and uses approved published information. People can request human support directly without first exhausting AI steps. An applicable free-user daily AI-support limit exists, but amount, reset and capacity are undecided; do not invent an allowance, extra charge, waiting time or guaranteed immediate human service. The interaction, recipient and independently checked permissions remain distinct.
- **Request and data integrity:** show a request as created only after the relevant record is confirmed. Present pending, queued, handled, resolved, failed and unknown only when actually established; delivery is not implied by acceptance. If a submission outcome is uncertain, do not claim success or failure or encourage a blind duplicate. Dates, response expectations, closure and channels need approved processes and accurate records.
- **Privacy and handoffs:** request only the minimum necessary information; explain recipient and sharing and seek learner approval where required. Sensitive support access defaults to learner approval under the approved limited exception process. A support request, role or persona does not grant unrestricted access; do not pass full private conversations by default. Sponsor visibility does not include raw learner answers, faculty notes or private Tutor chats by default. Protect third-party information and minimise transferred context.
- **Responsibilities:** Orbi may explain policy or route requests, but cannot independently grant an entitlement exception, change an account, execute a refund or make an assessment decision merely from a conversation. Teaching through Lumi requires applicable entitlement; Orbi is not a free-teaching workaround. Pris, Nex, human support and any other recipient act only in their authorised scope; no automatic handoff or inherited privileges.
- **Failure and accessibility:** distinguish unknown state from denial or failure. If required permissions or trace recording fail, stop the affected interaction and follow approved safe handling; do not bypass controls. If Orbi is unavailable, explain and retain an appropriate available human route. Use readable text, keyboard and screen-reader access, non-colour cues, reduced-motion support and direct navigation independent of a persona animation; design and testing remain separate.
- **Contextual access:** the earlier Founder direction is that personas may support all user types subject to policy and context, not that they are interchangeable or unrestricted. Existing Lumi, Pris and Nex charter audience/interaction differences need controlled reconciliation before implementation; do not silently amend locked authorities. See [[academy-frontend-major-pages-and-persona-navigation-v0.1|persona and major-page inventory]].

## Sources and open decisions

- [[academy-orbi-persona-charter-v1.0|Orbi charter]] and [[academy-experience-support-notices-continuity-v1.0|support, notices and continuity]]: scope, direct human route, minimum-sharing, limits and failure handling.
- [[academy-frontend-major-pages-and-persona-navigation-v0.1|major-page inventory]], [[academy-frontend-my-learning-screen-inventory-v0.1|S05 My learning]] and [[academy-frontend-results-feedback-certificate-screen-inventory-v0.1|S11 results and certificates]]: contextual persona navigation and learner handoffs.

Open for discussion: layout and actual topic taxonomy, request fields and state definitions, privacy/approval interaction, human-support capacity, channels and response expectations, free allowance, accessible and mobile variants, role-scoped B2B adaptations and operational safeguards. A selected static visual does not approve data access, an operational service, technical implementation or release.

**Design progress:** after the first chatbot-like options were not selected, the Founder clarified that Orbi should be visibly present as the guide, like the Lumi workspace. The selected [[academy-s12-orbi-support-home-visual-study.png|O01 support home]], [[academy-s12-orbi-support-conversation-visual-study.png|O02 conversation]], [[academy-s12-orbi-guided-help-visual-study.png|O03 guided help]], [[academy-s12-human-support-handoff-visual-study.png|O04 human support handoff]], [[academy-s12-my-support-requests-visual-study.png|O05 My requests]] and [[academy-s12-support-request-detail-visual-study.png|O06 request detail]] desktop visuals are approved at static scope under selection-as-approval. O01's figure is a placeholder and the request, topics and controls are illustrative; its green request icon may misleadingly suggest completion while the label says in review. O02's exchange and controls are illustrative; its reply avatar differs from the visible Orbi placeholder and the heading spacing needs review. O03's guidance and controls are illustrative; its title overlaps a busy background and its duplicated back route and input without a send control need review. Numbered guidance must not gate direct human support. O04 depicts an unsubmitted fictional form; recipient wording and readability need review, and actual sharing and any required approval remain separate. O05 shows fictional request states; its subtitle and footer are garbled and its status/detail labels need contrast review. O06 shows fictional detail; its footer is garbled, the next step is circular and the human-support button may suggest a duplicate request. See [[academy-experience-design-start-v0.1|the work area]] for limitations. O07 and additional states remain for separate discussion; no service, identity or permission is established by the visuals.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Proposed seven Orbi support view families and recorded balanced home, direct human route, status and privacy boundaries. | Founder agreed to the recommended direction; inventory is a discussion draft, not a fixed page count or approval of functionality. |
| O01 visual | Recorded the clarification that Orbi is visibly present as guide, linked the revised selected home and documented placeholder identity and example status/icon. | Selected static visual approved under selection-as-approval; actual support service, permissions, implementation and release remain separate. |
| O02 visual | Linked the selected Orbi conversation layout; recorded example exchange, mismatched placeholder avatar and minimal-sharing/direct-human boundaries. | Selected static visual approved under selection-as-approval; actual conversation, identity, functionality and release remain separate. |
| O03 visual | Linked the selected guided programme-access layout; recorded illustrative guidance, readability and interaction issues, and the direct-human route. | Selected static visual approved under selection-as-approval; approved guidance, actual access, functionality and release remain separate. |
| O04 visual | Linked the selected unsubmitted human-support form; recorded illustrative recipient, minimal sharing, required approval and confirmed-request boundaries. | Selected static visual approved under selection-as-approval; actual request, handoff, permissions, functionality and release remain separate. |
| O05 visual | Linked the selected request-list layout; recorded example-only states, garbled copy, faint labels and account-scoped status boundaries. | Selected static visual approved under selection-as-approval; actual request records, functionality and release remain separate. |
| O06 visual | Linked the selected request-detail layout; documented fictional status, garbled footer, circular next step and duplicate-request ambiguity. | Selected static visual approved under selection-as-approval; actual request details, functionality and release remain separate. |
