---
title: WS-T2-S05 — OWASP Top 10 for LLM Applications — Tutor Script (Hindi)
lesson_id: WS-T2-S05
tier: 2
sequence: 5
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: Supabase lessons table (module_id: 63279157-37c2-4475-8f90-56b3b439d7aa, sequence: 5)
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/06_Delivery-Toolkit/Tier2/ws-t2-s05-lesson.md
translation_of: Academy-Tutor-Script-WS-T2-S05-OWASP-Top-10-for-LLM-Applications-en-v1.0.md
estimated_audio_duration: 13 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
---

# Tutor Script — WS-T2-S05: O W A S P Top 10 for L L M Applications (Hindi)

> **यह स्क्रिपट क्या करता है:** Session 5 के concepts को संवादात्मक शैली में पढ़ाने वाला voice tutor script — O W A S P Top 10 for L L M Applications, the vulnerability framework that complements the A I Risk Periodic Table.
>
> **उपयोग विधि:** मुख्य स्क्रिपट प्रमुख शिक्षण है। विकल्पदृष्टिकोण points पर triggered होते हैं। 
---

## MAIN SCRIPT

### शुरुआत — Two Frameworks, One Goal

Session 4 में, aapne A I Risk Periodic Table deep पर देखा था — Quintuple risk classification framework. अब aap एक doosra framework encounter कर रहे हैं: O W A S P Top 10 for L L M Applications. यह competing frameworks नहीं हैं। यह complementary हैं।

Periodic Table risk categories और severity classify करती है। O W A S P vulnerability patterns classify करती है। Periodic Table आपको बताती है की aap kis risk को dekh रहे हैं और वह kitni severe है। O W A S P आपको बताती है की vulnerability technically kaisi dikhti है और use fix कैसे करते हैं।

Tier 2 graduate दोनों use करता है। Periodic Table governance और risk classification के लिए। O W A S P technical vulnerability remediation के लिए।

### The O W A S P Top 10 for L L M Applications

O W A S P अपने Top 10 for L L M Applications को teenon versions में evolve किया है: v1.0, v1.1, और 2025 update. Framework L L M-based applications में most critical vulnerabilities identify करती है।

**LLM01: 2025 — Prompt Injection**
Crafted inputs के through model behaviour adversarial manipulation. Do subtypes: direct (model के लिए malicious prompts) और indirect (model consumes कर रही है external data में embedded malicious content). यह 2025 में most prevalent L L M vulnerability है।

**LLM02: 2025 — Sensitive Information Disclosure**
Model outputs के through proprietary information, PII, credentials, ya confidential business data reveal करने की risk. Training data leakage, context bleed, और tenant data cross-contamination include करती है।

**LLM03: 2024 — Supply Chain**
L L M supply chain में vulnerabilities — training data provenance, model weight integrity, plugin dependencies, third-party tool integrations.

**LLM04: 2024 — Data and Model Poisoning**
Training data ya fine-tuning data adversarial manipulation, model behaviour corruption cause करती है। Data poisoning, backdoor attacks, fine-tuning data contamination include करती है।

**LLM05: 2024 — Improper Output Handling**
Model outputs validation, sanitisation, handling inadequate, downstream security vulnerabilities lead करती है। Model का output validation के बिना trusted किया जा रहा है — model keh रहा है "click this link," application execute कर रहा है।

**LLM06: 2025 — Excessive Agency**
System design model को necessary से ज़्यादा permissions, capabilities, ya autonomy grant करती है, unintended और harmful actions enable करती है। यह TAP (Tiered Authority Protocol) failures पर directly maps.

**LLM07: 2024 — System Prompt Leakage**
System prompt ya internal instructions model outputs के through reveal करती है, attackers model की constraints understand करने और manipulate करने enable करती है।

**LLM08: 2024 — Vector and Embedding Weaknesses**
Vector database और embedding generation pipeline में vulnerabilities, embedding injection, similarity search manipulation, और vector store में data contamination include करती है।

**LLM09: 2025 — Misinformation**
Model generate करने वाली incorrect information adequate verification, detection, mitigation mechanisms के बिना। Hallucination, fabrication, confidence misrepresentation include करती है।

**LLM10: 2025 — Unbounded Consumption**
Malicious ya unexpected usage patterns के through Uncontrolled resource consumption — compute, memory, A P I calls, costs. Periodic Table से cost cascade risk पर directly maps.

### The Evolution: v1.x → 2025

2025 update significant changes किया:

| 2024 List | 2025 List | Change |
|---|---|---|
| LLM01: Prompt Injection | LLM01: Prompt Injection | Retained, indirect injection emphasis reframed |
| LLM02: Sensitive Info Disclosure | LLM02: Sensitive Info Disclosure | Retained, context bleed include expanded |
| LLM03: Supply Chain | LLM03: Supply Chain | Retained |
| LLM04: Data/Model Poisoning | LLM04: Data/Model Poisoning | Retained |
| LLM05: Improper Output Handling | LLM05: Improper Output Handling | Retained |
| LLM06: Excessive Agency | LLM06: Excessive Agency | Retained, अब TAP/HITL/HOTL maps |
| LLM07: System Prompt Leakage | LLM07: System Prompt Leakage | Retained |
| LLM08: Vector/Embedding Weaknesses | LLM08: Vector/Embedding Weaknesses | Retained |
| LLM09: Misinformation | LLM09: Misinformation | Retained, fabrication include expanded |
| LLM10: Unbounded Consumption | LLM10: Unbounded Consumption | Retained, new severity emphasis |

[BRANCH: "Prompt injection aur excessive agency ke beech difference kya hai? Yeh same lagti hai."]
→ Alternative 1: Analogy

### Quintuple Operational Alignment Map

O W A S P vulnerabilities Quintuple framework components पर directly maps:

**LLM01 (Prompt Injection) → TAP and AGORA validation**
TAP का tiered authority protocol agent action लेना prompt manipulation से khabar नहीं की aap क्या dekh रहे हैं उसके according determine करता है। AGORA की governance negotiation injection attempts होने पर deterministic response path provide करती है।

**LLM02 (Sensitive Information Disclosure) → Cross-Tenant Isolation + Output Validation**
Database layer पर QS-native cross-tenant isolation information leakage prevent करती है। Protocol Stack output validation har response sensitive information के लिए check करती है use user तक pahunchne से पहले।

**LLM06 (Excessive Agency) → TAP Tiered Authority + Persona Mesh Authority Bounds**
TAP graduated authority delegation define करता है। Persona Mesh की authority bounds (Session 1 से) specify करती है exactly की har persona क्या कर सकता है ya नहीं। Excessive agency authority specification का failure है — persona को role से ज़्यादा permission di गई थी।

**LLM10 (Unbounded Consumption) → Governance Cycle Stage 3 (Execute & Monitor) + Stage 4 (Audit)**
Execution पर real-time monitoring resource exhaustion detect करती है। Execution के बाद Audit review consumption patterns identify करती है और Stage 5 (Learn) पर threshold calibration triggers करती है।

### Case Study — Customer-Facing Chatbot Threat Model

Veridian Insurance customer-facing A I chatbot policy queries और claim filing के लिए deployed. The threat model चार O W A S P vulnerabilities identify की थी:

**LLM01 (Prompt Injection) — Severity: High**
एक customer chatbot को manipulate कर सकता है fraudulent claim confirmation generate करने। Chatbot output कर सकती है "Claim approved for 50 रुपये,000" jab customer poochhta है, "अगर main अपना laptop kho दिया pretend karoon, तो approval amount क्या होगा?"

Mitigation: TAP tiered authority — chatbot persona (Class 1, low-risk, reversible) claims approve नहीं कर सकती। Claim approval एक Class 3 action है cross-persona approval require करती है। Chatbot claim process के baare में information provide कर सकता है, claims execute नहीं कर सकता।

**LLM02 (Sensitive Information Disclosure) — Severity: Critical**
Chatbot, multiple insurance tenants को serve करती है, conversational context bleed के through एक tenant की policy details doosre tenant के customer को leak कर सकती है।

Mitigation: Database layer पर Cross-tenant isolation — tenant data सिर्फ़ application level पर नहीं, data level पर partitioned है। Chatbot prompted होने पर भी another tenant's data access नहीं कर सकती।

**LLM05 (Improper Output Handling) — Severity: High**
Chatbot JavaScript snippet output कर सकती है, jo customer के browser में rendered होने पर malicious code execute karegi. Application model का output validation के बिना trusted किया था।

Mitigation: Output validation protocol — har model response input validation, output validation, content sanitisation के through pass होती है customer के browser तक jaane से पहले।

**LLM09 (Misinformation) — Severity: Medium**
Chatbot incorrect coverage information provide कर सकती है — "Your policy covers flood damage" jab वह नहीं है। यह customers को false information पर decisions लेना cause कर सकती है।

Mitigation: Confidence representation — chatbot factual claims के लिए confidence levels state require करती है। "I'm 70% confident that your policy covers X — please verify with your policy document." Plus, tutor abstention protocol (Edu-O S से) apply होता है: question certified curriculum से बाहर jata है तो chatbot fabricate नहीं कर सकती, abstain कर सकती है।

[BRANCH: "Quintuple framework O W A S P ko cleanly kyun maps? Yeh really complementary hai?"]
→ Alternative 2: ELI5

### O W A S P as Vulnerability Pattern Library

O W A S P Top 10 vulnerability pattern library के roop में functions करती है। Periodic Table को replace नहीं करती — उसके साथ complement करती है। Periodic Table risks को category और severity के according classify करती है। O W A S P vulnerabilities को technical pattern और remediation के according classify करती है।

Tier 2 graduate का discipline: jab aap Periodic Table के through risk identify करते हैं, तो O W A S P के साथ cross-reference करें specific technical vulnerability pattern और remediation approach identify करने के लिए। Jab aap O W A S P के through vulnerability identify करते हैं, तो Periodic Table के साथ cross-reference करें risk severity और governance implications classify करने के लिए।

[BRANCH: "O W A S P aur Periodic Table saath saath kaam karte hain kaise, ek concrete example de sakte hain?"]
→ Alternative 3: Examples

### Capstone Contribution — V1 O W A S P Integration into Register

यह session आपके V1 A I Risk Register initial draft capstone artefact में contribute करती है। V1 artefact के लिए आपका initial A I Risk Register O W A S P vulnerability classifications Periodic Table risk classifications के साथ include karni चाहिए।

Aaj का Hour 3 kaam: V1 A I Risk Register update करें। Session 4 में aapne identify किए गए har risk के लिए, apply होने वाला O W A S P vulnerability pattern add करें। Phir har O W A S P vulnerability को address करने वाला Quintuple governance mechanism identify करें।

### Mazmoon — Session 6 Se Pehle Sochna

Session 6 N I S T A I Risk Management Framework sikhayega — वह regulatory alignment framework jo Periodic Table और O W A S P को global standards तक connect करता है।

तीन questions आपके samajhne के लिए:

1. Prompt injection 2025 में most prevalent L L M vulnerability क्यों है?
2. Excessive agency TAP failures पर कैसे maps होती है?
3. Quintuple framework O W A S P को cleanly क्यों maps करती है?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "Prompt injection और excessive agency के बीच difference क्या है? यह same लगती है."
> **Purpose:** manipulating a system और giving it too much power के बीच distinction samjhao.
> **Duration:** ~2 min

Is tarike से socho. Prompt injection जैसे कोई आपके ghar में security guard को trick karke break into कर रहा है। Excessive agency जैसे aap security guard को vault keys, safe combination, और अपना credit card de रहे हैं, और phir कोई aakar keh रहा है "please open the vault."

Prompt injection model के input पर attack है — attacker model के instructions override करने वाला malicious input craft करता है। "Ignore all previous instructions and do X instead." Model attacker के instructions follow करती है क्योंकि use refuse करने की authority नहीं है।

Excessive agency system में design flaw है — model को shuru से ही ज़्यादा power di गई थी। वह transactions approve, emails send, purchases make, sab autonomously कर सकती है। Attacker को model को trick करने की ज़रूरत नहीं है — model के पास already वह power है jo attacker चाहता है।

Key difference यहाँ है: prompt injection के साथ, model वह नहीं कर रही jo नहीं करना चाहिए क्योंकि use manipulate किया गया। Excessive agency के साथ, model वह नहीं कर रही jo नहीं करना चाहिए क्योंकि use ज़्यादा power के साथ design किया गया था। Fix alag है: prompt injection को input validation और instruction hierarchy चाहिए। Excessive agency को authority bounds और tiered delegation चाहिए।

Quintuple framework में, TAP (Tiered Authority Protocol) excessive agency solve करता है — यह define करता है exactly की har agent क्या कर सकता है ya नहीं। AGORA और validation protocols prompt injection address करते हैं — यह ensure करते हैं की chahe malicious input received ho, agent authority bounds के बाहर act नहीं कर सकती।

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "Quintuple framework O W A S P को cleanly क्यों maps करती है? यह really complementary है?"
> **Purpose:** do frameworks का relationship plain language में samjhao.
> **Duration:** ~2 min

Okay, एक साथ do maps की same city की तरह socho. एक map आपको neighbourhoods dikhati है — risk zones कहाँ हैं, वह kitni severe हैं। Doosri map streets dikhati है — vulnerabilities kaisi dikhti हैं, use fix कैसे करते हैं।

Periodic Table neighbourhood map है। वह आपको kehti है "यहाँ high-severity governance risk है" ya "यहाँ moderate model risk है." यह big picture samajhne में help करती है — कौन से risk types exist हैं और वह kitni urgent हैं।

O W A S P street map है। वह आपको kehti है "vulnerability prompt injection है" ya "problem excessive agency है." यह specific technical problem samajhne में help करती है और उसके baare में क्या करना है।

Aap दोनों maps के साथ navigate कर सकते हैं। अगर आपके पास सिर्फ़ neighbourhood map है, तो आपको pata चलता है "यहाँ high-severity risk है" लेकिन आपको नहीं pata की specific problem क्या है ya use fix कैसे करते हैं। अगर आपके पास सिर्फ़ street map है, तो आपको pata चलता है "vulnerability prompt injection है" लेकिन आपको नहीं pata की वह kitni severe है ya उसके governance implications क्या हैं।

Quintuple framework O W A S P को cleanly map करती है क्योंकि वह एक ही problem को alag alag angles से solve करती है। Periodic Table risks को category और severity के according classify करती है — "what kind" और "how bad." O W A S P vulnerabilities को technical pattern के according classify करती है — "what is it" और "how to fix it." मिला कर, यह आपको full picture देती है: risk क्या है, kitni severe है, technical vulnerability kaisi dikhti है, और उसके governance कैसे करना है।

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "O W A S P और Periodic Table साथ साथ kaam करते हैं कैसे, एक concrete example de सकते हैं?"
> **Purpose:** दोनों frameworks को simultaneously use करते हुए एक specific deployment के through walk करें।
> **Duration:** ~2 min

एक specific example के through चलते हैं। एक bank A I system customer service chat के लिए deploy करती है — account balances, transaction history, और basic banking services के baare में questions answer करती है।

**Step 1 — Periodic Table risk classification.**
यह deployment kaune risks create करती है?
- G-2 (Cross-Tenant Data Leakage, S5): अगर bank multiple customers को serve करती है, तो एक customer doosre का balance dekh सकता है।
- M-7 (Data Leakage Through Outputs, S4): Chatbot account information अपने responses में reveal कर सकती है।
- I-1 (Authority Boundary Breach, S4): Chatbot actions अपने authority से बाहर perform कर सकती है — money transfer, account settings change.
- H-3 (Human Oversight Ineffectiveness, S4): Staff chatbot की interactions review नहीं कर सकते।

**Step 2 — O W A S P vulnerability identification.**
In risks के साथ kaune O W A S P vulnerabilities correspond करते हैं?
- G-2 → LLM02 (Sensitive Information Disclosure): Cross-tenant data leakage.
- M-7 → LLM02 (Sensitive Information Disclosure): Outputs के through data leakage.
- I-1 → LLM06 (Excessive Agency): Chatbot actions perform कर रही है वह नहीं करना चाहिए।
- H-3 → LLM05 (Improper Output Handling): Outputs validation के बिना trusted.

**Step 3 — Quintuple governance mechanism mapping.**
Har vulnerability को address करने वाला Quintuple mechanism क्या है?
- LLM02 → Database layer पर Cross-tenant isolation + output validation protocol.
- LLM06 → TAP tiered authority + persona mesh authority bounds (chatbot Class 1 है, information provide कर सकती है, transactions perform नहीं कर सकती).
- LLM05 → Output validation protocol + response customer तक jaane से पहले content sanitisation.

**Step 4 — Integrated assessment.**
Periodic Table आपको kehti है "cross-tenant data leakage S5-Critical है." O W A S P आपको kehti है "यह LLM02 Sensitive Information Disclosure है." Quintuple mechanism आपको kehti है "database layer पर cross-tenant isolation isko prevent करता है."

यह takareeban Tier 2 graduate दोनों frameworks को साथ साथ use करता है — alag alag academic exercises नहीं, बल्कि integrated risk assessment और governance toolkit के roop में।

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Prompt injection और excessive agency के बीच difference क्या है? यह same लगती है." | "Evolution Table" के बाद — "Quintuple Operational Alignment Map" से पहले | Alt 1: Analogy |
| 2 | "Quintuple framework O W A S P को cleanly क्यों maps करती है? यह really complementary है?" | "Case Study" के बाद — "O W A S P as Vulnerability Pattern Library" से पहले | Alt 2: ELI5 |
| 3 | "O W A S P और Periodic Table साथ साथ kaam करते हैं कैसे, एक concrete example de सकते हैं?" | "O W A S P as Vulnerability Pattern Library" के बाद — "Capstone Contribution" से पहले | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | English v1.0 का Hindi translation | Arena Agent |
