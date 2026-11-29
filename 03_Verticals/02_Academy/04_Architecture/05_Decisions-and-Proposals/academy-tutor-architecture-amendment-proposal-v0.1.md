---
title: "Quintuple Academy — Tutor Architecture Amendment Proposal"
type: vertical-kb
status: archived
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, chropod, ctopod, designpod, ethicspod, legalpod, pmopod]
related:
  - "[[academy-tutor-architecture-v1.0-superseded-2026-11-23]]"
  - "[[academy-learning-experience-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-authorization-architecture-v1.1-superseded-2026-11-23]]"
  - "[[academy-product-scope-and-first-release-boundary-v0.1-superseded-2026-11-23]]"
  - "[[academy-governance-ethics-privacy-security-requirements-v0.1-superseded-2026-11-23]]"
  - "[[academy-tutor-scripts-index-v0.1]]"
  - "[[academy-pmo-master-index-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/04_Architecture/Approved-Proposals/academy-tutor-architecture-amendment-proposal-v0.1.md"
tags: [academy, tutor, architecture, amendment, draft]
---

# Academy — Tutor Architecture Amendment Proposal

> **Founder-approved proposal, archived after incorporation.** Incorporated into [[academy-tutor-architecture-v1.1-superseded-2026-11-23|Tutor Architecture v1.1]]; the original source is preserved as [[academy-tutor-architecture-v1.0-superseded-2026-11-23|Tutor Architecture v1.0]]. Approval does not change programme content or tutor scripts, settle open decisions, authorise testing or approve learner release.

## 1. Authority and preserved direction

Retain the approved seven tutor behaviour families and all 16 teaching styles, their distinctions and cautions. The tutor is clearly AI, not a human or impersonation; it follows approved programme order and assists rather than independently granting permissions, determining formal outcomes or issuing certificates. Ordinary private conversations, designated Tutor-led Learning Sessions and formal assessment evidence remain separate. Every designated session receives assigned Quintuple faculty review, with relevant evidence, AI interpretation and uncertainty distinguished.

The [[academy-learning-experience-architecture-v1.1-superseded-2026-11-23|approved learning architecture]], [[academy-authorization-architecture-v1.1-superseded-2026-11-23|authorization]], [[academy-product-scope-and-first-release-boundary-v0.1-superseded-2026-11-23|scope]], [[academy-governance-ethics-privacy-security-requirements-v0.1-superseded-2026-11-23|governance requirements]] and approved programme and tutor-script content remain authoritative in their domains. This proposal does not automatically amend them, resolve the separate AG FQP study-gate conflict or grant access to protected vault material.

## 2. Proposed updates by source section

| Tutor Architecture v1.0 | Later Founder direction to incorporate | Boundary / remaining work |
|---|---|---|
| §2 and §11: legacy and evidence | The existing MVP and audits are historical evidence and lessons; **fresh development and fresh authoring** are the selected direction. Old implementation documents are not the fresh-build blueprint and old repositories remain untouched until a separately authorised later decision. | Do not infer existing implementation or live state, blindly reuse code, delete old systems or blanket-supersede legacy corpus/tutor constraints. Review relevant constraints and seek controlled approval where needed. |
| §3–§5: style repertoire | Aim to support all **16 approved styles** in the first release where relevant to each programme, subject to suitable approved content and proportionate testing. The tutor chooses an appropriate approach; learners can request a different explanation or approach. | Preserve all seven behaviour families and the full 16-style catalogue and cautions. The target is not evidence of implementation and does not mean every style must be used in every interaction. No impersonation or automatic curriculum redesign. |
| §3, §6 and §10: prompts and re-engagement | Learners can reduce or turn off optional tutor prompts. Academy, not the tutor acting independently, controls a limited number of return-to-learning emails under approved timing, preferences and stop conditions. | Essential account, programme and assessment notices and required milestone sessions remain. Normal email goes to the account's active email under authorization v1.1; distinguish permitted verification/recovery exceptions. Define limits, templates, privacy and delivery policy. SES remains intended, subject to verification and implementation. |
| §6–§7: grounding and uncertainty | Approved Academy programme material is the primary teaching source. Apply principles to learner-provided situations while distinguishing curriculum, learner facts, assumptions, analysis and uncertainty. Say when evidence or authority is insufficient and offer a suitable next step. | Define approved corpus, ingestion, permitted external information, citation and escalation rules. Do not grant unrestricted web access, represent an unverified claim as fact, disclose proprietary content or assume that a citation proves correctness. |
| §8: faculty and formal evidence | Reflect [[academy-learning-experience-architecture-v1.1-superseded-2026-11-23|learning architecture v1.1]]: programme-defined milestone, learner-selected available window, advance disclosure, AI-led session, later review by assigned faculty, appropriate feedback and status visibility. An interruption is handled fairly and progression follows disclosed programme rules. | Every designated session receives faculty review; private conversations are not automatically shared. A formative session counts formally only if designated and disclosed under programme rules with assigned approved human assessment. Formal Professional Review is distinct and human-decided. Define faculty capacity, timing and evidence handling. |
| §9: memory, conversations and records | Save relevant context under governed rules, separate from full conversations, session evidence and formal assessment records. Learners may inspect and request correction/removal of applicable saved learning context. | Do not promise unrestricted deletion of required evidence, assume indefinite retention or infer diagnosis. Define lawful basis, access, retention, verification and correction. Onboarding data and purposes remain ongoing until broader authoring is complete. |
| §9 and §11: data/storage and production | Replace existing-Aurora-as-the-starting-database wording with the fresh local PostgreSQL direction for later separately authorised development. The **new production database and cutover** remain a separate decision; existing Aurora may be assessed, not assumed to be reused or modified. | Retain distinct record categories and India learner-data storage and AI-processing target. AWS-first production remains a direction, not a deployed choice; LiteLLM is permissible for local testing, not a required production dependency. A separately scoped US/EU processing exception is in principle limited to fictional educational projects, not learner records or review conversations. Verify actual routing and terms. No database action is authorised. |
| §12: testing and release | Use a **minimalistic, deliberately selected test set** covering core teaching and critical boundaries such as uncertainty, private-data isolation and formal-assessment limits. If full scenario-based testing is pursued, investigate automation analogous to frontend automation. | Exact test cases, pass criteria, evidence, responsibility and any automation remain to be defined. Minimal tests are not comprehensive scenario coverage, do not prove safety or compliance, and do not waive privacy, security, assessment or other applicable release gates. No tool is selected or testing authorised here. |
| §12: first release and known dependencies | Reflect B2C and B2B, AG/FDE and applicable FQP access; the first two lessons of each programme are free text and prepared audio after email verification, but have **no AI tutor**. Paid tutor access follows programme entitlements. | English audio rights, provider review, production and listening, programme eligibility and operational release gates remain separate. AG FQP full-completion timing still requires separate controlled programme-source amendment. |

## 3. Practical tutor and human-review boundaries

1. **Explain and adapt:** provide approved explanations, analogies, examples and practice; adapt within the approved curriculum. Stop unproductive questioning and explain when needed. Learners can request a different approach and adjust optional prompts.
2. **Ground and acknowledge uncertainty:** separate approved content from the learner's facts and the tutor's inference; state assumptions and limitations. Where appropriate, recommend faculty, Quintuple support or qualified professional guidance. Do not invent authority or guarantee outcomes.
3. **Protect information:** separate revisable learner context from full conversations and formal evidence. Do not automatically send private support conversations to faculty or sponsors. Apply scoped access and disclosed escalation. Do not seek health or other highly personal information for personalisation; handle unexpected disclosures under reviewed rules.
4. **Support human review:** at each designated milestone, the AI conducts the session and prepares a brief distinguishing actual evidence, AI observations and uncertainty. Assigned faculty review it and relevant support evidence, may disagree with the AI and provide appropriate feedback. Whether progression waits for review follows disclosed programme rules.
5. **Preserve formal assessment:** do not reveal protected answers or give unauthorised hints. Disclose formal use beforehand, follow programme standards and leave the decision to an approved, assigned human assessor. No automatic AI certification.
6. **Re-engage responsibly:** optional reminders are limited and preference-controlled, stop as applicable and do not include private chat, raw assessment answers or sensitive inferred difficulties. They must not imply a human faculty member personally wrote an AI-generated message.

## 4. Remaining decisions and reconciliation

- Define the concrete first-release minimal test set, risk cases, pass criteria, traceability and release evidence; if broader scenario tests are pursued, evaluate automation and its feasibility separately. Synthetic tests do not establish real-learner outcomes.
- Define curriculum/corpus boundaries, permissions, content ingestion and citations under the appropriate protected-content and governance process. The vault is internal-only and not automatically a learner or general tutor corpus.
- Complete onboarding requirements after the wider Academy authoring; decide data categories and purposes, not by assuming every conversation becomes memory.
- Confirm milestone schedules, faculty capacity, review turnaround, learner feedback and assessment rules against approved programmes; no service level or live human interaction is invented here.
- Review provider identity, rights, terms, data flow, India processing and AI safety. For audio, Edge-TTS.com was selected for investigation but operator, licence, terms and processing remain unverified; approval and listening tests are separate from this tutor architecture.
- Design local data, production database, security, recovery and cutover separately. No install, migration, backup, external access or deployment is approved by this proposal.
- Review the other locked Academy architectures before listing additional fresh-build architectures. Reconcile AG FQP access timing separately; this proposal does not modify the locked FQP standard.

## 5. Review and controlled next step

If the Founder approves this proposal, incorporate the approved changes into a new locked tutor-architecture version using the applicable controlled amendment process, preserve the prior version and the proposal, update affected links and open decisions, and continue the remaining architecture reviews. The proposal does not itself authorise testing, local development, model access, deployment or learner release.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted Tutor Architecture amendment proposal from Founder-approved style, grounding, memory, testing and fresh-local database directions. |
| v0.1 | 2026-11-23 | Founder approved proposal; archived after incorporation in Tutor Architecture v1.1. |
