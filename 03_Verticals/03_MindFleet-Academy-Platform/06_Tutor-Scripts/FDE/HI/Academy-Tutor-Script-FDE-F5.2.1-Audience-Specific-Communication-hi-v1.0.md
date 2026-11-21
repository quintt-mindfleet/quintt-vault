---
title: FDE-F5.2.1 — Audience-Specific Communication — टीचर स्क्रिप्ट (हिंदी)
lesson_id: FDE-F5.2.1
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 1
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 11, Lesson 1
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.2.1_Audience-Specific-Communication.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# टीचर स्क्रिप्ट — FDE-F5.2.1: audience-specific communication

> **यह स्क्रिप्ट क्या करता है:** Voice tutor teaching FDE Strand F5, Unit 11, Lesson 1 — audience-specific communication सिखाता है। बातचीत के one-on-one teaching style। explanation, connection, code से material real लगने लगता है।
>
> **कैसे उपयोग:** Main script पहले teaching है। Alternatives branching points पर trigger होते हैं, जब छात्र को अलग angle चाहिए। Code examples सभी भाषा संस्करणों में अंग्रेज़ी में हैं।

---

## MAIN SCRIPT

### शुरुआत — एक slide, तीन अलग-अलग briefings

एक single status slide एक week में तीन rooms में shown किया जाता है। Yah कhti hai: *Core loop working end to end real data पर। Reporting में two known gaps। Pilot team के लिए ready।*

**Sponsor "ready" सुनता है।** Woh date के लिए wait कर रहा है। Woh word board conversation में repeat करता है, reporting के sentence के बिना, क्योंकि reporting के sentence date की तरह sounded नहीं।

**Operator "it will replace the thing I do" सुनता है।** Kisi ne yeh nahi kaha। Lekin "core loop working" room me jisme operator present nahi tha, manager ke medi mt shortened relay, redundancy के बारे में rumour बन jata hai — aur onboarding के दौरान operator cooperation quietly बदल jati hai।

**Engineer "two known gaps, aur pilot soon hai" sunta hai.** Woh assume karti hai ki gaps scheduled hain। Woh scheduled nahi hain; yeh discovered hain, listed hain, aur ab kisi ke plan me nahi hain, kyunki slide ne ek state describe kiya aur commitment nahi।

Slide par kisi bhi sentence mein false nahi tha। Har audience use aage badhaya uske jaruri sunne ke liye, aur teenon completions incompatible the। Reconciliation, jab aayi, truth ke baare mein argument nahi thi — sabhi ne slide par abhi tak agree kiya tha — lekin teenon alag expectations ke baare mein thi jo absence me hardened ho gai thi jiske liye kisi ne likha tha person ko jo unhe hold kar raha tha।

> **Failure mode kisi ek audience ko lying nahi hai। Yeh hai ek audience ko ek sachai batana uske roop mein jo dusre audience dispute karega, aur teeno rooms me bina record ke karna।**

[BRANCH: "communication mein truth btane aur lie btane mein difference kya hai?"]
→ Alternative 1: Analogy

### चारे audiences, aur harek puchta hai question

Har audience "what does this mean for me" version puchta hai, aur roop itna alag hai ki ek single message ek ka answer dega aur teenon ko mislead karega:

| Audience | Woh question puchta hai sach mein | Woh kya answer dega |
|---|---|---|
| **Sponsor** — money aur risk hold karta hai | Kya alag hoga, kab tak, aur kya rok sakta hai | Measured pain, bounded change, outcome criterion, named risks |
| **Operator** — work karta hai | Meri din me kya badalega, aur jab wrong ho to kya hoga | Apne tasks ka before-and-after, exceptions, kinhe call karna hai |
| **Engineer** — build aur run karta hai | Kya true hona chahiye, kya unverified hai, kya break hoga | Contracts, invariants, unverified list, rollback |
| **Risk ya compliance** — obligation hold karta hai | Kaunsa data, kis instrument ke under, kya evidence ke saath | Data map, instrument, control, record |

Sponsor question outcomes aur confidence के बारे mein hai। Operator apne din ke baare mein hai, aur ashcharya hai ki ek new system ki briefing operator Tuesday kabhi describe nahi karti — sirf system features। Engineer jo true hai woh ke baare mein hai। Compliance question kya dena hai, kiske liye, kis authority ke under hai।

Sponsor ke liye message — outcome, date, risk — operator ko apni future employment ke baare mein statement ke roop me aur engineer ko ek aise promise ke roop me sunayi deta hai jo unhe nahi kiya tha। Engineer ke liye message — contracts aur caveats — sponsor ko yeh sunayi deta hai ki yeh ready nahi hai।

### Ek fact set, chaar framings

Professional roop chaar alag stories nahi hain। Yeh hai **ek fact set, stated once, aur uske chaar selections** — har selection true hai, har selection uske audience ke liye complete hai, koi bhi doosron se contradict nahi karta:

| Fact set ka element | Sponsor selection | Operator selection | Engineer selection |
|---|---|---|---|
| Measured pain | Number, aur woh month me kya cost karta hai | Task jisme woh hota hai | Process step aur uska data source |
| Bounded change | Pilot kya karega aur kya nahi karega | Woh kya alag karega, kab se | Delta, dependencies ke saath |
| Kya verified hai | Woh evidence jo hai | Woh kya rely kar sakte hain | Woh test jise produce kiya |
| Kya verified nahi hai | Risk, consequence terms me | "Agar yeh hota hai to yeh karo aur kisi se call karo" | Unverified list, uske check jo close karega |
| Kya aage hai | Woh decision jiske liye pucha ja raha hai | Unki training ka date | Next milestone aur uska gate |

"Kya verified nahi hai" row wahi hai jo briefing ko pitch se alag karta hai। Yeh teenon columns me appear karta hai, har ek audience consequence language me phrase kiya gaya — aur yeh vastav mein yeh hai jo doosron rows ko credible banata hai।

### consulting communication ke teen sins

| Sin | Uska roop | Yeh fatal kyu hai |
|---|---|---|
| **Omni-message** | Ek document write kiya sabko satisfy karne ke liye | Yeh dense hai, nahi padha jata, aur kisi ke actual question ka answer nahi deta |
| **Compatible lie** | Har room ke liye alag emphasis | Rooms akhir mein notes compare karte hain, aur comparison unrecoverable hai |
| **Caveat flood** | Har statement equal hedged | Sabko hedge karna batata hai ki kuch bhi pata nahi, unki bhi including jo hai |

Doosra woh hai jo careers destroy karta hai, aur yeh usually intended nahi hota। Yeh uthta hai kyunki har audience question moment me important lagta hai। Remedy structural hai: **fact set pehle write karo, jab tak nahi pata ki tum kaun briefing kar rahe ho**, aur phir select karo। Ek speaker jise fact set prepare kiya hai woh accidentally room mein chauthav version invent nahi kar sakta, kyunki unke dimag mein koi aisi cheez nahi hai jo page par nahi hai।

### numbers different rooms mein differently behave karte hain

Ek number different freight carry karta hai kisne suna hai, aur professional deliberately roop choose karta hai:

| Same fact | Sponsor | Operator | Engineer |
|---|---|---|---|
| Reconciliation month mein two person-days leti hai | "Two person-days a month, har month, hamesha" | "Month-end close ke do din pehle" | "Two person-days, measured three cycles across, ledger export se" |
| System 100 requests per minute handle karta hai | "Yeh expected load ke under hold karta hai" | "Yeh fast rehta hai jab bhi sabhi uspe hain" | "100 per minute bounded, measured, derived nahi" |
| Ek path unverified hai | "Ek open item hai, yeh cost dega agar yeh bite karta hai" | "Agar grants fail ho, yeh re-run karo aur call karo" | "Idempotency unverified; check X hai" |

Note ki engineer version wahi hai jo technical challenge survive karega, aur isliye yeh pehle write karni hai। **Most sceptical audience ke liye draft karo aur select down karo** Sponsor ke liye draft karke upward inflate karna claim banana hai jo engineer ko finally puchne par kisi se defend nahi ho sakta।

### Cross-Audience Test

Ek test yeh nearly sab catch karta hai, aur yeh cheap hai:

> **Kisi ek audience ko koi statement nahi karni jise aap doosron ke samne read aloud hone se mana nahi karoge.**

Yeh honesty ke abstract rule nahi hai Yeh ek specific failure ka rule hai: woh sentence jo ek room mein defensible hai aur doosre mein indefensible। "Pilot-ready" sponsor ke liye defensible hai jo uska matlab janta hai aur engineer ke liye indefensible hai jo janta hai kaunsa paths unverified hain। "Two known gaps" build stand-up mein defensible hai aur board meeting mein indefensible hai "scheduled" word ke bina.

Test ka practical roop ek single document hai — **fact set** — jo teenon audience dekh chuke hain, kam se kam summary mein, aur jo har briefing demonstrably ek selection hai Phir test checkable ban jata hai: kisi bhi room mein koi bhi statement jo fact set traceable nahi hai, woh new information hai, isliye woh fact set me jayega, ya woh invention hai.

Yeh test kya nahi require karta: yeh har ek ko har chiz nahi batana require karta hai। Sponsor ko retry policy ki jarurat nahi hai Test consistency hai, completeness nahi:

| Permitted | Permitted nahi |
|---|---|
| Har audience ke liye facts ka subset select karna | Fact set contradict karne wali emphasis jorrna |
| Har audience consequence language me translate karna | Stronger claim me translate karna |
| Audience irrelevant detail omit karna | Ask weaken karne ke liye unverified list omit karna |
| "Mujhe yahan yeh number nahi hai, aur main use send karunga" kehna | Room mein estimate dena aur estimate ko fact ke roop me circulate hone dena |

Chauta row woh hai practice karna worth hai. Meeting mein offer kiya gaya estimate, speaker mouth se bahar nikalne par woh status hasil karta hai jo uske paas nahi tha. Professional move hai number *aur* uska status ek hi saans me dena: "roughly a day, aur yeh ek estimate hai ek observation se, measurement nahi."

### chaar labels travel karte hain

F5.1.1 ke labels — FACT, READING, HYPOTHESIS, DECISION — discovery ka artefact nahi hain Yeh communication instrument hain, aur discipline yeh hai ki **labels claim ke saath wherever ho travel karte hain:**

| Label | Sponsor briefing mein | Operator note mein | Engineer ticket mein |
|---|---|---|---|
| FACT | "Measured: two person-days a month" | "Close ke do din pehle, aise abhi" | "Three cycles measured; source: ledger export" |
| READING | "We yeh approval threshold ke roop me read karte hain, yeh kyun hai yahan" | "Shayad approval step jise cause karta hai" | "Three interviews se inferred; instrumented nahi" |
| HYPOTHESIS | "Our view, unconfirmed: batch unnecessary hai" | "Shayad yeh jayega; abhi establish nahi hua" | "Hypothesis; check hai one week of timestamps" |
| DECISION | "We pilot one territory karne ka decision liya hai" | "Aap ek territory ke liye yeh karoge" | "Decided; scope fixed ek territory me, yeh schema" |

Claim jo sponsor tak uske label ke bina aata hai woh fact ke roop me repeat kiya jayega. Yeh sponsor error nahi hai; yeh briefer error hai, kyunki label woh hissa tha jo claim honest banata tha aur woh hissa tha jo fluency ke liye drop kiya gaya tha।

### "we do not know" kehna room khona bina

"we do not know" jadee rooms mein "this is not under control" ke roop me sunayi deta hai, aur reason yeh hai ki sentence boundary ke baare mein koi information carry nahi karta Yeh nahi kehta ki kya unknown hai, kya matter karta hai, kaun dhund raha hai, ya kab tak। Remedy confidence nahi hai; yeh hai **structure:**

| Weak form | Structured form |
|---|---|
| "Hum numbers ke baare mein sure nahi hain abhi" | "Pain measured hai two person-days; approval step attribution three interviews se reading hai, unconfirmed. Timestamps ka ek week yeh settle kar dega, aur yeh Monday se shuru hoga." |
| "Scale ke saath issues ho sakte hain" | "Humne measured kiya hai ek hundred requests per minute. Humne nahi measured kiya kya hota hai isse das guna, kyunki path exercised nahi hua abhi. Yeh unverified hai, unknown nahi — check exist karta hai." |
| "Their data ke saath work karega" | "Yeh ek territory se real data par run hua hai. Yeh doosre se data par nahi run hua, aur schema mein ek field alag hai jise humne handle nahi kiya." |

Teen properties structured form ko credible banati hain, aur teenon weak form mein absent hain: **boundary** (kya exactly unknown hai), **assessment** (kya matter karta hai, aur kiske liye), aur **next event** (check, aur kab)।

### unverified list credential hai, confession nahi

Ek briefer jo unverified cheezon ka short, specific list lega, har item ke saath check ke, meeting ke end par uski zyada trust kiya jayega woh ek jise kuch outstanding nahi hai claim karta hai Reason inferential hai: room mein har koi janta hai ki non-trivial delivery mein open items hote hain, isliye presenter ko koi nahi hai ya to woh work ke close nahi hai jabki pata ho, ya concealing hai.

| The list | Woh kya signal karta hai |
|---|---|
| Empty | Presenter apne system nahi janta |
| Long, undifferentiated | Kuch bhi triaged nahi hua |
| Short, itemised, har ek check aur owner ke saath | Presenter janta hai kya fail ho sakta hai aur uske watch kar raha hai |
| Short, lekin room already janta hai item missing hai | **Empty se bhi worse** — omission ab credibility event ban gayi hai |

Chauta row woh hai plan karna against. Agar known gap aapke list par nahi hai, audience conclude karega ya to tumko pata nahi hai, ya tum sochta rahe ho ki woh nahi uthayenge Dono conclusion gap se worse hain.

### date ke saath do chiz kabhi nahi karni chahiye

**Kabhi bhi date evidence support nahi karta hai conversation khatam karne ke liye dena.** Conversation end ho jata hai, date plan ban jata hai, aur plan failure ban jata hai

**Kabhi bhi date structure offer nahi karte huye refuse nahi karna.** "Mujhe date nahi de sakta" "there is no plan" ke roop me sunayi deta hai. Professional form hai: kya committed hai (milestone gate ke saath), kya nahi hai (date, kyunki yeh check pe depend karta hai jo run nahi hua), aur kya date available banega (check, duration, owner).

> **Date jise defend nahi kar sakta debt hai. Interest meeting mein diya jata hai jahan aap delay explain nahi kar sakte.**

### The one that matters

> **Woh sentence jo ek room mein defensible hai aur doosre mein indefensible hai woh whole risk hai, aur yeh almost hamesha ek aise sentence hai jo translation mein strong ho gaya.**

Hook mein kuch bhi lie nahi tha. Slide accurate thi, sponsor enthusiasm reasonable tha, manager relay ek shortening thi, aur rumour ek listener gap complete kar raha tha. Teen incompatible expectations, aur koi moment nahi jisme kisi ne decide kiya ho mislead karne ka.

Fact set write karo. Usmein select karo. Labels attached rakho. Phir teenon rooms same picture hold karte hain different resolutions me, jo communication ke liye hai.

### Closing — F5.2.2 ke pehle socho

Teen questions:

1. Chaar audiences, chaar alag questions. Woh chaar questions kya hain, aur single message ek ka answer deta hai aur teenon ko mislead karta hai kyun?
2. Professional form "one fact set, four selections" hai. Fact set pehle write karna room mein chauthav version invent nahi hone se kyun rokta hai?
3. Cross-audience test strengthening prohibit karta hai. Yeh kya permit karta hai, aur consistency completeness nahi hai kyun?

**Next: F5.2.2 — Scope, Objections and Change Control,** commitment expand karne ki request se milta hai, ek objection jo sahi ho sakta hai, aur ek change jo accommodation nahi decision ki jarurat hai.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "communication mein truth btana aur lie btana mein difference kya hai?"
> **Purpose:** restaurant analogy उपयोग truth vs lie communication explain karta hai.
> **duration:** ~2 min

Ek restaurant mein socho. Tum teenon logo ke saath restaurant jate ho. Tumhare paas ek menu hai. Har vyakti use differently read karta hai.

**Sponsor — tumhara investor — "open for business" sunta hai.** Woh date chahta hai: "Mujhe kab khana kha sakta hoon?" Woh "open for business" investor meeting mein repeat karta hai, kitchen partially staffed ke sentence ke bina. Kyun? Kyunki "kitchen partially staffed" date ki tarah sound nahi karta. Yeh delay ki tarah sound karta hai.

**Operator — waiter — "yeh restaurant waitstaff replace karta hai" sunta hai.** Kisi ne yeh nahi kaha. Lekin "open for business" room me jisme waiter present nahi tha, manager ke medi mt shortened relay, redundancy ke baare mein rumour ban jata hai — aur onboarding ke doran waiter cooperation quietly badal jati hai. Waiter other jobs ke liye apply karta hai.

**Engineer — chef — "kitchen mein two known gaps hain, aur opening soon hai" sunta hai.** Woh assume karti hai ki gaps scheduled hain — ki kisi ne missing equipment order kiya hai aur woh aane wala hai. Yeh scheduled nahi hai; yeh discovered hai, listed hai, aur ab kisi ke plan me nahi hai.

Menu par kisi bhi sentence mein false nahi tha. Har vyakti use aage badhaya uske jaruri sunne ke liye, aur teenon completions incompatible the. Reconciliation — jab aayi — menu ke baare mein argument nahi thi. Sabhi ne menu par abhi tak agree kiya tha. Yeh teenon alag expectations ke baare mein argument thi jo absence me hardened ho gai thi jiske liye kisi ne likha tha person ko jo unhe hold kar raha tha.

ab yahan mukhya baat hai: **failure mode kisi ek audience ko lying nahi hai.** Tumne lie nahi kaha. Menu accurate thi. **Failure mode hai ek audience ko ek sachai batana uske roop mein jo doosre audience dispute karega, aur teenon rooms mein bina record ke karna.** "Open for business" investor ke liye defensible hai jo menu janta hai aur chef ke liye indefensible hai jo janta hai ki kitchen partially staffed hai. "Two known gaps" kitchen stand-up mein defensible hai aur investor meeting mein indefensible hai "scheduled" word ke bina.

Aur consulting communication ke teen sins communication teen tarikon se break karta hai: **omni-message** (ek menu sabko satisfy karne ke liye likha — dense, nahi padha, kisi ke actual question ka answer nahi deta); **compatible lie** (har room ke liye alag emphasis — rooms akhir mein notes compare karte hain, aur comparison unrecoverable hai); aur **caveat flood** (har statement equal hedged — sabko hedge karna batata hai ki kuch bhi pata nahi, unki bhi including jo hai).

Remedy structural hai: **fact set pehle write karo, jab tak nahi pata ki tum kaun briefing kar rahe ho.** Phir select karo. Ek speaker jise fact set prepare kiya hai woh accidentally room mein chauthav version invent nahi kar sakta, kyunki unke dimag mein koi aisi cheez nahi hai jo page par nahi hai.

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "fact set chaar selections ke saath real example dikha sakte hain?
> **purpose:** audience-specific communication practice mein concrete examples.
> **duration:** ~2 min

Yeh hai chaar ek fact set chaar selections produce karta hai, aur har ek kya sikhata hai.

**Example 1: throttling setting jo capacity limit ke roop me read kiya gaya.** Platform team measured ki system 100 requests per minute handle karta hai. Woh sponsor ko us number ka report kiya, jo capacity limit ke roop me read kiya — "yeh 100 per minute hold karta hai, aur yeh hi sabkuch kar sakta hai." Lekin 100 throttling setting tha, measured capacity nahi. Jab same number engineer ko measurement ke saath report kiya gaya — "bounded at 100 per minute, measured, derived nahi" — engineer janta tha ki yeh configuration choice hai jo change ho sakta hai, physical limit nahi. Lesson: **numbers different rooms mein differently behave karte hain.** Woh number jo measurement carry karta hai technical challenge survive karta hai; woh number uske bina setting ho to capacity limit ke roop me read hota hai. Har waqt number *aur* uska status dena.

**Example 2: operator Tuesday.** Delivery team ek new system length mein brief kiya — features, architecture, contracts, invariants. Operator pucha, "Jab main visit record karne ki koshish karta hoon aur system down hai to kya hota hai?" Briefer ko koi answer nahi tha. Kisi ne operator Tuesday describe nahi kiya tha. Fact set mein operator ke liye ek row tha: "meri din me kya badalega, aur jab wrong ho to kya hoga." Lekin briefing yeh omit kiya tha, kyunki briefing engineer ke liye aimed tha. Operator cooperation during onboarding quietly badal gayi. Lesson: **operator question apne din ke baare mein hai, system features ke baare mein nahi.** Ek briefing jo operator Tuesday kabhi describe nahi karti woh galat question ka answer degi.

**Example 3: unverified list jo credential ban gaya.** Team sponsor ke saath unverified cheezon ka short, itemised list gaya — har item check aur owner ke saath. Sponsor baad mein bola, "Main us team se zyada trust karta tha, kyunki woh wahi the jo jante the ki kya fail ho sakta hai." Doosra team sponsor ke saath lambe, undifferentiated list gaya, aur sponsor conclude kiya ki kuch bhi triaged nahi hua tha. Lesson: **unverified list credential hai, confession nahi.** Ek short, itemised list — har item check ke saath — signal karta hai ki presenter janta hai kya fail ho sakta hai aur uske watch kar raha hai. Empty list signal karta hai ki presenter apne system nahi janta. Aur list missing item room already janta hai woh empty se bhi worse hai — omission credibility event ban jati hai.

Teenon mein pattern: failure mode lying nahi hai. Ek audience ko ek sachai batana uske roop mein jo doosre audience dispute karega. Fix structural hai — **fact set pehle write karo, usmein select karo, labels attached rakho.** Phir teenon rooms same picture hold karte hain different resolutions mein.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script mein sthan | Alternative |
|---|---|---|---|
| 1 | "communication mein truth btana aur lie btana mein difference kya hai?" | Opening ke baad — "chaare audiences, aur harek puchta hai question" se pehle | Alt 1: Analogy |
| 2 | "fact set chaar selections ke saath real example dikha sakte hain?" | "numbers different rooms mein differently behave karte hain" ke baad — "cross-audience test" se pehle | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
