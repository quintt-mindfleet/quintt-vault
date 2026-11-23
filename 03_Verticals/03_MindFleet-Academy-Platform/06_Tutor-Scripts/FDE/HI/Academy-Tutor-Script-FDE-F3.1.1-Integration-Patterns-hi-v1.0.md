---
title: FDE-F3.1.1 — Integration Patterns — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F3.1.1
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 1
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 6, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.1.1_Integration-Patterns.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F3.1.1: integration patterns

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F3, Unit 6, Lesson 1 — integration patterns padhati है। Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points परचालित होती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्प्ट

### शुरुवात — देश से बाहर नहीं निकाल सके वाला integration

यूज़ करें कि एक engineering team एक useful chiz bana रही है। उसका product, Indian retail E R P से customer का order records padhta है, hosted analytics service से उन्हें enrich करता है, और summary wapas करता है। यह architecture एक diagram है jo कोई भी approve karega:

> *(ऑडियो व्याख्या)*: डेटा पाइपलाइन में: ऑन-प्रेमाइज़ ई आर पी से डेटा इंटीग्रेशन सर्विस के ज़रिए होस्टेड एनालिटिक्स A P I तक सुरक्षित रूप से पहुँचता है।


यह kaam करता है। achhe से test हुआ है। phir procurement ise wapas कर देता है, और कारण एक ही sentence है: *"analytics service kis desh में है, और यह कौन सा payment data देखता है?"*

team का pehla jawab यह है की analytics service सिर्फ़ order data received करता है — amounts, SKUs, timestamps — card numbers ya bank details नहीं। उन्हें lage की यह सवाल खत्म कर देगा। इसका नहीं हुआ, do aise kaarano से jo unhone पहले kabhi नहीं dekhe the:

पहले, classification उनकी नहीं है। India के R B I का payment system data storage का directive, payment system data को सिर्फ़ India में store करने को maanga करता है। derived summary ya aggregated total "payment system data" mana jata है ya नहीं, यह engineer की intuition से नहीं, एक regulatory definition के सवाल है — और jis architecture का isko jawab नहीं देना, use redesign करना padega taki यह jawab unnecessary ho jaye।

Doosra, data bas "customer का" नहीं है। India के Digital Personal Data Protection Act के tahat, personal data एक lawful basis पर move होता है, और cross-border transfer permitted है Central Government dwara restricted mana गया desh chhod कर। यह एक negative list है — operationally adequacy regime से आसान, और ongoing monitoring की ज़रूरत है, kyoki list आपके architecture theek होने के बाद भी change ho सकती है।

दोनों constraints aam हैं। दोनों India में बनाने के aam suchna हैं। लेकिन dekhiye unhonne design में क्या किया: वह pattern chune के बाद आए, और pattern में उन्हें rakhne की जगह नहीं थी। यह chapter un patterns के baare में है जिसमें उन्हें rakhne की जगह होती है।

[BRANCH: "pattern ka matlab kya hai? protocol se iska kya farak hai? technology chune se iske kya farak hai?"]
→ वैकल्पिक 1: analogy

### pattern protocol nahi hai

एक pattern एक shape of coupling है। एक protocol use express करने का aaj का tarika है। Rest, gRPC, message queues, webhooks और file drops protocols हैं; request-response, publish-subscribe, और choreography-versus-orchestration patterns हैं।

यह distinction अपनी जगह earn करता है kyoki **protocols churn होते हैं और patterns नहीं**। is chapter का vocabulary आपके har framework से puraana है, और उन्हें outlive karega।

har integration में चार decisions होती हैं, और chauthi wah है jo implicit chhod di jati है:

| decision | options | यह क्या tay करता है |
|---|---|---|
| **direction** | pull ya push | कौन initiate करता है, इसलिए कौन reachable rehna है |
| **timing** | synchronous ya asynchronous | jab doosri taraf slow, down ya absent ho tab क्या होता है |
| **coupling** | shared contract ya shared database | jab कोई भी taraf change होता है tab क्या toot ta है |
| **failure का owner** | caller retry, queue retry, ya एक insaan | jab यह kaam नहीं करता tab कौन responsible है |

chauthi है jo incidents banati है, और वह kabhi भी likhhi नहीं jati।

### synchronous request-response: default, aur uske honest limits

> *(ऑडियो व्याख्या)*: कोड ब्लॉक में परिभाषित लॉजिक (`client ──request──→ service ──response──→ client`) सिस्टम के लिए एक सख्त नियम और डेटा कॉन्ट्रैक्ट स्थापित करता है।


synchronous request-response default है, और यह सही है jab caller sach में बिना jawab के आगे नहीं badh सकता। लेकिन उसके costs saaf bataye गए हैं, chhipke नहीं हैं:

- **availability multiply होती है.** अगर caller 99.9% है और dependency 99.9% है, तो composed path ~99.8% है — और यह har synchronous hop के साथ multiplicatively degrade होता है।
- **latency add होती है.** har hop critical path पर है।
- **failure contagious है.** dependency का slowdown caller का timeout ban jata है, jo caller का caller का outage ban jata है।
- **callee reachable होना चाहिए.** partner integration में, इसका मतलब किसी भी code likhne से पहले network paths और allowlists के baare में baat करना है।

यह कब सही है: caller sach में बिना jawab के आगे नहीं badh सकता। यह default lagne से कम होता है।

### asynchronous messaging: sync jo jode hue teenon chhodna

> *(ऑडियो व्याख्या)*: कोड ब्लॉक में परिभाषित लॉजिक (`producer ──→ [queue/topic] ──→ consumer`) सिस्टम के लिए एक सख्त नियम और डेटा कॉन्ट्रैक्ट स्थापित करता है।


asynchrony time chhodta है — producer नहीं wait करता — availability — jab message send होता है consumer down ho सकता है — और identity — producer को pata ही नहीं होना चाहिए कौन consume करता है। costs भी specific हैं, और वह वह हैं jo teams underestimate करती हैं:

| cost | detail |
|---|---|
| **ordering** | explicit design के बिना guaranteed नहीं है; एक ही record के do events reverse order में process ho सकते हैं |
| **duplication** | at-least-once delivery का मतलब consumer duplicates dekhega — इसलिए idempotency |
| **debuggability** | failure caller पर stack trace नहीं है; वह dead-letter queue में एक message है jise कोई देखना होगा |
| **eventual consistency** | system design के hisaab से थोड़ी der तक inconsistent rehta है, और har consumer ne यह tolerate करना है |

last row एक flaw नहीं है jise sorry mana jaye। यह trade है: aap availability और decoupling लिए, और instant consistency के साथ payment किया।

### naam rakhne layak patterns

| pattern | shape | कब use करना है |
|---|---|---|
| **request-response** | caller reply के लिए block करता है | आगे badhne के लिए jawab चाहिए |
| **publish-subscribe** | एक event, kai independent consumers | kai downstream systems एक fact में interested हैं |
| **webhook / callback** | callee registered URL पर आपको wapas call करता है | counterparty वह है jise pata है क्या हुआ |
| **polling** | aap doosri baar sawaal करते rahete हैं | counterparty कोई callback नहीं देता — older Indian enterprise systems में aam haalat |
| **batch / file exchange** | periodic drops | volumes badhe हैं और latency tolerate किया jata है |
| **saga / compensating transaction** | explicit undo steps वाला sequence | एक business process systems के बीच guzarti है बिना distributed transaction के |
| **outbox** | state change के साथ ही event likhna है | "event send हुआ" को "record save हुआ" जैसे reliable banana है |

**outbox** pattern का naam रखना चाहिए kyoki यह वह problem solve करता है jo log aam taur पर buri tarike से solve करते हैं। database में likhna और queue में publish करना do operations हैं; outbox के बिना वह disagree कर सकते हैं, और आपके पास save हुआ record rah jata है jise कोई बताया नहीं, ya rollback हुआ record के baare में एक event मिलता है। state change के साथ ही outbox table में event likhna, phir use relay करना, donon को atomic bana देता है।

[BRANCH: "asynchronous messaging galat chune ka koi real example dikha sakte ho?"]
→ वैकल्पिक 2: examples

### contract-first, aur yeh governance ka kyun choice hai

एक integration contract वह है jo दोनों taraf promise करते हैं। यह explicit और versioned होना चाहिए, एक कारण से jo bas tidiness से नहीं है: contract वह artefact है jo aap auditor, partner, ya regulator के saamne istemaal कर सकते हैं, की boundary पर कौन सा data cross कर रहा है dikhane के लिए:

- machine-readable spec में contract, इसलिए clients generatable और diffs time के साथ checkable
- explicit version, सिर्फ़ additive changes — partner का integration todna एक external party के साथ incident है
- boundary पर schema validation, दोनों taraf से
- CI में contract tests, इसलिए partner का change production तक pahunchne से पहले detect होता है
- contract fields और उनकी sensitivity का naam बताता है — jo is chapter के Indian-specific content का bridge है

### Indian integration surface

India का enterprise integration landscape में internationally unusual properties हैं, और वह trivia नहीं हैं — वह सही pattern को change करती हैं। एक F D E के लिए पाँच surfaces important हैं।

**GSTN — compliance एक integration के roop में.** Goods and Services Tax Network wahi है jahaan tax filing होता है, और most Indian businesses के लिए यह वह integration है jo fail नहीं ho सकता। एक invoice jo report नहीं होता वह compliance event है, data-quality event नहीं है। pattern consequences: filing windows, not user actions के लिए batch और scheduled; internal records और portal state के बीच reconciliation एक first-class concern; miss हुआ filing का statutory consequence है इसलिए human तक escalate करने वाला failure handling। integration का availability requirement deadline से derive होता है, user की patience से नहीं।

**UPI — design के hisaab से asynchronous, jo आपको honour करना padega वाला callback के साथ.** Unified Payments Interface एक real-time payment rail है, और architecturally यह एक lesson है की callbacks क्यों exist करते हैं। एक payment initiate होता है, और outcome बाद में आता है — payer का bank, payee का bank और switch तीन parties हैं, और final state request time पर knowable नहीं है। aap payment को synchronous function model नहीं कर सकते jo success return करता है। aap ise intent, pending state, और callback jo ise resolve करता है, is तरह model करते हैं। callback idempotent होना चाहिए — यह retried होगा — authenticated — यह spoof किया जा सकता है — और reconcilable — callback jo kabhi नहीं आता वह real और common state है, edge case नहीं है। यह chapter का सबसे useful pattern transfer है: **multi-party settlement वाला कोई भी integration callback integration है, request-response नहीं**, ऊपर वाला protocol jaisa भी dikhe।

**ONDC — एक protocol, platform नहीं.** Open Network for Digital Commerce बताता है की buyers और sellers एक central system के through नहीं, independent networks के across एक doosre kokaise dhundhte हैं।  उसकी significance है की **protocol ही product है** — participants एक specification implement करते हैं और बिना central system transaction hold kare interoperate करते हैं। pattern consequences: contract-first यहाँ optional नहीं है; specification ही integration है।  discovery, catalogue और order flows alag alag asynchronous exchanges हैं।  और kyoki central platform नहीं है, galti fix करने के लिए central जगह नहीं है — error handling reciprocal होना चाहिए।

**Account Aggregator — consent एक architectural primitive के roop में.** Account Aggregator framework financial data institutions के बीच move करता है machine-readable, revocable consent artefact के adhaar पर। एक user purpose-bound, time-bound, recipient-bound consent grant करता है; data इसकी बिना पर flow करता है; consent withdraw किया जा सकता है। yahi is chapter का central claim है: consent form में एक checkbox नहीं है, वह **har data request का structurally enforced parameter है**।  integration consent identifier carry करना चाहिए, request उसकी scope और validity के against validate होना चाहिए, और withdrawal future flow rokne के लिए propagate कर sakna चाहिए। consent को call के पहले application logic से check करने वाला architecture, एक valid consent reference बिना serve करने से inkar करने वाले data provider से kamjor है। 

**DigiLocker, Aadhaar और eSign — identity documents services के roop में.** document-backed identity — एक baar दिया गया, copy के बिना reference से verified — yehi pattern है।  integration implication documents store करने से references और verification results store करने तक का shift है, jo आपके पास rakhne वाला data और उसके साथ attached obligations दोनों को कम करता है। aap jo personal data store नहीं करते वह एक category है jo aap leak नहीं कर सकते, mis-retain नहीं कर सकते, और jab कोई पूछता है की यह कहाँ rehti है तो dhoondhne की ज़रूरत नहीं है। reference-instead-of-copy एक privacy control है jo accidental taur पर accha architecture भी है।

यह पाँच क्या baantte हैं: default के लिए asynchronous, specification-governed, multi-party, consent- ya purpose-bound, और statutorily consequential। in properties को nazar में na rakhke chuna गया एक pattern सही software और गलत integration होगा — jo hook में हुआ bilkul wahi। 

### three-layer legal stack

India के integration constraints teenon layers से आते हैं, teenon different legal characters के साथ, और उन्हें एक साथ confuse करना दोनों taraf से गलत रखता है:

| layer | instrument | legal character | architectural consequence |
|---|---|---|---|
| statute | D P D P A §16 | binding law | transfers के लिए routing और configuration; negative list |
| sector regulator | R B I payment data directive + Master Direction | regulated entities पर binding | India-only storage; boundary पर classification; outsourcing governance |
| executive scheme | IndiaAI Mission | **binding नहीं है** | build-versus-buy economics; कुछ comply करने को नहीं है |

D P D P A एक negative-list approach लेता है: personal data को Central Government dwara restricted mana गया desh chhod कर बाहर transfer किया जा सकता है। यह एक routing property है, storage prohibition नहीं — transfer destinations configuration हैं, hardcoded endpoints नहीं, और list monitored है kyoki यह आपके architecture fix होने के बाद change ho सकती है।

R B I का directive payment system data को सिर्फ़ India में store करने को maanga करता है — एक positive localisation requirement, stack में strictest category। data residency topology का property होना चाहिए, policy में promise नहीं। classification boundary पर होना चाहिए, इसलिए field store ya forward होने से पहले tagged होता है। और third-party processors scope में हैं: payment data process करने वाला offshore analytics service एक governance problem है, सिर्फ़ technical नहीं।

IndiaAI Mission एक executive scheme है, statute नहीं है। यह private entities पर कोई legal obligation create नहीं करती। ise compliance obligation के roop में treat करना एक common error है। dated operational figure को current के roop में kabhi present नहीं करना चाहिए — date batao ya number mat batao। और har risk assessment में scheme को statute से alag करना है।

ऊपर से niche तक padhne पर, वह table ही hook का procurement सवाल का jawab है, और इसलिए India में एक integration designer को protocol के जैसे ही classification scheme चाहिए।

### woh jo important hai

> **har integration boundary के लिए pucho: कौन सा data इससे cross कर रहा है, kis consent ne ise authorise किया है, और यह कहाँ ruk jata है?**

तीन sawaal, और un teenon का jawab na dene वाला कोई भी integration regulated environment में एक organisational boundary cross करने के लिए taiyaar नहीं है — chahe testing में यह kitna accha kaam kare।

### closing — lesson 2 se pehle kya sochna hai

तीन sawaal:

1. har integration कौन सी चार decisions लेता है? कौन si almost kabhi नहीं likhi jati?
2. asynchronous messaging के चार costs क्या हैं, और eventual consistency trade है flaw नहीं क्यों है?
3. chauthi decision — failure का owner — क्यों incidents paida करती है?

lesson 2 — reliability और contracts — से पहले: aap एक pattern chuna है और jurisdiction mapped की है। agla यह है की jab counterparty unavailable है, contract बिना warning के change होता है, और organizational boundary के across retry obligation banata है na duplicate row — tab क्या होता है।

---

## वैकल्पिक 1: analogy

> **trigger:** "pattern का मतलब क्या है? protocol से इसका क्या farak है? technology chune से इसका क्या farak है?"
> **purpose:** plumbing की analogy से integration pattern और protocol का difference samjhana।
> **duration:** ~2 min

ise is तरह sochiye। एक pattern plumbing की shape है — pipes कहाँ जाते हैं, paani kis disha में flow करता है, यह one-way pipe है ya shared tank। एक protocol pipes का बनाया गया material है — copper, PVC, steel.

aap material change कर सकते हैं बिना shape change किए। copper pipes और PVC pipes दोनों ही paani को एक ही disha में एक ही rate में carry कर सकते हैं। लेकिन अगर aap ne सोचा की आपको बीच में एक tank चाहिए — supply को demand से decouple करने के लिए — तो यह material change नहीं है, एक alag system का varnan है। aap अब pipe कौन sa लेना है इसके baare में varnan नहीं कर रहे; aap एक alag system varnan कर रहे हैं।

अब dekhiye यह distinction practical taur पर क्यों important है। socho aap ne producer और consumer के बीच queue वाला एक system design किया — एक asynchronous shape. पाँच saal बाद, आपका messaging vendor band ho jata है। aap architecture नहीं todte; aap material swap करते हैं। queue एक alag product ban jata है, ya database table, ya webhook. shape — pattern — unchanged है, kyoki यह kabhi vendor के baare में नहीं था।

अब socho अगर aap ne system को एक specific protocol — Rest over H T T P के roop में — के around design किया, और aap उसके लिए "architecture" समझते हैं। jab protocol change होता है, aap को लगता है की aap architecture change कर रहे हैं, kyoki aap इनके do idea kabhi alag नहीं किए the. यह ही trap है: aaj की syntax को maan लेना की यह durable decision है।

तो rule यह है: पहले shape decide करें, और protocol को एक detail chhod do jise aap replace कर सकते ho. pattern अपने vendor से ज़्यादा der तक jeeta है। protocol नहीं jeeta।

---

## वैकल्पिक 2: examples

> **trigger:** "asynchronous messaging गलत chune का कोई real example dikha सकते ho?"
> **purpose:** production A I systems में integration-pattern selection सही और गलत होने के concrete examples.
> **duration:** ~2 min

यहाँ integration-pattern decisions के तीन examples हैं, do failures और एक success।

**example 1: वह payment jo function नहीं था.** एक fintech company ne UPI payment को synchronous call model किया: `pay()` success ya failure return करता है। testing में यह kaam किया, kyoki test hamesha success immediately return करता था। production में, payer का bank kabhi kabhi payment authorise करता था लेकिन response kho jata था, और company का system "failure" record करता था jabki customer का bank "success" record करता था। mismatch पाँच din बाद reconciliation में surface हुआ, customer complaint के roop में double charge के baare में। fix यह था की payment को एक function के roop में stop model करना jo answer return करता है। payment एक intent है, एक pending state है, और एक callback jo ise resolve करता है — UPI की architecture के around built wahi pattern है। lesson: multi-party settlement kabhi request-response नहीं है, ऊपर वाला protocol jaisa भी dikhe।

**example 2: outbox jo atomic नहीं था.** एक retail company ne order अपने database में likha और queue में event publish किया — do alag operations, कोई outbox नहीं था। weekend outage के dauran, write succeed हुआ लेकिन publish fail हुआ। jab system recover हुआ, order था लेकिन कोई downstream system को pata नहीं चला। customer पाँच din intezar किया delivery के लिए jo kabhi नहीं आई। company का fix outbox pattern था: event को outbox table में एक ही transaction में likhna, phir transaction commit होने के बाद relay करना। ya तो दोनों होगा ya कोई नहीं होगा। lesson: "event send हुआ" को "record save हुआ" जैसे reliable होना चाहिए, और उसके लिए एक transaction चाहिए, do नहीं।

**example 3: consent jo checkbox था.** एक lending platform को Account Aggregator framework के through customer के bank statements pull करने the। pehla version ne customer consent को application में check किया call के पहले — एक caller-side `if`. platform की security review ne isko flag किया: अगर कोई और code path ne us `if` bhula, तो provider valid consent के बिना data serve कर देगा। fix enforcement provider तक le गया, jo serve करने से inkar करता है अगर valid, unexpired, unrevoked, scoped consent reference attach na ho. lesson: consent form में checkbox नहीं है, वह request का structurally enforced parameter है — और provider को, caller से नहीं, enforce करना चाहिए।

teenon में pattern: durable decision shape है, syntax नहीं। aap swap कर sakne वाला protocol है; एक baar reason किया और यह rehne वाला एक pattern है।

---

## branching points का सारांश

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "pattern का मतलब क्या है? protocol से इसका क्या farak है? technology chune से इसका क्या farak है?" | शुरुवात के बाद — "pattern protocol नहीं है" से पहले | alt 1: analogy |
| 2 | "asynchronous messaging गलत chune का कोई real example dikha सकते ho?" | "naam rakhne layak patterns" के बाद — "contract-first" से पहले | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहले draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
