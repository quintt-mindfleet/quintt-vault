---
title: "Academy Frontend — My Learning Screen Inventory"
version: "0.1"
status: draft
classification: Hybrid IP
agent_scope: internal-exclude
---

# S05 — My programmes and learning: proposed screen inventory

The Founder agreed to revisit S05 before Orbi-led support and to use **My learning dashboard** as the main destination within Lumi's workspace, branching to programmes, progress and career pathways. The earlier [[academy-lumi-explore-programmes-further-study.png|Explore programmes]] study is primarily S04 discovery; the selected [[academy-lumi-ag-learning-path-study.png|AG learning-path desktop visual]] is an existing S05 programme-path reference. They are not sufficient alone to cover the broader workspace. This is a **discussion inventory**, not a fixed page count, comprehensive requirements trace, product commitment, implementation or release. A family can be a screen, panel or state; the listed order is a suggested design sequence, not a mandatory learner journey.

## Proposed view families

| ID | View | Learner purpose and design boundary |
|---|---|---|
| M01 | **My learning dashboard** | A clear entry point: actual next eligible action, authorised programme context, understandable factual progress and a Lumi insight grounded in available data. Link to relevant areas without requiring a conversation. Adapt for no programme, preview, paid and unavailable states; do not assume an enrolment. |
| M02 | **My programmes** | Distinguish actual programmes, applicable access and next action from S04 discovery; allow appropriate programme selection without inventing enrolments or merging personal and sponsored records. |
| M03 | **Programme learning path** | Show programme → module → lesson → ordered steps and the next eligible action; FDE may also have units. Reuse the existing AG path visual where appropriate. Programme-specific practice and assessment lead to S08–S11 rather than being reduced to a percentage. |
| M04 | **Progress and insights** | Explain factual progress with clearly defined numerator, denominator, programme version and scope when a metric is available; provide a textual equivalent for visualisations and evidence-grounded Lumi observations. Completion, practice, capability and formal assessment are distinct. |
| M05 | **Career and capability pathways** | Explore possible roles, capabilities and related learning as guidance, with assumptions, evidence and limits made clear. Not a job, salary, competence, accreditation or automatic progression guarantee; do not invent programmes or universal prerequisites. |
| M06 | **Programme access and important dates** | Show actual access and applicable known expiry or uncertainty, with suitable support; do not invent renewal terms or a universal expiry rule. Individual clock and entitlement checks are separate. |
| M07 | **Learning history and achievements** | Show authorised learning history and earned items with accurate scope and states; link to S11 for authorised outcomes and certificates. Never infer a certificate or assessed competence from viewing or completing content. |

S04 remains discovery; S06–S08 are the lesson, Lumi teaching and practice surfaces; S09–S11 govern formal assessment, outcomes and certificates; S12 is Orbi-led support in the existing inventory. The Founder called the next Orbi-led area S11 in conversation; retain the existing IDs and clarify rather than silently renumber. B2C and B2B may reuse the interface, but keep account, organisation, entitlements and records separate; organisation dashboards and sponsor permissions need their own design.

## Experience and factual safeguards

- **Useful, not noisy:** a premium SaaS-style information workspace with a compact persona presence, a clear next action and expressive but purposeful visualisations. The shared persona home remains the entry to personas. Direct accessible navigation should not depend on chat, animation, 3D or colour alone. Responsive layouts, contrast, keyboard/screen-reader access, text equivalents and reduced-motion treatment remain to be designed and tested.
- **Insights:** distinguish actual recorded facts, interpretations and suggestions; state sources and scope where useful. No inferred mastery, wellbeing, employer readiness or hidden assessment; avoid coercive streaks, invented benchmarks or unsupported comparisons. Missing, stale or unverified data must not look current or complete. Optional personalisation and memory need applicable privacy controls and may not override current access.
- **Personas as Quintuple workforce:** Lumi teaches and supports learning within its scope; Orbi supports; Pris supports governance/privacy; Nex is the Masterpod. A visible persona is not an access grant: check the user's and persona's permitted actions, purpose, context and data separately. The Founder's earlier all-user-type direction is contextual, not interchangeability or unrestricted authority. Current Lumi, Pris and Nex audience/interaction charters require controlled reconciliation before implementation; do not silently amend locked authorities. Lumi's free-preview navigation and introductions are distinct from teaching, which is entitlement-gated. [[academy-frontend-major-pages-and-persona-navigation-v0.1|Persona and destination inventory]] explains existing conflicts.
- **Programme conditions:** verified users may preview the first two AG and FDE lessons without teaching Tutor; FDE beyond preview needs verified full AG completion. A pending certificate alone is not a substitute for or an additional requirement beyond verified AG completion. Programme, practice and assessment conditions remain independently governed. Only same-account, same-programme-version free progress carries forward as specified; do not transfer between B2C/B2B accounts.
- **Status and expiry:** show actual known access, not assumed payment or optimistic success. Free preview does not start a paid clock. Applicable AG/FDE clocks differ by acquisition and start context; see [[academy-programme-and-invitation-clock-controlled-amendment-v1.0|D-541 clock amendment]] and later controlled authority. Do not fabricate expiry date, renewal terms, notice or extension.
- **Human decisions and privacy:** an AI insight is not an assessment decision; an authorised human assesses evidence under the relevant programme standard. Keep sponsor reporting scoped and avoid exposing raw answers, private Tutor chats or private faculty notes by default. Earned B2B certificate retention after sponsorship ends needs its own approved delivery and identity design.

## Sources and open questions

- [[academy-experience-learner-home-v1.1|Learner home, progress and expiry]]; [[academy-experience-lesson-delivery-v1.0|lesson delivery]]; [[academy-experience-tutor-memory-v1.0|Tutor and memory]]: access, continuity, progress and personalisation boundaries.
- [[academy-frontend-major-pages-and-persona-navigation-v0.1|Major-page and persona inventory]]; [[academy-lumi-persona-charter-v1.0|Lumi]], [[academy-orbi-persona-charter-v1.0|Orbi]], [[academy-pris-persona-charter-v1.0|Pris]] and [[academy-nex-persona-charter-v1.0|Nex]]: distinct purposes and unresolved audience reconciliation.
- [[academy-frontend-practice-and-fde-scenario-screen-inventory-v0.1|S08 practice]], [[academy-frontend-assessment-evidence-screen-inventory-v0.1|S09 evidence]], [[academy-frontend-professional-review-screen-inventory-v0.1|S10 review]] and [[academy-frontend-results-feedback-certificate-screen-inventory-v0.1|S11 outcomes]]: separate activity and assessment destinations.

Open for screen-by-screen discussion: exact grouping and entry, metric definitions and data availability, career taxonomy and evidence, insight consent and explanation, all access/empty/error states, B2B adaptation, responsive/accessibility details, availability and implementation. No new data access, AI capability, recommendation logic, release scope or operational policy is granted by this inventory.

**Design progress:** the selected [[academy-s05-my-learning-dashboard-visual-study.png|M01 My learning dashboard]], [[academy-s05-my-programmes-visual-study.png|M02 My programmes]], [[academy-s05-programme-learning-path-visual-study.png|M03 programme learning path]] and [[academy-s05-progress-insights-visual-study.png|M04 progress and insights]] desktop visuals are approved at static scope under selection-as-approval. M01 illustrates two of eight modules and a Lumi observation, not an actual record or service; it omits the programme name and has faint/small text requiring correction. M02 shows fictional AG progress and FDE preview; its pale preview action may resemble a disabled control and its small text needs accessibility review. M03 has extensively garbled copy and omits the third AG Module 01 lesson; it needs accurate source-based content before use. M04's module diagram has inconsistent extra numbers and an ambiguous duplicated legend; the formula and ring require correction/checking. See [[academy-experience-design-start-v0.1|the work area]] for limitations. M05–M07 and additional states remain for discussion; the existing [[academy-lumi-ag-learning-path-study.png|AG free-preview learning-path visual]] remains separately approved.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Revisited S05, distinguished discovery from learning path, and mapped seven possible workspace views, persona roles, progress and career safeguards. | Founder agreed to dashboard-led S05 discussion; inventory is a discussion draft, not a fixed page count or approval of functionality. |
| M01 visual | Linked the selected dashboard; recorded example data, missing programme context and accessibility limitations. | Selected static visual approved under selection-as-approval; real metrics, insight, functionality and release remain separate. |
| M02 visual | Linked the selected programme-card layout; recorded fictional status, preview-action ambiguity and AG/FDE access boundaries. | Selected static visual approved under selection-as-approval; real programme access, functionality and release remain separate. |
| M03 visual | Linked the selected in-progress programme-path layout; recorded extensive garbled copy, omitted AG lesson and source and state boundaries. | Selected static visual approved under selection-as-approval; actual curriculum presentation, progress, functionality and release remain separate. |
| M04 visual | Linked the selected progress/insight layout; recorded illustrative calculation, inconsistent diagram, ambiguous legend and source/assessment boundaries. | Selected static visual approved under selection-as-approval; actual metrics, data, functionality and release remain separate. |
