---
title: WS-T1-S05 — Data Governance in Practice — Tutor Script (Hindi)
lesson_id: WS-T1-S05
tier: 1
sequence: 5
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: Supabase lessons table (module_id: be67feac-8b76-48ce-8488-41bd40e2b5b2, sequence: 5)
source_vault: 03_Verticals/02_MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-S05_Data-Governance-Practice.md
translation_of: Academy-Tutor-Script-WS-T1-S05-Data-Governance-Practice-en-v1.0.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
---

# Tutor Script — WS-T1-S05: Data Governance in Practice (Hindi)

> **यह स्क्रिपट क्या करता है:** Session 5 के concepts को संवादात्मक शैली में पढ़ाने वाला विคอस ट्यूटर स्क्रिपट — Eight Pillars के Pillars 5–8 (Access Control, Metadata Management, Compliance Tracking, Audit Logs) और कैसे सभी आठ pillars integrated system बनाते हैं।
>
> **उपयोग विधि:** मुख्य स्क्रिपट प्रमुख शिक्षण है। विकल्प实验室 points पर triggered होते हैं।

---

## MAIN SCRIPT

### शुरुआत — पुनर्विलोकन और संयोजन

पिछले session में, आपने पहले चार pillars सीखे: Data Catalog, Data Lineage, Data Quality Checks, aur Data Security. Final four add karne se pehle, jo aapne seekha hai uska connection aapke risk registers se kijiye. Session 3 se risk register nikle gains. Aapke dwara identify kiye gaye data-related risks dekhe gains. Har ek ke liye puche gains: Session 4 ke chaar pillars mein se kaunsa ise address karega?

Woh connection — risk identification aur architectural response ke beech — AI governance ka core hai. Aaj, aap Pillars 5 through 8 ke saath picture poora karte hain, aur phir organisation ki full data governance maturity ko sabhi aath mein assess karte hain.

### Pillar 5 — Access Control

Access Control governance architecture hai jo ensure karta hai ki only authorised log — authorised roles mein — specific data assets ko access kar sakte hain, appropriate access level par: read, write, modify, delete.

Access control "our data is stored securely" aur "only the right people can see and use the right data" ke beech ka fark hai. Security (Pillar 4) data ko external threats se safe rakhta hai. Access Control data ko internal misuse se safe rakhta hai — jo statistically zyada common hai.

AI systems ke liye, access control ek specific challenge banata hai: AI model ko training ke doran large volumes of data ki zaroorat hoti hai — production mein uski zaroorat nahi hai wala data. Ek fraud detection model ko five years of transaction history train karne ki zaroorat ho sakti hai, production mein sirf real-time transaction data ki zaroorat ho sakti hai. AI ke liye Governance-grade access control ka matlab hai ki training access time-limited, scope-limited, aur logged hai.

Tin practical implementation elements: **role-based access** (access individuals ke liye nahi, roles ke liye — permission drift rokta hai); **principle of least privilege** (minimum access required, zyada nahi); aur **access review cadence** (permissions periodically reviewed, minimum annually).

[BRANCH: "Security aur Access Control mein fark kya hai? Dono ek jaise lagte hain."]
→ Alternative 1: Analogy

### Pillar 6 — Metadata Management

Metadata data about data hai — descriptions, tags, classifications, aur context jo batata hai ki ek data asset kya hai, uska matlab kya hai, aur use kaise kiya jaana chahiye. Metadata Management metadata ko systematically create, maintain, aur use karne ki governance discipline hai.

Metadata samajhne ka sabse aasan tarika: data khud book ke contents hain; metadata library catalog entry hai — title, author, subject, location, condition. Catalog entry ke bina, book ko find aur use karna mushkil hai. Metadata ke bina, scale par data ko correctly find aur use karna impossible hai.

AI ke liye metadata kyun mahatvapurn hai:

**Discovery:** Ek new AI model banate samay, data scientists ko organisation ke across relevant data find karna hota hai. Managed metadata ke bina, woh weeks searching mein barbad karte hain. Metadata-rich Data Catalog ke saath, woh appropriate data ko hours mein find karte hain.

**Interpretation:** "Score" naam ka ek column metadata ke bina kuch matlab nahi rakhta: score of what, on what scale, calculated how, as of what date. Misinterpreted data par trained AI wrong outputs produce karega — isliye nahi ki data inaccurate tha, balki AI ne galat matlab seekh liya tha.

**Compliance:** DPDPA 2023 ke under, organisations ko pata hona chahiye ki kaunsa data personal data hai. Metadata classification — har data asset ko personal/non-personal, sensitive/non-sensitive tagging karna — yeh tarika hai organisations DPDPA compliance ko scale par manage karne ka.

Metadata Management aksar least glamorous pillar hai — uski failures invisible hoti hain. Jab metadata missing hai, data silently misused hota hai. AI wrong outputs produce karti hai aur kisi ko nahi pata kyun. Metadata failure ki invisibility hi ise dangerous banati hai.

### Pillar 7 — Compliance Tracking

Compliance Tracking governance process hai jo monitor karta hai ki sabhi data processing activities — AI training, inference, aur data flows including — applicable laws, regulations, aur internal policies ko comply karti hain ya nahi, aur regulatory inspection ke liye us compliance ko document karta hai.

Compliance ek single moment nahi hai. Yeh continuous state hai jo monitor aur demonstrate kiya jaana chahiye. Day 1 par compliant ek organisation 18 months baad bhi non-compliant ho sakti hai — regulations change ho sakti hain, data flows expand ho sakti hain, ya new processing activities bina compliance review ke add kiye ja sakte hain.

Key components: **processing records** (DPDPA 2023 ke under, organisations ko records maintain karne ki zaroorat hai ki kaunsa personal data process kiya gaya, kisi purpose ke liye, kisi legal basis ke saath); **regulatory change monitoring** (laws change hoti hain — compliance tracking yeh flag karta hai ki change governance modifications ki zaroorat pad sakti hai); **policy adherence monitoring** (internal AI governance policies tracked kiye jaane chahiye); aur **consent management** (DPDPA-covered AI ke liye — consent diya gaya tha, woh kya cover karta tha, kya use withdraw kiya gaya hai yeh track karna).

DPDPA 2023 penalty powers ke saath Data Protection Board establish karta hai. Non-compliance ₹250 crore tak penalties attract kar sakti hai. Board dwara pucha jaane par processing activities ke records produce nahi karne wali ek organisation ke paas Pillar 7 nahi hai. Penalty compliance failure ke liye ho sakti hai — ya compliance demonstrate nahi karne ke liye bhi.

### Pillar 8 — Audit Logs

Audit Logs data ya AI system mein kiye gaye har action ki comprehensive, tamper-evident records hain — who accessed what data, when, what they did with it, aur what the outcome was. Audit logs governance visibility layer hai jo doosre sabhi pillars ko verifiable banata hai.

Audit logs ke bina, doosre har governance claim ek assertion hai. Audit logs ke saath, governance claims evidence-based hoti hain. Yeh fark matters jab regulator audit karta hai, jab ek customer decision challenge karta hai, jab internal investigation ki zaroorat hoti hai, ya jab litigation hoti hai.

AI systems ke liye audit logs capture karna chahiye: **data access logs** (AI system ka har query); **decision logs** (har consequential AI decision — inputs, model version, output, confidence score, human oversight action); **change logs** (model, training data, ya governance policies mein har modification); **incident logs** (har anomaly, escalation, governance exception); aur **retention requirements** (DPDPA aur RBI jaisi sector regulations ke under, specific retention periods apply hote hain).

[BRANCH: "Audit Logs kyun itna special hai? Doosre pillars se kya ise alag banata hai?"]
→ Alternative 2: ELI5

### Eight Pillars Integrated System Ki Tarah

Ab aapke paas sabhi aath pillars hain. Jo important hai: yeh checklist nahi hain. Yeh integrated system hain. Kisi bhi pillar mein gap doosre pillars across vulnerabilities propagate karta hai.

Is tarah socho: aapke paas excellent data quality processes (Pillar 3) ho sakte hain, lekin quality checks performed ki audit logs nahi hain, toh aap demonstrate nahi kar sakte ki yeh checks huyi thi. Aap claim kar sakte hain ki aapka AI model sirf authorised data access kiya (Pillar 5), lekin har data access showing logs ke bina, woh claim unverifiable hai. Aapke paas great data catalog (Pillar 1) ho sakta hai, lekin data ka matlab batane wala metadata (Pillar 6) ke bina, catalog sirf names ki list hai.

Pillar 8 — Audit Logs — woh pillar hai jo doosre sabhi pillars ko verifiable banata hai. Doosre har pillar "the right thing doing" ke baare mein hai. Pillar 8 "you did the right thing proving" ke baare mein hai.

[BRANCH: "Kaunsa pillar pehle fix karna priority karna hai? Ek hi kar sakta hoon toh kaunsa?"]
→ Alternative 3: Examples

### Mukhtasar — Session 6 Se Pehle Sochne Ke Liye

Ab aapke paas complete Eight Pillars hain. Sessions 4 aur 5 milakar, dono aapko woh data governance vocabulary de diya hai jo har AI governance practitioner use karta hai — aur jo har Indian regulator ab require kar raha hai.

Tin questions aapke samajh ke liye:

1. Pillar 8 (Audit Logs) doosre saat pillars se architecturally kaise alag hai?
2. Ek company regulator ko kehti hai: "We comply with DPDPA requirements for all our AI processing." Regulator unke records of processing activities maangta hai. Unke paas nahi hain. Kaunsa pillar fail hua, aur kya consequence hai?
3. Access Control aur principle of least privilege ka kya sambandh hai? Ek AI-specific example do.

Session 6 se pehle: aaj ki full Eight Pillars maturity assessment dekho. AI deployment journey mein har pillar kahan relevant hota hai is par vicharo. Data Quality Build ke doran zyada important hai ya Operate ke doran? Compliance Tracking Plan ke doran zyada important hai ya Deploy ke doran? Apni thinking lekar aao.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "Security aur Access Control mein fark kya hai? Dono ek jaise lagte hain."
> **Purpose:** bank analogy use karke Security aur Access Control ke beech fark samjhao
> **Duration:** ~2 min

Ek bank ke baare mein socho.

**Data Security (Pillar 4)** vault hai. Yeh bank ke assets ko outsiders — robbers, thieves, natural disasters — se protect karta hai. Vault mein thick walls, encryption, alarms hote hain. Iska kaam unauthorised log ko andar aane se rokna hai.

**Access Control (Pillar 5)** keycard system hai. Jab aap building mein aa gaye, toh aap kaunse rooms mein ja sakte hain? Vault khol sakte hain? Loan approve kar sakte hain? Keycard system har employee ko access limit karta hai — teller cash register tak access kar sakta hai, vault nahi. Manager vault access kar sakta hai, customer accounts nahi.

Security aur Access Control ke beech mukhya fark: Security outsiders ko bahar rakhta hai. Access Control insiders ko control karta hai. Ek bank ka vault perfectly secure ho sakta hai — thick walls, encryption, alarms — lekin agar usme kaam karne wale log unauthorised access karte hain, toh data breach ho sakti hai.

AI systems ke liye, yeh bahut mahatvapurn hai. Data Security AI ke liye zaroori data ko external hackers se protect karta hai. Access Control AI model ke training data ko internal misuse se protect karta hai — andar kaam karne wale training data extract nahi kar sakte, production data unauthorised modify nahi kar sakte.

Statistics mein internal threats external threats se zyada hoti hain. Access Control woh andar ki danger ko address karta hai. Is liye Pillar 5 Pillar 4 se alag hai — woh alag controls, alag governance requirements, aur alag compliance obligations ki zaroorat karta hai.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "Audit Logs kyun itna special hai? Doosre pillars se kya ise alag banata hai?"
> **Purpose:** Audit Logs kyun special hai yeh simplest tarike se samjhao
> **Duration:** ~2 min

Theek hai, super simple version. Doosre saat pillars kya karte hain dekhte hain:

Pillar 1 (Data Catalog) data rakhta hai. Pillar 2 (Lineage) batata hai ki data kaise aaya. Pillar 3 (Quality) check karta hai ki data theek hai ya nahi. Pillar 4 (Security) data ko protect karta hai. Pillar 5 (Access Control) control karta hai ki kon data ko access kar sakta hai. Pillar 6 (Metadata) batata hai ki data ka matlab kya hai. Pillar 7 (Compliance) monitor karta hai ki rules follow kiye ja rahe hain ya nahi.

Sab "karna" ke baare mein hain.

Audit Logs alag hai. Yeh "you did it" dikhata hai.

Apne bank account statement ki tarah socho. Account statement bank ko vishwas dilati nahi hai — yeh dikhata hai ki kya hua: aapne kaunsa paisa kharch kiya, kab, kya ke liye. Audit Logs data aur AI systems ke liye wahi hai — yeh dikhata hai ki kya hua, vishwas dilati nahi hai.

Audit Logs ke bina, har governance claim ek assertion hai. "We have good data quality" — vishwas karo. "Our AI only authorised data access karta hai" — vishwas karo. "We comply with DPDPA" — vishwas karo.

Audit Logs ke saath, governance claims evidence-based hoti hain. "Yeh quality checks ki logs hain — yeh har quarter huyi thi." "Yeh access logs hain — sirf authorised users ne data access kiya." "Yeh compliance records hain — DPDPA requirements poori hui."

Woh fark hai. Doosre pillars theek kaam karne ke baare mein hain. Audit Logs aapne theek kiya hai yeh proving ke baare mein hai. Regulators, auditors, aur courts evidence chahte hain — assertions nahi. Audit Logs evidence deta hai. Is liye yeh special hai.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "Kaunsa pillar pehle fix karna priority karna hai? Ek hi kar sakta hoon toh kaunsa?"
> **Purpose:** pillars kaise priority kiye jaate hain yeh worked examples
> **Duration:** ~2 min

Tin scenarios deta hoon, aur har ek mein kaunsa pillar pehle fix kiya jaana chahiye:

**Scenario 1: Startup, Zero Governance, First AI Deployment.**
Aap ek startup hain, koi governance nahi hai, first AI deployment. Resources limited. Kaunsa pillar pehle?

**Answer: Pillar 8 — Audit Logs.** Doosre sabse pehle audit logs rakhe gains. Kaaran: audit logs retrospectively build nahi kiye ja sakte — jo hua woh hua. Lekin doosre pillars build kiye ja sakte hain. Data Catalog start karne par kam data rakhke catalog kiya ja sakta hai. Lineage partial ho sakti hai. Quality checks basic ho sakti hain. Lekin audit logs — har action recorded hona chahiye. First deployment se pehle logs nahi rakhe toh, baad mein compliance demonstrate nahi kar sakte.

**Scenario 2: Bank, AI Deployment, Audit Trail Missing.**
Aap ek bank hain, AI deployment mein, regulator audit trail maang raha hai. Aapke paas nahi hai. Kaunsa pillar pehle fix karna?

**Answer: Pillar 8 — Audit Logs, immediately.** Lekin yeh retrospectively build nahi kiya ja sakta. Is liye immediate fix: deployment halt karo. Governance architecture se deployment zyada important nahi hai. Audit trail ke bina AI deploy nahi kiya ja sakta — regulator requirements aur risk management basic principles dono. Audit Logs rakhne ke baad, deployment resume karo.

**Scenario 3: Company, DPDPA Compliance Gap.**
Ek company ko DPDPA compliance gap hai. Processing records nahi hain, consent management nahi hai. Kaunsa pillar pehle?

**Answer: Pillar 7 — Compliance Tracking.** Kaaran: Pillar 7 compliance demonstration ka process hai. Processing records DPDPA ki legal requirement hai. Consent management compliance tracking ka component hai. Pehle fix: processing activities ke records create karo — kaunsa data, kaunsa purpose, kaunsa legal basis. Dusra fix: consent management system build karo. Teesra fix: regulatory change monitoring add karo.

Priority ka principle: **audit logs retrospectively build nahi kiye ja sakte — woh start hone par start karo. Compliance tracking immediate legal obligations ko address karta hai — woh pehle kiya jaana chahiye.**

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Security aur Access Control mein fark kya hai? Dono ek jaise lagte hain." | After Pillar 5 — before Pillar 6 | Alt 1: Analogy |
| 2 | "Audit Logs kyun itna special hai? Doosre pillars se kya ise alag banata hai?" | After Pillar 8 — before Integrated System | Alt 2: ELI5 |
| 3 | "Kaunsa pillar pehle fix karna priority karna hai? Ek hi kar sakta hoon toh kaunsa?" | After Integrated System — before Closing | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Hindi translation of English v1.0 | Arena Agent |
