---
title: FDE-F3.1.2 — Reliability and Contracts — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F3.1.2
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 2
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 6, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.1.2_Reliability-and-Contracts.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F3.1.2: reliability aur contracts

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F3, Unit 6, Lesson 2 — reliability aur contracts padhati hai. Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्คริप्ट branching points परचालित होती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्คริप्ट

### शुरुवात — doosri confirm

ek distributor ka sales representative, warehouse mein, weak connection par, phone par dispatch approve karta hai। approval request timeout ho jata hai। app retry karta hai।

server approval do baar receive karta hai, chaar second ka gap mein। dono valid requests hain। dono authorisation pass karte hain। dispatch do baar confirm hua।

downstream, pricing engine already ek total compute kar chuka hai। do confirmations ek hi order ke do confirmations banate hain — aur kyoki pricing engine deterministic hai, dono ek hi figure compute karte hain। kuch galat nahi lagta। phir reconciliation chalta hai, order do baar confirm hua pata chalta hai, aur finance team do din spend karta hai yeh nishkarshikne mein ki distributor ek baar ya do baar charge hua।

is case mein jawab — ek baar — kyoki charge step accidental taur par idempotent tha। yeh design nahi hai; yeh ek coincidence hai jo incident rok rakhee thi।

ab ek detail change karo। socho confirm step stock bhi decline karta tha। do confirms, do decrements, aur ek phantom shortage jo weeks baad ek unexplained stock-out ke roop mein aata hai।

teen cheez galat huin, aur unmein se ek hi retry ke baare mein hai:

| kya fail hua | kyun |
|---|---|
| retry ko stable identity ke bina allow kiya gaya | do requests, koi tareeka nahi ki woh ek hi intent hai |
| gate mein version check nahi tha | dono requests pass hui kyoki dono ko ek doosre ka pata nahi tha |
| consequence idempotent nahi tha | repeated confirm repeated effect banata hai |

yeh chapter teenon ke baare mein hai, kyoki sirf pehla fix karna sabse common aur kam effective response hai。 ek idempotency key jo version check ke bina hai, do alag late requests dono ko pass karne deti hai。 idempotent effects ke bina version check, legitimate retry duplicate banane deta hai。

[BRANCH: "exactly once ka matlab kya hai? koi system sach mein exactly once ho sakta hai?"]
→ वैकल्पिक 1: analogy

### contract failure ke under behaviour ke baare mein ek promise hai

organizational ya tenant boundary ke across, contract teenon specific tarikon se hard ho jata hai:

- **aap caller ko control nahi karte.** aap unki retry policy, clock, ya timeout ki interpretation fix nahi kar sakte।
- **aap unki failure nahi dekh sakte.** caller jo give up karta hai woh caller jo succeed karta hai uske jaisa hi dikhe, aapke taraf se।
- **consequences request se zyada der tak rehti hain.** aapke system mein duplicate doosre ke accounts mein discrepancy hai।

wahi teesra hai jiski wajah se financial aur operational systems mein contracts most software se stricter hain। content system mein ek duplicate row ek irritation hai; dispatch system mein ek duplicate confirmation accounting event hai.

ek reliable contract chaar clauses chahiye:

| clause | yeh kya promise karta hai | bina iske kya toot ta hai |
|---|---|---|
| **identity** | ek request repeat hone par same intent ke roop mein recognise ho sakta hai | har retry ek naya operation |
| **versioning** | concurrent updates ek doosre ko silently overwrite nahi kar sakte | last-write-wins corruption |
| **idempotency** | repeated valid request ek effect banata hai | har retried call par duplicates |
| **outcome envelope** | har response batata hai kya hua, caller ke liye ek form mein jise woh act kar sakta hai | caller guess karta hai, aur galat guess karta hai |

yeh dhyan rakhna hai ki pehle teenon independent nahi hain. identity idempotency possible banata hai; versioning identity ko concurrency ke under meaningful banata hai. versioning ke bina idempotency wala contract retries handle karta hai aur simultaneous edits par fail karta hai — yeh wahi case hai jahan governance gate sabse zyada matter karta hai।

### versioning: governance control ke roop mein optimistic concurrency

simultaneous writers ko handle karne ke do tarike hain, aur consequential operation ke liye sirf ek acceptable hai。

pessimistic locking, writer ke sochne ke dauran lock hold karta hai. yeh correct hai, aur yeh aise mobile client mein scale nahi karta jo kabhi wapas nahi aayega. optimistic concurrency, record ke saath ek version carry karta hai. ek write, yeh version batata hai jo usne padha tha; system accept karta hai sirf agar record abhi bhi usi version par hai.

```text
POST /dispatches/D-4471/confirm   { "expected_version": 7 }
  → 200 OK, version now 8        (accepted)
  → 409 CONFLICT, version is 9   (someone else acted first)
```

doosra response valuable hai. yeh ek silent overwrite ko ek explicit conflict mein convert karta hai jise insaan ya policy resolve kar sakta hai — isiliye platform version pinning ko concurrency optimisation nahi, governance gate ke roop mein treat karta hai. concurrent override ko overwrite karne wala ek dispatch approval sirf data khota nahi; yeh kisi ke decision ka record khota hai.

optimistic concurrency jo failure mode introduce karta hai use explicit taur par handle karna chahiye: **409 automatic taur par retry karne wala error nahi hai.** conflict ko re-read ke bina retry karna last-write-wins back door ke through dobara introduce karne ka tarika hai।

### outcome envelope

outcomes ko distinguish nahi kar sakne wala caller, unhe invent kar lega.

| outcome | matlab | caller ka action |
|---|---|---|
| `applied` | mutation abhi hua | aage badho |
| `already_applied` | same intent already ho chuka tha | aage badho — yeh success hai |
| `conflict` | koi doosra writer jeeta; re-read aur decide karo | re-read karo, blind-retry nahi karo |
| `rejected` | policy ya validation ne inkar kiya | request fix karo; retry nahi karo |
| `unavailable` | dependency down; kuch nahi hua | backoff ke saath retry karo |

`already_applied` woh clause hai jo teams chhodti hain, aur uski absence retry dangerous banati hai. agar server "main pehle hi yeh kar chuka hoon" nahi bol sakta, toh caller assume karna padega ki woh hua ya nahi hua — aur dono assumption kabhi kabhi galat hote hain।

### exactly-once ek lie hai jise aap implement karte ho

aap build karenge har network at least once, ya at most once, ya kabhi kabhi dono deliver karta hai. yeh exactly once nahi deliver karta, kyoki timeout loss response se distinguish nahi hota — sender sach mein nahi jaanta ki effect hua ki nahi.

toh "exactly once" ek delivery property nahi hai. yeh ek effect property hai jo aap construct karte ho:

> **At-least-once delivery, aur idempotent handling, exactly-once effect ke liye barabar hai.**

woh sentence poori discipline hai. aap duplicate delivery rokne ki koshish nahi kar rahe — aap nahi rok sakte. aap doosri delivery ko harmless banane ki koshish kar rahe hain。

idempotency ke teenon levels hain, aur aapko zaroorat teesre level ki hai:

| level | mechanism | kis se protect karta hai |
|---|---|---|
| **naturally idempotent** | operation ek state assignment hai | same request ki repeats |
| **key-based** | caller-supplied key request ko recorded outcome se map karta hai | same intent ki repeats, alag request IDs ke saath retry ke saath |
| **effect-level** | effect khud conditional hai | caller ne jo bhi send kiya uske bina bhi repeats |

key derivation mechanism hai, aur implementations fail karti hain wahan. *attempt* se derived ek key — har call ke liye ek fresh UUID — har attempt ke liye unique hai, aur kuch nahi protect karta。 **intent** se derived key — operation, target, caller ka logical transaction — matlab ek intent ke do attempts ek hi mein collapse ho jate hain.

do aur zaroorat hain jo chhodne ke liye easy hain. key effect ke saath atomically recorded honi chahiye — effect ke baad likha gaya key, dono ke beech crash hone par kho ja sakta hai, aur retry phir duplicate ho jata hai。 aur key scoped honi chahiye, global nahi — global key space ek tenant ke identifier ko doosre ke saath collision karne deta hai.

### idempotency se resist karte wale effects, aur ledger

kuch effects directly idempotent nahi kiye ja sakte: counter decline karna, journal mein append karna, physical duniya mein action karna.

standard remedy operation ko delta se decision recorded once mein convert karna hai:

```text
Fragile:   stock = stock - 1                    (repeat = two decrements)
Reliable:  record_confirmation(order_id, key)   (repeat = rejected, no decrement)
           then apply the change exactly once from the decision
```

financial systems immutable records rakhte hain aur balances derive karte hain, balance ko in place mein mutate karne ke bajaye. record satya hai; balance projection hai. ek repeat doosri record attempt jod sakta hai aur refused ho sakta hai, lekin woh satya se compute hua number silently change nahi kar sakta.

financial record ki immutability — woh property — replay aur reconciliation possible banati hai, aur accounting ko baad mein defensible banati hai。

### reconciliation ek feature hai, sorry nahi

ek reliable integration assume karta hai ki messages kho jayenge aur dhoondhne ka ek tareeka provide karta hai. har request ek identity carry karta hai jo aap baad mein search kar sakte ho. har effect recorded hota hai us identity ke saath jo use caused kiya. ek reconciliation job yeh compare karta hai ki aap kya maante ho ki hua aur counterparty kya maanta hai ki hua. mismatches work items ke roop mein surface hoti hain, noise ke roop mein chhipak nahi jati.

interview mein le jane ke liye sentence: *"system reliable tha kyoki hum hamesha pata laga sakte the ki kya hua tha, nahi kyoki kuch kabhi fail nahi hua tha."*

### deterministic core, advisory edge

ek system apne least predictable component ke jaise reliable hai. agar non-deterministic component operational state write kar sakta hai, toh contract discipline se kuch bhi establish nahi hota ki kya hua, kyoki write khud reproducible nahi tha.

platform ka jawab ek boundary hai:

> **Operational mutations deterministic honi chahiye, approved endpoints ke through hi execute honi chahiye. AI surfaces read-only advisors hain; unki propose kiya gaya koi bhi mutation explicit policy aur audit ke saath deterministic API ke through route hona chahiye.**

| layer | kya kar sakta hai | kya nahi kar sakta hai |
|---|---|---|
| **deterministic core** | versioned approved endpoints ke through operational aur financial state mutate karna | compute path mein model invoke karna |
| **advisory edge** | read, suggest, rank, draft, orchestrate | operational state directly likhna |

chaar consequences follow karti hain, aur har ek AI property nahi, reliability property hai. core replayable hota hai. edge change karne ke liye cheap hota hai. audit decidable hota hai — har mutation ka ek deterministic cause hai jo aap naam bata sakte ho. aur failure attributable hota hai — jab edge galat hai, toh core abhi bhi valid record rakhta hai ki use kya kiya gaya tha.

yeh wahi separation hai F2.3.2 safety direction se aati hai. jab teenon independent arguments ek hi architecture produce karte hain, toh yeh aksar load-bearing hone ka sign hai.

### reliability weakest contract se bound hai

honest limit par closing. contract discipline, idempotency aur determinism **aapke** taraf ko trustworthy banati hain. woh counterparty ke taraf ko trustworthy nahi bana sakti. toh ek reliable integration ko aisi properties bhi chahiye jo watching ke baare mein hain, promise karne ke nahi: observable effect rate, reconciliation, dead-letter visibility, contract drift detection. inmein se koi bhi failure rok nahi sakta. yeh teenon ek saath silence ko work item mein convert karti hain.

[BRANCH: "retry ka koi real example dikha sakte ho jisse duplicate hua ho?"]
→ वैकल्पिक 2: examples

### woh jo important hai

> **"exactly once" delivery guarantee nahi hai. yeh ek property hai jo aap receiving side par construct karte ho.**

hook ka team retry bug nahi tha. unke paas ek contract tha jo "yeh ek hi request hai" express nahi kar sakta tha aur "koi doosra already decision le chuka hai" express nahi kar sakta tha, aur ek aisi effect thi jo inmein se kisi ek gap ko lage toh twice apply ho sakti thi. retry bas use reveal kar raha tha.

### closing — lesson 3 se pehle kya sochna hai

teen sawaal:

1. reliable contract ke liye chaar clauses ka naam batao. kaun si sabse aam taur par chhodi jati hai, aur uski absence retry dangerous kyun banati hai?
2. 409 conflict blind taur par retry nahi hona kyun chahiye?
3. attempt-derived key aur intent-derived key mein kya farak hai?

lesson 3 — identity aur authorization — se pehle: aapke paas ab ek aisa contract hai jo duplicate nahi ho sakta. agla yeh hai — isse invoke kaun kar sakta hai, aur application code mein rehne wali authorisation suggestion hai boundary nahi kyun hai.

---

## वैकल्पिक 1: analogy

> **trigger:** "exactly once ka matlab kya hai? koi system sach mein exactly once ho sakta hai?"
> **purpose:** postal analogy se exactly-once delivery aur exactly-once effect ka difference samjhana.
> **duration:** ~2 min

ise is tarah sochiye. aap supplier ko ek payment order mail karte ho. postal service reliable nahi hai — letters kabhi kabhi do baar aate hain, aur kabhi kabhi kabhi nahi aate. aap postal service ko exactly once deliver nahi kar sakte. aap sirf receiving side design kar sakte ho ki duplicate letter harmless ho.

yeh hi distinction hai. delivery at-least-once hai — yeh do baar aa sakta hai, ya kabhi nahi aa sakta. effect exactly-once hai — supplier aapke order ko ek baar record karta hai, chahe do letters aa jayen. aap exactly-once effect construct karte ho receiving side ko idempotent bana kar: jab doosra letter aata hai, supplier dekhta hai ki yeh same order hai aur "main pehle hi process kar chuka hoon" bol deta hai usko dobara process karne ke bajaye.

yahan yeh hai jo teams galat karti hain. socho aap har letter par ek fresh number stamp karte ho uske baad send karne se pehle. pehla letter number 101 hai, retry number 102 hai. supplier ki nazar mein, yeh do alag orders hain — toh woh dono process karta hai. key intent se derived honi chahiye, attempt se nahi: "supplier X ko invoice Y pay karo." toh letter 101 aur letter 102 dono ek hi intent carry karte hain, aur supplier ki idempotency check unhe ek hi mein collapse kar deti hai.

aur yeh hai jo sach mein hard hai. supplier order ko aur yeh baat record karna chahiye ki process hua ek hi step mein. agar supplier order process karta hai aur phir, us baat ko record karne se pehle, building burn down ho jati hai — retry aata hai aur order dobara process ho jata hai. key aur effect atomically recorded hone chahiye. ek transaction, do nahi.

toh "koi system sach mein exactly once ho sakta hai?" ke jawab ka matlab hai: delivery nahi. delivery kabhi exactly once nahi hoti. lekin effect ho sakta hai, agar aap use deliberately construct karo — intent-derived keys ke saath, atomically recorded, aur effects jo conditions hain blind changes nahi.

---

## वैकल्पिक 2: examples

> **trigger:** "retry ka koi real example dikha sakte ho jisse duplicate hua ho?"
> **purpose:** production systems mein retry-induced duplicates ke concrete examples.
> **duration:** ~2 min

yahan retry se duplicates hone ke teen real examples hain, aur kya fix kiya gaya.

**example 1: double-charged subscription.** ek SaaS company ka billing endpoint khareedaron se mahine-mahine charge karta tha. ek khareedar ka payment processor timeout ho gaya, billing service ne retry kiya, aur khareedar do baar charge hua. company ka pehla fix yeh tha ki charge idempotent hona chahiye — lekin unhonne idempotency key retry ke request ID par kiya, jo har baar fresh hota tha, toh key kuch protect nahi kara. asli fix intent par key karna tha: customer ID aur billing period. ab alag request ID ke saath retry ek hi intent mein collapse ho jata hai aur duplicate refused ho jata hai. lesson: attempt se derived key jo intent se nahi hai, woh kuch protect nahi karta.

**example 2: khoya hua stock decrement.** ek dispatch system ne order confirm kiya aur available stock decline kiya. weak connection par, confirm timeout ho gaya aur retry hua. confirm idempotent tha — doosri confirmation `already_applied` return hui — lekin stock decrement blind `stock = stock - 1` tha, do baar apply hua. do confirms, do decrements, aur phantom shortage weeks baad ek unexplained stock-out ke roop mein aayi. fix yeh tha ki delta ko decision recorded once mein convert karna: immutable confirmation record append karo (key par unique), phir records se stock derive karo. duplicate attempt koi record nahi jodta, aur derive hua stock kisi bhi numbers ke retry ke baad stable rehta hai. lesson: delta do baar apply ho sakta hai; decision recorded once refused ho sakta hai.

**example 3: duplicate invoice.** ek finance system ne invoice Bana ya jab customer ne contract sign kiya. signature service timeout ho gaya, finance system ne retry kiya, aur ek contract ke liye do invoices bane. company ne optimistic concurrency add kiya: har invoice ek version carry karta hai, aur create contract ke version batata hai jo usne padha tha. same version se do concurrent creates — ek succeed, ek 409 conflict. aur zaroori hai, retried 409 blind taur par retry nahi hota: yeh pehle contract re-read karta hai. lesson: versioning ek silent overwrite ko ek explicit conflict mein convert karta hai, lekin 409 blind taur par retry nahi hona chahiye — yeh last-write-wins back door ke through dobara introduce karta hai.

teenon mein pattern: retry bug nahi tha. bug ek aisi contract tha jo "yeh ek hi request hai" ya "koi doosra already decision le chuka hai" nahi bol sakta tha. contract fix karo, aur retry harmless ho jata hai.

---

## branching points का सारांश

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "exactly once ka matlab kya hai? koi system sach mein exactly once ho sakta hai?" | शुरुवात ke baad — "contract failure ke under behaviour ke baare mein ek promise hai" se pehle | alt 1: analogy |
| 2 | "retry ka koi real example dikha sakte ho jisse duplicate hua ho?" | "reliability weakest contract se bound hai" ke baad — "woh jo important hai" se pehle | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
