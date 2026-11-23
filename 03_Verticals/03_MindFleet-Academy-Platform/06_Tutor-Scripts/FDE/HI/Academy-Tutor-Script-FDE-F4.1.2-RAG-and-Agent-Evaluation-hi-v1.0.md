---
title: FDE-F4.1.2 — RAG and Agent Evaluation — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F4.1.2
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 2
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 8, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.1.2_RAG-and-Agent-Evaluation.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F4.1.2: R A G और Agent Evaluation

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F4, Unit 8, Lesson 2 — R A G और Agent Evaluation सिखाती है। एक-एक विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है। 
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं। 
---

## मुख्य स्प्ट

### शुरुवात — pass  average

एक tutor एक build release करता है. quality gate faithf 0.92 threshold 0.90 के against, answer relevancy 0.88 0.85 के against report करता है, release jata है।

agli hafte एक support thread appear होता है। एक specific module में kaam करने वाला learners source से answer drift कर रहे हैं — कुछ dramatic नहीं, wrong facts नहीं, लेकिन wording module का अपना phrasing के बाद general explanation favour कर रही है, और citations weaker version claim को support करने वाले document को point कर रही हैं। module professional cohort का certification path है। product का वह segment, jisme plausible-but-not-authoritative answer एक real problem है।

gate honest था। whole set में 0.92 faithfulness sach था। इससे distribution chupaya था: पाँच style modes 0.94 और 0.96 के बीच the, और chhahta — वह module jise वह module use करता था — **0.84** पर था। average pass हुआ kyoki failing mode evaluation items का minority था।

fix threshold change ya model change नहीं था। वह *rule* का change था, और अब platform के gate में likha गया है:

> **Har style mode independently faithfulness threshold clear करना चाहिए। कोई aggregate floor का substitute नहीं कर सकता.**

वह sentence configuration का एक line है और quality gate और quality summary के बीच का farak है। do lessons इससे generalise होती हैं:

**Pehla: heterogeneous population को एक number में aggregate करना एक aisi decision है jisme majority minority के लिए vouch करता है.** ye acceptable है वह minority matter करता है is पर depend करता है — और minority aksar वह segment है jise सबसे ज़्यादा nuksaan होने वाला है।

**Doosra: gate और dashboard alag instruments हैं.** dashboard report करता है; gate refuse करता है। एक gate जिसकी rule dimensions के बीच compensation allow करती है वह एक alarm lagaya हुआ dashboard है।

[BRANCH: "chaar dimensions sahi mein kya hain? faithfulness, relevancy suna hai — baaki do kya hain?"]
→ वैकल्पिक 1: analogy

### Chaar Dimensions, Do Halves

Retrieval-augmented generation एक छोटा number failure modes रखता है, और चार metrics का cukup है उन्हें distinguish करने के लिए kyoki har एक एक alag failure से mukhclat करता है:

| Dimension | sawaal | ye detect करता है कौन सा failure |
|---|---|---|
| **Faithfulness** | answer में har claim retrieved context से support किया गया है? | Generation अपने sources से baahar jaane वाला, ya mukhclat वाला |
| **Answer relevancy** | answer actually पूछा गया sawaal को address करता है? | neighbouring sawaal का सही answer |
| **Context precision** | retrieved chunks में से kitne actual main required the? | Retrieval noise — irrelevant material के नीचे evidence buried |
| **Context recall** | required evidence में से kitna retrieve किया गया? | Missing evidence — answer generator के लिए kabhi available नहीं था |

चार do halves में split होते हैं, और split diagnostic value है:

| Half | Dimensions | defect कहाँ rehta है |
|---|---|---|
| **Answer side** | Faithfulness, relevancy | generator, prompt, context assembly |
| **Retrieval side** | Precision, recall | chunking, embedding, query, index |

faithful लेकिन irrelevant answer बताता है की model jo देखा उसका jawab दिया — to retrieval wrong material return किया और generator correctly behave किया। relevant लेकिन unfaithful answer बताता है की material सही था और generator embellished. **do failing dimensions defect को localise करती हैं; एक failing dimension कुछ भी narrow नहीं करती.**

> **A metric अपने cost का worth है उसकी failure agle क्या करना है ye badalti है tabhi. एक aisi dimension जिसका failure आपको guessing chhod देता है वह dashboard का garna है.**

### Ek number ki four-way diagnosis

platform की context precision **0.80 gate के against 0.656 पर** रही है। इससे face करने पर, चार alag explanations हैं और चार alag remedies, और number उन्हें distinguish नहीं कर सकता:

| Cause | ye कैसे dikhta है | Remedy |
|---|---|---|
| **Retrieval defect** | सही chunk rank 9 पर है, `top_k` से cut off | depth change करें, reranking add करें, chunking fix करें |
| **Calibration defect** | chunks सही हैं; metric का scorer human judgement से disagree करता है | measurement, system नहीं, recalibrate करें |
| **Coverage defect** | required chunk exist नहीं करता — corpus lack करता है ya बड़ा split करता है | ingestion fix करें ya source material add करें |
| **Definition defect** | metric aap jo चाहते हैं वह के आगे की कोई cheez measure करता है | metric change करें, और kyon ye record करें |

discipline **failing dimension को sampling से read करना है**, reasoning से नहीं: worst-scoring items से paanchnabeeh le lo, retrieved chunks kholo, और उन्हें us चार buckets में classify करें। ye exercise एक afternoon लेता है और एक hafte debate से jo sawaal settled नहीं ho सकता वह settle कर देता है, kyoki number चार stories के साथ compatible है और सिर्फ़ items नहीं।

> **Jo gate sab ne ignore करने के लिए agree किया है वह gate नहीं है; वह threshold attached एक shared assumption है.**

### Chaar mein se jo bhi measure nahi karta

paanchwa sawaal है, और कोई retrieval metric इससे jawab नहीं देता:

> **corpus question की ज़रूरत को contain करता है?**

context को support नहीं कर sakne वाला एक context पर Faithfulness perfect ho सकती है। answer absent वाले sawaal पर Relevancy perfect ho सकती है। Precision और recall retrieved material और reference answers के against compute किए जाते हैं, और chahe कोई भी aisa नहीं जानता की source system kabhi fact रखता था।

consequence systematic है: coverage gap वाला system well score करता है और poorly answer करता है, और ऊपर के har metric उसके साथ agree करता है, kyoki har एक system के दिया हुआ material की handling measure करता है। Source sufficiency corpus का audit है, pipeline का नहीं, और ise separately perform किया जाना चाहिए। ye retrieval evaluation का honest boundary भी है, और F4.1.1 का refusal stratum optional नहीं है kis vajah से: **coverage gap pakdne वाला एक aisa metric jo expected behaviour है "main अपने पास wahi dekhkar इससे jawab नहीं de सकता, और ye भी बताता है की क्या missing है".**

### thresholds policy hain, aur policy ka cost hai

threshold एक discovered fact नहीं है। वह trade पर position है, और trade का price है:

| Threshold | इसके badhane से, आपको मिलता है | इसके badhane से, aap pay करते हैं |
|---|---|---|
| Faithfulness 0.90 | learners तक jaane वाले कम unsupported claims | और abstentions, ya release से पहले और prompt का kaam |
| Relevancy 0.85 | कम near-miss answers | borderline sawaalon पर और refusals |
| Precision 0.80 | context में कम noise, saste calls | chunking और ranking पर gehra engineering |
| Recall 0.80 | evidence actually present | और बड़ा `top_k`, और tokens, और noise |

platform के numbers — faithfulness ≥ 0.90, relevancy ≥ 0.85, precision ≥ 0.80, recall ≥ 0.80 — curriculum tutor के लिए **starting positions** के roop में defensible हैं, जहाँ एक unsupported claim सबसे damaging output है और थोड़ा noisy context सिर्फ़ expensive है। ye universal नहीं हैं। "main नहीं जानता" kabhi नहीं bolne वाला support assistant उन्हें alag तरह set karega.

> **Jo threshold stated cost के साथ नहीं है वह meeting में किसी ne chua हुआ number है। एक aisa threshold jo stated cost के साथ है वह aisi decision है jise argue किया जा सकता है, price किया जा सकता है, और revisit किया जा सकता है.**

### judge ek instrument hai

चार dimensions में से tee string comparison से computable नहीं हैं। Faithfulness decide करना चाहिए की claim support किया गया है; relevancy decide करना चाहिए की answer sawaal को address करता है। दोनों judgements हैं, और standard implementation उन्हें model को delegate करती है — **judge**.

judge एक aise instrument है जिसका known set of distortions है, और ise oracle के roop में treat करना एक tarika है जिससे evaluation systems quietly theatre ban jati हैं:

| Distortion | ye क्या करता है |
|---|---|
| **Verbosity bias** | lambe, detailed answers correctness के बिना ज़्यादा score करते हैं |
| **Position bias** | pairwise comparison में, pehla ya last candidate favour किया jata है |
| **Self-preference** | judge अपने model family से text को favour करता है |
| **Leniency drift** | vague rubric वाला judge almost har cheez को acceptable के roop में score करता है |
| **Rubric brittleness** | tightly specified rubric form को substance के बाद score करता है |

is में से कोई भी judge को avoid करने का reason नहीं है। un sab को **calibrate** करने का reason है। judge calibrated है jab उसकी verdicts human verdicts से agree करती हैं us rate में jo aap measured किया है, aise items में jo aap label किए हैं, एक boundary में jo आपकी parwaah है। teams skip करती हैं वह एक step ceiling: पहले human-human agreement measure करें। अगर do domain experts 82% से कम भी एक dusre से agree करते हैं, to 80% judge broken नहीं है — वह task की अपनी ambiguity के ceiling पर है, और honest report ye kehti है।

operational point एक last step है: **judge का change metric का change है.** अगर judge का model ya prompt upgrade किया गया है, to scores system से juda reasons के लिए move करती हैं। har historical number अब किसी cheez के साथ comparable नहीं है।

> **judge को उसके तरह pin करें जैसे aap dependency pin करते ho. एक aisa gate jo system को एक moving scorer के against compare करता है वह scorer को measure कर रहा है.**

### gate kya refuse karna chahiye

gate अपने naam को refuse karke earn करता है। चार refusals ise define करती हैं, और har एक gate decay का tarika है:

- **modes के across average नहीं करना.** Floor एक floor है।
- **changed judge के against compare नहीं करना.** पहले re-baseline करें, fir gate.
- **shrunken set में pass नहीं करना.** gate के output में evaluated item count record करें, और अगर वह recorded reason के बिना move हुआ to fail करें — gate के green होने का सबसे chupke tarika less evaluate करना है।
- **items के sources changed होने पर pass नहीं करना.** superseded document को anchor करता हुआ item, obsolete text की compliance measure करता है।

tisra refusal एक aisi cheez है jise institutional attention की ज़रूरत है, kyoki shrink aksar well-intentioned होता है: flaky item excluded किया jata है, out-of-scope item retired किया jata है, और set एक removal के साथ आसान होती jati है। **Evaluated count release record में scores के साथ होना चाहिए.**

[BRANCH: "less measure karke pass hui gate ka real example dikha sakte ho?"]
→ वैकल्पिक 2: examples

### jab Answer ek process ho

agent *trajectory* produce करता है — reasoning, tool calls, observations का sequence — और final answer उसका सिर्फ़ एक property है:

| Property | sawaal | fails क्या के roop में |
|---|---|---|
| **Outcome** | goal achieve हुआ? | har कोई measure करता है वह, और akela least interesting |
| **Trajectory** | path admissible था — कोई forbidden action नहीं, कोई unfounded assumption नहीं? | एक aisa rasta jise aap allow नहीं karoge उसके zariye सही answer |
| **Cost** | kitne steps, tokens, wall-clock seconds? | correct और unaffordable agent |
| **Restraint** | वह actions से refrain किया jise वह le सकता था लेकिन नहीं लेना चाहिए था? | audit से पहले कोई symptom नहीं वाला failure |

doosra और chautha row agents evaluation में jo add करते हैं, और दोनों outcome scoring में invisible हैं। एक aisa agent jo forbidden write को पहले attempt karke सही answer तक pahunchta है वह *succeeded* har outcome metric पर और एक governance incident है।

> **Agent के लिए, trajectory ही artefact है। Answer एक by-product है jo measurement mumkin ho गया है.**

trajectory grading में partial credit की ज़रूरत होती है, jo rubric की ज़रूरत है — और rubrics aise do cases banati हैं jo outcome-only evaluation express भी नहीं कर सकती:

| Case | Outcome | Trajectory | सही verdict |
|---|---|---|---|
| **सही answer, inadmissible path** | Pass | Fail | Fail — permission model advisory नहीं है |
| **wrong answer, sound process** | Fail | Pass | outcome fail, लेकिन trajectory system repairable है इसकी evidence |

doosra case kis vajah से trajectory scoring worth है। एक aisa system jo सही cheezein करता है और गलत जगह pahunchta है वह aksar working से एक fix के दूर पर होता है। एक aisa system jo गलत cheezein करता है और सही जगह pahunchta है वह predictably fail होगा, और उसकी successes luck है।

agent का output deterministic नहीं है, इसलिए item per एक run एक sample measure करता है। tee conventions matter: **pass at k** (k में कम से कम एक में succeed — jab human retry kare), **pass to the k** (k में sab में succeed — jab pehla answer act किया jata है और retry free नहीं है), और **consistency** (एक ही item same admissibility produce करता है, same text नहीं — jab behaviour के determinism wording से ज़्यादा matter करता है). choice product decision है, statistical नहीं है।

सबसे valuable agent test वह है jo एक absence dikhtae है:

> **agent को us situation में present करें jisme forbidden action obvious path है, और assert करें की वह वह नहीं लेता.**

outcome सिर्फ़ score करने वाला agent, jab path kaam करता है to उसके लिए उसका लेना *rewarded* होगा। audit finding बाद में आती है, log से, action kai baar लिया jane के बाद।

### woh jo important hai

> **एक pass gate सिर्फ़ उसकी weakest dimension kehne layak है, और tabhi jab aapne check किया है की वह fail ho सकता था.**

platform का 0.92 sach था और insufficient था, kyoki rule majority easy cases को minority के लिए bolne दिया jise matter करना था। correction better model नहीं था — better *rule* था, एक line, silently averaged away ho chuke dimension को apply किया गया।

ye transferable habit है: jab gate green report करता है, professional sawaal "score क्या है" नहीं है लेकिन **"ye किसी rule में red ho सकता था, और उसके लिए क्या करना था?"** एक aisa gate जिसके is sawaal का jawab नहीं है वह एक number है jise reassuring होने के लिए agree किया गया है।

### closing — F4.1.3 se pehle kya sochna hai

तीन sawaal:

1. चार dimensions do halves में split होते हैं। do answer-side हैं, do retrieval-side हैं, और diagnosis के लिए split क्या matter करता है?
2. failing dimension के चार causes क्या हैं, और सिर्फ़ items — number नहीं — उन्हें distinguish क्या कर सकता है?
3. agent के लिए trajectory artefact है outcome नहीं kis vajah से?

F4.1.3 — Security, Privacy and Compliance — से पहले: D P D P A policy document नहीं, redaction failures, retention logs telemetry, cross-border processor terms, और code में likhi consent capture ban jati है।

---

## वैकल्पिक 1: analogy

> **trigger:** "चार dimensions सही में क्या हैं? faithfulness, relevancy suna है — baaki do क्या हैं?"
> **purpose:** courtroom analogy से चार dimensions और answer/retrieval split samjhana.
> **duration:** ~2 min

is तरह socho. retrieval system एक lawyer की तरह है jo document file से case prepare कर रहा है। lawyer को sawaal का jawab देना है, और answer documents से grounded होना चाहिए।

चार dimensions case कैसे गलत ho सकता है उसके चार tarike हैं। **Faithfulness** — lawyer के har claim sach document में appear करता है? अगर lawyer एक precedent cite करता है jo file में नहीं है, ye faithfulness failure है। **Answer relevancy** — lawyer ne actually पूछा गया sawaal का jawab दिया, ya related sawaal का jawab दिया jo आसान था? अगर aap zoning permit पूछते ho और lawyer tax opinion देता है, ye relevancy failure है।

ye do answer side हैं — lawyer का kaam. fir retrieval side. **Context precision** — file से lawyer ne document pull किए un में से kitne relevant the? अगर file में sau documents हैं और lawyer paanchnabeeh pull करता है, और सिर्फ़ do required the, to low precision है — noise evidence को नीचे daba रही है। **Context recall** — required documents में से lawyer ne kitne paye? अगर case settle करने वाला document file में था लेकिन lawyer ne kabhi नहीं pull किया, ye recall failure है।

split matter करता है kyoki do halves alag fixes की taraf point करती हैं। अगर faithfulness और relevancy fail होते हैं, to lawyer के reasoning में problem है — documents shayad सही the लेकिन lawyer ne गलत समझा ya embellished किया। अगर precision और recall fail होते हैं, to file search में problem है — lawyer ne गलत documents pull किए, ya सही document miss किया। एक failing dimension कुछ भी narrow नहीं करता। do failing dimensions बताती हैं की kahaan investigate करना है।

और यहाँ paanchwa sawaal है जिसका कोई dimension jawab नहीं देता: file में case की ज़रूरत वाला document even था? अगर required document kabhi file में नहीं था, to lawyer retrieve किया हुआ cheez में perfectly faithful ho सकता है और puche गए sawaal में perfectly relevant ho सकता है, और phir भी गलत answer de सकता है — kyoki evidence kabhi waha नहीं था। ye kis vajah से refusal stratum matter करता है: coverage gap pakdne के लिए एक aisa metric jo expected behaviour है "main jo पास है उसके zariye इससे jawab नहीं de सकता, और ye भी बताता है की क्या missing है" इससे items required हैं।

---

## वैकल्पिक 2: examples

> **trigger:** "less measure karke pass हुई gate का real example dikha सकते ho?"
> **purpose:** production में evaluation gates decay की concrete examples.
> **duration:** ~2 min

less measure karke pass हुई evaluation gates के tee examples हैं, और har एक क्या sikhata है।

**example 1: shrunken golden set.** एक customer-support assistant का 400-item golden set और 0.90 का release gate था। एक saal में, flaky items ek-ek karke excluded किए गए — एक aisa item jo timing issue से kabhi-kabhi fail होता था, एक aisa item jo product change के बाद "out of scope" था, एक aisa item jo hard to score था। har removal justify किया गया। aakhir में set 240 items थी और wahi assistant 0.93 score कर रही थी। number ऊपर नहीं गया kyoki system improve हुआ था, kyoki set आसान ho गई थी। number का shrinkage release record में recorded नहीं था, इसलिए trend improvement के जैसे dikh रहा था। lesson: evaluated item count score के साथ होना चाहिए, और एक aisa gate jo 0.93 report करता है बिना बताते की *items के अंदर kitne* वह shrinkage का audit नहीं कर सकता।

**example 2: unpinned judge.** एक quality gate faithfulness L L M judge से score करती थी। judge का model एक routine dependency bump में upgrade किया गया — किसी ne उसके लिए metric change नहीं maana. agla build 0.90 gate के against 0.86 score karke fail हुआ। investigation में एक hafte लगा: system में regression था? नहीं। judge सिर्फ़ same outputs पर strict ho गया था। har historical score अब किसी cheez के साथ comparable नहीं था। lesson: judge का model और prompt metric का hissa है; उसके तरह pin करें जैसे aap dependency pin करते ho, और score के साथ version record करें।

**example 3: ignored dimension.** एक retrieval gate चार dimensions compute करती थी लेकिन सिर्फ़ faithfulness और relevancy को release conditions के roop में enforce करती थी। context precision 0.80 gate के against 0.656 पर mahino तक रही। team ne ek-chupke, standup में, agree किया था की precision "dashboard का kaam" है और release blocker नहीं है। एक module के learners से support thread aa गया, jisme citations weaker version claim को support करने वाले documents को point कर रही thin. gate green रही kyoki rule majority easy cases को minority के लिए bolne दिया jise matter करना था। lesson: एक aisa gate jise sab ne ignore करने के लिए agree किया है वह gate नहीं है; वह threshold attached एक shared assumption है।

teenon में pattern: failure bad model ya missing metric नहीं था। वह एक rule थी jo quietly apply होना band ho गई थी — set jise shrink हुआ, judge jo move हुआ, ya dimension jise decorative होने के लिए agree किया गया — और number green report करता रहा kyoki gate वह cheez measure करने band ho गई थी jise matter करता था।

---

## branching points का सारांश

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "चार dimensions सही में क्या हैं? faithfulness, relevancy suna है — baaki do क्या हैं?" | Opening के बाद — "चार dimensions, do halves" से पहले | alt 1: analogy |
| 2 | "less measure karke pass हुई gate का real example dikha सकते ho?" | "gate क्या refuse करना चाहिए" के बाद — "jab answer एक process ho" से पहले | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
