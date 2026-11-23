---
title: WS-T2-S11 — DPDPA 2023 — Tutor Script (Hindi)
lesson_id: WS-T2-S11
tier: 2
sequence: 11
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: Supabase lessons table (module_id: 63279157-37c2-4475-8f90-56b3b439d7aa, sequence: 11)
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/06_Delivery-Toolkit/Tier2/ws-t2-s11-lesson.md
translation_of: Academy-Tutor-Script-WS-T2-S11-DPDPA-2023-en-v1.0.md
estimated_audio_duration: 13 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
---

# Tutor Script — WS-T2-S11: D P D P A 2023 (Hindi)

> **यह स्क्रिपट क्या करता है:** Session 11 concepts को conversational voice tutor script — Digital Personal Data Protection Act 2023 (D P D P Act), India की data protection law और A I systems में उसका implications की full depth.
>
> **उपयोग विधि:** Main script primary teaching है। Alternatives specific branching points पर triggered होती हैं।

---

## MAIN SCRIPT

### शुरुआत — India's Data Protection Law

Session 10 eight pillars of data governance sikhaya था। अब aap एक सबसे important compliance pillar में गहरे जाते हैं: the Digital Personal Data Protection Act 2023 — the D P D P Act. यह India की data protection law है, और A I systems personal data कैसे process करते हैं यह control करती है।

D P D P Act 11 August 2023 में enacted किया गया था। यह personal data — एक individual को identify करने वाला data — protection का एक framework establish करती है। यह A I law नहीं है, लेकिन यह A I systems को उनके data pipelines के through control करती है। Har A I system jo personal data process करता है — और यह most A I systems हैं — D P D P Act का compliance करना होता है।

### The D P D P Act's Core Principles

D P D P Act सात core principles establish करती है:

**1. Consent:** Personal data सिर्फ़ individual (the "Data Principal") की consent के साथ process किया जा सकता है। Consent free, specific, informed, unconditional, और unambiguous होनी चाहिए।

**2. Purpose Limitation:** Data सिर्फ़ वह purpose के लिए process किया जा सकता है जिसके लिए collect किया गया था। Credit scoring के लिए data collect किया है तो marketing के लिए use नहीं कर सकते।

**3. Data Minimisation:** सिर्फ़ वह data collect किया जा सकता है jo stated purpose के लिए ज़रूरी है। Credit scoring income और credit history चाहिए तो individual की medical records collect नहीं कर सकते।

**4. Data Accuracy:** Data accurate और complete होना चाहिए। Inaccurate data incorrect A I decisions का कारण ban सकता है।

**5. Data Retention Limitation:** Data सिर्फ़ stated purpose के लिए ज़रूरी duration तक retain किया जा सकता है। उसके बाद, यह deleted ya anonymised होना चाहिए।

**6. Security Safeguards:** Data appropriate security measures के साथ protect किया जा सकता है। Breaches notified किए जा सकते हैं।

**7. Accountability:** Personal data process करने वाला entity (the "Data Fiduciary") compliance के लिए accountable है। Data Fiduciary को certain cases में Data Protection Officer designate करना होता है।

### The D P D P Act and A I Systems

D P D P Act directly A I को regulate नहीं करती। यह data processing को regulate करती है। लेकिन A I systems data-intensive हैं — यह personal data input में लेती हैं, personal data output में produce करती हैं, और training pipelines में personal data maintain करती हैं। D P D P Act har stage को control करती है:

**Training Data:** A I models को train करने के लिए use होने वाला personal data consent के साथ process होना चाहिए। Training data में consent के बिना personal data है — customer names, email addresses, purchase history — तो A I system का training D P D P Act का violation है।

**Input Data:** A I system receive करने वाला personal data consent और purpose limitation के साथ process होना चाहिए। Income और credit history data receive करने वाला A I credit scoring system us specific purpose के लिए consent obtained किया होना चाहिए।

**Output Data:** A I system का output में personal data ho सकता है। A I system personal data वाला personalised recommendations generate करती है तो output processing D P D P Act का compliance करना होता है।

**Model Memory:** Personal data का "memory" maintain करने वाला A I systems — conversation history, preference data, behavioural patterns — D P D P Act की retention limitation का compliance करना होता है। System personal data ज़रूरी नहीं होने तक retain करती है तो यह Act का violation है।

### The D P D P Act's Extraterritorial Reach

E U A I Act जैसे, D P D P Act extraterritorial provisions हैं। यह apply करती है:
1. India में personal data का process करना
2. India से बाहर personal data का process करना, अगर Indian data principals को offer किया जा रहा है

Isska मतलब है — Singapore ya US में developed A I system — jo Indian customers का personal data process करता है — D P D P Act का compliance करना होता है। Act data को follow करती है, organisation को नहीं।

[BRANCH: "How does the D P D P Act compare to GDPR? Are they the same?"]
→ Alternative 1: Analogy

### Enterprise Case Study — N B F C A I Compliance

एक 480 करोड़ रुपये Indian N B F C A I credit scoring system deploy किया। N B F C को har stage पर D P D P Act का compliance करना pada:

**Consent:** Borrowers na ही उनका personal data (income, credit history, employment details) process करने के लिए consent दिया — credit scoring के specific purpose के लिए। Consent एक clear, informed consent form के through obtained किया गया — terms and conditions में नहीं dabaya गया।

**Purpose Limitation:** N B F C ne borrower data सिर्फ़ credit scoring के लिए use किया। Marketing, cross-selling, ya other purposes के लिए data use नहीं किया। N B F C credit scoring और marketing के लिए separate data pipelines maintain किए — data को purposes के बीच share नहीं किया।

**Data Minimisation:** N B F C ne सिर्फ़ credit scoring के लिए ज़रूरी data collect किया। Medical records, political opinions, ya other data not relevant to credit assessment collect नहीं किया।

**Data Accuracy:** N B F C ne borrower data की accuracy validate किया credit scoring के लिए use करने से पहले। Credit bureau report में incorrect information है तो, N B F C borrower को correct करने का mechanism provide किया।

**Retention Limitation:** Borrower data seven years तक retain किया गया (R B I guidelines के under regulatory requirement), phir securely destroy किया गया। Training data versioned किया गया — har model version एक specific data snapshot use किया, और outdated data destroy किया गया।

**Security Safeguards:** Borrower data at rest और in transit encrypted किया गया। Access controls implement किए गए। Breaches Data Protection Board को 72 hours के under notified किए गए।

**Accountability:** N B F C ne Data Protection Officer designate किया। DPO sabhi data processing activities में D P D P Act compliance ensure करने के लिए accountable था।

Result: N B F C day one से D P D P Act compliant रहा। Data Protection Board ne अपना pehla audit किया तो, N B F C complete compliance demonstrate कर saka — consent management, purpose limitation, data minimisation, accuracy, retention, security, और accountability.

[BRANCH: "What happens if an organisation doesn't comply with the D P D P Act?"]
→ Alternative 2: ELI5

### D P D P Act and the Quintuple Framework

D P D P Act की requirements Quintuple framework में cleanly map होती हैं:

**D P D P Act Principles → Quintuple Implementation**
- Consent → Protocol Stack input validation + Data Governance Pillar 3 (Privacy)
- Purpose Limitation → Governance Cycle Stage 1 (Draft) purpose specification + Data Governance Pillar 7 (Framework)
- Data Minimisation → Data Governance Pillar 4 (Lifecycle) + Data Governance Pillar 3 (Privacy)
- Data Accuracy → Data Governance Pillar 1 (Quality) + Periodic Table M-3 (Data Drift)
- Retention Limitation → Data Governance Pillar 4 (Lifecycle) + Governance Cycle Stage 5 (Learn)
- Security Safeguards → Data Governance Pillar 2 (Security) + Periodic Table G-5 (Unauthorised Access)
- Accountability → Data Governance Pillar 5 (Ownership) + Governance Cycle Stage 4 (Audit)

[BRANCH: "Can you give a concrete example of how consent works in an A I system?"]
→ Alternative 3: Examples

### The D P D P Act's Implementation — Rules and Regulations

D P D P Act की rules government dwara finalise ho रही हैं। Rules issue किए जाते हैं तो यह specific obligations banati हैं:

- **Consent Management:** Consent obtain, record, और manage कैसे किया जाना चाहिए — rules.
- **Data Principal Rights:** Individual rights — access, correction, deletion, grievance redressal — rules.
- **Data Fiduciary Obligations:** Data Fiduciary responsibilities — DPO designation, breach notification, audit — rules.
- **Significant Data Fiduciary:** Large volumes of personal data process करने waale entities के लिए additional obligations — independent audit, data localisation.
- **Data Protection Board:** Data Protection Board की establishment और powers.

Tier 2 graduate को rule-making process monitor करना चाहिए — Act framework provide करती है, लेकिन rules operational detail provide करती हैं। Quintuple framework Act और rules issue होने के बाद भी दोनों का compliance करने के लिए designed है।

### Capstone Contribution — V1 D P D P Act Compliance Assessment

यह session आपके V1 A I Risk Register initial draft capstone artefact में contribute करती है। V1 artefact के लिए आपके chosen deployment context का D P D P Act compliance assessment चाहिए।

Aaj का Hour 3 kaam: आपका D P D P Act compliance assessment create करें। सात core principles में har एक के लिए, आपके deployment का current state assess करें। Phir three highest-priority D P D P Act compliance gaps identify करें और remediation plan specify करें।

###  — Session 12 Se Pehle Sochna

Session 12 R B I Master Direction on I T sikhayega — financial sector की I T governance requirements.

आपके comprehension के लिए तीन questions:

1. D P D P Act क्यों A I systems को directly regulate नहीं karke उनके data pipelines के through control करती है?
2. D P D P Act के under consent GDPR के under consent से कैसे alag है?
3. D P D P Act का extraterritorial reach A I deployments के लिए क्यों mahatvapurn है?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "How does the D P D P Act compare to GDPR? Are they the same?"
> **Purpose:** India की D P D P Act को E U की GDPR से compare करें।
> **Duration:** ~2 min

इसके do alag driving licences samajh lo. GDPR और D P D P Act दोनों drive करने देते हैं — दोनों personal data process करने देते हैं। लेकिन यह alag rules, alag tests, और alag requirements रखते हैं।

दोनों frameworks एक ही core principles share करती हैं: consent, purpose limitation, data minimisation, accuracy, retention limitation, security, और accountability. यह दोनों एक ही foundation पर built हैं — individuals को उनके personal data पर rights हैं यह idea पर।

लेकिन details alag हैं:

**Consent:** GDPR har specific purpose के लिए explicit, informed consent चाहिए। D P D P Act consent को certain contexts में implied होने देती है — जैसे, jab data principal voluntarily एक stated purpose के लिए data provide करता है। GDPR consent पर stricter है।

**Data Localisation:** D P D P Act most categories के लिए data localisation mandate नहीं करती। GDPR भी localisation mandate नहीं करती, लेकिन यह adequacy decisions और standard contractual clauses के through E U से बाहर data transfers restrict करती है। D P D P Act cross-border data flows पर और flexible है।

**Penalties:** GDPR fines €20 million ya 4% of global turnover तक reach कर सकते हैं। D P D P Act fines कम हैं — significant breaches के लिए 250 करोड़ रुपये (lagbhag €27 million) तक। Penalty structures alag हैं।

**Enforcement:** GDPR national Data Protection Authorities dwara enforce होती है। D P D P Act central Data Protection Board dwara enforce होती है। Enforcement structures alag हैं।

**Right to erasure:** GDPR में well-established right to erasure (Article 17) है। D P D P Act में right to erasure है, लेकिन और exceptions हैं — जैसे, अगर retention law dwara required है।

Practical implication: अगर aap E U और India दोनों में operate कर रहे हैं, तो आपको GDPR और D P D P Act दोनों का compliance करना होता है। Quintuple framework के data governance pillars दोनों को satisfy करने के लिए designed हैं — GDPR की stricter standard को meet करने वाला consent management D P D P Act की requirements को satisfy करता है, और GDPR की standards को meet करने वाला security safeguards D P D P Act की minimums को exceed करते हैं।

Tier 2 graduate की discipline: stricter standard implement करें। अगर aap GDPR-compliant consent management implement करते हैं, तो aap D P D P Act compliant ho जाते हैं। अगर aap D P D P Act-compliant security implement करते हैं, तो aap GDPR compliant नहीं ho सकते। Stricter standard implement करें और दोनों को satisfy करें।

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "What happens if an organisation doesn't comply with the D P D P Act?"
> **Purpose:** D P D P Act non-compliance की consequences samjhao.
> **Duration:** ~2 min

Okay, इसके speeding ticket जैसे socho. अगर aap speed करते हैं, तो आपको fine मिलता है। अगर aap continue speed करते हैं, तो aap license kho देते हैं। अगर aap drunk hokar speed करते हुए pakde जाते हैं, तो वह और bura है।

D P D P Act भी wahi tarika apnati है:

**Minor violations** — जैसे clear consent mechanism na होना — आपको fine dilta है। Fine 50 करोड़ रुपये (€5 million lagbhag) तक जा सकता है।

**Moderate violations** — जैसे proper security safeguards na होना, ya breach notify na करना — आपको और बड़ा fine dilta है। 150 करोड़ रुपये (€16 million lagbhag) तक।

**Serious violations** — जैसे consent के बिना personal data process करना, ya retention period के बाद data delete na करना — आपको सबसे बड़ा fine dilta है। 250 करोड़ रुपये (€27 million lagbhag) तक।

लेकिन fines सिर्फ़ shuruaat है। Non-compliance का मतलब भी है:
- आपके customers trust kho देते हैं — वह आपको data देना नहीं चाहते अगर वह जानते हैं की aap mishandle karoge.
- आपके reputation suffers करता है — data breach की negative media coverage customer relationships destroy कर सकती है।
- आपके partners contracts terminate कर सकते हैं — vendors और partners non-compliant organisations के साथ jude नहीं rehna चाहते।
- Aap legal action face कर सकते हैं — jinka data mishandle किया गया वह individuals Data Protection Board के साथ complaints file कर सकते हैं।

Real cost fine नहीं है। वह है lost trust, lost customers, और lost reputation. Most organisations के लिए, यह किसी भी fine से kahi ज़्यादा expensive है।

Issiliye D P D P Act mahatvapurn है — na की fines devastating है इसलिए, बल्कि customers अपने data को protect किया jaane की expect करते हैं is duniya में business करने का cost compliance है इसलिए।

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "Can you give a concrete example of how consent works in an A I system?"
> **Purpose:** A I में consent management का concrete walkthrough.
> **Duration:** ~2 min

एक specific example के साथ chaliye. एक healthcare A I system personalised health recommendations provide करती है — patient data को analyse करती है lifestyle changes, medication adherence tips, और preventive care reminders suggest करने के लिए।

**Step 1 — What data is collected?**
- Demographic data: age, gender, location
- Health data: medical history, medication list, lab results
- Behavioural data: exercise habits, diet logs, sleep patterns
- Device data: wearable devices से (heart rate, steps, sleep quality)

**Step 2 — What consent is needed?**
Data की har category के लिए specific consent चाहिए:
- Demographic data: General consent — patient registration के samay collect किया जाता है।
- Health data: Specific consent — pehli A I consultation के samay obtained किया जाता है। Patient को inform किया जाता है की उनकी medical history A I system dwara health recommendations के लिए process किया जाएगा।
- Behavioural data: Specific consent — patient behavioural tracking feature का istemal shuru करने पर obtained किया जाता है। Patient को inform किया जाता है की उनकी exercise, diet, और sleep data personalised recommendations के लिए process किया जाएगा।
- Device data: Specific consent — patient अपना wearable device connect करते waqt obtained किया जाता है। Patient को inform किया जाता है की device data health monitoring के लिए process किया जाएगा।

**Step 3 — How is consent recorded?**
Consent consent management system में record किया जाता है:
- Har consent logged किया जाता है: what data, what purpose, when obtained, from whom, in what format.
- Patient अपनी consent history kabhi भी view कर सकता है।
- Patient consent kabhi भी withdraw कर सकता है — और jab वह करते हैं, तो data delete ya anonymise किया जाता है।

**Step 4 — How does consent constrain the A I system?**
A I system का data access consent से constrained होता है:
- A I system सिर्फ़ वह data access कर सकता है जिसके लिए consent obtained किया गया है।
- अगर patient behavioural data के लिए consent withdraw करता है, तो A I system recommendations के लिए us data का istemal band कर देता है।
- अगर patient health data के लिए consent withdraw करता है, तो A I system health recommendations provide band कर देता है — वह general wellness information de सकता है, लेकिन personalised health advice नहीं।

**Step 5 — How is consent audited?**
Consent management system audit trail provide करता है:
- Har A I recommendation के लिए, system यह trace कर सकता है की kis data का istemal किया गया।
- Har data point के लिए jo istemal किया गया, system यह verify कर सकता है की consent obtained किया गया था।
- अगर audit होता है, तो system यह demonstrate कर सकता है की process किया गया sabhi data valid consent के साथ था।

यह consent management in practice है — legal formality सिर्फ़ नहीं, बल्कि एक operational mechanism jo A I system behaviour को constrained करता है और audit compliance को enable करता है।

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "How does the D P D P Act compare to GDPR? Are they the same?" | "Extraterritorial Reach" के बाद — "Enterprise Case Study" से पहले | Alt 1: Analogy |
| 2 | "What happens if an organisation doesn't comply with the D P D P Act?" | "Enterprise Case Study" के बाद — "D P D P Act and the Quintuple Framework" से पहले | Alt 2: ELI5 |
| 3 | "Can you give a concrete example of how consent works in an A I system?" | "D P D P Act and the Quintuple Framework" के बाद — "Implementation — Rules and Regulations" से पहले | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | English v1.0 का Hindi translation | Arena Agent |
