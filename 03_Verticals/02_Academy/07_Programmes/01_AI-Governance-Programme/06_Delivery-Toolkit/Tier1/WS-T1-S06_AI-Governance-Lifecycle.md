# WS-T1-S06 — Session 6 Facilitation Guide
## How AI Moves from Idea to Production

> **Session number:** 6 of 10
> **Duration:** 3 hours (180 minutes)
> **Horizon:** 2 — The Foundation
> **Primary chapters:** G2 Quintuple Governance Cycle (Tier 1 introduction) + V2.2.1 NIST AI RMF (framework introduction)
> **Tier 1 objective this session:** Students understand the AI governance lifecycle — the five stages from Plan to Review — and can identify governance gaps when an AI deployment skips or weakens any stage
> **Trainer profile:** Profile A with strong Quintuple context. This session directly references the Governance Cycle and MindFleet's deployment architecture. If the lead trainer is not Quintuple-experienced, the Founder co-facilitates. Per WS3.6.D1, this is a founder-facilitation requirement for Phase 1.
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-S06_AI-Governance-Lifecycle.md`

---

## SESSION AT A GLANCE

| Item | Detail |
|---|---|
| Session title | How AI Moves from Idea to Production |
| Primary chapters | G2 Governance Cycle (Tier 1) + V2.2.1 NIST AI RMF (intro) |
| Materials | Slide deck S06, Exercise Sheet S06-A (Governance Cycle Gap Finder), attendance sheet |
| Quintuple connection | The Quintuple Governance Cycle is the operating model MindFleet uses to govern every AI deployment. Every stage — Plan, Build, Deploy, Operate, Review — is implemented in the MindFleet platform architecture. The NIST AI RMF's four functions (GOVERN, MAP, MEASURE, MANAGE) map directly to this cycle. |
| Key concept students leave with | AI governance is a continuous lifecycle — not a pre-deployment checklist. Every stage of the AI system's life requires specific governance actions. Skipping any stage creates predictable, preventable failures. |

---

## SESSION OBJECTIVES

By end of session, students can:
1. Name the five stages of the AI governance lifecycle: Plan, Build, Deploy, Operate, Review
2. Describe the key governance activity at each stage
3. Identify what happens when each stage is skipped or weakened
4. Introduce the NIST AI RMF's four functions and their relationship to the governance cycle
5. Apply the lifecycle to a real deployment scenario and identify governance gaps

---

## TIME PLAN

| Block | Content | Duration |
|---|---|---|
| Opening hook | The deployment that never had a plan | 15 min |
| Block 1 | The governance lifecycle concept | 15 min |
| Block 2 | Stage 1 — Plan | 20 min |
| Block 3 | Stage 2 — Build | 20 min |
| Block 4 | Stage 3 — Deploy | 15 min |
| Activity 1 | First three stages gap-finder exercise | 20 min |
| Block 5 | Stage 4 — Operate | 15 min |
| Block 6 | Stage 5 — Review | 10 min |
| Block 7 | NIST AI RMF — brief introduction | 15 min |
| Activity 2 | Full lifecycle gap analysis | 15 min |
| Comprehension check + bridge | | 10 min |
| Buffer | | 10 min |
| **Total** | | **180 min** |

---

## OPENING HOOK (15 minutes)

### The deployment that never had a plan

> *"A well-known Indian bank's AI chatbot was deployed to handle customer service inquiries. Within three weeks of launch, a video went viral: a customer asking the chatbot about loan interest rates, and the chatbot providing rates that were 4% lower than the bank's actual rates — and telling the customer that these rates were 'guaranteed.' Thousands of customers contacted branches expecting those rates.*
>
> *The problem was not that the AI was technically broken. The problem was that the deployment had no governance architecture: no risk assessment before launch, no testing for financial accuracy, no human oversight mechanism to catch wrong information before it reached customers, and no incident response protocol when the problem was identified.*
>
> *In other words: the team built the AI and deployed it. They skipped the governance stages that exist to prevent exactly this outcome.*
>
> *Today's session is about what those governance stages are — and what happens when each one is skipped."*

---

## BLOCK 1 — The Governance Lifecycle Concept (15 minutes)

### Why AI governance is a lifecycle, not a gate (8 min)

> *"The single most common governance failure in enterprise AI is treating governance as a pre-deployment checklist — a set of approvals that, once obtained, means the AI is 'governed forever.' This is wrong, and it leads predictably to the kind of failure in the opening story.*
>
> *AI systems change over time. The data they process changes. The regulatory environment changes. The business context changes. The users' behaviour changes. A governance architecture that is designed once and never revisited will be inadequate within 12–18 months of any meaningful AI deployment.*
>
> *Governance is a lifecycle — a continuous operating discipline that accompanies the AI system from the moment it is conceived to the moment it is decommissioned. Every stage of that lifecycle has specific governance responsibilities."*

### Introducing the five stages (7 min)

Draw on the whiteboard:

```
PLAN → BUILD → DEPLOY → OPERATE → REVIEW
         ↑                              |
         └──────────────────────────────┘
                   (continuous cycle)
```

> *"Five stages. Each stage has specific governance activities that must occur before the AI system can responsibly proceed to the next stage. The cycle is continuous — Review feeds back into the next Plan cycle. An AI system that is never reviewed is an AI system that is never governed after deployment."*

---

## BLOCK 2 — Stage 1: Plan (20 minutes)

### What governance activities happen at Plan (12 min)

> *"Before an AI system is built, governance asks three foundational questions:*
>
> *Question 1: What problem is this AI designed to solve, and is AI the right tool for it?* Strategic clarity before investment. If the problem can be solved adequately by a simpler system, deploying AI creates unnecessary governance complexity. This is not an anti-AI position — it is a resource allocation discipline.
>
> *Question 2: What risks does this AI deployment create?* This is where the AI Risk Periodic Table is used. Before the system is built, risk assessment identifies the categories and severity levels of risk the deployment will face. This risk register becomes the blueprint for governance controls.
>
> *Question 3: What data does this AI require, and is that data available in a governed form?* The Eight Pillars assessment happens here — not after deployment. If the data governance maturity is insufficient for the planned AI deployment, the Plan stage should either improve data governance first or scope the AI deployment to match available data governance capacity.*
>
> *The output of a complete Plan stage is a documented AI deployment brief: purpose, risk register, data governance assessment, governance control design, human oversight structure, and accountability chain. A deployment that begins Build without this brief has no governance foundation."*

### What happens when Plan is skipped (8 min)

> *"When Plan is skipped — when a team jumps straight to Build because the technology is exciting and the timeline is tight — three predictable failures occur:*
>
> *First: the AI is built to optimise for the wrong metric. Without a clear purpose definition, developers optimise for what is measurable — usually technical performance metrics. The business goal is assumed.*
>
> *Second: governance controls are retrofitted. When risks materialise post-deployment, controls are added reactively — more expensive, less effective, and often insufficient to prevent the harm that has already occurred.*
>
> *Third: accountability is unclear. When no one was assigned responsibility for governance at the Plan stage, there is no accountability structure when something goes wrong."*

---

## BLOCK 3 — Stage 2: Build (20 minutes)

### What governance activities happen at Build (12 min)

> *"Build is where the AI system is technically created — the model is trained, the data pipeline is constructed, the system architecture is assembled. Governance at Build is about ensuring the technical construction follows the governance blueprint established in Plan.*
>
> *Three governance activities at Build:*
>
> *First: data governance implementation.* The Eight Pillars must be in place for the data used during Build — lineage documented, quality checks run, access controlled, metadata tagged. A model trained on ungoverned data is ungoverned at its core.
>
> *Second: model validation.* Before the model is declared ready for deployment, it must be validated against: its intended performance standards, the data distribution of the target deployment environment (not just the training data), fairness metrics across relevant demographic groups, and explainability requirements.
>
> *Third: security review.* The AI system is reviewed for the Technology Risks identified in the Plan stage — adversarial attack vulnerability, API security, access control implementation.*
>
> *The governance gate at the end of Build is a deployment approval — a documented decision by a named authority that the system has been built to the standards required by the Plan stage, and is ready for controlled deployment."*

### What happens when Build governance is weak (8 min)

> *"When Build governance is weak — particularly when model validation is inadequate — the most common failure is DR-2 (Data Quality Degradation) or MR-2 (Distributional Shift): the model was validated on training data but not on representative production data. The failure is invisible at Build and appears weeks or months into Operate.*
>
> *The cost of catching this at Build — additional validation effort — is consistently lower than the cost of catching it after deployment: emergency model revision, regulatory scrutiny, and the harm to users that occurred during the gap."*

---

## BLOCK 4 — Stage 3: Deploy (15 minutes)

### What governance activities happen at Deploy (10 min)

> *"Deploy is the controlled transition from development to production. Three governance requirements:*
>
> *First: staged rollout.* Production AI systems should not go from zero to full deployment in one step. A staged rollout — starting with a small percentage of traffic or a controlled user group — allows the governance team to verify that the system behaves in production as it did in validation.
>
> *Second: kill switch confirmation.* Before full deployment, the kill switch — the mechanism to halt the AI system's operation immediately — must be tested and confirmed working. If the system needs to be stopped in an emergency, the ability to stop it must exist and must work.
>
> *Third: monitoring activation.* The performance monitoring and audit logging systems must be active before the AI system goes live — not activated after the first incident."*

### The governance gate at Deploy (5 min)

> *"The Deploy governance gate is a go/no-go decision: Has the staged rollout shown acceptable performance? Is the kill switch operational? Are monitoring and logging active? Are the incident response protocols documented and tested? Only if all of these are confirmed does full deployment proceed."*

---

## ACTIVITY 1 — First Three Stages Gap-Finder Exercise (20 minutes)

**Scenario:** A private university wants to deploy an AI system that automatically grades student essay submissions. The data science team is enthusiastic. Timeline: 8 weeks from concept to deployment.

**Week 1–2:** Team discusses which model to use. Decides on a large language model API.
**Week 3–5:** Builds the system. Uses past essays with lecturer-assigned grades as training data. Tests on 200 essays — achieves 82% agreement with lecturer grades.
**Week 6:** Tests with 50 students. Works technically.
**Week 7:** Full deployment. 5,000 students.
**Week 8:** Complaints arrive. Essays in regional language code-switching are being graded inaccurately. Lecturers who override the grades have no mechanism to record why they overrode.

**In groups of 3–4, students identify:**
1. What governance activities were skipped at the Plan stage?
2. What was inadequate at Build?
3. What was absent at Deploy?

**Debrief:**
- Plan: No risk register. No assessment of training data governance. No definition of what "82% agreement" means in terms of student impact. No accountability assignment.
- Build: Validation was not done for the specific student population (regional language code-switching). Fairness testing across linguistic groups absent. Explainability not assessed — lecturers cannot understand the AI's grade rationale.
- Deploy: No mechanism for human override documentation. No incident response protocol. No staged rollout — jumped straight from 50 to 5,000.

---

## BLOCK 5 — Stage 4: Operate (15 minutes)

### What governance activities happen at Operate (10 min)

> *"Operate is where most governance frameworks are weakest — because it is not a moment but an ongoing state. The AI system is running. Every day, it processes data, makes decisions, produces outputs. Governance at Operate is the continuous monitoring, exception management, and human oversight that ensures the system remains within its governed boundaries.*
>
> *Three Operate governance activities:*
>
> *Performance monitoring:* Key metrics are tracked continuously — model accuracy, drift signals, anomalous output patterns. When performance degrades below threshold, an alert triggers.*
>
> *Human oversight:* For consequential decisions, humans in the oversight loop exercise genuine review (not oversight theatre). Exceptions — decisions outside the AI's validated parameters — are escalated to human review automatically.*
>
> *Incident management:* When the AI system produces a harmful output, the incident response protocol is activated: contain, assess, remediate, document, report (to regulators where required)."*

### What happens without Operate governance (5 min)

> *"Without Operate governance, MR-1 (Model Drift) is inevitable and undetected. The AI's performance degrades gradually — a percentage point at a time — until the degradation is large enough to cause a noticeable failure. By then, months of sub-standard decisions have occurred. The drift was preventable. It was not prevented because no one was watching."*

---

## BLOCK 6 — Stage 5: Review (10 minutes)

### What governance activities happen at Review (7 min)

> *"Review is the formal, periodic assessment of the AI system's governance — conducted against the original governance design from Plan, updated with everything learned during Operate.*
>
> *Review answers five questions:*
> *1. Is the AI still solving the problem it was designed to solve?*
> *2. Is the AI still performing within its validated parameters?*
> *3. Has the regulatory environment changed in a way that requires governance modifications?*
> *4. Have the data governance pillars been maintained at the required maturity level?*
> *5. What improvements should be made to the governance architecture for the next cycle?*
>
> *Review feeds directly back into the next Plan cycle. An AI system that is reviewed triggers a new Plan — whether that is a model retraining, a governance control upgrade, or a decision to decommission."*

### Decommissioning as governance (3 min)

> *"Decommissioning is part of the Review stage that is almost always overlooked. AI systems are decommissioned — retired from production. Governance at decommissioning: the model is removed from production in a documented, staged process. Training data is handled per the data retention policies. Audit logs are retained for the required period. The decommissioning decision is documented. An AI system that is simply 'turned off' without a governance decommissioning process leaves a gap in the audit trail."*

---

## BLOCK 7 — NIST AI RMF: Brief Introduction (15 minutes)

### Why introduce NIST here (3 min)

> *"The Quintuple Governance Cycle is MindFleet Academy's operational framework — drawn from how Quintuple actually builds and governs AI systems. The NIST AI Risk Management Framework — published by the US National Institute of Standards and Technology — is the most widely used international reference framework for AI governance. They are not the same framework, but they solve the same problem.*
>
> *Introducing NIST here — after you understand the governance cycle — allows you to see that the governance lifecycle concept is not unique to Quintuple. It is the standard approach that international frameworks have converged on."*

### NIST AI RMF: four functions in 8 minutes

**GOVERN:** Establishes the organisational policies, accountability structures, and culture that make AI risk management possible. Equivalent to Plan stage governance prerequisites.

**MAP:** Identifies and classifies AI risks specific to each deployment — analogous to the risk register activity in Plan.

**MEASURE:** Quantifies the identified risks — determining likelihood, impact, and appropriate response thresholds. Spans Build and Operate.

**MANAGE:** Implements risk treatments, monitors effectiveness, and maintains governance over time. Equivalent to Deploy + Operate + Review.

> *"If someone asks you: 'Is your AI governance framework NIST-aligned?' — you can now say: 'Yes. Our five-stage governance cycle implements the GOVERN, MAP, MEASURE, and MANAGE functions of the NIST AI RMF.' This matters for investors, regulators, and enterprise clients who use NIST as their benchmark."*

---

## ACTIVITY 2 — Full Lifecycle Gap Analysis (15 minutes)

Return to the university essay grading system from Activity 1.

**New information:** It is now 6 months after deployment. The system is running on 5,000 students. The data science team has not done any performance review since deployment. Three lecturers have reported accuracy concerns. No incident report has been filed. No review is scheduled.

**Students identify the Operate and Review governance gaps, and propose one specific action for each gap.**

**Debrief:**
- Operate gaps: No performance monitoring active; incident reports not filed despite lecturer concerns; no human override documentation
- Review gap: No review scheduled at 6 months; no performance assessment; no regulatory check (does the university have DPDPA obligations for student data?)
- Actions: Activate performance monitoring immediately; investigate and formally document the lecturer concerns as incidents; schedule a 30-day governance review

---

## COMPREHENSION CHECK (10 minutes)

**Check 1:** "Name the five stages of the AI governance lifecycle in order. What is the key governance output of the Plan stage?"
*Expected:* Plan, Build, Deploy, Operate, Review. Plan output: AI deployment brief with risk register, data governance assessment, governance control design, and accountability chain.

**Check 2:** "What is the governance cycle's relationship to the NIST AI RMF's four functions?"
*Expected:* The governance cycle implements GOVERN (Plan prerequisites), MAP (risk register in Plan), MEASURE (validation in Build + monitoring in Operate), MANAGE (Deploy + Operate + Review).

**Check 3:** "A company deploys an AI system that works well for 8 months, then begins producing wrong outputs. Investigation reveals the model has drifted. At which stage of the lifecycle did governance fail, and what specific governance activity would have detected this earlier?"
*Expected:* Operate stage failure. Specific activity: continuous performance monitoring with drift detection alerts set at threshold levels.

---

## SESSION CLOSE AND BRIDGE

> *"You now have the operating model: the governance lifecycle that turns a risk-aware, data-governed AI system into a continuously accountable one. In Session 7, we bring in the external dimension — the regulatory environment. India's AI governance landscape is developing fast, and the governance lifecycle you've learned is precisely the structure that regulatory compliance requires. DPDPA, RBI, SEBI — they all ask variants of the same question: 'Show us how you govern your AI through its lifecycle.' Now you know the answer."*

---

## TRAINER NOTES

**Q: "How often should the Review stage run?"**
A: At minimum annually for any production AI system. More frequently for: high-stakes AI (medical, financial, judicial) — quarterly or after any significant performance anomaly; AI in rapidly changing regulatory environments — as needed when regulations change; AI with known drift risks — per the monitoring triggers established at Deploy.

**Q: "Is the governance cycle the same as a software development lifecycle (SDLC)?"**
A: Related but not identical. An SDLC manages the technical development of software. The governance lifecycle manages the accountability and oversight of AI systems — it wraps around the SDLC. An AI system can complete multiple technical development sprints within a single governance cycle stage (Build). The governance cycle operates at a higher level of abstraction.

**Founder facilitation note:** This session introduces the Governance Cycle directly from Quintuple's platform architecture. Wherever possible, the founder should anchor this session or at minimum be present for Block 7. The live system walkthrough in Tier 2 is built on this conceptual foundation — students who meet the founder here are primed for the Tier 2 production system experience.

> **Document status:** v1.0 LOCKED | **Session:** 6 of 10
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-S06_AI-Governance-Lifecycle.md`
