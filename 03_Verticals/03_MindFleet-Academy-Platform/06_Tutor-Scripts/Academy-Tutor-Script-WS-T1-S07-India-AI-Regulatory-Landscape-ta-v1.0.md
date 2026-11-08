---
title: WS-T1-S07 — India's AI Regulatory Landscape — Tutor Script (Tamil)
lesson_id: WS-T1-S07
tier: 1
sequence: 7
language: ta
version: v1.0
status: draft
tutor_style: conversational
source_content: Supabase lessons table (module_id: be67feac-8b76-48ce-8488-41bd40e2b5b2, sequence: 7)
source_vault: 03_Verticals/02_MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-S07_India-AI-Regulatory-Landscape.md
translation_of: Academy-Tutor-Script-WS-T1-S07-India-AI-Regulatory-Landscape-en-v1.0.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
---

# Tutor Script — WS-T1-S07: India's AI Regulatory Landscape (Tamil)

> **இந்த ஸ்கிரிப் என்ன செய்கிறது:** Session 7 கருத்துக்களை உரையாடல் முறையில் கற்பிக்கும் குரல் ஆசிரியர் ஸ்கிரிப் — DPDPA 2023-இன் core obligations, India-இன் sector regulators (RBI, IRDAI, SEBI, Companies Act), மற்றும் national AI policy trajectory.
>
> **பயன்படுத்தும் முறை:** Main script முக்கிய கற்பித்தல். Alternatives என்பது பிரிவு புள்ளிகளில் தூண்டப்படுகின்றன.

---

## MAIN SCRIPT

### தொடக்கம் — எல்லாவற்றையும் மாற்றிய சட்டம்

11 August 2023-ல், India-இன் Parliament Digital Personal Data Protection Act — DPDPA — ஐ pass செய்தது. India-ல் personal data process செய்யும் ஒவ்வொரு company, startup, hospital, school, மற்றும் government department-க்கும், இந்த சட்டம் overnight legally enforceable obligations உருவாக்கியது.

Personal data processing broadly defined ஆக உள்ளது. Customers-இன் purchase history-ஐ பயன்படுத்தி recommendations செய்யும் AI model personal data process செய்கிறது. Job applications screen செய்யும் AI system personal data process செய்கிறது. Patient health records analyse செய்யும் AI diagnostic tool personal data process செய்கிறது. DPDPA அவை அனைத்திற்கும் applies செய்கிறது.

Serious non-compliance-க்கு penalty: per instance ₹250 crore வரை — multiple violations-க்கு aggregate penalties-ல் upper cap இல்லை.

இது future risk அல்ல. AI-க்கான current legal environment இது India-ல். India-ல் தற்போது deployed ஆகியுள்ள பெரும்பாலான AI சிஸ்டங்கள் DPDPA compliance மனதில் கொண்டு designed செய்யப்படவில்லை. AI governance மற்றும் DPDPA compliance இடையே bridge செய்யக்கூடிய professionals இப்போது rare மற்றும் valuable ஆக உள்ளனர். நீங்கள் அதில் ஒருவராக மாற கற்றுக்கொள்கிறீர்கள்.

### AI-க்கு Regulation ஏன் உள்ளது

Markets harmful outcomes produce செய்யும்போது, market forces மட்டும் correct செய்யாதபோது regulation exists ஆகிறது. AI-க்கு, மூன்று market failures regulation justify செய்கின்றன:

**Information asymmetry:** AI சிஸ்டங்களின் users பெரும்பாலும் அந்த AI எப்படி வேலை செய்கிறது, அது எந்த data-ஐ பயன்படுத்துகிறது, அல்லது அது எந்த ரிஸ்க்குகளை உருவாக்குகிறது என்பதை assess செய்ய முடியாது. AI diagnostic tool பயன்படுத்தும் ஒரு patient அந்த tool biased ஆக உள்ளதா என்பதை evaluate செய்ய எந்த வழியும் இல்லை.

**Externalities:** AI சிஸ்டங்கள் transaction-இன் party ஆக இல்லாத people-ஐ harm செய்யலாம். ஒரு வங்கியின் credit AI loan applicants-ஐ harm செய்யலாம், அவர்கள் அதை assess செய்ய ஒப்புக்கொண்டிருக்கவில்லை.

**Accountability gaps:** Regulation இல்லாமல், AI சிஸ்டங்கள் harm cause செய்யும்போது யாரையும் accountable hold செய்ய பெரும்பாலும் முடியாது. Algorithm-க்கு legal standing இல்லை. Vendor customer-ஐ blame செய்கிறது. Customer algorithm-ஐ blame செய்கிறது.

India hybrid approach தேர்வு செய்துள்ளது: ஒரு cross-sectoral data protection law (DPDPA) all personal data processing-க்கு applies செய்கிறது, financial, insurance, மற்றும் securities regulators-இடமிருந்து sector-specific AI governance requirements உடன் combined ஆக உள்ளது.

[BRANCH: "Data Fiduciary என்றால் என்ன? அது எனக்கு என்ன அர்த்தம்?"]
→ Alternative 1: Analogy

### DPDPA 2023 — Core Obligations

DPDPA இரண்டு roles establish செய்கிறது:

**Data Fiduciary:** personal data processing-இன் purpose மற்றும் means தீர்மானிக்கும் entity. Primary legal accountability bears செய்கிறது. Almost all AI deployments-இல்: AI deploy செய்ய முடிவு செய்யும் organisation.

**Data Processor:** Data Fiduciary-இன் பெயரில், மற்றும் instructions-க்கு கீழ், personal data process செய்யும் entity. உதாரணம்: ஒரு வங்கியின் பெயரில் customer data process செய்யும் AI vendor. Bank Fiduciary; vendor Processor.

Fiduciary-இன் ஏழு core obligations:

**1. Lawful Processing** — personal data valid legal basis-உடன் மட்டும் process செய்யப்படலாம் — primarily consent most commercial processing-க்கு. Legal basis இல்லாமல் personal data process செய்யும் AI சிஸ்டம் unlawfully process செய்கிறது, அதன் technical quality எதுவாக இருந்தாலும்.

**2. Purpose Limitation** — ஒரு purpose-க்கு collected ஆன data another purpose-க்கு separate legal basis இல்லாமல் பயன்படுத்த முடியாது. Customer transaction data (payment processing-க்காக collected) credit risk scoring-க்கு பயன்படுத்தும் AI சிஸ்டம் potentially its stated purpose-க்கு அப்பால் data பயன்படுத்துகிறது.

**3. Data Minimisation** — stated purpose-க்கு necessary ஆன personal data மட்டும் collected செய்யப்பட வேண்டும். AI சிஸ்டம் 15 data fields sufficient ஆக இருந்தால் 50 data fields பயன்படுத்தக்கூடாது.

**4. Accuracy** — Data Fiduciaries AI சிஸ்டங்களில் பயன்படுத்தப்படும் personal data accurate மற்றும் up to date வைக்க ensure செய்ய வேண்டும். இது Pillar 3 (Data Quality Checks) உடன் நேரடியாக connect ஆகிறது.

**5. Data Principal Rights** — data process செய்யப்படும் individuals-க்கு rights உள்ளன: access, correction, erasure, மற்றும் objection. Personal data process செய்யும் AI சிஸ்டம் இந்த rights-க்கு respond செய்யும் திறன் வைத்திருக்க வேண்டும்.

**6. Security Safeguards** — Data Fiduciaries personal data breach-லிருந்து protect செய்ய "reasonable security safeguards" implement செய்ய வேண்டும். இது Pillar 4 (Data Security) உடன் நேரடியாக connect ஆகிறது.

**7. Breach Notification** — personal data breach நடக்கும்போது, Data Fiduciary Data Protection Board மற்றும் affected Data Principals ஆகியோருக்கு notify செய்ய வேண்டும். இது Pillar 8 (Audit Logs) உடன் connect ஆகிறது.

### Consent Architecture

DPDPA 2023-இன் கீழ் Consent: free, specific, informed, unconditional, மற்றும் unambiguous ஆக இருக்க வேண்டும். Pre-ticked box consent அல்ல. Terms and conditions-ல் buried ஆனது informed அல்ல. "We may use your data for various purposes" specific அல்ல.

Consent-ஐ அடிப்படையாகக் கொண்டு personal data process செய்யும் AI சிஸ்டங்களுக்கு — most commercial AI அது — consent specific AI processing purpose-க்கு obtained ஆக வேண்டும். AI recommendation engine AI-based profiling-க்கு consent தேவைப்படுகிறது. AI HR tool AI-assisted assessment-க்கு consent தேவைப்படுகிறது. Basic account registration-க்கு obtained consent AI profiling-க்கு separate consent இல்லாமல் extend செய்யாது.

[BRANCH: "Consent valid ஆக எது ஆக்குகிறது? Consent real என்று எப்படி தெரிந்து கொள்வது?"]
→ Alternative 2: ELI5

### India-இன் Sector Regulators

DPDPA-க்கு மேல், India sector-specific AI governance requirements நான்கு key regulators-இடமிருந்து உள்ளன:

**RBI (Banks, NBFCs, payments):** Board-level AI governance, audit trail, explainability, model validation. RBI-இன் Master Direction on IT Governance 2021 all scheduled commercial banks மற்றும் select NBFCs-க்கு applies செய்கிறது. India-இன் banking sector India-ல் technology professionals-இன் largest employer — RBI-இன் AI governance requirements புரிந்து கொள்வது நேரடி career asset.

**IRDAI (Insurance):** Board level-ல் Information Security Committee, AI சிஸ்டங்கள் உட்பட comprehensive information security framework, third-party AI providers-க்கு mandatory vendor assessment. Insurance AI fastest deployed ஆகும் sector — underwriting, claims, fraud detection, customer service.

**SEBI (Capital markets):** AI/ML governance framework, kill switch, periodic model validation, disclosure. SEBI algorithmic trading systems-க்கு kill switches mandate செய்தது 2012-ல் — India-இன் most experienced AI regulator ஆக்கியது. Fintech அல்லது capital markets-ஐ கருத்தில் கொண்டால், SEBI-இன் framework essential knowledge.

**Companies Act + MCA (All registered companies):** AI உட்பட material risks-க்கு Director accountability. Section 166 (duty of care and diligence) மற்றும் Section 134 (board report on internal controls) AI material business risk ஆக apply செய்கின்றன. அதன் governance architecture புரிந்து கொள்ளாமல் AI deployment approve செய்யும் director duty of diligence discharge செய்யாமல் இருக்கலாம்.

### India-இன் National AI Policy — Trajectory

India-ல் yet comprehensive AI-specific law இல்லை — EU AI Act enact செய்ததைப் போல. India-இன் current AI governance framework enacted DPDPA, sector-specific regulations, மற்றும் NITI Aayog மற்றும் MeitY-இடமிருந்து advisory principles ஆகியவற்றை இணைக்கிறது.

NITI Aayog-இன் "Responsible AI" document seven principles identify செய்கிறது: safety and reliability, equality and non-discrimination, privacy and security, transparency, accountability, மற்றும் protection of positive human values. இவை advisory — law அல்ல — ஆனால் India-இன் regulatory trajectory heading எங்கு உள்ளது என்பதை சமிக்ஞை செய்கின்றன.

Proposed Digital India Act India risk-based classification approach-ஐ நோக்கி நகர்கிறது என்று கூறுகிறது — EU AI Act-ஐ போல. இந்த trajectory புரிந்து கொள்வதன் professional advantage: நீங்கள் இன்று build செய்யும் governance architectures tomorrow-இன் requirements ஐ absorb செய்ய design செய்யப்படலாம், full rebuild இல்லாமல்.

[BRANCH: "எந்த regulator எனக்கு applies செய்கிறது? நான் எந்த rules follow செய்ய வேண்டும் என்று எப்படி தெரிந்து கொள்வது?"]
→ Alternative 3: Examples

### Closing — What to Think About Before Session 8

India-இன் AI-க்கான regulatory environment active, accelerating, மற்றும் consequential. DPDPA law ஆகும். RBI, IRDAI, மற்றும் SEBI requirements in force ஆக உள்ளன. இந்த landscape புரிந்து கொள்ளும் professionals இன்று rare மற்றும் next decade valuable ஆக இருக்கும்.

மூன்று questions:

1. Data Fiduciary மற்றும் Data Processor இடையே வித்தியாசம் என்ன? ஒரு company AI vendor ஐ பயன்படுத்தி அதன் customer data analyse செய்தால், Fiduciary யார், Processor யார்?
2. AI சிஸ்டம் எப்படி design செய்ய வேண்டும் என்பதை நேரடியாக affect செய்யும் மூன்று core DPDPA obligations பெயரிடுங்கள்.
3. ஒரு student சொல்கிறார்: "DPDPA only big companies-க்கு applies செய்கிறது, customer data அதிகம் உள்ளவை." இது accurate ஆக உள்ளதா?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "Data Fiduciary என்றால் என்ன? அது எனக்கு என்ன அர்த்தம்?"
> **Purpose:** restaurant analogy பயன்படுத்தி Fiduciary/Processor distinction விளக்கவும்
> **Duration:** ~2 min

ஒரு restaurant-ஐப் போல யோசித்துப் பாருங்கள்.

**Data Fiduciary** restaurant owner. Owner என்ன food serve செய்ய வேண்டும், எந்த ingredients பயன்படுத்த வேண்டும், menu என்ன இருக்கும் என்பதை தீர்மானிக்கிறார். Owner food-இன் quality மற்றும் safety-க்கு responsible ஆகும். ஒருவர் sick ஆனால், owner accountable ஆகும் — farmer அல்ல, delivery driver அல்ல, chef அல்ல. Owner primary responsibility bears செய்கிறார்.

**Data Processor** chef. Chef owner-இன் instructions-க்கு கீழ் ingredients process செய்கிறார். Chef என்ன cook செய்ய வேண்டும் என்று decide செய்யாது — owner சொல்லும் அதை cook செய்கிறார். Food bad ஆனால், owner responsible ஆகும், chef அல்ல.

இப்போது இதை AI-க்கு apply செய்யுங்கள். ஒரு வங்கி AI சிஸ்டம் deploy செய்ய முடிவு செய்கிறது, customer data analyse செய்ய. வங்கி Data Fiduciary ஆகும் — அது எந்த data process செய்ய வேண்டும் மற்றும் ஏன் என்று தீர்மானிக்கிறது. சிஸ்டத்தை built செய்து operates செய்யும் AI vendor Data Processor ஆகும் — அது வங்கியின் instructions-க்கு கீழ் data process செய்கிறது.

AI சிஸ்டம் DPDPA violate செய்தால் — சொல்ல, proper consent இல்லாமல் customer data பயன்படுத்தினால் — bank Data Protection Board fine செய்யும். Vendor அல்ல. ஏனெனில் வங்கி அந்த data-ஐ அந்த வழியில் பயன்படுத்த முடிவு செய்தது.

ஆனால் vendor-க்கும் obligations உள்ளன. Vendor data-ஐ வங்கியின் instructions-க்கு கீழ் மட்டுமே process செய்ய வேண்டும், security safeguards implement செய்ய வேண்டும், மற்றும் bank-க்கு data principal rights requests respond செய்ய help செய்ய வேண்டும். இருவருக்கும் obligations உள்ளன, Fiduciary-இன் more extensive ஆகும்.

Professional ஆக: AI deploy செய்யும் company-இல் நீங்கள் வேலை செய்தால், உங்கள் company almost always Data Fiduciary ஆகும். நீங்கள் primary legal accountability bears செய்கிறீர்கள். அதனால்தான் AI governance literacy முக்கியமாக உள்ளது — AI technically working மட்டும் அல்ல, compliant என்று ensure செய்ய நீங்கள் தான்.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "Consent valid ஆக எது ஆக்குகிறது? Consent real என்று எப்படி தெரிந்து கொள்வது?"
> **Purpose:** DPDPA-இன் கீழ் valid consent-ஐ simplest terms-ல் விளக்கவும்
> **Duration:** ~2 min

Valid consent பற்றி யோசிக்க மிக எளிய வழி. அது இந்த ஐந்து விஷயங்கள் அனைத்தும் ஆக இருக்க வேண்டும்:

**Free** — நீங்கள் forced அல்லது tricked ஆகவில்லை. ஒரு company சொல்கிறது "agree to our terms or we'll delete your account" — அது free consent அல்ல.

**Specific** — நீங்கள் exactly என்ன ஒப்புக்கொள்கிறீர்கள் என்று தெரியும். "We may use your data for various purposes" specific அல்ல. "We use your purchase history to recommend products you might like" specific ஆகும்.

**Informed** — நீங்கள் actually என்ன consenting செய்கிறீர்கள் என்று புரிந்து கொள்கிறீர்கள். Consent request 40 pages of terms and conditions-ல் fine print-ல் buried ஆக இருந்தால், அது informed அல்ல. Clear, plain-language explanation ஆக இருந்தால், அது informed ஆகும்.

**Unconditional** — ஒன்றுக்கு consent மற்றொன்றுக்கு bundled ஆக வராது. Account create செய்வதற்கு consent AI profiling-க்கு automatically include செய்யாது. ஒவ்வொரு purpose-க்கும் அதன் சொந்த consent தேவைப்படுகிறது.

**Unambiguous** — நீங்கள் clearly agreed. Pre-ticked box ambiguous அல்ல — அது consent-க்கு எதிரானது. நீங்கள் actively ஒரு விஷயம் செய்ய வேண்டும் — "I agree" click செய்யவும், box check செய்யவும், sign செய்யவும் — நீங்கள் consented என்று காட்ட.

AI-க்கான key insight: ஒரு company account sign up செய்யும்போது உங்கள் data collect செய்தால், பின்னர் அந்த data-ஐ AI-க்கு train செய்ய பயன்படுத்தினால் — credit scoring, job screening, medical risk assessment — அது ஒரு separate purpose. Account-signup consent அதை cover செய்யாது. Company AI processing-க்கு separate, specific consent தேவைப்படுகிறது.

India-ல் பெரும்பாலான companies இதை இன்னும் resolve செய்யவில்லை. AI already running ஆக உள்ளது. Consent architecture basic data collection-க்கு designed செய்யப்பட்டது, AI processing-க்கு அல்ல. அந்த gap closing என்பது India-ல் across DPDPA compliance teams-க்கு right now active work.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "எந்த regulator எனக்கு applies செய்கிறது? நான் எந்த rules follow செய்ய வேண்டும் என்று எப்படி தெரிந்து கொள்வது?"
> **Purpose:** different organisations-க்கான regulatory mapping-இன் worked examples
> **Duration:** ~2 min

நான்கு organisations இங்கே, மற்றும் அவற்றின் applicable regulatory frameworks எப்படி map செய்யப்படும்:

**1. AI-powered personal loan processing வழங்கும் ஒரு private sector bank.**
Applicable regulators: **RBI + DPDPA + Companies Act.** RBI-இன் Master Direction on IT Governance board-level AI governance, audit trails, மற்றும் explainability தேவைப்படுகிறது. DPDPA applies செய்கிறது, ஏனெனில் AI personal data process செய்கிறது. Companies Act applies செய்கிறது, ஏனெனில் AI directors account for செய்ய வேண்டிய material operational risk ஆகும்.

**2. AI diagnostics-ஐ B2B service ஆக hospitals-க்கு வழங்கும் ஒரு Series B health-tech startup.**
Applicable regulators: **DPDPA + Companies Act.** Health data DPDPA-இன் கீழ் sensitive personal data ஆகும் — அனைத்து ஏழு obligations apply செய்கின்றன. India-ல் healthcare-specific AI framework currently இல்லை — அது ஒரு regulatory gap. Startup DPDPA-ஐ comply செய்ய வேண்டும் மற்றும் அதன் governance architecture future healthcare AI regulations absorb செய்ய robust enough ஆக உள்ளது என்று ensure செய்ய வேண்டும்.

**3. AI-ஐ motor vehicle claims assessment-க்கு பயன்படுத்தும் ஒரு general insurance company.**
Applicable regulators: **IRDAI + DPDPA + Companies Act.** IRDAI-இன் Information and Cyber Security Guidelines 2023 Information Security Committee, comprehensive security framework, மற்றும் vendor assessment தேவைப்படுகிறது. DPDPA customer claim data-க்கு applies செய்கிறது. Companies Act director accountability-க்கு applies செய்கிறது.

**4. AI-ஐ production quality control-க்கு deploy செய்யும் ஒரு listed manufacturing company.**
Applicable regulators: **Companies Act + SEBI LODR + DPDPA.** Listed company ஆக, SEBI-இன் Listing Obligations and Disclosure Requirements apply செய்கின்றன. Companies Act director accountability-க்கு applies செய்கிறது. DPDPA applies செய்கிறது, employee அல்லது customer data AI-ல் process செய்யப்பட்டால்.

Key insight: **DPDPA மற்றும் Companies Act near-universal.** India-ல் almost every AI deployment-க்கு அவை apply செய்கின்றன. Sector-specific frameworks — RBI, IRDAI, SEBI — industry-ஐ பொறுத்து layers add செய்கின்றன. Sector framework satisfy செய்யும் AI governance architecture almost always DPDPA baseline-ஐ விட satisfies செய்கிறது — vice versa அல்ல.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Data Fiduciary என்றால் என்ன? அது எனக்கு என்ன அர்த்தம்?" | After "Why Regulation Exists" — before DPDPA Obligations | Alt 1: Analogy |
| 2 | "Consent valid ஆக எது ஆக்குகிறது? Consent real என்று எப்படி தெரிந்து கொள்வது?" | After Consent Architecture — before Sector Regulators | Alt 2: ELI5 |
| 3 | "எந்த regulator எனக்கு applies செய்கிறது? நான் எந்த rules follow செய்ய வேண்டும் என்று எப்படி தெரிந்து கொள்வது?" | After National AI Policy — before Closing | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Tamil translation of English v1.0 | Arena Agent |
