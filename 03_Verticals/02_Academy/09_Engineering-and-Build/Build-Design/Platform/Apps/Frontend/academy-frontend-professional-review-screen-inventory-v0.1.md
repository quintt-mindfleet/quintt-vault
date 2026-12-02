---
title: "Academy Frontend — Professional Review Screen Inventory"
version: "0.1"
status: draft
classification: Hybrid IP
agent_scope: internal-exclude
---

# S10 — Professional Review: proposed screen inventory

The Founder requested a discussion of S10 after selecting one representative visual for each of the eight proposed S09 families. This inventory maps learner-facing view families before visual design. It is a **discussion draft**, not a fixed page count, approved interface, formal process, implementation, release authority or amendment to locked architecture. Some entries may be panels or states in a shared surface. The [[academy-frontend-major-pages-and-persona-navigation-v0.1|major-page inventory]] keeps S09 evidence submission, S10 Professional Review and S11 results and certificates distinct.

## Proposed view families

| ID | View | Learner purpose and boundaries |
|---|---|---|
| R01 | **Professional Review overview and readiness** | Understand the review's purpose, the current programme and actual available next step. Show real requirements or an honest pending/unknown state. The initial conversation is asynchronous text, recorded as formal assessment evidence and conducted by AI; an assigned approved human independently assesses relevant project and review evidence. Readiness is not a pass. |
| R02 | **Review rules, recording and privacy** | Before formal evidence collection, explain applicable standards, the role of AI and human, recording, who may access evidence, processing and privacy notices, permitted references and assistance, accessibility, interruption and routes to feedback, challenge and reassessment. Any acknowledgement is governed separately and is not automatically legal consent. |
| R03 | **Before starting / preflight** | Show the correct programme, project and applicable review state; confirm that actual required conditions are met or explain why the review cannot yet begin. Quintuple must assign an approved human assessor before formal evidence collection. Treat missing assignment, uncertain access, unavailable notices or unmet prerequisites as pending or blocked, not as a learner failure. Do not invent a mandatory identity check, timer or new gate. |
| R04 | **Recorded review conversation** | Provide a legible text conversation, clearly identified as formal rather than an ordinary private Tutor chat. Show one clear question at a time, the learner's response area and the actual state of sending/recording. Allow neutral clarification and accessible support without having the reviewer coach answers. Do not promise automatic saving, transcript access, unlimited retries, a score or a particular persona. |
| R05 | **Interruption, clarification and support** | Explain actual known state when a question is inaccessible, incorrect or interrupted; let the learner identify the issue and use an appropriate support or human route. Preserve available evidence where possible. Resumption, breaks, safe recovery and follow-up need approved arrangements; a technical or AI failure is not an automatic failure of the learner. Clarification can also be a state within R04. |
| R06 | **Review completion and handoff** | After the applicable review interaction, communicate whether finalisation is pending, confirmed or uncertain and what happens next. Confirm a recorded review only when the required record is durably established. A successful handoff is not proof of competence, a pass or a certificate; receipt, retries and closing behaviour remain to be designed. |
| R07 | **Awaiting human assessment** | Show actual review/evidence status, the expected human-review window if known or honest uncertainty, and an appropriate help route. Communicate changed expectations under the approved process. Reuse or link to S09's status view rather than requiring a duplicate page; S11 presents the authorised outcome and feedback separately. |

These are **seven possible view families**, not seven mandatory pages or a newly approved sequence. R01–R03 could share a screen; R04 and R05 could share a workspace; R06–R07 may be states or a handoff to S09. The programme's approved requirements and real conditions govern transitions.

## Programme differences and common safeguards

- **AG:** the learner may consult their submitted project and supplied case in the formal review. The AI may clarify but not coach. Separate Tutor, other AI or another person must not supply answers during the review except under an expressly approved accommodation. Project-preparation assistance follows different rules. The human considers both components against six non-numeric dimensions. See [[ag-ai-conducted-professional-review-content-v0.1|AG review content]] and [[ag-assessment-complete-content-proposal-v0.1|AG assessment content]].
- **FDE:** the conversation concerns the continuing fictional project, including reasoning about actual, simulated and unrun work. Both the project and recorded review are assessed by an assigned human against eight capability areas; at least one reviewable actual relevant run or test is required for certification, and no live demo is initially required. Whether the learner may consult particular references or use assistance during the formal review remains subject to the final FDE rules; do not copy AG restrictions as settled FDE policy. See [[fde-professional-review-learner-brief-v1.0|FDE review learner brief]].
- **All programmes:** disclose applicable requirements before work counts. The AI reviewer is not the independent decision-maker and should not expose protected assessor guidance or invent facts. Questions, answers, clarifications and known limitations belong to a governed formal evidence record, not ordinary Tutor chat. Do not give sponsors raw answers or private Tutor conversations by default. Record access, retention, processing and corrections remain separately governed.
- **Fairness and uncertainty:** provide accessible ways to ask for clarification or accommodation and flag errors; do not promise a specific accommodation, recovery, deadline, attempt limit or turnaround. An honest unknown, interrupted review, inaccessible question or AI error is not automatic learner failure. Outcome, challenge and reassessment decisions require authorised human handling.

## Sources and design recommendation

- [[academy-experience-assessment-certification-v1.0|Assessment interaction requirements]] and [[academy-sys-07-assessment-faculty-specification-v1.0|SYS-07 specification]]: notices, human assignment and decision, interruption and truthful status. The older interaction document's statement that the AG amendment is pending is historical; [[academy-ag-formal-assessment-controlled-amendment-proposal-v1.0|D-494]] approved its controlled successor.
- [[ag-ai-conducted-professional-review-content-v0.1|AG Professional Review]] and [[fde-professional-review-learner-brief-v1.0|FDE Professional Review learner brief]]: programme-specific formal conversation, evidence and disclosed boundaries; content approval is not learner release. Reconcile the older human-led architecture wording through an authorised change rather than silently amending it.
- [[academy-assessment-faculty-certificate-detailed-specification-v2.4|Assessment detailed specification]] and [[academy-l2-assessment-review-window-and-delay-v1.0|review window and delay]]: current assessment, human authority and truthful expected-window requirements. [[academy-frontend-assessment-evidence-screen-inventory-v0.1|S09 inventory]] holds submission and receipt boundaries.

**Design progress:** under selection-as-approval, the chosen [[academy-s10-review-overview-visual-study.png|R01 overview and readiness]], [[academy-s10-review-rules-visual-study.png|R02 review rules and privacy]] and [[academy-s10-review-preflight-visual-study.png|R03 before starting]] desktop visuals are approved as static visuals. See [[academy-experience-design-start-v0.1|the work area]] for their sources and limitations, including illustrative readiness, incomplete notices and AG assistance wording, Quintuple's assignment responsibility, and the distinction between a Lumi navigation entry and the formal reviewer. Design conversation, interruption and completion states without assuming each becomes a standalone page. Illustrative visuals are not approved copy, proof of functioning controls or approval to collect formal evidence.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Mapped potential S10 learner views, AG/FDE differences, interruption and S09/S11 handoffs against current sources. | Discussion draft; no visuals, processes, implementation or learner release approved by the inventory. |
| R01 visual | Linked the selected AG overview/readiness layout and recorded its illustrative status, incomplete notices and reviewer/persona boundaries. | R01 static visual approved under selection-as-approval; actual conditions, behaviour, implementation and release remain separate. |
| R02 visual | Linked the selected AG rules and privacy overview; recorded incomplete notices, insufficient assistance wording and illustrative controls. | R02 static visual approved under selection-as-approval; full disclosure, acknowledgement, implementation and release remain separate. |
| R03 visual | Linked the selected AG preflight layout; recorded illustrative status and Quintuple's assessor-assignment responsibility. | R03 static visual approved under selection-as-approval; actual checks, accessibility, implementation and release remain separate. |
