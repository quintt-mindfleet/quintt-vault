---
title: FDE-F3.2.1 — Boundaries and Deployment Shape — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F3.2.1
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 4
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 7, Lesson 1
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.2.1_Boundaries-and-Deployment-Shape.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F3.2.1: boundaries aur deployment shape

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F3, Unit 7, Lesson 1 — boundaries aur deployment shape padhati hai. Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है.
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है. वैकल्पिक स्คริप्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए. कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं.

---

## मुख्य स्คริप्ट

### शुरुवात — ek box lekhi "Cloud"

ek solutions architect ek design enterprise customer ke liye present karta hai. yeh clean hai: ek API, ek model gateway, ek vector store, ek database, ek object store. unke beech arrows hain — sab horizontal, sab symmetric. customer ke security lead use thoda time tak dekhta hai, aur ek sawaal poochta hai.

*vector store kaunse region mein hai?*

architect jawab deta hai. aur jawab — ek hi word — design ko consideration se hata deta hai, kyunki embedding store customer ke internal handbook ka chunked text hold karta hai, aur customer ke counsel ne yeh rule kiya hai ki handbook ka content India ke baahar process nahi ho sakta. diagram mein kuch bhi galat nahi tha. usmein kuch bhi false nahi tha. woh simply woh ek cheez nahi boli jis par deal chali thi.

architect agle week us constraint ko surround karke re-architect karta hai, jo meeting se pehle known tha, aur jo afternoon ka cost karta tha agar yeh drawing pe hota.

us week mein do lessons chhup gai. pehla: ek deployment diagram components ki picture nahi hai. yeh jurisdiction, failure aur cost ke baare mein statement hai. region, tenancy model, managed vs owned — yeh architecture ke operational footnotes nahi hain. yeh architecture ki properties hain, aur yeh properties hain jispe baad mein change karna sabse expensive hai. doosra: boundary free nahi hai. diagram mein har line contract, deploy, credential, monitor aur runbook thi. architect paanch boxes kheecha kyunki paanch boxes modern system lag rahe the. koi nahi pooch raha tha ki chautha aur paanchwa ka kya cost hai.

[BRANCH: "kya main kabhi monolith chun sakta hoon? Sab kuch jo main padhta hoon microservices modern jawab batate hain."]
→ वैकल्पिक 1: analogy

### boundary ka kaam kya hai

do parts ke beech ek boundary — module seam, process split, network hop — exactly chaar cheez leta hai. Kuch aur nahi.

| Force | boundary aapko yeh dilayi | visible kya ban ke |
|---|---|---|
| **Independent change** | dusre side ko bina deploy liye ek side ship karna | release cadence |
| **Independent scaling** | capacity unhi part mein add karna jon chahiye | cost curve shape |
| **Independent failure** | fault contain karna taki woh baaki system ko gira nahi sakta | blast radius |
| **Independent ownership** | team ko ek cheez dena jon woh end-to-end own kar sake | team structure |

agar proposed boundary mein chaaro apply nahi karte, toh boundary ek cost hai return nahi. aur cost chota ya one-off nahi hai: ek versioned contract jo hamesha maintain karna hai, ek deploy jo sequence aur rollback karna hai, ek credential aur trust decision, ek network hop jo timeout ya fail ho sakta hai, monitor, alert, runbook, aur doosri side ke data ke disagree karne ke liye jagah.

2026 mein correct default aaj bhi enforced internal seams wala modular monolith hai — aur "should this be a service?" ke sawaal ka correct jawab hai "prove karo ki chaaro forces mein koi ek apply karta hai, aur dikhao aap kaunsa cost accept kar rahe ho."

### woh decomposition criterion jo survive kare

1972 ka argument aaj bhi hold karta hai: decompose karo woh chiz ke aadhar par jo change ho sakta hai, aur use ek interface ke peeche chhodo. Not by what the code does, not by noun, not by layer. Yeh ek service boundary test deta hai jo fashion se bada hai:

> **Boundary isi jagah lakhi jab doosre side pe change ka rate differ karta hai.**

ek pricing engine jo mahine mein change hota hai aur ek content pipeline jo quarterly change hota hai, alag ho sakte hain — kyunki woh different nouns hain nahi, kyunki unko coupling karna har pricing tweak ko pipeline release se niptata hai. do cheez jo hamesha saath change hoti hain, together belong karti hain, chahe woh kitni different dikhe.

| Shape | enforced seams | change ka cost | failure domain | Right when |
|---|---|---|---|---|
| **Monolith** | koi nahi, sirf discipline | whole deploy | whole system | ek team, ek change ka rate, early |
| **Modular monolith** | module boundaries, CI mein checked | whole deploy, localised blast | whole system | multiple rates of change, ek deployable |
| **Services** | network + contract | localised deploy | per service | chaaro forces genuine roop mein present |

middle row woh hai jisme jaadatar teams rehna chahiye aur jaadatar teams skip karte hain, kyunki yeh module boundaries enforce karne ka unglamorous kaam chahiye — import linters, CI mein dependency rules, ek rule ki module A module B ki tables mein reach nahi kar sakta. yeh enforcement hi poora value hai. ek "modular monolith" jisme modules freely import karte hain, woh ek monolith hai jo lafz pe coat pehna hua hai.

### distributed-data tax

ek consequence ko apna paragraph chahiye, kyunki yeh surprise mein aata hai. Jaise hi aap ek transaction ko do boundaries mein split karte ho, aap database ki atomicity lose kar dete ho aur use haath se replace karna padta hai — sagas, compensations, outboxes, reconciliation jobs. ek distributed system ek system hai jisme woh component ka failure jo aapne kabhi nahi suna tha, aapki ek feature ko break kar sakta hai. uske liye accept karne se pehle, boundary ko kuch buy karna chahiye jo uske worth hai — aur honest accounting usually batati hai ki ek ya do well-placed boundaries jaadatar value le aate hain, jabki chautha aur paanchwa fail modes dalte hain aur koi capability nahi.

### deployment shape aur region decision

"Deployment" ek hi act lagta hai. yeh decisions ka bundle hai, aur har ek ka ek architectural consequence hai:

| Decision | options | choice ka consequence |
|---|---|---|
| **Where** | region, on-premise, customer VPC, edge | jurisdiction, latency, kaunsa control aap kar sakte hain aur nahi |
| **Tenancy** | shared schema, schema-per-tenant, database-per-tenant, instance-per-tenant | isolation strength, per-customer cost, migration complexity |
| **Statefulness** | stateless processes, ya state machine pe bound | aap horizontally scale kar sakte hain ya nahi, restart ka kaam kho deta hai ya nahi |
| **Ownership** | managed service, ya self-hosted | kaun paged hota hai, kaun patch karta hai, kaunsa inspect kar sakte hain |
| **Environment** | local, staging, production — aur yeh kaise differ karte hain | staging production predict karta hai ya nahi |

har row ek decision hai jo kisi ne baad mein reverse karna chahiye, aur reversal ka cost bahut vary karta hai. region data jaane ke baad nearly immovable hai. tenancy badhane ke liye baad mein very expensive hai.

Region ek compliance decision hai, deploy time pe frozen. data classes routing obligations lekar aati hain — payment system data sirf India mein stored, personal data negative-list regime ke under transfer. yeh obligations code mein nahi dikhte. yeh *kahan deploy karte hain* mein dikhte hain, aur yeh satisfy ya violate hoti hai ek resource provisioned hone ke samay.

do consequences follow karti hain, aur dono engineering practices hain. region har diagram pe required field hai, footnote nahi — ek design jo har data-holding component ka region nahi batati woh reviewable nahi hai. aur region flag ek legal artefact hai jo config file mein rehne waala hai: yeh kisi bhi deploy rights wale ne, second mein, bina kisi fail karte test ke, change kar sakta hai. yeh combination — high consequence, low friction — check cheap banata hai: declare kiya hua region assert karo per-data-class allowlist ke against CI mein, aur mismatch pe build fail karo.

> **Jo residency requirement sirf design document mein rehti hai, woh requirement hai jo ek one-line config change violate kar sakta hai.**

### gateway pattern aur statelessness

jaadatar AI systems model calls ko application code se providers ko call karne se ek single outbound gateway se route karti hain. yeh egress centralise karta hai — har model call ek point pass hoti hai, toh cost, latency aur volume measurable ho sakte hain. yeh provider swappable banata hai — application ek capability naam batati hai; gateway use resolve karta hai provider aur region tak. yeh residency enforceable banata hai — gateway woh jagah hai jahan provider ka region decide hota hai, aur isi liye yahan obligation either meet ya break hoti hai. aur yeh failure share karta hai — ek gateway ek blast radius hai; uska outage har feature ka outage hai.

pichla row honest cost hai. ek centralised gateway compliance ka ek point hai aur failure ka ek point hai, aur yeh dono ek hi design decision hai do sides se dekhi hui. gateway ko uski apni degradation plan chahiye — fallback provider, circuit breaker, ek stated behaviour jab koi provider reachable nahi hai — kyunki uski unavailable hona partial degradation nahi hai, woh total hai kisi bhi model-dependent cheez ke liye.

design mein dalne wala cheapest resilience property aur retrofit karne wala most expensive hai: statelessness — process mein koi session nahi hai, koi upload in progress nahi hai, koi queue nahi hai jo restart khatm kar de. isse, scaling replication hota hai, deploys safe hote hain, aur machine ka death ek inconvenience hai. jahaan state exist karna chahiye, uska naam batao aur jagah do — ek database, ek object store, ek queue. State aisi jagah rehti hai jo process se survive kare, aur process har waqt bina notice ke replaceable hona chahiye.

### blast radius aur availability ka cost

do designs ke paas identical boxes ho sakte hain aur very different failure behaviour, kyunki ek property par depend karta hai jo koi box nahi hai: jab yeh part stop kaam karta hai toh kaun aur cheej kaam karna band kar deta hai. ek retrieval store jo unavailable hai, assistant ko explicit "main source nahi check kar sakta" ke saath jawab dena chahiye — agar woh instead generate answers karta hai, ungrounded, toh yeh failure hai jise engineering against karna chahiye. design obligation har dependency ke liye wahi hai: har dependency ko uske absent mein stated behaviour chahiye, aur behaviour user tak visible hona chahiye sirf logs tak nahi.

availability specific, purchasable units mein bought hoti hai:

| claim | chahiye | cost karta hai |
|---|---|---|
| ek process death se survive | load balancer ke peeche, adhik instance | double compute; shared state; session handling |
| ek zone failure se survive | independent zones mein replicas | cross-zone latency; more moving parts |
| ek region failure se survive | regions mein replicated data | **residency obligation violate ho sakti hai** — conflict jo chapter hamesha wapas aati hai |
| ek bad deploy se survive | staged rollout, health checks, automatic rollback | discipline, tooling, aur tested rollback |

teesra row joke nahi hai. India-only data wala system ke liye multi-region replication resilience feature nahi hai; yeh compliance incident hai ek uptime justification attached. jab resilience aur residency conflict kare, toh residency jeeti hai, aur resilience ka jawab ek standby hai jo jurisdiction ke andar bhi rehta hai.

> **Kabhi bhi unavailable dependency ko confident answer nahi dena chahiye.**

failure worth engineering against woh nahi hai outage. woh hai outage jo system papers over karta hai — ek retrieval store jo timeout karta hai aur generator jo parametric memory se answers deta hai, fluently aur wrongly, bina kisi indication ki grounding consult hua tha.

[BRANCH: "kya aap ek real example dikha sakte hain region ke karan deployment decision galat hone ka?"]
→ वैकल्पिक 2: examples

### woh jo important hai

> **diagram ek promise hai kya sab kahan chalta hai, aur kahan chalta hai ek legal sawaal hai operational se pehle.**

hook ke architect ko kisi component ke baare mein galat nahi tha. design fail hua kyunki ek unstated field woh decision le rahi thi jo customer sabse jaada care karta tha — aur field batane mein cheap thi aur add karne mein expensive thi.

har architecture review isliye style discuss karne se pehle do sawaalon ka jawab dena chahiye: kaunsa data har boundary cross karta hai, aur woh kaunse region mein aake rest karta hai. F3.1.1 se aapne yeh integration ke liye poochna sikha tha. yeh chapter aapko apne system ke liye poochne sikhayi hai — jahaan aap kisi doosre ke compliance posture tak nahi appeal kar sakte, kyunki yeh aapka khud ka hai.

### closing — lesson 2 se pehle kya sochna hai

teen sawaal:

1. boundary justify karne wali chaar forces ka naam batao. kyun default modular monolith hai?
2. woh decomposition criterion kya hai jo survive kare, aur kyun yeh noun ya layer se decompose karne se better hai?
3. kyun India-only data ke liye multi-region replication compliance incident hai, resilience feature nahi?

lesson 2 — cloud landing zones aur containers — se pehle: aapne decide kar liya hai kaunsa separate hai aur har part kaunse region mein rest karta hai. agla hai provisioning substrate jo us topology ke neeche hai — ek workload woh environment mein land karta hai jo uske liye available hai, aur woh kya reach kar sakta hai.

---

## वैकल्पिक 1: analogy

> **trigger:** "kya main kabhi monolith chun sakta hoon? Sab kuch jo main padhta hoon microservices modern jawab batate hain."
> **purpose:** city analogy se monolith ya modular monolith ka sahi shape kaise choose kare.
> **duration:** ~2 min

ise is tarah sochiye. ek monolith ek bada building ki tarah hai jahan sab kaam karte hain — ek kitchen, ek heating system, ek entrance. ek microservices architecture ek small city ki tarah hai separate buildings ka, har ek ke apni utilities hain, roads aur delivery vans se judiya hui.

city better lagti hai, right? separate buildings ka matlab aap ek ko renovate kar sakte hain bina doosron ko disturb kiye. aap power add kar sakte hain us building mein jo chahiye. agar ek building mein aag lag jaye toh woh poori city ko jala nahi deta. yehi hai chaar forces: independent change, independent scaling, independent failure, independent ownership.

lekin yahan cost hai jo koi brochure mein nahi dalta. city mein, har delivery van ko road dhundna padta hai, har road ka ek traffic rule hai, har rule ek contract hai jo maintain karna hai. agar power company apni rates change karti hai, toh bees buildings ko batana padta hai. agar warehouse tak raasta band ho toh shop ko stock nahi milta. aur agar do buildings ke beech money move karna hai — ek shared transaction — toh koi ek vault nahi hai jise dono trust karte hain; aapko ek courier system build karna padega receipts aur confirmations aur undo ka kaam. yehi hai distributed-data tax: aapne ek simple system ko chhod kar paanch complex system aur ek coordination problem le liya jo pehle nahi tha.

toh jab monolith sahi hai? jab ek team ek cheez build kar rahi hai jo ek rate par change hoti hai. jab chaaro forces genuine roop mein apply nahi karti, toh city modern nahi hai — yeh ek maintenance bill hai ek skyline ke saath. isiliye honest default jaadatar teams ke liye modular monolith hai: ek building, lekin departments ke beech firewalls, toh aapko thodi separation milti hai roads aur vans ka cost nahi dena padta. aap city mein tabhi jaate ho jab aap bata sakte ho ki chaaro forces mein kaunsa actually aapko biting kar raha hai, aur woh new coordination problems ka kya cost hai.

---

## वैकल्पिक 2: examples

> **trigger:** "kya aap ek real example dikha sakte hain region ke karan deployment decision galat hone ka?"
> **purpose:** region aur residency decisions ka concrete examples production mein fail hote hue.
> **duration:** ~2 min

yahan region decisions galat hone ke teen examples hain, aur har ek kya sikhata hai.

**example 1: handbook jo country se baahar gaya.** ek mining company ne apne safety handbook pe internal assistant banaya. diagram mein vector store tha, lekin koi region nahi bata hua tha. vector store ke baahar India ke kisi region mein hosted tha. embedding store company ke internal handbook ka chunked text hold karta tha, aur company ke counsel ne rule kiya tha ki handbook ka content India ke baahar process nahi ho sakta. design procurement mein reject hua — kyunki koi component galat nahi tha, kyunki ek unstated field woh decision le rahi thi jo customer sabse jaada care karta tha. fix rewrite nahi tha; fix yeh tha ki diagram pe har data-holding component ka region batao, taki reviewer ko pata chal sake ki yeh lawful hai. lesson: ek deployment diagram jurisdiction ke baare mein statement hai, aur ek unstated region ek unanswered legal sawaal hai.

**example 2: backup jo border cross kara.** ek payment reconciliation service ne apane database ko do regions mein replicate karke configure kiya resilience ke liye. jab primary region fail hua, standby promoted hua — aur standby India ke baahar kisi region mein tha. service paanch ghante mein recover hua, aur phir compliance ko pata chala ki payment system data ne India ke baahar storage aur processing kiya tha, RBI directive ke violation mein jo payment system data ko sirf India mein store hone ki maang karta hai. India-only data ke liye multi-region replication ek compliance incident tha ek uptime justification attached. fix tha ek standby same jurisdiction ke andar, aur recovery time ko lamba accept kiya. lesson: jab resilience aur residency conflict kare, residency jeeti hai, aur resilience ka jawab jurisdiction ke andar rehna chahiye.

**example 3: config jo check nahi tha.** ek fintech company ke model gateway configure hua tha calls ko approved region mein provider tak route karne ke liye. region ek value config file mein tha, jo deploy rights wale kisi bhi vyakti ne edit kar sakta tha. ek developer, latency debugging kar raha tha, region ko faster inference wali jagah pe change kiya — India ke baahar kisi region ko. koi test fail nahi hua, koi reviewer nahi dekha, aur personal data restricted destination tak flow hone lagi. breach hafte baad audit ne pakda. fix policy statement nahi tha "please region se careful raho." yeh ek CI mein check tha: declared region assert karo per-data-class allowlist ke against, aur mismatch pe build fail karo. lesson: jo residency requirement sirf design document mein rehti hai, woh requirement hai jo ek one-line config change violate kar sakta hai.

teeno mein pattern: failure missing component ya bad technology choice nahi tha. woh ek unstated ya unenforced property thi — region, replication, ek config value — jo legal sawaal ban gayi thi jis par poora design chal raha tha.

---

## branching points का सारांश

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "kya main kabhi monolith chun sakta hoon? Sab kuch jo main padhta hoon microservices modern jawab batate hain." | Opening ke baad — "boundary ka kaam kya hai" se pehle | alt 1: analogy |
| 2 | "kya aap ek real example dikha sakte hain region ke karan deployment decision galat hone ka?" | "blast radius aur availability ka cost" ke baad — "woh jo important hai" se pehle | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
