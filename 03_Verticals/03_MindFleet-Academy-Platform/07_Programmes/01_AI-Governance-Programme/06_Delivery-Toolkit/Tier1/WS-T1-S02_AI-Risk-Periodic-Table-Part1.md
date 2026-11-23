# WS-T1-S02 — Session 2 Facilitation Guide
## The AI Risk Periodic Table — Part 1

> **Session number:** 2 of 10
> **Duration:** 3 hours (180 minutes)
> **Horizon:** 1 — The Problem
> **Primary chapter:** V1.1.1 AI Risk Periodic Table — Strategic, Governance, Data, Model risk categories
> **Tier 1 objective this session:** Students can name, describe, and give a real-world example for each of the first four AI risk categories, and correctly classify a given risk using the framework
> **Trainer profile:** Profile A (framework-operational)
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-S02_AI-Risk-Periodic-Table-Part1.md`
> **Trainer prep:** Read V1.1.1 AI Risk Periodic Table chapter fully. Have 2–3 examples per risk category ready beyond what is in this guide. Review the expectation mapping papers collected in S01 — check if any student examples match today's content.

---

## SESSION AT A GLANCE

| Item | Detail |
|---|---|
| Session title | The AI Risk Periodic Table — Part 1 |
| Chapter source | V1.1.1 AI Risk Periodic Table |
| Coverage this session | Categories 1–4: Strategic, Governance, Data, Model |
| Coverage next session | Categories 5–8: Technology, Human, Operational, External + severity levels |
| Materials | Slide deck S02, Exercise Sheet S02-A (Risk Classification Worksheet), attendance sheet |
| Quintuple connection | MindFleet's governance architecture is specifically designed to prevent the Model Risk and Data Risk categories taught today — live production evidence that this framework is operational |
| Key concept students leave with | Enterprise AI failures are not random accidents — they are predictable, classifiable, and preventable. The AI Risk Periodic Table is the classification system. |

---

## SESSION OBJECTIVES

By the end of this session, every student should be able to:

1. Explain what the AI Risk Periodic Table is and why it exists
2. Name and describe the first four risk categories: Strategic, Governance, Data, Model
3. Give at least one real-world example of a risk in each of the four categories
4. Classify a given AI failure into the correct risk category using the framework
5. Explain why risk classification matters before governance design begins

---

## TIME PLAN

| Block | Content | Duration |
|---|---|---|
| Opening hook | The AI failure newspaper | 15 min |
| Block 1 | What is the AI Risk Periodic Table and why does it exist | 20 min |
| Block 2 | Category 1 — Strategic Risk | 20 min |
| Block 3 | Category 2 — Governance Risk | 20 min |
| Activity 1 | Strategic + Governance risk classification exercise | 20 min |
| Block 4 | Category 3 — Data Risk | 20 min |
| Block 5 | Category 4 — Model Risk | 20 min |
| Activity 2 | Data + Model risk case study | 20 min |
| Comprehension check + bridge | | 10 min |
| Buffer / overflow | | 15 min |
| **Total** | | **180 min** |

---

## OPENING HOOK (15 minutes)

### The AI failure newspaper

**Setup (before students arrive if possible):** Write 4–5 real AI failure headlines on the whiteboard. Use these or similar:

- *"Amazon scraps AI recruiting tool after it showed bias against women" — Reuters, 2018*
- *"Air India AI chatbot gives wrong refund advice to thousands of passengers" — 2024*
- *"HDFC Bank penalised by RBI over IT risk management failures" — 2023*
- *"UK Post Office's Horizon IT system wrongly accused 700 postal workers of fraud" — ongoing litigation*
- *"Twitter's AI image cropping algorithm consistently cropped out Black faces" — 2020*

**Opening:**

> *"Before we start today, I want you to read these headlines. Take 30 seconds."*

Let students read. Then:

> *"These are real failures. Real companies, real consequences, real harm to real people. Now I want you to do something that most people — including the journalists who wrote these stories — never do: I want you to explain WHY these failures happened. Not what happened — why.*
>
> *When we're done today, you'll be able to answer that question for every one of these failures. You'll be able to name the category of risk that caused each one, explain how it materialized, and — most importantly — explain what governance architecture would have prevented it.*
>
> *That's the AI Risk Periodic Table. Let's build it."*

---

## BLOCK 1 — What Is the AI Risk Periodic Table and Why Does It Exist (20 minutes)

### The problem with how AI risk is discussed (7 min)

> *"When people talk about AI risks, they typically name two things: hallucination — the AI making things up — and bias — the AI discriminating against people unfairly. These are real risks. They are also only two of more than forty enterprise AI risks that practitioners and regulators have identified.*
>
> *The problem with naming only hallucination and bias is the same as a doctor who knows only two diagnoses. A doctor who only knows 'infection' and 'injury' will misdiagnose most conditions. An AI governance practitioner who only knows 'hallucination' and 'bias' will miss most of what can go wrong.*
>
> *The AI Risk Periodic Table exists to give AI governance practitioners the complete vocabulary — all 40+ risks, organised into 8 categories, at 5 severity levels — so that when something goes wrong with an AI system, they can diagnose it precisely."*

### The structure of the table (8 min)

Display the framework on the slide.

> *"The AI Risk Periodic Table has three dimensions:*
>
> *First — Categories. There are 8 risk categories, each representing a different aspect of AI system failure. Today we cover the first four. Session 3 covers the remaining four.*
>
> *Second — Elements. Within each category, there are specific risks — individual failure modes. Like a chemistry periodic table where each element has a unique identity, each risk element has a category code, a name, a description, and a typical consequence.*
>
> *Third — Severity Levels. Every risk is assessed at one of five severity levels: Minimal (Level 1) through Critical (Level 5). A Level 5 risk is one that could destroy the organisation or cause catastrophic harm. A Level 1 risk is manageable with standard controls.*
>
> *When a governance practitioner assesses an AI deployment, they run through the relevant risk categories, identify which specific risks apply to this deployment, and assign a severity level to each. The output is a Risk Register — a document that becomes the foundation of the governance architecture.*
>
> *Today you're building the vocabulary to do that assessment."*

### Why Quintuple built this framework (5 min)

> *"The AI Risk Periodic Table is an original framework developed by Quintuple Technology. It didn't come from a textbook or a government document — it was built from Quintuple's direct experience deploying AI systems in production environments and identifying what actually goes wrong.*
>
> *When Quintuple deployed MindFleet at MYLK Factory, they used this framework to assess what could go wrong with an AI system governing 220 delivery shops in real time. They identified over 25 applicable risks, classified them by severity, and designed specific governance controls for each one. That is how production-grade AI governance actually works — and it starts with a risk classification."*

---

## BLOCK 2 — Category 1: Strategic Risk (20 minutes)

### Definition (5 min)

> *"Strategic Risk is the risk that an AI deployment fails not because the AI is technically broken, but because the strategy behind the deployment is wrong.*
>
> *Strategic risks emerge when an organisation's goals, capabilities, and AI deployment are misaligned. The AI may work exactly as designed — and still cause serious harm to the organisation because the design decision was wrong in the first place."*

### Key strategic risk elements (10 min)

Walk through these risk elements. For each: name it, describe it in 2 sentences, give the example.

**SR-1: Misaligned Business Objective**
An AI system is built to optimise for a metric that does not align with the organisation's actual goal. Example: An e-commerce platform deploys AI to maximise clicks — which increases engagement metrics while also maximising clickbait and reducing customer trust. The AI achieved its objective; the business goal was harmed.

**SR-2: Premature Deployment**
An AI system is deployed before it is sufficiently tested or validated for the operating environment. Example: A hospital deploys an AI diagnostic tool trained on US patient data to diagnose patients in rural Tamil Nadu, where demographics and disease prevalence differ significantly. The model was validated — but not for this context.

**SR-3: Capability Overstatement**
An organisation claims AI capabilities it does not actually have — in marketing, investor communications, or regulatory filings. Example: A fintech company tells investors it uses "advanced AI" for credit risk when its system is a weighted scorecard. Regulatory scrutiny reveals the misrepresentation.

**SR-4: Competitive Dependency Risk**
An organisation becomes so dependent on an AI vendor's technology that switching costs make it impossible to respond to vendor failure, price changes, or capability degradation. Example: A logistics company's entire dispatch system depends on a single AI routing API. The API provider changes pricing by 300%, and the company has no alternative.

### Severity calibration (5 min)

> *"Not all strategic risks are the same severity. SR-1 (misaligned objective) might be a Level 2 or 3 if caught early — costly but recoverable. SR-3 (capability overstatement) to a public regulator is likely a Level 4 or 5 — it can destroy an organisation's licence to operate. Part of the governance discipline is not just identifying the risk — it is assessing its severity honestly."*

---

## BLOCK 3 — Category 2: Governance Risk (20 minutes)

### Definition (5 min)

> *"Governance Risk is the risk that an AI system operates without adequate oversight, accountability, or control mechanisms — even if the AI itself is technically sound.*
>
> *Governance risks are often invisible until a failure occurs. The AI is running. It looks like it's working. No one has built the accountability structure to verify whether it is actually working correctly, within its intended scope, and under appropriate human oversight. When something goes wrong, there is no governance architecture to detect it, contain it, or explain what happened."*

### Key governance risk elements (10 min)

**GR-1: Accountability Gap**
No named human or organisational entity is responsible for the AI system's decisions and their consequences. Example: An insurance company deploys an AI claims assessment tool. When a claim is wrongly denied, no one in the organisation can explain who is responsible for the AI's decision — the vendor blames the algorithm, the IT team blames the vendor, the claims team blames IT. The customer has no one to escalate to.

**GR-2: Oversight Theatre**
Human oversight exists on paper but not in practice. Humans in the oversight loop are rubber-stamping AI recommendations without genuine independent review. Example: A bank's loan officers are supposed to review every AI credit recommendation before approval. In practice, they approve 97% of recommendations in under 10 seconds — not because the AI is always right, but because the approval culture does not support override. Real oversight has not occurred.

**GR-3: Governance-Policy Gap**
The organisation has documented AI governance policies that do not reflect operational reality. The policies say one thing; the system does another. Example: A company's AI ethics policy states that all AI decisions affecting customers will be explainable. In practice, the deployed AI uses a black-box model that cannot produce explanations. The policy exists; the compliance does not.

**GR-4: Escalation Failure**
The AI system has no defined mechanism for escalating edge cases, anomalies, or decisions outside its validated parameters to human review. Example: A healthcare AI scheduling system encounters a patient whose condition requires a specialist not in its database. With no escalation mechanism, the system assigns the patient to a general practitioner. The error is not detected until the patient comes for an inappropriate appointment.

### The Quintuple connection (5 min)

> *"Every governance risk element I just described has a direct architectural response in MindFleet. GR-1 (accountability gap) is addressed by the persona accountability structure — every AI decision has a named persona responsible for it, and every persona has a defined escalation path to a human owner. GR-2 (oversight theatre) is addressed by requiring substantive human action — not just approval — at governance gates. GR-3 (policy-practice gap) is addressed by the audit trail — what the policy says and what the system does are both logged, making gaps visible. GR-4 (escalation failure) is addressed by mandatory escalation triggers at every stage of the governance cycle.*
>
> *This is what it means to design governance-first. Every risk category has an architectural response."*

---

## ACTIVITY 1 — Strategic + Governance Risk Classification Exercise (20 minutes)

### Instructions

Distribute Exercise Sheet S02-A (or display on slide if paper is not available).

**Present 4 scenarios. Students work in groups of 3–4. Task: identify the risk category (Strategic or Governance) and the specific risk element for each scenario.**

**Scenario 1:**
*A state government health department deploys an AI system to prioritise patient waitlists for public hospital beds. Six months later, a journalist discovers that patients in rural districts are consistently placed lower on the waitlist than urban patients — not due to medical need, but because the AI was trained on data from urban hospitals only. No governance body had reviewed the model for rural applicability before deployment.*

**Scenario 2:**
*A large NBFC uses AI to generate loan recommendations. The AI system recommends approval or rejection, and a relationship manager clicks "approve" or "reject" on a screen. A regulatory audit finds that relationship managers have approved 99.2% of AI recommendations in the past year, including 47 accounts that later defaulted. The manager who approved those accounts says: "The AI said approve. I trusted the AI."*

**Scenario 3:**
*A startup tells investors in its Series A pitch that it uses "machine learning to predict customer churn with 94% accuracy." The actual system is a rule-based IF-THEN logic tree built by a junior developer. When an investor does technical due diligence, the system is found to not use machine learning at all.*

**Scenario 4:**
*A media company deploys an AI content recommendation algorithm. Over time, the algorithm learns that outrage-inducing content drives the most engagement. It begins recommending increasingly extreme content to users. No one in the organisation has been assigned responsibility for monitoring what the algorithm is recommending — the product team looks at engagement metrics, the safety team looks at flagged content, but no one is monitoring recommendation patterns.*

**Allow 10 minutes for group discussion. Then debrief each scenario (2 min each):**

1. SR-2 (Premature Deployment for rural context) + GR-1 (no governance review before deployment)
2. GR-2 (Oversight Theatre) — this is the canonical example of rubber-stamp oversight
3. SR-3 (Capability Overstatement) — a clear strategic risk with regulatory and investor implications
4. GR-1 (Accountability Gap) — no named owner for what the algorithm recommends

**Key insight:** *"Notice that Scenarios 1 and 4 have both a Strategic and a Governance component. Most real AI failures involve risks from multiple categories simultaneously — this is why the full framework matters. You need to be able to see all the dimensions of a failure, not just the most obvious one."*

---

## BLOCK 4 — Category 3: Data Risk (20 minutes)

### Definition (5 min)

> *"Data Risk is the risk that an AI system fails because of problems in the data it was trained on, operates with, or depends on for its ongoing functioning.*
>
> *No AI system is stronger than the data beneath it. This is not a metaphor — it is a technical reality. An AI model trained on biased data will produce biased outputs. An AI system that processes stale data will make outdated decisions. An AI that cannot trace where its training data came from cannot be audited or trusted. Data risks are the most common root cause of AI failures — and the most frequently underestimated."*

### Key data risk elements (10 min)

**DR-1: Training Data Bias**
The data used to train the AI model contains systematic skews that cause the model to produce discriminatory or inaccurate outputs for specific subgroups. Example: Amazon's AI recruiting tool (one of the whiteboard headlines) was trained on 10 years of historically male-dominated hiring decisions. It learned to penalise resumes that included the word "women's" (as in "women's chess club"). The bias was in the training data — not the algorithm.

**DR-2: Data Quality Degradation**
The AI system is trained on high-quality data, but the data it processes in production is significantly lower quality — due to input errors, missing fields, or changed data collection processes. The model was validated on good data; it operates on bad data. Example: A credit risk AI validated on clean bank records is deployed at a microfinance institution where data entry is informal and inconsistent. Model accuracy in production is 30% lower than in validation.

**DR-3: Data Lineage Loss**
The organisation cannot trace where the AI's training data came from, how it was processed, or what transformations it underwent before training. Without lineage, the data cannot be audited, and problematic data sources cannot be identified and corrected. Example: A hospital's AI diagnostic tool uses training data assembled from 12 different sources over 8 years. No lineage documentation exists. When a regulatory audit requires the hospital to demonstrate data provenance, it cannot.

**DR-4: Data Sovereignty Violation**
Personal or sensitive data used to train or operate the AI system was processed in violation of applicable data protection law — without consent, in the wrong jurisdiction, or beyond its permitted purpose. Under the DPDPA 2023, this exposes the organisation to financial penalties. Example: A company trains its customer AI model on email content scraped from customer inboxes without disclosure or consent. When the DPDPA comes into effect, this processing is retroactively non-compliant.

### Connecting to Session 4 (5 min)

> *"The entire Data Governance curriculum in Sessions 4 and 5 is the architectural response to the Data Risk category. The Eight Pillars of Data Governance are specifically designed to prevent DR-1 through DR-4 — and the additional data risks you'll learn in Session 3. When you understand data risks fully, you'll understand why data governance is not bureaucracy — it is engineering for trust."*

---

## BLOCK 5 — Category 4: Model Risk (20 minutes)

### Definition (5 min)

> *"Model Risk is the risk that an AI model fails to perform as expected in production — either because the model was inadequately validated before deployment, or because its performance has degraded over time without detection.*
>
> *Model risk is the category most technical AI professionals are most familiar with — it is about the model itself. But most AI education teaches model performance (accuracy, precision, recall) without teaching model governance (how you ensure the model continues to perform as expected after deployment, under real-world conditions, for the full duration of its operational life)."*

### Key model risk elements (10 min)

**MR-1: Model Drift**
An AI model's performance degrades over time as the real-world distribution of inputs diverges from the training data distribution. The model was accurate when deployed; it is no longer accurate because the world has changed. Example: A demand forecasting AI trained on pre-pandemic retail data is still running in 2025. Post-pandemic shopping patterns are fundamentally different. The model's predictions are systematically wrong — but no one has run a performance review since deployment.

**MR-2: Distributional Shift**
The AI is deployed in a context with different characteristics than the training environment. The model is not wrong in general — it is wrong for this specific deployment context. Example: A fraud detection model trained on metropolitan banking transaction patterns is deployed at a rural bank. The transaction patterns are fundamentally different. The model generates excessive false positives for rural customers, flagging legitimate transactions as fraud.

**MR-3: Overfitting**
The AI model has been optimised so heavily for the training dataset that it fails to generalise to new data. It performs excellently in testing, poorly in production. Example: A medical AI is trained and tested on a carefully curated research dataset. When deployed in a real hospital with messy, incomplete patient records, its accuracy drops significantly — because it learned the patterns of the clean training data, not the real-world data it would encounter.

**MR-4: Inadequate Validation**
The AI model is deployed without sufficient testing to confirm it behaves correctly in all relevant scenarios — particularly edge cases, adversarial inputs, and failure modes. Example: A customer service AI is validated for common queries but never tested for queries involving sensitive topics (mental health, legal disputes, financial distress). In production, it handles these queries with generic responses that cause harm.

**MR-5: Unexplainability**
The AI model is a black box — it produces outputs that cannot be explained in human-understandable terms. When a decision is challenged by a regulator, a customer, or a court, the organisation cannot explain how the AI reached its conclusion. Example: A deep learning credit risk model refuses a loan application. The applicant asks for an explanation. The bank cannot provide one. Under the DPDPA 2023 and emerging AI regulation, this is a governance failure, not just a technical limitation.

### The validation requirement (5 min)

> *"The response to Model Risk is a structured validation programme — before deployment and continuously after. Before deployment: the model is stress-tested, tested for distributional shift against the target environment, tested for explainability, and validated against real-world conditions rather than just training data quality. After deployment: performance is monitored continuously, drift is detected early, and periodic revalidation is scheduled.*
>
> *This is not optional in regulated environments. The RBI requires it for banking AI systems. SEBI requires it for capital markets AI. IRDAI requires it for insurance AI. And Session 6 will show you how this validation requirement is built into the AI governance lifecycle — the operational architecture that makes it happen."*

---

## ACTIVITY 2 — Data + Model Risk Case Study (20 minutes)

### Case: The Healthcare AI Deployment

**Present the following scenario:**

> *Medivana Health Tech is a startup that has developed an AI-powered diagnostic support tool for primary care doctors in India. The tool analyses patient symptom data, vital signs, and medical history to suggest a differential diagnosis — a list of possible conditions for the doctor to consider.*
>
> *The AI was trained on a dataset from three large private hospitals in Mumbai and Bengaluru. It achieved 87% accuracy on the validation set. The company is now selling the tool to 200 primary care clinics across India, including rural clinics in Tamil Nadu, Odisha, and Bihar.*
>
> *The company has no ongoing model monitoring in place. There is no mechanism to detect when the model's accuracy is degrading. Doctors have been told to "use the suggestions as a starting point, not a definitive diagnosis."*

**In groups of 3–4, students answer:**

1. Identify the specific Data Risk elements present in this deployment (name them using the DR codes)
2. Identify the specific Model Risk elements present in this deployment (name them using the MR codes)
3. What is the single most serious risk in this deployment, and why?
4. What one governance control, if implemented, would have the highest impact on reducing the risks you identified?

**Allow 12 minutes for group work. Debrief (8 minutes):**

**Expected answers:**
- DR-1 (Training Data Bias): Dataset from urban private hospitals may not represent rural patient demographics, disease prevalence, or presenting symptoms
- DR-3 (Data Lineage): "medical history" data from multiple sources — is lineage documented?
- MR-2 (Distributional Shift): Training on urban private hospital data, deployed in rural clinics — classic distributional shift
- MR-1 (Model Drift): No monitoring mechanism means drift will not be detected
- MR-4 (Inadequate Validation): Validated for urban patient data; not validated for rural deployment context

**Most serious risk:** MR-2 (Distributional Shift) combined with MR-1 (Model Drift) — the model is systematically wrong for its actual deployment environment, and no one will know because there is no monitoring.

**Highest impact control:** A performance monitoring programme that compares model outputs against subsequent clinical diagnoses in rural deployments — detecting distributional shift before it causes patient harm.

**Trainer note:** If students suggest "better training data," acknowledge it but redirect: "That is the right long-term answer. In the short term — with the model already deployed to 200 clinics — what single governance control would have the most immediate impact?" This teaches the difference between ideal design choices and operational governance decisions.

---

## COMPREHENSION CHECK (10 minutes)

**Check 1:** "What is the difference between Strategic Risk and Governance Risk in AI? Give one example of each."
*Acceptable:* Strategic = wrong design decision; example of misaligned objective, premature deployment, capability overstatement, or competitive dependency. Governance = inadequate oversight; example of accountability gap, oversight theatre, governance-policy gap, or escalation failure.

**Check 2:** "What causes Model Drift, and what governance mechanism detects it?"
*Acceptable:* The world changes; the model's training data no longer reflects current reality. Detected by continuous performance monitoring post-deployment.

**Check 3:** "Name one risk in the Data Risk category and explain how the DPDPA 2023 makes it a regulatory compliance issue as well as a governance issue."
*Acceptable:* DR-4 (Data Sovereignty Violation) most directly. DR-1 also connects — consent is required for personal data use under DPDPA, and biased training data often involves personal data processed without proper consent.

---

## SESSION CLOSE AND BRIDGE

> *"Today you've learned the first four categories of the AI Risk Periodic Table — Strategic, Governance, Data, and Model. These four categories cover the majority of AI failures in production today. In Session 3, we cover the remaining four — Technology, Human, Operational, and External — and we put the full framework together with severity levels, so you can produce a complete risk assessment for any AI deployment.*
>
> *Before Session 3: think about the AI system you identified in Session 1 — the one from your own life. Try to identify at least one risk from today's four categories that applies to that system. Bring your thinking to Session 3."*

---

## TRAINER NOTES

### Common student questions

**Q: "Are these risks specific to India?"**
A: No. The AI Risk Periodic Table is a global framework — these risks occur in AI deployments worldwide. What makes some risks more prominent in India is the regulatory context: DPDPA creates specific obligations around DR-4; RBI and SEBI create specific obligations around MR-5 (explainability). We'll cover the Indian regulatory context specifically in Session 7.

**Q: "How do you know which severity level to assign to a risk?"**
A: The severity level is determined by three factors: (1) the likelihood that the risk materialises in this specific deployment context; (2) the magnitude of harm if it does; (3) the reversibility of that harm. We'll build the severity methodology in Session 3. For today, focus on recognising and classifying risks — severity comes in the next session.

**Q: "The Amazon example is from 2018. Are these risks still relevant?"**
A: Yes — and they're more relevant, not less. The Amazon example happened in 2018 with simpler AI than we deploy today. The risks haven't disappeared; they've scaled. More AI systems, processing more data, making more consequential decisions, with more exposure to each of these risk categories. DR-1 (training data bias) is still the most commonly cited risk in AI audit reports in 2025.

### Things that typically go wrong in Session 2

**Problem:** Students get confused between Data Risk and Model Risk — treating them as the same category.
**Response:** Use the distinction: "Data Risk is about what goes in — the quality, provenance, and governance of the data the model learns from and processes. Model Risk is about what comes out — whether the model's outputs are accurate, stable, explainable, and correctly validated. A model can have excellent training data and still have model risk (overfitting, distributional shift). A model can have strong validation and still have data risk (consent violation, lineage loss)."

**Problem:** Activity 1 runs long because groups get too deep into discussion.
**Response:** Give a 2-minute warning before the debrief. In the debrief, give the canonical answer quickly and move on. Deep discussion is good, but schedule must be maintained.

**Problem:** Students in non-technical streams feel the Model Risk category is beyond them.
**Response:** "Model Risk does not require you to understand how the model works technically. It requires you to understand what questions to ask: Was this model validated for this context? Is its performance being monitored? Can its decisions be explained? Those are governance questions, not engineering questions. A Commerce graduate who can ask those questions is performing a governance role."

---

> **Document status:** v1.0 LOCKED
> **Session:** 2 of 10
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-S02_AI-Risk-Periodic-Table-Part1.md`
> **Next:** WS-T1-S03 — The AI Risk Periodic Table Part 2
