---
title: WS-T1-S04 — Data: The Foundation of Every AI System — Tutor Script (Tamil)
lesson_id: WS-T1-S04
tier: 1
sequence: 4
language: ta
version: v1.0
status: approved
tutor_style: conversational
source_content: Supabase lessons table (module_id: be67feac-8b76-48ce-8488-41bd40e2b5b2, sequence: 4)
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/06_Delivery-Toolkit/Tier1/WS-T1-S04_Data-Foundation.md
translation_of: Academy-Tutor-Script-WS-T1-S04-Data-Foundation-en-v1.0.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
target_tool: Edge-TTS
recommended_voice: ta-IN-ValluvarNeural (Male) / ta-IN-PallaviNeural (Female)
---


# Tutor Script — WS-T1-S04: Data — The Foundation of Every A I System (Tamil)

> **இந்த ஸ்கிரிப் என்ன செய்கிறது:** Session 4 கருத்துக்களை உரையாடல் முறையில் கற்பிக்கும் குரல் ஆசிரியர் ஸ்கிரிப் — Eight Pillars of Data Governance-இன் முதல் நான்கு pillars (Data Catalog, Data Lineage, Data Quality Checks, Data Security) மற்றும் data governance A I trustworthiness-க்கான prerequisite ஆக ஏன் இருக்கிறது என்பது.
>
> **பயன்படுத்தும் முறை:** Main script முக்கிய கற்பித்தல். Alternatives என்பது பிரிவு புள்ளிகளில் தூண்டப்படுகின்றன.

---

## MAIN SCRIPT

### தொடக்கம் — ₹3,000 கோடி டேட்டா அபாயம்

ஒரு கதையுடன் தொடங்குகிறேன். 2012-ல், Knight Capital Group — ஒரு முக்கிய US financial trading firm — ஒரு பகுதி software-ஐ deploy செய்தது, ஒரு data management error காரணமாக, அது unintended trades-ஐ execute செய்யத் தொடங்கியது. 45 நிமிடங்களில், software millions of erroneous trades ஐ execute செய்தது, சுமார் $440 மில்லியன் நஷ்டத்தை ஏற்படுத்தியது. ஒரு நிமிடத்திற்கு சுமார் $10 மில்லியன். Company கிட்டத்தட்ட collapse ஆகியது.

காரணம் ஒரு சிக்கலான A I model error அல்ல. அது ஒரு data மற்றும் configuration management failure: old software code accidentally reactivated ஆனது, அது access செய்யக்கூடாத data-ல் operate செய்தது, அது intended parameters-க்கு வெளியே behave செய்கிறது என்பதை detect செய்ய எந்த mechanism-ம் இல்லை.

அது ஒரு data governance failure. No A I. No machine learning. Just data-ஐ catalogued செய்யவில்லை, lineage track செய்யவில்லை, configuration controlled செய்யவில்லை.

இப்போது நீங்கள் A I சேர்த்தால் என்ன நடக்கும் என்று கற்பனை செய்து பாருங்கள் — data-அடிப்படையில் seconds-ல் thousands of decisions எடுக்கும் ஒரு சிஸ்டம் — data governance இல்லாமல். Potential failure-இன் speed மற்றும் scale orders of magnitude-ல் அதிகரிக்கிறது.

[BRANCH: "Data ஏன் so foundational? எல்லாம் அதை ஏன் சார்ந்திருக்கிறது?"]
→ Alternative 1: Analogy

### Data Governance IS A I Governance ஏன்

A I governance career-ல் நீங்கள் பயன்படுத்தப்போகும் ஒரு phrase இது: *"No A I system is stronger than the governed data beneath it."* அதன் அர்த்தம் என்ன என்பதை சரியாக புரிந்து கொள்ள வேண்டும் — metaphor அல்ல, technical reality ஆக.

A I model data-லிருந்து கற்றுக்கொள்கிறது. அது recognise செய்யும் ஒவ்வொரு pattern, அது எடுக்கும் ஒவ்வொரு prediction, அது produce செய்யும் ஒவ்வொரு recommendation — அனைத்தும் அது trained செய்யப்பட்ட data மற்றும் production-ல் அது process செய்யும் data-லிருந்து derived ஆகிறது.

அந்த data biased ஆக இருந்தால் — model-இன் outputs biased ஆகும். அந்த data unknown provenance உடன் இருந்தால் — model-இன் decisions audit செய்ய முடியாது. அந்த data poor quality ஆக இருந்தால் — model-இன் outputs wrong ஆகும். அந்த data insecure ஆக இருந்தால் — model-இன் operation security vulnerability ஆகும்.

Data governance என்பது data-ஐ trustworthy ஆக்கும் architecture. A I governance trustworthy data-இன் மேல் மட்டுமே சாத்தியமாகும். இதனால்தான் data governance A I governance-இலிருந்து தனி ஒரு concern அல்ல — அது A I governance நிற்கும் foundation.

Sessions 2 மற்றும் 3-ல் data risks identify செய்ய கற்றுக்கொண்டீர்கள். Sessions 4 மற்றும் 5-ல், அவற்றை prevent செய்யும் architecture build செய்ய கற்றுக்கொள்வீர்கள். Eight Pillars Data Risk category-க்கான நேரடி architectural response.

இது வரைபடம்:

- **Pillars 1–4 (இன்று):** Data Catalog, Data Lineage, Data Quality Checks, Data Security
- **Pillars 5–8 (Session 5):** Access Control, Metadata Management, Compliance Tracking, Audit Logs

Eight Pillars-ஐ building-இன் columns போல யோசித்துப் பாருங்கள். எந்த ஒரு pillar-ஐயும் remove செய்தால் building structurally compromised ஆகிறது. Six strong pillars மற்றும் two weak pillars உடன் ஒரு A I சிஸ்டம் six-eighths governed அல்ல — weak pillars இருக்கும் இடங்களில் அது untrustworthy ஆகும்.

### Pillar 1 — Data Catalog

Data Catalog என்பது organisation-இல் உள்ள அனைத்து data assets-இன் விரிவான inventory — what data exists, where it lives, what it contains, who owns it, what it is used for, மற்றும் what classification it carries.

Data Catalog இல்லாமல், A I deploy செய்யும் ஒரு organisation மிக அடிப்படையான governance question-க்கு பதிலளிக்க முடியாது: *"What data are we training this A I on?"* அதற்கு பதிலளிக்க முடியாவிட்டால், A I audit செய்ய முடியாது, compliance demonstrate செய்ய முடியாது, மற்றும் பிரச்சினைகள் எழும்போது identify செய்ய முடியாது.

Data Catalog-இல் உள்ளது: ஒவ்வொரு source-இன் data inventory — databases, spreadsheets, third-party feeds, A P Is — unique identifier, location, owner, மற்றும் description உடன்; sensitivity level-ஆல் data classification; ஒவ்வொரு asset-க்கும் named data ownership; மற்றும் which A I systems each data asset-ஐ use செய்கின்றன என்பதை காட்டும் usage registry.

இங்கே ஒரு உண்மையான consequence. ஒரு large Indian retail company-ஐ ஒரு regulator அவர்களின் A I-driven customer profiling system their customers consent செய்த purposes-க்கு மட்டும் data பயன்படுத்துகிறது என்று demonstrate செய்ய கேட்டது. Company பதிலளிக்க முடியவில்லை. அவர்களிடம் profiling system-க்கு 200 க்கும் மேற்பட்ட data sources contributing ஆகின்றன. Catalog இல்லை. Ownership இல்லை. Classification இல்லை. Regulator-இன் investigation 18 மாதங்கள் எடுத்தது. Compliance cost ₹4 crore. Data Catalog build செய்ய ₹30 lakhs ஆகும். Math straightforward ஆகும்.

### Pillar 2 — Data Lineage

Data Lineage என்பது data-இன் முழுமையான documented history — அது எங்கிருந்து வந்தது, ஒவ்வொரு அடியிலும் எப்படி transformed ஆனது, எந்த சிஸ்டங்கள் அதை processed செய்தன, மற்றும் அது எப்படி அதன் current form-க்கு வந்தது.

Lineage என்பது data itself-இன் audit trail. ஒரு risk officer *"where did this training data come from?"* என்று கேட்டால், lineage origin முதல் current state வரை traceable chain-ஆல் பதிலளிக்க முடியும்.

ஒவ்வொரு A I governance audit — internal auditor, regulator, அல்லது third-party assessor மூலமாக — கேட்கும்: *"How do you know this A I's training data is trustworthy?"* Possible பதில் lineage documentation மட்டுமே. அது இல்லாமல், நீங்கள் *"We believe the data is trustworthy but cannot demonstrate it."* என்று சொல்கிறீர்கள். அது governance answer அல்ல — அது hope.

Lineage things go wrong ஆனால் investigation-ஐயும் enable செய்கிறது. A I model biased outputs produce செய்யத் தொடங்கினால், lineage உங்களை backward trace செய்ய அனுமதிக்கிறது: bias-இன் origin எந்த data source? அந்த data எப்போது introduced ஆனது? எந்த version of the model trained செய்யப்பட்டது? Lineage இல்லாமல், root cause analysis impossible ஆகும்.

[BRANCH: "Lineage database வைத்திருப்பதிலிருந்து எப்படி வேறுபட்டது?"]
→ Alternative 2: ELI5

### Pillar 3 — Data Quality Checks

Data Quality Checks என்பது data completeness, accuracy, consistency, மற்றும் timeliness ஆகியவற்றின் defined standards-ஐ meet செய்கிறதா என்பதை தொடர்ந்து assess செய்வதற்கான systematic processes — மற்றும் below அந்த standards வரும் data-ஐ flag செய்து correct செய்வதற்கான.

Data quality ஒரு time exercise அல்ல. Data time-ல் degrades ஆகிறது: customers addresses மாறுகின்றன, products discontinued ஆகின்றன, சிஸ்டங்கள் incorrectly integrate ஆகின்றன, manual data entry errors introduce செய்கிறது. training time data quality check செய்து production-ல் இல்லாத governance architecture அது erode ஆகும் foundation-அடியில் building செய்கிறது.

Data quality-இன் ஐந்து dimensions:

**Completeness:** அனைத்து required fields உள்ளனவா? 40% fields empty உள்ள ஒரு customer record complete record அல்ல.

**Accuracy:** Data real-world entity-ஐ correctly represent செய்கிறதா? உண்மையில் 320 இருக்கும்போது inventory system 500 units காட்டுவது inaccurate ஆகும். இந்த data-லிருந்து restocking decisions எடுக்கும் A I systematically under-order செய்யும்.

**Consistency:** Same information systems across same way represented ஆகிறதா? C R M-ல் "Mr. Kumar", billing-ல் "Kumar, Rajan", support-ல் "Rajan Kumar" என்ற ஒரு customer ஒரு person-ஐ சுட்டிக்காட்டும் மூன்று வெவ்வேறு data records. Inconsistent data-ல் trained A I அவை same customer என்று recognise செய்யாது.

**Timeliness:** Data current enough ஆக உள்ளதா? 18-month-old financial data-ல் trained credit risk A I current customer circumstances reflect செய்யாது.

**Validity:** Data expected formats-ஐ conform செய்கிறதா? Someone-ஐ 150 years old என்று recording ஒரு date of birth valid அல்ல.

Data Quality Checks training data bias systematically detect செய்வதற்கான mechanism-உம் ஆகும். Well-designed quality check programme demographic distribution audits அடங்கியிருக்கும் — training data A I serve செய்யும் groups across proportionally representative ஆகிறதா என்று checking.

### Pillar 4 — Data Security

Data Security என்பது data-ஐ unauthorised access, breach, corruption, அல்லது loss-லிருந்து protect செய்யும் technical மற்றும் organisational controls-ன் set — collection முதல் disposal வரையிலான அதன் lifecycle throughout.

A I சிஸ்டங்களுக்கு, data security traditional IT சிஸ்டங்களை விட மிகவும் சிக்கலானது, ஏனெனில் A I சிஸ்டங்கள் training-ன் போது large volumes of data-க்கு access தேவைப்படுகிறது — often including personal, financial, அல்லது sensitive information. Governance challenge A I-க்கு தேவையான data access enable செய்வது, data breaches prevent செய்வது.

Key security controls: rest மற்றும் transit-ல் **encryption**; சாத்தியமான இடங்களில் **de-identification and pseudonymisation**; **access minimisation** — A I only the data it needs access செய்கிறது, all available data அல்ல; மற்றும் **breach detection** — A I model training data extract செய்ய query செய்யப்படுகிறதா என்று detect செய்வது உட்பட.

D P D P Act 2023-ன் கீழ், Data Fiduciaries personal data protect செய்ய "reasonable security safeguards" implement செய்ய required. இது ஒரு suggestion அல்ல — penalty provisions உடன் legal obligation. Pillar 4 compliance demonstrate செய்யும் operational architecture.

[BRANCH: "Data security fail ஆனால் என்ன நடக்கும்? Real example காட்ட முடியுமா?"]
→ Alternative 3: Examples

### Closing — What to Think About Before Session 5

நான்கு pillars down. நான்கு மீதம். Session 5-ல், நீங்கள் Eight Pillars முடிக்கிறீர்கள் — Access Control, Metadata Management, Compliance Tracking, மற்றும் Audit Logs. Final pillar, Audit Logs, மற்ற அனைத்தையும் visible மற்றும் verifiable ஆக்குவது. நாம் discuss செய்த ஒவ்வொரு Indian regulator — R B I, I R D A I, S E B I, மற்றும் D P D P Act — explicitly require செய்யும் pillar-உம் அதுதான்.

மூன்று questions:

1. Pillar 8 (Audit Logs) other seven pillars-இலிருந்து architecturally எப்படி வேறுபட்டது?
2. ஒரு company regulator-க்கு சொல்கிறது: "We comply with D P D P Act requirements for all our A I processing." Regulator records of processing activities கேட்கிறார். அவர்களிடம் அது இல்லை. எந்த pillar fail ஆனது, consequence என்ன?
3. Access Control மற்றும் principle of least privilege இடையே உள்ள தொடர்பு என்ன? A I-specific example ஒன்று கொடுங்கள்.

Session 6-க்கு முன்: இன்றைய full Eight Pillars maturity assessment-ஐ பாருங்கள். A I deployment journey-ல் ஒவ்வொரு pillar-ம் relevant ஆகும் இடத்தைப் பற்றி யோசிக்கவும். Data Quality Build-ன் போது அதிகம் important ஆகிறதா அல்லது Operate-ன் போது? Compliance Tracking Plan-ன் போது அதிகம் important ஆகிறதா அல்லது Deploy-ன் போது? உங்கள் thinking-ஐ கொண்டு வாருங்கள்.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "Data ஏன் so foundational? எல்லாம் அதை ஏன் சார்ந்திருக்கிறது?"
> **Purpose:** data foundational ஏன் என்பதை foundation/house analogy பயன்படுத்தி விளக்கவும்
> **Duration:** ~2 min

ஒரு house கட்டுவதைப் போல யோசித்துப் பாருங்கள்.

**Data** என்பது foundation. Foundation இல்லாமல், walls, roof, rooms — எதுவும் நிற்காது. Foundation கடினமானதாக இல்லாவிட்டால், house collapse ஆகிவிடும் — walls crack ஆகும், roof leak ஆகும், rooms tilt ஆகும்.

**A I model** என்பது house. அது data-இன் மேல் நிற்கிறது. Data foundation கடினமானதாக இருந்தால், model strong ஆக இருக்கும். Data foundation weak ஆக இருந்தால் — biased data, stale data, insecure data — model fail ஆகும், அது வேலை செய்வதாக தோன்றினாலும் சரி.

இப்போது Knight Capital story-ஐப் பாருங்கள். அவர்களுக்கு house கட்ட முயன்றார்கள் — ஆனால் foundation-ஐ சரியாக வைக்கவில்லை. Old software code accidentally reactivated ஆனது, data-ஐ incorrectly access செய்தது. Foundation cracked. House collapse ஆனது. $440 மில்லியன் நஷ்டம்.

இந்த analogy data-இன் role-ஐ விளக்குகிறது: data A I-இன் foundation. Foundation தவறாக இருந்தால், A I தவறாக வேலை செய்யும் — அது smart ஆக இருந்தாலும் சரி, well-designed ஆக இருந்தாலும் சரி. Foundation சரியாக இருந்தால், A I reliable ஆக இருக்கும் — அது simple ஆக இருந்தாலும் சரி.

அதனால்தான் "No A I system is stronger than the governed data beneath it" என்று சொல்கிறோம். Foundation governed ஆகும்போதுதான் A I trustworthy ஆகிறது.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "Lineage database வைத்திருப்பதிலிருந்து எப்படி வேறுபட்டது?"
> **Purpose:** Lineage database இலிருந்து எப்படி வேறுபட்டது என்பதை simplest வகையில் விளக்கவும்
> **Duration:** ~2 min

சரி, super simple பதிப்பு. Database என்பது உங்கள் data எங்கு stored ஆகிறது என்பதை சொல்கிறது. Lineage என்பது data எப்படி அந்த இடத்திற்கு வந்தது என்பதை சொல்கிறது.

உங்கள் பையில் ஒரு book இருப்பதாக யோசித்துப் பாருங்கள். Database என்பது அந்த book உங்கள் பையில் இருக்கிறது என்பதை சொல்கிறது. Lineage என்பது book எப்படி அந்த பைக்கு வந்தது — bookstore-ல் வாங்கினீர்கள், friend-இடமிருந்து borrow செய்தீர்கள், library-ல் எடுத்தீர்கள் — மற்றும் bookstore, friend, library எங்கிருந்து வந்தது — என்று சொல்கிறது.

Database இல்லாமல், உங்களுக்கு book இருப்பது தெரியும், ஆனால் அது எப்படி அங்கு வந்தது என்று தெரியாது. Lineage இல்லாமல், உங்களுக்கு data இருப்பது தெரியும், ஆனால் அது எப்படி அந்த வடிவத்தில் வந்தது என்று தெரியாது.

Lineage-இன் முக்கியத்துவம் audit. Regulator *"your A I training data எங்கிருந்து வந்தது?"* என்று கேட்டால், database-இல் stored data பதிலளிக்காது. Lineage trace செய்யும் chain பதிலளிக்கும்: "Customer data 2023-ல் C R M system-ல் இருந்து வந்தது, 2024-ல் cleaning process மூலம் transformed ஆனது, 2025-ல் model training dataset-ஆக சேர்க்கப்பட்டது."

அதுதான் lineage. Database data வைத்திருக்கிறது. Lineage data எப்படி அங்கு வந்தது என்று சொல்கிறது. Audit செய்வதற்கு lineage தேவை.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "Data security fail ஆனால் என்ன நடக்கும்? Real example காட்ட முடியுமா?"
> **Purpose:** data security failure-இன் உண்மையான விளைவுகள் மற்றும் governance-first எப்படி தடுத்திருக்கும் என்பதை காட்டவும்
> **Duration:** ~2 min

இங்கே மூன்று real data security failures, மற்றும் எது தடுத்திருக்கும் என்பது:

**Capital One data breach (2019):** Capital One-இன் ஒரு ஊழியர் customer data — credit card applications-லிருந்து personal information — access செய்ய cloud infrastructure-ல் vulnerability exploit செய்தார். 100 million-க்கும் மேற்பட்ட customers-இன் data compromised ஆனது. காரணம்: access control இல்லாமை — ஒரு single employee-இடம் data access இருந்தது, அவர் அதை abuse செய்தார். Governance-first approach role-based access (access individuals-க்கு அல்ல, roles-க்கு) மற்றும் access minimisation (each role only required data access) அடங்கியிருந்திருக்கும்.

**Twitter data breach (2022):** Hackers Twitter-இன் internal tools access செய்தார்கள், high-profile accounts-ஐ control செய்ய. காரணம்: internal systems access control weak ஆக இருந்தது, social engineering பயன்படுத்தி. Governance-first approach authentication மற்றும் access review cadence அடங்கியிருந்திருக்கும்.

**Training data extraction attack:** ஆராய்ச்சியாளர்கள் demonstrate செய்தார்கள் A I model-ஐ adversarial queries-ஆல் query செய்து training data-ல் personal information extract செய்ய முடியும் என்று. Model confidential customer data "memorised" செய்திருந்தது, attackers-இன் queries-க்கு responses-ல் leak செய்தது. Governance-first approach breach detection அடங்கியிருந்திருக்கும் — model training data extract செய்ய query செய்யப்படுகிறதா என்று detect செய்வது — மற்றும் de-identification and pseudonymisation training data-ஐ protect செய்வது.

Pattern அனைத்து failures-இலும்: **access controls inadequate, monitoring absent, breach detection missing.** Governance-first A I data security failures prevent செய்யாது — அவை occur ஆனால், detect செய்யப்படுகின்றன, respond செய்யப்படுகின்றன, மற்றும் damage contain செய்யப்படுகின்றன.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Data ஏன் so foundational? எல்லாம் அதை ஏன் சார்ந்திருக்கிறது?" | After Opening — before "Why Data Governance IS A I Governance" | Alt 1: Analogy |
| 2 | "Lineage database வைத்திருப்பதிலிருந்து எப்படி வேறுபட்டது?" | After Pillar 2 — before Pillar 3 | Alt 2: ELI5 |
| 3 | "Data security fail ஆனால் என்ன நடக்கும்? Real example காட்ட முடியுமா?" | After Pillar 4 — before Closing | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Tamil translation of English v1.0 | Arena Agent |
