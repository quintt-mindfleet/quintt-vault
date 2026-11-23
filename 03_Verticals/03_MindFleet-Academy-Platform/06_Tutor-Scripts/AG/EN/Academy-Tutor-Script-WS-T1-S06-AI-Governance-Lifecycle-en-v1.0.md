---
title: WS-T1-S06 — How AI Moves from Idea to Production — Tutor Script
lesson_id: WS-T1-S06
tier: 1
sequence: 6
language: en
version: v1.0
status: approved
tutor_style: conversational
source_content: Supabase lessons table (module_id: be67feac-8b76-48ce-8488-41bd40e2b5b2, sequence: 6)
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/06_Delivery-Toolkit/Tier1/WS-T1-S06_AI-Governance-Lifecycle.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
target_tool: Edge-TTS
recommended_voice: en-IN-NeerjaNeural (Female) / en-IN-PrabhatNeural (Male)
---


# Tutor Script — WS-T1-S06: How A I Moves from Idea to Production

> **What this script does:** Voice tutor teaching Session 6 — the five-stage A I governance lifecycle (Plan, Build, Deploy, Operate, Review) and the N I S T A I RMF introduction.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points.

---

## MAIN SCRIPT

### Opening — The Deployment That Never Had a Plan

Let me start with a story. A well-known Indian bank's A I chatbot was deployed to handle customer service inquiries. Within three weeks of launch, a video went viral: a customer asking the chatbot about loan interest rates, and the chatbot providing rates that were 4% lower than the bank's actual rates — and telling the customer these rates were "guaranteed." Thousands of customers contacted branches expecting those rates.

The problem wasn't that the A I was technically broken. The problem was that the deployment had no governance architecture: no risk assessment before launch, no testing for financial accuracy, no human oversight mechanism to catch wrong information before it reached customers, and no incident response protocol when the problem was identified.

In other words: the team built the A I and deployed it. They skipped the governance stages that exist to prevent exactly this outcome.

[BRANCH: "Why is governance a lifecycle, not just a checklist before deployment?"]
→ Alternative 1: Analogy

### The Governance Lifecycle Concept

The single most common governance failure in enterprise A I is treating governance as a pre-deployment checklist — a set of approvals that, once obtained, means the A I is "governed forever." This is wrong, and it leads predictably to the kind of failure in the opening story.

A I systems change over time. The data they process changes. The regulatory environment changes. The business context changes. The users' behaviour changes. A governance architecture designed once and never revisited will be inadequate within 12 to 18 months of any meaningful A I deployment.

Governance is a lifecycle — a continuous operating discipline that accompanies the A I system from the moment it's conceived to the moment it's decommissioned. Five stages:

**Plan → Build → Deploy → Operate → Review**

Each stage has specific governance activities that must occur before the A I system can responsibly proceed to the next stage. The cycle is continuous — Review feeds back into the next Plan cycle. An A I system that is never reviewed is an A I system that is never governed after deployment.

### Stage 1 — Plan

Before an A I system is built, governance asks three foundational questions:

**Question 1: What problem is this A I designed to solve, and is A I the right tool for it?** Strategic clarity before investment. If the problem can be solved adequately by a simpler system, deploying A I creates unnecessary governance complexity.

**Question 2: What risks does this A I deployment create?** This is where the A I Risk Periodic Table is used. Before the system is built, risk assessment identifies the categories and severity levels of risk the deployment will face. This risk register becomes the blueprint for governance controls.

**Question 3: What data does this A I require, and is that data available in a governed form?** The Eight Pillars assessment happens here — not after deployment.

The output of a complete Plan stage is a documented A I deployment brief: purpose, risk register, data governance assessment, governance control design, human oversight structure, and accountability chain. A deployment that begins Build without this brief has no governance foundation.

When Plan is skipped — when a team jumps straight to Build because the technology is exciting and the timeline is tight — three predictable failures occur: the A I is built to optimise for the wrong metric; governance controls are retrofitted when risks materialise; and accountability is unclear when something goes wrong.

### Stage 2 — Build

Build is where the A I system is technically created — the model is trained, the data pipeline is constructed, the system architecture is assembled. Governance at Build ensures the technical construction follows the governance blueprint established in Plan.

Three governance activities at Build:

**Data governance implementation** — the Eight Pillars must be in place for the data used during Build. A model trained on ungoverned data is ungoverned at its core.

**Model validation** — before the model is declared ready for deployment, it must be validated against: its intended performance standards, the data distribution of the target deployment environment, fairness metrics across relevant demographic groups, and explainability requirements.

**Security review** — the A I system is reviewed for Technology Risks identified in the Plan stage.

The governance gate at the end of Build is a deployment approval — a documented decision by a named authority that the system has been built to the standards required by the Plan stage.

When Build governance is weak — particularly when model validation is inadequate — the most common failure is silent data drift: the model was validated on training data but not on representative production data. The failure is invisible at Build and appears weeks or months into Operate.

### Stage 3 — Deploy

Deploy is the controlled transition from development to production. Three governance requirements:

**Staged rollout** — production A I systems should not go from zero to full deployment in one step. A staged rollout — starting with a small percentage of traffic or a controlled user group — allows the governance team to verify the system behaves in production as it did in validation.

**Kill switch confirmation** — before full deployment, the kill switch must be tested and confirmed working. If the system needs to be stopped in an emergency, the ability to stop it must exist and must work.

**Monitoring activation** — performance monitoring and audit logging systems must be active before the A I system goes live.

[BRANCH: "What exactly is a kill switch? How does it work?"]
→ Alternative 2: ELI5

### Stage 4 — Operate

Operate is where most governance frameworks are weakest — because it's not a moment but an ongoing state. The A I system is running. Every day, it processes data, makes decisions, produces outputs.

Three Operate governance activities:

**Performance monitoring** — key metrics tracked continuously: model accuracy, drift signals, anomalous output patterns. When performance degrades below threshold, an alert triggers.

**Human oversight** — for consequential decisions, humans in the oversight loop exercise genuine review, not oversight theatre. Exceptions — decisions outside the A I's validated parameters — are escalated to human review automatically.

**Incident management** — when the A I produces a harmful output, the incident response protocol is activated: contain, assess, remediate, document, report.

Without Operate governance, model drift is inevitable and undetected. The A I's performance degrades gradually — a percentage point at a time — until the degradation is large enough to cause a noticeable failure. By then, months of sub-standard decisions have occurred.

### Stage 5 — Review

Review is the formal, periodic assessment of the A I system's governance — conducted against the original governance design from Plan, updated with everything learned during Operate.

Review answers five questions: Is the A I still solving the problem it was designed to solve? Is the A I still performing within its validated parameters? Has the regulatory environment changed? Have the data governance pillars been maintained? What improvements should be made?

Review feeds directly back into the next Plan cycle. An A I system that is reviewed triggers a new Plan — whether that's a model retraining, a governance control upgrade, or a decision to decommission.

Decommissioning is part of the Review stage that's almost always overlooked. A I systems are retired from production in a documented, staged process. Training data is handled per retention policies. Audit logs are retained. An A I system simply "turned off" without a governance decommissioning process leaves a gap in the audit trail.

### N I S T A I RMF — Brief Introduction

The Quintuple Governance Cycle is MindFleet Academy's operational framework. The N I S T A I Risk Management Framework — published by the US National Institute of Standards and Technology — is the most widely used international reference for A I governance. They're not the same framework, but they solve the same problem.

N I S T A I RMF has four functions:

**GOVERN** — establishes organisational policies, accountability structures, and culture. Equivalent to Plan stage governance prerequisites.

**MAP** — identifies and classifies A I risks specific to each deployment. Analogous to the risk register activity in Plan.

**MEASURE** — quantifies the identified risks — likelihood, impact, response thresholds. Spans Build and Operate.

**MANAGE** — implements risk treatments, monitors effectiveness, maintains governance over time. Equivalent to Deploy + Operate + Review.

If someone asks you *"Is your A I governance framework N I S T-aligned?"* — you can now say: *"Yes. Our five-stage governance cycle implements the GOVERN, MAP, MEASURE, and MANAGE functions of the N I S T A I RMF."*

[BRANCH: "How does N I S T relate to what we've already learned? Can you show me the mapping?"]
→ Alternative 3: Examples

### Closing — What to Think About Before Session 7

You now have the operating model: the governance lifecycle that turns a risk-aware, data-governed A I system into a continuously accountable one. In Session 7, you bring in the external dimension — the regulatory environment. India's A I governance landscape is developing fast, and the governance lifecycle you've learned is precisely the structure that regulatory compliance requires.

Three questions for your comprehension:

1. Name the five stages of the A I governance lifecycle in order. What is the key governance output of the Plan stage?
2. What is the governance cycle's relationship to the N I S T A I RMF's four functions?
3. A company deploys an A I system that works well for 8 months, then begins producing wrong outputs. Investigation reveals the model has drifted. At which stage did governance fail, and what specific activity would have detected this earlier?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "Why is governance a lifecycle, not just a checklist before deployment?"
> **Purpose:** Explain continuous governance using a car maintenance analogy.
> **Duration:** ~2 min

Think of governance like car maintenance.

A pre-deployment checklist is like the initial quality inspection when you buy a new car. The car is certified safe. It passes all tests. You drive it home.

But a car that's never serviced — never checked after the initial inspection — will develop problems. The oil degrades. The tires wear down. The brake pads thin out. None of these are because the car was defective when it was new. They're because the car is a living system that changes over time, and maintenance is a continuous discipline, not a one-time event.

A I systems are the same. A model that was validated perfectly at deployment can drift. The data it processes changes. The business context shifts. New regulations come into force. The users' behaviour adapts. Without continuous governance — monitoring, reviewing, updating — the system degrades silently.

A car that gets an annual service doesn't just check the engine. It checks the brakes, the suspension, the fluids, the tires. Similarly, the Review stage of the governance lifecycle doesn't just check the model. It checks the data governance, the regulatory compliance, the human oversight, the operational processes — everything that keeps the A I system trustworthy over time.

That's why governance is a lifecycle, not a checklist. The initial inspection gets the car on the road. The ongoing maintenance keeps it there.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "What exactly is a kill switch? How does it work?"
> **Purpose:** Explain the kill switch concept in simplest terms.
> **Duration:** ~2 min

A kill switch is exactly what it sounds like — a button that turns the A I off.

Think of it like the emergency stop button on a factory machine. If something goes wrong — the machine is about to hurt someone, it's producing defective products, it's operating dangerously — you press the red button and it stops instantly.

For an A I system, the kill switch does the same thing. If the A I starts producing harmful outputs, giving dangerous advice, or behaving in unexpected ways, the kill switch immediately halts the A I's operation. No A I decisions are made. No actions are taken. The system is offline until the problem is investigated and fixed.

Here's why it matters. Imagine an A I system that's been approving loan applications. If it suddenly starts approving applications it shouldn't — maybe because of a data drift, a model error, or an adversarial attack — you need to stop it. Not gradually. Not after the next review cycle. Immediately. Every hour the A I keeps running with the problem, it's making more wrong decisions that affect more people.

The kill switch isn't about whether the A I is good or bad. It's about whether you can stop it when you need to. A governance architecture without a tested, confirmed kill switch is like driving a car with no brakes. You might be fine most of the time. But when something goes wrong, you have no way to stop.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "How does N I S T relate to what we've already learned? Can you show me the mapping?"
> **Purpose:** Concrete mapping between N I S T A I RMF and the Quintuple Governance Cycle.
> **Duration:** ~2 min

Here's how the N I S T A I RMF's four functions map to the five-stage governance cycle you've learned:

**N I S T GOVERN → Plan Stage**
GOVERN establishes the organisation's policies, accountability structures, and culture. In the governance cycle, this is the Plan stage's first activity: defining the purpose, assigning accountability, and establishing the governance prerequisites. If you've written an A I deployment brief with an accountability chain, you've done GOVERN.

**N I S T MAP → Plan Stage (Risk Register)**
MAP identifies and classifies A I risks. In the governance cycle, this is the Plan stage's risk assessment activity — using the A I Risk Periodic Table to produce a risk register. If you've classified risks across the eight categories and assigned severity levels, you've done MAP.

**N I S T MEASURE → Build Stage + Operate Stage**
MEASURE quantifies the identified risks. In the governance cycle, this spans two stages: model validation at Build (measuring accuracy, fairness, explainability against standards) and performance monitoring at Operate (tracking drift signals, anomalous outputs, metric degradation). If you've validated a model before deployment and set up continuous monitoring after, you've done MEASURE.

**N I S T MANAGE → Deploy Stage + Operate Stage + Review Stage**
MANAGE implements risk treatments, monitors effectiveness, and maintains governance over time. In the governance cycle, this is the full post-Build pipeline: the go/no-go deployment decision, the continuous monitoring and incident response, and the periodic review that feeds back into the next Plan cycle. If you've deployed with a kill switch, monitored performance, and conducted a governance review, you've done MANAGE.

Here's a concrete example. A bank deploys an A I credit scoring system:

- **GOVERN:** The bank's board approves an A I governance policy, assigns accountability to the C T O, and establishes a risk committee. (Plan stage)
- **MAP:** The bank produces a risk register identifying 15 risks across categories 2, 3, 4, and 6, with severity levels. (Plan stage)
- **MEASURE:** The bank validates the model on representative production data, tests for fairness across demographic groups, and sets up drift detection thresholds. (Build + Operate)
- **MANAGE:** The bank deploys with a staged rollout, activates monitoring, responds to an incident when accuracy drops 5%, and conducts a quarterly governance review. (Deploy + Operate + Review)

The bank is N I S T-aligned — not because it read the N I S T document, but because it implemented the same governance discipline the N I S T framework describes.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Why is governance a lifecycle, not just a checklist before deployment?" | After Opening — before "Governance Lifecycle Concept" | Alt 1: Analogy |
| 2 | "What exactly is a kill switch? How does it work?" | After Stage 3 (Deploy) — before Stage 4 | Alt 2: ELI5 |
| 3 | "How does N I S T relate to what we've already learned? Can you show me the mapping?" | After N I S T intro — before Closing | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Initial draft | Arena Agent |
