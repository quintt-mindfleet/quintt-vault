# WS-T1-S08 — Session 8 Facilitation Guide
## AI Governance Around the World

> **Session number:** 8 of 10
> **Duration:** 3 hours (180 minutes)
> **Horizon:** 3 — The World and the Path
> **Primary chapters:** V2.2.2 EU AI Act (introduction) + V1.2.1 OWASP Top 10 LLM (introduction) + global landscape overview
> **Tier 1 objective this session:** Students can describe the EU AI Act's risk classification approach, name the OWASP Top 10 LLM vulnerabilities at overview level, and explain why global AI governance frameworks matter for Indian professionals
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-S08_Global-AI-Governance.md`

---

## SESSION AT A GLANCE

| Item | Detail |
|---|---|
| Session title | AI Governance Around the World |
| Materials | Slide deck S08, Exercise Sheet S08-A (Risk Classification Exercise), attendance sheet |
| Quintuple connection | MindFleet is designed to be internationally portable — any governance architecture built on the Quintuple Governance Cycle and Eight Pillars is broadly aligned with both EU AI Act requirements and NIST AI RMF. This is not coincidence — the underlying governance problem is universal, and Quintuple's architecture addresses it at that level. |
| Key concept students leave with | The world is converging on similar AI governance requirements. Understanding global frameworks — EU AI Act, NIST AI RMF, OWASP — makes Indian AI governance professionals globally employable and able to advise international clients. |

---

## SESSION OBJECTIVES

By end of session, students can:
1. Describe the EU AI Act's four risk tiers and give one example AI system for each tier
2. Name and briefly describe at least five of the OWASP Top 10 LLM vulnerabilities
3. Explain why the EU AI Act applies to Indian companies whose AI affects EU persons
4. Compare India's current AI regulatory approach to the EU's approach on one key dimension

---

## TIME PLAN

| Block | Content | Duration |
|---|---|---|
| Opening hook | The fine that crossed the ocean | 10 min |
| Block 1 | Why global frameworks matter for Indian professionals | 15 min |
| Block 2 | EU AI Act — risk classification approach | 40 min |
| Activity 1 | EU AI Act classification exercise | 20 min |
| Block 3 | OWASP Top 10 for LLM Applications | 35 min |
| Block 4 | Other global frameworks — brief orientation | 10 min |
| Activity 2 | India vs EU regulatory comparison | 15 min |
| Comprehension check + bridge | | 10 min |
| Buffer | | 25 min |
| **Total** | | **180 min** |

---

## OPENING HOOK (10 minutes)

> *"In May 2023, the Italian data protection authority temporarily banned ChatGPT in Italy — citing concerns about GDPR compliance. OpenAI, a US company, had to respond to an Italian regulator's requirements to restore service.*
>
> *This is the new reality of global AI governance: where AI is deployed, not where it is built, determines which laws apply. An Indian AI company whose system affects EU citizens is within the EU AI Act's scope. A US company whose AI processes data of Indian citizens is within DPDPA scope.*
>
> *The AI governance professional who understands only their home country's regulations is qualified to work only in their home country. The one who understands global frameworks can work anywhere — and can advise any company that operates internationally.*
>
> *Today's session gives you that global fluency."*

---

## BLOCK 1 — Why Global Frameworks Matter for Indian Professionals (15 minutes)

### Three reasons (5 min each)

**Reason 1: Indian companies export to EU markets.**
Any Indian company that sells products or services to EU customers, or processes data of EU residents, may be within the EU AI Act's scope. Indian IT services companies building AI for EU clients face EU compliance requirements on behalf of their clients. Indian product companies expanding to European markets must comply.

**Reason 2: Indian professionals work for global companies.**
Multinational companies operating in India — IBM, Accenture, Infosys clients, TCS clients — use global AI governance frameworks. An Indian professional who understands NIST AI RMF and EU AI Act requirements can contribute to global compliance programmes, not just domestic ones. This expands career scope significantly.

**Reason 3: India's own frameworks are influenced by global precedents.**
NITI Aayog's Responsible AI principles echo GDPR's principles. India's proposed AI risk classification approach mirrors the EU AI Act's structure. Understanding the global frameworks gives insight into where India's regulations are heading — which is what the Tier 2 Indian AI Policy session makes actionable.

---

## BLOCK 2 — EU AI Act: Risk Classification Approach (40 minutes)

### Why the EU AI Act is the global reference (5 min)

> *"The EU AI Act, enacted in 2024 and progressively coming into force through 2025–2026, is the world's first comprehensive AI-specific law. Unlike India's DPDPA (which is about data protection) or sector regulations (which are about specific industries), the EU AI Act is specifically about AI systems — what they are, what risks they create, and what governance they require.*
>
> *Its risk classification approach — tiering AI systems by risk level and calibrating governance requirements to that tier — is the most widely discussed AI governance framework globally. Multiple countries, including India, are developing frameworks influenced by this approach.*
>
> *Understanding the EU AI Act is not a compliance exercise for most Indian students. It is a conceptual framework that lets you understand the most sophisticated approach to AI governance currently in force anywhere."*

### The four risk tiers (25 min)

**Tier 1 — Unacceptable Risk (Prohibited):**
AI systems that create risks considered incompatible with fundamental rights are banned outright. Key examples: social scoring systems by governments (ranking citizens based on behaviour), real-time biometric surveillance in public spaces (with narrow law enforcement exceptions), AI that manipulates people's behaviour through subliminal techniques, AI that exploits vulnerabilities of specific groups.

> *"Prohibited means no deployment is permitted regardless of governance architecture quality. If your AI system falls in this tier, governance does not make it acceptable — it must be redesigned or abandoned."*

**Tier 2 — High Risk:**
AI systems that could significantly impact people's safety, health, fundamental rights, or livelihoods. These face the most extensive governance requirements.

Key high-risk categories under Annex III:
- Critical infrastructure (power, water, transport)
- Education (AI that determines access to education)
- Employment (AI used in recruitment, performance evaluation, termination decisions)
- Essential services (credit scoring, insurance risk assessment)
- Law enforcement (risk assessment, criminal investigations)
- Migration and border control
- Administration of justice

> *"Look at this list carefully. Credit scoring. Insurance assessment. Recruitment. These are the exact areas where Indian companies are deploying AI most aggressively right now. Under the EU AI Act, AI systems in these categories require: technical documentation, quality management system, human oversight capability, logging, transparency, accuracy standards, and conformity assessment before deployment. These requirements are the EU version of what the Quintuple Governance Cycle implements."*

**Tier 3 — Limited Risk:**
AI systems with specific transparency obligations — primarily chatbots and systems that generate synthetic content. Key requirement: users must be informed they are interacting with AI.

> *"The chatbot deployed by a customer service team must tell users it is an AI. An AI-generated article must be labelled. Deepfake content must be labelled. Limited risk does not mean no governance — it means specific, targeted governance requirements."*

**Tier 4 — Minimal Risk:**
AI systems with negligible risk — the vast majority of current AI applications (spam filters, AI in video games, recommendation engines where failure has limited consequence). Subject to voluntary codes of conduct but no mandatory governance requirements beyond applicable data law.

### High-risk governance requirements in depth (10 min)

> *"For Tier 2 (High Risk) AI systems, the EU AI Act requires eight governance elements. I want you to notice how they map to what you have already learned:*

| EU AI Act requirement | What you've already learned |
|---|---|
| Risk management system | AI Risk Periodic Table → Risk Register (S02–S03) |
| Data governance requirements | Eight Pillars of Data Governance (S04–S05) |
| Technical documentation | Governance Cycle Plan stage output (S06) |
| Human oversight | Governance Cycle human oversight architecture (S06) |
| Logging requirements | Pillar 8 Audit Logs (S05) |
| Accuracy and robustness | Model validation in Build stage (S06) |
| Transparency to users | DPDPA consent and disclosure architecture (S07) |
| Conformity assessment | Governance gate at Deploy stage (S06) |

> *"You have now learned the foundations of EU AI Act high-risk governance compliance — not because we taught the EU AI Act directly, but because the underlying governance requirements are universal. The governance frameworks you have learned this week are the substance that the EU AI Act requires in law."*

---

## ACTIVITY 1 — EU AI Act Classification Exercise (20 minutes)

**Six AI systems — students classify as Prohibited, High Risk, Limited Risk, or Minimal Risk:**

1. An AI system used by a hospital to diagnose cancer from medical imaging
2. A chatbot on an e-commerce website that helps users find products
3. A government AI system that scores citizens on their adherence to public health guidelines and restricts access to certain services based on the score
4. An AI system used by a recruitment company to shortlist job applications for a technology firm
5. An AI content moderation system used by a social media platform to detect harmful content
6. An AI spam filter in an email service

**Expected:**
1. High Risk (healthcare safety-critical, diagnostic AI)
2. Limited Risk (chatbot — must disclose it is AI)
3. Prohibited (social scoring by public authority)
4. High Risk (employment — recruitment screening, Annex III)
5. Context-dependent — if used by law enforcement: High Risk; if commercial content moderation: probably Limited Risk with some high-risk aspects
6. Minimal Risk (spam filter, low consequence)

**Key discussion:** System 5 shows that classification depends on context and deployment — the same technology in different hands creates different risk tiers. This is a feature of risk-based regulation, not a flaw.

---

## BLOCK 3 — OWASP Top 10 for LLM Applications (35 minutes)

### What OWASP is and why it matters (5 min)

> *"OWASP — the Open Web Application Security Project — is a non-profit foundation that publishes free, open security standards for technology systems. Its Top 10 lists — originally for web applications, now extended to LLM applications — are the practitioner standard for security risk identification worldwide.*
>
> *Most enterprise security teams use OWASP as a baseline. If your AI system has not been assessed against the OWASP Top 10 for LLM Applications, most security-conscious enterprise clients will flag this in their vendor assessment.*
>
> *We cover the OWASP Top 10 LLM at introduction level in Tier 1. Tier 2 covers it at full application depth — threat modelling, defensive architecture, red-team design. Today you get the vocabulary."*

### The ten vulnerabilities — 2 minutes each (20 min)

**LLM01 — Prompt Injection:** Malicious inputs in user messages or external content (documents, web pages) that override the AI system's intended behaviour. High severity for AI systems that take actions based on inputs.

**LLM02 — Insecure Output Handling:** The AI's output is used by downstream systems without adequate validation, allowing the AI's output to trigger unintended actions in connected systems.

**LLM03 — Training Data Poisoning:** Malicious actors contaminate the training dataset to introduce biases or backdoors into the AI model. The attack is executed before deployment and is invisible in production.

**LLM04 — Model Denial of Service:** Computationally expensive inputs deliberately exploit the AI model, causing service degradation or outages. Relevant for AI systems exposed to public inputs.

**LLM05 — Supply Chain Vulnerabilities:** Weaknesses in third-party components — pre-trained models, datasets, APIs — that the AI system depends on. The vulnerability is inherited, not created.

**LLM06 — Sensitive Information Disclosure:** The AI model reveals sensitive information from its training data in responses — a privacy and security failure. AI models can "memorise" and inadvertently reproduce training data.

**LLM07 — Insecure Plugin Design:** Plugins and tool integrations added to AI systems without adequate security controls create attack surfaces. Each new plugin extends the system's exposure.

**LLM08 — Excessive Agency:** AI agents are given more authority, access, or capability than necessary, allowing unintended or harmful actions when the system misbehaves. Directly connected to the HR-4 (Automation Complacency) and GR-4 (Escalation Failure) risks students already know.

**LLM09 — Overreliance:** Users rely on AI outputs without appropriate verification, leading to errors propagating unchecked through decisions, documents, or actions. The human dimension of LLM risk.

**LLM10 — Model Theft:** AI models are extracted through carefully crafted query patterns, allowing competitors to replicate the model's behaviour without access to the training data or architecture.

### Connecting OWASP to the risk register (10 min)

> *"Look at the OWASP Top 10 and your AI Risk Periodic Table. Notice where they connect:*
> *LLM01 (Prompt Injection) and LLM08 (Excessive Agency) are Technology Risk elements.*
> *LLM03 (Training Data Poisoning) is a Data Risk element.*
> *LLM09 (Overreliance) is a Human Risk element.*
> *LLM05 (Supply Chain) is an Operational Risk element.*
>
> *OWASP's Top 10 is not a separate risk framework — it is a security-specialised view of risks that your Periodic Table already covers. The governance response to OWASP vulnerabilities comes from the same governance architecture you've been building this week: data governance, lifecycle controls, access control, audit logs, and human oversight."*

---

## BLOCK 4 — Other Global Frameworks: Brief Orientation (10 minutes)

Three frameworks students should know by name and one-sentence description:

**NIST AI RMF (US):** The US National Institute of Standards and Technology's voluntary framework for AI risk management — four functions: GOVERN, MAP, MEASURE, MANAGE. Widely adopted by enterprises globally as a baseline. Covered in introduction in S06 and in full depth in Tier 2.

**ISO/IEC 42001 (International):** The international standard for AI management systems — analogous to ISO 9001 for quality. Provides a certifiable management system framework for organisations that want a verified AI governance posture.

**UNESCO Recommendation on AI Ethics (Global):** A non-binding recommendation adopted by UNESCO's 193 member states — the most globally representative AI ethics guidance document available. Focuses on human rights, inclusion, environmental sustainability, and multiculturalism in AI development.

> *"You do not need to know these in depth for Tier 1. What you need to know is that they exist, that they represent different aspects of AI governance (risk management, management systems, ethics), and that your governance architecture built on the Quintuple Governance Cycle and Eight Pillars is broadly consistent with all of them."*

---

## ACTIVITY 2 — India vs EU Regulatory Comparison (15 minutes)

**Students discuss in groups and present one comparison:**

"Choose one dimension on which India's current AI regulatory approach and the EU AI Act's approach differ significantly. Explain the difference, why it exists, and which approach you think is better suited for India's context — and why."

Possible dimensions:
- Risk classification (India: not yet enacted; EU: tiered by risk)
- Enforcement (India: DPDPA Board + sector regulators; EU: national competent authorities + AI Office)
- Prohibited categories (India: no specific prohibitions yet; EU: explicit prohibitions)
- Scope (India: DPDPA cross-sectoral + sector regs; EU: unified AI Act)

**No single correct answer.** The point is to develop the ability to compare regulatory approaches analytically, not to advocate for one over the other.

---

## COMPREHENSION CHECK (10 minutes)

**Check 1:** "A recruitment company uses AI to screen job applications. Under the EU AI Act, what tier does this fall into, and what does that mean for the governance requirements?"
*Expected:* High Risk (Annex III, employment category). Requires: risk management system, data governance, technical documentation, human oversight, logging, accuracy standards, transparency, conformity assessment.

**Check 2:** "What is the difference between LLM01 (Prompt Injection) and LLM08 (Excessive Agency)? Why is Excessive Agency particularly dangerous in agentic AI deployments?"
*Expected:* Prompt injection is an attack through malicious inputs. Excessive agency is a design vulnerability where the AI has more capability/authority than necessary. In agentic deployments with tool access, excessive agency allows the AI to take unintended real-world actions.

**Check 3:** "An Indian IT company is building an AI-powered credit assessment system for a European bank. Does the EU AI Act apply to the Indian company? Why or why not?"
*Expected:* Yes. The EU AI Act applies to providers placing AI on the EU market regardless of where they are based. The Indian company is building AI that will operate in the EU and affect EU persons — it is within scope as a provider.

---

## SESSION CLOSE AND BRIDGE

> *"You are now globally fluent. You understand India's regulatory landscape and the most important international frameworks. In Session 9 — the penultimate session — we bring everything together through the Autonomous Enterprise lens: what does a world governed by AI look like for businesses, for careers, and for the economy? And most importantly — what role can you play in building it?"*

---

## TRAINER NOTES

**Q: "Is the OWASP list specific to ChatGPT and similar tools?"**
A: No. OWASP Top 10 for LLM Applications applies to any application that uses large language models — whether that is ChatGPT, an enterprise AI assistant, a code generation tool, or an agentic AI system. The vulnerabilities are defined by the way LLMs process inputs and produce outputs, not by any specific product.

**Q: "Does a student working in manufacturing need to know the EU AI Act?"**
A: For their first job — probably not in detail. But: (a) many Indian manufacturing companies export to EU markets; (b) EU requirements often become de facto global standards as supply chain requirements; (c) India's own AI classification framework will likely mirror the EU approach. The conceptual framework is valuable regardless of sector.

> **Document status:** v1.0 LOCKED | **Session:** 8 of 10
> **Vault path:** `MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-S08_Global-AI-Governance.md`
