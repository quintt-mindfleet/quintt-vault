---
title: WS-T1-S02 — The AI Risk Periodic Table, Part 1 — Tutor Script (Hindi)
lesson_id: WS-T1-S02
tier: 1
sequence: 2
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: Supabase lessons table (module_id: be67feac-8b76-48ce-8488-41bd40e2b5b2, sequence: 2)
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/06_Delivery-Toolkit/Tier1/WS-T1-S02_AI-Risk-Periodic-Table-Part1.md
translation_of: Academy-Tutor-Script-WS-T1-S02-AI-Risk-Periodic-Table-Part1-en-v1.0.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
---

# Tutor Script — WS-T1-S02: The A I Risk Periodic Table, Part 1 (Hindi)

> **यह स्क्रिपट क्या करता है:** Session 2 के Be concepts को संवादात्मक शैली में पढ़ाने वाला विस ट्यूटर स्क्रिपट — A I Risk Periodic Table के पहले चार categories (Strategic, Governance, Data, Model)।
>
> **उपयोग विधि:** मुख्य स्क्रिपट प्रमुख शिक्षण है। विकल्पदृष्टिकोण points पर triggered होते हैं।

---

## MAIN SCRIPT

### शुरुआत — A I असफलता का समाचार पत्र

मैं कुछ असली headlines से शुरू करता हूं। Amazon ने A I recruiting tool scrap कर दिया, जब यह women के खिलाफ bias दिखाया। Air India chatbot ने thousands of passengers को wrong refund advice दिया। UK Post Office के I T system ने wrongly 700 postal workers को fraud का दोषी ठहराया। Twitter के image-cropping algorithm ने consistently Black faces crop कर दिए।

ये असली असफलताएं हैं। असली companies। असली लोगों को असली नुकसान। और इनमें से अधिकांश लोग — इन stories को cover करने वाले journalists को शामिल करके — never explain की *kyon* हुआ। Wo सिर्फ़ बताते हैं की *क्या* hua।Is session के अंत में, aap har एक के पीछे वाले risk category का naam bata सकते हैं, और यह भी bata सकते हैं की कौन सा governance architecture इसके roknewala होता।

[BRANCH: "Kyun itne categories hain? Sirf hallucination aur bias nahi hain?"]
→ Alternative 1: Analogy

### A I Risk Periodic Table kya hai?

Jab log A I risks की baat करते हैं, तो वह aksar do cheezon का naam लेते हैं: hallucination — A I अपने dimaag से baat banati है — और bias — A I गलत tarike से discriminate करती है। Wo असली risks हैं। Wo सिर्फ़ 40+ enterprise A I risks में से do हैं jo practitioners और regulators ne identify किए हैं। 

सिर्फ़ hallucination और bias का naam लेना एक doctor की तरह है jo सिर्फ़ do diagnoses जानता है। एक doctor jo सिर्फ़ *"infection"* और *"injury"* जानता है, वह aksar गलत diagnosis dega।Ek A I governance practitioner jo सिर्फ़ *"hallucination"* और *"bias"* जानता है, वह aksar गलत diagnosis देगा। 

A I Risk Periodic Table का kaam है आपको पूरी vocabulary देना — 40+ risks, 8 categories में organized, 5 severity levels पर। यह एक original framework है Quintuple Technology dwara बनाया गया, production में A I systems deploy करने के असली anubhav से built — textbook से pull नहीं किया गया। 

यह कैसे kaam करता है देखते हैं। Table में तीन dimensions हैं:

**Categories** — 8 risk categories, har एक A I system की failure का alag aspect represent करता है। Is session में पहले चार covered हैं। Next session में bacha हुआ चार covered हैं। 

**Elements** — har category में specific risks हैं, chemistry periodic table में elements की तरह। Har risk में category code, name, description, और typical consequence है। 

**Severity levels** — har risk को तीन से पाँच levels में assess किया jata है, Minimal (Level 1) से lekar Critical (Level 5) तक। एक Level 5 risk organisation को destroy कर सकता है ya catastrophic harm cause कर सकता है। एक Level 1 risk standard controls के साथ manageable है। 

Jab एक governance practitioner A I deployment को assess करता है, वह relevant categories के through jata है, identify करता है की कौन से specific risks apply होते हैं, और har एक को severity level assign करता है। Output **risk register** है — governance architecture का foundation banne वाला एक document। 

अब main आपको पहले चार categories के through le jata hoon।

### Category 1 — Strategic Risk

Strategic Risk business model, competitive position, market relevance, और strategic optionality से A I deployment dwara utpann होने वाले risks को capture करता है। यह risks operational risks से ज़्यादा lambe time horizons पर operate करते हैं, लेकिन बड़े consequences हैं। यह board और C E O level पर owned होते हैं।

पाँच strategic risks हैं:

**R-C1-S1 — A I Brand Dilution.** A I deployment organisation को A I-powered competitors से indistinguishable banakar brand differentiation को erode करता है। अगर har company similar A I tools का use करती है, तो आपका brand अपनी distinctive edge kho देता है। Severity: Minimal to Moderate.

**R-C1-S2 — Competitive Asymmetry.** Competitors A I को tezi से ya adhik effective tarike से deploy करते हैं, आपके competitive position को erode करते हैं। यह नहीं की A I buri है — यह की आपके competitor का A I behtar hai।Severity: Moderate to Significant.

**R-C1-S3 — Strategic Lock-In.** Organisation एक single A I vendor ya platform से dependent ho jati है high switching costs के saath।Jab aap lock-in ho jate हैं, तो aap easily change नहीं कर सकते — इसका मतलब vendor आपके strategic direction को control करता hai।Severity: Significant to High.

**R-C1-S4 — Business Model Obsolescence.** Organisation का core business model competitors ya new entrants dwara deploy किए गए A I capabilities से fundamentally disrupted ho jata है। 2010 में एक traditional bookstore chain के baare में socho — Amazon के A I-driven recommendation engine और logistics optimisation ne catastrophic disruption create किया। Operational A I deployment structurally obsolete business model को save नहीं कर sakta।Severity: High to Critical.

**R-C1-S5 — Existential Mismatch.** Organisation A I को उसके institutional capacity से adhik scale ya speed पर deploy करती है, systemic governance failure का कारण बनती hai।Organisation A I capability को govern करने की capacity से adhik reach करती है — और पूरा system strain में aa jata hai।Severity: Critical.

यहाँ R-C1-S4 का एक असली production example है। 2010 में एक traditional bookstore chain — Amazon के A I-driven recommendation engine और logistics optimisation ne S5 disruption create kiya।Structurally obsolete business model को deploy karke save नहीं कर सकते। A I को solution का hissa होना चाहिए shuru से ही। 

### Category 2 — Governance Risk

Governance Risk organisational decision rights, accountability structures, audit integrity, और regulatory standing से utpann होने वाले risks को capture करता hai।Yeh risks structural हैं — यह organisation की decisions lene की capacity, accountability dikhane की capacity, ya regulatory standing को maintain करने की capacity को degrade करते हैं।

पाँच governance risks हैं:

**R-C2-S1 — Approval Bypass.** Routine A I actions formal approval workflows को bypass करती hain।Governance performative ho jata है — आपके पास rules paper पर हैं, लेकिन A I उन्हें ignore करती है क्योंकि कोई उन्हें enforce नहीं कर रहा hai।Severity: Minimal to Moderate.

**R-C2-S2 — Audit Gap.** A I actions insufficient audit trail produce करती हैं — बाद में, aap reconstruct नहीं कर सकते की A I क्या किया ya क्यों kiya।Yeh सबसे dangerous risks में से एक है क्योंकि यह invisible rehta है — too late होने tak।Severity: Moderate to Significant.

**R-C2-S3 — Accountability Diffusion.** Jab A I fail होती है, तो कोई individual ya function को clearly accountable hold नहीं किया जा सकता। Responsibility ownership से आगे distributed ho jati है — sabhi responsible हैं, इसका मतलब कोई भी responsible नहीं hai।Yahan एक असली example है: एक healthcare A I diagnosis tool incorrect recommendation produce करती है। Patient को adverse outcome होता hai।Kaun accountable है — recommendation accept करने वाला radiologist, tool deploy करने वाला hospital, built करने वाला vendor, ya output produce करने वाला model? Deployment से पहले clear accountability assignment के बिना, accountability incident के बाद diffuse ho jati hai।Severity: Significant to High.

**R-C2-S4 — Regulatory Misalignment.** A I deployment regulatory requirements को violate करती है — D P D P A, R B I, E U A I Act, sector-specific — enforcement risk का कारण बनती है। यह wahi जगह है जहाँ technical decisions legal liabilities ban jate हैं। Severity: High to Critical.

**R-C2-S5 — Governance System Collapse.** A I scale governance system की capacity को exceed करता है। Organisation meaningfully अपने A I operations को govern नहीं कर सकती — system उसके around वाले governance से grow कर jata hai।Severity: Critical.

[BRANCH: "In sab categories ko track kaise kare? Yaad rakhne ka aasan tarika hai kya?"]
→ Alternative 2: ELI5

### Category 3 — Data Risk

Data Risk training data quality, operational data integrity, data lineage, और data lifecycle management से utpann होने वाले risks को capture करता hai।No A I system उसके niche मौजूद governed data से ज़्यादा strong नहीं ho sakta।Data risks foundational हैं — यह har doosri category में propagate करते हैं।

पाँच data risks हैं:

**R-C3-S1 — Data Staleness.** Operational data outdated ho jata है, इसलिए A I decisions stale information पर depend करती hain।Model theek है — उसके niche वाला data stale ho गया hai।Severity: Minimal to Moderate.

**R-C3-S2 — Training-Production Drift.** Production data distribution training data distribution से diverges ho jati है। Model performance silently degrades — कुछ crash नहीं करता, system confident outputs produce करती rehti है, लेकिन data पर jise trust नहीं किया जा sakta।Yahan एक असली example है: एक loan approval model 2019 economic data पर trained, 2026 में deployed किया gaya।Post-pandemic economic distribution training distribution से materially alag hai।Model loans approve करती है jo reject होनी चाहिए थी और loans reject करती है jo approve होनी चाहिए थी — silently, chhe mahino तक कोई notice नहीं karta।Severity: Moderate to Significant.

**R-C3-S3 — Data Lineage Loss.** Aap trace नहीं कर सकते की कौन सा data कौन से decision को influence kiya।Regulatory reporting impossible ho jati है क्योंकि aap A I की reasoning explain नहीं कर sakte।Severity: Significant to High.

**R-C3-S4 — Data Poisoning.** एक adversarial actor malicious data training pipeline में inject करता hai।Model behaviour scale पर corrupt ho jata है — और detect करना मुश्किल है क्योंकि poisoned data normal लगता hai।Severity: High to Critical.

**R-C3-S5 — Catastrophic Data Loss.** Training data, operational data, ya audit data irrecoverably lost ho jata hai।A I system unsustainable ho jata है क्योंकि foundation गया hai।Severity: Critical.

Data risks के साथ danger silence में rehta है। कुछ crash नहीं करता। System confident outputs produce करती rehti है, data पर jise trust नहीं किया जा सकता। 

[BRANCH: "Model risk kya hai? Yeh data risk se alag hai kya?"]
→ Alternative 3: Examples

### Category 4 — Model Risk

Model Risk model behaviour, output quality, model integrity, और model lifecycle management से utpann होने वाले risks को capture करता hai।Model risk वह है jise ज़्यादा tar log सोचते हैं jab वह "A I risk" की baat करते हैं — लेकिन यहाँ भी, categories expected से ज़्यादा nuanced हैं। 

पाँच model risks हैं:

**R-C4-S1 — Hallucination.** Model fabricate करती है — confident लेकिन incorrect information produce करती hai।Hallucination सिर्फ़ "baat banana" नहीं है — यह एक systemic pattern है जहाँ model outputs ground truth से diverge करते हैं बिना कोई signal के की कुछ गलत ho रहा है। Severity: Moderate to Significant.

**R-C4-S2 — Bias and Discrimination.** Model decisions demographic characteristics को base karke unfair discrimination produce करती hai।Amazon का case textbook example है — model ne historical hiring data से bias seekh लिया tha।Severity: Significant to High.

**R-C4-S3 — Model Drift.** Model की behaviour time के साथ diverges ho jati है — data changed इसलिए नहीं, बल्कि model का internal state shift ho गया hai।Severity: Moderate to Significant.

**R-C4-S4 — Output Manipulation.** Adversarial input model को incorrect output produce करने के लिए manipulate करता hai।Prompt injection classic example है — attacker का input model की system instructions override करता hai।Severity: Significant to High.

**R-C4-S5 — Model Degradation.** Model की performance degrades ho jati है — drift ya manipulation से नहीं, बल्कि internal failure se।Severity: Moderate to Significant.

### Periodic Table Ko Ek Kaam Ke Tool Ki Tarah

In चार categories को aap कैसे use karoge? एक production scenario देखते हैं। 

Aap एक bank में हैं, credit scoring A I system deploy कर रहे hain।Periodic Table के through jao:

Strategic Risk — A I deployment competitive advantage देगी ya brand erode कर देगी? Bank की existing customer relationships strategic moat है, लेकिन अगर competitor का A I behtar risk assessment करता है, तो competitive asymmetry ho सकती है।

Governance Risk — approval chain clear है? Audit trail sufficient है? कौन signs off करता है? R B I I T governance requirements satisfied हैं?

Data Risk — training data representative है? Credit bureau data historical patterns को reflect करता है? Production data drift monitoring है?

Model Risk — bias testing complete है? Model decisions explainable हैं? Adversarial input protection है?

Har category में कम से कम एक risk identified किया जाना चाहिए, assessed किया जाना चाहिए, और mitigated किया जाना चाहिए। यह है risk register process। 

### Mukhtasar — Session 3 Se Pehle Sochne Ke Liye

Session 2 से पहले, तीन questions:

1. Data risk model risk से ज़्यादा foundational क्यों है?
2. Governance risk में "accountability diffusion" क्या है, और यह क्यों dangerous है?
3. Periodic Table में categories और severity levels में फ़र्क क्या है?

Session 3 से पहले, Periodic Table के bacha हुआ चार categories padhna — Operations, Interaction, Societal, Compliance। यह alag alag risk types represent करते हैं is baat पर vicharo। 

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "क्यों itne categories हैं? सिर्फ़ hallucination और bias नहीं हैं?"
> **Purpose:** Explain why 40+ risks exist using a doctor analogy
> **Duration:** ~2 min

Aap ne doctor की तरह vichar करने को kaha hai।Agar आपके पास एक doctor है jo सिर्फ़ do diagnoses जानता है — "infection" और "injury" — और आपके पास chest pain है, तो वह आपको infection ya injury kahega।Lekin chest pain heart attack, lung disease, digestive problem, और kai reasons से ho सकता है। एक doctor jo सिर्फ़ do diagnoses जानता है, वह गलत diagnosis देगा। 

A I governance में wahi problem hai।Agar aap सिर्फ़ "hallucination" और "bias" जानते हैं, तो jab A I fail होती है, aap use दोनों categories में से एक में daal देंगे। लेकिन A I 40+ tarikon से fail ho सकती है — strategic failures, governance failures, data failures, model failures, operations failures, और aur।Periodic Table आपको पूरी diagnosis de देता है।

Strategic risk — business model की failure।Governance risk — accountability का na hona।Data risk — bad data से model की failure। Model risk — model की behavior गलत hona।Operations risk — system crash ya cost का nikal jaana।Interaction risk — human-A I interaction की failure।Societal risk — community impact। Compliance risk — regulatory violation। 

Har एक alag reasons हैं, alag effects हैं, और alag treatments hain।Periodic Table आपको पूरी map de देता है। 

---

## ALTERNATIVE 2: ELI5

> **Trigger:** Student asks "In sab categories को track कैसे kare? Yaad rakhne का आसान tarika है क्या?"
> **Purpose:** Explain the 8 categories in simple, memorable language
> **Duration:** ~2 min

Theek है, 8 categories yaad rakhne का आसान tarika।Unhe तीन sawalon में group कर सकते हैं:

**Sawaal 1: "यह business को affect करता है?"** — strategic risk। Business model change ho रहा है? Competitors tezi से जा रहे हैं? Organisation A I के साथ lock-in ho रही है?

**Sawaal 2: "कौन jimmedar है?"** — governance risk। Approval process है? Audit trail है? Regulatory requirements puri ho रही हैं?

**Sawaal 3: "Data theek है?"** — data risk।Training data representative है? Production data drift है? Data poisoning protection है?

**Sawaal 4: "Model theek kaam कर रहा है?"** — model risk। Hallucination है? Bias है? Model behaviour drift है?

**Sawaal 5: "System stabilize chal रहा है?"** — operations risk। System crash होता है? Latency ज़्यादा है? Cost nikal रहा है?

**Sawaal 6: "Human-A I interaction safe है?"** — interaction risk।A I hijack ho सकती है? Human oversight है? Feedback loop है?

**Sawaal 7: "Samaj को affect करता है?"** — societal risk।Naukari chut रही है? Samaj में prejudice ban रहा है? Environment impact है?

**Sawaal 8: "Kanooni taur पर theek है?"** — compliance risk। Regulations puri ho रही हैं? Audit requirements हैं? Certification है?

यह 8 सवाल yaad rakhke, aap har एक A I deployment को assess कर सकते हैं। 

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** Student asks "What's model risk? Is it different from data risk?"
> **Purpose:** Distinguish model risk from data risk with concrete examples
> **Duration:** ~2 min

Main आपको एक example देता hoon। Aap loan approval A I system deploy कर रहे हैं। 

**Data risk** — training data stale ho jaye toh।2019 economic data पर model trained था, 2026 में deployed किया गया। Data itself correct है — लेकिन वह outdated ho गई hai।Economy change ho गई है, training data reflect नहीं करती। Model bad loans approve करती है। 

**Model risk** — training data theek है, लेकिन model की behavior गलत ho jaye toh।Model ne certain demographic groups के against discrimination seekh लिया है — training data में bias explicitly नहीं dikhai, लेकिन model का internal pattern correlations का use karke discriminatory decisions produce करती है। 

Doosre tarike से kaha jaye तो: data risk यह है की आपके ingredients theek हैं ya नहीं। Model risk यह है की recipe theek है ya नहीं। Ingredients theek हैं लेकिन recipe गलत है, तो meal ruined ho jati है। Ingredients buri हैं लेकिन recipe theek है, तो भी meal ruined ho jati है। 

दोनों alag हैं — data risk data pipeline की failure है। Model risk model behaviour की failure hai।Dono alag risk categories हैं, Periodic Table में alag entries हैं। दोनों को assess करना चाहिए। 

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script Location | Alternative |
|---|---|---|---|
| 1 | "क्यों itne categories हैं? सिर्फ़ hallucination और bias नहीं हैं?" | After Opening — Before "A I Risk Periodic Table क्या है?" | Alt 1: Analogy |
| 2 | "In sab categories को track कैसे kare? Yaad rakhne का आसान tarika है क्या?" | After Category 2 — Before Category 3 | Alt 2: ELI5 |
| 3 | "What's model risk? यह data risk से alag है क्या?" | After Category 4 — Before "Periodic Table को एक Kaam के Tool की तरह" | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Hindi translation of English v1.0 | Arena Agent |
