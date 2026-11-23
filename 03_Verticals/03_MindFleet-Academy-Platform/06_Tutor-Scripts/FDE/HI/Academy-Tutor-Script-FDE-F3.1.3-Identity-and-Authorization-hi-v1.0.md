---
title: FDE-F3.1.3 — Identity and Authorization — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F3.1.3
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 3
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 6, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.1.3_Identity-and-Authorization.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F3.1.3: identity aur authorization

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F3, Unit 6, Lesson 3 — identity और authorization padhati है। Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points परचालित होती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्प्ट

### शुरुवात — woh check jo jaldi chal gaya

invoice fetch करने के लिए एक endpoint यह करता है:

> *(ऑडियो व्याख्या)*: मल्टी-टेनेंट सुरक्षा में: टेनेंट आई डी कभी भी क्लाइंट इनपुट से नहीं मानी जाती, बल्कि सत्यापित टोकन से निकाल कर डेटाबेस क्वेरी में बाइंड की जाती है।


यह duniya में सबसे common authorization code shape है, और यह capable logon ne likha है। इसमें चार alag defects हैं, jinmein से कोई भी review में bug नहीं लगता।

पहले, permission decide होने से पहले record read होता है। comparison chalne तक, record process की memory में होता है। पहले established rule: validate, phir authorise, phir act. पहले read करने का मतलब यह है की aisi code path exist करती है जिसमें doosre tenant का data load हुआ, और us path में बाद के har defect एक leak है।

doosra, error do alag situations distinguish करता है। "है, लेकिन आपका नहीं है" के लिए `403 Forbidden` और "है नहीं" के लिए `404 Not Found` milkar एक existence oracle banate हैं। jo attacker उन्हें alag कर सकता है वह invoice IDs में enumerating कर सकता है।

teesra, check एक function में एक statement है। jo भी invoices query करता है और यह line bhulta है वह breach है। har call site पर yaad rakhne वाली authorization वह authorization है jo एक जगह bhula jayegi.

chautha, और सबसे कम dikhne वाला — query में tenant predicate नहीं है। सही fix fetch के बाद एक better `if` नहीं है। यह एक aisi query है jo doosre tenant की row kabhi return नहीं कर सकती, kyoki database inkar करता है।

वह chautha point ही chapter है।

[BRANCH: "authentication aur authorization mein kya farak hai? main in dono ko ek saath istemal sun raha hoon."]
→ वैकल्पिक 1: analogy

### authentication ek claim hai, authorization ek decision hai

do sawaal, alag rakhe गए हैं:

| पूछा गया sawaal | इसका jawab क्या है | fail का मतलब |
|---|---|---|
| यह कौन है? | authentication — credentials, token, certificate | aap एक unknown entity से baat कर रहे ho |
| यह क्या कर सकता है? | authorization — subject, action, resource पर policy | एक known entity ne वह किया jo वह नहीं करना चाहिए था |

यह routine taur पर conflate किए jate हैं kyoki token दोनों carry करता है। एक J W T आपको *who* का signed assertion देता है और permissions *dikhne वाली* claims jo milakar हैं। un claims को authorization decision के roop में treat करना एक category error है एक specific consequence के साथ: **token में claim token minted करने पर किया गया statement है; decision आपके आगे khade request के baare में एक judgement है.**

एक ghanta पहले minted token `role: admin` kehta है की subject एक ghanta पहले admin था। क्या वह *is* record delete करना चाहिए — jo doosre tenant के लिए है और legal hold के under है — वह token में नहीं है।

> **Token bhoole-kaal का sabut है। Authorization aaj का decision है.**

तीन models हैं, और har एक alag kaam के लिए है:

| model | क्या पर decide करता है | strength | weakness |
|---|---|---|---|
| **rbac** — role-based | subject का role | simple, auditable, samajh में aataa है | coarse; exceptions jamne पर role explosion |
| **abac** — attribute-based | subject, resource, action, context की attributes | fine-grained; real policy express करता है | reason करना hard; policy code ban jata है |
| **rebac** — relationship-based | resource से subject का relationship | hierarchies और sharing के लिए natural | consistent rehne के लिए relationship store चाहिए |

practical position: coarse gate के लिए rbac, fine के लिए abac ya relationship checks. role "यह insaan invoices read कर सकता है" kehta है; attribute comparison "और सिर्फ़ अपने distributor के, open period में, approved network से invoices" kehta है। यह farak tenancy में सबसे ज़्यादा matter करता है, जहाँ coarse jawab hamesha yes होता है और fine jawab sab कुछ decide करता है।

### decision kahan hona chahiye

तीन placements, reliability के badhte हुए tawarikh में:

| placement | क्या is पर enforce होता है | क्या is से defeat होता है |
|---|---|---|
| har call site पर application code | discipline | एक bhula check, एक नया endpoint |
| shared middleware ya policy layer | एक single implementation | layer को bypass करने वाला कोई भी path — job, script, replica |
| data store | database engine | store के through jaane वाला कुछ भी नहीं |

teesra kabhi भी available नहीं है; यह use होने से ज़्यादा baar available होता है। जहाँ store enforce कर सकता है, store को करना चाहिए, kyoki store har read और write के through jaane वाला saaf chiz है।

तीन layers of check paranoia नहीं है; यह acknowledgement है की har layer alag tarike से fail होता है:

| layer | यह क्या pakadta है | यह कब fail होता है |
|---|---|---|
| edge — token validation, gateway | unauthenticated और malformed requests | गलत tenant का valid token |
| application — policy check | aise subject की requests जिसका role नहीं है | check bypass करने वाला नया path |
| data — row-level predicate | tenant context के बिना कोई भी query | context kabhi set नहीं हुआ |

layers redundant नहीं हैं। har एक वह class pakadta है jo doosre नहीं pakadte, और teesra वह pakadta है jo code review नहीं pakad सकता: कोई aisa endpoint jo agle quarter में कोई add करता है।

### tenancy: woh boundary jo yaad rakhi nahi jani chahiye

single-tenant system में, authorization bug एक customer के data को उनके अपने users के saamne expose करता है। multi-tenant system में, यह har customer को doosre customer के saamne expose करता है। blast radius आपके पास exist करते tenants की ginti का function है, इसलिए **risk आपके product के safal होने पर kadi भी badhti है** — और यह chupke से badhti है, kyoki code नहीं badla.

wahi asimiyat है jis wajah से tenancy को अपनी entry चाहिए, na की authorization के नीचे एक paragraph.

### context establish hona chahiye, pass nahi

common design `tenant_id` payload ya query string में लेती है, और client को अपनी asliyat पर sach maineya जगह है:

> *(ऑडियो व्याख्या)*: कोड ब्लॉक में परिभाषित लॉजिक (`tenant = request.json["tenant_id"]`) सिस्टम के लिए एक सख्त नियम और डेटा कॉन्ट्रैक्ट स्थापित करता है।


यह एक client-controlled authorization boundary है, और isko doosre tareeqe से kehna है की कोई boundary ही नहीं है। सही shape tenant को verified token से server पर establish करता है, और client से set किया गया कुछ भी नहीं:

> *(ऑडियो व्याख्या)*: कोड ब्लॉक में परिभाषित लॉजिक (`request → verify token → resolve tenant from token → bind tenant context → query`) सिस्टम के लिए एक सख्त नियम और डेटा कॉन्ट्रैक्ट स्थापित करता है।


platform का is rule का version blunt है और yaad rakhne layak है: **tenant assignment server-side है, और client-supplied tenant identifiers को ignore किया jata है.** ignore, validate नहीं — kyoki client के अपने tenancy के claim को validate करना abhi भी claim को input chhod देता है।

row-level security tenancy predicate को query पर नहीं, table पर attach करता है:

> *(ऑडियो व्याख्या)*: डेटाबेस स्तर पर रो-लेवल सिक्योरिटी: टेनेंट आइसोलेशन पॉलिसी यह सुनिश्चित करती है कि केवल करंट टेनेंट का ही डेटा लोड हो सके।


`invoices` के against har query — application से, report से, connection role share करने वाला ad-hoc script से — database से filter होता है। bhulne वाला कोई भी code path नहीं है, kyoki engine को bypass का कोई path नहीं है।

setup के लिए यह worth है इसलिए teenon properties हैं। यह **fail-closed** है — missing tenant context को no rows देना चाहिए, sabhi rows नहीं। यह aise paths cover करता है jo aap नहीं likhe the — migration scripts, analytics jobs, future services boundary को इसके baare में jaane बिना inherit करते हैं। और यह schema artefact के roop में auditable है — "मुझे tenancy policy dikhao" एक sawaal है एक file का jawab, na की handlers के across grep.

do limits batani हैं। row-level security database के लिए apply होती है, इसलिए database से बाहर jaane वाला कुछ भी — export, cache, log, message — boundary को उसके साथ chhod देता है, और उसके लिए अपना control चाहिए। और यह connection के role पर भी depend करता है jo administrative bypass नहीं है, kyoki superuser role policies को pura ignore करता है।

### audit control ka ek hissa hai

authorization decisions recorded होनी चाहिए, और required record narrow है: subject, action और resource, decision, evaluate किया गया policy ya rule, tenant context. record के बिना denial एक aisa event है jise कोई investigate नहीं कर सकता। record के बिना allowance एक aisa action है jise कोई attribute नहीं कर सकता। दोनों likhne me कम हैं, और बाद में dobara बनाने me mahenga हैं।

### application code mein authorization suggestion hai kyun

application-level authorization एक convention है, और conventions yaad rakhne तक hold करती हैं — har call site पर har author ne yaad रखा, hamesha, deadline के under, pichhle mahine join करने वाले किसी के likha हुआ code में भी। यह developers की kritika नहीं है। यह mechanism की properties के baare में एक observation है: एक control जिसका सही होना uniformly apply होने से dependent है, वह control probabilistically fail होता है, और probability codebase के size के साथ compound होती है।

remedy ज़्यादा discipline नहीं है। यह control को aisi layer में move करना है जहाँ bhulna impossible ho:

| control | is पर depend करता है | fail होता है |
|---|---|---|
| "filter करना yaad रखना" वाला एक comment | read होना | foran |
| har किसी को call करना padne वाला shared helper | har जगह call होना | jab कोई path use नहीं करता |
| har route पर middleware | route इसके through register होना | jobs, scripts, replicas के लिए |
| database policy | कुछ नहीं — यह engine है | सिर्फ़ privilege से bypass ho तो |

progression "remembered" से "structural" तक है, और har kadam possible defects के class में real reduction है।

तीन honest limits, kyoki एक security chapter jo pura होना claim करती है वह aisi नहीं है। यह store से बाहर jaane वाला data protect नहीं करती — exports, caches, logs, message payloads, backups sab boundary cross करते हैं, और har एक के लिए अपना control चाहिए। यह policy decide नहीं करती — perfectly enforced और गलत likha हुआ policy, perfectly enforced गलत jawab है। और यह human path cover नहीं करती — support tooling, administrative consoles, direct database access, real-world cross-tenant exposure के सबसे common sources, और उनमें से कोई भी application code path नहीं है।

वह teesra limit सबसे jaada security conversations honest taur पर खत्म करता है। आपके banaye हुए system, उसके least-audited human access के जैसे ही private है।

[BRANCH: "cross-tenant data leak ka koi real example dikha sakte ho?"]
→ वैकल्पिक 2: examples

### woh jo important hai

> **tenancy boundary एक check नहीं है jo aap करते ho. यह एक जगह है जहाँ data read नहीं किया जा सकता.**

is chapter में baki sab us sentence के around का structure है। `if` statement, middleware, audit record — har एक useful है, और har एक engine apply करता है वह predicate से kamjor है jo table के against abhi भी chalne वाली har query पर apply होता है।

और किसी भी audit में carry करने layak corollary है: boundary structural होने पर, suhana sawaal "code सही है" नहीं rehta, और "boundary के aas पास jaane वाला credential कौन pakadta है" ban jata है।

### closing — unit 7 se pehle kya sochna hai

तीन sawaal:

1. fetch-then-compare pattern में चार defects का naam batao. कौन si code review में invisible है?
2. cross-tenant resource के लिए `403` के bajaye `404` return करने की क्या ज़रूरत है?
3. validate हुआ tenant identifier और ignore हुआ tenant identifier में क्या farak है?

unit 7 — boundaries और deployment shape — से पहले: आपके पास अब pata है कौन integration invoke कर सकता है, और boundary कहाँ है। agla यह है की यह decisions code की properties के roop में rehna band कर देती हैं और वह topology की properties ban jati हैं jo किसी को operate करना padega — क्या alag होना चाहिए, और har hissa kis region में ruk jata है।

---

## वैकल्पिक 1: analogy

> **trigger:** "authentication और authorization में क्या farak है? main in दोनों को एक साथ istemal sun रहा hoon."
> **purpose:** building-access analogy से authentication और authorization का difference samjhana.
> **duration:** ~2 min

ise is तरह sochiye. aap एक secure office building में आते ho. front desk पर, aap एक government-issued ID dikhao. guard check करता है, देखता है की valid है, और आपको lobby में letting in करता है। वह authentication है — आपका pehchaan establish करना।

अब aap "Finance Records" naam के darwaje तक जाते ho. आपके पास valid ID है, तो aap authentication pass कर chuke ho. लेकिन darwaje पर एक keycard reader है, और आपका badge सिर्फ़ Engineering floor तक access grant करता है। reader laal bajta है। aap authenticated हैं — building को pata है की aap कौन हैं — लेकिन aap is room में enter करने के लिए authorised नहीं हैं। वह authorization है — एक known vyakti क्या कर सकता है यह decide करना।

यहाँ confusion aane वाला part है। kai systems आपको एक single card देते हैं jo आपकी pehchaan prove करना और आपके permitted floors encode करना दोनों करता है। kyoki एक artefact दोनों kaam करता है, log do sawaal एक साथ collapse कर देते हैं। लेकिन वह asliyat में do alag sawaal हैं, alag waqt पर jawab दिए जाते हैं, alag failure modes के साथ।

card pehchaan को *issue किए jaane पर* prove करता है। authorization *abhi, is darwaje* के baare में एक decision है। आपके card में "Engineering" likha और pichhle saal issue किया गया है, तो socho. वह आपके pichhle saal Engineering employee होने का valid sabut है। क्या आपको aaj Finance darwaje में enter करना चाहिए — jo merger के बाद अब किसी doosri company के पास है — वह card में नहीं है। card bhoole-kaal का sabut है। darwaje का reader aaj का decision लेता है।

इसलिए `role: admin` वाला token, authorization decision नहीं है। token subject admin होने पर minted किया गया था। क्या वह *is* record delete कर सकता है — jo अब doosre tenant के पास है और legal hold के under है — वह alag mtishna है, abhi, system के आगे khade resource के against किया जा रहा है। authentication "कौन sawaal puch रहा है" का jawab देता है। authorization "क्या यह khaas vyakti यह khaas kaam, is khaas cheez पर, abhi कर सकता है" का jawab देता है।

---

## वैकल्पिक 2: examples

> **trigger:** "cross-tenant data leak का कोई real example dikha सकते ho?"
> **purpose:** production systems में cross-tenant authorization failures के concrete examples.
> **duration:** ~2 min

यहाँ cross-tenant failures के तीन real examples हैं, और har एक क्या sikhata है।

**example 1: enumerable invoice IDs.** एक billing platform ne customer से doosre tenant का invoice request करने पर `403 Forbidden` return किया, और invoice नहीं होने पर `404 Not Found`. एक attacker ne invoice IDs 10000, 10001, 10002 और आगे पर एक script likha. `403` का मतलब "है, आपका नहीं है"; `404` का मतलब "है नहीं". एक ghante में, attacker ne thousands of valid invoice IDs enumerating कर लिए। platform का fix यह था की दोनों cases के लिए `404` return करना — attacker को "आपके लिए available नहीं है" के बाहर कुछ नहीं मिला। lesson: cross-tenant fetch और asliyat में missing resource एक ही roop में dikhayi देना चाहिए, नहीं तो farak एक enumeration oracle है।

**example 2: bhula हुआ filter.** एक SaaS analytics platform ne tenants को har query handler में एक filter से alag किया। har handler में wahi line थी: `WHERE tenant_id = current_tenant`. एक handler — pichhle hafta join किए huye किसी developer ne jodi हुई एक नई report — filter bhul गया। पाँच mahine तक, कोई भी tenant report ID को guess karke doosre tenant के report data dekh सकता था। platform का fix phir से har handler को review करना नहीं था। usne tenant predicate को database में row-level security policy तक move किया, इसलिए table के against har query engine से filter होती है — उसकी बिना dekhi हुई एक भी नया path भी boundary को inherit कर लेगा। lesson: एक जगह yaad rakhne वाली authorization, एक जगह bhula jayegi; skip कर sakne वाला control skip किया jayega.

**example 3: client-supplied tenant.** एक multi-tenant tool ne tenant identifier request payload से लिया: `tenant = request.json["tenant_id"]`. एक customer ne अपने tenant ID को doosre customer के ID में set किया, और system doosre customer के data return किया — kyoki वह client के claim पर trust करता था। platform का fix यह था की verified token से server पर tenant resolve करना, और client-supplied tenant identifier को pura ignore करना। lesson: client से validate किया हुआ tenant identifier abhi भी client-controlled boundary है; सही shape tenancy server-side establish करना है, client set कर sakne वाला एक source से।

teenon में pattern: failure missing check नहीं था। वह गलत layer में rehne वाली एक control था — code में yaad rakhne के लिए, client से trust करने के लिए, ya response में distinguish करने के लिए। fix hamesha control को aisi layer में move करना है जहाँ bhulna ya forge करना एक option नहीं है।

---

## branching points का सारांश

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "authentication और authorization में क्या farak है? main in दोनों को एक साथ istemal sun रहा hoon." | शुरुवात के बाद — "authentication एक claim है, authorization एक decision है" से पहले | alt 1: analogy |
| 2 | "cross-tenant data leak का कोई real example dikha सकते ho?" | "application code में authorization suggestion है क्यों" के बाद — "वह jo important है" से पहले | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
