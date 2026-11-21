---
title: FDE-F5.1.3 — Success Criteria and Scope — टीचर स्क्रिप्ट (हिंदी)
lesson_id: FDE-F5.1.3
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 3
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 10, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.1.3_Success-Criteria-and-Scope.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# टीचर स्क्रिप्ट — FDE-F5.1.3: success criteria and scope

> **यह स्क्रिप्ट क्या करता है:** Voice tutor teaching FDE Strand F5, Unit 10, Lesson 3 — success criteria and scope सिखाता है। बातचीत के one-on-one teaching style। explanation, connection, code से material real लगने लगता है।
>
> **कैसे उपयोग:** Main script पहले teaching है। Alternatives branching points पर trigger होते हैं, जब छात्र को अलग angle चाहिए। Code examples सभी भाषा संस्करणों में अंग्रेज़ी में हैं।

---

## MAIN SCRIPT

### शुरुआत — सब कुछ measured, कुछ नहीं moved

A pilot concluded। Every acceptance test passes: screens exist, data loads, reports generate, smoke tests green, defect count tolerance के अंदर, और customer project manager signs। Delivery both organisations में successful recorded किया गया।

Six months बाद कोई use नहीं करता है।

Post-mortem — different reason के लिए रखा गया — पाता है कि process unchanged है जिसे improve करने के लिए बना था। Reconciliation still two days लेता है, क्योंकि new system second export produce करता है jo first के खिलाफ hand match की जाना चाहिए। Workaround जिसे हटाने के लिए बना था itu को new member है: old spreadsheet vn maintain किया जाता है, अब new system से feed किया जाता है।

Acceptance record में कुछ false नहीं था। System ने acceptance tests कहा किया what it would do। What missing था एक criterion of different kind — एक जो पूछता है कि **discovery में identified cost** move हुआ या नहीं — और कोई ने write नहीं किया, क्योंकि acceptance tests specification से derived थे और specification features से derived थी।

तीन causes, और वे compound करते हैं:

| Cause | Mechanism |
|---|---|
| Criteria build से derived bukan problem से | Acceptance tests specification mirror करते हैं, और specification capabilities list करता है |
| Problem measurably stated never | F5.1.1 discipline skipped था, इसलिए success criterion के खिलाफ लिखने के लिए कुछ नहीं था |
| Sign-off terminal event treat किया गया | Engagement evidence के moment पर close होता है, jo wrong moment है |

> **A criterion delivery team fail नहीं कर सकता वह criterion नहीं है। यदि प्रत्येक reasonable implementation pass करेगा, यह completion measure करता है, value नहीं।**

[BRANCH: "acceptance और success में अंतर क्या है? एक जैसे लगते हैं।"]
→ Alternative 1: Analogy

### तीन kinds of criteria, और केवल एक success है

Professional engagement तीन tiers पर criteria write करता है, और hook में mistake केवल पहला write करना था:

| Tier | question | Written by | Example form |
|---|---|---|---|
| **Acceptance** | capability specification working है? | Delivery, customer के साथ agreed | "Phone पर capture count manager view में same session के अंदर appears" |
| **Adoption** | use किया जाता है, intended people द्वारा, intended way में? | Delivery plus operations | "पंद्रह consecutive working days पर, कम से कम 80% visits system में recorded होते हैं तर्क बाद में नहीं" |
| **Outcome** | discovery में identified cost move हुआ? | Customer, delivery help के साथ | "Month-end reconciliation two person-days से less than half a day falls" |

तीसरा tier है jo customer participation require करता है और jo teams avoid करते हैं, क्योंकि यह पूरी तरह their control में नहीं है। यह avoidance defect है। **Outcome criterion shared, attributed, conditions subject हो सकता है — लेकिन यह exist करना चाहिए, या engagement कोई तरीका नहीं है answer denial के लिए jo बाद में कोई पूछेगा।**

दूसरा tier है jo सबसे ज़्यादा entirely omitted किया जाता है, और यह diagnostic है: एक system jise acceptance pass होता है और adoption fail होता है usmein problem है jo acceptance tests कभी देख नहीं सकते — एक workflow jise fit नहीं करता, training gap, permission jo edge case block करता है jo matter करता है।

### criterion usable बनाने के लिए क्या करता है

चार properties, और criterion missing कभी भी close पर argue किया जाएगा:

| Property | Test | Failing उदाहरण |
|---|---|---|
| **Observable** | कोई look कर सकता है और decide कर सकता है | "Process efficient है" |
| **Attributed** | Data source नामित है | "Users happier hain" |
| **Thresholded** | एक number और comparison | "Reconciliation improves" |
| **Dated** | Window jisme measure किया जाता है | "Eventually, reconciliation faster hai" |

Right column में weak forms एक feature share करते हैं: वे सभी statements हैं jo कोई dispute नहीं कर सकता और कोई verify नहीं कर सकता। यह combination phraseing का accident नहीं है; यह भाषा क्या करती है जब speaker sure नहीं है कि commitment achievable है। **Criterion write करना jise आप fail कर सकते हैं courage act है, और यह whole job है।**

### outcome ke लिए हर outcome को दो comparisons चाहिए

Baseline tanpa outcome criterion unmeasurable है, और counterfactual tanpa यह uninterpretable है:

| Element | Why | Cheap version |
|---|---|---|
| **Baseline** | number sebelum | Change से दो सप्ताह measure करें, roughly |
| **Counterfactual** | what anyway happen होगा | trend, comparable site, या process other team में |

Counterfactual है jo delivery protect करता है close पर सबसे common challenge से: "it anyway improve होगा"। यदि process worsening trend था, एक improvement jo merely flatten करता है genuine result है — और यह visible है केवल यदि trend recorded था। यदि other team same process unchanged run किया, that team comparison है।

jahaan dono exist नहीं करते, honest statement claim पर limitation है, और advance limitation write करना cost nothing करता है और credibility बाद में preserved करता है।

### done ka definition, customer language में

Engagement के start पर एक useful discipline है customer se finished state describe करने के लिए own words में, और फिर एक paragraph में numbers के साथ write back करने के लिए।

| Vague | Rewritten |
|---|---|
| "Working system jo staff use कर सकता है" | "किसी भी working day पर, field staff member phone se visit record कर सकता है, manager hour के अंदर count देख सकता है, और month-end reconciliation manual matching need नहीं करता, एक territory के लिए, eight weeks के लिए" |
| "Pilot-ready" | "Sponsor को demonstrate करने योग्य, real team own data के साथ onboard करने योग्य, operators ordinary day unassisted run करने योग्य, hosted deployment पर" |

Right-hand column में left lacks एक property है: यह check कर सकता है jis meeting में नहीं था। "done" ka matlab what hoना चाहिए यदि यह survive करना है customer own staff contact में, jo exactly yahi hold करेंगे jo usmein likha है।

### Scope as Three Zones

Scope usually included what के list के रूप में written किया जाता है, जो document का आधा हिस्सा है। और halva boundary है, और boundary तीन zones है:

| Zone | Meaning | Artefact |
|---|---|---|
| **In** | Is engagement के लिए committed | Acceptance criteria ke साथ delta table |
| **Deferred** | Necessary agreed, abhi नहीं, revisiting trigger ke साथ | Deferral register |
| **Dropped** | karna hain nahi, और why | One line प्रत्येक, same document में |

Middle zone है jo scope negotiable बनाता है adversarial होने बिना, और यह doing है refusal ko sequence में convert करना। "We are not doing that" competence ya commitment के बारे में argument invite करता है। "That is deferredल reconciliation stable है, और यह trigger है" trigger के बारे में argument invite करता है, jo बहुत better argument है।

तीसरा zone harder है और matter करता है look से । A dropped item, reason recorded, conversation recurring rokता है month two में। An item dropped और forgot omission बन जाता है, jo neglect से indistinguishable है और worst possible time पर discovered होगा।

### deferral register

Register four columns वाला table है, और था जो use honest रखता है:

| Item | Why nahi abhi | Revisit trigger | What true hona chahiye start se trc |
|---|---|---|---|
| Governance depth,e.g. fine-grained audit views | Day run करने के लिए need नहीं; need evidence exist नहीं करता अभी | First sponsor per-learner activity evidence ke लिए puchta hai | Sponsor request, और defined audit question |
| Bulk onboarding and exports | Pilot size require नहीं करता; operator single enrolments kar सकता है | Than fifty learners, ya second cohort | Operator workflow में measured capacity constraint |
| Erasure and consent-withdrawal paths | Pilot evidence ke critical path में नहीं | Real learner data accept करने से पहले | Retention schedule and data map |

Do properties professional instrument बनाते हैं parking lot के बजाय। **Har deferral owner-facing reason है**, work terms में phrased, effort ya budget terms में नहीं। "Not needed to run a day" constraint के बारे में professional statement है। "We ran out of time" past के बारे में statement है jise customer wonder karta है कि और क्या cut किया गया।

**Har deferral risk बन सकता है, risk ke रूप में stated।** Deferred item jise pilot depend nonetheless करता है deferred नहीं है; यह hidden prerequisite है deferral clothes पहनe hua। Test F5.1.2 reversibility column है: यदि delta something touch करता है jise deferral cover करता है, deferral dependency है और escalate करना चाहिए in-zone ya delta change करना चाहिए।

> **Deferred trigger के साथ decision है। Forgotten victim ke साथ decision है।**

### pilot ke लिए "ready" ka matlab

Pilot scope distinctive job है: यह **evidence produce करने के लिए sufficient** है, business run करने के लिए sufficient नहीं। यह ready के workable definition देता है, four capabilities के रूप में expressed feature list ke बजाय:

| Capability | Test |
|---|---|
| **Demonstrable** | core loop dikha ja sakta hai दस मिनट में, own data के साथ |
| **Onboardable** | Real team sign up ho सकता है, real data के साथ, delivery team presence बिना |
| **Operable** | Work karne wale log ordinary day complete कर सकते हैं unassisted, एक exception सहित |
| **Hosted** | Wo somewhere durable run करता है, rollback and backup के साथ, laptop पर नहीं |

तीसरा capability है jo skip किया जाता है, और omission evidence के लिए fatal है: एक pilot jisme operators call karna padta hai jab kuch wrong hota hai vo delivery team measure karta hai, product नहीं।

### Scope creep usually scope ambiguity costume पहनe hua

Last structural point। Most scope disputes caused नहीं होते customer mind change करने से; ve caused होते hain original scope being written language में jise later request admit किया।

| Ambiguous | Why creep invite karta hai | Likha gaya है |
|---|---|---|
| "Reporting" | ranges view se analytics suite तक | "Two named views, listed, fields specified ke साथ" |
| "Integration accounting system के साथ" | Export ya bidirectional sync हो सकता है | "One-way export 06:00 daily, is schema में" |
| "Pilot team ke लिए Support" | Availability undefined | "Named channel, one working day ke अंदर answer, pilot duration ke लिए" |

Remedy detail own sake नहीं है — यह **customer expectation and yours differently ho सकता है items list, explicit named।** Ambiguity drafting failure नहीं है jise everywhere eliminate किया जाए; यह risk है locate and price करने के लिए।

### The one that matters

> **Write jo success evidence ka kam karenge result ke पहले jise be fond of ho**

Hook का pilot fail नहीं हुआ jise measure किया, jo wrong things measure karenge definition है। Har criterion specification से derived था, specification features से, और chain में कहीं sentence "reconciliation takes two days today" नहीं था।

Yah sentence whole apparatus hai. Uske saath, criteria checkable बन जाते hain, deferrals sequenced, और sign-off customer world ke about claim बन जाता hai delivery team compliance ke बजाय। Uske bina, harek downstream well-formed hai, verifiable hai, और kisi cheez aimed hai.

### Closing — Unit U10 ka end

तीन प्रश्न:

1. Acceptance success नहीं hai। Criteria तीन tiers exist hain, outcome tier customer participation require karta hai why?
2. Criterion usable banane ke लिए चार properties hain, criterion jise fail karna hain why not criterion hai?
3. Scope three zones hai। Kaun sa zone scope negotiable banata hai adversarial होने बिना, kaise?

**Unit U10 end।** Interview, map, commit — evidence, cost aur promise। **Next: F5.2.1 — Audience-Specific Communication,** jisme same commitment explain करना है sponsor, operator aur engineer ko bilkul bataya ja sake wala kuch bithana hai dusre ko।

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "acceptance और success में अंतर क्या है? एक जैसे लगते हैं।"
> **Purpose:** car-purchase analogy उपयोग acceptance vs success explain करता है।
> **duration:** ~2 min

इसे इस तरह सोचें। You car buy karte hain। Do different questions hain।

**Acceptance** पूछता है: car work karta hai? Drive kar sakte hain? Brakes wheels rokte hain, engine start karta hai, lights aate hain? Ye acceptance tests hain — verifiable, checkable, aur delivery team confirm kar sakta hai har ek। "Brakes wheels rokte hain" — koi car tak ja sakta hai aur pedal daba sakta hai। Ye acceptance criterion hai।

**Success** पूछता hai: car life change karta hai? Commute kam hua? Bus leni band hui? Time par aaye? Ye outcome criteria hain — aur measurement के लिए *apki* participation require karte hain। Factory floor se check nahi kar sakte hain। You ko puchna padega।

ab pilot dikhayein jisme har acceptance test pass hota hai — car drive karta hai, brakes work karte hain, lights aate hain — aur customer sign-off karta hai, aur six months बाद koi use nahi karta hai। Why? Kisi ne outcome criterion nahi likha: "commute time 90 minutes se 30 falls." Acceptance tests specification से derived the — "car four wheels aur engine ke saath" — aur specification features से derived thi. Aur chain में कहीं sentence "commute takes 90 minutes today" nahi tha

Teeen tiers hain: acceptance (work karta hai), adoption (log intended way में use kar rahe hain — car sach me drive kar rahe hain, garage me nahi chhod rahe hain), aur outcome (commute time hua hai ya nahi). Doosra tier hai jo sabse jaada entirely omitted kiya jata hai, aur ye diagnostic hai: car jise acceptance pass hota hai lekin garage me baith jata hai usmein problem hai jo acceptance tests kabhi nahi dekh sakte — seat comfortable nahi hai ho sakta, parking impossible ho sakta hai, license nahi mil sakta। Ye acceptance failures nahi hain। Ye adoption failures hain।

aur criterion usable banane ke properties — observable, attributed, thresholded, dated — difference hai "process efficient hai" (koi dispute nahi kar sakta, koi verify nahi kar sakta, koi hold nahi kar sakta) aur "reconciliation two person-days se less than half a day falls" (sab number dekh sakte hain, source pe agree kar sakte hain, threshold set kar sakte hain, window date kar sakte hain) ke beech.

Criterion write karna jise fail kar sakte hain courage act hai. Aur ye whole job hai.

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "criterion weak write kiya hua jo rewrite karna pada? real example dikha sakte hain?
> **purpose:** success-criteria disciplines practice concrete उदाहरण।
> **duration:** ~2 min

Success criteria ke तीन उदाहरण, aur har ek kya sikhata hai.

**Example 1: criterion jise completion measured kiya.** Delivery team acceptance criterion likha: "Report successfully generates hai." Ye observable hai (koi look kar sakta hai), lekin ye thresholded nahi hai (number nahi hai, comparison nahi hai) aur dated nahi hai (window nahi hai)। Ye criterion hai jise delivery team fail nahi kar sakta — harek reasonable implementation pass karega। Customer baad me bola, "report generates hai, lekin main still two days expenses two exports match karta hai." Criterion measured kiya completion, value nahi। Rewrite tha: "Month-end reconciliation two person-days se less than half a day falls, measured hai dusre working days ke last two dono months ke liye eight consecutive weeks tak, reconciliation log ke exception count se." Ab ye observable hai, attributed hai (log), thresholded hai (half a day), aur dated hai (eight weeks)। Aur delivery team fail kar sakta hai। Lesson: criterion jise fail nahi kar sakta woh criterion nahi hai.

**Example 2: deferral jise dependency ban gaya.** Team ne "bulk onboarding" defer kiya trigger "than fifty learners" ke saath। Pilot ten learners ke saath run hua। Lekin delta — jo changes kiye ja rahe the — enrolment interface touch kiya, jise deferred bulk onboarding bhi use karna padega। Deferral actually deferred nahi tha; ye hidden prerequisite tha deferral clothes pehne hua। Team ne ye jab pilot operator workflow slow hone laga, aur deferred item in-zone me escalate karna pada। Lesson: har deferral risk ban sakta hai, risk ke roop me stated। Agar delta kisi cheez pe touch karta hai jo deferral cover karta hai, deferral dependency hai aur escalate karna chahiye।

**Example 3: outcome criterion jise counterfactual chahiye tha.** Team outcome criterion likha: "Reconciliation time two days se one falls." Six months baad, customer bola, "it anyway improve hota — humne temp hire kiya aur usne speed kiya।" Team ke paas counterfactual nahi tha — trend recorded nahi tha, comparable team nahi tha। Improvement real tha, lekin attributed nahi ho sakta tha। Lesson: har outcome ko baseline aur counterfactual chahiye, warna "it anyway improve hota" se survive nahi kar sakta। Jahaan dono nahi hain, honest move hai limitation stated, advance recorded kiya hua।

teeno mein pattern: pilot fail nahi hua jise measure kiya Woh fail hua jise kisi ne measure nahi kiya — aur aisa catch karta instrument criterion tha build se pehle likha hua, baseline ke saath, counterfactual ke saath, aur threshold ke saath jo delivery team actually fail kar sakta tha।

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script mein sthan | Alternative |
|---|---|---|---|
| 1 | "acceptance aur success mein anter kya hai? Ek jaise lagte hain." | Opening ke baad — "three kinds of criteria, aur only one success" se pehle | Alt 1: Analogy |
| 2 | "criterion weak write kiya hua jise rewrite karna pada? real example dikha sakte hain?" | "criterion usable banane ke liye kya karta hai" ke baad — "har outcome ko do comparisons chahiye" se pehle | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
