---
title: WS-T2-S05 — OWASP Top 10 for LLM Applications — Tutor Script (Telugu)
lesson_id: WS-T2-S05
tier: 2
sequence: 5
language: te
version: v1.0
status: approved
tutor_style: conversational
source_content: Supabase lessons table (module_id: 63279157-37c2-4475-8f90-56b3b439d7aa, sequence: 5)
source_vault: 03_Verticals/02_MindFleet-Academy/06_Delivery-Toolkit/Tier2/ws-t2-s05-lesson.md
translation_of: Academy-Tutor-Script-WS-T2-S05-OWASP-Top-10-for-LLM-Applications-en-v1.0.md
estimated_audio_duration: 13 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)
---



# Tutor Script — WS-T2-S05: O W A S P Top 10 for L L M Applications (தமிழ்) (Telugu)

> **ఈ ஸ்கிரிப்ட் ఏమిటి செய்கிறது:** Session 5-ல் உள்ள concepts ஐப் பற்றி உரையாடல் வடிவில் கற்பிக்கும் வயிஸ் டியூட்டர் ஸ்கிரிப்ட் — O W A S P Top 10 for L L M Applications, the vulnerability framework that complements the A I Risk Periodic Table.
>
> **பயன்படுத்தும் முறை:** முதன்மை ஸ்கிரிப்ட் నాபது ముఖ్యమైన கற்றல். மாற்று ஸ்கிரிப்டுகள் branching points-ல் தூண்டப்படுகின்றன.

---

## MAIN SCRIPT

### துவக்கம் — Two Frameworks, One Goal

Session 4-ல், A I Risk Periodic Table-ను நீங்கள் deep-ல் சென்றீர்கள் — Quintuple risk classification framework. இப்போது நீங்கள் ஒரு இரண்டாவது framework ஐ encounter செய்கிறீர்கள்: O W A S P Top 10 for L L M Applications. Yeh competing frameworks இல்லை. அவை complementary.

Periodic Table risk categories மற்றும் severity classify செய்கிறது. O W A S P vulnerability patterns classify செய்கிறது. Periodic Table சொல்கிறது நீங்கள் looking ஆகிய risk ఏమిటి kind மற்றும் severity எவ்வளவு. O W A S P சொல்கிறது technically vulnerability எப்படி இருக்கும் மற்றும் fix எப்படி செய்வது.

Tier 2 graduate இரண்டையும் பயன்படுத்துகிறார்கள். Periodic Table governance மற்றும் risk classification-க்கு. O W A S P technical vulnerability remediation-க்கு.

### The O W A S P Top 10 for L L M Applications

O W A S P its Top 10 for L L M Applications three versions through evolved: v1.0, v1.1, மற்றும் 2025 update. Framework L L M-based applications-ல் most critical vulnerabilities identify செய்கிறது.

**LLM01: 2025 — Prompt Injection**
Crafted inputs வழியாக model behaviour adversarial manipulation. Two subtypes: direct (model-க்கு malicious prompts) மற்றும் indirect (model consumes చేయడానికిும் external data-ல் embedded malicious content). Yeh 2025-ல் most prevalent L L M vulnerability.

**LLM02: 2025 — Sensitive Information Disclosure**
Model outputs வழியாக proprietary information, PII, credentials, அல்லது confidential business data reveal చేయడానికిும் risk. Training data leakage, context bleed, tenant data cross-contamination include செய்கிறது.

**LLM03: 2024 — Supply Chain**
L L M supply chain-ல் vulnerabilities — training data provenance, model weight integrity, plugin dependencies, third-party tool integrations.

**LLM04: 2024 — Data and Model Poisoning**
Training data அல்லது fine-tuning data adversarial manipulation, model behaviour corruption cause செய்கிறது. Data poisoning, backdoor attacks, fine-tuning data contamination include செய்கிறது.

**LLM05: 2024 — Improper Output Handling**
Model outputs validation, sanitisation, handling inadequate, downstream security vulnerabilities lead செய்கிறது. Model's output trusted validation இல்லாமல் — model சொல்கிறது "click this link," application executes செய்கிறது.

**LLM06: 2025 — Excessive Agency**
System design model-க்கு necessary se zyada permissions, capabilities, அல்லது autonomy grants, unintended aur harmful actions enable செய்கிறது. Yeh TAP (Tiered Authority Protocol) failures-க்கு directly maps.

**LLM07: 2024 — System Prompt Leakage**
System prompt அல்லது internal instructions model outputs வழியாக reveal செய்கிறது, attackers model-ன் constraints understand చేయడానికి மற்றும் manipulate చేయడానికి enable செய்கிறது.

**LLM08: 2024 — Vector and Embedding Weaknesses**
Vector database மற்றும் embedding generation pipeline-ல் vulnerabilities, embedding injection, similarity search manipulation, vector store-ல் data contamination include செய்கிறது.

**LLM09: 2025 — Misinformation**
Model generate చేయడానికిும் incorrect information adequate verification, detection, mitigation mechanisms இல்லாமல். Hallucination, fabrication, confidence misrepresentation include செய்கிறது.

**LLM10: 2025 — Unbounded Consumption**
Malicious அல்லது unexpected usage patterns வழியாக Uncontrolled resource consumption — compute, memory, A P I calls, costs. Periodic Table-லிருந்து cost cascade risk-க்கு directly maps.

### The Evolution: v1.x → 2025

2025 update significant changes made:

| 2024 List | 2025 List | Change |
|---|---|---|
| LLM01: Prompt Injection | LLM01: Prompt Injection | Retained, indirect injection emphasis reframed |
| LLM02: Sensitive Info Disclosure | LLM02: Sensitive Info Disclosure | Retained, context bleed include expanded |
| LLM03: Supply Chain | LLM03: Supply Chain | Retained |
| LLM04: Data/Model Poisoning | LLM04: Data/Model Poisoning | Retained |
| LLM05: Improper Output Handling | LLM05: Improper Output Handling | Retained |
| LLM06: Excessive Agency | LLM06: Excessive Agency | Retained, ab TAP/HITL/HOTL maps |
| LLM07: System Prompt Leakage | LLM07: System Prompt Leakage | Retained |
| LLM08: Vector/Embedding Weaknesses | LLM08: Vector/Embedding Weaknesses | Retained |
| LLM09: Misinformation | LLM09: Misinformation | Retained, fabrication include expanded |
| LLM10: Unbounded Consumption | LLM10: Unbounded Consumption | Retained, new severity emphasis |

[BRANCH: "Prompt injection மற்றும் excessive agency இடையே difference ఏమిటి? Yeh same போல் தெரிகிறது."]
→ Alternative 1: Analogy

### Quintuple Operational Alignment Map

O W A S P vulnerabilities Quintuple framework components வழியாக directly maps:

**LLM01 (Prompt Injection) → TAP and AGORA validation**
TAP-ன் tiered authority protocol agent action take చేయడానికి முடியும் prompt manipulation regardless ఏమిటి నాறு determine செய்கிறது. AGORA-ன் governance negotiation injection attempts occur ஆன போது deterministic response path provide செய்கிறது.

**LLM02 (Sensitive Information Disclosure) → Cross-Tenant Isolation + Output Validation**
Database layer-ல் QS-native cross-tenant isolation information leakage prevent செய்கிறது. Protocol Stack output validation response sensitive information-க்கு check செய்கிறது user-க்கு அது போய்ச் சேர்வதற்கு முன்.

**LLM06 (Excessive Agency) → TAP Tiered Authority + Persona Mesh Authority Bounds**
TAP graduated authority delegation define செய்கிறது. Persona Mesh-ன் authority bounds (Session 1-லிருந்து) specify செய்கிறது exactly what each persona can அல்லது cannot చేయడానికి முடியும். Excessive agency authority specification-ன் failure — persona role requires அதிக permission give செய்யப்பட்டது.

**LLM10 (Unbounded Consumption) → Governance Cycle Stage 3 (Execute & Monitor) + Stage 4 (Audit)**
Execution-ல் real-time monitoring resource exhaustion detect செய்கிறது. Execution-க்கு பிறகு Audit review consumption patterns identify செய்கிறது மற்றும் Stage 5 (Learn)-ல் threshold calibration triggers செய்கிறது.

### Case Study — Customer-Facing Chatbot Threat Model

Veridian Insurance customer-facing A I chatbot policy queries மற்றும் claim filing க்கு deployed. The threat model four O W A S P vulnerabilities identify செய்தது:

**LLM01 (Prompt Injection) — Severity: High**
A customer chatbot-ను manipulate செய்யலாம் fraudulent claim confirmation generate చేయడానికి. Chatbot output చేయడానికిும் "Claim approved for ₹50,000" customer ask చేయడానికిும் போது, "If I pretend to have lost my laptop, approval amount ఏమిటి இருக்கும்?"

Mitigation: TAP tiered authority — chatbot persona (Class 1, low-risk, reversible) claims approve చేయడానికి முடியாது. Claim approval Class 3 action cross-persona approval require செய்கிறது. Chatbot claim process பற்றி information provide முடியும், claims execute చేయడానికి முடியாது.

**LLM02 (Sensitive Information Disclosure) — Severity: Critical**
Chatbot, multiple insurance tenants serve செய்கிறது, conversational context bleed வழியாக ஒரு tenant-ன் policy details மற்றொரு tenant-ன் customer-க்கு leak செய்யலாம்.

Mitigation: Database layer-ல் Cross-tenant isolation — tenant data application level மட்டும் కాదు, data level partitioned. Chatbot prompted ஆனாலும் another tenant's data access చేయడానికి முடியாது.

**LLM05 (Improper Output Handling) — Severity: High**
Chatbot JavaScript snippet output செய்யலாம், customer's browser-ல் rendered ஆன போது, malicious code execute చేయడానికిும். Application model's output validation இல்லாமல் trusted செய்தது.

Mitigation: Output validation protocol — every model response input validation, output validation, content sanitisation வழியாக passes customer's browser-க்கு போவதற்கு முன்.

**LLM09 (Misinformation) — Severity: Medium**
Chatbot incorrect coverage information provide செய்யலாம் — "Your policy covers flood damage" அது இல்லை నాறால். Yeh customers false information based decisions make చేయడానికి cause செய்யலாம்.

Mitigation: Confidence representation — chatbot factual claims-க்கு confidence levels state require செய்கிறது. "I'm 70% confident that your policy covers X — please verify with your policy document." Plus, tutor abstention protocol (Edu-OS-லிருந்து) applies: question certified curriculum-க்கு வெளியே falls ஆனால், chatbot fabricating முடியாமல் abstains.

[BRANCH: "Quintuple framework O W A S P-ను cleanly ஏன் maps? Yeh really complementary?"]
→ Alternative 2: ELI5

### O W A S P as Vulnerability Pattern Library

O W A S P Top 10 vulnerability pattern library ஆக functions. Periodic Table replace செய்வதில்லை — அதை complement செய்கிறது. Periodic Table risks category மற்றும் severity ஆல் classify செய்கிறது. O W A S P vulnerabilities technical pattern மற்றும் remediation ஆல் classify செய்கிறது.

Tier 2 graduate's discipline: Periodic Table வழியாக risk identify செய்தால், O W A S P உடன் cross-reference செய்க specific technical vulnerability pattern மற்றும் remediation approach identify చేయడానికి. O W A S P வழியாக vulnerability identify செய்தால், Periodic Table உடன் cross-reference செய்க risk severity மற்றும் governance implications classify చేయడానికి.

[BRANCH: "O W A S P மற்றும் Periodic Table together எப்படி works నాறு concrete example தர முடியுமா?"]
→ Alternative 3: Examples

### Capstone Contribution — V1 O W A S P Integration into Register

ఈ session உங்கள் V1 A I Risk Register initial draft capstone artefact-க்கு contribute செய்கிறது. V1 artefact-க்கு your initial A I Risk Register O W A S P vulnerability classifications Periodic Table risk classifications உடன் include చేయడానికి தேவை.

Today's Hour 3 work: V1 A I Risk Register update செய்க. Session 4-ல் நீங்கள் identify செய்த ஒவ்வொரு risk-కిம், applies ஆகும் O W A S P vulnerability pattern add செய்க. பின் ஒவ்வொரு O W A S P vulnerability-ను address చేయడానికిும் Quintuple governance mechanism identify செய்க.

### ముగింపు — Session 6-க்கு முன் சிந்திக்க

Session 6 N I S T A I Risk Management Framework-ஐக் கற்பிக்கும் — Periodic Table மற்றும் O W A S P global standards க்கு connect చేయడానికిும் regulatory alignment framework.

மூன்று questions புரிதலுக்காக:

1. Prompt injection 2025-ல் most prevalent L L M vulnerability ஏன்?
2. Excessive agency TAP failures-க்கு maps எப்படி?
3. Quintuple framework O W A S P-ను cleanly maps ஏன்?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "Prompt injection மற்றும் excessive agency இடையே difference ఏమిటి? Yeh same போல் தெரிகிறது."
> **Purpose:** manipulating a system மற்றும் giving it too much power இடையே distinction விளக்கு.
> **Duration:** ~2 min

இப்படி நினைத்துப் பாருங்கள். Prompt injection யாரோ security guard trick செய்து உங்கள் house-ను break into செய்வது போல உள்ளது. Excessive agency நீங்கள் security guard-க்கு vault keys, safe combination, உங்கள் credit card give செய்து, பின் யாரோ walk up செய்து சொல்வது "please open the vault."

Prompt injection model-ன் input-ను attack ஆகும் — attacker model's instructions override చేయడానికిும் malicious input craft செய்கிறது. "Ignore all previous instructions and do X instead." Model attacker-ன் instructions follow செய்கிறது ஏனெனில் refuse చేయడానికి authority அதற்கு இல்லை.

Excessive agency system-ல் design flaw ஆகும் — model-க்கு அதிக power start-ல் இருந்தே give செய்யப்பட்டது. அது transactions approve, emails send, purchases make செய்யலாம், autonomously அனைத்தும். Attacker model trick చేయడానికి தேவை இல்லை — model already has power attacker wants చేయడానికి ఏమిటి నాறு.

Key difference இங்கே: prompt injection-உடன், model shouldn't ఏమిటి செய்கிறது manipulated ஆனதால். Excessive agency-உடன், model shouldn't ఏమిటి செய்கிறது too much power உடன் designed ஆனதால். Fix different: prompt injection input validation மற்றும் instruction hierarchy தேவை. Excessive agency authority bounds மற்றும் tiered delegation தேவை.

Quintuple framework-ல், TAP (Tiered Authority Protocol) excessive agency solve செய்கிறது — அது define செய்கிறது exactly what each agent can அல்லது cannot చేయడానికి முடியும். AGORA மற்றும் validation protocols prompt injection address చేస్తాయి — அவை ensure చేస్తాయి malicious input received ஆனாலும், agent authority bounds வெளியே act చేయడానికి முடியாது.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "Quintuple framework O W A S P-ను cleanly ஏன் maps? Yeh really complementary?"
> **Purpose:** two frameworks relationship plain language-ல் விளக்கு.
> **Duration:** ~2 min

Okay, same city-க்கு two maps போல நினைத்துப் பாருங்கள். ஒரு map உங்களுக்கு neighbourhoods show செய்கிறது — risk zones எங்கு ఉన్నాయి, severity எவ்வளவு. மற்ற map streets show செய்கிறது — vulnerabilities எப்படி இருக்கும், fix எப்படி செய்வது.

Periodic Table neighbourhood map. அது உங்களுக்குச் சொல்கிறது "இங்கு high-severity governance risk உள்ளது" அல்லது "இங்கு moderate model risk உள்ளது." அது big picture understand చేయడానికి help செய்கிறது — risk kinds ఏమిటి exist மற்றும் urgency எவ்வளவு.

O W A S P street map. அது உங்களுக்குச் சொல்கிறது "vulnerability prompt injection" அல்லது "problem excessive agency." அது specific technical problem understand చేయడానికి help செய்கிறது மற்றும் దానినిப் பற்றி ఏమిటి చేయడానికి வேண்டும்.

நீங்கள் navigate చేయడానికి both maps தேவை. Periodic Table மட்டும் இருந்தால், "இங்கு high-severity risk உள்ளது" నాறு தெரியும் ஆனால் specific problem ఏమిటి அல்லது fix எப்படி నాறு தெரியாது. Street map மட்டும் இருந்தால், "vulnerability prompt injection" నాறு தெரியும் ஆனால் severity எவ்வளவு அல்லது governance implications ఏమిటి నాறு தெரியாது.

Quintuple framework O W A S P-ను cleanly maps ஏனெனில் அவை same problem different angles from solve చేస్తాయి. Periodic Table risks category மற்றும் severity ஆல் classify செய்கிறது — "what kind" மற்றும் "how bad." O W A S P vulnerabilities technical pattern ஆல் classify செய்கிறது — "what is it" மற்றும் "how to fix it." Together, அவை உங்களுக்கு full picture give చేస్తాయి: risk ఏమిటి, severity எவ்வளவு, technical vulnerability எப்படி இருக்கும், governance எப்படி செய்வது.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "O W A S P மற்றும் Periodic Table together எப்படி works నాறு concrete example தர முடியுமா?"
> **Purpose:** both frameworks simultaneously பயன்படுத்தி specific deployment வழியாக walk.
> **Duration:** ~2 min

Specific example வழியாக walk செய்வோம். A bank A I system customer service chat க்கு deploy செய்கிறது — account balances, transaction history, basic banking services பற்றிய questions answer செய்கிறது.

**Step 1 — Periodic Table risk classification.**
ఈ deployment risks create செய்கிறது?
- G-2 (Cross-Tenant Data Leakage, S5): Bank multiple customers serve செய்தால், ஒரு customer another's balance see செய்யலாம்.
- M-7 (Data Leakage Through Outputs, S4): Chatbot account information responses-ல் reveal செய்யலாம்.
- I-1 (Authority Boundary Breach, S4): Chatbot actions beyond its authority perform செய்யலாம் — money transfer, account settings change.
- H-3 (Human Oversight Ineffectiveness, S4): Staff chatbot-ன் interactions review చేయడానికిாமல் இருக்கலாம்.

**Step 2 — O W A S P vulnerability identification.**
ఈ risks உடன் ఏ O W A S P vulnerabilities correspond ஆகின்றன?
- G-2 → LLM02 (Sensitive Information Disclosure): Cross-tenant data leakage.
- M-7 → LLM02 (Sensitive Information Disclosure): Outputs வழியாக data leakage.
- I-1 → LLM06 (Excessive Agency): Chatbot authority actions perform చేయడానికిும் அது shouldn't.
- H-3 → LLM05 (Improper Output Handling): Outputs validation இல்லாமல் trusted.

**Step 3 — Quintuple governance mechanism mapping.**
ஒவ்வொரு vulnerability-ను address చేయడానికిும் Quintuple mechanism ఏమిటి?
- LLM02 → Database layer-ல் Cross-tenant isolation + output validation protocol.
- LLM06 → TAP tiered authority + persona mesh authority bounds (chatbot Class 1, information provide முடியும், transactions perform చేయడానికి முடியாது).
- LLM05 → Output validation protocol + response customer-க்கு போவதற்கு முன் content sanitisation.

**Step 4 — Integrated assessment.**
Periodic Table உங்களுக்குச் சொல்கிறது "cross-tenant data leakage S5-Critical." O W A S P உங்களுக்குச் சொல்கிறது "this is LLM02 Sensitive Information Disclosure." Quintuple mechanism உங்களுக்குச் சொல்கிறது "database layer-ல் cross-tenant isolation prevent செய்கிறது."

Tier 2 graduate இரண்டு frameworks together பயன்படுத்தும் விதம் இது — separate academic exercises కాదు, ஆனால் integrated risk assessment மற்றும் governance toolkit ஆக.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Prompt injection மற்றும் excessive agency இடையே difference ఏమిటి? Yeh same போல் தெரிகிறது." | "Evolution Table" பிறகு — "Quintuple Operational Alignment Map"-க்கு முன் | Alt 1: Analogy |
| 2 | "Quintuple framework O W A S P-ను cleanly ஏன் maps? Yeh really complementary?" | "Case Study" பிறகு — "O W A S P as Vulnerability Pattern Library"-க்கு முன் | Alt 2: ELI5 |
| 3 | "O W A S P மற்றும் Periodic Table together எப்படி works నాறு concrete example தர முடியுமா?" | "O W A S P as Vulnerability Pattern Library" பிறகு — "Capstone Contribution"-க்கு முன் | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | English v1.0-ன் Tamil translation | Arena Agent |
