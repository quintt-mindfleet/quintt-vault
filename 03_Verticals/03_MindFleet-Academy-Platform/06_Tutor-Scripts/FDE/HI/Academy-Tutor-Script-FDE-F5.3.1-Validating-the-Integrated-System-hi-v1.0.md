---
title: FDE-F5.3.1 — Validating the Integrated System — टीचर स्क्रिप्ट (हिंदी)
lesson_id: FDE-F5.3.1
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 1
language: hi
version: v1.0
status: draft
tutor_style: conversational
includes_code_walkthrough: true
source_content: FDE Programme Canon, Strand F5, Unit 12, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.3.1_Validating-the-Integrated-System.md
estimated_audio_duration: 14 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# टीचर स्क्रिप्ट — F D E-F5.3.1: validating the integrated system

> **यह स्क्रिप्ट क्या करता है:** Voice tutor teaching F D E Strand F5, Unit 12, Lesson 1 — validating the integrated system सिखाता है। बातचीत के one-on-one teaching style। explanation, connection, code से material real lagne लगता है।
>
> **कैसे उपयोग:** Main script पहले teaching है। Alternatives branching points पर trigger होते हैं, jab student को alag angle चाहिए। Code examples sabhi bhasha versions में angrezi में हैं।

---

## MAIN SCRIPT

### शुरुआत — paanch trishtay tested hue, aur kisi ko login nahi ho paaya

Release covered था। पाँच trishtay के पाँच trisht tests pass हुए। Deployment गया, और minute bhar में har administrator और har student ne server error paya.

Cause exotic नहीं था। एक upstream dependency ne authentication payload एक **wrapped** shape में return किया, **bare** shape के bajaye jo code expect करता था। Application के अंदर कुछ भी गलत नहीं था। Boundary गलत था — एक response का shape jo system के बाहर से अंदर आता है — और boundary, by construction, wahi जगह थी जहाँ test suite dekh नहीं सकता था, क्योंकि tests ne वह shape supply किया jo code expect करता था।

Incident के तीन cheez हैं jo rakhne worthy हैं। **Tests गलत likhe हुए नहीं the.** वह unit test what test कर सकता है वह test किया, और thorough किया। Defect एक seam पर rehta है, और seam वह है jo unit test replace कर देता है एक stand-in से।

**एक hypothesis generate हुआ phir measurement से reject किया गया.** Pehla doubt था एक migration jo release के साथ गया था। Production read-only reading ne dikha की migration cause नहीं था। वह reject एक aisi repair से roka jo गलत theory के response में achhe system को change कर देगा — और यह possible है jab कोई look kare phir act kare.

**Fix एक ghanta कम लेता था; release versioned था.** Corrected A P I build एक successor के roop में deployed किया गया, prior deployment rollback target के roop में recorded किया गया। Rollback available था क्योंकि यह decide किया गया था पहले से, किसी ne under pressure improvise नहीं किया था।

और एक chiz नहीं हुई, jo सबसे useful hissa है: **access-granting path unverified reh गया.** यह work करता था। किसी ne use do baar test नहीं किया था। Record में यह एक line validation के लिए पाँच trishtay passing tests से भी achha indicator है, क्योंकि यह है validation का honest residue jo अपने boundary janta था।

> **Validation system work करता है यह prove करने का kaam नहीं है। यह kaam है की क्या test किया गया, kis environment में, kis version के against — और वह क्या bacha unverified है वह same document में बताया jaye.**

[BRANCH: "seam aur bug mein difference kya hai? Ek jaise lagte hain."]
→ Alternative 1: Analogy

### teenon levels, aur unke beech seams

Validation teenon levels पर होता है, और har एक alag question के answer देता है। एक delivery jo सिर्फ़ pehla करता है वह hook है:

| Level | वह question | कौन run करता है | वह क्या dekh नहीं सकता |
|---|---|---|---|
| **Unit और component** | यह piece isolation में specified roop में behave करता है? | Engineers, har change पर | Doosre piece तक jane वाली किसी भी cheez |
| **Integration और system** | Pieces साथ work करते हैं, real data पर, पूरे path के through? | Delivery, deployed environment पर | क्या एक real vyakti use karega |
| **Acceptance** | यह criteria satisfied करता है jo customer agree किया? | Delivery और customer साथ | क्या outcome move हुआ — यह F5.2.3 है |

Middle level यह chapter का topic है, और यह level है jo jada tar assumption से replace किया jata है। Assumption का roop hamesha same होता है: *component tested है, इसलिए system tested है.* Hook यह है की वह assumption kaisi cost करता है jab seam एक third-party payload shape ho.

### defects seams pe concentrate kyun hote hain

Seam एक aisi जगह है जहाँ एक system का output doosre का input ban jata है। Seams kaafi reasons से fail होते हैं, और har एक एक specific check suggest करता है:

| Seam property | यह क्यों fail करता है | वह check |
|---|---|---|
| **Shape assume किया गया** | Payload structure वह है jo consumer expect करता है, producer send करता है वह नहीं | Real payload पर assert करें, real dependency से capture किया हुआ |
| **Ownership split है** | किसी भी taraf के tests boundary cover नहीं करते, क्योंकि यह किसी की unit नहीं है | Har seam के लिए एक named owner, contract test के साथ |
| **Configuration alag है** | यह environment में work करता है जहाँ configuration hand से supply किया गया था | Environments के बीच configuration compare करें, explicitly |
| **Failure silent है** | Seam gracefully wrong answer में degrade ho jata है error नहीं | Failure path test करें: consumer क्या करता है jab producer misbehave करता है |

Chauta वह है jo सबसे dangerous है और कम से कम tested है। Error signal है। एक seam jo empty list return करता है raise करने के bajaye, ya default value return करता है fail करने के bajaye, एक aise system produce करता है jo work करता है — गलत data पर — और discovery एक user से आता है jo number पर trust करता है।

> **Producer actually sends वह shape पर seam test करें, और test करें की consumer क्या करता है jab producer कुछ और send करता है.**

### real data, real configuration, real volume

तीन substitutions integration pass को integration assumption में convert करते हैं:

| Substitution | यह क्या chhupata है | वह version jo reveal करता है |
|---|---|---|
| Real data के लिए representative sample | Null, malformed, duplicate ya legacy format में एक value | Production-shaped data का एक full slice, worst records including |
| Deployed configuration के लिए local configuration | Environment variables, secrets, hosts, feature flags | Do environments के बीच configuration का comparison, item by item |
| Expected volume के लिए small volume | Queues, batch windows, rate limits, timeouts | Expected peak पर एक run, criterion defined run से पहले |

Teesra एक specific trap है: एक load test jinki failure counter गलत field से read किया गया था usne एक failure rate produce किया jo catastrophic lag रहा था और था नहीं, और उसका apparent ceiling एक **request-rate setting** था capacity limit के bajaye. दोनों errors measurement की **reading** में the, system में नहीं। **Performance test का pass criterion एक deliverable है उसकी result के jaisa ही,** और यह run से पहले likha जाना चाहिए।

### evidence rule

Har validation एक artefact produce करता है ya यह नहीं हुआ। Artefact के चार fields हैं, और chauta वह है jo use बाद में usable banata है:

| Field | Content |
|---|---|
| **क्या run किया गया** | Check, एक sentence में, expected result के साथ |
| **Kahaan** | Environment, और deployed version ya digest |
| **Result** | Pass, fail, ya नहीं run — "नहीं run" एक permitted और valuable outcome है |
| **कौन और कब** | एक vyakti का naam और date |

Deployed version के बिना result evidence नहीं है, क्योंकि यह reproduce नहीं ho सकता और ship किए हुए cheez से attributed नहीं ho सकता। यह F4 rule का same discipline है की runtime-reported version verified identity है: **digest से bound artefact evidence है; "verified" kehne वाला message bhule हुए vyakti का claim है की वह कौन सा build dekh रहा था.**

### Saat-Point Integration Pass

सात checks, is order में, deployed environment पर real configuration के साथ:

| # | Check | वह specific question |
|---|---|---|
| 1 | **पूरा path, एक user के roop में** | पहले contact से aakhri state change तक, real account के साथ, एक sitting में, किसी का help नहीं लेते |
| 2 | **Seam inventory** | Har external boundary name किया, उसका owner name किया, उसका real payload shape capture किया |
| 3 | **Configuration parity** | Har setting environments के बीच compare किया; har difference explain किया ya eliminate किया |
| 4 | **Pehla-run और empty state** | वह jo brand-new account no data देखता है, और यह correct empty state है ya broken |
| 5 | **Failure paths** | Har dependency slow, unavailable, ya malformed return करता है to क्या होता है |
| 6 | **Repeat और idempotency** | Same action do baar perform किया गया: same result, ya duplicate? |
| 7 | **Rollback rehearsal** | Wapas jane की तरह, perform किया, time किया, और recorded किया — plan नहीं |

वह order क्यों matter करता है। Pehla check पहले आता है क्योंकि यह wahi है jo customer experience से resemble करता है, और क्योंकि यह surprising effective है: एक vyakti jo author नहीं है, system बिना madad के use करता है, वह bees minute में wahi paya देता है jo component testing का hafta नहीं le saka. Rule यह है की **path chalane वाला vyakti builtne वाला नहीं ho सकता** — author unconsciously missing step supply करता है।

Chhata check exist करता है क्योंकि hook का एक unverified item yahi था: एक access-granting path jo work करता था, उसकी doosri invocation kabhi try नहीं हुई थी। Idempotency एक optimisation नहीं है; यह एक property है jo decide करता है की retry, double-click ya network timeout duplicate record, double credit, ya customer को doosri email create करता है।

Saatwa exist करता है क्योंकि perform नहीं किया गया rollback एक plan है। Rehearsal के outputs teenon हैं: **kitna time लेता है,** **release के बाद likha गया data compatible है ya नहीं पहले version के साथ** (frequently नहीं होता है), और **किसके पास authority है calling का.**

### code walkthrough: assumed shape ke bajaye real payload pe assert karo

Check 2 से seam check एक छोटा code piece है। Hook का failure एक payload shape था — wrapped versus bare. यह है की tum वह assumption real producer के output पर assertion में turn करते ho:

> *(ऑडियो व्याख्या)*: सीम वैलिडेशन में: हम ऑथेंटिकेशन रिस्पॉन्स की हर की और टाइप की अपेक्षित आकार से तुलना करते हैं और किसी भी विचलन पर स्पष्ट असर्शन एरर उठाते हैं।


Exercise का point last line है। Above normalisation wrapped shape को *tolerate* karega — jo hook में assertion useless बनाया। एक seam check mismatch पर loudly fail होना चाहिए, silently accommodate नहीं, क्योंकि phir consumer wrong shape पर work करता है और discovery user से आता है, test से नहीं।

> *(ऑडियो व्याख्या)*: कोड ब्लॉक में परिभाषित लॉजिक (`def strict_seam(auth_response, expected):`) सिस्टम के लिए एक सख्त नियम और डेटा कॉन्ट्रैक्ट स्थापित करता है।


यह seam पर contract test का shape है: एक named owner, एक explicit expected shape, और एक failure jo producer name करता है। यह एक aise check है jo unit test नहीं कर सकता, क्योंकि unit test stand-in supply करता है।

### unverified list, rakhi hui

Pass do documents produce करता है, एक नहीं: results, और **unverified list.** List validation का failure नहीं है; यह उसका output है। Items uspe तीनों directions से आते हैं: एक check jo available environment में run नहीं ho saka; एक path jo work करता है लेकिन उसके edges exercise नहीं हुए; एक property jipe belief reasoning पर है measurement पर नहीं। Har entry carry करता है वह क्या close karega, और कब।

> **Empty unverified list के साथ validation report thorough report नहीं है। यह एक aise vyakti का report है jo dekhne में ज़्यादा नहीं लगा, ya jo decide किया की list confession के roop me read होगी.**

### validation kya establish nahi kar sakta

Validation report अपने boundary batane पर ज़्यादा credible होता है exhaustive होने पर नहीं, और छोटा questions इससे बाहर हैं:

| वह question | क्यों pass answer नहीं कर सकता | वह कहाँ answer किया jata है |
|---|---|---|
| Log use karege? | Adoption एक behaviour है, property नहीं | Adoption criterion, weeks over measured (F5.1.3) |
| Outcome move हुआ? | Baseline और counterfactual require करता है | Realization review (F5.2.3) |
| यह tees guna volume पर hold रहेगा? | Peak testing एक condition का sample है | Instrumented measurement real load के under, time bhar |
| यह adversary से secure है? | Pass behaviour test करता है, resistance नहीं | Alag assessment alag discipline के साथ |

वह distinction jo report honest रखता है वह है **"humne try किया to यह work किया"** और **"यह work करता है"** के बीच। Pehla एक occasion का fact है; doosra एक occasion population का claim है। केवल doosra responsibly बनाया जा सकता है, और केवल aise paths के लिए jinko conditions पर exercise किया गया था jo actually occur होगा।

### assurance trap

एक specific failure mode है jo होने के samay invisible rehta है worth naming: **green का accumulation.** Hazare passing checks एक feeling produce करते हैं confidence का jo coverage के proportion में नहीं है। यह feeling evidence नहीं है, और उसका characteristic symptom है — jab पूछा jata है की क्या कोई specific path verified है, answer general feeling से draw किया jata है record से नहीं: "ha, humne उसके sab test किया."

Remedy mechanical है और यह है reason unverified list exist करता है। **List report का वह एक hissa है jo work improve होने के साथ accurate बनती jati है.** एक team jinki unverified list छोटी ho रही है और more specific ho रही है vo validating है। एक team no list के साथ नहीं है।

### demonstration mein ek sentence le jaana

Chapter के सबसे baat एक sentence में compress ho jati है jo har delivery complete कर sake बिना किसी cheez up Look किया, किसी भी path के baare में:

> **"वह path verified है, build X पर, is date पर, is check से — ya वह unverified list पर है."**

एक delivery jo यह sentence complete कर सकता है वह demonstrate होने के लिए ready है, क्योंकि वह अपने system से surprise नहीं ho सकता। एक delivery jo नहीं कर सकता वह sponsor के samne कुछ discover करने वाला है, jo सबसे expensive possible moment है और agle chapter का topic है।

### The one that matters

> **Empty unverified list के साथ report thorough report नहीं है। यह एक vyakti का report है jo नहीं देखा, ya jo decide किया की list confession के roop me read होगी.**

Hook का incident एक ghanta कम में repair हुआ और release recoverable था, क्योंकि wapas jane की तरह decide किया गया था jab किसी को उससे jarurat padi. Jo ispaad reh गया था वह एक line था एक untested repeat के baare में — और वह line एक aise delivery का mark है jo अपने boundary समझता था।

### Closing — F5.3.2 ke pehle socho

तीन questions:

1. Defects seams पर concentrate क्यों होते हैं, और unit test by construction उन्हें miss करता है क्यों?
2. Saatwa check "rollback rehearsal" है। Perform नहीं किया गया rollback सिर्फ़ plan है क्यों?
3. Assurance trap क्या है, और empty unverified list sign है पूरी validation का ya ghata validation का?

**Next: F5.3.2 — Demonstration and Executive Narrative,** जहाँ validated system dikha गया है वह logon को jo decide करेंगे की usme क्या होगा, और narrative question survive karega jo किसी ne prepare नहीं किया था।

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "seam और bug में difference क्या है? एक जैसे लगते हैं.**"
> **Purpose:** plumbing analogy उपयोग seam vs bug explain करता है।
> **duration:** ~2 min

एक plumbing system imagine करें। Har pipe isolation में tested किया jata है — paani flow करता है, joint tight है, valve open करता है। यह unit test है।

**Bug एक pipe के अंदर एक problem है.** Pipe crack है, ya valve open नहीं होता। Unit test use paya देता है।

**Seam वह joint है जहाँ एक pipe doosre से मिलता है.** एक taraf का pipe paani एक shape में deliver करता है, और doosri taraf का pipe use एक shape में expect करता है। अगर joint misshapen है, paani across flow नहीं करता — और har pipe का unit test यह नहीं देखा, क्योंकि har pipe अपने expectation से match करने वाला stand-in से tested किया गया था। Joint किसी की unit नहीं है। दोनों taraf assume करते हैं की doosri taraf सही है, और किसी भी taraf boundary test नहीं करता।

अब hook. Platform पर पाँच trishtay tests passing the. Har pipe tested. लेकिन एक upstream dependency — building के बाहर एक pipe — authentication payload return करता है एक **wrapped** shape में **bare** shape के bajaye jo application expect करता था। Application के अंदर कुछ भी गलत नहीं था। Joint गलत था। और joint, by construction, wahi जगह थी जहाँ test suite dekh नहीं सकता था, क्योंकि tests ne वह shape supply किया jo code expect करता था।

Analogy चार seam failure modes explain करता है:

**Shape assume किया गया** — payload structure वह है jo consumer expect करता है, producer send करता है वह नहीं। एक joint जैसे jo do-inch pipe expect करता है और three-inch मिलता है।

**Ownership split है** — किसी भी taraf के tests boundary cover नहीं करते, क्योंकि यह किसी की unit नहीं है। छोटा pipe left tested करता है, छोटा pipe right tested करता है, और joint खुद unowned है।

**Configuration alag है** — यह environment में work करता है जहाँ configuration hand से supply किया गया था, लेकिन deployed environment में नहीं जहाँ configuration differently set किया गया है।

**Failure silent है** — joint gracefully wrong answer में degrade ho jata है error नहीं। Paani through flow करता है, लेकिन contaminated है। System work करता है — गलत data पर — और discovery एक user से आता है jo paani पर trust करता है।

और chauta वह है jo सबसे dangerous है और कम से कम tested है। Error signal है। एक silent seam एक wrong answer है jo success लगता है।

To: bug एक pipe के अंदर problem है, और unit test use paya देता है। Seam pipe joint है, और unit test use stand-in से replace कर देता है — jo यह है की seam पर defect rehta है। Integration pass वह level है jo boundary test करता है component के bajaye.

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "unit tests नहीं catch कर सकते वह seam failure का real example dikha सकते हैं?
> **purpose:** seam validation practice में concrete examples.
> **duration:** ~2 min

Seam failures के teenon examples हैं, और har एक क्या sikhata है।

**Example 1: wrapped payload.** Platform release पाँच trishtay tests passing the. Har component tested. Deployment गया, और minute bhar में har administrator और student ne server error paya. Cause: एक upstream dependency ne authentication payload wrapped shape में return किया — `{"data": {"user": ...}}` — bare shape `{"user": ...}` के bajaye jo code expect करता था। Application के अंदर कुछ भी गलत नहीं था। Boundary गलत था। और boundary वह जगह थी जहाँ test suite dekh नहीं सकता था, क्योंकि tests ne वह shape supply किया jo code expect करता था। Lesson: **seam वह है jo unit test stand-in से replace कर देता है, और defect seam पर rehta है.** Fix ek-line normalisation था, लेकिन discipline check है: real dependency से capture किया हुआ real payload पर assert करें, assume किया हुआ shape पर नहीं।

**Example 2: silent failure.** एक reconciliation process empty list return करता था jab dependency unavailable होता था, raise करना चाहिए था। System "work" करता था — वह empty list process करता था और success report करता था। Numbers गलत the, लेकिन किसी ne notice नहीं किया jab तक कोई user total पर trust नहीं किया। Lesson: **seam jo gracefully wrong answer में degrade ho jata है error नहीं वह सबसे dangerous है और कम से कम tested है.** Error signal है। एक silent seam एक aise system produce करता है jo work करता है — गलत data पर — और discovery एक user से आता है jo number पर trust करता है। Check: failure path test करें — consumer क्या करता है jab producer slow, unavailable, ya malformed return करता है? Wrong answer finding है।

**Example 3: गलत से read load test.** एक load test ne एक failure rate produce किया jo catastrophic lag रहा था। यह नहीं था। Failure counter गलत field से read किया गया था। और apparent capacity ceiling — "system 100 requests per minute पर top out करता है" — एक request-rate setting था, capacity limit नहीं। दोनों errors measurement की **reading** में the, system में नहीं। Lesson: **performance test का pass criterion deliverable है उसकी result के jaisa ही, और यह run से पहले likha जाना चाहिए.** Criterion (क्या pass mana jayega) और reading (कौन सा field देखते ho) दोनों measurement का hissa हैं — और दोनों गलत ho सकते हैं system theek होने पर भी।

Teenon में pattern: validation system work करता है यह prove करने का kaam नहीं है। यह kaam है की क्या test किया गया, kis environment में, kis version के against — और वह क्या bacha unverified है वह same document में बताया jaya. और demonstration में le jaane वाला sentence: **"वह path verified है, build X पर, is date पर, is check से — ya वह unverified list पर है."**

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script में sthan | Alternative |
|---|---|---|---|
| 1 | "seam और bug में difference क्या है? एक जैसे लगते हैं.**" | Opening के बाद — "teenon levels, और उनके बीच seams" से पहले | Alt 1: Analogy |
| 2 | "unit tests नहीं catch कर सकते वह seam failure का real example dikha सकते हैं?" | "evidence rule" के बाद — "Saat-Point Integration Pass" से पहले | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples + code walkthrough | Arena Agent |
