---
title: FDE-F3.2.3 — Infrastructure as Code and Resilience — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F3.2.3
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 6
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 7, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.2.3_Infrastructure-as-Code-and-Resilience.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F3.2.3: infrastructure as code aur resilience

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F3, Unit 7, Lesson 3 — infrastructure as code और resilience padhati है। Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है। 
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं। 
---

## मुख्य स्प्ट

### शुरुवात — nau din rebuild kare ke

एक payment reconciliation service अपना primary region kho देती है। team के पास runbook है, warm standby है, और confidence है। standby चार ghante में aa jata है।

वह कुछ भी serve नहीं करता, क्योंकि definition में चार cheeze kabhi नहीं the. एक message broker topic, launch-week emergency में haath से बनाया गया, जिसके retention policy सिर्फ़ console screenshot में है — standby का producer एक topic में publish करता है jo exist नहीं करता। एक TLS certificate, haath से issue किया हुआ और load balancer पर installed — standby के पास कोई certificate नहीं है, तो har client connection fail करता है service तक pahunchne से पहले ही। एक scheduled job old region के scheduler पर chal रहा था, जिसकी definition kabhi export नहीं हुई — कोई नहीं देखता है की वह missing है tab तक jab pehla settlement cycle ho, नौ din बाद, jab कुछ भी reconcile नहीं होता।

चार ghante infrastructure restore kare के; नौ din system restore kare के। यह gap chapter है, और उसकी shape general है:

> **आपका infrastructure वह hissa है jo aapne declare किया, plus वह sab jo किसी ne kabhi haath से किया। Pehla hissa minutes में rebuild होता है। Doosra hissa उसके liyediscover होता है jab आपको उसकी jarurat padti है.**

is team में कोई careless नहीं था। har hand-made resource एक specific pressure का reasonable response था — एक launch deadline, एक certificate jo somewhere issue होना ही था, एक job jo aaj raat run होना ही था। failure structural था: कोई mechanism नहीं था जिससे hand-made resource visible ban sake, और कोई test नहीं था jo उसकी absence dekh सकता।

[BRANCH: "infrastructure as code kya hai asli mein? hum toh app ka code likhte hain — kya farak hai?"]
→ वैकल्पिक 1: analogy

### rebuild test, infrastructure pe apply karo

अपने environment की har part के लिए, poochho: अगर यह aaj delete ho jaye, तो क्या यह exactly reconstruct ho सकता है, version control में definition से, बिना किसी human memory के? Haan का मतलब है की यह declared है। Na का मतलब है की यह accidental है — और accidental infrastructure practice में authoritative होता है jabki review में invisible rehta है, jo available main worst combination है।

| Environment का part | declared | accidental |
|---|---|---|
| Compute, networks, buckets, roles | plan में; reproducible | एक baar click किया; undocumented |
| DNS records | wahi pipeline manage करता | registrar console में edit किया |
| Certificates | automatically issue और renew किया | haath से install किया; expire होता है किसी के पास date का नहीं |
| Scheduled jobs | plan में define किया | scheduler U I में बनाया |
| Secrets | managed store से naam से refer किया | console में paste किया |
| Data | **kabhi reconstructable नहीं** — niche देखें | — |

last row important asymmetry है, और यह जगह है जहाँ infrastructure-as-code ruk jata है।

### I a C environment reconstruct karta hai, data nahi

infrastructure as code आपको एक definition देता है जिससे compute, network, identity और configuration rebuild ho सकता है। वह data के लिए कुछ नहीं देता — code में defined database में कोई rows नहीं होते। यह mistake produce करता है jo teams उनके पहले serious restore में pakadti है: वह plan chalate हैं, sab green aa jata है, और system empty होता है। **Green का मतलब restored नहीं है.** definition data hold करने की ability restore करता है, data को नहीं।

| Layer | jispe reconstruct किया | guarantee isme measured |
|---|---|---|
| Infrastructure | definition apply karke | minutes; continuously testable |
| Configuration | definition apply karke | minutes; continuously testable |
| Derived data — indexes, caches, aggregates | source से rebuild | minutes से hours; test होना चाहिए |
| Source data — records, documents, ledgers | backup से restore | **RPO** — aap khoya हुआ क्या |

teesra row strand के पहले hisse का inheritance है। एक derived store jo उसके source से reconstruct नहीं ho सकता, वह derived नहीं है। एक vector index, एक cache और एक dashboard tab ही disposable है jab उनकी reconstruction real ho.

### drift, aur kyun yeh asli enemy hai

plan एक cheez bolta है; environment doosri. यह difference drift है, और उसके तीनों sources हैं, jispe एक ही mistake है। incident के dauran emergency fixes — restore service abhi — definition के लिए invisible है और next apply पर kho jayega. console convenience — एक setting jaldi change करना — definition एक lie bana देता है, क्योंकि next apply silently revert करता है। और provider-side change — एक provider deprecate करता है ya default differently करता है — environment change करता है बिना किसी kaam किए।

pehla सबसे dangerous है, क्योंकि यह pressure के under correct behaviour है। एक engineer jo outage fix कर रहा है, use pipeline से block नहीं होना चाहिए; system को fixed state capturable banana चाहिए बाद में। यह एक process property है, और उसके लिए एक naam bata हुआ step चाहिए: pipeline के baahar की कोई भी change, incident close होने से पहले definition में write back किया jata है।

> **एक emergency change permanent debt ban jata है अगर इसके write back करना incident close का hissa na ho.**

### plan hi review artefact hai

infrastructure changes में एक property है jo application changes में नहीं: यह state khatm कर सकता है। एक `terraform apply` jo database replace करता है, एक bad deploy नहीं है; यह data loss event है एक progress bar के साथ। control यह है की change को एक plan के roop में review किया jata है — source नहीं, computed diff — apply करने से पहले। एक plan पर approval jo phir change होता है, वह approval नहीं है।

har review में तीनों plan-level checks आते हैं: कोई भी resource jispe destruction ya replacement की mark की गई है; identity, network ya egress में कोई भी change; और कोई भी resource जिसका protection flag absent है — database jo एक typo से delete ho सकता है। chautha cultural है और batane layak है: plan small होना चाहिए। do sau changes वाला plan एक aisa plan है jo कोई review नहीं करता।

state एक source of truth है, तो use एक aisa sambhalo. I a C के pichhe mechanism — एक state file jo definition को real resources से map करता है — har resource और उसकी attributes record करता है, frequently plaintext में secrets रखता है, और जिसका loss मतलब environment orphan ho jata है। यह remote है, locked है, versioned है, access-controlled है, और kabhi commit नहीं होता। repository में एक state file एक credential leak है एक resource inventory attached के साथ।

### do numbers: RPO aur RTO

resilience conversations rukti है क्योंकि "यह kitna resilient है" कोई jawab नहीं है। do numbers ise एक requirement में badal देते हैं। **RPO** — recovery point objective — hum kitna recent data kho सकते हैं? **RTO** — recovery time objective — hum kitne der तक unavailable rakh सकते हैं? दोनों business decisions हैं, engineering नहीं, और दोनों usually किसी एक sentence में determined होते हैं jo कोई bolta है, document से नहीं।

"confirmed settlement kho नहीं सकता" confirm किए गए records के लिए RPO effectively zero bana देता है, jo synchronous durability force करता है, nightly backup नहीं। "dashboard एक ghanta down रहे तो finance wait kare" reporting के लिए एक ghanta acceptable RTO bana देता है, और ledger के लिए कुछ भी नहीं।

engineering value यह है की यह do numbers specific mechanisms में decompose होते हैं, और mechanisms का paisa differentiable roop में kharch होता है:

| RPO | mechanism | cost |
|---|---|---|
| ~24 hours | nightly backup | lowest; longest restore, largest loss window |
| ~1 hour | continuous archiving / WAL shipping | moderate |
| ~0 | doosre zone में synchronous replica | high; har write पर latency penalty |

| RTO | mechanism | cost |
|---|---|---|
| Din | backup से restore, infrastructure rebuild | lowest |
| Ghante | warm standby, pre-built images, tested plans | moderate |
| Minutes | active-active, automatic failover | highest, और often residency से conflict करता है |

यह last cell F3.2.1 का वह conflict है, और यह यहाँ नहीं jata: data के लिए automatic cross-region failover jise एक jurisdiction में rehna pade, एक resilience option नहीं है। honest jawab एक standby है same jurisdiction के अंदर, एक lamba RTO accept करते हुए — और requirement में यह kehna है, disaster में discover नहीं करना है।

### teeno words jo conflate kiye jaate hain

replication, backup और rebuild तीनों alag mechanisms हैं तीनों alag guarantees के साथ, और unko conflate करना यह है की teams discover करती हैं की उनके पास तीनों में कोई नहीं है।

| Mechanism | क्या protect करता है | क्या protect नहीं करता |
|---|---|---|
| **Replication** | node ya zone का loss | deletion, corruption, ransomware — error milliseconds में propagate होता है |
| **Backup** | deletion, corruption, ransomware, bad migration | node failure, itself में — restore slow है |
| **Rebuild** | derive किया हुआ sab kho jaane | किसी भी authoritative cheez का loss |

replication सबसे misunderstood है। एक replicated database backed up नहीं है: अगर एक migration 10:04 पर column delete करता है, तो replica वह 10:04 पर delete करता है, faithfully, doosre zone में। **Replication availability protect करता है; backup correctness protect करता है.** एक backup jo primary के credentials share करता है, backup नहीं है। और एक backup जिसके पास कोई rebuild procedure नहीं है, वह correctness protect करता है availability नहीं, jo hook में नौ din का gap है।

### woh backup jo exist karta hai woh hai jispe aap restore kiya ho

backup एक file है। यह recovery capability नहीं है, और do no के बीच का distance measured होता है पहले restore attempt में — jo, अगर incident के dauran ho, worst possible time है backup partial है, credentials expire ho गए हैं, restore procedure किसी tool version को refer करता है jo कोई install नहीं किया, ya restore नौ ghante लेता है RTO do के against. यह sab से कोई भी exotic नहीं है। sab आपसे मिलते हैं एक drill से, और किसी और से नहीं।

एक restore jo kabhi नहीं चला, उसका unknown RTO है, और एक unknown RTO कोई plan नहीं है — यह एक hope है document attached के साथ।

do forms of exercise, alag purposes. एक restore drill का jawab है "क्या hum recover कर सकते हैं, और kitne der लेता है?" — एक do ghante, scheduled, non-disruptive, और उसका पूरा value यह है की वह boring ban jata है। एक game day ya failure injection का jawab है "system क्या करता है jab यह fail ho, practice में?" — वह gateway kill करता है, certificate expire करता है, replica hatata है, और देखता है की system honestly abstain करता है ya confidently answers देता है किसी cheez से नहीं।

postmortem resilience system का hissa है। उसकी shape में timeline में क्या हुआ, team क्या believe करती थी और कब, क्या achha ya bura बनाया, क्या change होगा owners के साथ, और — वह एक jo teams omit करती हैं — क्या नहीं change होगा और क्यों। deliberate non-action record करना use omission से decision में badal देता है।

### strand ka closing

chhaahar lessons पहले यह strand paiment-data jurisdiction पर procurement rejection से start हुई। यह यहाँ खत्म होती है, और arc के पूरे देखना worth है:

| lesson | वह sawaal jo settle हुआ |
|---|---|
| F3.1.1 Integration patterns | यह data कहाँ जा सकता है, और whose consent authorise करता है? |
| F3.1.2 Reliability and contracts | यह effect duplicate ho सकता है, और hum ise exactly once कैसे banate हैं? |
| F3.1.3 Identity and authorization | कौन invoke कर सकता है, और वह boundary कहाँ है jo bhool नहीं सकता? |
| F3.2.1 Boundaries and deployment shape | कौन सा separate होना चाहिए, और कौन से region में har part rest करता है? |
| F3.2.2 Landing zones and containers | वह कहाँ environment में land करता है, और क्या reach कर सकता है? |
| F3.2.3 Infrastructure as code and resilience | क्या hum rebuild कर सकते हैं, और jab उसका hissa khatm ho jaye तो क्या होता है? |

har एक aisa sawaal है jo आपसे enterprise customer के architect ya counsel से poochha jayega, और har एक का jawab यह है jo **checkable** होना चाहिए, assert नहीं।

[BRANCH: "kya aap ek real example dikha sakte hain backup ka jo restore nahi ho saka?"]
→ वैकल्पिक 2: examples

### woh jo important hai

> **Resilience aisi property नहीं है jo aap assert करते ho. यह एक procedure है jispe aap चला chuke ho, measured duration के साथ.**

hook के team के पास runbook था, standby था, confidence था। jo उनके पास नहीं था वह एक complete reconstruction था, तो तीनों hand-made resources invisible रहे jab तक system उनकी jarurat padi — और नौ din उनसे एक definition discover करते रहे jo kabhi true नहीं था।

यह ही है Strand F3 का पूरा एक sentence में। har chapter एक ही sawaal poochta है एक alag register में: यह claim checkable है? एक claim जिसके peechhe artefact है, enterprise review से survive करता है; एक claim जिसके peechhe कोई नहीं है, वह promise है, और promises हैं jo F D E role को replace kare के लिए exist करता है।

### closing — strand F4 se pehle kya sochna hai

तीन sawaal:

1. drift के तीनों sources का naam batao. कौन सा pressure के under correct behaviour है?
2. replication, backup और rebuild में क्या difference है? कौन सा correctness protect करता है?
3. क्यों "green" का मतलब "restored" नहीं है?

strand F4 — evaluation, safety और observability — से पहले: is strand में banaye गए systems aaj वह discipline pura करते है jo decide करता है की वह achha है ya नहीं — intended use से evaluation, R A G और agent measurement, और engineering पर apply किए गए security, privacy और compliance, सिर्फ़ policy में stated नहीं।

---

## वैकल्पिक 1: analogy

> **trigger:** "infrastructure as code क्या है असली में? hum तो app का code likhte हैं — क्या farak है?"
> **purpose:** house-blueprint analogy से infrastructure as code samjhana.
> **duration:** ~2 min

ise is तरह sochiye. application code एक ghar का instructions है — darwaaje कहाँ हैं, lights कैसे chale, thermostat kaam kare. infrastructure as code ghar की blueprint है — foundation, wiring, plumbing, roof.

यहाँ वह crucial difference है। application code behaviour describe करता है। infrastructure code *existence* describe करता है। अगर aap application code change करते हैं, तो ghar abhi भी exist करता है; वह behave करता है differently. अगर aap infrastructure definition change करते हैं, तो aap क्या exist करता है change कर सकते हैं — एक kamra add करना, wall move करना, water tank delete करना।

us difference का एक consequence है। application code का change usually old version ship karke reversible होता है। infrastructure का change state khatm कर सकता है। एक deployment jo database replace करता है, एक bad deploy नहीं है; यह data loss event है progress bar के साथ। इसलिए control alag है: aap *plan* review करते हैं — वह computed diff jo change होगा — किसी भी apply से पहले।

अब यहाँ वह hissa है jo analogy crisp banati है। socho aap blueprint से ghar banate हैं। blueprint definition है। लेकिन build के dauran, कोई phone पर एक extra window order करता है क्योंकि वह jaldi था, और builder install करता है लेकिन blueprint update नहीं करता। blueprint अब एक ghar describe करता है jo reality से match नहीं करता। next time कोई blueprint से banata है, window missing होता है। यह *drift* है: plan एक cheez bolta है, environment doosri.

blueprint को jo rule चाहिए वह simple है: अगर aap blueprint के baahar ghar change करते हैं, तो aap blueprint update करते हैं job sign off होने से पहले। एक emergency change permanent debt ban jata है अगर इसके write back करना job close का hissa na ho.

और यहाँ वह hissa है jo analogy close करता है। blueprint ghar rebuild करता है। वह उसके अंदर *furniture* rebuild नहीं करता। एक blueprint walls, wiring, plumbing restore करता है — ghar के लिए ability. furniture, photos, documents अंदर data है, और unko एक alag recovery mechanism चाहिए: एक backup, और एक restore procedure jo aapne actually चला हुआ ho. green — ghar aa गया — का मतलब restored — ghar wapas — नहीं है।

---

## वैकल्पिक 2: examples

> **trigger:** "क्या aap एक real example dikha सकते हैं backup का jo restore नहीं ho saka?"
> **purpose:** production में backup और reconstruction failures के concrete examples.
> **duration:** ~2 min

यहाँ backup और reconstruction failures के तीन examples हैं, और har एक क्या sikhata है।

**example 1: backup jo isolated नहीं था.** एक payments company ne अपने database backups same cloud account में रखा, same credentials के under, जहाँ live database है। jab attacker application compromise किया, तो उनके पास live database और उसके backups दोनों तक pahuncha — और वह दोनों delete कर दिए। company के पास backup था, लेकिन वह primary के credentials से reachable था, तो वह एक recovery mechanism नहीं था एक risk का doosra copy था। fix यह था की backups alag account में move करें, alag credentials के under, policy के according retained. lesson: एक backup jo primary के credentials से accessible है, backup नहीं है।

**example 2: restore jo नौ ghante लेता है.** एक SaaS company के पास nightly backups और एक do ghante का RTO था। jab उनका database fail हुआ, तो unhonne restore start किया — और pakda की backup partial था, क्योंकि एक table old filter ne exclude कर दिया था। restore jo उनका कर सकते the missing table वाला था, और complete backup नौ ghante puraana था। unhonne देखा की restore procedure किसी tool version को refer करता था jo कोई install नहीं किया था। full restore नौ ghante लेता, RTO do के against. fix fast backup नहीं था। यह एक restore drill था, scheduled और non-disruptive, jo in donon problems को incident से पहले discover कर देता। lesson: एक restore jo kabhi नहीं चला, उसका unknown RTO है।

**example 3: hand-made topic.** एक payment reconciliation service अपना primary region kho देती है। standby चार ghante में aa jata है — और कुछ भी serve नहीं करता, क्योंकि एक message broker topic launch-week emergency में haath से बनाया गया था, जिसका retention policy सिर्फ़ console screenshot में exist करता था। standby का producer एक topic में publish करता है jo exist नहीं करता। topic *accidental infrastructure* था: वह exist करता था, authoritative था, और definition के लिए invisible था। fix topic का re-document करना नहीं था। यह एक reconstruction drill था — definition से environment को एक empty account में rebuild करना, और एक completeness check jo missing topic pakad देता। lesson: आपका infrastructure वह है jo aapne declare किया plus वह sab jo किसी ne kabhi haath से किया, और सिर्फ़ pehla hissa minutes में rebuild होता है।

तीनों में pattern: failure missing backup ya missing topic नहीं था। वह एक recovery capability थी jo kabhi exercise नहीं हुई — तो कोई नहीं janta था की backup complete है ya नहीं, credentials kaam करते हैं ya नहीं, procedure current है ya नहीं, ya definition true है ya नहीं।

---

## branching points का सारांश

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "infrastructure as code क्या है असली में? hum तो app का code likhte हैं — क्या farak है?" | Opening के बाद — "rebuild test, infrastructure पर apply करें" से पहले | alt 1: analogy |
| 2 | "क्या aap एक real example dikha सकते हैं backup का jo restore नहीं ho saka?" | "strand का closing" के बाद — "वह jo important है" से पहले | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
