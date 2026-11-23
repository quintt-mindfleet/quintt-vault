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
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.2.1_Audience-Specific-Communication.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# टीचर स्क्रिप्ट — F D E-F5.2.1: audience-specific communication

> **यह स्क्रिप्ट क्या करता है:** Voice tutor teaching F D E Strand F5, Unit 11, Lesson 1 — audience-specific communication सिखाता है। बातचीत के one-on-one teaching style। explanation, connection, code से material real लगने लगता है।
>
> **कैसे उपयोग:** Main script पहले teaching है। Alternatives branching points पर trigger होते हैं, जब छात्र को अलग angle चाहिए। Code examples सभी भाषा संस्करणों में अंग्रेज़ी में हैं।

---

## MAIN SCRIPT

### शुरुआत — एक slide, तीन अलग-अलग briefings

एक single status slide एक week में तीन rooms में shown किया जाता है। Yah कhti है: *Core loop working end to end real data पर। Reporting में two known gaps। Pilot team के लिए ready।*

**Sponsor "ready" सुनता है।** वह date के लिए wait कर रहा है। वह word board conversation में repeat करता है, reporting के sentence के बिना, क्योंकि reporting के sentence date की तरह sounded नहीं।

**Operator "it will replace the thing I do" सुनता है।** किसी ne यह नहीं kaha। लेकिन "core loop working" room me jisme operator present नहीं था, manager के medi mt shortened relay, redundancy के बारे में rumour बन jata है — और onboarding के दौरान operator cooperation quietly बदल jati है।

**Engineer "two known gaps, और pilot soon है" sunta है.** वह assume करती है की gaps scheduled हैं। वह scheduled नहीं हैं; यह discovered हैं, listed हैं, और अब किसी के plan me नहीं हैं, क्योंकि slide ne एक state describe किया और commitment नहीं।

Slide पर किसी भी sentence में false नहीं था। Har audience use आगे badhaya उसके jaruri sunne के लिए, और teenon completions incompatible the। Reconciliation, jab आई, truth के baare में argument नहीं थी — sabhi ne slide पर abhi तक agree किया था — लेकिन teenon alag expectations के baare में थी jo absence me hardened ho gai थी जिसके लिए किसी ne likha था person को jo उन्हें hold कर रहा था।

> **Failure mode किसी एक audience को lying नहीं है। यह है एक audience को एक sachai बताना उसके roop में jo dusre audience dispute karega, और तीनों rooms me बिना record के करना।**

[BRANCH: "communication mein truth btane aur lie btane mein difference kya hai?"]
→ Alternative 1: Analogy

### चारे audiences, aur harek puchta hai question

Har audience "what does this mean for me" version पूछता है, और roop itna alag है की एक single message एक का answer देगा और teenon को mislead karega:

| Audience | वह question पूछता है sach में | वह क्या answer देगा |
|---|---|---|
| **Sponsor** — money और risk hold करता है | क्या alag होगा, कब तक, और क्या rok सकता है | Measured pain, bounded change, outcome criterion, named risks |
| **Operator** — work करता है | मेरी din me क्या badalega, और jab wrong ho to क्या होगा | अपने tasks का before-and-after, exceptions, kinhe call करना है |
| **Engineer** — build और run करता है | क्या true होना चाहिए, क्या unverified है, क्या break होगा | Contracts, invariants, unverified list, rollback |
| **Risk ya compliance** — obligation hold करता है | कौन सा data, kis instrument के under, क्या evidence के साथ | Data map, instrument, control, record |

Sponsor question outcomes और confidence के बारे में है। Operator अपने din के baare में है, और ashcharya है की एक new system की briefing operator Tuesday kabhi describe नहीं करती — सिर्फ़ system features। Engineer jo true है वह के baare में है। Compliance question क्या देना है, किसके लिए, kis authority के under है।

Sponsor के लिए message — outcome, date, risk — operator को अपनी future employment के baare में statement के roop me और engineer को एक aise promise के roop me sunayi देता है jo उन्हें नहीं किया था। Engineer के लिए message — contracts और caveats — sponsor को यह sunayi देता है की यह ready नहीं है।

### Ek fact set, chaar framings

Professional roop चार alag stories नहीं हैं। यह है **एक fact set, stated once, और उसके चार selections** — har selection true है, har selection उसके audience के लिए complete है, कोई भी doosron से contradict नहीं करता:

| Fact set का element | Sponsor selection | Operator selection | Engineer selection |
|---|---|---|---|
| Measured pain | Number, और वह month me क्या cost करता है | Task jisme वह होता है | Process step और उसका data source |
| Bounded change | Pilot क्या karega और क्या नहीं karega | वह क्या alag karega, कब से | Delta, dependencies के साथ |
| क्या verified है | वह evidence jo है | वह क्या rely कर सकते हैं | वह test jise produce किया |
| क्या verified नहीं है | Risk, consequence terms me | "अगर यह होता है to यह करें और किसी से call करें" | Unverified list, उसके check jo close karega |
| क्या आगे है | वह decision जिसके लिए पूछा जा रहा है | उनकी training का date | Next milestone और उसका gate |

"क्या verified नहीं है" row wahi है jo briefing को pitch से alag करता है। यह teenon columns me appear करता है, har एक audience consequence language me phrase किया गया — और यह vastav में यह है jo doosron rows को credible banata है।

### consulting communication ke teen sins

| Sin | उसका roop | यह fatal kyu है |
|---|---|---|
| **Omni-message** | एक document write किया sabko satisfy करने के लिए | यह dense है, नहीं padha jata, और किसी के actual question का answer नहीं देता |
| **Compatible lie** | Har room के लिए alag emphasis | Rooms akhir में notes compare करते हैं, और comparison unrecoverable है |
| **Caveat flood** | Har statement equal hedged | Sabko hedge करना बताता है की कुछ भी pata नहीं, उनकी भी including jo है |

Doosra वह है jo careers destroy करता है, और यह usually intended नहीं होता। यह uthta है क्योंकि har audience question moment me important लगता है। Remedy structural है: **fact set पहले write करें, jab तक नहीं pata की tum कौन briefing कर रहे ho**, और phir select करें। एक speaker jise fact set prepare किया है वह accidentally room में chauthav version invent नहीं कर सकता, क्योंकि उनके dimag में कोई aisi cheez नहीं है jo page पर नहीं है।

### numbers different rooms mein differently behave karte hain

एक number different freight carry करता है kisne suna है, और professional deliberately roop choose करता है:

| Same fact | Sponsor | Operator | Engineer |
|---|---|---|---|
| Reconciliation month में two person-days लेती है | "Two person-days a month, har month, hamesha" | "Month-end close के do din पहले" | "Two person-days, measured three cycles across, ledger export से" |
| System 100 requests per minute handle करता है | "यह expected load के under hold करता है" | "यह fast rehta है jab भी sabhi uspe हैं" | "100 per minute bounded, measured, derived नहीं" |
| एक path unverified है | "एक open item है, यह cost देगा अगर यह bite करता है" | "अगर grants fail ho, यह re-run करें और call करें" | "Idempotency unverified; check X है" |

Note की engineer version wahi है jo technical challenge survive karega, और इसलिए यह पहले write karni है। **Most sceptical audience के लिए draft करें और select down करें** Sponsor के लिए draft karke upward inflate करना claim banana है jo engineer को finally पूछने पर किसी से defend नहीं ho सकता।

### Cross-Audience Test

एक test यह nearly sab catch करता है, और यह cheap है:

> **किसी एक audience को कोई statement नहीं karni jise aap doosron के samne read aloud होने से mana नहीं karoge.**

यह honesty के abstract rule नहीं है यह एक specific failure का rule है: वह sentence jo एक room में defensible है और doosre में indefensible। "Pilot-ready" sponsor के लिए defensible है jo उसका मतलब janta है और engineer के लिए indefensible है jo janta है कौन सा paths unverified हैं। "Two known gaps" build stand-up में defensible है और board meeting में indefensible है "scheduled" word के बिना।

Test का practical roop एक single document है — **fact set** — jo teenon audience dekh chuke हैं, कम से कम summary में, और jo har briefing demonstrably एक selection है Phir test checkable ban jata है: किसी भी room में कोई भी statement jo fact set traceable नहीं है, वह new information है, इसलिए वह fact set me jayega, ya वह invention है।

यह test क्या नहीं require करता: यह har एक को har chiz नहीं बताना require करता है। Sponsor को retry policy की jarurat नहीं है Test consistency है, completeness नहीं:

| Permitted | Permitted नहीं |
|---|---|
| Har audience के लिए facts का subset select करना | Fact set contradict करने वाली emphasis jorrna |
| Har audience consequence language me translate करना | Stronger claim me translate करना |
| Audience irrelevant detail omit करना | Ask weaken करने के लिए unverified list omit करना |
| "मुझे यहाँ यह number नहीं है, और main use send karunga" kehna | Room में estimate देना और estimate को fact के roop me circulate होने देना |

Chauta row वह है practice करना worth है। Meeting में offer किया गया estimate, speaker mouth से बाहर nikalne पर वह status hasil करता है jo उसके पास नहीं था। Professional move है number *और* उसका status एक ही saans me देना: "roughly a day, और यह एक estimate है एक observation से, measurement नहीं."

### chaar labels travel karte hain

F5.1.1 के labels — FACT, READING, HYPOTHESIS, DECISION — discovery का artefact नहीं हैं यह communication instrument हैं, और discipline यह है की **labels claim के साथ wherever ho travel करते हैं:**

| Label | Sponsor briefing में | Operator note में | Engineer ticket में |
|---|---|---|---|
| FACT | "Measured: two person-days a month" | "Close के do din पहले, aise abhi" | "Three cycles measured; source: ledger export" |
| READING | "We यह approval threshold के roop me read करते हैं, यह क्यों है यहाँ" | "Shayad approval step jise cause करता है" | "Three interviews से inferred; instrumented नहीं" |
| HYPOTHESIS | "Our view, unconfirmed: batch unnecessary है" | "Shayad यह jayega; abhi establish नहीं हुआ" | "Hypothesis; check है one week of timestamps" |
| DECISION | "We pilot one territory करने का decision लिया है" | "Aap एक territory के लिए यह karoge" | "Decided; scope fixed एक territory me, यह schema" |

Claim jo sponsor तक उसके label के बिना आता है वह fact के roop me repeat किया jayega. यह sponsor error नहीं है; यह briefer error है, क्योंकि label वह hissa था jo claim honest banata था और वह hissa था jo fluency के लिए drop किया गया था।

### "we do not know" kehna room khona bina

"we do not know" jadee rooms में "this is not under control" के roop me sunayi देता है, और reason यह है की sentence boundary के baare में कोई information carry नहीं करता यह नहीं kehta की क्या unknown है, क्या matter करता है, कौन dhund रहा है, ya कब तक। Remedy confidence नहीं है; यह है **structure:**

| Weak form | Structured form |
|---|---|
| "Hum numbers के baare में sure नहीं हैं abhi" | "Pain measured है two person-days; approval step attribution three interviews से reading है, unconfirmed. Timestamps का एक week यह settle कर देगा, और यह Monday से shuru होगा." |
| "Scale के साथ issues ho सकते हैं" | "Humne measured किया है एक hundred requests per minute. Humne नहीं measured किया क्या होता है इससे दस guna, क्योंकि path exercised नहीं हुआ abhi. यह unverified है, unknown नहीं — check exist करता है." |
| "Their data के साथ work karega" | "यह एक territory से real data पर run हुआ है। यह doosre से data पर नहीं run हुआ, और schema में एक field alag है jise humne handle नहीं किया." |

तीन properties structured form को credible banati हैं, और teenon weak form में absent हैं: **boundary** (क्या exactly unknown है), **assessment** (क्या matter करता है, और किसके लिए), और **next event** (check, और कब)।

### unverified list credential hai, confession nahi

एक briefer jo unverified cheezon का short, specific list लेगा, har item के साथ check के, meeting के end पर उसकी ज़्यादा trust किया jayega वह एक jise कुछ outstanding नहीं है claim करता है Reason inferential है: room में har कोई janta है की non-trivial delivery में open items होते हैं, इसलिए presenter को कोई नहीं है ya to वह work के close नहीं है jabki pata ho, ya concealing है।

| The list | वह क्या signal करता है |
|---|---|
| Empty | Presenter अपने system नहीं janta |
| Long, undifferentiated | कुछ भी triaged नहीं हुआ |
| Short, itemised, har एक check और owner के साथ | Presenter janta है क्या fail ho सकता है और उसके watch कर रहा है |
| Short, लेकिन room already janta है item missing है | **Empty से भी worse** — omission अब credibility event ban गई है |

Chauta row वह है plan करना against. अगर known gap आपके list पर नहीं है, audience conclude karega ya to tumko pata नहीं है, ya tum सोचता रहे ho की वह नहीं uthayenge दोनों conclusion gap से worse हैं।

### date ke saath do chiz kabhi nahi karni chahiye

**Kabhi भी date evidence support नहीं करता है conversation खत्म करने के लिए देना.** Conversation end ho jata है, date plan ban jata है, और plan failure ban jata है

**Kabhi भी date structure offer नहीं करते huye refuse नहीं करना.** "मुझे date नहीं de सकता" "there is no plan" के roop me sunayi देता है। Professional form है: क्या committed है (milestone gate के साथ), क्या नहीं है (date, क्योंकि यह check पर depend करता है jo run नहीं हुआ), और क्या date available banega (check, duration, owner).

> **Date jise defend नहीं कर सकता debt है। Interest meeting में दिया jata है जहाँ aap delay explain नहीं कर सकते.**

### The one that matters

> **वह sentence jo एक room में defensible है और doosre में indefensible है वह whole risk है, और यह almost hamesha एक aise sentence है jo translation में strong ho गया.**

Hook में कुछ भी lie नहीं था। Slide accurate थी, sponsor enthusiasm reasonable था, manager relay एक shortening थी, और rumour एक listener gap complete कर रहा था। तीन incompatible expectations, और कोई moment नहीं jisme किसी ne decide किया ho mislead करने का।

Fact set write करें। उसमें select करें। Labels attached rakho. Phir teenon rooms same picture hold करते हैं different resolutions me, jo communication के लिए है।

### Closing — F5.2.2 ke pehle socho

तीन questions:

1. चार audiences, चार alag questions. वह चार questions क्या हैं, और single message एक का answer देता है और teenon को mislead करता है क्यों?
2. Professional form "one fact set, four selections" है। Fact set पहले write करना room में chauthav version invent नहीं होने से क्यों rokta है?
3. Cross-audience test strengthening prohibit करता है। यह क्या permit करता है, और consistency completeness नहीं है क्यों?

**Next: F5.2.2 — Scope, Objections and Change Control,** commitment expand करने की request से मिलता है, एक objection jo सही ho सकता है, और एक change jo accommodation नहीं decision की jarurat है।

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "communication में truth btana और lie btana में difference क्या है?"
> **Purpose:** restaurant analogy उपयोग truth vs lie communication explain करता है।
> **duration:** ~2 min

एक restaurant में socho. Tum teenon logo के साथ restaurant jate ho. Tumhare पास एक menu है। Har vyakti use differently read करता है।

**Sponsor — tumhara investor — "open for business" sunta है.** वह date चाहता है: "मुझे कब khana kha सकता hoon?" वह "open for business" investor meeting में repeat करता है, kitchen partially staffed के sentence के बिना। क्यों? क्योंकि "kitchen partially staffed" date की तरह sound नहीं करता। यह delay की तरह sound करता है।

**Operator — waiter — "यह restaurant waitstaff replace करता है" sunta है.** किसी ne यह नहीं kaha. लेकिन "open for business" room me jisme waiter present नहीं था, manager के medi mt shortened relay, redundancy के baare में rumour ban jata है — और onboarding के doran waiter cooperation quietly badal jati है। Waiter other jobs के लिए apply करता है।

**Engineer — chef — "kitchen में two known gaps हैं, और opening soon है" sunta है.** वह assume करती है की gaps scheduled हैं — की किसी ne missing equipment order किया है और वह aane वाला है। यह scheduled नहीं है; यह discovered है, listed है, और अब किसी के plan me नहीं है।

Menu पर किसी भी sentence में false नहीं था। Har vyakti use आगे badhaya उसके jaruri sunne के लिए, और teenon completions incompatible the. Reconciliation — jab आई — menu के baare में argument नहीं थी। Sabhi ne menu पर abhi तक agree किया था। यह teenon alag expectations के baare में argument थी jo absence me hardened ho gai थी जिसके लिए किसी ne likha था person को jo उन्हें hold कर रहा था।

अब यहाँ mukhya baat है: **failure mode किसी एक audience को lying नहीं है.** Tumne lie नहीं kaha. Menu accurate थी। **Failure mode है एक audience को एक sachai बताना उसके roop में jo doosre audience dispute karega, और teenon rooms में बिना record के करना.** "Open for business" investor के लिए defensible है jo menu janta है और chef के लिए indefensible है jo janta है की kitchen partially staffed है। "Two known gaps" kitchen stand-up में defensible है और investor meeting में indefensible है "scheduled" word के बिना।

और consulting communication के तीन sins communication तीन tarikon से break करता है: **omni-message** (एक menu sabko satisfy करने के लिए likha — dense, नहीं padha, किसी के actual question का answer नहीं देता); **compatible lie** (har room के लिए alag emphasis — rooms akhir में notes compare करते हैं, और comparison unrecoverable है); और **caveat flood** (har statement equal hedged — sabko hedge करना बताता है की कुछ भी pata नहीं, उनकी भी including jo है).

Remedy structural है: **fact set पहले write करें, jab तक नहीं pata की tum कौन briefing कर रहे ho.** Phir select करें। एक speaker jise fact set prepare किया है वह accidentally room में chauthav version invent नहीं कर सकता, क्योंकि उनके dimag में कोई aisi cheez नहीं है jo page पर नहीं है।

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "fact set चार selections के साथ real example dikha सकते हैं?
> **purpose:** audience-specific communication practice में concrete examples.
> **duration:** ~2 min

यह है चार एक fact set चार selections produce करता है, और har एक क्या sikhata है।

**Example 1: throttling setting jo capacity limit के roop me read किया गया.** Platform team measured की system 100 requests per minute handle करता है। वह sponsor को us number का report किया, jo capacity limit के roop me read किया — "यह 100 per minute hold करता है, और यह ही sabkuch कर सकता है." लेकिन 100 throttling setting था, measured capacity नहीं। Jab same number engineer को measurement के साथ report किया गया — "bounded at 100 per minute, measured, derived नहीं" — engineer janta था की यह configuration choice है jo change ho सकता है, physical limit नहीं। Lesson: **numbers different rooms में differently behave करते हैं.** वह number jo measurement carry करता है technical challenge survive करता है; वह number उसके बिना setting ho to capacity limit के roop me read होता है। Har waqt number *और* उसका status देना।

**Example 2: operator Tuesday.** Delivery team एक new system length में brief किया — features, architecture, contracts, invariants. Operator पूछा, "Jab main visit record करने की koshish करता hoon और system down है to क्या होता है?" Briefer को कोई answer नहीं था। किसी ne operator Tuesday describe नहीं किया था। Fact set में operator के लिए एक row था: "मेरी din me क्या badalega, और jab wrong ho to क्या होगा." लेकिन briefing यह omit किया था, क्योंकि briefing engineer के लिए aimed था। Operator cooperation during onboarding quietly badal गई। Lesson: **operator question अपने din के baare में है, system features के baare में नहीं.** एक briefing jo operator Tuesday kabhi describe नहीं करती वह गलत question का answer देगी।

**Example 3: unverified list jo credential ban गया.** Team sponsor के साथ unverified cheezon का short, itemised list गया — har item check और owner के साथ। Sponsor बाद में bola, "Main us team से ज़्यादा trust करता था, क्योंकि वह wahi the jo jante the की क्या fail ho सकता है." Doosra team sponsor के साथ lambe, undifferentiated list गया, और sponsor conclude किया की कुछ भी triaged नहीं हुआ था। Lesson: **unverified list credential है, confession नहीं.** एक short, itemised list — har item check के साथ — signal करता है की presenter janta है क्या fail ho सकता है और उसके watch कर रहा है। Empty list signal करता है की presenter अपने system नहीं janta. और list missing item room already janta है वह empty से भी worse है — omission credibility event ban jati है।

Teenon में pattern: failure mode lying नहीं है। एक audience को एक sachai बताना उसके roop में jo doosre audience dispute karega. Fix structural है — **fact set पहले write करें, उसमें select करें, labels attached rakho.** Phir teenon rooms same picture hold करते हैं different resolutions में।

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script में sthan | Alternative |
|---|---|---|---|
| 1 | "communication में truth btana और lie btana में difference क्या है?" | Opening के बाद — "chaare audiences, और harek पूछता है question" से पहले | Alt 1: Analogy |
| 2 | "fact set चार selections के साथ real example dikha सकते हैं?" | "numbers different rooms में differently behave करते हैं" के बाद — "cross-audience test" से पहले | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
