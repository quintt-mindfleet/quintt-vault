---
title: FDE-F4.2.2 — Continuous Delivery and Release Gates — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F4.2.2
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 5
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 9, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.2.2_Continuous-Delivery-and-Release-Gates.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F4.2.2: Continuous Delivery और Release Gates

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F4, Unit 9, Lesson 2 — Continuous Delivery और Release Gates सिखाती है। एक-एक विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है। 
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं। 
---

## मुख्य स्प्ट

### शुरुवात — woh ticket jo khud hi khatam hui

एक support ticket report करता है की एक learner का complete किया हुआ lesson complete के roop में show नहीं करता। cause को एक ghante में dhundh लिया गया और 20 minutes में fix किया गया। change merge किया गया, main पर push, और ticket commit link के साथ resolved mark किया गया।

learner do din बाद reply करता है, की ye अब भी kaam नहीं कर रहा।

investigation tee cheezein dhundti है, ek-ek karke:

**Deployment kabhi नहीं chali.** pipeline triggered, एक lint step पर fail हुआ jise कोई नहीं dekh रहा था kyoki notification किसी alag incident के dauraan mute किए गए channel पर गया था, और running release अब main के pichhe दस बिना chhah commits थी।

**Commit release नहीं था.** production में jo chal रहा था वह commit का image था jo दस ghante पहले built हुआ था, और "merged" और "serving customers" के बीच का relationship kabhi भी सिर्फ़ एक assumption था।

**Rollback target drift ho गई थी.** last known-good release outage window के dauraan do baar superseded ho गई थी, इसलिए version कोई भी jo "pehla wahi" keh सकता था वह registry में अब exist नहीं करता था।

in tee में से कोई भी exotic नहीं है; har एक एक aise delivery process का normal consequence है jo pipeline और habit है। habit — "jab main push करता hoon, वह deploy ho jata है" — 95% accurate है, और 5% wahi moments पर milkar है jab accuracy matter करता है: incidents, freezes, partial failures, और lambe din का aakhri waqt.

> **एक `git push` deployment का evidence नहीं है। सिर्फ़ runtime artefact की identity ही evidence है, और उसके लिए aapne usko check किया ho.**

do consequences is chapter को organise करती हैं। **Pehla**, एक release को aisi identity होनी चाहिए jo pipeline से baahar verify किया जा sake — commit और digest, actually serving के against confirmed. **Doosra**, way back way forward से पहले exist karni चाहिए, kyoki verified rollback target के बिना एक release release नहीं है; वह एक one-way दूर है progress bar के साथ।

[BRANCH: "deployment aur release ka farak kya hai? ek hi shabd ke roop mein use karte suna hai."]
→ वैकल्पिक 1: analogy

### release ek identity hai, event nahi

har release चार sawaalon का jawab de सकता चाहिए, और एक aise process jo tee चार sawaalon का jawab नहीं de सकती वह delivery process नहीं है — ye automation के साथ hope है।

| # | sawaal | required evidence |
|---|---|---|
| 1 | **main क्या ship कर रहा hoon?** | एक exact commit, और immutable artefact digest |
| 2 | **ye pass हुआ?** | *Wahi* artefact के लिए bound gate results, कोई similar नहीं |
| 3 | **abhi क्या chal रहा है?** | pipeline का vishwas नहीं, runtime की अपनी version report |
| 4 | **मेरा way back क्या है?** | एक naam, verified, abhi present prior release |

question 3 वह है jo skip होता है, और वह है जिससे hook turn करता है। एक pipeline jo success report करता है वह अपनी execution का report कर रहा है। एक service jo health endpoint पर अपनी version report करता है वह reality का report कर रहा है। **दोनों compare किए jaane चाहिए, और comparison ही वह act है jo deployment को verified release में badalti है.**

question 4 precondition है, contingency नहीं। way back way forward से पहले established होनी चाहिए, kyoki isme need होने वाले moments wahi हैं jab establish hardest होता है।

### identity, tee layers mein

| Layer | Artefact | property |
|---|---|---|
| **Source** | Commit SHA | Immutable, लेकिन build को determine नहीं करता |
| **Build** | Image digest | Content-addressed, इसलिए exactly jo chal रहा है usi को identify करता है |
| **Runtime** | health surface पर reported version | customer experience describe करने वाला एक ही |

layers के बीच का relationship F3.2.2 ne establish किया था: build once करें, digest से promote करें, har एक environment के लिए rebuild kabhi नहीं करें। yehan addition tee chhahta layer है — **runtime को अपनी identity batani चाहिए**, kyoki verify करने वाले एक ही claim है trust नहीं किया जा सकता। एक aisa system jo अपनी version report नहीं कर सकता वह har incident के लिए एक archaeological sawaal से shuru करता है।

### coordinated releases: partial state problem

jab system में एक से ज़्यादा deployable ho, to release versions का एक set है, और set atomic नहीं होता है। consequence versions disagree का एक window है, और components की ginti के साथ disagreement की possible ginti badhti है।

| change jo touch करता है | ye require करता है | अगर independently released किया गया |
|---|---|---|
| request contract | frontend और A P I एक साथ released | एक taraf एक field bhejti है jise doosri taraf parse नहीं किया जा सकता |
| schema | code से पहले migration | code एक column को query करता है jo exist नहीं करता |
| model ya prompt | new pair के लिए evaluation gate re-run | gate कोई aisi combination certified किया jo कोई भी नहीं chal रही |
| authentication claim | issuer और verifier दोनों | valid tokens rejected, invalid accept किए गए |

rule "har baar साथ release करें" नहीं है — **aise changes को identify करें jo safely separate नहीं किए जा सकते, और उन्हें एक release unit एक identity के roop में treat करें.** baaki sab independently proceed कर सकते हैं, और करना चाहिए।

migrations अपना खुद का sentence deserve करते हैं, kyoki वह common irreversible element हैं। code से पहले apply किया गया migration, additive direction में previous code के साथ compatible होता है। drop ya rename वाला migration नहीं होता, और वह do releases के across एक expand-then-contract pair के roop में sequenced होना चाहिए। **एक destructive migration वह column के साथ एक ही release में jise use kare वाला code chhod देगा, आपको एक aisa release देगा jise aap rollback नहीं कर सकते.**

### gate set, aur ordering rule

gates sawaal 2 का jawab देती हैं, और एक complete set चार alag risks को cover करती है:

| Class | ye क्या protect करता है | examples |
|---|---|---|
| **Correctness** | code वह kaam करता है jo वह kehta है | unit और integration tests, type checking |
| **Contract** | components अब भी agree करते हैं | schema और A P I conformance, drift as a build failure |
| **Quality** | system अपने purpose के लिए अब भी achha है | thresholds और per-mode floors के साथ evaluation gate |
| **Constraint** | legal और safety obligations hold करती हैं | telemetry में कोई payload नहीं, residency assertion, dependency policy |

ordering rule economic है: **सबसे cheap और most likely-to-fail gate पहले run करें.** lint failure को evaluation compute के दस ghante नहीं consume करना चाहिए, और evaluation failure को staging deploy के बाद discover नहीं होना चाहिए।

binding rule ordering से ज़्यादा important है: **gate shipped artefact को bind करना चाहिए.** एक aisa gate jo same commit के rebuild पर chali वह sibling measured किया, release नहीं। ye F3.2.2 का build-once-promote rule एक alag hat पर pehna हुआ है, और ye failure jo ye prevent करता है subtle है — sab कुछ green है और certified artefact deployed वाला नहीं है।

### gates jo refuse karti hain

gate report नहीं, refusal है:

| report | gate |
|---|---|
| number surfaces करता है | build fail करता है |
| scroll past किया जा सकता है | pipeline block करता है |
| audience होता है | owner होता है |
| time के साथ trend करता है | threshold hold करता है |

gate का test ye है की क्या ye kabhi भी किसी aise release को stop किया है jise कोई ship करना चाहता था। एक aisa quality check jo दस maheene pass रहा है और kabhi भी block नहीं किया है वह ya to very good है ya pipeline से connected नहीं है, और doosra ज़्यादा probable है।

gates decay का tee tarika हैं:

| Decay | ye कैसे होता है | tell |
|---|---|---|
| **Threshold drift** | एक number har baar inconvenient होने पर कम किया jata है, "temporarily" | threshold का history exceptions का record है |
| **Scope narrowing** | failing cases को fixed के bajaye set से excluded किया jata है | evaluated item count recorded reason के बिना falls |
| **Silent detachment** | check chal है लेकिन उसकी failure block नहीं करती | green pipeline में red result |

gate का result tee outcomes हैं, do नहीं, और उन्हें collapse करना governance error है:

| Outcome | meaning | required action |
|---|---|---|
| **Pass** | shipped artefact पर threshold clear हुई | कोई नहीं |
| **Fail** | threshold miss हुई | fix करें, ya recorded exception को invoke करें |
| **Invalid** | gate evaluate नहीं कर saki — eval data missing है, dependency unreachable है | fail के roop में treat करें; kabhi भी pass नहीं |

tisra outcome वहाँ systems quietly break करती है। एक aisa gate जिसके eval set fail कर load हुई, जिसका judge timeout हुआ, ya जिसकी fixture absent थी वह frequently pass report किया jata है, kyoki failure का absence एक failure नहीं है bai code में। **एक evaluated नहीं हुआ release passing release नहीं है**, और उसके लिए protect करने वाली rule fail-closed है।

### exception path gate ka hissa hai

एक real system kabhi भी कुछ ship करता है jo किसी gate में fail हुआ था, और responsible system और decaying system का farak ye है की ye recorded decision है ya नहीं।

| Element | kyon |
|---|---|
| risk accept करने की authority वाले एक named approver | warna exception wahi li jati है jo on call होगा |
| risk accepted की written statement | वह sentence jo अगर गलत हुआ to jor से padhi jayegi |
| expiry | expiry के बिना exceptions new threshold ban jati हैं |
| owner वाले follow-up item | debt tracked होता है, absorbed नहीं |

tisra row वह है jo decide करता है की gate saal bhar survive karega ya नहीं। permanent exception exception नहीं है; वह documented threshold change है।

[BRANCH: "woh rollback ka real example dikha sakte ho jise target exist nahi tha jisse fail hua?"]
→ वैकल्पिक 2: examples

### deploy release nahi hai

deploying एक artefact को environment में रखना है। releasing users को affect होने देना है। उन्हें conflate करना har change को एक ही waqt में दोनों bana देता है, इसलिए har rollback एक redeploy है और har experiment एक release है।

| Mechanism | Deploy | Release | Rollback |
|---|---|---|---|
| previous version redeploy | needed | automatic | slow, और coarse |
| feature flag | once | flag पर | immediate, और surgical |
| traffic shift | once | router पर | immediate |

flag row वह है jo risk profile change करता है, और वह अपने साथ obligations lata है: **flag default, owner और removal date के साथ एक decision है.** failure mode documented है, boring — flags accumulate होते हैं, defaults bhool jate हैं, और system behaviour एक configuration का function ban jata है jise कोई भी enumerate नहीं कर सकता।

### batch size woh variable hai jo actual mein matter karta hai

gate वह defects protect करता है jo वह dekh सकता है। batch size ye determine करता है की defects invisible kitne हैं और jab एक nikal jata है to diagnosis कहाँ तक hard है।

| Batch | defect khane पर dhundh लिया jata है | cost |
|---|---|---|
| एक change | immediately, attributable | pipeline का overhead, har change के लिए |
| paanchnabeeh changes | aakhri में, bisection ya guesswork से | एक set का debugging, एक change नहीं |
| chhah mahine का kaam | production में, किसी customer के पास | पूरा release एक forensic exercise ban jata है |

ye है की release cadence sawaal primarily velocity का sawaal नहीं है। **छोटे releases safer है kyoki वह diagnosable हैं**, और gate की value change itna छोटा होने पर depend करती है की failure अपना कारण bataye.

### gates kya nahi kar sakte

tee limits, is लिए की automation पर खत्म होने वाला chapter गलत कर देगा। **gate artefact को eval set के against measure करता है, world के against नहीं.** **gate कोई requirement की absence detect नहीं कर सकता.** अगर किसी ne tenant isolation का कोई test नहीं likha, to कोई gate उसकी absence के लिए fail नहीं होगी। **gate किसी person के लिए decision नहीं le सकता.** Friday पर ship करना, एक known risk accept करना — ye judgement calls हैं। gate का kaam judgement *explicit और recorded* banana है, remove नहीं।

> **automation decisions remove नहीं करता। वह उन्हें पहले move करता है, जहाँ reverse sasti है, और उन्हें बनाने वाले का record chhod देता है.**

### woh jo important hai

> **delivery discipline के लिए ye do sentences sach banani है: "customers jo use कर रहे हैं वह एक specific artefact है", और "hum pichhli cheez wapas एक ghante में कर सकते हैं, abhi."**

hook की team in tee में से कोई भी नहीं kah saki, और release process का baaki kaam उसके downstream था। gates नहीं, tests नहीं, observability नहीं — वह sab theek the और sab verify नहीं किए गए identity के against indexed the.

strand का recurring shape, एक और baar likha हुआ: **artefact के पीछे claim review survive करता है; claim के पीछे कोई नहीं to वह एक promise है.** chapter ye do sentences promises से नहीं, digest और timestamp के साथ meeting में demonstrate करने के लिए aise things ban jati है।

### closing — F4.2.3 se pehle kya sochna hai

तीन sawaal:

1. release चार sawaalon का jawab de सकता है। hook का failure कौन सा है, और deployment को evidence बनाने वाला कौन सा है?
2. gate को tee outcomes return कर सकता है, और invalid gate kabhi भी pass क्या vajah से नहीं होनी चाहिए?
3. batch size वह variable है jo actual में matter करता है, cadence नहीं क्या vajah से?

F4.2.3 — Incident Response — से पहले: strand का final chapter, real resolved incident से taught, jisme obvious hypothesis गलत था, impact surface by surface scope किया गया था, और honest record किसी aise cheez पर खत्म हुई jise abhi भी verify नहीं किया गया।

---

## वैकल्पिक 1: analogy

> **trigger:** "deployment और release का farak क्या है? एक ही shabd के roop में use करते suna है."
> **purpose:** restaurant analogy से deploy vs release samjhana.
> **duration:** ~2 min

is तरह socho. deployment एक chef के एक new dish को kitchen में prepare karke pass पर rakhne jaisa है — plate ready है, वह exist करता है, वह building में है। release वह waiter की तरह है jo plate को customer के पास बाहर le जा रहा है और वह use के khata है।

ye distinction matter करता है kyoki pehla bin doosre के बिना ho सकता है। dish pass पर reh सकती है — prepared, plated, sous-chef से verified — और kabhi भी किसी को serve नहीं हुई। ye deployment है jise release नहीं हुआ। और एक restaurant jo उन्हें conflate करता है वह har new dish को immediately customer-facing treat करता है, इसलिए har experiment customer experience है और har mistake एक diner तक pahunchti है।

hook की team के पास dish pass पर थी — commit merge ho गया, pipeline chal रहा था — लेकिन plate customer तक नहीं paunchi, kyoki deployment step silently fail हुई और कोई नहीं check किया। commit release नहीं था। runtime — वह waiter jo actual में plate carry करता है — commit के दस ghante पहले built हुआ dish serve कर रहा था, वह नहीं jo abhi prepare हुआ था।

और way back दोनों duniya में wahi है। rollback plan नहीं वाला restaurant kitchen वह aisa rahta है jisme pichhli recipe throw di गई है — अगर new dish से inedible ho jaye to aap wapas नहीं जा सकते। discipline ye है की pichhli recipe को verified और present rakho *पहले* new serve करने से। ye है की "way back before way forward establish" का मतलब है: rollback target को naam do, verify करें, registry में present है, kyoki आपको उसकी ज़रूरत waqt वह waqt है jab aap ye jaanne के लिए padha करते हैं की वह survive हुआ था ya नहीं।

to: deploy environment में artefact रखना है। release users को affect होने देना है। feature flag वह mechanism है jo उन्हें separate करता है — dish pass पर है (deployed) लेकिन waiter को नहीं serve करना चाहिए (not released). flag के पास default, owner और removal date होना चाहिए, kyoki warna आपके पास aise kitchen में half-served dishes reh jayenge जिन्हें कोई भी yaad नहीं रखता।

---

## वैकल्पिक 2: examples

> **trigger:** "वह rollback का real example dikha सकते ho jise target exist नहीं था जिससे fail हुआ?"
> **purpose:** production में release और rollback failures के concrete examples.
> **duration:** ~2 min

release और rollback failures के tee examples हैं, और har एक क्या sikhata है।

**example 1: वह rollback target jo drift ho गई थी.** एक platform में एक release था jo regression layi. on-call engineer runbook के साथ chal रहा था और rollback target के roop में "previous release" को naam दिया। registry ne use prune किया था — release outage window के dauran do baar superseded ho गई थी, और runbook में naam दिया हुआ version अब exist नहीं करता था। engineer ne एक aisi still-present artefact dhundne में nobeeh minute lagaye jise functionally equivalent था, jab users broken release पर रहे the. lesson: वह rollback plan jo अब present नहीं वाले release को refer करता है वह plan नहीं है; check sasti है — reference को resolve करें, aaj, और har release से पहले dobara.

**example 2: वह gate jo missing data पर pass return हुई.** एक quality gate evaluation set chali, लेकिन eval data silently fail ho गई load — एक fixture path गलत था। gate pass report किया, kyoki failure का absence एक failure नहीं था code में। release evaluate नहीं हुआ system ship किया गया। tee din बाद, एक real user gate catch कर लेगा defect hit हुआ। lesson: एक aisa gate jo evaluate नहीं कर saka वह invalid return karega, kabhi भी pass नहीं — evaluate नहीं हुआ release passing release नहीं है, और fail-closed rule wahi है jo authorization और spending के लिए establish हुई थी।

**example 3: वह destructive migration jo एक ही release में था.** एक team ne एक new column add किया, पुराना rename किया, और पुराना drop किया — sab एक ही release में। old column को use करता हुआ code same release में update किया गया। jab release regressed हुआ, team ne rollback किया, लेकिन rollback dropped column restore कर देगा jo new code को break कर देगा, ya new column के साथ पुराना code को nothing pointing rehne देगा। release rollback नहीं किया जा saka. lesson: वह destructive migration jo column use chhodne वाले code के साथ एक ही release में एक rollback नहीं किए जा sakne वाला release देगा — migrations do releases में expand-then-contract के roop में sequenced होनी चाहिए।

teenon में pattern: failure missing tool ya bad threshold नहीं था। वह एक aisa release process था jo way back को real नहीं बनाया — drift target, aisa gate jo कुछ नहीं पर pass हुआ, migration jo अपने peechhe darwaza band किया — और har एक aise waqt पर paya गया jab team को usi cheez की ज़रूरत थी jo unhone assume की थी की exist करता है।

---

## branching points का सारांश

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "deployment और release का farak क्या है? एक ही shabd के roop में use करते suna है." | Opening के बाद — "release एक identity है, event नहीं" से पहले | alt 1: analogy |
| 2 | "वह rollback का real example dikha सकते ho jise target exist नहीं था जिससे fail हुआ?" | "exception path gate का hissa है" के बाद — "deploy release नहीं है" से पहले | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
