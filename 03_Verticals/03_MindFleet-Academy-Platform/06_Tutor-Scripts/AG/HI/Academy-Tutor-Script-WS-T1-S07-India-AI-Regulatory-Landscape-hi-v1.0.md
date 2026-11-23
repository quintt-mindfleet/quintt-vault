---
title: WS-T1-S07 — India's AI Regulatory Landscape — Tutor Script (Hindi)
lesson_id: WS-T1-S07
tier: 1
sequence: 7
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: Supabase lessons table (module_id: be67feac-8b76-48ce-8488-41bd40e2b5b2, sequence: 7)
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/06_Delivery-Toolkit/Tier1/WS-T1-S07_India-AI-Regulatory-Landscape.md
translation_of: Academy-Tutor-Script-WS-T1-S07-India-AI-Regulatory-Landscape-en-v1.0.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
---

# Tutor Script — WS-T1-S07: India's A I Regulatory Landscape (Hindi)

> **यह स्क्रिपट क्या करता है:** Session 7 के concepts को संवादात्मक शैली में पढ़ाने वाला विस ट्यूटर स्क्रिपट — D P D P A 2023 core obligations, India के sector regulators (R B I, I R D A I, S E B I, Companies Act), और national A I policy trajectory.
>
> **उपयोग विधि:** मुख्य स्क्रिपट प्रमुख शिक्षण है। विकल्पदृष्टिकोण points पर triggered होते हैं। 
---

## MAIN SCRIPT

### शुरुआत —Everything बदल दिया law

11 August 2023 में, India के Parliament ne Digital Personal Data Protection Act — D P D P A — pass किया। India में personal data process करने waali har company, startup, hospital, school, और government department के लिए, is law ne overnight legally enforceable obligations bana दिए।

Personal data processing broadly define किया गया है। Customers की purchase history use karke recommendations बनाने waali A I model personal data process करती है। Job applications screen करने waali A I system personal data process करती है। Patient health records analyse करने waali A I diagnostic tool personal data process करती है। D P D P A un sabhi पर apply होती है।

Serious non-compliance की penalty: per instance takreeban 250 करोड़ रुपये — multiple violations के लिए aggregate penalties में upper cap नहीं है।

यह future risk नहीं है। यह India में A I का current legal environment है। और India में abhi deployed A I systems ज़्यादा tar D P D P A compliance के baare में sochkar design नहीं किए गए the. A I governance और D P D P A compliance के बीच bridge banana वाले professionals, is waqt, rare और valuable हैं। Aap unme से एक banne seekh रहे हैं।

### A I Ki Nirdharit Ke Liye Kyun Hai

Markets harmful outcomes produce करते हैं jab market forces खुद ही उन्हें correct नहीं करते। A I के लिए, तीन market failures regulation justify करते हैं:

**Information asymmetry:** A I systems के users aksar assess नहीं कर सकते की A I kaam कैसे करता है, वह कौन सा data use करता है, ya वह कौन से risks create करता है। A I diagnostic tool use करने वाला एक patient को कोई rasta नहीं है वह tool biased है ya नहीं evaluate करने का।

**Externalities:** A I systems un logon को harm कर सकते हैं jo transaction का party नहीं हैं। एक bank का credit A I loan applicants को harm कर सकता है jo उसके assess करने के लिए kabhi agree नहीं किए the.

**Accountability gaps:** Regulation के बिना, A I systems harm cause करते हैं तो किसी को भी accountable hold करना aksar impossible होता है। Algorithm को legal standing नहीं है। Vendor customer को blame करता है। Customer algorithm को blame करता है।

India hybrid approach chuna है: एक cross-sectoral data protection law (D P D P A) jo har personal data processing पर apply होती है, और financial, insurance, और securities regulators से sector-specific A I governance requirements के साथ milakar.

[BRANCH: "Data Fiduciary kya hai? Yeh mere liye kya matlab hai?"]
→ Alternative 1: Analogy

### D P D P A 2023 — Core Obligations

D P D P A तीन roles establish करता है:

**Data Fiduciary:** personal data processing का purpose और means decide करने वाला entity. Primary legal accountability bear करता है। Almost all A I deployments में: A I deploy करने का decision lene वाली organisation.

**Data Processor:** Data Fiduciary के naam में, और उसके instructions के under, personal data process करने वाला entity. Example: एक bank के naam में customer data process करने वाला A I vendor. Bank Fiduciary है; vendor Processor है।

यह हैं Fiduciary के सात core obligations:

**1. Lawful Processing** — personal data valid legal basis के साथ ही process किया जा सकता है — primarily consent most commercial processing के लिए। Legal basis के बिना personal data process करने वाला A I system unlawfully process कर रहा है chahe उसकी technical quality किसी भी तरह की ho.

**2. Purpose Limitation** — एक purpose के लिए collect किया गया data doosre purpose के लिए use नहीं किया जा सकता बिना एक separate legal basis के। Customer transaction data (payment processing के लिए collect किया गया) credit risk scoring के लिए use करने वाला A I system potentially अपने stated purpose से आगे का data use कर रहा है।

**3. Data Minimisation** — stated purpose के लिए necessary personal data ही collect किया जाना चाहिए। A I system को 50 data fields use नहीं करने चाहिए अगर 15 sufficient हैं।

**4. Accuracy** — Data Fiduciaries ensure करना चाहिए की A I systems में use किया गया personal data accurate है और up to date रखा जाता है। यह Pillar 3 (Data Quality Checks) से sidha connect होता है।

**5. Data Principal Rights** — jinki data process किया जा रहा है un logon को rights हैं: access, correction, erasure, और objection. Personal data process करने वाला A I system in rights का jawab dene की kshamta रखना चाहिए।

**6. Security Safeguards** — Data Fiduciaries "reasonable security safeguards" implement करना चाहिए personal data को breach से protect करने के लिए। यह Pillar 4 (Data Security) से sidha connect होता है।

**7. Breach Notification** — jab personal data breach होता है, Data Fiduciary Data Protection Board और affected Data Principals को notify करना चाहिए। यह Pillar 8 (Audit Logs) से connect होता है।

### Consent Architecture

D P D P A 2023 के under Consent: free, specific, informed, unconditional, और unambiguous होना चाहिए। Pre-ticked box consent नहीं है। Terms and conditions में buried होना informed नहीं है। "We may use your data for various purposes" specific नहीं है।

Consent पर aadharit personal data process करने waali A I systems के लिए — jo most commercial A I है — consent specific A I processing purpose के लिए obtain किया जाना चाहिए। A I recommendation engine A I-based profiling के लिए consent चाहिए। A I HR tool A I-assisted assessment के लिए consent चाहिए। Basic account registration के लिए obtain किया गया consent A I profiling के लिए separate consent के बिना extend नहीं होता।

[BRANCH: "Consent valid banati hai kya? Consent asli hai yeh main kab jaanu?"]
→ Alternative 2: ELI5

### India Ke Sector Regulators

D P D P A के ऊपर, India में sector-specific A I governance requirements चार key regulators से हैं:

**R B I (Banks, NBFCs, payments):** Board-level A I governance, audit trail, explainability, model validation. R B I का Master Direction on I T Governance 2021 sabhi scheduled commercial banks और select NBFCs पर apply होता है। India का banking sector India में technology professionals का सबसे बड़ा employer है — R B I के A I governance requirements समझना एक sidha career asset है।

**I R D A I (Insurance):** Board level पर Information Security Committee, A I systems को cover करने waali comprehensive information security framework, third-party A I providers के लिए mandatory vendor assessment. Insurance A I सबसे tezi से deployed sector है — underwriting, claims, fraud detection, customer service.

**S E B I (Capital markets):** A I/M L governance framework, kill switch, periodic model validation, disclosure. S E B I ne algorithmic trading systems के लिए kill switches man maaga है 2012 में — India का सबसे experienced A I regulator बनाया। अगर aap fintech ya capital markets के baare में soch रहे हैं, S E B I का framework essential knowledge है।

**Companies Act + MCA (All registered companies):** A I शामिल material risks के लिए Director accountability. Section 166 (duty of care and diligence) और Section 134 (board report on internal controls) A I को material business risk के roop में apply होते हैं। वह director jo A I deployment approve करता है बिना उसके governance architecture samajhne के — वह अपना duty of diligence discharge कर रहा है ya नहीं यह सवाल है।

### India Ki National A I Policy — Trajectory

India में abhi तक comprehensive A I-specific law नहीं है — E U जैसे jo E U A I Act enact किया है। India का current A I governance framework enacted D P D P A, sector-specific regulations, और NITI Aayog और MeitY से aane waale advisory principles को jodta है।

NITI Aayog का "Responsible A I" document तीन principles identify करता है: safety and reliability, equality and non-discrimination, privacy and security, transparency, accountability, और protection of positive human values. यह advisory हैं — law नहीं — लेकिन यह बताते हैं की India का regulatory trajectory कहाँ जा रहा है।

Proposed Digital India Act बताता है की India risk-based classification approach के taraf जा रहा है — E U A I Act की तरह। Is trajectory को samajhne का professional advantage: aap jo governance architectures aaj banate हैं वह bhavishya के requirements को absorb करने के लिए design किए जा सकते हैं, पूरी rebuild के बिना।

[BRANCH: "Kaunsa regulator mere liye apply karta hai? Main kaunse rules follow karoon yeh main kaise jaanu?"]
→ Alternative 3: Examples

### Mukhtasar — Session 8 Se Pehle Sochne Ke Liye

India का A I के लिए regulatory environment active है, accelerating है, और consequential है। D P D P A law है। R B I, I R D A I, और S E B I requirements in force हैं। Is landscape को samajhne वाले professionals aaj rare हैं और agle दस saal तक valuable रहेंगे।

तीन questions आपके samajh के लिए:

1. Data Fiduciary और Data Processor में फ़र्क क्या है? अगर एक company A I vendor use karke अपने customer data को analyse करती है, तो Fiduciary कौन है और Processor कौन है?
2. तीन core D P D P A obligations का naam batayen jo sidha A I system को कैसे design किया जाना चाहिए is पर affect करती हैं।
3. एक student kehta है: "D P D P A सिर्फ़ बड़ी companies पर apply होती है jo customer data का ज़्यादा होने। " यह accurate है?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "Data Fiduciary क्या है? यह मेरे लिए क्या मतलब है?"
> **Purpose:** restaurant analogy use karke Fiduciary/Processor distinction samjhao
> **Duration:** ~2 min

Ise restaurant की तरह socho.

**Data Fiduciary** restaurant का malik है। Malik decide करता है की कौन सा food serve करना है, kaune ingredients use करना है, और menu kaisa होगा। Malik food की quality और safety के लिए responsible है। अगर कोई sick ho jata है, तो malik accountable है — किसी farmer से नहीं, delivery driver से नहीं, chef से नहीं। Malik primary responsibility bear करता है।

**Data Processor** chef है। Chef malik के instructions के under ingredients को process करता है। Chef decide नहीं करता की क्या cook करना है — वह malik jo भी बताता है वह cook करता है। Food bad है तो malik responsible है, chef नहीं।

अब इससे A I पर apply करें। एक bank decide करता है की वह A I system deploy karega customer data analyse करने के लिए। Bank Data Fiduciary है — वह decide करता है की कौन सा data process करना है और क्यों। Jo A I vendor system built करता है और operate करता है, वह Data Processor है — वह bank के instructions के under data process करता है।

अगर A I system D P D P A violate करता है — keh lo, वह customer data use करता है बिना proper consent के — तो bank ही Data Protection Board fine karega. Vendor नहीं। क्योंकि bank decide किया था की data us तरह use ho.

लेकिन vendor को भी obligations हैं। Vendor data को सिर्फ़ bank के instructions के under process करना चाहिए, security safeguards implement करना चाहिए, और bank को data principal rights requests का jawab dene में help karni चाहिए। दोनों के obligations हैं, लेकिन Fiduciary के ज़्यादा extensive हैं।

आपके लिए professional के roop में: अगर aap A I deploy करने waali company में kaam करते हैं, तो आपकी company almost always Data Fiduciary है। Aap primary legal accountability bear करते हैं। Is लिए A I governance literacy mahatvapurn है — aap wahi है jo A I को compliant ensure करना है, सिर्फ़ technically working नहीं।

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "Consent valid banati है क्या? Consent असली है यह main कब jaanu?"
> **Purpose:** D P D P A के under valid consent को simplest tarike से samjhao
> **Duration:** ~2 min

Valid consent के baare में सोचने का सबसे आसान tarika. यह पाँच cheezon में sab होनी चाहिए:

**Free** — aap forced ya tricked नहीं the. अगर company kehti है "agree to our terms or we'll delete your account," तो यह free consent नहीं है।

**Specific** — aap exactly जानते हैं की aap क्या agree कर रहे हैं। "We may use your data for various purposes" specific नहीं है। "We use your purchase history to recommend products you might like" specific है।

**Informed** — aap actually samajh रहे हैं की aap क्या consent कर रहे हैं। अगर consent request 40 pages of terms and conditions में fine print में buried है, तो यह informed नहीं है। अगर यह clear, plain-language explanation है, तो यह informed है।

**Unconditional** — एक cheez के लिए consent doosri cheez के लिए bundled नहीं आती। Account create करने के लिए consent A I profiling के लिए automatically include नहीं होती। Har purpose के लिए अपनी खुद की consent की ज़रूरत है।

**Unambiguous** — aap clearly agree किए हैं। Pre-ticked box ambiguous नहीं है — यह consent के opposite है। Aap actively कुछ करना होगा — "I agree" click करना, box check करना, sign करना — यह batane के लिए की aapne consent दिया है।

A I के लिए key insight: अगर एक company आपका data collect करती है jab aap account के लिए sign up करते हैं, और phir us data को A I को train करने के लिए use करती है — credit scoring, job screening, medical risk assessment — तो यह एक alag purpose है। Account-signup consent इसके लिए cover नहीं करता। Company को A I processing के लिए separate, specific consent की ज़रूरत है।

India की ज़्यादा tar companies abhi तक is taraf resolve नहीं हुई हैं। A I already running है। Consent architecture basic data collection के लिए design किया गया था, A I processing के लिए नहीं। वह gap closing India में D P D P A compliance teams के लिए right now एक active kaam है।

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "कौन सा regulator मेरे लिए apply करता है? Main कौन से rules follow karoon यह main कैसे jaanu?"
> **Purpose:** alag alag organisations के लिए regulatory mapping के worked examples
> **Duration:** ~2 min

यहाँ चार organisations हैं, और aap उनकी applicable regulatory frameworks का map करेंगे:

**1. A I-powered personal loan processing provide करने वाली एक private sector bank.**
Applicable regulators: **R B I + D P D P A + Companies Act.** R B I का Master Direction on I T Governance board-level A I governance, audit trails, और explainability की ज़रूरत करता है। D P D P A apply होती है क्योंकि A I personal data process करता है। Companies Act apply होता है क्योंकि A I directors account for करने वाला एक material operational risk है।

**2. A I diagnostics को B 2 B service के roop में hospitals को provide करने वाली एक Series B health-tech startup.**
Applicable regulators: **D P D P A + Companies Act.** Health data D P D P A के under sensitive personal data है — तीन obligations apply होती हैं। India में healthcare-specific A I framework abhi नहीं है — यह एक regulatory gap है। Startup को D P D P A का comply करना होगा और ensure करना होगा की उसकी governance architecture future healthcare A I regulations को absorb करने के लिए robust enough है।

**3. A I को motor vehicle claims assessment के लिए use करने वाली एक general insurance company.**
Applicable regulators: **I R D A I + D P D P A + Companies Act.** I R D A I का Information and Cyber Security Guidelines 2023 Information Security Committee, comprehensive security framework, और vendor assessment की ज़रूरत करता है। D P D P A customer claim data के लिए apply होती है। Companies Act director accountability के लिए apply होता है।

**4. A I को production quality control के लिए deploy करने वाली एक listed manufacturing company.**
Applicable regulators: **Companies Act + S E B I LODR + D P D P A.** Listed company के roop में, S E B I के Listing Obligations and Disclosure Requirements apply होते हैं। Companies Act director accountability के लिए apply होता है। D P D P A apply होती है अगर employee ya customer data A I में process होता है।

Key insight: **D P D P A और Companies Act near-universal हैं.** India में almost har A I deployment पर वह apply करते हैं। Sector-specific frameworks — R B I, I R D A I, S E B I — industry के aadhar पर layers add करते हैं। Jo A I governance architecture sector framework को satisfy करता है वह almost always D P D P A baseline को भी satisfy करता है — लेकिन vice versa नहीं।

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Data Fiduciary क्या है? यह मेरे लिए क्या मतलब है?" | After "A I की Nirdharit के लिए क्यों है" — before D P D P A Obligations | Alt 1: Analogy |
| 2 | "Consent valid banati है क्या? Consent असली है यह main कब jaanu?" | After Consent Architecture — before Sector Regulators | Alt 2: ELI5 |
| 3 | "कौन सा regulator मेरे लिए apply करता है? Main कौन से rules follow karoon यह main कैसे jaanu?" | After National A I Policy — before Closing | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Hindi translation of English v1.0 | Arena Agent |
