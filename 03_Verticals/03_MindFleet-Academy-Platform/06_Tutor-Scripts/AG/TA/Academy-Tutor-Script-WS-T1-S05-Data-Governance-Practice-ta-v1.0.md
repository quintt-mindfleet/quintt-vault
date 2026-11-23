---
title: WS-T1-S05 — Data Governance in Practice — Tutor Script (Tamil)
lesson_id: WS-T1-S05
tier: 1
sequence: 5
language: ta
version: v1.0
status: approved
tutor_style: conversational
source_content: Supabase lessons table (module_id: be67feac-8b76-48ce-8488-41bd40e2b5b2, sequence: 5)
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/06_Delivery-Toolkit/Tier1/WS-T1-S05_Data-Governance-Practice.md
translation_of: Academy-Tutor-Script-WS-T1-S05-Data-Governance-Practice-en-v1.0.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
target_tool: Edge-TTS
recommended_voice: ta-IN-ValluvarNeural (Male) / ta-IN-PallaviNeural (Female)
---


# Tutor Script — WS-T1-S05: Data Governance in Practice (Tamil)

> **இந்த ஸ்கிரிப் என்ன செய்கிறது:** Session 5 கருத்துக்களை உரையாடல் முறையில் கற்பிக்கும் குரல் ஆசிரியர் ஸ்கிரிப் — Eight Pillars-இன் Pillars 5–8 (Access Control, Metadata Management, Compliance Tracking, Audit Logs) மற்றும் எல்லா எட்டு pillars-ம் எப்படி integrated system ஆக செயல்படுகின்றன.
>
> **பயன்படுத்தும் முறை:** Main script முக்கிய கற்பித்தல். Alternatives என்பது பிரிவு புள்ளிகளில் தூண்டப்படுகின்றன.

---

## MAIN SCRIPT

### தொடக்கம் — மீள்பார்வை மற்றும் பாலம்

கடந்த session-இல், நீங்கள் முதல் நான்கு pillars கற்றுக்கொண்டீர்கள்: Data Catalog, Data Lineage, Data Quality Checks, மற்றும் Data Security. Final four-ஐ add செய்வதற்கு முன், நீங்கள் கற்றவற்றை உங்கள் risk registers-உடன் connect செய்யுங்கள். Session 3-இலிருந்து risk register-ஐ வெளியே எடுங்கள். நீங்கள் identify செய்த data-related risks-ஐ கண்டறியவும். ஒவ்வொன்றுக்கும் கேளுங்கள்: Session 4-இன் நான்கு pillars-இல் எது அதை address செய்யும்?

அந்த connection — risk identification மற்றும் architectural response இடையே — A I governance-இன் core ஆகும். இன்று, நீங்கள் Pillars 5 through 8 உடன் picture-ஐ complete செய்கிறீர்கள், பின்னர் organisation-இன் full data governance maturity-ஐ அனைத்து எட்டிலும் assess செய்கிறீர்கள்.

### Pillar 5 — Access Control

Access Control என்பது governance architecture, இது only authorised people — authorised roles-இல் — specific data assets access செய்ய முடியும் என்பதை ensure செய்கிறது, appropriate access level: read, write, modify, delete.

Access control என்பது *"our data is stored securely"* மற்றும் *"only the right people can see and use the right data."* இடையே உள்ள வித்தியாசம். Security (Pillar 4) data-ஐ external threats-லிருந்து safe வைக்கிறது. Access Control data-ஐ internal misuse-லிருந்து safe வைக்கிறது — இது statistically அதிக பொதுவானது.

A I சிஸ்டங்களுக்கு, access control ஒரு specific challenge உருவாக்குகிறது: A I model training-ன் போது large volumes of data-க்கு access தேவைப்படுகிறது — production-ல் அதற்கு தேவைப்படாத data. ஒரு fraud detection model five years of transaction history-ஐ train செய்ய தேவைப்படலாம், production-ல் real-time transaction data-ஐ மட்டுமே தேவைப்படலாம். A I-க்கான Governance-grade access control என்பது training access time-limited, scope-limited, மற்றும் logged ஆகிறது.

மூன்று practical implementation elements: **role-based access** (access individuals-க்கு அல்ல, roles-க்கு granted — permission drift prevent செய்கிறது); **principle of least privilege** (minimum access required, no more); மற்றும் **access review cadence** (permissions periodically reviewed, minimum annually).

[BRANCH: "Security மற்றும் Access Control இடையே வித்தியாசம் என்ன? அவை ஒரே மாதிரி தோன்றுகின்றன."]
→ Alternative 1: Analogy

### Pillar 6 — Metadata Management

Metadata என்பது data-பற்றிய data — descriptions, tags, classifications, மற்றும் context, இது ஒரு data asset என்ன, அதற்கு என்ன அர்த்தம், மற்றும் அதை எப்படி பயன்படுத்த வேண்டும் என்பதை விளக்குகிறது. Metadata Management என்பது metadata-ஐ systematically create, maintain, மற்றும் use செய்வதற்கான governance discipline.

Metadata புரிந்துகொள்ள மிக எளிய வழி: data itself book-இன் contents; metadata library catalog entry — title, author, subject, location, condition. Catalog entry இல்லாமல், book-ஐ find செய்து use செய்வது difficult ஆகும். Metadata இல்லாமல், scale-ல் data-ஐ correctly find செய்து use செய்வது impossible ஆகும்.

A I-க்கு metadata ஏன் முக்கியம்:

**Discovery:** ஒரு new A I model build செய்யும்போது, data scientists organisation across relevant data find செய்ய வேண்டும். Managed metadata இல்லாமல், அவர்கள் weeks searching செலவிடுகிறார்கள். Metadata-rich Data Catalog உடன், அவர்கள் appropriate data hours-ல் find செய்கிறார்கள்.

**Interpretation:** "Score" என்று பெயரிடப்பட்ட ஒரு column metadata இல்லாமல் எதுவும் அர்த்தமில்லை: score of what, on what scale, calculated how, as of what date. Misinterpreted data-ல் trained A I wrong outputs produce செய்யும் — data inaccurate ஆக இருந்ததால் அல்ல, A I wrong meaning கற்றுக்கொண்டதால்.

**Compliance:** D P D P Act 2023-ன் கீழ், organisations எந்த data personal data ஆக உள்ளது என்று தெரிந்திருக்க வேண்டும். Metadata classification — tagging ஒவ்வொரு data asset-ஐ personal/non-personal, sensitive/non-sensitive என்று — organisations D P D P Act compliance scale-ல் manage செய்வது எப்படி.

Metadata Management பெரும்பாலும் least glamorous pillar — அதன் failures invisible. Metadata missing ஆக இருக்கும்போது, data silently misused ஆகிறது. A I wrong outputs produce செய்கிறது மற்றும் யாருக்கும் தெரியாது ஏன். Metadata failure-இன் invisibility தான் அதை dangerous ஆக்குகிறது.

### Pillar 7 — Compliance Tracking

Compliance Tracking என்பது governance process, இது அனைத்து data processing activities — A I training, inference, மற்றும் data flows உட்பட — applicable laws, regulations, மற்றும் internal policies-ஐ comply செய்கின்றனவா என்பதை monitor செய்கிறது, மற்றும் regulatory inspection-க்காக அந்த compliance-ஐ document செய்கிறது.

Compliance ஒரு single moment அல்ல. அது continuous state, monitor செய்யப்படவும் demonstrate செய்யப்படவும் வேண்டும். Day 1-ல் compliant ஆன ஒரு organisation 18 மாதங்கள் பிறகு compliant இல்லாமல் இருக்கலாம் — regulations change ஆகலாம், data flows expand ஆகலாம், அல்லது new processing activities compliance review இல்லாமல் add செய்யப்படலாம்.

Key components: **processing records** (D P D P Act 2023-ன் கீழ், organisations personal data processed ஆனது எது, எந்த purpose-க்கு, எந்த legal basis-உடன் என்பதன் records maintain செய்ய வேண்டும்); **regulatory change monitoring** (laws change ஆகின்றன — compliance tracking change governance modifications தேவைப்படலாம் என்று flags செய்கிறது); **policy adherence monitoring** (internal A I governance policies tracked செய்ய வேண்டும்); மற்றும் **consent management** (D P D P Act-covered A I-க்கு — consent கொடுக்கப்பட்டது, அது எதை cover செய்தது, அது withdrawn ஆனதா என்பதை track செய்வது).

D P D P Act 2023 penalty powers உடன் Data Protection Board establish செய்கிறது. Non-compliance ₹250 crore வரை penalties attract செய்யலாம். Board-ஆல் கேட்கப்படும் போது processing activities-இன் records produce செய்ய முடியாத ஒரு organisation-இடம் Pillar 7 இல்லை. Penalty compliance failure itself-க்கு இருக்கலாம் — அல்லது compliance demonstrate செய்ய முடியாமைக்கும்.

### Pillar 8 — Audit Logs

Audit Logs என்பது data அல்லது A I சிஸ்டத்தில் எடுக்கப்பட்ட ஒவ்வொரு action-இன் comprehensive, tamper-evident records — who accessed what data, when, what they did with it, மற்றும் what the outcome was. Audit logs governance visibility layer, இது மற்ற அனைத்து pillars-ஐயும் verifiable ஆக்குகிறது.

Audit logs இல்லாமல், மற்ற ஒவ்வொரு governance claim ஒரு assertion. Audit logs உடன், governance claims evidence-based ஆகும். வித்தியாசம் matters ஒரு regulator audit செய்யும்போது, ஒரு customer decision challenge செய்யும்போது, ஒரு internal investigation required ஆகும்போது, அல்லது litigation occurs ஆகும்போது.

A I சிஸ்டங்களுக்கு audit logs capture செய்ய வேண்டியவை: **data access logs** (A I சிஸ்டத்தின் ஒவ்வொரு query); **decision logs** (ஒவ்வொரு consequential A I decision — inputs, model version, output, confidence score, human oversight action); **change logs** (model, training data, அல்லது governance policies-க்கு ஒவ்வொரு modification); **incident logs** (ஒவ்வொரு anomaly, escalation, governance exception); மற்றும் **retention requirements** (D P D P Act மற்றும் R B I போன்ற sector regulations-ன் கீழ், specific retention periods apply செய்கின்றன).

[BRANCH: "Audit Logs ஏன் so special? மற்ற pillars-இலிருந்து எது அதை வேறுபடுத்துகிறது?"]
→ Alternative 2: ELI5

### Eight Pillars Integrated System ஆக

நீங்கள் இப்போது அனைத்து எட்டு pillars-ஐயும் வைத்திருக்கிறீர்கள். முக்கியமானது: அவை checklist அல்ல. அவை integrated system. எந்த ஒரு pillar-இலும் gap மற்ற pillars across vulnerabilities propagate செய்யும்.

இப்படி யோசித்துப் பாருங்கள்: உங்களிடம் excellent data quality processes (Pillar 3) இருக்கலாம், ஆனால் quality checks performed-இன் audit logs இல்லை என்றால், அந்த checks happened என்று demonstrate செய்ய முடியாது. உங்கள் A I model only authorised data access செய்தது (Pillar 5) என்று claim செய்யலாம், ஆனால் every data access showing logs இல்லாமல், அந்த claim unverifiable ஆகும். உங்களிடம் great data catalog (Pillar 1) இருக்கலாம், ஆனால் data என்ன அர்த்தம் என்று explaining metadata (Pillar 6) இல்லாமல், catalog just a list of names ஆகும்.

Pillar 8 — Audit Logs — மற்ற அனைத்து pillars-ஐயும் verifiable ஆக்குவது. மற்ற ஒவ்வொரு pillar சரியானதை செய்வது பற்றியது. Pillar 8 சரியானதை செய்தீர்கள் என்று proving பற்றியது.

[BRANCH: "எந்த pillar-ஐ முதலில் fix செய்ய priority செய்வது? ஒன்றை மட்டும் செய்ய முடிந்தால், எது?"]
→ Alternative 3: Examples

### Closing — What to Think About Before Session 6

நீங்கள் இப்போது complete Eight Pillars வைத்திருக்கிறீர்கள். Sessions 4 மற்றும் 5 ஒன்றாக, ஒவ்வொரு A I governance practitioner-ம் use செய்யும் data governance vocabulary-ஐ உங்களுக்கு கொடுத்துள்ளன — மற்றும் ஒவ்வொரு Indian regulator-ம் இப்போது தொடங்கி required செய்கிறது.

மூன்று questions:

1. Pillar 8 (Audit Logs) other seven pillars-இலிருந்து architecturally எப்படி வேறுபட்டது?
2. ஒரு company regulator-க்கு சொல்கிறது: "We comply with D P D P Act requirements for all our A I processing." Regulator records of processing activities கேட்கிறார். அவர்களிடம் அது இல்லை. எந்த pillar fail ஆனது, consequence என்ன?
3. Access Control மற்றும் principle of least privilege இடையே உள்ள தொடர்பு என்ன? A I-specific example ஒன்று கொடுங்கள்.

Session 6-க்கு முன்: இன்றைய full Eight Pillars maturity assessment-ஐ பாருங்கள். A I deployment journey-ல் ஒவ்வொரு pillar-ம் relevant ஆகும் இடத்தைப் பற்றி யோசிக்கவும். Data Quality Build-ன் போது அதிகம் important ஆகிறதா அல்லது Operate-ன் போது? Compliance Tracking Plan-ன் போது அதிகம் important ஆகிறதா அல்லது Deploy-ன் போது? உங்கள் thinking-ஐ கொண்டு வாருங்கள்.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "Security மற்றும் Access Control இடையே வித்தியாசம் என்ன? அவை ஒரே மாதிரி தோன்றுகின்றன."
> **Purpose:** bank analogy பயன்படுத்தி Security மற்றும் Access Control இடையே வித்தியாசத்தை விளக்கவும்
> **Duration:** ~2 min

ஒரு bank-ஐப் போல யோசித்துப் பாருங்கள்.

**Data Security (Pillar 4)** vault. இது bank-இன் assets outsiders — robbers, thieves, natural disasters — லிருந்து protect செய்கிறது. Vault-ல் thick walls, encryption, alarms உள்ளன. அதன் வேலை unauthorised people-ஐ உள்ளே வராமல் தடுப்பது.

**Access Control (Pillar 5)** keycard system. நீங்கள் building-க்குள் வந்த பிறகு, நீங்கள் எந்த rooms உள்ளே செல்ல முடியும்? Vault திறக்க முடியுமா? Loan approve செய்ய முடியுமா? Keycard system ஒவ்வொரு ஊழியருக்கும் access-ஐ limit செய்கிறது — teller cash register-ஐ access செய்ய முடியும், vault access செய்ய முடியாது. Manager vault access செய்ய முடியும், customer accounts access செய்ய முடியாது.

Security மற்றும் Access Control இடையே முக்கிய வித்தியாசம்: Security outsiders-ஐ வெளியே வைக்கிறது. Access Control insiders-ஐ control செய்கிறது. ஒரு bank-இன் vault perfectly secure ஆக இருக்கலாம் — thick walls, encryption, alarms — ஆனால் அதில் வேலை செய்பவர்கள் unauthorised access செய்தால், data breach நடக்கும்.

A I சிஸ்டங்களுக்கு, இது மிகவும் முக்கியம். Data Security A I-க்குத் தேவையான data-ஐ external hackers-லிருந்து protect செய்கிறது. Access Control A I model training data-ஐ internal misuse-லிருந்து protect செய்கிறது — உள்ளே வேலை செய்பவர்கள் training data extract செய்ய முடியாது, production data unauthorised modify செய்ய முடியாது.

Statistics-ல் internal threats external threats விட அதிகம். Access Control அந்த உள்ளிருக்கும் ஆபத்தை address செய்கிறது. அதனால்தான் Pillar 5 Pillar 4-இலிருந்து வேறுபட்டது — அது வெவ்வேறு controls, வெவ்வேறு governance requirements, மற்றும் வெவ்வேறு compliance obligations தேவைப்படுகிறது.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "Audit Logs ஏன் so special? மற்ற pillars-இலிருந்து எது அதை வேறுபடுத்துகிறது?"
> **Purpose:** Audit Logs-ஐ ஏன் special ஆக்குகிறது என்பதை simplest வகையில் விளக்கவும்
> **Duration:** ~2 min

சரி, super simple பதிப்பு. மற்ற ஏழு pillars என்ன செய்கின்றன என்று பாருங்கள்:

Pillar 1 (Data Catalog) data-ஐ வைத்திருக்கிறது. Pillar 2 (Lineage) data எப்படி வந்தது என்று கூறுகிறது. Pillar 3 (Quality) data நல்லதாக உள்ளதா என்று சரிபார்க்கிறது. Pillar 4 (Security) data-ஐ protect செய்கிறது. Pillar 5 (Access Control) யார் data-ஐ access செய்ய முடியும் என்று கட்டுப்படுத்துகிறது. Pillar 6 (Metadata) data என்ன அர்த்தம் என்று விளக்குகிறது. Pillar 7 (Compliance) rules follow செய்கிறதா என்று கண்காணிக்கிறது.

அனைத்தும் "செய்வது" பற்றியவை.

Audit Logs வேறுபட்டது. அது "நீங்கள் செய்தீர்கள்" என்பதை காட்டுகிறது.

உங்கள் bank account statement போல யோசித்துப் பாருங்கள். Account statement-இல் bank-ஐ நம்ப வைப்பதில்லை — அது நிகழ்ந்ததை காட்டுகிறது: நீங்கள் என்ன பணம் செலவழித்தீர்கள், எப்போது, எதற்காக. Audit Logs data and A I சிஸ்டங்களுக்கு அதே போல் — அவை happened என்று காட்டுகின்றன, நம்பவைப்பதில்லை.

Audit Logs இல்லாமல், ஒவ்வொரு governance claim ஒரு assertion. "We have good data quality" — நம்புங்கள். "Our A I only authorised data access செய்கிறது" — நம்புங்கள். "We comply with D P D P Act" — நம்புங்கள்.

Audit Logs உடன், governance claims evidence-based ஆகும். "Here are the quality checks logs — they happened every quarter." "Here are the access logs — only authorised users accessed data." "Here are the compliance records — D P D P Act requirements met."

அதுதான் வித்தியாசம். மற்ற pillars சரியானதை செய்வது பற்றியவை. Audit Logs அதை செய்தீர்கள் என்று proving பற்றியது. Regulators, auditors, மற்றும் courts evidence விரும்புகின்றன — assertions அல்ல. Audit Logs evidence கொடுக்கிறது. அதனால்தான் அது special.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "எந்த pillar-ஐ முதலில் fix செய்ய priority செய்வது? ஒன்றை மட்டும் செய்ய முடிந்தால், எது?"
> **Purpose:** pillars எப்படி priority செய்யப்படுகின்றன என்பதற்கான worked examples
> **Duration:** ~2 min

மூன்று scenarios கொடுப்பேன், மற்றும் ஒவ்வொன்றிலும் எந்த pillar first fix செய்யப்பட வேண்டும்:

**Scenario 1: Startup, Zero Governance, First A I Deployment.**
நீங்கள் ஒரு startup, எந்த governance இல்லை, first A I deployment. Resources limited. எந்த pillar first?

**Answer: Pillar 8 — Audit Logs.** மற்ற எதையும் விட முதலில் audit logs வைத்திருக்கவும். காரணம்: audit logs retrospectively build செய்ய முடியாது — நடந்தது நடந்தது. ஆனால் மற்ற pillars build செய்யலாம். Data Catalog தொடங்கும் இடத்தில் data-ஐ குறைவாக வைத்து catalog செய்யலாம். Lineage partial ஆக இருக்கலாம். Quality checks basic ஆக இருக்கலாம். ஆனால் audit logs — ஒவ்வொரு action recorded ஆக வேண்டும். First deployment முதல் logs இல்லாமல், பின்னர் compliance demonstrate செய்ய முடியாது.

**Scenario 2: Bank, A I Deployment, Audit Trail Missing.**
நீங்கள் ஒரு bank, A I deployment-இல், regulator audit trail கேட்கிறார். உங்களிடம் அது இல்லை. எந்த pillar first fix செய்ய?

**Answer: Pillar 8 — Audit Logs, immediately.** ஆனால் அது retrospectively build செய்ய முடியாது. எனவே immediate fix: deployment halt. Governance architecture விட deployment அதிகம் important அல்ல. Audit trail இல்லாமல் A I deploy செய்ய முடியாது — regulator requirements மற்றும் risk management basic principles இரண்டும். Audit Logs வைத்த பிறகு, deployment resume.

**Scenario 3: Company, D P D P Act Compliance Gap.**
ஒரு company-க்கு D P D P Act compliance gap. Processing records இல்லை, consent management இல்லை. எந்த pillar first?

**Answer: Pillar 7 — Compliance Tracking.** காரணம்: Pillar 7 compliance demonstration-க்கான process. Processing records D P D P Act-இன் legal requirement. Consent management compliance tracking-இன் component. First fix: processing activities-இன் records create செய்யவும் — what data, what purpose, what legal basis. Second fix: consent management system build செய்யவும். Third fix: regulatory change monitoring add செய்யவும்.

Priority-இன் principle: **audit logs retrospectively build செய்ய முடியாது — அவை தொடங்கும் இடத்தில் தொடங்கவும். Compliance tracking immediate legal obligations-க்கு address செய்கிறது — அவை முதலில் செய்யப்பட வேண்டும்.**

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Security மற்றும் Access Control இடையே வித்தியாசம் என்ன? அவை ஒரே மாதிரி தோன்றுகின்றன." | After Pillar 5 — before Pillar 6 | Alt 1: Analogy |
| 2 | "Audit Logs ஏன் so special? மற்ற pillars-இலிருந்து எது அதை வேறுபடுத்துகிறது?" | After Pillar 8 — before Integrated System | Alt 2: ELI5 |
| 3 | "எந்த pillar-ஐ முதலில் fix செய்ய priority செய்வது? ஒன்றை மட்டும் செய்ய முடிந்தால், எது?" | After Integrated System — before Closing | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Tamil translation of English v1.0 | Arena Agent |
