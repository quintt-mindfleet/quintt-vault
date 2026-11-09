---
title: FDE-F4.2.2 — Continuous Delivery and Release Gates — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F4.2.2
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 5
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 9, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.2.2_Continuous-Delivery-and-Release-Gates.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F4.2.2: Continuous Delivery और Release Gates

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F4, Unit 9, Lesson 2 — Continuous Delivery और Release Gates सिखाती है. एक-एक विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में. व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है.
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है. वैकल्पिक स्คริप्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए. कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं.

---

## मुख्य स्คริप्ट

### शुरुवात — woh ticket jo khud hi khatam hui

ek support ticket report karta hai ki ek learner ka complete kiya hua lesson complete ke roop mein show nahi karta. cause ko ek ghante mein dhundh liya gaya aur 20 minutes mein fix kiya gaya. change merge kiya gaya, main pe push, aur ticket commit link ke saath resolved mark kiya gaya.

learner do din baad reply karta hai, ki ye ab bhi kaam nahi kar raha.

investigation tee cheezein dhundti hai, ek-ek karke:

**Deployment kabhi nahi chali.** pipeline triggered, ek lint step pe fail hua jise koi nahi dekh raha tha kyoki notification kisi alag incident ke dauraan mute kiye gaye channel pe gaya tha, aur running release ab main ke pichhe das bina chhah commits thi.

**Commit release nahi tha.** production mein jo chal raha tha woh commit ka image tha jo das ghante pehle built hua tha, aur "merged" aur "serving customers" ke beech ka relationship kabhi bhi sirf ek assumption tha.

**Rollback target drift ho gayi thi.** last known-good release outage window ke dauraan do baar superseded ho gayi thi, isliye version koi bhi jo "pehla wahi" keh sakta tha woh registry mein ab exist nahi karta tha.

in tee mein se koi bhi exotic nahi hai; har ek ek aise delivery process ka normal consequence hai jo pipeline aur habit hai. habit — "jab main push karta hoon, woh deploy ho jata hai" — 95% accurate hai, aur 5% wahi moments par milkar hai jab accuracy matter karta hai: incidents, freezes, partial failures, aur lambe din ka aakhri waqt.

> **ek `git push` deployment ka evidence nahi hai. sirf runtime artefact ki identity hi evidence hai, aur uske liye aapne usko check kiya ho.**

do consequences is chapter ko organise karti hain. **Pehla**, ek release ko aisi identity honi chahiye jo pipeline se baahar verify kiya ja sake — commit aur digest, actually serving ke against confirmed. **Doosra**, way back way forward se pehle exist karni chahiye, kyoki verified rollback target ke bina ek release release nahi hai; woh ek one-way door hai progress bar ke saath.

[BRANCH: "deployment aur release ka farak kya hai? ek hi shabd ke roop mein use karte suna hai."]
→ वैकल्पिक 1: analogy

### release ek identity hai, event nahi

har release chaar sawaalon ka jawab de sakta chahiye, aur ek aise process jo tee chaar sawaalon ka jawab nahi de sakti woh delivery process nahi hai — ye automation ke saath hope hai.

| # | sawaal | required evidence |
|---|---|---|
| 1 | **main kya ship kar raha hoon?** | ek exact commit, aur immutable artefact digest |
| 2 | **ye pass hua?** | *Wahi* artefact ke liye bound gate results, koi similar nahi |
| 3 | **abhi kya chal raha hai?** | pipeline ka vishwas nahi, runtime ki apni version report |
| 4 | **mera way back kya hai?** | ek naam, verified, abhi present prior release |

question 3 woh hai jo skip hota hai, aur woh hai jisse hook turn karta hai. ek pipeline jo success report karta hai woh apni execution ka report kar raha hai. ek service jo health endpoint pe apni version report karta hai woh reality ka report kar raha hai. **dono compare kiye jaane chahiye, aur comparison hi woh act hai jo deployment ko verified release mein badalti hai.**

question 4 precondition hai, contingency nahi. way back way forward se pehle established honi chahiye, kyoki isme need hone wale moments wahi hain jab establish hardest hota hai.

### identity, tee layers mein

| Layer | Artefact | property |
|---|---|---|
| **Source** | Commit SHA | Immutable, lekin build ko determine nahi karta |
| **Build** | Image digest | Content-addressed, isliye exactly jo chal raha hai usi ko identify karta hai |
| **Runtime** | health surface par reported version | customer experience describe karne wala ek hi |

layers ke beech ka relationship F3.2.2 ne establish kiya tha: build once karo, digest se promote karo, har ek environment ke liye rebuild kabhi nahi karo. yehan addition tee chhahta layer hai — **runtime ko apni identity batani chahiye**, kyoki verify karne wale ek hi claim hai trust nahi kiya ja sakta. ek aisa system jo apni version report nahi kar sakta woh har incident ke liye ek archaeological sawaal se shuru karta hai.

### coordinated releases: partial state problem

jab system mein ek se zyada deployable ho, to release versions ka ek set hai, aur set atomic nahi hota hai. consequence versions disagree ka ek window hai, aur components ki ginti ke saath disagreement ki possible ginti badhti hai.

| change jo touch karta hai | ye require karta hai | agar independently released kiya gaya |
|---|---|---|
| request contract | frontend aur API ek saath released | ek taraf ek field bhejti hai jise doosri taraf parse nahi kiya ja sakta |
| schema | code se pehle migration | code ek column ko query karta hai jo exist nahi karta |
| model ya prompt | new pair ke liye evaluation gate re-run | gate koi aisi combination certified kiya jo koi bhi nahi chal rahi |
| authentication claim | issuer aur verifier dono | valid tokens rejected, invalid accept kiye gaye |

rule "har baar saath release karo" nahi hai — **aise changes ko identify karo jo safely separate nahi kiye ja sakte, aur unhe ek release unit ek identity ke roop mein treat karo.** baaki sab independently proceed kar sakte hain, aur karna chahiye.

migrations apna khud ka sentence deserve karte hain, kyoki woh common irreversible element hain. code se pehle apply kiya gaya migration, additive direction mein previous code ke saath compatible hota hai. drop ya rename wala migration nahi hota, aur woh do releases ke across ek expand-then-contract pair ke roop mein sequenced hona chahiye. **ek destructive migration woh column ke saath ek hi release mein jise use kare wala code chhod dega, aapko ek aisa release dega jise aap rollback nahi kar sakte.**

### gate set, aur ordering rule

gates sawaal 2 ka jawab deti hain, aur ek complete set chaar alag risks ko cover karti hai:

| Class | ye kya protect karta hai | examples |
|---|---|---|
| **Correctness** | code woh kaam karta hai jo woh kehta hai | unit aur integration tests, type checking |
| **Contract** | components ab bhi agree karte hain | schema aur API conformance, drift as a build failure |
| **Quality** | system apne purpose ke liye ab bhi achha hai | thresholds aur per-mode floors ke saath evaluation gate |
| **Constraint** | legal aur safety obligations hold karti hain | telemetry mein koi payload nahi, residency assertion, dependency policy |

ordering rule economic hai: **sabse cheap aur most likely-to-fail gate pehle run karo.** lint failure ko evaluation compute ke das ghante nahi consume karna chahiye, aur evaluation failure ko staging deploy ke baad discover nahi hona chahiye.

binding rule ordering se zyada important hai: **gate shipped artefact ko bind karna chahiye.** ek aisa gate jo same commit ke rebuild par chali woh sibling measured kiya, release nahi. ye F3.2.2 ka build-once-promote rule ek alag hat pe pehna hua hai, aur ye failure jo ye prevent karta hai subtle hai — sab kuch green hai aur certified artefact deployed wala nahi hai.

### gates jo refuse karti hain

gate report nahi, refusal hai:

| report | gate |
|---|---|
| number surfaces karta hai | build fail karta hai |
| scroll past kiya ja sakta hai | pipeline block karta hai |
| audience hota hai | owner hota hai |
| time ke saath trend karta hai | threshold hold karta hai |

gate ka test ye hai ki kya ye kabhi bhi kisi aise release ko stop kiya hai jise koi ship karna chahta tha. ek aisa quality check jo das maheene pass raha hai aur kabhi bhi block nahi kiya hai woh ya to very good hai ya pipeline se connected nahi hai, aur doosra zyada probable hai.

gates decay ka tee tarika hain:

| Decay | ye kaise hota hai | tell |
|---|---|---|
| **Threshold drift** | ek number har baar inconvenient hone pe kam kiya jata hai, "temporarily" | threshold ka history exceptions ka record hai |
| **Scope narrowing** | failing cases ko fixed ke bajaye set se excluded kiya jata hai | evaluated item count recorded reason ke bina falls |
| **Silent detachment** | check chalتا hai lekin uski failure block nahi karti | green pipeline mein red result |

gate ka result tee outcomes hain, do nahi, aur unhe collapse karna governance error hai:

| Outcome | meaning | required action |
|---|---|---|
| **Pass** | shipped artefact par threshold clear hui | koi nahi |
| **Fail** | threshold miss hui | fix karo, ya recorded exception ko invoke karo |
| **Invalid** | gate evaluate nahi kar saki — eval data missing hai, dependency unreachable hai | fail ke roop mein treat karo; kabhi bhi pass nahi |

tisra outcome wahan systems quietly break karti hai. ek aisa gate jiske eval set fail kar load hui, jiska judge timeout hua, ya jiski fixture absent thi woh frequently pass report kiya jata hai, kyoki failure ka absence ek failure nahi hai bai code mein. **ek evaluated nahi hua release passing release nahi hai**, aur uske liye protect karne wali rule fail-closed hai.

### exception path gate ka hissa hai

ek real system kabhi bhi kuch ship karta hai jo kisi gate mein fail hua tha, aur responsible system aur decaying system ka farak ye hai ki ye recorded decision hai ya nahi.

| Element | kyon |
|---|---|
| risk accept karne ki authority wale ek named approver | warna exception wahi li jati hai jo on call hoga |
| risk accepted ki written statement | woh sentence jo agar galat hua to jor se padhi jayegi |
| expiry | expiry ke bina exceptions new threshold ban jati hain |
| owner wale follow-up item | debt tracked hota hai, absorbed nahi |

tisra row woh hai jo decide karta hai ki gate saal bhar survive karega ya nahi. permanent exception exception nahi hai; woh documented threshold change hai.

[BRANCH: "woh rollback ka real example dikha sakte ho jise target exist nahi tha jisse fail hua?"]
→ वैकल्पिक 2: examples

### deploy release nahi hai

deploying ek artefact ko environment mein rakhna hai. releasing users ko affect hone dena hai. unhe conflate karna har change ko ek hi waqt mein dono bana deta hai, isliye har rollback ek redeploy hai aur har experiment ek release hai.

| Mechanism | Deploy | Release | Rollback |
|---|---|---|---|
| previous version redeploy | needed | automatic | slow, aur coarse |
| feature flag | once | flag pe | immediate, aur surgical |
| traffic shift | once | router pe | immediate |

flag row woh hai jo risk profile change karta hai, aur woh apne saath obligations lata hai: **flag default, owner aur removal date ke saath ek decision hai.** failure mode documented hai, boring — flags accumulate hote hain, defaults bhool jate hain, aur system behaviour ek configuration ka function ban jata hai jise koi bhi enumerate nahi kar sakta.

### batch size woh variable hai jo actual mein matter karta hai

gate woh defects protect karta hai jo woh dekh sakta hai. batch size ye determine karta hai ki defects invisible kitne hain aur jab ek nikal jata hai to diagnosis kahan tak hard hai.

| Batch | defect khane pe dhundh liya jata hai | cost |
|---|---|---|
| ek change | immediately, attributable | pipeline ka overhead, har change ke liye |
| paanchnabeeh changes | aakhri mein, bisection ya guesswork se | ek set ka debugging, ek change nahi |
| chhah mahine ka kaam | production mein, kisi customer ke paas | poora release ek forensic exercise ban jata hai |

ye hai ki release cadence sawaal primarily velocity ka sawaal nahi hai. **chhote releases safer hai kyoki woh diagnosable hain**, aur gate ki value change itna chhota hone pe depend karti hai ki failure apna kaaran bataye.

### gates kya nahi kar sakte

tee limits, is liye ki automation pe khatam hone wala chapter galat kar dega. **gate artefact ko eval set ke against measure karta hai, world ke against nahi.** **gate koi requirement ki absence detect nahi kar sakta.** agar kisi ne tenant isolation ka koi test nahi likha, to koi gate uski absence ke liye fail nahi hogi. **gate kisi person ke liye decision nahi le sakta.** Friday pe ship karna, ek known risk accept karna — ye judgement calls hain. gate ka kaam judgement *explicit aur recorded* banana hai, remove nahi.

> **automation decisions remove nahi karta. woh unhe pehle move karta hai, jahan reverse sasti hai, aur unhe banane wale ka record chhod deta hai.**

### woh jo important hai

> **delivery discipline ke liye ye do sentences sach banani hai: "customers jo use kar rahe hain woh ek specific artefact hai", aur "hum pichhli cheez wapas ek ghante mein kar sakte hain, abhi."**

hook ki team in tee mein se koi bhi nahi kah saki, aur release process ka baaki kaam uske downstream tha. gates nahi, tests nahi, observability nahi — woh sab theek the aur sab verify nahi kiye gaye identity ke against indexed the.

strand ka recurring shape, ek aur baar likha hua: **artefact ke peeche claim review survive karta hai; claim ke peeche koi nahi to woh ek promise hai.** chapter ye do sentences promises se nahi, digest aur timestamp ke saath meeting mein demonstrate karne ke liye aise things ban jati hai.

### closing — F4.2.3 se pehle kya sochna hai

teen sawaal:

1. release chaar sawaalon ka jawab de sakta hai. hook ka failure kaunsa hai, aur deployment ko evidence banane wala kaunsa hai?
2. gate ko tee outcomes return kar sakta hai, aur invalid gate kabhi bhi pass kya vajah se nahi honi chahiye?
3. batch size woh variable hai jo actual mein matter karta hai, cadence nahi kya vajah se?

F4.2.3 — Incident Response — se pehle: strand ka final chapter, real resolved incident se taught, jisme obvious hypothesis galat tha, impact surface by surface scope kiya gaya tha, aur honest record kisi aise cheez pe khatam hui jise abhi bhi verify nahi kiya gaya.

---

## वैकल्पिक 1: analogy

> **trigger:** "deployment aur release ka farak kya hai? ek hi shabd ke roop mein use karte suna hai."
> **purpose:** restaurant analogy se deploy vs release samjhana.
> **duration:** ~2 min

is tarah socho. deployment ek chef ke ek new dish ko kitchen mein prepare karke pass pe rakhne jaisa hai — plate ready hai, woh exist karta hai, woh building mein hai. release woh waiter ki tarah hai jo plate ko customer ke paas bahar le ja raha hai aur woh use ke khata hai.

ye distinction matter karta hai kyoki pehla bin doosre ke bina ho sakta hai. dish pass pe reh sakti hai — prepared, plated, sous-chef se verified — aur kabhi bhi kisi ko serve nahi hui. ye deployment hai jise release nahi hua. aur ek restaurant jo unhe conflate karta hai woh har new dish ko immediately customer-facing treat karta hai, isliye har experiment customer experience hai aur har mistake ek diner tak pahunchti hai.

hook ki team ke paas dish pass pe thi — commit merge ho gaya, pipeline chal raha tha — lekin plate customer tak nahi paunchi, kyoki deployment step silently fail hui aur koi nahi check kiya. commit release nahi tha. runtime — woh waiter jo actual mein plate carry karta hai — commit ke das ghante pehle built hua dish serve kar raha tha, woh nahi jo abhi prepare hua tha.

aur way back dono duniya mein wahi hai. rollback plan nahi wala restaurant kitchen woh aisa rahta hai jisme pichhli recipe throw di gayi hai — agar new dish se inedible ho jaye to aap wapas nahi ja sakte. discipline ye hai ki pichhli recipe ko verified aur present rakho *pehle* new serve karne se. ye hai ki "way back before way forward establish" ka matlab hai: rollback target ko naam do, verify karo, registry mein present hai, kyoki aapko uski zaroorat waqt woh waqt hai jab aap ye jaanne ke liye padha karte hain ki woh survive hua tha ya nahi.

to: deploy environment mein artefact rakhna hai. release users ko affect hone dena hai. feature flag woh mechanism hai jo unhe separate karta hai — dish pass pe hai (deployed) lekin waiter ko nahi serve karna chahiye (not released). flag ke paas default, owner aur removal date hona chahiye, kyoki warna aapke paas aise kitchen mein half-served dishes reh jayenge jinhe koi bhi yaad nahi rakhta.

---

## वैकल्पिक 2: examples

> **trigger:** "woh rollback ka real example dikha sakte ho jise target exist nahi tha jisse fail hua?"
> **purpose:** production mein release aur rollback failures ke concrete examples.
> **duration:** ~2 min

release aur rollback failures ke tee examples hain, aur har ek kya sikhata hai.

**example 1: woh rollback target jo drift ho gayi thi.** ek platform mein ek release tha jo regression layi. on-call engineer runbook ke saath chal raha tha aur rollback target ke roop mein "previous release" ko naam diya. registry ne use prune kiya tha — release outage window ke dauran do baar superseded ho gayi thi, aur runbook mein naam diya hua version ab exist nahi karta tha. engineer ne ek aisi still-present artefact dhundne mein nobeeh minute lagaye jise functionally equivalent tha, jab users broken release pe rahe the. lesson: woh rollback plan jo ab present nahi wale release ko refer karta hai woh plan nahi hai; check sasti hai — reference ko resolve karo, aaj, aur har release se pehle dobara.

**example 2: woh gate jo missing data pe pass return hui.** ek quality gate evaluation set chali, lekin eval data silently fail ho gayi load — ek fixture path galat tha. gate pass report kiya, kyoki failure ka absence ek failure nahi tha code mein. release evaluate nahi hua system ship kiya gaya. tee din baad, ek real user gate catch kar lega defect hit hua. lesson: ek aisa gate jo evaluate nahi kar saka woh invalid return karega, kabhi bhi pass nahi — evaluate nahi hua release passing release nahi hai, aur fail-closed rule wahi hai jo authorization aur spending ke liye establish hui thi.

**example 3: woh destructive migration jo ek hi release mein tha.** ek team ne ek new column add kiya, purana rename kiya, aur purana drop kiya — sab ek hi release mein. old column ko use karta hua code same release mein update kiya gaya. jab release regressed hua, team ne rollback kiya, lekin rollback dropped column restore kar dega jo new code ko break kar dega, ya new column ke saath purana code ko nothing pointing rehne dega. release rollback nahi kiya ja saka. lesson: woh destructive migration jo column use chhodne wale code ke saath ek hi release mein ek rollback nahi kiye ja sakne wala release dega — migrations do releases mein expand-then-contract ke roop mein sequenced honi chahiye.

teenon mein pattern: failure missing tool ya bad threshold nahi tha. woh ek aisa release process tha jo way back ko real nahi banaya — drift target, aisa gate jo kuch nahi pe pass hua, migration jo apne peechhe darwaza band kiya — aur har ek aise waqt par paya gaya jab team ko usi cheez ki zaroorat thi jo unhone assume ki thi ki exist karta hai.

---

## branching points का सारांश

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "deployment aur release ka farak kya hai? ek hi shabd ke roop mein use karte suna hai." | Opening ke baad — "release ek identity hai, event nahi" se pehle | alt 1: analogy |
| 2 | "woh rollback ka real example dikha sakte ho jise target exist nahi tha jisse fail hua?" | "exception path gate ka hissa hai" ke baad — "deploy release nahi hai" se pehle | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
