---
title: WS-T1-S08 — AI Governance Around the World — Tutor Script
lesson_id: WS-T1-S08
tier: 1
sequence: 8
language: en
version: v1.0
status: draft
tutor_style: conversational
source_content: Supabase lessons table (module_id: be67feac-8b76-48ce-8488-41bd40e2b5b2, sequence: 8)
source_vault: 03_Verticals/02_MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-S08_Global-AI-Governance.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
---

# Tutor Script — WS-T1-S08: AI Governance Around the World

> **What this script does:** Voice tutor teaching Session 8 — the EU AI Act's risk classification approach, the OWASP Top 10 for LLM Applications, and other global frameworks.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points.

---

## MAIN SCRIPT

### Opening — The Fine That Crossed the Ocean

In May 2023, the Italian data protection authority temporarily banned ChatGPT in Italy — citing concerns about GDPR compliance. OpenAI, a US company, had to respond to an Italian regulator's requirements to restore service.

This is the new reality of global AI governance: where AI is deployed, not where it is built, determines which laws apply. An Indian AI company whose system affects EU citizens is within the EU AI Act's scope. A US company whose AI processes data of Indian citizens is within DPDPA scope.

The AI governance professional who understands only their home country's regulations is qualified to work only in their home country. The one who understands global frameworks can work anywhere — and can advise any company that operates internationally.

### Why Global Frameworks Matter for Indian Professionals

Three reasons:

**Indian companies export to EU markets.** Any Indian company that sells products or services to EU customers, or processes data of EU residents, may be within the EU AI Act's scope. Indian IT services companies building AI for EU clients face EU compliance requirements.

**Indian professionals work for global companies.** Multinational companies operating in India use global AI governance frameworks. An Indian professional who understands NIST AI RMF and EU AI Act requirements can contribute to global compliance programmes.

**India's own frameworks are influenced by global precedents.** NITI Aayog's Responsible AI principles echo GDPR's principles. India's proposed AI risk classification approach mirrors the EU AI Act's structure. Understanding global frameworks gives insight into where India's regulations are heading.

### EU AI Act — Risk Classification Approach

The EU AI Act, enacted in 2024 and progressively coming into force through 2025–2026, is the world's first comprehensive AI-specific law. Unlike India's DPDPA (which is about data protection) or sector regulations, the EU AI Act is specifically about AI systems — what they are, what risks they create, and what governance they require.

Its risk classification approach — tiering AI systems by risk level and calibrating governance requirements to that tier — is the most widely discussed AI governance framework globally. Multiple countries, including India, are developing frameworks influenced by this approach.

Four risk tiers:

**Tier 1 — Unacceptable Risk (Prohibited):** AI systems that create risks incompatible with fundamental rights are banned outright. Examples: social scoring systems by governments, real-time biometric surveillance in public spaces, AI that manipulates people through subliminal techniques. Prohibited means no deployment is permitted regardless of governance architecture quality.

**Tier 2 — High Risk:** AI systems that could significantly impact people's safety, health, fundamental rights, or livelihoods. Key high-risk categories: critical infrastructure, education, employment, essential services like credit scoring and insurance risk assessment, law enforcement, migration and border control, administration of justice. These require: technical documentation, quality management, human oversight, logging, transparency, accuracy standards, and conformity assessment before deployment.

**Tier 3 — Limited Risk:** AI systems with specific transparency obligations — primarily chatbots and systems that generate synthetic content. Users must be informed they are interacting with AI.

**Tier 4 — Minimal Risk:** AI systems with negligible risk — spam filters, AI in video games, recommendation engines where failure has limited consequence. No mandatory governance requirements beyond applicable data law.

[BRANCH: "What if my AI system falls in multiple tiers? Which one applies?"]
→ Alternative 1: Analogy

### OWASP Top 10 for LLM Applications

OWASP — the Open Web Application Security Project — publishes free, open security standards. Its Top 10 for LLM Applications is the practitioner standard for security risk identification worldwide. Most enterprise security teams use OWASP as a baseline.

The ten vulnerabilities:

**LLM01 — Prompt Injection:** Malicious inputs that override the AI's intended behaviour.

**LLM02 — Insecure Output Handling:** The AI's output is used by downstream systems without validation.

**LLM03 — Training Data Poisoning:** Malicious actors contaminate the training dataset.

**LLM04 — Model Denial of Service:** Computationally expensive inputs that degrade the AI.

**LLM05 — Supply Chain Vulnerabilities:** Weaknesses in third-party components the AI depends on.

**LLM06 — Sensitive Information Disclosure:** The AI reveals sensitive information from its training data.

**LLM07 — Insecure Plugin Design:** Plugins added without adequate security controls.

**LLM08 — Excessive Agency:** AI agents given more authority than necessary.

**LLM09 — Overreliance:** Users rely on AI outputs without appropriate verification.

**LLM10 — Model Theft:** AI models extracted through crafted query patterns.

Here's the key connection: OWASP's Top 10 is not a separate risk framework — it's a security-specialised view of risks your Periodic Table already covers. LLM01 (Prompt Injection) and LLM08 (Excessive Agency) are Technology Risk elements. LLM03 (Training Data Poisoning) is a Data Risk element. LLM09 (Overreliance) is a Human Risk element.

[BRANCH: "Which OWASP risk is the most dangerous? What should I worry about most?"]
→ Alternative 2: ELI5

### Other Global Frameworks

Three frameworks you should know by name:

**NIST AI RMF (US):** The US National Institute of Standards and Technology's voluntary framework for AI risk management — four functions: GOVERN, MAP, MEASURE, MANAGE. Widely adopted globally as a baseline.

**ISO/IEC 42001 (International):** The international standard for AI management systems — analogous to ISO 9001 for quality. Provides a certifiable management system framework for organisations that want a verified AI governance posture.

**UNESCO Recommendation on AI Ethics (Global):** A non-binding recommendation adopted by 193 member states — the most globally representative AI ethics guidance available.

Your governance architecture built on the Quintuple Governance Cycle and Eight Pillars is broadly consistent with all of them.

[BRANCH: "Does the EU AI Act apply to Indian companies? I'm in India, not the EU."]
→ Alternative 3: Examples

### Closing — What to Think About Before Session 9

You are now globally fluent. You understand India's regulatory landscape and the most important international frameworks. In Session 9 — the penultimate session — you bring everything together through the Autonomous Enterprise lens: what does a world governed by AI look like for businesses, for careers, and for the economy?

Three questions for your comprehension:

1. A recruitment company uses AI to screen job applications. Under the EU AI Act, what tier does this fall into, and what does that mean for the governance requirements?
2. What is the difference between LLM01 (Prompt Injection) and LLM08 (Excessive Agency)? Why is Excessive Agency particularly dangerous in agentic AI deployments?
3. An Indian IT company is building an AI-powered credit assessment system for a European bank. Does the EU AI Act apply to the Indian company?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "What if my AI system falls in multiple tiers? Which one applies?"
> **Purpose:** Explain how risk classification works when systems span multiple tiers.
> **Duration:** ~2 min

Think of it like building codes for construction.

A building that's used as a school has different safety requirements than a warehouse. The building code doesn't say "this building is 50% school and 50% warehouse." It says: if any part of this building is used as a school, the school safety requirements apply to the whole building.

The EU AI Act works the same way. If your AI system does something that falls in a higher-risk tier — like credit scoring (High Risk) — then the High Risk requirements apply to the entire system, even if other parts of it would be Minimal Risk on their own.

Think of a hospital AI system that does two things: it schedules appointments (Minimal Risk on its own) and it provides diagnostic recommendations (High Risk). The EU AI Act doesn't say "the scheduling part is fine, only the diagnostic part needs governance." It says: this system is High Risk because it performs a high-risk function. The entire system — including the scheduling — must meet High Risk governance requirements.

The principle is: **the highest applicable tier governs the entire system.** This isn't because the lower-risk parts are dangerous — it's because you can't easily separate the governance of different functions within one AI system. A diagnostic AI that shares data with a scheduling AI needs to be governed as a whole.

This is why context matters in classification. The same AI technology — say, natural language processing — can fall in different tiers depending on what it's used for. A chatbot that helps customers find products on an e-commerce site is Limited Risk. A chatbot that provides medical advice is High Risk. The technology is the same. The function determines the tier.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "Which OWASP risk is the most dangerous? What should I worry about most?"]
> **Purpose:** Highlight the most consequential OWASP vulnerabilities.
> **Duration:** ~2 min

If you're going to worry about just one, worry about **LLM08 — Excessive Agency.**

Here's why. Think of it this way: the other OWASP risks are about the AI making mistakes. Prompt injection is someone tricking the AI. Training data poisoning is someone contaminating the AI's knowledge. Model theft is someone stealing the AI. These are all bad — but they're mostly about someone attacking the AI.

Excessive Agency is different. It's about the AI having too much power. This isn't an attack — it's a design choice that creates risk.

Imagine you give your assistant a company credit card and say "order whatever supplies you need." That's fine if the assistant is ordering pens and paper. But if the assistant starts ordering expensive equipment, or places orders that commit the company to long-term contracts, the problem isn't that the assistant was tricked — it's that the assistant had too much authority.

For an AI agent with tool access — able to send emails, make purchases, modify records — excessive agency means giving it more access than it needs. A customer service AI that can issue refunds should only be able to issue refunds up to a certain amount. If it has unlimited refund authority, that's excessive agency. The AI isn't malicious — it's just operating without the boundaries that keep it safe.

This is especially dangerous in "agentic" AI — AI that takes actions on its own. If an AI agent can send emails, make transactions, or modify data without appropriate limits, it can cause real-world harm at scale. Not because it's intelligent, but because it has power without accountability.

The fix isn't better AI. It's better governance: limiting what the AI can do, logging every action it takes, and requiring human approval for consequential decisions. That's the governance architecture you've been learning about — and it's the direct response to excessive agency.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "Does the EU AI Act apply to Indian companies? I'm in India, not the EU."]
> **Purpose:** Worked examples of EU AI Act applicability to Indian companies.
> **Duration:** ~2 min

Yes, it does — and here are three concrete examples of when:

**Example 1: Indian IT company building AI for an EU bank.**
An Indian IT company builds an AI-powered credit assessment system for a European bank. The AI will operate in the EU and affect EU persons. The EU AI Act applies to providers placing AI on the EU market regardless of where they are based. The Indian company is building AI that will be placed on the EU market — it's within scope as a provider. The company must comply with EU AI Act requirements, including conformity assessment, technical documentation, and human oversight requirements for high-risk AI.

**Example 2: Indian e-commerce company selling to EU customers.**
An Indian e-commerce company launches a website that ships products to EU customers. The company deploys an AI recommendation engine that personalises product suggestions for EU visitors. The AI processes personal data of EU residents and makes decisions about product recommendations. This brings the company within the EU AI Act's scope — the AI is "placed on the EU market" by being made available to EU users, even though the company is based in India.

**Example 3: Indian health-tech startup with EU clinic customers.**
An Indian health-tech startup provides AI-assisted diagnostic reports to clinics in Germany and France. The AI processes patient data from EU patients and generates clinical recommendations. This is high-risk AI under the EU AI Act (healthcare safety-critical AI). The Indian startup must comply with EU AI Act high-risk requirements — technical documentation, human oversight, logging, accuracy standards, and conformity assessment — even though it's an Indian company operating from India.

The key principle: **the EU AI Act applies based on where the AI is deployed and who it affects, not where the company is headquartered.** If your AI affects EU persons — whether they're customers, patients, employees, or users — you're in scope. This is why global fluency matters: an Indian professional who understands the EU AI Act can help their company avoid compliance failures that could block market access, attract fines, or damage reputation.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "What if my AI system falls in multiple tiers? Which one applies?" | After EU AI Act tiers — before OWASP | Alt 1: Analogy |
| 2 | "Which OWASP risk is the most dangerous? What should I worry about most?" | After OWASP Top 10 — before Other Global Frameworks | Alt 2: ELI5 |
| 3 | "Does the EU AI Act apply to Indian companies? I'm in India, not the EU." | After Other Global Frameworks — before Closing | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Initial draft | Arena Agent |
