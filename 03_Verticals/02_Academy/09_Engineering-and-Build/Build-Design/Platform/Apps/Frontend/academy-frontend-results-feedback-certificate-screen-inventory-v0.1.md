---
title: "Academy Frontend — Results, Feedback and Certificate Screen Inventory"
version: "0.1"
status: draft
classification: Hybrid IP
agent_scope: internal-exclude
---

# S11 — Results, feedback and certificates: proposed screen inventory

The Founder directed progression to S11 after selecting one representative static visual for each of the seven proposed S10 view families. This inventory proposes learner-facing view families before visual design. It is a **discussion draft**, not a fixed page count, an approved outcome or certificate design, an operating process, implementation or release. A family may be a screen, panel or state. The [[academy-frontend-major-pages-and-persona-navigation-v0.1|major-page inventory]] separates S09 submission, S10 Professional Review and S11 outcomes, feedback and certificates.

## Proposed learner-facing view families

| ID | View | Learner purpose and boundary |
|---|---|---|
| C01 | **Results and certificate overview** | See the actual programme, whether an authorised outcome is pending, available or deferred, the applicable next action, and certificate status separately. Reuse or link to S09/S10 for evidence and review status. No outcome is inferred from a submission receipt, progress or an AI observation. |
| C02 | **Assessment outcome** | See the actual authorised human decision or deferral, understandable reasons and next steps against the applicable programme standard. AG's approved directions include standard met, further evidence/development needed and decision deferred; apply FDE's current programme-specific standard and disclosed outcomes rather than copying labels blindly. Missing or unreviewable evidence is not an automatic failure. |
| C03 | **Feedback and improvement guidance** | Understand strengths, relevant evidence, material gaps where applicable, and proportionate learning or next steps. Feedback is tied to the authorised human assessment and programme standard, not AI scores or a hidden rubric. Protect private assessor notes, keys, other people’s data and ordinary Tutor chats. |
| C04 | **Challenge or correction** | Understand how to raise a factual error, overlooked evidence, procedural, accessibility or standards-application concern and see actual request status where available. An authorised human rechecks evidence; use an independent assessor where feasible or a conflict-managed escalation otherwise. No promised outcome, reviewer, turnaround, fee or attempt count. |
| C05 | **Targeted reassessment / further evidence** | Where applicable, see the authorised next step to address unmet evidence or obtain fair follow-up, with relevant conditions when decided. Distinguish learner development from a deferral caused by system or process problems. No automatic repeat of the programme, universal limit, fee, deadline or pass. |
| C06 | **Completion and certificate status** | Distinguish an assessment standard being met, verified programme completion, and certificate issuance. Show actual not-yet-eligible, pending, issued, unavailable or unknown status as appropriate, with a truthful next step; don't imply an issued credential from completion alone. |
| C07 | **Earned certificate** | If actually issued and authorised, show the learner's own credential, its meaning and available retention/delivery options under approved arrangements. Do not invent a live download, identity procedure, credential number, date, signature or public claim. Explain correction or review routes only as approved. |
| C08 | **Certificate verification and sharing** | Explain or provide the learner-controlled or appropriately scoped verification route when authorised, disclosing only necessary certificate details. Verification is distinct from access to the underlying work, raw answers or sponsor records; fields, link, consent/access model and service remain open. A verifier-facing view may be separately designed if required. |

Eight families are a **proposal**, not eight mandatory pages. C01/C06 could share an overview; C02/C03 can be one detailed outcome; C04/C05 can use support/request components; C07/C08 may share certificate controls. Do not present certificate-related controls as available in every state. Access, evidence and outcome states must be checked independently.

## States, programme differences and shared boundaries

- **Pending and deferred:** show actual pending, deferred or unable-to-assess states with an appropriate explanation and next step, not a fabricated result or automatic failure. An expected review window is shown when actually known, otherwise honestly unknown; communicate changes under the approved process. A valid pre-expiry submission may be reviewed later without automatically extending general study access, submission deadlines or reassessment rights.
- **AG:** the assigned approved human considers the Applied Project and recorded Professional Review together against six non-numeric dimensions. An AG standard-met decision is not by itself proof that all programme-completion requirements or issuance conditions are met. Verified full AG completion may exist while a certificate is pending; do not invent a numeric threshold or automatic AI result. See [[ag-assessment-complete-content-proposal-v0.1|AG assessment content]].
- **FDE:** the assigned approved human considers the project ZIP and relevant recorded review together against eight FDE capabilities; advisory technical ratings do not independently decide the outcome. Certification additionally needs a reviewable record of at least one relevant actual run or test; a live demonstration is not initially required. Final operational arrangements and certificate fields remain open. See [[fde-independent-human-decision-standards-v1.0|FDE human standard]] and [[fde-certificate-and-issuance-proposal-v0.1|FDE certificate content]].
- **Access and privacy:** the learner may request an authorised copy of their own submitted work, subject to privacy, security and third-party rights; this is not an automatic disclosure of private assessor notes, keys or others' data. A sponsor does not automatically receive raw answers or private Tutor chats. Independently retainable earned B2B certificates after sponsorship ends require a separately designed identity and delivery route; no continuing sponsor-record access follows.
- **Support, correction and fairness:** provide accessible help and accommodation-request routes as appropriate. Human-reviewed challenge, correction or revocation must be governed and traceable; a flag alone does not auto-revoke. Do not imply a promised outcome, live service, specific reviewer or fixed timing where none is approved. Preserve relevant evidence and decision history under applicable policy without promising indefinite retention.

## Source basis and suggested design order

- [[academy-experience-assessment-certification-v1.0|Assessment interaction requirements]], [[academy-assessment-and-certification-architecture-v1.2|assessment architecture]] and [[academy-assessment-faculty-certificate-detailed-specification-v2.4|detailed specification]]: independent human outcome, feedback, challenge, separate completion and certificate authority, privacy and fair handling.
- [[academy-l2-assessment-evidence-rights-and-certificate-review-v1.0|Evidence rights and certificate review]] and [[academy-l2-assessment-review-window-and-delay-v1.0|review window and delay]]: own-work requests, minimum-disclosure verification, controlled correction, retention boundaries and honest timing.
- [[ag-assessment-complete-content-proposal-v0.1|AG assessment content]], [[fde-independent-human-decision-standards-v1.0|FDE standard]], [[fde-assessment-feedback-and-reassessment-v0.1|FDE feedback and reassessment]] and [[fde-certificate-and-issuance-proposal-v0.1|FDE certificate content]]: programme-specific evidence, feedback and remaining operational gates. Historical draft wording is governed by each source's later approval or amendment notes; publication does not authorise learner release.
- [[academy-frontend-assessment-evidence-screen-inventory-v0.1|S09 inventory]] and [[academy-frontend-professional-review-screen-inventory-v0.1|S10 inventory]]: submission, recorded interaction and status handoffs; neither is a final outcome.

**Design progress:** under selection-as-approval, the chosen [[academy-s11-results-overview-visual-study.png|C01 results and certificate overview]], [[academy-s11-assessment-outcome-visual-study.png|C02 assessment outcome]] and [[academy-s11-feedback-improvement-visual-study.png|C03 feedback and improvement]] desktop visuals are approved as static visuals; see [[academy-experience-design-start-v0.1|the work area]] for their sources and limitations, including illustrative states, C01's potentially misleading checked certificate icon, C02's garbled placeholder and repeated feedback action, and C03's fictional feedback and garbled final word. Further status variants, challenge and reassessment, then certificate issuance/verification, remain for separate screen-by-screen discussion. The inventory and visuals do not approve a new process, outcome, certificate or release.

## Change log

| Revision | Change | Decision / status |
|---|---|---|
| 0.1 | Mapped proposed S11 learner views, outcomes, feedback, challenge, certificate and AG/FDE boundaries against current sources. | Discussion draft; no new visual, process, certificate, implementation or release approved by the inventory. |
| C01 visual | Linked the selected AG overview layout; recorded its illustrative states and potentially misleading checked certificate icon. | C01 static visual approved under selection-as-approval; actual outcomes, issuance, implementation and release remain separate. |
| C02 visual | Linked the selected AG further-evidence outcome layout; recorded its illustrative feedback, garbled placeholder, repeated action and fair-deferral boundary. | C02 static visual approved under selection-as-approval; actual decisions, feedback, implementation and release remain separate. |
| C03 visual | Linked the selected AG feedback layout; recorded fictional feedback, the garbled final word and human-evidence and fair-deferral boundaries. | C03 static visual approved under selection-as-approval; actual feedback, challenge, reassessment, implementation and release remain separate. |
