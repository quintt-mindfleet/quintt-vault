---
title: WS-T1-S05 — Data Governance in Practice — Tutor Script (Malayalam)
lesson_id: WS-T1-S05
tier: 1
sequence: 5
language: ml
version: v1.0
status: approved
tutor_style: conversational
source_content: Supabase lessons table (module_id: be67feac-8b76-48ce-8488-41bd40e2b5b2, sequence: 5)
source_vault: 03_Verticals/02_MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-S05_Data-Governance-Practice.md
translation_of: Academy-Tutor-Script-WS-T1-S05-Data-Governance-Practice-en-v1.0.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)
---


# Tutor Script — WS-T1-S05: Data Governance in Practice (Malayalam)

> **ഈ ஸ்கிரிப் എന്ത് செய்கிறது:** Session 5 கருத்துக்களை உரையாடல் முறையில் கற்பிக்கும் குரல் ஆசிரியர் ஸ்கிரிப் — Eight Pillars-இன் Pillars 5–8 (Access Control, Metadata Management, Compliance Tracking, Audit Logs) மற்றும் எல்லா எட்டு pillars-ம் எப்படி integrated system ஆக செயல்படுகின்றன.
>
> **பயன்படுத்தும் முறை:** Main script പ്രധാന கற்பித்தல். Alternatives എൻ്റെபது பிரிவு புள்ளிகளில் தூண்டப்படுகின்றன.

---

## MAIN SCRIPT

### തുടക്കം — மீள்பார்வை மற்றும் பாலம்

கடந்த session-இல், நீங்கள் முதல் ഞാൻகு pillars கற்றுக்கொண்டீர்கள்: Data Catalog, Data Lineage, Data Quality Checks, மற்றும் Data Security. Final four-നെ add செய்வதற்கு முன், நீங்கள் கற்றவற்றை உங்கள் risk registers-உடன் connect ചെയ്യാൻுங்கள். Session 3-இலிருந்து risk register-നെ வெளியே எடுங்கள். நீங்கள் identify செய்த data-related risks-നെ கண்டறியவும். ஒவ்வொன்றுக்கும் கேளுங்கள்: Session 4-இன் ഞാൻகு pillars-இல் எது அதை address ചെയ്യാൻும்?

ആ connection — risk identification மற்றும் architectural response இடையே — A I governance-இன் core ஆகும். இன்று, நீங்கள் Pillars 5 through 8 உடன் picture-നെ complete செய்கிறீர்கள், பின்னர் organisation-இன் full data governance maturity-നെ அனைத்து எட்டிலும் assess செய்கிறீர்கள்.

### Pillar 5 — Access Control

Access Control എൻ്റെபது governance architecture, இது only authorised people — authorised roles-இல் — specific data assets access ചെയ്യാൻ முடியும் എൻ്റെபதை ensure செய்கிறது, appropriate access level: read, write, modify, delete.

Access control എൻ്റെபது *"our data is stored securely"* மற்றும் *"only the right people can see and use the right data."* இடையே உள்ள வித்தியாசம். Security (Pillar 4) data-നെ external threats-லிருந்து safe வைக்கிறது. Access Control data-നെ internal misuse-லிருந்து safe வைக்கிறது — இது statistically அதிக பொதுவானது.

A I சிஸ்டங்களுக்கு, access control ஒரு specific challenge സൃഷ്ടിക്കാൻுகிறது: A I model training-ன் போது large volumes of data-க்கு access தேவைப்படுகிறது — production-ல் அதற்கு தேவைப்படாத data. ஒரு fraud detection model five years of transaction history-നെ train ചെയ്യാൻ தேவைப்படலாம், production-ல் real-time transaction data-നെ மட்டுமே தேவைப்படலாம். A I-க்கான Governance-grade access control എൻ്റെபது training access time-limited, scope-limited, மற்றும் logged ஆகிறது.

மூன்று practical implementation elements: **role-based access** (access individuals-க்கு അല്ല, roles-க்கு granted — permission drift prevent செய்கிறது); **principle of least privilege** (minimum access required, no more); மற்றும் **access review cadence** (permissions periodically reviewed, minimum annually).

[BRANCH: "Security மற்றும் Access Control இடையே வித்தியாசம் എന്ത്? அவை ஒரே மாதிரி தோன்றுகின்றன."]
→ Alternative 1: Analogy

### Pillar 6 — Metadata Management

Metadata എൻ്റെபது data-பற்றிய data — descriptions, tags, classifications, மற்றும் context, இது ஒரு data asset എന്ത്, அதற்கு എന്ത് அர்த்தம், மற்றும் அதை எப்படி பயன்படுத்த வேண்டும் എൻ്റെபதை விளக்குகிறது. Metadata Management എൻ്റെபது metadata-നെ systematically create, maintain, மற்றும் use செய்வதற்கான governance discipline.

Metadata புரிந்துகொள்ள மிக எளிய வழி: data itself book-இன் contents; metadata library catalog entry — title, author, subject, location, condition. Catalog entry இல்லாமல், book-നെ find செய்து use செய்வது difficult ஆகும். Metadata இல்லாமல், scale-ல் data-നെ correctly find செய்து use செய்வது impossible ஆகும்.

A I-க்கு metadata ஏன் முக்கியம்:

**Discovery:** ஒரு new A I model build ചെയ്യുന്നபோது, data scientists organisation across relevant data find ചെയ്യാൻ வேண்டும். Managed metadata இல்லாமல், அவர்கள் weeks searching செலவிடுகிறார்கள். Metadata-rich Data Catalog உடன், அவர்கள் appropriate data hours-ல் find செய்கிறார்கள்.

**Interpretation:** "Score" എൻ്റെறு பெயரிடப்பட்ட ஒரு column metadata இல்லாமல் ഏത്வும் அர்த்தமில்லை: score of what, on what scale, calculated how, as of what date. Misinterpreted data-ல் trained A I wrong outputs produce ചെയ്യാൻும் — data inaccurate ஆக இருந்ததால் അല്ല, A I wrong meaning கற்றுக்கொண்டதால்.

**Compliance:** D P D P Act 2023-ன் கீழ், organisations ഏത് data personal data ஆக உள்ளது എൻ്റെறு தெரிந்திருக்க வேண்டும். Metadata classification — tagging ஒவ்வொரு data asset-നെ personal/non-personal, sensitive/non-sensitive എൻ്റെறு — organisations D P D P Act compliance scale-ல் manage செய்வது எப்படி.

Metadata Management பெரும்பாலும் least glamorous pillar — அதன் failures invisible. Metadata missing ஆக ഉണ്ടാകുംபோது, data silently misused ஆகிறது. A I wrong outputs produce செய்கிறது மற்றும் ആർക്ക്ம் தெரியாது ஏன். Metadata failure-இன் invisibility தான் அதை dangerous ஆக்குகிறது.

### Pillar 7 — Compliance Tracking

Compliance Tracking എൻ്റെபது governance process, இது அனைத்து data processing activities — A I training, inference, மற்றும் data flows உட்பட — applicable laws, regulations, மற்றும் internal policies-നെ comply செய்கின்றனவா എൻ്റെபதை monitor செய்கிறது, மற்றும் regulatory inspection-க்காக ആ compliance-നെ document செய்கிறது.

Compliance ஒரு single moment അല്ല. அது continuous state, monitor செய்யப்படவும் demonstrate செய்யப்படவும் வேண்டும். Day 1-ல் compliant ஆன ஒரு organisation 18 மாதங்கள் பிறகு compliant இல்லாமல் இருக்கலாம் — regulations change ஆகலாம், data flows expand ஆகலாம், அல்லது new processing activities compliance review இல்லாமல் add செய்யப்படலாம்.

Key components: **processing records** (D P D P Act 2023-ன் கீழ், organisations personal data processed ஆனது எது, ഏത് purpose-க்கு, ഏത് legal basis-உடன் എൻ്റെபதன் records maintain ചെയ്യാൻ வேண்டும்); **regulatory change monitoring** (laws change ஆகின்றன — compliance tracking change governance modifications தேவைப்படலாம் എൻ്റെறு flags செய்கிறது); **policy adherence monitoring** (internal A I governance policies tracked ചെയ്യാൻ வேண்டும்); மற்றும் **consent management** (D P D P Act-covered A I-க்கு — consent கொடுக்கப்பட்டது, அது எதை cover செய்தது, அது withdrawn ஆனதா എൻ്റെபதை track செய்வது).

D P D P Act 2023 penalty powers உடன் Data Protection Board establish செய்கிறது. Non-compliance ₹250 crore வரை penalties attract செய்யலாம். Board-ஆல் கேட்கப்படும் போது processing activities-இன் records produce ചെയ്യാൻ முடியாத ஒரு organisation-இடம் Pillar 7 இல்லை. Penalty compliance failure itself-க்கு இருக்கலாம் — அல்லது compliance demonstrate ചെയ്യാൻ முடியாமைக்கும்.

### Pillar 8 — Audit Logs

Audit Logs എൻ്റെபது data அல்லது A I சிஸ்டத்தில் எடுக்கப்பட்ட ஒவ்வொரு action-இன் comprehensive, tamper-evident records — who accessed what data, when, what they did with it, மற்றும் what the outcome was. Audit logs governance visibility layer, இது மற்ற அனைத்து pillars-ஐயும் verifiable ஆக்குகிறது.

Audit logs இல்லாமல், மற்ற ஒவ்வொரு governance claim ஒரு assertion. Audit logs உடன், governance claims evidence-based ஆகும். வித்தியாசம் matters ஒரு regulator audit ചെയ്യുന്നபோது, ஒரு customer decision challenge ചെയ്യുന്നபோது, ஒரு internal investigation required ആകുന്നുபோது, அல்லது litigation occurs ആകുന്നുபோது.

A I சிஸ்டங்களுக்கு audit logs capture ചെയ്യാൻ வேண்டியவை: **data access logs** (A I சிஸ்டத்தின் ஒவ்வொரு query); **decision logs** (ஒவ்வொரு consequential A I decision — inputs, model version, output, confidence score, human oversight action); **change logs** (model, training data, அல்லது governance policies-க்கு ஒவ்வொரு modification); **incident logs** (ஒவ்வொரு anomaly, escalation, governance exception); மற்றும் **retention requirements** (D P D P Act மற்றும் R B I போன்ற sector regulations-ன் கீழ், specific retention periods apply ചെയ്യുന്നു).

[BRANCH: "Audit Logs ஏன் so special? மற்ற pillars-இலிருந்து எது அதை வேறுபடுத்துகிறது?"]
→ Alternative 2: ELI5

### Eight Pillars Integrated System ஆக

நீங்கள் இப்போது அனைத்து எட்டு pillars-ஐயும் வைத்திருக்கிறீர்கள். முக்கியமானது: அவை checklist അല്ല. அவை integrated system. ഏത് ஒரு pillar-இலும் gap மற்ற pillars across vulnerabilities propagate ചെയ്യാൻும்.

இப்படி யோசித்துப் பாருங்கள்: உங்களிடம் excellent data quality processes (Pillar 3) இருக்கலாம், ஆனால் quality checks performed-இன் audit logs இல்லை എൻ്റെறால், ആ checks happened എൻ്റെறு demonstrate ചെയ്യാൻ முடியாது. உங்கள் A I model only authorised data access செய்தது (Pillar 5) എൻ്റെறு claim செய்யலாம், ஆனால் every data access showing logs இல்லாமல், ആ claim unverifiable ஆகும். உங்களிடம் great data catalog (Pillar 1) இருக்கலாம், ஆனால் data എന്ത് அர்த்தம் എൻ്റെறு explaining metadata (Pillar 6) இல்லாமல், catalog just a list of names ஆகும்.

Pillar 8 — Audit Logs — மற்ற அனைத்து pillars-ஐயும் verifiable ஆக்குவது. மற்ற ஒவ்வொரு pillar ശരിயானதை செய்வது பற்றியது. Pillar 8 ശരിயானதை செய்தீர்கள் എൻ്റെறு proving பற்றியது.

[BRANCH: "ഏത് pillar-നെ முதலில் fix ചെയ്യാൻ priority செய்வது? ஒன்றை மட்டும் ചെയ്യാൻ முடிந்தால், எது?"]
→ Alternative 3: Examples

### Closing — What to Think About Before Session 6

நீங்கள் இப்போது complete Eight Pillars வைத்திருக்கிறீர்கள். Sessions 4 மற்றும் 5 ஒன்றாக, ஒவ்வொரு A I governance practitioner-ம் use ചെയ്യാൻும் data governance vocabulary-നെ உங்களுக்கு கொடுத்துள்ளன — மற்றும் ஒவ்வொரு Indian regulator-ம் இப்போது தொடங்கி required செய்கிறது.

மூன்று questions:

1. Pillar 8 (Audit Logs) other seven pillars-இலிருந்து architecturally எப்படி வேறுபட்டது?
2. ஒரு company regulator-க்கு சொல்கிறது: "We comply with D P D P Act requirements for all our A I processing." Regulator records of processing activities கேட்கிறார். அவர்களிடம் அது இல்லை. ഏത് pillar fail ஆனது, consequence എന്ത്?
3. Access Control மற்றும் principle of least privilege இடையே உள்ள தொடர்பு എന്ത്? A I-specific example ஒன்று கொடுங்கள்.

Session 6-க்கு முன்: இன்றைய full Eight Pillars maturity assessment-നെ பாருங்கள். A I deployment journey-ல் ஒவ்வொரு pillar-ம் relevant ஆகும் இடத்தைப் பற்றி யோசிக்கவும். Data Quality Build-ன் போது அதிகம் important ஆகிறதா அல்லது Operate-ன் போது? Compliance Tracking Plan-ன் போது அதிகம் important ஆகிறதா அல்லது Deploy-ன் போது? உங்கள் thinking-നെ கொண்டு வாருங்கள்.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "Security மற்றும் Access Control இடையே வித்தியாசம் എന്ത്? அவை ஒரே மாதிரி தோன்றுகின்றன."
> **Purpose:** bank analogy பயன்படுத்தி Security மற்றும் Access Control இடையே வித்தியாசத்தை விளக்கவும்
> **Duration:** ~2 min

ஒரு bank-ஐப் போல யோசித்துப் பாருங்கள்.

**Data Security (Pillar 4)** vault. இது bank-இன் assets outsiders — robbers, thieves, natural disasters — லிருந்து protect செய்கிறது. Vault-ல் thick walls, encryption, alarms ഉണ്ട്. அதன் வேலை unauthorised people-നെ உள்ளே வராமல் தடுப்பது.

**Access Control (Pillar 5)** keycard system. நீங்கள் building-ലേക്ക്ள் வந்த பிறகு, நீங்கள் ഏത് rooms உள்ளே செல்ல முடியும்? Vault திறக்க முடியுமா? Loan approve ചെയ്യാൻ முடியுமா? Keycard system ஒவ்வொரு ஊழியருக்கும் access-നെ limit செய்கிறது — teller cash register-നെ access ചെയ്യാൻ முடியும், vault access ചെയ്യാൻ முடியாது. Manager vault access ചെയ്യാൻ முடியும், customer accounts access ചെയ്യാൻ முடியாது.

Security மற்றும் Access Control இடையே പ്രധാന வித்தியாசம்: Security outsiders-നെ வெளியே வைக்கிறது. Access Control insiders-നെ control செய்கிறது. ஒரு bank-இன் vault perfectly secure ஆக இருக்கலாம் — thick walls, encryption, alarms — ஆனால் அதில் வேலை செய்பவர்கள் unauthorised access செய்தால், data breach நடக்கும்.

A I சிஸ்டங்களுக்கு, இது மிகவும் முக்கியம். Data Security A I-ലേക്ക്த் தேவையான data-നെ external hackers-லிருந்து protect செய்கிறது. Access Control A I model training data-നെ internal misuse-லிருந்து protect செய்கிறது — உள்ளே வேலை செய்பவர்கள் training data extract ചെയ്യാൻ முடியாது, production data unauthorised modify ചെയ്യാൻ முடியாது.

Statistics-ல் internal threats external threats விட அதிகம். Access Control ആ உள்ளிருக்கும் ஆபத்தை address செய்கிறது. அதனால்தான் Pillar 5 Pillar 4-இலிருந்து வேறுபட்டது — அது வெவ்வேறு controls, வெவ்வேறு governance requirements, மற்றும் வெவ்வேறு compliance obligations தேவைப்படுகிறது.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "Audit Logs ஏன் so special? மற்ற pillars-இலிருந்து எது அதை வேறுபடுத்துகிறது?"
> **Purpose:** Audit Logs-നെ ஏன் special ஆக்குகிறது എൻ്റെபதை simplest வகையில் விளக்கவும்
> **Duration:** ~2 min

சரி, super simple பதிப்பு. மற்ற ஏழு pillars എന്ത് ചെയ്യുന്നു എൻ്റെறு பாருங்கள்:

Pillar 1 (Data Catalog) data-നെ வைத்திருக்கிறது. Pillar 2 (Lineage) data எப்படி வந்தது എൻ്റെறு கூறுகிறது. Pillar 3 (Quality) data நல்லதாக உள்ளதா എൻ്റെறு ശരിபார்க்கிறது. Pillar 4 (Security) data-നെ protect செய்கிறது. Pillar 5 (Access Control) யார் data-നെ access ചെയ്യാൻ முடியும் എൻ്റെறு கட்டுப்படுத்துகிறது. Pillar 6 (Metadata) data എന്ത് அர்த்தம் എൻ്റെறு விளக்குகிறது. Pillar 7 (Compliance) rules follow செய்கிறதா എൻ്റെறு கண்காணிக்கிறது.

அனைத்தும் "செய்வது" பற்றியவை.

Audit Logs வேறுபட்டது. அது "நீங்கள் செய்தீர்கள்" എൻ്റെபதை காட்டுகிறது.

உங்கள் bank account statement போல யோசித்துப் பாருங்கள். Account statement-இல் bank-നെ நம்ப வைப்മറുപടിலை — அது நிகழ்ந்ததை காட்டுகிறது: நீங்கள் എന്ത് பணம் செலவழித்தீர்கள், எப்போது, எதற்காக. Audit Logs data and A I சிஸ்டங்களுக்கு அதே போல் — அவை happened എൻ്റെறு காட்டுகின்றன, நம்பவைப்മറുപടിலை.

Audit Logs இல்லாமல், ஒவ்வொரு governance claim ஒரு assertion. "We have good data quality" — நம்புங்கள். "Our A I only authorised data access செய்கிறது" — நம்புங்கள். "We comply with D P D P Act" — நம்புங்கள்.

Audit Logs உடன், governance claims evidence-based ஆகும். "Here are the quality checks logs — they happened every quarter." "Here are the access logs — only authorised users accessed data." "Here are the compliance records — D P D P Act requirements met."

അത്தான் வித்தியாசம். மற்ற pillars ശരിயானதை செய்வது பற்றியவை. Audit Logs அதை செய்தீர்கள் എൻ്റെறு proving பற்றியது. Regulators, auditors, மற்றும் courts evidence விரும்புகின்றன — assertions അല്ല. Audit Logs evidence கொடுக்கிறது. அதனால்தான் அது special.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "ഏത് pillar-നെ முதலில் fix ചെയ്യാൻ priority செய்வது? ஒன்றை மட்டும் ചെയ്യാൻ முடிந்தால், எது?"
> **Purpose:** pillars எப்படி priority செய்யப்படுகின்றன എൻ്റെபதற்கான worked examples
> **Duration:** ~2 min

மூன்று scenarios கொடுப்பேன், மற்றும் ஒவ்வொன்றிலும் ഏത് pillar first fix செய்யப்பட வேண்டும்:

**Scenario 1: Startup, Zero Governance, First A I Deployment.**
நீங்கள் ஒரு startup, ഏത് governance இல்லை, first A I deployment. Resources limited. ഏത് pillar first?

**Answer: Pillar 8 — Audit Logs.** மற்ற எதையும் விட முதலில் audit logs வைத்திருக்கவும். காரணம்: audit logs retrospectively build ചെയ്യാൻ முடியாது — நடந்தது நடந்தது. ஆனால் மற்ற pillars build செய்யலாம். Data Catalog தொடங்கும் இடத்தில் data-നെ குறைவாக வைத்து catalog செய்யலாம். Lineage partial ஆக இருக்கலாம். Quality checks basic ஆக இருக்கலாம். ஆனால் audit logs — ஒவ்வொரு action recorded ஆக வேண்டும். First deployment முதல் logs இல்லாமல், பின்னர் compliance demonstrate ചെയ്യാൻ முடியாது.

**Scenario 2: Bank, A I Deployment, Audit Trail Missing.**
நீங்கள் ஒரு bank, A I deployment-இல், regulator audit trail கேட்கிறார். உங்களிடம் அது இல்லை. ഏത് pillar first fix ചെയ്യാൻ?

**Answer: Pillar 8 — Audit Logs, immediately.** ஆனால் அது retrospectively build ചെയ്യാൻ முடியாது. எனவே immediate fix: deployment halt. Governance architecture விட deployment அதிகம் important അല്ല. Audit trail இல்லாமல் A I deploy ചെയ്യാൻ முடியாது — regulator requirements மற்றும் risk management basic principles இரண்டும். Audit Logs வைத்த பிறகு, deployment resume.

**Scenario 3: Company, D P D P Act Compliance Gap.**
ஒரு company-க்கு D P D P Act compliance gap. Processing records இல்லை, consent management இல்லை. ഏത് pillar first?

**Answer: Pillar 7 — Compliance Tracking.** காரணம்: Pillar 7 compliance demonstration-க்கான process. Processing records D P D P Act-இன் legal requirement. Consent management compliance tracking-இன் component. First fix: processing activities-இன் records create செய்யவும் — what data, what purpose, what legal basis. Second fix: consent management system build செய்யவும். Third fix: regulatory change monitoring add செய்யவும்.

Priority-இன் principle: **audit logs retrospectively build ചെയ്യാൻ முடியாது — அவை தொடங்கும் இடத்தில் தொடங்கவும். Compliance tracking immediate legal obligations-க்கு address செய்கிறது — அவை முதலில் செய்யப்பட வேண்டும்.**

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Security மற்றும் Access Control இடையே வித்தியாசம் എന്ത്? அவை ஒரே மாதிரி தோன்றுகின்றன." | After Pillar 5 — before Pillar 6 | Alt 1: Analogy |
| 2 | "Audit Logs ஏன் so special? மற்ற pillars-இலிருந்து எது அதை வேறுபடுத்துகிறது?" | After Pillar 8 — before Integrated System | Alt 2: ELI5 |
| 3 | "ഏത് pillar-നെ முதலில் fix ചെയ്യാൻ priority செய்வது? ஒன்றை மட்டும் ചെയ്യാൻ முடிந்தால், எது?" | After Integrated System — before Closing | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Tamil translation of English v1.0 | Arena Agent |
