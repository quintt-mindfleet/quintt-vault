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
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.1.3_Success-Criteria-and-Scope.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# टीचर स्क्रिप्ट — F D E-F5.1.3: success criteria and scope

> **यह स्क्रिप्ट क्या करता है:** Voice tutor teaching F D E Strand F5, Unit 10, Lesson 3 — success criteria and scope सिखाता है। बातचीत के one-on-one teaching style। explanation, connection, code से material real लगने लगता है।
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

दूसरा tier है jo सबसे ज़्यादा entirely omitted किया जाता है, और यह diagnostic है: एक system jise acceptance pass होता है और adoption fail होता है उसमें problem है jo acceptance tests कभी देख नहीं सकते — एक workflow jise fit नहीं करता, training gap, permission jo edge case block करता है jo matter करता है।

### criterion usable बनाने के लिए क्या करता है

चार properties, और criterion missing कभी भी close पर argue किया जाएगा:

| Property | Test | Failing उदाहरण |
|---|---|---|
| **Observable** | कोई look कर सकता है और decide कर सकता है | "Process efficient है" |
| **Attributed** | Data source नामित है | "Users happier हैं" |
| **Thresholded** | एक number और comparison | "Reconciliation improves" |
| **Dated** | Window jisme measure किया जाता है | "Eventually, reconciliation faster है" |

Right column में weak forms एक feature share करते हैं: वे सभी statements हैं jo कोई dispute नहीं कर सकता और कोई verify नहीं कर सकता। यह combination phraseing का accident नहीं है; यह भाषा क्या करती है जब speaker sure नहीं है कि commitment achievable है। **Criterion write करना jise आप fail कर सकते हैं courage act है, और यह whole job है।**

### outcome ke लिए हर outcome को दो comparisons चाहिए

Baseline tanpa outcome criterion unmeasurable है, और counterfactual tanpa यह uninterpretable है:

| Element | Why | Cheap version |
|---|---|---|
| **Baseline** | number sebelum | Change से दो सप्ताह measure करें, roughly |
| **Counterfactual** | what anyway happen होगा | trend, comparable site, या process other team में |

Counterfactual है jo delivery protect करता है close पर सबसे common challenge से: "it anyway improve होगा"। यदि process worsening trend था, एक improvement jo merely flatten करता है genuine result है — और यह visible है केवल यदि trend recorded था। यदि other team same process unchanged run किया, that team comparison है।

jahaan दोनों exist नहीं करते, honest statement claim पर limitation है, और advance limitation write करना cost nothing करता है और credibility बाद में preserved करता है।

### done ka definition, customer language में

Engagement के start पर एक useful discipline है customer से finished state describe करने के लिए own words में, और फिर एक paragraph में numbers के साथ write back करने के लिए।

| Vague | Rewritten |
|---|---|
| "Working system jo staff use कर सकता है" | "किसी भी working day पर, field staff member phone से visit record कर सकता है, manager hour के अंदर count देख सकता है, और month-end reconciliation manual matching need नहीं करता, एक territory के लिए, eight weeks के लिए" |
| "Pilot-ready" | "Sponsor को demonstrate करने योग्य, real team own data के साथ onboard करने योग्य, operators ordinary day unassisted run करने योग्य, hosted deployment पर" |

Right-hand column में left lacks एक property है: यह check कर सकता है jis meeting में नहीं था। "done" का मतलब what hoना चाहिए यदि यह survive करना है customer own staff contact में, jo exactly yahi hold करेंगे jo उसमें likha है।

### Scope as Three Zones

Scope usually included what के list के रूप में written किया जाता है, जो document का आधा हिस्सा है। और halva boundary है, और boundary तीन zones है:

| Zone | Meaning | Artefact |
|---|---|---|
| **In** | Is engagement के लिए committed | Acceptance criteria के साथ delta table |
| **Deferred** | Necessary agreed, abhi नहीं, revisiting trigger के साथ | Deferral register |
| **Dropped** | करना हैं नहीं, और why | One line प्रत्येक, same document में |

Middle zone है jo scope negotiable बनाता है adversarial होने बिना, और यह doing है refusal को sequence में convert करना। "We are not doing that" competence ya commitment के बारे में argument invite करता है। "That is deferredल reconciliation stable है, और यह trigger है" trigger के बारे में argument invite करता है, jo बहुत better argument है।

तीसरा zone harder है और matter करता है look से । A dropped item, reason recorded, conversation recurring rokता है month two में। An item dropped और forgot omission बन जाता है, jo neglect से indistinguishable है और worst possible time पर discovered होगा।

### deferral register

Register four columns वाला table है, और था जो use honest रखता है:

| Item | Why नहीं abhi | Revisit trigger | What true होना चाहिए start से trc |
|---|---|---|---|
| Governance depth,e.g. fine-grained audit views | Day run करने के लिए need नहीं; need evidence exist नहीं करता अभी | First sponsor per-learner activity evidence के लिए पूछता है | Sponsor request, और defined audit question |
| Bulk onboarding and exports | Pilot size require नहीं करता; operator single enrolments कर सकता है | Than fifty learners, ya second cohort | Operator workflow में measured capacity constraint |
| Erasure and consent-withdrawal paths | Pilot evidence के critical path में नहीं | Real learner data accept करने से पहले | Retention schedule and data map |

Do properties professional instrument बनाते हैं parking lot के बजाय। **Har deferral owner-facing reason है**, work terms में phrased, effort ya budget terms में नहीं। "Not needed to run a day" constraint के बारे में professional statement है। "We ran out of time" past के बारे में statement है jise customer wonder करता है कि और क्या cut किया गया।

**Har deferral risk बन सकता है, risk के रूप में stated।** Deferred item jise pilot depend nonetheless करता है deferred नहीं है; यह hidden prerequisite है deferral clothes पहनe हुआ। Test F5.1.2 reversibility column है: यदि delta something touch करता है jise deferral cover करता है, deferral dependency है और escalate करना चाहिए in-zone ya delta change करना चाहिए।

> **Deferred trigger के साथ decision है। Forgotten victim के साथ decision है।**

### pilot ke लिए "ready" ka matlab

Pilot scope distinctive job है: यह **evidence produce करने के लिए sufficient** है, business run करने के लिए sufficient नहीं। यह ready के workable definition देता है, four capabilities के रूप में expressed feature list के बजाय:

| Capability | Test |
|---|---|
| **Demonstrable** | core loop dikha जा सकता है दस मिनट में, own data के साथ |
| **Onboardable** | Real team sign up ho सकता है, real data के साथ, delivery team presence बिना |
| **Operable** | Work करने वाले log ordinary day complete कर सकते हैं unassisted, एक exception सहित |
| **Hosted** | Wo somewhere durable run करता है, rollback and backup के साथ, laptop पर नहीं |

तीसरा capability है jo skip किया जाता है, और omission evidence के लिए fatal है: एक pilot jisme operators call करना padta है jab कुछ wrong होता है vo delivery team measure करता है, product नहीं।

### Scope creep usually scope ambiguity costume पहनe hua

Last structural point। Most scope disputes caused नहीं होते customer mind change करने से; ve caused होते हैं original scope being written language में jise later request admit किया।

| Ambiguous | Why creep invite करता है | Likha गया है |
|---|---|---|
| "Reporting" | ranges view से analytics suite तक | "Two named views, listed, fields specified के साथ" |
| "Integration accounting system के साथ" | Export ya bidirectional sync हो सकता है | "One-way export 06:00 daily, is schema में" |
| "Pilot team के लिए Support" | Availability undefined | "Named channel, one working day के अंदर answer, pilot duration के लिए" |

Remedy detail own sake नहीं है — यह **customer expectation and yours differently ho सकता है items list, explicit named।** Ambiguity drafting failure नहीं है jise everywhere eliminate किया जाए; यह risk है locate and price करने के लिए।

### The one that matters

> **Write jo success evidence का कम करेंगे result के पहले jise be fond of ho**

Hook का pilot fail नहीं हुआ jise measure किया, jo wrong things measure करेंगे definition है। Har criterion specification से derived था, specification features से, और chain में कहीं sentence "reconciliation takes two days today" नहीं था।

Yah sentence whole apparatus है। उसके साथ, criteria checkable बन जाते हैं, deferrals sequenced, और sign-off customer world के about claim बन जाता है delivery team compliance के बजाय। उसके बिना, harek downstream well-formed है, verifiable है, और किसी cheez aimed है।

### Closing — Unit U10 ka end

तीन प्रश्न:

1. Acceptance success नहीं है। Criteria तीन tiers exist हैं, outcome tier customer participation require करता है why?
2. Criterion usable बनाने के लिए चार properties हैं, criterion jise fail करना हैं why not criterion है?
3. Scope three zones है। कौन sa zone scope negotiable banata है adversarial होने बिना, कैसे?

**Unit U10 end।** Interview, map, commit — evidence, cost और promise। **Next: F5.2.1 — Audience-Specific Communication,** jisme same commitment explain करना है sponsor, operator और engineer को bilkul बताया जा sake वाला कुछ bithana है dusre को।

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "acceptance और success में अंतर क्या है? एक जैसे लगते हैं।"
> **Purpose:** car-purchase analogy उपयोग acceptance vs success explain करता है।
> **duration:** ~2 min

इसे इस तरह सोचें। You car buy करते हैं। Do different questions हैं।

**Acceptance** पूछता है: car work करता है? Drive कर सकते हैं? Brakes wheels rokte हैं, engine start करता है, lights आते हैं? Ye acceptance tests हैं — verifiable, checkable, और delivery team confirm कर सकता है har एक। "Brakes wheels rokte हैं" — कोई car तक जा सकता है और pedal daba सकता है। Ye acceptance criterion है।

**Success** पूछता है: car life change करता है? Commute कम हुआ? Bus leni band हुई? Time पर आए? Ye outcome criteria हैं — और measurement के लिए *apki* participation require करते हैं। Factory floor से check नहीं कर सकते हैं। You को puchna padega।

अब pilot dikhayein jisme har acceptance test pass होता है — car drive करता है, brakes work करते हैं, lights आते हैं — और customer sign-off करता है, और six months बाद कोई use नहीं करता है। Why? किसी ne outcome criterion नहीं likha: "commute time 90 minutes से 30 falls." Acceptance tests specification से derived the — "car four wheels और engine के साथ" — और specification features से derived थी। और chain में कहीं sentence "commute takes 90 minutes today" नहीं था

Teeen tiers हैं: acceptance (work करता है), adoption (log intended way में use कर रहे हैं — car sach me drive कर रहे हैं, garage me नहीं chhod रहे हैं), और outcome (commute time हुआ है ya नहीं). Doosra tier है jo सबसे jaada entirely omitted किया jata है, और ye diagnostic है: car jise acceptance pass होता है लेकिन garage me baith jata है उसमें problem है jo acceptance tests kabhi नहीं dekh सकते — seat comfortable नहीं है ho सकता, parking impossible ho सकता है, license नहीं mil सकता। Ye acceptance failures नहीं हैं। Ye adoption failures हैं।

और criterion usable बनाने के properties — observable, attributed, thresholded, dated — difference है "process efficient है" (कोई dispute नहीं कर सकता, कोई verify नहीं कर सकता, कोई hold नहीं कर सकता) और "reconciliation two person-days से less than half a day falls" (sab number dekh सकते हैं, source पर agree कर सकते हैं, threshold set कर सकते हैं, window date कर सकते हैं) के बीच।

Criterion write करना jise fail कर सकते हैं courage act है। और ye whole job है।

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "criterion weak write किया हुआ jo rewrite करना pada? real example dikha सकते हैं?
> **purpose:** success-criteria disciplines practice concrete उदाहरण।
> **duration:** ~2 min

Success criteria के तीन उदाहरण, और har एक क्या sikhata है।

**Example 1: criterion jise completion measured किया.** Delivery team acceptance criterion likha: "Report successfully generates है." Ye observable है (कोई look कर सकता है), लेकिन ye thresholded नहीं है (number नहीं है, comparison नहीं है) और dated नहीं है (window नहीं है)। Ye criterion है jise delivery team fail नहीं कर सकता — harek reasonable implementation pass karega। Customer बाद me bola, "report generates है, लेकिन main still two days expenses two exports match करता है." Criterion measured किया completion, value नहीं। Rewrite था: "Month-end reconciliation two person-days से less than half a day falls, measured है dusre working days के last two दोनों months के लिए eight consecutive weeks तक, reconciliation log के exception count से." अब ye observable है, attributed है (log), thresholded है (half a day), और dated है (eight weeks)। और delivery team fail कर सकता है। Lesson: criterion jise fail नहीं कर सकता वह criterion नहीं है।

**Example 2: deferral jise dependency ban गया.** Team ne "bulk onboarding" defer किया trigger "than fifty learners" के साथ। Pilot ten learners के साथ run हुआ। लेकिन delta — jo changes किए जा रहे the — enrolment interface touch किया, jise deferred bulk onboarding भी use करना padega। Deferral actually deferred नहीं था; ye hidden prerequisite था deferral clothes pehne हुआ। Team ne ye jab pilot operator workflow slow होने लगा, और deferred item in-zone me escalate करना pada। Lesson: har deferral risk ban सकता है, risk के roop me stated। अगर delta किसी cheez पर touch करता है jo deferral cover करता है, deferral dependency है और escalate करना चाहिए।

**Example 3: outcome criterion jise counterfactual चाहिए था.** Team outcome criterion likha: "Reconciliation time two days से one falls." Six months बाद, customer bola, "it anyway improve होता — humne temp hire किया और usne speed किया।" Team के पास counterfactual नहीं था — trend recorded नहीं था, comparable team नहीं था। Improvement real था, लेकिन attributed नहीं ho सकता था। Lesson: har outcome को baseline और counterfactual चाहिए, warna "it anyway improve होता" से survive नहीं कर सकता। Jahaan दोनों नहीं हैं, honest move है limitation stated, advance recorded किया हुआ।

तीनों में pattern: pilot fail नहीं हुआ jise measure किया वह fail हुआ jise किसी ne measure नहीं किया — और aisa catch करता instrument criterion था build से पहले likha हुआ, baseline के साथ, counterfactual के साथ, और threshold के साथ jo delivery team actually fail कर सकता था।

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script में sthan | Alternative |
|---|---|---|---|
| 1 | "acceptance और success में anter क्या है? एक जैसे लगते हैं." | Opening के बाद — "three kinds of criteria, और only one success" से पहले | Alt 1: Analogy |
| 2 | "criterion weak write किया हुआ jise rewrite करना pada? real example dikha सकते हैं?" | "criterion usable बनाने के लिए क्या करता है" के बाद — "har outcome को do comparisons चाहिए" से पहले | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
