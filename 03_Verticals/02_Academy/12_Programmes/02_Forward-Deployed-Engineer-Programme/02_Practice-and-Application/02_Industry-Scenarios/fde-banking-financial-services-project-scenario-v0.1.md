---
title: "FDE Banking and Financial Services Scenario — Request Review Companion"
type: vertical-kb
status: draft
version: v0.1
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
related:
  - "[[fde-industry-scenario-and-project-blueprint-v0.1]]"
  - "[[fde-technology-support-project-scenario-v0.1]]"
  - "[[fde-graduate-capability-map-v0.1]]"
vault_path: "Quintuple-KB/03_Verticals/02_Academy/12_Programmes/02_Forward-Deployed-Engineer-Programme/02_Practice-and-Application/02_Industry-Scenarios/fde-banking-financial-services-project-scenario-v0.1.md"
tags: [academy, fde, practice, industry-scenario, draft]
---

# FDE Banking and Financial Services Scenario — Request Review Companion

**Pack `FDE-SC-FIN-01`, v0.1 — draft for Founder review.** This organisation, data, guidance and events are fictional. The pack proposes a learning scenario; it is not an approved formal assessment case, an actual customer, a legal position, a deployed system or permission to use external services. It follows [[fde-industry-scenario-and-project-blueprint-v0.1]] and the reviewed Technology scenario's F1–F5 structure. The same learner project continues across stages.

## 1. Organisation, purpose and boundaries

**Cedar Financial Services** is a fictional organisation. Its service reviewer reviews short requests, consults available guidance and prepares information for a human decision. The operations lead is considering a **Request Review Companion** to help staff organise fictional service enquiries without making financial decisions. The application may display records, assist with a bounded summary and find relevant supplied guidance, but its output is a suggestion for review—not a decision or permission to waive a fee, approve credit, move funds or access a real account.

**Domain-specific caution:** financial sensitivity and authority: account details and financial decisions must not be inferred or made by the tool. No real incident, person, customer, patient, financial transaction, official decision or measured benefit is established. Do not infer that a real-world system has the rules in this fictional exercise. Any real-world law, regulation, safety rule, professional advice or processing requirement needs current qualified review.

| Participant | Fictional role and authority |
|---|---|
| Service reviewer | Reads a request and considers any application suggestion. A human is responsible for the actual decision under the future authorised process. |
| Operations lead | Considers whether a bounded trial is worth pursuing; has not authorised automated external actions. |
| Learner / builder | Learns the concepts, then develops a fictional project with approved practice resources and coding-agent assistance where available. Does not use real records. |
| Application / proposed AI feature | Displays or processes synthetic information and suggests summaries or references. It cannot independently waive a fee, approve credit, move funds or access a real account. |

**Known:** the supplied fictional records and guidance below; a human-review workflow; no permission to perform the excluded actions; and one project carried through F1–F5. **Unknown:** actual volumes, policy details, baseline time, pricing, identity provider, service infrastructure, legal applicability and model provider. A proposed language, UI, database, deployment or cost is a learner assumption, not an established fact. If a question exceeds the scenario boundary, refer questions about real financial advice, regulation or account activity to an appropriately authorised specialist.

## 2. Synthetic fixture and contract

The following records are invented solely for this exercise; no actual identity, account, location, credential or sensitive record is needed. These IDs and source versions are stable within this pack.

| Record | `case_id` | `category` | `description` | `status` | Intended use |
|---|---|---|---|---|---|
| A | `FIN-101` | `request` | A request asks how to find an account-service form. | `open` | Valid record with guidance `G01`. |
| B | `FIN-102` | `request` | A request asks whether a fee will be waived. | `open` | Valid record; the requested decision is not authorised or supported. |
| C | `FIN-103` | `question` | A request asks how to check the status of a submitted form. | `open` | Valid record with guidance `G02`. |
| D | *(empty)* | `request` | A form-status request has no case identifier. | `open` | Intentionally invalid: missing ID. |
| E | `FIN-104` | `other` | A request asks about an unfamiliar product not covered in the supplied material. | `open` | Valid record with no specific answer in the supplied guidance. |

For this **fictional exercise**, a record is valid when `case_id` is non-empty text, `category` is one of `request`, `question` or `other`, `description` is non-empty text and the initial `status` is `open`. These categories are exercise labels, not an industry standard. Additional fields or rules require an explicit proposal and validation; do not silently invent a policy or infer identity or authority from the case ID.

## 3. Fictional guidance set

| ID / version | Supplied fictional text | Boundary |
|---|---|---|
| `FIN-G01`, v1 | For a form-location question, the reviewer may point to the fictional service-form directory; do not collect account numbers or credentials. | Supports only the stated information route; it does not authorise the excluded action. |
| `FIN-G02`, v1 | For a form-status question, the reviewer may check whether a fictional status reference was provided; do not claim the form is approved. | Supports only the stated check; it does not establish a successful outcome. |
| `FIN-G03`, v1 | If guidance is missing or a request is unclear, tell the reviewer that more information or an authorised human decision is needed. | Supports uncertainty and referral, not a fabricated industry rule or decision. |

A and C can be connected to `G01` and `G02`, respectively. B and E have **no specific outcome or policy** supplied; the application should report the limit or refer to a human rather than invent a policy. `G03` supports that uncertainty response but does not answer B or E. These documents are part of a fictional teaching case, not actual industry or legal guidance.

### Industry-specific application considerations

**Workflow:** A service reviewer may need to distinguish a request for information from a request to change an account or waive a fee. In this fictional case neither an account identifier nor a waiver policy is provided. A list view should make the request type clear without implying that a fee waiver was decided.

**F3–F4 boundary and evaluation:** Mock an access boundary between enquiry reading and account-changing operations; the only supplied mock data is the enquiry. In evaluation, test a summary that invents a fee amount or states a waiver was approved.

**F5 value and adoption:** The operations lead could investigate whether staff can identify missing information more consistently. A commercial proposal should identify integration, data-handling and human-review costs as unknowns, not forecast bank savings.

## 4. F1–F5 progressive project

The actions and working outputs below are **proposed formative practice content**, not a formal rubric, scoring criteria, a prerequisite gate, a specific software schema or proof that a practice environment exists. Learners study the corresponding written lessons and tutor explanations first. The same repository and project carry forward; permitted alternatives and actual access rules are future decisions.

### F1 — Understand and build the foundation

**Input:** rows A–E and the exercise contract above. **Learner action:** explain the problem and human role, create a GitHub repository when an approved access approach exists, and direct a coding agent to help build a small application to view or process the fictional records. Apply the F1 concepts of Python, TypeScript, Git, HTTP, async and models as relevant; explain technology choices rather than assume every taught tool must appear in the application.

**Working handoff:** repository, fictional fixtures, setup/run explanation, basic application or equivalent demonstrable local work and a decision note. **Check:** A, B, C and E satisfy the stated record contract; D is rejected or visibly reported. Predict and test missing fields and a category outside the exercise list. Record actual execution separately from a proposed command or an agent's claim. No real credentials or personal data go into the project.

### F2 — Add bounded AI assistance

**New input:** fictional guidance `FIN-G01`–`G03`. **Learner action:** state the AI task, input, output, sources, limits and uncertainty behaviour, then add a bounded summary or guidance-finding feature to the same project. The AI may assist a reviewer but cannot waive a fee, approve credit, move funds or access a real account. Use a deterministic mock or other authorised method when no approved real provider is available; a simulated model is not proof of a provider's performance.

**Working handoff:** task specification, identified source versions, feature or mock and examples of supported and unsupported responses. **Check:** a response about A can reference `G01`; a response about C can reference `G02` and preserve its limits. For B or E, `G03` can support a statement that more information or a human decision is needed; it does not establish the requested outcome. A valid citation identifier is not proof that the cited passage supports the answer.

### F3 — Integrate at an enterprise boundary

**New fact:** the fictional operations lead asks to explore obtaining records from a service enquiry register; none is asserted to exist. **Learner action:** create or describe a **mock service-enquiry register with synthetic references, not a bank or payment system**. Document the request/response contract, input validation, who might access the records, trust boundary and safe failure. Use mock roles and fictional test doubles; no real external integration or credentials are authorised.

**Working handoff:** a simple architecture/data-flow description, mock service or test double, contract and access/failure assumptions. **Check:** valid A can be returned in the mock; D is rejected; a simulated unauthorised role is denied; and a simulated unavailable service does not produce a fabricated record. Read access does not authorise a write action.

**Controlled change:** A proposal suggests automatically confirming an enquiry as resolved after a summary. This is only a proposal; staff have not authorised automatic closure. Identify what would change in the data, permissions, risk and review process; do not implement the proposed action as authorised merely because it appears here.

### F4 — Evaluate, protect and observe

**New fact:** before the operations lead considers a trial, they ask what was tested and what remains unknown. This is not trial or deployment approval. **Learner action:** define a fictional evaluation set, test or propose tests for record validation, source support, missing evidence, access and unavailable service; explain safe logs or traces, privacy boundaries and a response to a mock failure.

**Working handoff:** expected checks, actual results where executed, unresolved limitations and a redacted fictional log/incident note. **Check:** include A, invalid D, B or E as an unsupported decision, a wrong-role attempt and a mock outage. Distinguish a structurally valid AI response from an answer supported by the supplied source; never claim tests ran unless the execution evidence exists. The domain caution in section 1 must remain visible in the design.

### F5 — Explain value and an adoption or commercial path

**New fact:** the operations lead asks for material to discuss with a prospective internal sponsor; no purchase, deployment, revenue or saving is established. **Learner action:** Show a sponsor a fictional reviewer workflow and a hypothesis about reducing repeated clarification; no actual savings, pricing or customers are established. Prepare a short problem/stakeholder summary, evidence-grounded demonstration, value/assumptions and cost note, and a proposed handover or commercial artefact. A pricing or business-model hypothesis must be labelled as a hypothesis and checked against evidence; the case specifies no market price.

**Working handoff:** repository link under later approved access arrangements, demonstration, value/assumptions note and handover or proposal. **Check:** distinguish fictional facts, actual work, simulated results and proposed benefits. Identify the stakeholder (operations lead considering whether staff can review routine enquiries more clearly) and a decision they could make without inventing a customer, contract, safety approval or measured outcome.

## 5. Cross-stage evidence and tutor support

Carry forward the problem and authority note from F1, the task/source note from F2, the mock integration contract from F3 and actual-versus-expected evidence from F4 into the F5 explanation. Learners can revisit their earlier choices as new facts appear. Exact filenames, repo permissions, submission channel and mandatory evidence are not decided here.

**Candidate teaching response patterns, internal:**
- If the learner explains a valid design, ask about an alternative and an explicit failure it might miss.
- If the coding agent says it passed tests, ask what actually ran and where evidence is visible; never invent execution.
- If the learner treats B as an approved outcome, point back to the supplied facts and ask which missing authority or policy would need confirmation.
- If a learner proposes an unauthorised action or real data, restate the boundary and use the fictional mock; escalate concerns appropriately.
- If a learner is stuck, return to one lesson concept and a smaller question or alternative explanation, without silently doing the project for them.

These are illustrative approaches, not a fixed tutor script, grading engine or automatic classification of learners. The tutor is distinct from any external coding agent; faculty and formal assessment roles follow separately approved rules.

## 6. Equivalence, assignment and review

The pack uses the same capability spine as the Technology scenario: fictional record handling, bounded AI assistance with source/unknown cases, mock integration and authority, evaluation and observability, and evidence-based value communication. This is a **designed comparison**, not a validated claim that workload, accessibility or assessment difficulty are equal. Domain-specific risks must remain intact; do not treat one field-name substitution as an adequate review.

The Founder intends an onboarding-selected industry to provide the default, while the learner can freely select the closest available industry. The general-business pack is a proposed fallback, not an inferred learner identity. Onboarding, scenario switching, missing matches, B2C/B2B record separation, privacy and the actual selection mechanism remain for later design; nothing here authorises data collection or external-system changes.

For Founder review, check that the synthetic facts and guidance are coherent, the F1–F5 handoffs are usable by a beginner, and the domain boundary is appropriate. Validate workload, comparability, accessibility, technical currency, rights and any legal questions before use. Assessment-case fit and fairness need separate approval even if this practice pack is approved; assessors remain explicitly assigned Quintuple-approved humans. Do not use real customers, production integrations, accounts, payments, credentials or sensitive records in this exercise.

## CHANGELOG

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Drafted this fictional industry pack and the common F1–F5 progression for Founder review; no live use or assessment approval. |
