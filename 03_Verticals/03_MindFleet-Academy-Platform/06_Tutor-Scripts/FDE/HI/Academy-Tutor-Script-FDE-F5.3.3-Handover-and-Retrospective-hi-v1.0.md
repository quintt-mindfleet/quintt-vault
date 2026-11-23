---
title: FDE-F5.3.3 — Handover and Retrospective — टीचर स्क्रिप्ट (हिंदी)
lesson_id: FDE-F5.3.3
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 3
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 12, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.3.3_Handover-and-Retrospective.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# टीचर स्क्रिप्ट — F D E-F5.3.3: handover and retrospective

> **यह स्क्रिप्ट क्या करता है:** Voice tutor teaching F D E Strand F5, Unit 12, Lesson 3 — handover और retrospective सिखाता है। बातचीत के one-on-one teaching style। explanation, connection, code से material real lagne लगता है।
>
> **कैसे उपयोग:** Main script पहले teaching है। Alternatives branching points पर trigger होते हैं, jab student को alag angle चाहिए। Code examples sabhi bhasha versions में angrezi में हैं।

---

## MAIN SCRIPT

### शुरुआत — woh configuration jise explain karna kisi ke paas nahi tha

एक safal handover के chahe mahine बाद, एक engineer configuration file dhool कर एक aise setting dhundti है jo गलत लगती है। एक retry limit एक particular path पर set है एक, जहाँ baki sabhi पाँच allow करते हैं। यह inconsistency है, यह undocumented है, और यह एक workflow को slow कर रही है jispe sabhi complaint करते हैं। वह use thik करती है, samajhdari से, और change weekly release के साथ baher jata है।

वह path एक operation do baar handle करता है, और यह idempotent नहीं है। पाँच retry limit के साथ, timeout case अब duplicate record produce करता है lagbhag चार sau attempts में से एक में। किसी ne notice नहीं किया chahe mahine तक, jab तक reconciliation transactions से ज़्यादा entries dikhana shuru नहीं करती।

Setting correct था। यह correct था क्योंकि, pilot के during, किसी ne देखा था की वह exact path duplicate record produce करता है और retries bound की थी ussese roke के लिए — और fix likhi थी commit message में, एक sentence में jo change बताती थी की वह क्या किया और नहीं की क्यों constraint exist करता था। Engineer jise remove किया उसके पास jaanne के लिए कोई tareeka नहीं था। वह careless नहीं थी; वह **aise handover से uninformed थी jise access transfer किया गया था और reasoning नहीं.**

Is failure के teenon facts एक साथ rakhne चाहिए। **Handover अपने criteria के by own complete था.** Access granted था, runbook delivered था, repository transferred था, team do din trained थी। Har checklist item ticked था। **वह information jo matter करती थी वह kabhi document में नहीं थी.** वह exist करती थी incident, constraint, और ek-line commit के roop में। तीनों में से do vanish ho gai थी। **Failure में कोई villain नहीं है.** Engineer correctly act करती थी available information पर। Gap structural है — और यह chapter का subject है।

> **Jo भी cheez decide किया गया reason के लिए jo likhi नहीं गई वह akele undone कर दिया jayega, किसी competency वाले vyakti से, achhe iraade से.**

[BRANCH: "handover aur transfer mein difference kya hai? Ek jaise lagte hain."]
→ Alternative 1: Analogy

### teenon cheez transfer hoti hain, aur ek usually nahi

एक handover jo receiving team को genuinely operate कर sakne में madad करता है वह chhor components है, और उनकी transfer difficulty steeply ascend करती है:

| Component | यह क्या है | Difficulty |
|---|---|---|
| **Access** | Credentials, repositories, environments, permissions | Mechanical, verifiable |
| **Procedure** | Runbook: क्या करना है, कैसे check करना है, कैसे restore करना है | Moderate; rehearsal से checkable |
| **Evidence** | क्या validate किया गया, kis build पर, और क्या bacha है unverified | Moderate; exist करता है अगर F5.3.1 किया था |
| **Reasoning** | क्या क्यों system is shape में है, और क्या reject किया गया था | Hard; almost kabhi transfer नहीं होता |

पहले teenon artefacts हैं। Chauta एक **decisions का body है उनके reasons के साथ,** और यह wahi है jo disappear ho jata है, क्योंकि यह logon के heads में rehta है jo jaane वाला है और conversations में jo use produce किया था।

### why register

Chauta component का instrument एक aise document है jo runbook नहीं है। Use why register keh lo: future engineer jise reasonably reverse कर सकता है उसके लिए har decision एक row.

| Column | Content | Example |
|---|---|---|
| **Decision** | अब क्या case है | "Grant path पर retries limited है एक तक" |
| **Reason** | Warna क्या होता है, specifically | "Operation idempotent नहीं है; retries duplicate grants produce करते हैं" |
| **Evidence** | यह establish कैसे हुआ | "Pilot के during observe किया; recovery run में duplicate records" |
| **वह क्या badalega** | वह condition jise revisit करना होगा | "Operation idempotent bana के, उसके साथ test jo do baar perform करता है" |
| **क्या उसका cost है** | Use rakhne के लिए keemat | "Genuine timeouts पर recovery slow; सिर्फ़ एक retry" |

Chauta column यह है jo use professional instrument banata है annotations के set से। एक decision jise record किया "revisit नहीं करेंगे" के roop में folklore है और aise treat किया jayega. एक decision jise **record किया वह क्या badalega** future engineer को legitimate way dekta है change kare के — और, importantly, use बताता है की पहले क्या करना है।

Paanchwa column exist करता है क्योंकि reverse failure भी same तरह common है: एक constraint preserved किया jata है aadha aaise waqt तक jise उसका cost worth नहीं रहा, क्योंकि किसी को नहीं pata था की यह एक trade था। **Cost record करना ही future engineer को allow करता है की trade अब worth नहीं है decide kare, सिर्फ़ jaanne के लिए नहीं की यह एक trade था.**

### owner test

Handover actual में landing हुआ है ya नहीं उसका blunt instrument एक question है har component के लिए:

> **अगर यह break ho jaye to tihaare को tees baje raat में uthaya jayega?**

अगर answer delivery team में कोई vyakti है, ya shared inbox है, ya "vendor" है, to component handover नहीं हुआ है — यह loan किया गया है। यह uncomfortable है और यह correct standard है, क्योंकि handover का पूरा purpose यह है की delivery team removable ho.

Do refinements worth है, क्योंकि दोनों frequently assume किया jata है और दोनों frequently false हैं: "Receiving team hame escalate करना जानती है" — escalation likhi है, trigger condition और response time के साथ? और "उनके पास access है jo उन्हें चाहिए" — receiving team पर एक vyakti ne har operation perform किया है, बिना madad, एक baar? Doosra rehearsal है, checklist नहीं है। Access granted हुआ और access exercised हुआ alag cheez है, और doosra wahi है jo runbook के लिए था।

### unverified list pehle travel karta hai

Boundary पर jo कुछ cross करता है उससे सबसे valuable item F5.3.1 का unverified list है। यह wahi है jo most likely drop किया jayega, क्योंकि यह closure के moment पर admission की तरह read होता है।

Professional handling यह है की यह handover का pehla section बनाया jaye, और use wahi roop में frame किया jaye jo है: **receiving team jo chiz karni चाहिए उनके लिए list jab तक वह system पर trust नहीं करते quiet afternoon पर.**

| Unverified list पर है | Receiver क्यों need करता है |
|---|---|
| एक path work करता है लेकिन उसके edges exercise नहीं हुए | वह edges पर pahle pahunchenge, कोई supervision नहीं |
| एक property reasoning पर believe किया गया है | वह reasoning गलत था shayad बाद में worst time पर discover करेंगे |
| एक check environment में run नहीं ho saka | वह run कर सकते हैं, और करना चाहिए, scaling से पहले |

Writing में transferred unverified list receiver के लिए एक gift है। वह same list बाद में discover हुआ — incident से, tees baje raat में — एक grievance है।

> **Jo जानते ho वह hand over करें, और jo नहीं जानते ho. Doosra list ज़्यादा worth है, क्योंकि pehla एक कोई भी code padhne वाला reconstruct कर सकता है.**

### retrospective jo kuch badalta hai

Most retrospectives एक aise list produce करते है jo engagement shuru होने से पहले likha जा सकता था: communication better ho सकता था, estimates optimistic the, requirements change हुए, पहले testing ज़्यादा। यह true है, इसलिए यह survive करते हैं, और useless है, इसलिए next engagement phir यह produce करता है।

Instrument lambi list नहीं है। यह है **एक छोटी list teeth के साथ,** और teenon questions use produce करते हैं:

| वह prompt | वह क्या देता है |
|---|---|
| **वह hum phir से क्या karege, identically?** | वह practices jise value produce किया, specifically name किया गए repeat करने के लिए |
| **वह hum phir से क्या करना mana karege?** | वह decisions jo necessary lage और गलत the, alternative identified |
| **वह hum क्या decide किया बिना notice लिया की decision le रहे हैं?** | वह default choices jise outcome shape किया और kabhi deliberate नहीं किया |

Teesra वह है jo new information produce करता है। Engagement outcome को determine kare वाली most cheez kabhi explicitly choose नहीं की गई: kaam का order, एक document likhne वाले audience, किसी cheez specify kare वाली detail का level, वह vyakti jise question पहले answer mili. यह defaults से decisions हैं, और defaults invisible rehte हैं jab तक किसी ne नहीं पूछा की यह क्या the.

### blameless, aur still toothless — avoid karne wala trade-off

"Blameless" एक real और necessary discipline है: jo retrospective fault assign करता है वह concealment produce करता है, और concealment defect से worse है। लेकिन blameless frequently कुछ नहीं kehne की licence के roop में use किया jata है:

| Blameless और useful | Blameless और useless |
|---|---|
| "Release integration pass के बिना गया। Humke पास एक नहीं था, और hum use run नहीं करेंगे." | "Release process में कुछ challenges the." |
| "Pilot के date pane के लिए humne छोटा scope choose किया। यह सही था, और humne keh के नहीं bola." | "Communication better ho सकता था." |
| "Customer ne mind change किया teenon baar. Humke पास पहले change से ही change record होना चाहिए था." | "Requirements expected तरह evolve हुए." |

Difference blame नहीं है; यह है **specificity.** एक blameless retrospective decision name करता है, waqt का reasoning, और वह better version क्या ho सकता था — किसी vyakti को उसका cause के roop में name नहीं करता।

### do outputs, dono likhein

Retrospective के do outputs है और सिर्फ़ conversation ban के rehta है jab तक दोनों exist नहीं करते:

| Output | Content | Audience |
|---|---|---|
| **Practice record** | तीन से पाँच items, har एक practice के साथ, वह क्या roka ya produce किया, और वह कैसे recognise होगा next time | Delivery team future engagements |
| **Residue list** | Har chiz undone chhor दिया गया, owner और trigger के साथ — F5.1.3 deferral register और F5.3.1 unverified list carry forward | Receiving team और customer |

Doosra frequently bhula jata है, और उसकी absence closure document एक aise claim में badal jati है की कुछ bacha नहीं है। **Residue के बिना closure ya to एक बहुत छोटा engagement है ya एक aise document है jo reality describe करना band कर दिया है.**

### woh ek sawaal jo retrospective hamesha puchna chahiye

अगर सिर्फ़ एक sawaal पूछा जा सकता है, to यह होना चाहिए:

> **अगर hum यह engagement same log और same constraints के साथ phir से run kare, वह एक chiz jo hum पहले badalege वह क्या है?**

Singular एक ranking force करता है, और ranking वह finding है। एक retrospective jisme सात equal weighted improvements produce किए है वह एक भी produce नहीं करता, क्योंकि किसी को नहीं pata Monday को क्या करना है।

### engagement band karna door band nahi karke

Engagement close होता है jab एक aise document है jo किसी anjaan vyakti को saal बाद samajhne de sake की क्या promise किया गया, क्या delivered किया गया, क्या नहीं किया गया, और क्यों। Niche dee गए आठ criteria वह same structure है F4.2.3 jise incident पर apply किया गया था, deliberately: **closure एक claim है, और claim को अपने evidence और exceptions same जगह में चाहिए.**

| # | Criterion | यह क्या rokta है |
|---|---|---|
| 1 | Agreed criteria, F5.1.3 से verbatim restated | After-fact likhe हुए criteria के against closure |
| 2 | Har एक का evidence, version और date से bound | Record के लिए "verified था" substitute |
| 3 | Har deviation, और क्यों | वह silent substitution jise customer बाद में discover करता है |
| 4 | Benefits realized, उनके bounds और attribution के साथ | वह unbounded claim jo finance review में challenge होगा |
| 5 | Cost | Utpann करने के लिए achieve किया हुआ benefit report किया गया |
| 6 | **वह residual risk, named** | यह impression की कुछ bacha नहीं है |
| 7 | Accountable owner, handover date के बाद | वह system jo किसी के पास belong नहीं करता |
| 8 | Date, और कौन sign कर रहा है | वह signed नहीं document jo do organisations differently yaad करते हैं |

Teesra वह है jo most closure documents avoid करते हैं, और यह wahi है jo determine करता है की closure believe किया jayega ya नहीं। **वह closure jo एक residual risk name करता है, owner और consequence के साथ, वह none name करने वाला closure से ज़्यादा credible है** — क्योंकि reader ne iss business में kaam किया है और janta है की कुछ भी cleanly नहीं close होता।

### relationship asset hai

Next engagement का strongest predictor satisfaction नहीं है। यह है की sponsor **वह decision defend कर सकता है jo उन्हें लिया था** — jo F5.2.3 का reframing है, aakhir में phir aa रहा है। एक sponsor jo अपने board को dikha सकता है की decision measured result produce किया वह एक और decision लेगा। एक sponsor jo नहीं dikha सकता वह subject से bachega, और avoidance dissatisfaction से indistinguishable है।

Teesra practice वह है jo quietly decisive है। एक delivery team जिसका system उनके jaane के बाद भी work करता है वह एक aise team है जिसका kaam safely repeat ho सकता है। एक team जिसका system उनके बिना degrade करता है वह अपने aap एक aise cheez prove करता है jo कोई case study record नहीं karega और har future customer sunega.

### is programme ke baare mein akhri baat worth kehna

Tum is programme से agent को अपने reasoning के लिए puchna sikhne के लिए shuru किया था। पाँच strands बाद, discipline change नहीं हुआ है; सिर्फ़ subject है। F1 पूछा की क्या likhe जाना चाहिए jab तक कोई model किसी cheez को touch नहीं करता। F2 पूछा की system क्या बनाया जाना चाहिए। F3 पूछा की यह कहाँ run करता है। F4 पूछा की aap कैसे jaan सकते हैं की यह work किया। F5 पूछता है **की kaam actual में क्या है कैसे dhundte ho, और क्या chhorte ho वह cheez jise किसी anjaan vyakti operate कर sake.**

Through-line एक rule रहा है, और यह har strand में alag costume में appear किया है: **number argument के जगह rakho, और argument change होने do.** एक evaluation percentile ban jata है mean के bajaye. एक process arrow पर duration ban jata है box के bajaye. एक scope dated promise ban jata है feature list के bajaye. एक benefit bounded claim ban jata है projected saving के bajaye. एक handover reasons का register ban jata है access transfer के bajaye.

यह wahi है jo यह work engineering banata है advocacy के bajaye, और यह wahi है jo customer actual में purchase करता है।

> **Tum एक system chhorte नहीं ho. Tum एक aise system chhorte ho jo कोई doosra vyakti samajh sake, operate कर sake, और safely change कर sake — और understanding wahi hissa है jise hand over करना hard है.**

### The one that matters

> **Jo भी cheez किसी reason के लिए decide किया गया और वह reason likhi नहीं गई, वह akele undone कर दिया jayega — किसी competency वाले vyakti से, achhe iraade से.**

Hook का retry limit correct था, और यह एक engineer ne remove किया jo information use thik तरह से act कर रही थी। Us story में कोई culprit नहीं है, jo exactly यह है क्यों failure study करना worth है: यह care से नहीं roki जा सकती, सिर्फ़ एक aise document से jo exist नहीं करता था।

यह wahi lesson है jo programme पाँच registers में repeat किया है — build से पहले एक specification, seam पर एक contract, digest से bound एक artefact, एक bounded claim, reasons का register. **Jo cheez सिर्फ़ tum जानते ho वह likh do, किसी aise roop में jise doosra vyakti act कर sake.** Har strand is sentence का एक version रहा है।

### Closing — Strand F5 ka end, programme canon ka end

तीन questions:

1. Handover में चार cheez transfer होती हैं। वह एक jo usually नहीं होती है वह क्या है, और वह vanish क्यों होती है?
2. Why register में पाँच columns हैं। Chauta column क्या है, और वह future engineer को legitimate route क्यों देता है?
3. वह एक sawaal jo retrospective hamesha puchna चाहिए वह क्या है, और singular ranking force करता है क्यों?

**Strand F5 end. Programme canon end.** चार strands आठ chapters paper पर, Blueprint में tees trisht; अब kaam mastery bank है, strand register, और Capstone — जहाँ tum एक real system से unfinished problem से handover तक le jate ho, और artefacts पर assess किए jate ho recalllation के bajaye.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "handover और transfer में difference क्या है? एक जैसे लगते हैं.**"
> **Purpose:** house-keys analogy उपयोग handover vs transfer explain करता है।
> **duration:** ~2 min

एक ghar की तरह socho. Tum do hafta के लिए ghar chhorte ho और use someone के पास chhorte ho jo वहाँ rehega.

**Access का transfer** keys देना है। Key work करता है, darwaza khul jata है, vyakti अंदर aa jata है। यह access है — mechanical, verifiable. Tumne use अंदर jaane के लिए jo चाहिए वह de दिया है।

**Understanding का handover** यह बताना है: "pehla darwaza humidity में stuck ho jata है, bas handle uthao; thermostat raat में 22 set करना है, क्योंकि pipes 18 से कम होने पर freeze जाते हैं; old toilet flush नहीं करें, वह tees baar jam jata है; और smoke alarm toast pakaane पर gooff jata है — यह false alarm है, aag नहीं है." यह reasoning है। क्या क्यों system is shape में है, क्या try किया और reject किया गया था, और उनमें से कौन si properties load-bearing है।

अब वह vyakti imagine करें jise सिर्फ़ keys mili. Chahe mahine बाद, वह dhool कर एक thermostat 18 पर set paya. "यह गलत lag रहा है," वह सोचता है। "Baaki sab 22 है." वह use 22 पर turn करती है — और pipes freeze जाती हैं, क्योंकि reasoning kabhi likhi नहीं गई थी: ghar renovation ho रहा था, heating contractor Tuesday aane वाला था, और 18 से कम pipes vulnerable the us window के during. Setting correct था। यह correct था क्योंकि, renovation के during, किसी ne pipes freeze देखा था और thermostat low set किया था — और change likhi थी sticky note पर, एक sentence में jo बताती थी की क्या किया गया और नहीं की क्यों constraint exist करता था। जिसने use badla उसके पास jaanne के लिए कोई tareeka नहीं था। वह careless नहीं थी; वह **aise handover से uninformed थी jise access transfer किया गया था और reasoning नहीं.**

To: access का transfer keys देना है। Understanding का handover यह बताना है की ghar क्यों is shape में है। और चार cheez jo transfer होती हैं वह हैं: access (keys), procedure (runbook — क्या करना है, कैसे check करना है, कैसे restore करना है), evidence (क्या validate किया गया, kis build पर, क्या bacha है unverified), और reasoning (क्या क्यों system is shape में है). पहले teenon artefacts हैं। Chauta wahi है jo conversations में rehta है और logon के heads में jo jaane वाला है।

Handover actual में landing हुआ है ya नहीं उसका blunt instrument एक sawaal है: **अगर यह break ho jaye to tihaare को tees baje raat में uthaya jayega?** अगर answer delivery team में कोई vyakti है, ya shared inbox है, ya "vendor," to system loan किया गया था, handover नहीं। Handover का पूरा purpose यह है की delivery team removable ho.

और why register chauta component का instrument है: future engineer jise reasonably reverse कर सकता है उसके लिए har decision एक row — decision, reason, evidence, वह क्या badalega, और उसके rakhne का cost. Chauta column यह है jo use professional instrument banata है annotations के set से। एक decision jise record किया "revisit नहीं करेंगे" के roop में folklore है। एक decision jise record किया "वह क्या badalega" future engineer को legitimate way देता है change kare के।

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "reasoning transfer नहीं हुआ इसलिए handover fail हुआ वह real example dikha सकते हैं?
> **purpose:** handover disciplines practice में concrete examples.
> **duration:** ~2 min

Handover के teenon examples हैं, और har एक क्या sikhata है।

**Example 1: वह retry limit jo remove हुआ.** Chahe mahine बाद एक handover jisme har checklist item meet किया हुआ था — access granted, runbook delivered, repository transferred, team do din trained — एक engineer ne retry limit paya एक path पर set jisme baaki sab पाँच allow करते हैं। यह inconsistency और undocumented lag रहा था, to वह use पाँच पर set किया। Path idempotent नहीं था; पाँच retry limit के साथ, timeout case lagbhag चार sau attempts में से एक में duplicate record produce करता था। Chahe mahine बाद reconciliation transactions से ज़्यादा entries dikhana shuru हुई। Setting correct था — pilot के during, किसी ne देखा था की वह path duplicate record produce करता है और retries bound की थी — लेकिन reason kabhi likhi नहीं गई थी। Lesson: **jo भी cheez decide किया गया reason के लिए jo likhi नहीं गई वह akele undone कर दिया jayega, किसी competency वाले vyakti से, achhe iraade से.** कोई villain नहीं था। Engineer information पर thik तरह से act कर रही थी। यह सिर्फ़ एक aise document से roki जा सकती है jo exist नहीं करता था।

**Example 2: वह unverified list jo grievance ban गई.** एक team ne system एक unverified list के साथ transfer किया — एक path jo work करता था लेकिन उसके edges exercise नहीं हुए the, एक property reasoning पर believe किया गया, एक check jo environment में run नहीं ho saka. Receivers ne list एक lambe handover document के बीच dhundi, use admission के roop में padha, और alag कर दिया। Chahe mahine बाद, exercise नहीं हुआ edge एक incident ban गया tees baje raat में, और receivers ne list paya और bola, "humko यह open बताया गया था." Lesson: **writing में transferred unverified list receiver के लिए gift है; वह same list बाद में discover हुआ, incident से, वह grievance है.** Professional handling यह है की यह handover का pehla section बनाया jaye, use wahi roop में frame किया jaye jo है: receiving team jo chiz karni चाहिए उनके लिए list jab तक वह system पर trust नहीं करते quiet afternoon पर।

**Example 3: वह closure jisme named residual risk था.** एक team ne engagement close किया। Closure record ne criteria restated की, evidence versions से bound की, har deviation और reason lista दिया, benefits उनके bounds और attribution के साथ report किया, cost बताया, accountable owner nam किया, और sign-off dated किया। यह एक residual risk भी nam किया: grant path doosri invocation के लिए unverified reh गया, और owner receiving team का engineer था, consequence stated के साथ — "retry पर duplicate grant, reconciliation से discover हुआ." Reader बाद में bola, "यह pehla closure है jise maine believe किया." Lesson: **वह closure jo एक residual risk nam करता है, owner और consequence के साथ, वह none nam करने वाला closure से ज़्यादा credible है** — क्योंकि reader janta है की कुछ भी cleanly नहीं close होता। Residue के बिना closure ya to एक बहुत छोटा engagement है ya एक aise document है jo reality describe करना band कर दिया है।

Teenon में pattern: handover access transfer करता है। Jo inheriting team को jarurat है वह understanding है। और why register — future engineer jise reasonably reverse कर सकता है उसके लिए har decision एक row — reasoning का instrument है, क्योंकि reasoning wahi hissa है jise hand over करना hard है। **Jo cheez सिर्फ़ tum जानते ho वह likh do, किसी aise roop में jise doosra vyakti act कर sake.**

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script में sthan | Alternative |
|---|---|---|---|
| 1 | "handover और transfer में difference क्या है? एक जैसे लगते हैं.**" | Opening के बाद — "teeon cheez transfer होती हैं" से पहले | Alt 1: Analogy |
| 2 | "reasoning transfer नहीं हुआ इसलिए handover fail हुआ वह real example dikha सकते हैं?" | "वह एक sawaal jo retrospective hamesha puchna चाहिए" के बाद — "engagement band करना दूर band नहीं karke" से पहले | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
