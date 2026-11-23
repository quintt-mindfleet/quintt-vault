---
title: FDE-F3.2.1 — Boundaries and Deployment Shape — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F3.2.1
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 4
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 7, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.2.1_Boundaries-and-Deployment-Shape.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F3.2.1: boundaries aur deployment shape

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F3, Unit 7, Lesson 1 — boundaries और deployment shape padhati है। Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है। 
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं। 
---

## मुख्य स्प्ट

### शुरुवात — ek box lekhi "Cloud"

एक solutions architect एक design enterprise customer के लिए present करता है। यह clean है: एक A P I, एक model gateway, एक vector store, एक database, एक object store. उनके बीच arrows हैं — sab horizontal, sab symmetric. customer के security lead use थोड़ा time तक देखता है, और एक sawaal poochta है।

*vector store कौन से region में है?*

architect jawab देता है। और jawab — एक ही word — design को consideration से hata देता है, क्योंकि embedding store customer के internal handbook का chunked text hold करता है, और customer के counsel ne यह rule किया है की handbook का content India के baahar process नहीं ho सकता। diagram में कुछ भी गलत नहीं था। उसमें कुछ भी false नहीं था। वह simply वह एक cheez नहीं boli jis पर deal chali थी।

architect agle week us constraint को surround karke re-architect करता है, jo meeting से पहले known था, और jo afternoon का cost करता था अगर यह drawing पर होता।

us week में do lessons chhup gai. pehla: एक deployment diagram components की picture नहीं है। यह jurisdiction, failure और cost के baare में statement है। region, tenancy model, managed vs owned — यह architecture के operational footnotes नहीं हैं। यह architecture की properties हैं, और यह properties हैं jispe बाद में change करना सबसे expensive है। doosra: boundary free नहीं है। diagram में har line contract, deploy, credential, monitor और runbook थी। architect पाँच boxes kheecha क्योंकि पाँच boxes modern system lag रहे the. कोई नहीं pooch रहा था की chautha और paanchwa का क्या cost है।

[BRANCH: "kya main kabhi monolith chun sakta hoon? Sab kuch jo main padhta hoon microservices modern jawab batate hain."]
→ वैकल्पिक 1: analogy

### boundary ka kaam kya hai

do parts के बीच एक boundary — module seam, process split, network hop — exactly चार cheez लेता है। कुछ और नहीं।

| Force | boundary आपको यह dilayi | visible क्या ban के |
|---|---|---|
| **Independent change** | dusre side को बिना deploy लिए एक side ship करना | release cadence |
| **Independent scaling** | capacity unhi part में add करना jon चाहिए | cost curve shape |
| **Independent failure** | fault contain करना taki वह baaki system को gira नहीं सकता | blast radius |
| **Independent ownership** | team को एक cheez देना jon वह end-to-end own कर sake | team structure |

अगर proposed boundary में chaaro apply नहीं करते, तो boundary एक cost है return नहीं। और cost chota ya one-off नहीं है: एक versioned contract jo hamesha maintain करना है, एक deploy jo sequence और rollback करना है, एक credential और trust decision, एक network hop jo timeout ya fail ho सकता है, monitor, alert, runbook, और doosri side के data के disagree करने के लिए जगह।

2026 में correct default aaj भी enforced internal seams वाला modular monolith है — और "should this be a service?" के sawaal का correct jawab है "prove करें की chaaro forces में कोई एक apply करता है, और dikhao aap कौन सा cost accept कर रहे ho."

### woh decomposition criterion jo survive kare

1972 का argument aaj भी hold करता है: decompose करें वह chiz के aadhar पर jo change ho सकता है, और use एक interface के पीछे chhodo. Not by what the code does, not by noun, not by layer. यह एक service boundary test देता है jo fashion से बड़ा है:

> **Boundary isi जगह lakhi jab doosre side पर change का rate differ करता है.**

एक pricing engine jo mahine में change होता है और एक content pipeline jo quarterly change होता है, alag ho सकते हैं — क्योंकि वह different nouns हैं नहीं, क्योंकि unko coupling करना har pricing tweak को pipeline release से niptata है। do cheez jo hamesha साथ change होती हैं, together belong करती हैं, chahe वह kitni different dikhe.

| Shape | enforced seams | change का cost | failure domain | Right when |
|---|---|---|---|---|
| **Monolith** | कोई नहीं, सिर्फ़ discipline | whole deploy | whole system | एक team, एक change का rate, early |
| **Modular monolith** | module boundaries, CI में checked | whole deploy, localised blast | whole system | multiple rates of change, एक deployable |
| **Services** | network + contract | localised deploy | per service | chaaro forces genuine roop में present |

middle row वह है jisme jaadatar teams rehna चाहिए और jaadatar teams skip करते हैं, क्योंकि यह module boundaries enforce करने का unglamorous kaam चाहिए — import linters, CI में dependency rules, एक rule की module A module B की tables में reach नहीं कर सकता। यह enforcement ही पूरा value है। एक "modular monolith" jisme modules freely import करते हैं, वह एक monolith है jo lafz पर coat pehna हुआ है।

### distributed-data tax

एक consequence को अपना paragraph चाहिए, क्योंकि यह surprise में आता है। जैसे ही aap एक transaction को do boundaries में split करते ho, aap database की atomicity lose कर देते ho और use haath से replace करना padta है — sagas, compensations, outboxes, reconciliation jobs. एक distributed system एक system है jisme वह component का failure jo aapne kabhi नहीं suna था, आपकी एक feature को break कर सकता है। उसके लिए accept करने से पहले, boundary को कुछ buy करना चाहिए jo उसके worth है — और honest accounting usually बताती है की एक ya do well-placed boundaries jaadatar value le आते हैं, jabki chautha और paanchwa fail modes dalte हैं और कोई capability नहीं।

### deployment shape aur region decision

"Deployment" एक ही act लगता है। यह decisions का bundle है, और har एक का एक architectural consequence है:

| Decision | options | choice का consequence |
|---|---|---|
| **Where** | region, on-premise, customer VPC, edge | jurisdiction, latency, कौन सा control aap कर सकते हैं और नहीं |
| **Tenancy** | shared schema, schema-per-tenant, database-per-tenant, instance-per-tenant | isolation strength, per-customer cost, migration complexity |
| **Statefulness** | stateless processes, ya state machine पर bound | aap horizontally scale कर सकते हैं ya नहीं, restart का kaam kho देता है ya नहीं |
| **Ownership** | managed service, ya self-hosted | कौन paged होता है, कौन patch करता है, कौन सा inspect कर सकते हैं |
| **Environment** | local, staging, production — और यह कैसे differ करते हैं | staging production predict करता है ya नहीं |

har row एक decision है jo किसी ne बाद में reverse करना चाहिए, और reversal का cost बहुत vary करता है। region data jaane के बाद nearly immovable है। tenancy badhane के लिए बाद में very expensive है।

Region एक compliance decision है, deploy time पर frozen. data classes routing obligations lekar आती हैं — payment system data सिर्फ़ India में stored, personal data negative-list regime के under transfer. यह obligations code में नहीं dikhte. यह *कहाँ deploy करते हैं* में dikhte हैं, और यह satisfy ya violate होती है एक resource provisioned होने के samay.

do consequences follow करती हैं, और दोनों engineering practices हैं। region har diagram पर required field है, footnote नहीं — एक design jo har data-holding component का region नहीं बताती वह reviewable नहीं है। और region flag एक legal artefact है jo config file में rehne waala है: यह किसी भी deploy rights वाले ne, second में, बिना किसी fail करते test के, change कर सकता है। यह combination — high consequence, low friction — check cheap banata है: declare किया हुआ region assert करें per-data-class allowlist के against CI में, और mismatch पर build fail करें।

> **Jo residency requirement सिर्फ़ design document में rehti है, वह requirement है jo एक one-line config change violate कर सकता है.**

### gateway pattern aur statelessness

jaadatar A I systems model calls को application code से providers को call करने से एक single outbound gateway से route करती हैं। यह egress centralise करता है — har model call एक point pass होती है, तो cost, latency और volume measurable ho सकते हैं। यह provider swappable banata है — application एक capability naam बताती है; gateway use resolve करता है provider और region तक। यह residency enforceable banata है — gateway वह जगह है जहाँ provider का region decide होता है, और isi लिए यहाँ obligation either meet ya break होती है। और यह failure share करता है — एक gateway एक blast radius है; उसका outage har feature का outage है।

pichla row honest cost है। एक centralised gateway compliance का एक point है और failure का एक point है, और यह दोनों एक ही design decision है do sides से dekhi हुई। gateway को उसकी अपनी degradation plan चाहिए — fallback provider, circuit breaker, एक stated behaviour jab कोई provider reachable नहीं है — क्योंकि उसकी unavailable होना partial degradation नहीं है, वह total है किसी भी model-dependent cheez के लिए।

design में dalne वाला cheapest resilience property और retrofit करने वाला most expensive है: statelessness — process में कोई session नहीं है, कोई upload in progress नहीं है, कोई queue नहीं है jo restart khatm कर de. इससे, scaling replication होता है, deploys safe होते हैं, और machine का death एक inconvenience है। jahaan state exist करना चाहिए, उसका naam batao और जगह do — एक database, एक object store, एक queue. State aisi जगह rehti है jo process से survive kare, और process har waqt बिना notice के replaceable होना चाहिए।

### blast radius aur availability ka cost

do designs के पास identical boxes ho सकते हैं और very different failure behaviour, क्योंकि एक property पर depend करता है jo कोई box नहीं है: jab यह part stop kaam करता है तो कौन और cheej kaam करना band कर देता है। एक retrieval store jo unavailable है, assistant को explicit "main source नहीं check कर सकता" के साथ jawab देना चाहिए — अगर वह instead generate answers करता है, ungrounded, तो यह failure है jise engineering against करना चाहिए। design obligation har dependency के लिए wahi है: har dependency को उसके absent में stated behaviour चाहिए, और behaviour user तक visible होना चाहिए सिर्फ़ logs तक नहीं।

availability specific, purchasable units में bought होती है:

| claim | चाहिए | cost करता है |
|---|---|---|
| एक process death से survive | load balancer के पीछे, adhik instance | double compute; shared state; session handling |
| एक zone failure से survive | independent zones में replicas | cross-zone latency; more moving parts |
| एक region failure से survive | regions में replicated data | **residency obligation violate ho सकती है** — conflict jo chapter hamesha wapas आती है |
| एक bad deploy से survive | staged rollout, health checks, automatic rollback | discipline, tooling, और tested rollback |

teesra row joke नहीं है। India-only data वाला system के लिए multi-region replication resilience feature नहीं है; यह compliance incident है एक uptime justification attached. jab resilience और residency conflict kare, तो residency jeeti है, और resilience का jawab एक standby है jo jurisdiction के अंदर भी rehta है।

> **Kabhi भी unavailable dependency को confident answer नहीं देना चाहिए.**

failure worth engineering against वह नहीं है outage. वह है outage jo system papers over करता है — एक retrieval store jo timeout करता है और generator jo parametric memory से answers देता है, fluently और wrongly, बिना किसी indication की grounding consult हुआ था।

[BRANCH: "kya aap ek real example dikha sakte hain region ke karan deployment decision galat hone ka?"]
→ वैकल्पिक 2: examples

### woh jo important hai

> **diagram एक promise है क्या sab कहाँ चलता है, और कहाँ चलता है एक legal sawaal है operational से पहले.**

hook के architect को किसी component के baare में गलत नहीं था। design fail हुआ क्योंकि एक unstated field वह decision le रही थी jo customer सबसे jaada care करता था — और field batane में cheap थी और add करने में expensive थी।

har architecture review इसलिए style discuss करने से पहले do sawaalon का jawab देना चाहिए: कौन सा data har boundary cross करता है, और वह कौन से region में aake rest करता है। F3.1.1 से aapne यह integration के लिए poochna sikha था। यह chapter आपको अपने system के लिए poochne sikhayi है — jahaan aap किसी doosre के compliance posture तक नहीं appeal कर सकते, क्योंकि यह आपका खुद का है।

### closing — lesson 2 se pehle kya sochna hai

तीन sawaal:

1. boundary justify करने वाली चार forces का naam batao. क्यों default modular monolith है?
2. वह decomposition criterion क्या है jo survive kare, और क्यों यह noun ya layer से decompose करने से better है?
3. क्यों India-only data के लिए multi-region replication compliance incident है, resilience feature नहीं?

lesson 2 — cloud landing zones और containers — से पहले: aapne decide कर लिया है कौन सा separate है और har part कौन से region में rest करता है। agla है provisioning substrate jo us topology के नीचे है — एक workload वह environment में land करता है jo उसके लिए available है, और वह क्या reach कर सकता है।

---

## वैकल्पिक 1: analogy

> **trigger:** "क्या main kabhi monolith chun सकता hoon? Sab कुछ jo main padhta hoon microservices modern jawab बताते हैं."
> **purpose:** city analogy से monolith ya modular monolith का सही shape कैसे choose kare.
> **duration:** ~2 min

ise is तरह sochiye. एक monolith एक बड़ा building की तरह है जहाँ sab kaam करते हैं — एक kitchen, एक heating system, एक entrance. एक microservices architecture एक small city की तरह है separate buildings का, har एक के अपनी utilities हैं, roads और delivery vans से judiya हुई।

city better लगती है, right? separate buildings का मतलब aap एक को renovate कर सकते हैं बिना doosron को disturb किए। aap power add कर सकते हैं us building में jo चाहिए। अगर एक building में aag lag jaye तो वह पूरी city को jala नहीं देता। yehi है चार forces: independent change, independent scaling, independent failure, independent ownership.

लेकिन यहाँ cost है jo कोई brochure में नहीं dalta. city में, har delivery van को road dhundna padta है, har road का एक traffic rule है, har rule एक contract है jo maintain करना है। अगर power company अपनी rates change करती है, तो bees buildings को बताना padta है। अगर warehouse तक raasta band ho तो shop को stock नहीं मिलता। और अगर do buildings के बीच money move करना है — एक shared transaction — तो कोई एक vault नहीं है jise दोनों trust करते हैं; आपको एक courier system build करना padega receipts और confirmations और undo का kaam. yehi है distributed-data tax: aapne एक simple system को chhod कर पाँच complex system और एक coordination problem le लिया jo पहले नहीं था।

तो jab monolith सही है? jab एक team एक cheez build कर रही है jo एक rate पर change होती है। jab chaaro forces genuine roop में apply नहीं करती, तो city modern नहीं है — यह एक maintenance bill है एक skyline के साथ। isiliye honest default jaadatar teams के लिए modular monolith है: एक building, लेकिन departments के बीच firewalls, तो आपको थोड़ी separation मिलती है roads और vans का cost नहीं देना padta. aap city में tabhi जाते ho jab aap bata सकते ho की chaaro forces में कौन सा actually आपको biting कर रहा है, और वह new coordination problems का क्या cost है।

---

## वैकल्पिक 2: examples

> **trigger:** "क्या aap एक real example dikha सकते हैं region के karan deployment decision गलत होने का?"
> **purpose:** region और residency decisions का concrete examples production में fail होते हुए।
> **duration:** ~2 min

यहाँ region decisions गलत होने के तीन examples हैं, और har एक क्या sikhata है।

**example 1: handbook jo country से baahar गया.** एक mining company ne अपने safety handbook पर internal assistant बनाया। diagram में vector store था, लेकिन कोई region नहीं bata हुआ था। vector store के baahar India के किसी region में hosted था। embedding store company के internal handbook का chunked text hold करता था, और company के counsel ne rule किया था की handbook का content India के baahar process नहीं ho सकता। design procurement में reject हुआ — क्योंकि कोई component गलत नहीं था, क्योंकि एक unstated field वह decision le रही थी jo customer सबसे jaada care करता था। fix rewrite नहीं था; fix यह था की diagram पर har data-holding component का region batao, taki reviewer को pata chal sake की यह lawful है। lesson: एक deployment diagram jurisdiction के baare में statement है, और एक unstated region एक unanswered legal sawaal है।

**example 2: backup jo border cross kara.** एक payment reconciliation service ne apane database को do regions में replicate karke configure किया resilience के लिए। jab primary region fail हुआ, standby promoted हुआ — और standby India के baahar किसी region में था। service पाँच ghante में recover हुआ, और phir compliance को pata चला की payment system data ne India के baahar storage और processing किया था, R B I directive के violation में jo payment system data को सिर्फ़ India में store होने की maang करता है। India-only data के लिए multi-region replication एक compliance incident था एक uptime justification attached. fix था एक standby same jurisdiction के अंदर, और recovery time को lamba accept किया। lesson: jab resilience और residency conflict kare, residency jeeti है, और resilience का jawab jurisdiction के अंदर rehna चाहिए।

**example 3: config jo check नहीं था.** एक fintech company के model gateway configure हुआ था calls को approved region में provider तक route करने के लिए। region एक value config file में था, jo deploy rights वाले किसी भी vyakti ne edit कर सकता था। एक developer, latency debugging कर रहा था, region को faster inference वाली जगह पर change किया — India के baahar किसी region को। कोई test fail नहीं हुआ, कोई reviewer नहीं देखा, और personal data restricted destination तक flow होने lagi. breach hafte बाद audit ne pakda. fix policy statement नहीं था "please region से careful raho." यह एक CI में check था: declared region assert करें per-data-class allowlist के against, और mismatch पर build fail करें। lesson: jo residency requirement सिर्फ़ design document में rehti है, वह requirement है jo एक one-line config change violate कर सकता है।

तीनों में pattern: failure missing component ya bad technology choice नहीं था। वह एक unstated ya unenforced property थी — region, replication, एक config value — jo legal sawaal ban गई थी jis पर पूरा design chal रहा था।

---

## branching points का सारांश

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "क्या main kabhi monolith chun सकता hoon? Sab कुछ jo main padhta hoon microservices modern jawab बताते हैं." | Opening के बाद — "boundary का kaam क्या है" से पहले | alt 1: analogy |
| 2 | "क्या aap एक real example dikha सकते हैं region के karan deployment decision गलत होने का?" | "blast radius और availability का cost" के बाद — "वह jo important है" से पहले | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
