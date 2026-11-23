---
title: FDE-F3.1.2 — Reliability and Contracts — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F3.1.2
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 2
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 6, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.1.2_Reliability-and-Contracts.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F3.1.2: reliability aur contracts

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F3, Unit 6, Lesson 2 — reliability और contracts padhati है। Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points परचालित होती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्प्ट

### शुरुवात — doosri confirm

एक distributor का sales representative, warehouse में, weak connection पर, phone पर dispatch approve करता है। approval request timeout ho jata है। app retry करता है।

server approval do baar receive करता है, चार second का gap में। दोनों valid requests हैं। दोनों authorisation pass करते हैं। dispatch do baar confirm हुआ।

downstream, pricing engine already एक total compute कर chuka है। do confirmations एक ही order के do confirmations banate हैं — और kyoki pricing engine deterministic है, दोनों एक ही figure compute करते हैं। कुछ गलत नहीं लगता। phir reconciliation चलता है, order do baar confirm हुआ pata चलता है, और finance team do din spend करता है यह nishkarshikne में की distributor एक baar ya do baar charge हुआ।

is case में jawab — एक baar — kyoki charge step accidental taur पर idempotent था। यह design नहीं है; यह एक coincidence है jo incident rok rakhee थी।

अब एक detail change करें। socho confirm step stock भी decline करता था। do confirms, do decrements, और एक phantom shortage jo weeks बाद एक unexplained stock-out के roop में आता है।

तीन cheez गलत huin, और उनमें से एक ही retry के baare में है:

| क्या fail हुआ | क्यों |
|---|---|
| retry को stable identity के बिना allow किया गया | do requests, कोई tareeka नहीं की वह एक ही intent है |
| gate में version check नहीं था | दोनों requests pass हुई kyoki दोनों को एक doosre का pata नहीं था |
| consequence idempotent नहीं था | repeated confirm repeated effect banata है |

यह chapter teenon के baare में है, kyoki सिर्फ़ pehla fix करना सबसे common और कम effective response है।  एक idempotency key jo version check के बिना है, do alag late requests दोनों को pass करने देती है।  idempotent effects के बिना version check, legitimate retry duplicate बनाने देता है। 

[BRANCH: "exactly once ka matlab kya hai? koi system sach mein exactly once ho sakta hai?"]
→ वैकल्पिक 1: analogy

### contract failure ke under behaviour ke baare mein ek promise hai

organizational ya tenant boundary के across, contract teenon specific tarikon से hard ho jata है:

- **aap caller को control नहीं करते.** aap उनकी retry policy, clock, ya timeout की interpretation fix नहीं कर सकते।
- **aap उनकी failure नहीं dekh सकते.** caller jo give up करता है वह caller jo succeed करता है उसके jaisa ही dikhe, आपके taraf से।
- **consequences request से ज़्यादा der तक rehti हैं.** आपके system में duplicate doosre के accounts में discrepancy है।

wahi teesra है जिसकी wajah से financial और operational systems में contracts most software से stricter हैं। content system में एक duplicate row एक irritation है; dispatch system में एक duplicate confirmation accounting event है।

एक reliable contract चार clauses चाहिए:

| clause | यह क्या promise करता है | बिना इसके क्या toot ta है |
|---|---|---|
| **identity** | एक request repeat होने पर same intent के roop में recognise ho सकता है | har retry एक नया operation |
| **versioning** | concurrent updates एक doosre को silently overwrite नहीं कर सकते | last-write-wins corruption |
| **idempotency** | repeated valid request एक effect banata है | har retried call पर duplicates |
| **outcome envelope** | har response बताता है क्या हुआ, caller के लिए एक form में jise वह act कर सकता है | caller guess करता है, और गलत guess करता है |

यह dhyan रखना है की पहले teenon independent नहीं हैं। identity idempotency possible banata है; versioning identity को concurrency के under meaningful banata है। versioning के बिना idempotency वाला contract retries handle करता है और simultaneous edits पर fail करता है — यह wahi case है जहाँ governance gate सबसे ज़्यादा matter करता है।

### versioning: governance control ke roop mein optimistic concurrency

simultaneous writers को handle करने के do tarike हैं, और consequential operation के लिए सिर्फ़ एक acceptable है। 

pessimistic locking, writer के सोचने के dauran lock hold करता है। यह correct है, और यह aise mobile client में scale नहीं करता jo kabhi wapas नहीं आएगा। optimistic concurrency, record के साथ एक version carry करता है। एक write, यह version बताता है jo usne padha था; system accept करता है सिर्फ़ अगर record abhi भी usi version पर है।

> *(ऑडियो व्याख्या)*: वर्ज़निंग और कॉन्करेंसी में: अपडेट रिक्वेस्ट में एक्सपेक्टेड वर्ज़न भेजा जाता है ताकि दो प्रोसेस एक साथ एक ही रिकॉर्ड को ओवरराइट न करें।


doosra response valuable है। यह एक silent overwrite को एक explicit conflict में convert करता है jise insaan ya policy resolve कर सकता है — isiliye platform version pinning को concurrency optimisation नहीं, governance gate के roop में treat करता है। concurrent override को overwrite करने वाला एक dispatch approval सिर्फ़ data khota नहीं; यह किसी के decision का record khota है।

optimistic concurrency jo failure mode introduce करता है use explicit taur पर handle करना चाहिए: **409 automatic taur पर retry करने वाला error नहीं है.** conflict को re-read के बिना retry करना last-write-wins back दूर के through dobara introduce करने का tarika है।

### outcome envelope

outcomes को distinguish नहीं कर sakne वाला caller, उन्हें invent कर लेगा।

| outcome | मतलब | caller का action |
|---|---|---|
| `applied` | mutation abhi हुआ | आगे badho |
| `already_applied` | same intent already ho chuka था | आगे badho — यह success है |
| `conflict` | कोई doosra writer jeeta; re-read और decide करें | re-read करें, blind-retry नहीं करें |
| `rejected` | policy ya validation ne inkar किया | request fix करें; retry नहीं करें |
| `unavailable` | dependency down; कुछ नहीं हुआ | backoff के साथ retry करें |

`already_applied` वह clause है jo teams chhodti हैं, और उसकी absence retry dangerous banati है। अगर server "main पहले ही यह कर chuka hoon" नहीं bol सकता, तो caller assume करना padega की वह हुआ ya नहीं हुआ — और दोनों assumption kabhi kabhi गलत होते हैं।

### exactly-once ek lie hai jise aap implement karte ho

aap build करेंगे har network at least once, ya at most once, ya kabhi kabhi दोनों deliver करता है। यह exactly once नहीं deliver करता, kyoki timeout loss response से distinguish नहीं होता — sender sach में नहीं जानता की effect हुआ की नहीं।

तो "exactly once" एक delivery property नहीं है। यह एक effect property है jo aap construct करते ho:

> **At-least-once delivery, और idempotent handling, exactly-once effect के लिए barabar है.**

वह sentence पूरी discipline है। aap duplicate delivery rokne की koshish नहीं कर रहे — aap नहीं rok सकते। aap doosri delivery को harmless बनाने की koshish कर रहे हैं। 

idempotency के teenon levels हैं, और आपको ज़रूरत teesre level की है:

| level | mechanism | kis से protect करता है |
|---|---|---|
| **naturally idempotent** | operation एक state assignment है | same request की repeats |
| **key-based** | caller-supplied key request को recorded outcome से map करता है | same intent की repeats, alag request IDs के साथ retry के साथ |
| **effect-level** | effect खुद conditional है | caller ne jo भी send किया उसके बिना भी repeats |

key derivation mechanism है, और implementations fail करती हैं वहाँ। *attempt* से derived एक key — har call के लिए एक fresh UUID — har attempt के लिए unique है, और कुछ नहीं protect करता।  **intent** से derived key — operation, target, caller का logical transaction — मतलब एक intent के do attempts एक ही में collapse ho jate हैं।

do और ज़रूरत हैं jo chhodne के लिए easy हैं। key effect के साथ atomically recorded होनी चाहिए — effect के बाद likha गया key, दोनों के बीच crash होने पर kho जा सकता है, और retry phir duplicate ho jata है।  और key scoped होनी चाहिए, global नहीं — global key space एक tenant के identifier को doosre के साथ collision करने देता है।

### idempotency se resist karte wale effects, aur ledger

कुछ effects directly idempotent नहीं किए जा सकते: counter decline करना, journal में append करना, physical duniya में action करना।

standard remedy operation को delta से decision recorded once में convert करना है:

> *(ऑडियो व्याख्या)*: कोड ब्लॉक में परिभाषित लॉजिक (`Fragile:   stock = stock - 1                    (repeat = two decrements)`) सिस्टम के लिए एक सख्त नियम और डेटा कॉन्ट्रैक्ट स्थापित करता है।


financial systems immutable records रखते हैं और balances derive करते हैं, balance को in place में mutate करने के bajaye. record satya है; balance projection है। एक repeat doosri record attempt jod सकता है और refused ho सकता है, लेकिन वह satya से compute हुआ number silently change नहीं कर सकता।

financial record की immutability — वह property — replay और reconciliation possible banati है, और accounting को बाद में defensible banati है। 

### reconciliation ek feature hai, sorry nahi

एक reliable integration assume करता है की messages kho jayenge और dhoondhne का एक tareeka provide करता है। har request एक identity carry करता है jo aap बाद में search कर सकते ho. har effect recorded होता है us identity के साथ jo use caused किया। एक reconciliation job यह compare करता है की aap क्या maante ho की हुआ और counterparty क्या maanta है की हुआ। mismatches work items के roop में surface होती हैं, noise के roop में chhipak नहीं jati.

interview में le jane के लिए sentence: *"system reliable था kyoki hum hamesha pata लगा सकते the की क्या हुआ था, नहीं kyoki कुछ kabhi fail नहीं हुआ था."*

### deterministic core, advisory edge

एक system अपने least predictable component के जैसे reliable है। अगर non-deterministic component operational state write कर सकता है, तो contract discipline से कुछ भी establish नहीं होता की क्या हुआ, kyoki write खुद reproducible नहीं था।

platform का jawab एक boundary है:

> **Operational mutations deterministic होनी चाहिए, approved endpoints के through ही execute होनी चाहिए। A I surfaces read-only advisors हैं; उनकी propose किया गया कोई भी mutation explicit policy और audit के साथ deterministic A P I के through route होना चाहिए.**

| layer | क्या कर सकता है | क्या नहीं कर सकता है |
|---|---|---|
| **deterministic core** | versioned approved endpoints के through operational और financial state mutate करना | compute path में model invoke करना |
| **advisory edge** | read, suggest, rank, draft, orchestrate | operational state directly likhna |

चार consequences follow करती हैं, और har एक A I property नहीं, reliability property है। core replayable होता है। edge change करने के लिए cheap होता है। audit decidable होता है — har mutation का एक deterministic cause है jo aap naam bata सकते ho. और failure attributable होता है — jab edge गलत है, तो core abhi भी valid record रखता है की use क्या किया गया था।

यह wahi separation है F2.3.2 safety direction से आती है। jab teenon independent arguments एक ही architecture produce करते हैं, तो यह aksar load-bearing होने का sign है।

### reliability weakest contract se bound hai

honest limit पर closing. contract discipline, idempotency और determinism **आपके** taraf को trustworthy banati हैं। वह counterparty के taraf को trustworthy नहीं bana सकती। तो एक reliable integration को aisi properties भी चाहिए jo watching के baare में हैं, promise करने के नहीं: observable effect rate, reconciliation, dead-letter visibility, contract drift detection. इनमें से कोई भी failure rok नहीं सकता। यह teenon एक साथ silence को work item में convert करती हैं।

[BRANCH: "retry ka koi real example dikha sakte ho jisse duplicate hua ho?"]
→ वैकल्पिक 2: examples

### woh jo important hai

> **"exactly once" delivery guarantee नहीं है। यह एक property है jo aap receiving side पर construct करते ho.**

hook का team retry bug नहीं था। उनके पास एक contract था jo "यह एक ही request है" express नहीं कर सकता था और "कोई doosra already decision le chuka है" express नहीं कर सकता था, और एक aisi effect थी jo इनमें से किसी एक gap को lage तो twice apply ho सकती थी। retry bas use reveal कर रहा था।

### closing — lesson 3 se pehle kya sochna hai

तीन sawaal:

1. reliable contract के लिए चार clauses का naam batao. कौन si सबसे aam taur पर chhodi jati है, और उसकी absence retry dangerous क्यों banati है?
2. 409 conflict blind taur पर retry नहीं होना क्यों चाहिए?
3. attempt-derived key और intent-derived key में क्या farak है?

lesson 3 — identity और authorization — से पहले: आपके पास अब एक aisa contract है jo duplicate नहीं ho सकता। agla यह है — इससे invoke कौन कर सकता है, और application code में rehne वाली authorisation suggestion है boundary नहीं क्यों है।

---

## वैकल्पिक 1: analogy

> **trigger:** "exactly once का मतलब क्या है? कोई system sach में exactly once ho सकता है?"
> **purpose:** postal analogy से exactly-once delivery और exactly-once effect का difference samjhana.
> **duration:** ~2 min

ise is तरह sochiye. aap supplier को एक payment order mail करते ho. postal service reliable नहीं है — letters kabhi kabhi do baar आते हैं, और kabhi kabhi kabhi नहीं आते। aap postal service को exactly once deliver नहीं कर सकते। aap सिर्फ़ receiving side design कर सकते ho की duplicate letter harmless ho.

यह ही distinction है। delivery at-least-once है — यह do baar aa सकता है, ya kabhi नहीं aa सकता। effect exactly-once है — supplier आपके order को एक baar record करता है, chahe do letters aa jayen. aap exactly-once effect construct करते ho receiving side को idempotent bana कर: jab doosra letter आता है, supplier देखता है की यह same order है और "main पहले ही process कर chuka hoon" bol देता है usko dobara process करने के bajaye.

यहाँ यह है jo teams गलत करती हैं। socho aap har letter पर एक fresh number stamp करते ho उसके बाद send करने से पहले। pehla letter number 101 है, retry number 102 है। supplier की nazar में, यह do alag orders हैं — तो वह दोनों process करता है। key intent से derived होनी चाहिए, attempt से नहीं: "supplier X को invoice Y pay करें." तो letter 101 और letter 102 दोनों एक ही intent carry करते हैं, और supplier की idempotency check उन्हें एक ही में collapse कर देती है।

और यह है jo sach में hard है। supplier order को और यह baat record करना चाहिए की process हुआ एक ही step में। अगर supplier order process करता है और phir, us baat को record करने से पहले, building burn down ho jati है — retry आता है और order dobara process ho jata है। key और effect atomically recorded होने चाहिए। एक transaction, do नहीं।

तो "कोई system sach में exactly once ho सकता है?" के jawab का मतलब है: delivery नहीं। delivery kabhi exactly once नहीं होती। लेकिन effect ho सकता है, अगर aap use deliberately construct करें — intent-derived keys के साथ, atomically recorded, और effects jo conditions हैं blind changes नहीं।

---

## वैकल्पिक 2: examples

> **trigger:** "retry का कोई real example dikha सकते ho जिससे duplicate हुआ ho?"
> **purpose:** production systems में retry-induced duplicates के concrete examples.
> **duration:** ~2 min

यहाँ retry से duplicates होने के तीन real examples हैं, और क्या fix किया गया।

**example 1: double-charged subscription.** एक SaaS company का billing endpoint khareedaron से mahine-mahine charge करता था। एक khareedar का payment processor timeout ho गया, billing service ne retry किया, और khareedar do baar charge हुआ। company का pehla fix यह था की charge idempotent होना चाहिए — लेकिन unhonne idempotency key retry के request ID पर किया, jo har baar fresh होता था, तो key कुछ protect नहीं kara. असली fix intent पर key करना था: customer ID और billing period. अब alag request ID के साथ retry एक ही intent में collapse ho jata है और duplicate refused ho jata है। lesson: attempt से derived key jo intent से नहीं है, वह कुछ protect नहीं करता।

**example 2: khoya हुआ stock decrement.** एक dispatch system ne order confirm किया और available stock decline किया। weak connection पर, confirm timeout ho गया और retry हुआ। confirm idempotent था — doosri confirmation `already_applied` return हुई — लेकिन stock decrement blind `stock = stock - 1` था, do baar apply हुआ। do confirms, do decrements, और phantom shortage weeks बाद एक unexplained stock-out के roop में आई। fix यह था की delta को decision recorded once में convert करना: immutable confirmation record append करें (key पर unique), phir records से stock derive करें। duplicate attempt कोई record नहीं jodta, और derive हुआ stock किसी भी numbers के retry के बाद stable rehta है। lesson: delta do baar apply ho सकता है; decision recorded once refused ho सकता है।

**example 3: duplicate invoice.** एक finance system ne invoice Bana ya jab customer ne contract sign किया। signature service timeout ho गया, finance system ne retry किया, और एक contract के लिए do invoices bane. company ne optimistic concurrency add किया: har invoice एक version carry करता है, और create contract के version बताता है jo usne padha था। same version से do concurrent creates — एक succeed, एक 409 conflict. और ज़रूरी है, retried 409 blind taur पर retry नहीं होता: यह पहले contract re-read करता है। lesson: versioning एक silent overwrite को एक explicit conflict में convert करता है, लेकिन 409 blind taur पर retry नहीं होना चाहिए — यह last-write-wins back दूर के through dobara introduce करता है।

teenon में pattern: retry bug नहीं था। bug एक aisi contract था jo "यह एक ही request है" ya "कोई doosra already decision le chuka है" नहीं bol सकता था। contract fix करें, और retry harmless ho jata है।

---

## branching points का सारांश

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "exactly once का मतलब क्या है? कोई system sach में exactly once ho सकता है?" | शुरुवात के बाद — "contract failure के under behaviour के baare में एक promise है" से पहले | alt 1: analogy |
| 2 | "retry का कोई real example dikha सकते ho जिससे duplicate हुआ ho?" | "reliability weakest contract से bound है" के बाद — "वह jo important है" से पहले | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
