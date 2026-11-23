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
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/06_Delivery-Toolkit/Tier1/WS-T1-S05_Data-Governance-Practice.md
translation_of: Academy-Tutor-Script-WS-T1-S05-Data-Governance-Practice-en-v1.0.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
---

# Tutor Script — WS-T1-S05: Data Governance in Practice (Hindi)

> **यह स्क्रिपट क्या करता है:** Session 5 के concepts को संवादात्मक शैली में पढ़ाने वाला विस ट्यूटर स्क्रिपट — Eight Pillars के Pillars 5–8 (Access Control, Metadata Management, Compliance Tracking, Audit Logs) और कैसे सभी आठ pillars integrated system बनाते हैं।
>
> **उपयोग विधि:** मुख्य स्क्रिपट प्रमुख शिक्षण है। विकल्पदृष्टिकोण points पर triggered होते हैं।

---

## MAIN SCRIPT

### शुरुआत — पुनर्विलोकन और संयोजन

पिछले session में, आपने पहले चार pillars सीखे: Data Catalog, Data Lineage, Data Quality Checks, और Data Security. Final four add करने से पहले, jo aapne सीखा है उसका connection आपके risk registers से kijiye. Session 3 से risk register nikle gains. आपके dwara identify किए गए data-related risks dekhe gains. Har एक के लिए puche gains: Session 4 के चार pillars में से कौन सा ise address karega?

वह connection — risk identification और architectural response के बीच — A I governance का core है। Aaj, aap Pillars 5 through 8 के साथ picture पूरा करते हैं, और phir organisation की full data governance maturity को sabhi आठ में assess करते हैं।

### Pillar 5 — Access Control

Access Control governance architecture है jo ensure करता है की only authorised log — authorised roles में — specific data assets को access कर सकते हैं, appropriate access level पर: read, write, modify, delete.

Access control "our data is stored securely" और "only the right people can see and use the right data" के बीच का फ़र्क है। Security (Pillar 4) data को external threats से safe रखता है। Access Control data को internal misuse से safe रखता है — jo statistically ज़्यादा common है।

A I systems के लिए, access control एक specific challenge banata है: A I model को training के doran large volumes of data की ज़रूरत होती है — production में उसकी ज़रूरत नहीं है वाला data. एक fraud detection model को five years of transaction history train करने की ज़रूरत ho सकती है, production में सिर्फ़ real-time transaction data की ज़रूरत ho सकती है। A I के लिए Governance-grade access control का मतलब है की training access time-limited, scope-limited, और logged है।

तीन practical implementation elements: **role-based access** (access individuals के लिए नहीं, roles के लिए — permission drift rokta है); **principle of least privilege** (minimum access required, ज़्यादा नहीं); और **access review cadence** (permissions periodically reviewed, minimum annually).

[BRANCH: "Security aur Access Control mein fark kya hai? Dono ek jaise lagte hain."]
→ Alternative 1: Analogy

### Pillar 6 — Metadata Management

Metadata data about data है — descriptions, tags, classifications, और context jo बताता है की एक data asset क्या है, उसका मतलब क्या है, और use कैसे किया जाना चाहिए। Metadata Management metadata को systematically create, maintain, और use करने की governance discipline है।

Metadata samajhne का सबसे आसान tarika: data खुद book के contents हैं; metadata library catalog entry है — title, author, subject, location, condition. Catalog entry के बिना, book को find और use करना मुश्किल है। Metadata के बिना, scale पर data को correctly find और use करना impossible है।

A I के लिए metadata क्यों mahatvapurn है:

**Discovery:** एक new A I model banate samay, data scientists को organisation के across relevant data find करना होता है। Managed metadata के बिना, वह weeks searching में barbad करते हैं। Metadata-rich Data Catalog के साथ, वह appropriate data को hours में find करते हैं।

**Interpretation:** "Score" naam का एक column metadata के बिना कुछ मतलब नहीं रखता: score of what, on what scale, calculated how, as of what date. Misinterpreted data पर trained A I wrong outputs produce karega — इसलिए नहीं की data inaccurate था, बल्कि A I ne गलत मतलब seekh लिया था।

**Compliance:** D P D P A 2023 के under, organisations को pata होना चाहिए की कौन सा data personal data है। Metadata classification — har data asset को personal/non-personal, sensitive/non-sensitive tagging करना — यह tarika है organisations D P D P A compliance को scale पर manage करने का।

Metadata Management aksar least glamorous pillar है — उसकी failures invisible होती हैं। Jab metadata missing है, data silently misused होता है। A I wrong outputs produce करती है और किसी को नहीं pata क्यों। Metadata failure की invisibility ही ise dangerous banati है।

### Pillar 7 — Compliance Tracking

Compliance Tracking governance process है jo monitor करता है की sabhi data processing activities — A I training, inference, और data flows including — applicable laws, regulations, और internal policies को comply करती हैं ya नहीं, और regulatory inspection के लिए us compliance को document करता है।

Compliance एक single moment नहीं है। यह continuous state है jo monitor और demonstrate किया जाना चाहिए। Day 1 पर compliant एक organisation 18 months बाद भी non-compliant ho सकती है — regulations change ho सकती हैं, data flows expand ho सकती हैं, ya new processing activities बिना compliance review के add किए जा सकते हैं।

Key components: **processing records** (D P D P A 2023 के under, organisations को records maintain करने की ज़रूरत है की कौन सा personal data process किया गया, किसी purpose के लिए, किसी legal basis के साथ); **regulatory change monitoring** (laws change होती हैं — compliance tracking यह flag करता है की change governance modifications की ज़रूरत pad सकती है); **policy adherence monitoring** (internal A I governance policies tracked किए jaane चाहिए); और **consent management** (D P D P A-covered A I के लिए — consent दिया गया था, वह क्या cover करता था, क्या use withdraw किया गया है यह track करना).

D P D P A 2023 penalty powers के साथ Data Protection Board establish करता है। Non-compliance 250 करोड़ रुपये तक penalties attract कर सकती है। Board dwara पूछा jaane पर processing activities के records produce नहीं करने वाली एक organisation के पास Pillar 7 नहीं है। Penalty compliance failure के लिए ho सकती है — ya compliance demonstrate नहीं करने के लिए भी।

### Pillar 8 — Audit Logs

Audit Logs data ya A I system में किए गए har action की comprehensive, tamper-evident records हैं — who accessed what data, when, what they did with it, और what the outcome was. Audit logs governance visibility layer है jo doosre sabhi pillars को verifiable banata है।

Audit logs के बिना, doosre har governance claim एक assertion है। Audit logs के साथ, governance claims evidence-based होती हैं। यह फ़र्क matters jab regulator audit करता है, jab एक customer decision challenge करता है, jab internal investigation की ज़रूरत होती है, ya jab litigation होती है।

A I systems के लिए audit logs capture करना चाहिए: **data access logs** (A I system का har query); **decision logs** (har consequential A I decision — inputs, model version, output, confidence score, human oversight action); **change logs** (model, training data, ya governance policies में har modification); **incident logs** (har anomaly, escalation, governance exception); और **retention requirements** (D P D P A और R B I jaisi sector regulations के under, specific retention periods apply होते हैं).

[BRANCH: "Audit Logs kyun itna special hai? Doosre pillars se kya ise alag banata hai?"]
→ Alternative 2: ELI5

### Eight Pillars Integrated System Ki Tarah

अब आपके पास sabhi आठ pillars हैं। Jo important है: यह checklist नहीं हैं। यह integrated system हैं। किसी भी pillar में gap doosre pillars across vulnerabilities propagate करता है।

Is तरह socho: आपके पास excellent data quality processes (Pillar 3) ho सकते हैं, लेकिन quality checks performed की audit logs नहीं हैं, तो aap demonstrate नहीं कर सकते की यह checks huyi थी। Aap claim कर सकते हैं की आपका A I model सिर्फ़ authorised data access किया (Pillar 5), लेकिन har data access showing logs के बिना, वह claim unverifiable है। आपके पास great data catalog (Pillar 1) ho सकता है, लेकिन data का मतलब batane वाला metadata (Pillar 6) के बिना, catalog सिर्फ़ names की list है।

Pillar 8 — Audit Logs — वह pillar है jo doosre sabhi pillars को verifiable banata है। Doosre har pillar "the right thing doing" के baare में है। Pillar 8 "you did the right thing proving" के baare में है।

[BRANCH: "Kaunsa pillar pehle fix karna priority karna hai? Ek hi kar sakta hoon toh kaunsa?"]
→ Alternative 3: Examples

### Mukhtasar — Session 6 Se Pehle Sochne Ke Liye

अब आपके पास complete Eight Pillars हैं। Sessions 4 और 5 milakar, दोनों आपको वह data governance vocabulary de दिया है jo har A I governance practitioner use करता है — और jo har Indian regulator अब require कर रहा है।

तीन questions आपके samajh के लिए:

1. Pillar 8 (Audit Logs) doosre सात pillars से architecturally कैसे alag है?
2. एक company regulator को kehti है: "We comply with D P D P A requirements for all our A I processing." Regulator उनके records of processing activities maangta है। उनके पास नहीं हैं। कौन सा pillar fail हुआ, और क्या consequence है?
3. Access Control और principle of least privilege का क्या sambandh है? एक A I-specific example do.

Session 6 से पहले: aaj की full Eight Pillars maturity assessment dekho. A I deployment journey में har pillar कहाँ relevant होता है is पर vicharo. Data Quality Build के doran ज़्यादा important है ya Operate के doran? Compliance Tracking Plan के doran ज़्यादा important है ya Deploy के doran? अपनी thinking lekar aao.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "Security और Access Control में फ़र्क क्या है? दोनों एक जैसे लगते हैं."
> **Purpose:** bank analogy use karke Security और Access Control के बीच फ़र्क samjhao
> **Duration:** ~2 min

एक bank के baare में socho.

**Data Security (Pillar 4)** vault है। यह bank के assets को outsiders — robbers, thieves, natural disasters — से protect करता है। Vault में thick walls, encryption, alarms होते हैं। इसका kaam unauthorised log को अंदर aane से rokna है।

**Access Control (Pillar 5)** keycard system है। Jab aap building में aa गए, तो aap कौन से rooms में जा सकते हैं? Vault khol सकते हैं? Loan approve कर सकते हैं? Keycard system har employee को access limit करता है — teller cash register तक access कर सकता है, vault नहीं। Manager vault access कर सकता है, customer accounts नहीं।

Security और Access Control के बीच mukhya फ़र्क: Security outsiders को बाहर रखता है। Access Control insiders को control करता है। एक bank का vault perfectly secure ho सकता है — thick walls, encryption, alarms — लेकिन अगर usme kaam करने वाले log unauthorised access करते हैं, तो data breach ho सकती है।

A I systems के लिए, यह बहुत mahatvapurn है। Data Security A I के लिए ज़रूरी data को external hackers से protect करता है। Access Control A I model के training data को internal misuse से protect करता है — अंदर kaam करने वाले training data extract नहीं कर सकते, production data unauthorised modify नहीं कर सकते।

Statistics में internal threats external threats से ज़्यादा होती हैं। Access Control वह अंदर की danger को address करता है। Is लिए Pillar 5 Pillar 4 से alag है — वह alag controls, alag governance requirements, और alag compliance obligations की ज़रूरत करता है।

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "Audit Logs क्यों itna special है? Doosre pillars से क्या ise alag banata है?"
> **Purpose:** Audit Logs क्यों special है यह simplest tarike से samjhao
> **Duration:** ~2 min

Theek है, super simple version. Doosre सात pillars क्या करते हैं देखते हैं:

Pillar 1 (Data Catalog) data रखता है। Pillar 2 (Lineage) बताता है की data कैसे आया। Pillar 3 (Quality) check करता है की data theek है ya नहीं। Pillar 4 (Security) data को protect करता है। Pillar 5 (Access Control) control करता है की kon data को access कर सकता है। Pillar 6 (Metadata) बताता है की data का मतलब क्या है। Pillar 7 (Compliance) monitor करता है की rules follow किए जा रहे हैं ya नहीं।

Sab "करना" के baare में हैं।

Audit Logs alag है। यह "you did it" dikhata है।

अपने bank account statement की तरह socho. Account statement bank को vishwas dilati नहीं है — यह dikhata है की क्या हुआ: aapne कौन सा paisa kharch किया, कब, क्या के लिए। Audit Logs data और A I systems के लिए wahi है — यह dikhata है की क्या हुआ, vishwas dilati नहीं है।

Audit Logs के बिना, har governance claim एक assertion है। "We have good data quality" — vishwas करें। "Our A I only authorised data access करता है" — vishwas करें। "We comply with D P D P A" — vishwas करें।

Audit Logs के साथ, governance claims evidence-based होती हैं। "यह quality checks की logs हैं — यह har quarter huyi थी." "यह access logs हैं — सिर्फ़ authorised users ne data access किया." "यह compliance records हैं — D P D P A requirements पूरी हुई."

वह फ़र्क है। Doosre pillars theek kaam करने के baare में हैं। Audit Logs aapne theek किया है यह proving के baare में है। Regulators, auditors, और courts evidence चाहते हैं — assertions नहीं। Audit Logs evidence देता है। Is लिए यह special है।

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "कौन सा pillar पहले fix करना priority करना है? एक ही कर सकता hoon तो कौन सा?"
> **Purpose:** pillars कैसे priority किए जाते हैं यह worked examples
> **Duration:** ~2 min

तीन scenarios देता hoon, और har एक में कौन सा pillar पहले fix किया जाना चाहिए:

**Scenario 1: Startup, Zero Governance, First A I Deployment.**
Aap एक startup हैं, कोई governance नहीं है, first A I deployment. Resources limited. कौन सा pillar पहले?

**Answer: Pillar 8 — Audit Logs.** Doosre सबसे पहले audit logs rakhe gains. कारण: audit logs retrospectively build नहीं किए जा सकते — jo हुआ वह हुआ। लेकिन doosre pillars build किए जा सकते हैं। Data Catalog start करने पर कम data rakhke catalog किया जा सकता है। Lineage partial ho सकती है। Quality checks basic ho सकती हैं। लेकिन audit logs — har action recorded होना चाहिए। First deployment से पहले logs नहीं rakhe तो, बाद में compliance demonstrate नहीं कर सकते।

**Scenario 2: Bank, A I Deployment, Audit Trail Missing.**
Aap एक bank हैं, A I deployment में, regulator audit trail maang रहा है। आपके पास नहीं है। कौन सा pillar पहले fix करना?

**Answer: Pillar 8 — Audit Logs, immediately.** लेकिन यह retrospectively build नहीं किया जा सकता। Is लिए immediate fix: deployment halt करें। Governance architecture से deployment ज़्यादा important नहीं है। Audit trail के बिना A I deploy नहीं किया जा सकता — regulator requirements और risk management basic principles दोनों। Audit Logs rakhne के बाद, deployment resume करें।

**Scenario 3: Company, D P D P A Compliance Gap.**
एक company को D P D P A compliance gap है। Processing records नहीं हैं, consent management नहीं है। कौन सा pillar पहले?

**Answer: Pillar 7 — Compliance Tracking.** कारण: Pillar 7 compliance demonstration का process है। Processing records D P D P A की legal requirement है। Consent management compliance tracking का component है। पहले fix: processing activities के records create करें — कौन सा data, कौन सा purpose, कौन सा legal basis. Dusra fix: consent management system build करें। Teesra fix: regulatory change monitoring add करें।

Priority का principle: **audit logs retrospectively build नहीं किए जा सकते — वह start होने पर start करें। Compliance tracking immediate legal obligations को address करता है — वह पहले किया जाना चाहिए.**

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Security और Access Control में फ़र्क क्या है? दोनों एक जैसे लगते हैं." | After Pillar 5 — before Pillar 6 | Alt 1: Analogy |
| 2 | "Audit Logs क्यों itna special है? Doosre pillars से क्या ise alag banata है?" | After Pillar 8 — before Integrated System | Alt 2: ELI5 |
| 3 | "कौन सा pillar पहले fix करना priority करना है? एक ही कर सकता hoon तो कौन सा?" | After Integrated System — before Closing | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Hindi translation of English v1.0 | Arena Agent |
