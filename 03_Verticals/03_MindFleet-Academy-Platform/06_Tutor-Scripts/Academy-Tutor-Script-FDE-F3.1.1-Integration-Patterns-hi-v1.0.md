---
title: FDE-F3.1.1 — Integration Patterns — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F3.1.1
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 1
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 6, Lesson 1
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.1.1_Integration-Patterns.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F3.1.1: integration patterns

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F3, Unit 6, Lesson 1 — integration patterns padhati hai. Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्คริप्ट branching points परचालित होती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्คริप्ट

### शुरुवात — देश से बाहर नहीं निकाल सके वाला integration

यूज़ करें कि ek engineering team ek useful chiz bana rahi hai। uska product, Indian retail ERP से customer ka order records padhta hai, hosted analytics service se unhe enrich karta hai, aur summary wapas karta hai। yeh architecture ek diagram hai jo koi bhi approve karega:

```text
Indian ERP ──→ integration service ──→ hosted analytics API ──→ summary
```

yeh kaam karta hai। achhe se test hua hai। phir procurement ise wapas kar deta hai, aur kaaran ek hi sentence hai: *"analytics service kis desh mein hai, aur yeh kaunsa payment data dekhta hai?"*

team ka pehla jawab yeh hai ki analytics service sirf order data received karta hai — amounts, SKUs, timestamps — card numbers ya bank details nahi। unhe lage ki yeh sawal khatam kar dega। iska nahin hua, do aise kaarano se jo unhone pehle kabhi nahi dekhe the:

Pehle, classification unki nahi hai। India ke RBI ka payment system data storage ka directive, payment system data ko sirf India mein store karne ko maanga karta hai। derived summary ya aggregated total "payment system data" mana jata hai ya nahi, yeh engineer ki intuition se nahi, ek regulatory definition ke sawal hai — aur jis architecture ka isko jawab nahi dena, use redesign karna padega taki yeh jawab unnecessary ho jaye।

Doosra, data bas "customer ka" nahi hai। India ke Digital Personal Data Protection Act ke tahat, personal data ek lawful basis par move hota hai, aur cross-border transfer permitted hai Central Government dwara restricted mana gaya desh chhod kar। yeh ek negative list hai — operationally adequacy regime se aasan, aur ongoing monitoring ki zaroorat hai, kyoki list aapke architecture theek hone ke baad bhi change ho sakti hai।

dono constraints aam hain। dono India mein banane ke aam suchna hain। lekin dekhiye unhonne design mein kya kiya: woh pattern chune ke baad aaye, aur pattern mein unhe rakhne ki jagah nahi thi। yeh chapter un patterns ke baare mein hai jismein unhe rakhne ki jagah hoti hai।

[BRANCH: "pattern ka matlab kya hai? protocol se iska kya farak hai? technology chune se iske kya farak hai?"]
→ वैकल्पिक 1: analogy

### pattern protocol nahi hai

ek pattern ek shape of coupling hai। ek protocol use express karne ka aaj ka tarika hai। REST, gRPC, message queues, webhooks aur file drops protocols hain; request-response, publish-subscribe, aur choreography-versus-orchestration patterns hain।

yeh distinction apni jagah earn karta hai kyoki **protocols churn hote hain aur patterns nahi**। is chapter ka vocabulary aapke har framework se puraana hai, aur unhe outlive karega।

har integration mein chaar decisions hoti hain, aur chauthi wah hai jo implicit chhod di jati hai:

| decision | options | yeh kya tay karta hai |
|---|---|---|
| **direction** | pull ya push | kaun initiate karta hai, isliye kaun reachable rehna hai |
| **timing** | synchronous ya asynchronous | jab doosri taraf slow, down ya absent ho tab kya hota hai |
| **coupling** | shared contract ya shared database | jab koi bhi taraf change hota hai tab kya toot ta hai |
| **failure ka owner** | caller retry, queue retry, ya ek insaan | jab yeh kaam nahi karta tab kaun responsible hai |

chauthi hai jo incidents banati hai, aur woh kabhi bhi likhhi nahi jati।

### synchronous request-response: default, aur uske honest limits

```text
client ──request──→ service ──response──→ client
```

synchronous request-response default hai, aur yeh sahi hai jab caller sach mein bina jawab ke aage nahi badh sakta। lekin uske costs saaf bataye gaye hain, chhipke nahi hain:

- **availability multiply hoti hai.** agar caller 99.9% hai aur dependency 99.9% hai, toh composed path ~99.8% hai — aur yeh har synchronous hop ke saath multiplicatively degrade hota hai.
- **latency add hoti hai.** har hop critical path par hai.
- **failure contagious hai.** dependency ka slowdown caller ka timeout ban jata hai, jo caller ka caller ka outage ban jata hai.
- **callee reachable hona chahiye.** partner integration mein, iska matlab kisi bhi code likhne se pehle network paths aur allowlists ke baare mein baat karna hai।

yeh kab sahi hai: caller sach mein bina jawab ke aage nahi badh sakta। yeh default lagne se kam hota hai।

### asynchronous messaging: sync jo jode hue teenon chhodna

```text
producer ──→ [queue/topic] ──→ consumer
```

asynchrony time chhodta hai — producer nahi wait karta — availability — jab message send hota hai consumer down ho sakta hai — aur identity — producer ko pata hi nahi hona chahiye kaun consume karta hai। costs bhi specific hain, aur woh woh hain jo teams underestimate karti hain:

| cost | detail |
|---|---|
| **ordering** | explicit design ke bina guaranteed nahi hai; ek hi record ke do events reverse order mein process ho sakte hain |
| **duplication** | at-least-once delivery ka matlab consumer duplicates dekhega — isliye idempotency |
| **debuggability** | failure caller par stack trace nahi hai; woh dead-letter queue mein ek message hai jise koi dekhna hoga |
| **eventual consistency** | system design ke hisaab se thodi der tak inconsistent rehta hai, aur har consumer ne yeh tolerate karna hai |

last row ek flaw nahi hai jise sorry mana jaye। yeh trade hai: aap availability aur decoupling liye, aur instant consistency ke saath payment kiya।

### naam rakhne layak patterns

| pattern | shape | kab use karna hai |
|---|---|---|
| **request-response** | caller reply ke liye block karta hai | aage badhne ke liye jawab chahiye |
| **publish-subscribe** | ek event, kai independent consumers | kai downstream systems ek fact mein interested hain |
| **webhook / callback** | callee registered URL par aapko wapas call karta hai | counterparty woh hai jise pata hai kya hua |
| **polling** | aap doosri baar sawaal karte rahete hain | counterparty koi callback nahi deta — older Indian enterprise systems mein aam haalat |
| **batch / file exchange** | periodic drops | volumes badhe hain aur latency tolerate kiya jata hai |
| **saga / compensating transaction** | explicit undo steps wala sequence | ek business process systems ke beech guzarti hai bina distributed transaction ke |
| **outbox** | state change ke saath hi event likhna hai | "event send hua" ko "record save hua" jaise reliable banana hai |

**outbox** pattern ka naam rakhna chahiye kyoki yeh woh problem solve karta hai jo log aam taur par buri tarike se solve karte hain। database mein likhna aur queue mein publish karna do operations hain; outbox ke bina woh disagree kar sakte hain, aur aapke paas save hua record rah jata hai jise koi bataya nahi, ya rollback hua record ke baare mein ek event milta hai। state change ke saath hi outbox table mein event likhna, phir use relay karna, donon ko atomic bana deta hai।

[BRANCH: "asynchronous messaging galat chune ka koi real example dikha sakte ho?"]
→ वैकल्पिक 2: examples

### contract-first, aur yeh governance ka kyun choice hai

ek integration contract woh hai jo dono taraf promise karte hain। yeh explicit aur versioned hona chahiye, ek kaaran se jo bas tidiness se nahi hai: contract woh artefact hai jo aap auditor, partner, ya regulator ke saamne istemaal kar sakte hain, ki boundary par kaunsa data cross kar raha hai dikhane ke liye:

- machine-readable spec mein contract, isliye clients generatable aur diffs time ke saath checkable
- explicit version, sirf additive changes — partner ka integration todna ek external party ke saath incident hai
- boundary par schema validation, dono taraf se
- CI mein contract tests, isliye partner ka change production tak pahunchne se pehle detect hota hai
- contract fields aur unki sensitivity ka naam batata hai — jo is chapter ke Indian-specific content ka bridge hai

### Indian integration surface

India ka enterprise integration landscape mein internationally unusual properties hain, aur woh trivia nahi hain — woh sahi pattern ko change karti hain। ek FDE ke liye paanch surfaces important hain।

**GSTN — compliance ek integration ke roop mein.** Goods and Services Tax Network wahi hai jahaan tax filing hota hai, aur most Indian businesses ke liye yeh woh integration hai jo fail nahi ho sakta। ek invoice jo report nahi hota woh compliance event hai, data-quality event nahi hai। pattern consequences: filing windows, not user actions ke liye batch aur scheduled; internal records aur portal state ke beech reconciliation ek first-class concern; miss hua filing ka statutory consequence hai isliye human tak escalate karne wala failure handling। integration ka availability requirement deadline se derive hota hai, user ki patience se nahi।

**UPI — design ke hisaab se asynchronous, jo aapko honour karna padega wala callback ke saath.** Unified Payments Interface ek real-time payment rail hai, aur architecturally yeh ek lesson hai ki callbacks kyun exist karte hain। ek payment initiate hota hai, aur outcome baad mein aata hai — payer ka bank, payee ka bank aur switch teen parties hain, aur final state request time par knowable nahi hai। aap payment ko synchronous function model nahi kar sakte jo success return karta hai। aap ise intent, pending state, aur callback jo ise resolve karta hai, is tarah model karte hain। callback idempotent hona chahiye — yeh retried hoga — authenticated — yeh spoof kiya ja sakta hai — aur reconcilable — callback jo kabhi nahi aata woh real aur common state hai, edge case nahi hai। yeh chapter ka sabse useful pattern transfer hai: **multi-party settlement wala koi bhi integration callback integration hai, request-response nahi**, upar wala protocol jaisa bhi dikhe।

**ONDC — ek protocol, platform nahi.** Open Network for Digital Commerce batata hai ki buyers aur sellers ek central system ke through nahi, independent networks ke across ek doosre kokaise dhundhte hain。 uski significance hai ki **protocol hi product hai** — participants ek specification implement karte hain aur bina central system transaction hold kare interoperate karte hain। pattern consequences: contract-first yahan optional nahi hai; specification hi integration hai。 discovery, catalogue aur order flows alag alag asynchronous exchanges hain。 aur kyoki central platform nahi hai, galti fix karne ke liye central jagah nahi hai — error handling reciprocal hona chahiye।

**Account Aggregator — consent ek architectural primitive ke roop mein.** Account Aggregator framework financial data institutions ke beech move karta hai machine-readable, revocable consent artefact ke adhaar par। ek user purpose-bound, time-bound, recipient-bound consent grant karta hai; data iski bina par flow karta hai; consent withdraw kiya ja sakta hai। yahi is chapter ka central claim hai: consent form mein ek checkbox nahi hai, woh **har data request ka structurally enforced parameter hai**。 integration consent identifier carry karna chahiye, request uski scope aur validity ke against validate hona chahiye, aur withdrawal future flow rokne ke liye propagate kar sakna chahiye। consent ko call ke pehle application logic se check karne wala architecture, ek valid consent reference bina serve karne se inkar karne wale data provider se kamjor hai。

**DigiLocker, Aadhaar aur eSign — identity documents services ke roop mein.** document-backed identity — ek baar diya gaya, copy ke bina reference se verified — yehi pattern hai。 integration implication documents store karne se references aur verification results store karne tak ka shift hai, jo aapke paas rakhne wala data aur uske saath attached obligations dono ko kam karta hai। aap jo personal data store nahi karte woh ek category hai jo aap leak nahi kar sakte, mis-retain nahi kar sakte, aur jab koi puchta hai ki yeh kahan rehti hai toh dhoondhne ki zaroorat nahi hai। reference-instead-of-copy ek privacy control hai jo accidental taur par accha architecture bhi hai।

yeh paanch kya baantte hain: default ke liye asynchronous, specification-governed, multi-party, consent- ya purpose-bound, aur statutorily consequential। in properties ko nazar mein na rakhke chuna gaya ek pattern sahi software aur galat integration hoga — jo hook mein hua bilkul wahi。

### three-layer legal stack

India ke integration constraints teenon layers se aate hain, teenon different legal characters ke saath, aur unhe ek saath confuse karna dono taraf se galat rakhta hai:

| layer | instrument | legal character | architectural consequence |
|---|---|---|---|
| statute | DPDPA §16 | binding law | transfers ke liye routing aur configuration; negative list |
| sector regulator | RBI payment data directive + Master Direction | regulated entities par binding | India-only storage; boundary par classification; outsourcing governance |
| executive scheme | IndiaAI Mission | **binding nahi hai** | build-versus-buy economics; kuch comply karne ko nahi hai |

DPDPA ek negative-list approach leta hai: personal data ko Central Government dwara restricted mana gaya desh chhod kar bahar transfer kiya ja sakta hai। yeh ek routing property hai, storage prohibition nahi — transfer destinations configuration hain, hardcoded endpoints nahi, aur list monitored hai kyoki yeh aapke architecture fix hone ke baad change ho sakti hai।

RBI ka directive payment system data ko sirf India mein store karne ko maanga karta hai — ek positive localisation requirement, stack mein strictest category। data residency topology ka property hona chahiye, policy mein promise nahi। classification boundary par hona chahiye, isliye field store ya forward hone se pehle tagged hota hai। aur third-party processors scope mein hain: payment data process karne wala offshore analytics service ek governance problem hai, sirf technical nahi।

IndiaAI Mission ek executive scheme hai, statute nahi hai। yeh private entities par koi legal obligation create nahi karti। ise compliance obligation ke roop mein treat karna ek common error hai। dated operational figure ko current ke roop mein kabhi present nahi karna chahiye — date batao ya number mat batao। aur har risk assessment mein scheme ko statute se alag karna hai।

upar se niche tak padhne par, woh table hi hook ka procurement sawal ka jawab hai, aur isliye India mein ek integration designer ko protocol ke jaise hi classification scheme chahiye।

### woh jo important hai

> **har integration boundary ke liye pucho: kaunsa data isse cross kar raha hai, kis consent ne ise authorise kiya hai, aur yeh kahan ruk jata hai?**

teen sawaal, aur un teenon ka jawab na dene wala koi bhi integration regulated environment mein ek organisational boundary cross karne ke liye taiyaar nahi hai — chahe testing mein yeh kitna accha kaam kare।

### closing — lesson 2 se pehle kya sochna hai

teen sawaal:

1. har integration kaunsi chaar decisions leta hai? kaun si almost kabhi nahi likhi jati?
2. asynchronous messaging ke chaar costs kya hain, aur eventual consistency trade hai flaw nahi kyun hai?
3. chauthi decision — failure ka owner — kyun incidents paida karti hai?

lesson 2 — reliability aur contracts — se pehle: aap ek pattern chuna hai aur jurisdiction mapped ki hai। agla yeh hai ki jab counterparty unavailable hai, contract bina warning ke change hota hai, aur organizational boundary ke across retry obligation banata hai na duplicate row — tab kya hota hai।

---

## वैकल्पिक 1: analogy

> **trigger:** "pattern ka matlab kya hai? protocol se iska kya farak hai? technology chune se iska kya farak hai?"
> **purpose:** plumbing ki analogy se integration pattern aur protocol ka difference samjhana।
> **duration:** ~2 min

ise is tarah sochiye। ek pattern plumbing ki shape hai — pipes kahan jaate hain, paani kis disha mein flow karta hai, yeh one-way pipe hai ya shared tank। ek protocol pipes ka banaya gaya material hai — copper, PVC, steel.

aap material change kar sakte hain bina shape change kiye. copper pipes aur PVC pipes dono hi paani ko ek hi disha mein ek hi rate mein carry kar sakte hain. lekin agar aap ne socha ki aapko beech mein ek tank chahiye — supply ko demand se decouple karne ke liye — toh yeh material change nahi hai, ek alag system ka varnan hai. aap ab pipe kaun sa lena hai iske baare mein varnan nahi kar rahe; aap ek alag system varnan kar rahe hain.

ab dekhiye yeh distinction practical taur par kyun important hai. socho aap ne producer aur consumer ke beech queue wala ek system design kiya — ek asynchronous shape. paanch saal baad, aapka messaging vendor band ho jata hai. aap architecture nahi todte; aap material swap karte hain. queue ek alag product ban jata hai, ya database table, ya webhook. shape — pattern — unchanged hai, kyoki yeh kabhi vendor ke baare mein nahi tha.

ab socho agar aap ne system ko ek specific protocol — REST over HTTP ke roop mein — ke around design kiya, aur aap uske liye "architecture" samajhte hain. jab protocol change hota hai, aap ko lagta hai ki aap architecture change kar rahe hain, kyoki aap inke do idea kabhi alag nahi kiye the. yeh hi trap hai: aaj ki syntax ko maan lena ki yeh durable decision hai।

toh rule yeh hai: pehle shape decide karo, aur protocol ko ek detail chhod do jise aap replace kar sakte ho. pattern apne vendor se zyada der tak jeeta hai. protocol nahi jeeta।

---

## वैकल्पिक 2: examples

> **trigger:** "asynchronous messaging galat chune ka koi real example dikha sakte ho?"
> **purpose:** production AI systems mein integration-pattern selection sahi aur galat hone ke concrete examples.
> **duration:** ~2 min

yahan integration-pattern decisions ke teen examples hain, do failures aur ek success।

**example 1: woh payment jo function nahi tha.** ek fintech company ne UPI payment ko synchronous call model kiya: `pay()` success ya failure return karta hai। testing mein yeh kaam kiya, kyoki test hamesha success immediately return karta tha। production mein, payer ka bank kabhi kabhi payment authorise karta tha lekin response kho jata tha, aur company ka system "failure" record karta tha jabki customer ka bank "success" record karta tha। mismatch paanch din baad reconciliation mein surface hua, customer complaint ke roop mein double charge ke baare mein. fix yeh tha ki payment ko ek function ke roop mein stop model karna jo answer return karta hai। payment ek intent hai, ek pending state hai, aur ek callback jo ise resolve karta hai — UPI ki architecture ke around built wahi pattern hai. lesson: multi-party settlement kabhi request-response nahi hai, upar wala protocol jaisa bhi dikhe।

**example 2: outbox jo atomic nahi tha.** ek retail company ne order apne database mein likha aur queue mein event publish kiya — do alag operations, koi outbox nahi tha. weekend outage ke dauran, write succeed hua lekin publish fail hua. jab system recover hua, order tha lekin koi downstream system ko pata nahi chala. customer paanch din intezar kiya delivery ke liye jo kabhi nahi aayi। company ka fix outbox pattern tha: event ko outbox table mein ek hi transaction mein likhna, phir transaction commit hone ke baad relay karna. ya toh dono hoga ya koi nahi hoga. lesson: "event send hua" ko "record save hua" jaise reliable hona chahiye, aur uske liye ek transaction chahiye, do nahi.

**example 3: consent jo checkbox tha.** ek lending platform ko Account Aggregator framework ke through customer ke bank statements pull karne the। pehla version ne customer consent ko application mein check kiya call ke pehle — ek caller-side `if`. platform ki security review ne isko flag kiya: agar koi aur code path ne us `if` bhula, toh provider valid consent ke bina data serve kar dega. fix enforcement provider tak le Gaya, jo serve karne se inkar karta hai agar valid, unexpired, unrevoked, scoped consent reference attach na ho. lesson: consent form mein checkbox nahi hai, woh request ka structurally enforced parameter hai — aur provider ko, caller se nahi, enforce karna chahiye.

teenon mein pattern: durable decision shape hai, syntax nahi. aap swap kar sakne wala protocol hai; ek baar reason kiya aur yeh rehne wala ek pattern hai।

---

## branching points का सारांश

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "pattern ka matlab kya hai? protocol se iska kya farak hai? technology chune se iska kya farak hai?" | शुरुवात ke baad — "pattern protocol nahi hai" se pehle | alt 1: analogy |
| 2 | "asynchronous messaging galat chune ka koi real example dikha sakte ho?" | "naam rakhne layak patterns" ke baad — "contract-first" se pehle | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | алғашқы draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
