---
title: FDE-F4.1.3 — Security, Privacy and Compliance — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F4.1.3
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 3
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 8, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.1.3_Security-Privacy-and-Compliance.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F4.1.3: Security, Privacy और Compliance

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F4, Unit 8, Lesson 3 — Security, Privacy और Compliance सिखाती है। एक-एक विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है। 
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं। 
---

## मुख्य स्प्ट

### शुरुवात — jo kaam kar di deletion

एक learner erasure का अपना adhikaar exercise करता है। platform use properly करता है: `users` में row delete किया गया, profile gone, enrolment anonymised, और request timestamp के साथ complete marked.

chhah hafton बाद, एक unrelated payment issue investigate कर रहा support engineer transaction reference के लिए logs में search करता है। search learner का **pura email address और उनके employer की salary structure के baare में paraphrased sawaal** return करती है — debug log line में captured, tutor call fail होने के waqt, kyoki error handler सोचा की request body diagnosis के लिए useful होगी।

और tee और searches, tee और जगह:

| कहाँ | क्या survive किया | kyon की कोई expected नहीं किया |
|---|---|---|
| A P I application log | Email, sawaal का text | redaction success path पर apply हुई; exception path whole request serialised |
| Vector index | Embedded sawaal का text | embeddings derived data है और deletion के scope में kabhi नहीं the |
| Analytics export | एक din का C S V, 400 din retained | export एक alag store है एक alag schedule के साथ jise कोई नहीं own करता |
| Test fixture | एक real ticket से sanitised-looking example | sanitisation names hata दिया लेकिन identifying detail नहीं |

deletion kaam किया। person नहीं गया, kyoki **record kabhi एक ही जगह नहीं था** — वह developer ne jo सोचा us जगह और platform ne jaha use daala us जगह था।

in चार stores में से har एक एक engineer ne real problem solve करने से बनाया था: debug log kyoki failure reproduce hard था, embedding kyoki tutor को retrieval चाहिए थी, export kyoki dashboard को history चाहिए थी, fixture kyoki bug को reproduction चाहिए थी। **un sab में से कोई भी us waqt mistake नहीं था jab वह किया गया था.** वह ek-ek karke without एक model किए गए the की personal data कहाँ jata है, और model ye chapter supply करता है।

[BRANCH: "D P D P A yahan asli mein kya maangti hai? Act ka zikr suna hai — engineering form kya hai?"]
→ वैकल्पिक 1: analogy

### Redaction woh layer fail hoti hai jo aap bhool gaye

D P D P A §8(4) और §8(5) Data Fiduciary को appropriate technical organisational measures और reasonable security safeguards implement करने की maang करती हैं। ye shabd statute हैं; engineering form narrower है और ज़्यादा useful है:

> **Personal data को collection के point पर minimise किया जाना चाहिए और persistence के har point पर mask किया जाना चाहिए jo data के लिए ज़रूरत नहीं है.**

do clauses हैं, और दोनों testable हैं। minimisation एक schema decision है। masking एक pipeline decision है। policy से कोई भी satisfied नहीं होता।

A I system CRUD application से ज़्यादा जगह में personal data handle करता है, और escape routes उसके according less obvious हैं:

| Route | ye कैसे होता है | ye kyon miss होता है |
|---|---|---|
| **Prompt और context** | retrieved documents personal data contain करते हैं और model provider के पास bheje जाते हैं | provider को system के hisse के roop में treat किया jata है, recipient नहीं |
| **Model output** | answer context से personal data paraphrases करता है | output को user का अपना data maana jata है, disclosure नहीं |
| **Application logs** | exception handlers request bodies serialise करते हैं | success paths को redaction मिलती है; failure paths को नहीं |
| **Traces और spans** | observability tooling default के roop में request और response payloads record करती है | tool setup पर एक baar configured किया गया, jise setup कर रहा था |
| **Test fixtures और eval items** | real cases को examples के roop में use किया jata है | "वह anonymised था" एक belief है, check नहीं |

pehla row ye domain के लिए specific है और architecture change करता है। F3.2.2 establish किया था की model egress एक boundary है; privacy consequence ye है की **provider एक Data Processor है, और personal data उसके पास bhejna legal terms attached एक disclosure है.**

hook का failure एक general pattern है: redaction वह जगह apply किया गया जहाँ developer soch रहा था, data likha जा रहा था us जगह नहीं। reliable placement **har sink के boundary पर** है, call site पर नहीं। control एक scrubbing stage है sink पर, और एक test jo एक known-personal string को sink तक नहीं pahunch सकता। **test ही artefact है** — kyoki "redaction कहाँ apply हुई है?" का jawab review में नहीं दिया जा सकता, और "canary string log तक pahunchti है?" एक do-line assertion है।

tee honest statements, kyoki privacy के baare में completeness claim करता हुआ chapter गलत bolega:

- **Pattern-based detectors pattern नहीं वाले cheez miss करते हैं.** एक naam, एक address, एक employer, free text में एक health condition. Regex Aadhaar-format string और card number dhundhta है; ye नहीं dhundhta की "chennai plant में operations manager जिसके wife की health achhi नहीं है".
- **Pseudonymisation anonymisation नहीं है.** identifier को token से replace करना अब भी एक retained field ya एक join से re-linkage allow करता है।
- **Minimisation masking से better है.** protect करने के लिए sasti data वह field है jo aap kabhi collect नहीं किया।

tisra sentence designs change करता है। stored question-and-answer history एक liability है एक UX benefit के साथ; benefit worth है ya नहीं liability business decision है, और ye explicit किया जाना चाहिए "hame ज़रूरत pad सकती है" defaulting के bajaye.

### Retention: record rehne wala saat jagah

D P D P A §8(7) purpose served ya consent withdrawn होने पर erasure की maang करती है, और §12 Data Principal को erasure का adhikaar देती है। engineering consequence ye है की **erasure एक operation नहीं है, ye एक inventory है.** aap jo enumerate नहीं किया उसके delete नहीं कर सकते, और enumeration एक data map है — diagram नहीं, एक register jise har entry के लिए owner है।

एक modern system record को उसके primary table से ज़्यादा जगह पर store करता है:

| # | जगह | typical retention | deletion kyon miss करता है |
|---|---|---|---|
| 1 | Primary database row | purpose खत्म होने तक | jo har कोई delete करता है |
| 2 | Application और access logs | 30–400 din | framework dwara likha गया, feature से नहीं |
| 3 | Traces और telemetry | 7–90 din | setup पर एक baar configured किया गया |
| 4 | Backups | 30–365 din | backup restore deleted data को re-create करता है |
| 5 | Caches और derived stores | minutes से indefinite | ephemeral treat किया गया, jo एक assumption है |
| 6 | Vector index और embeddings | rebuild तक | derived है, इसलिए "personal data नहीं", इसलिए bhool गया |
| 7 | Analytics और warehouse exports | 1–7 saal | एक alag team के पास एक alag schedule है |

is में do को ek-ek sentence मिलना चाहिए। **Backups:** backup एक point-in-time copy है, इसलिए restore करना legally erased data को resurrect करता है। resolution ye है की restore पर erasure *fir से* apply की jaaye — F3.2.3 restore drill jo ज़रूरत है उसका एक documented, tested step. **Embeddings:** instinct ye है की vector personal data नहीं है kyoki वह readable नहीं है। ye instinct do baar गलत है — embedding invert किया ya known text के against match किया जा सकता है, और वह *chunk* jise built किया गया था वह aksar इसके साथ rehta है। derived का मतलब exempt नहीं है।

> **Erasure आपके data map की property है। अगर aap record rehne वाली har जगह को enumerate नहीं कर सकते, to aap उसके erase नहीं कर सकते — aap सिर्फ़ वह जगह erase कर सकते है jo आपको yaad थी.**

### Act jo impose karta hai do schema requirements

do sections prose obligations के roop में padhne पर columns में directly translate होते हैं:

**§11 — information का adhikaar.** Data Principal processing की जा रही personal data का summary maang सकता है, processing activities, और *data share किया गया है उसके साथ all other Data Fiduciaries और Data Processors की identities.* engineering form एक **processor register है jo per data subject queryable है**: konse processors इससे person का data pakda, कौन से instrument के under, किसके लिए।

**§8(6) — breach notification.** Data Fiduciary Board और affected Data Principals को personal data breach के baare में notify करना चाहिए। ye notification window के अंदर jawab dene की maang करता है, **konse data subjects affect किए गए और उनके data की कौन si categories** — आपके telemetry से।

> **D P D P A की do obligations, engineering terms में, index requirements हैं: aap processors को data subject से dekh sake, और data subjects को incident से dekh sake.**

### woh launch gate jo engineering ka kaam nahi hai

D P D P A का cross-border regime F3.1.1 का subject था — notified negative list के साथ एक open list, इसलिए destinations configuration हैं। yehan engineering का addition ye है की **instrument traffic से पहले आगे आता है.**

processor relationship को personal data flows से पहले एक executed data processing instrument की ज़रूरत है, और ye एक aise gate का nirman करता है जिसका peculiar property है: ye एक aisa launch blocker है jise engineering clear नहीं कर सकता। platform का अपना record: launch inference provider के लिए एक compliant processing agreement के executed होने से पहले gated है, किसी भी learner query data flow से पहले, और constraint gateway पर enforce होता है — route synthetic data से test किया जा सकता है, और real data instrument confirm होने तक blocked rehta है।

| Element | engineering form |
|---|---|
| Instrument exist करता है | Release checklist में एक gate, counsel के पास owned, engineering के पास नहीं |
| Data उसके पहले नहीं flow करता | Gateway-level block, documentation note नहीं |
| Testing chal रही है | एक ही route पर synthetic data, taaki readiness legal के पीछे serialise नहीं ho |
| processing का region | एक declared, per data class asserted value |

tisra row वह है jo programme chalne रखता है: "legal signs होने तक test नहीं कर सकते" का alternative है "synthetic data से test करते हैं और gateway पर real data block करते हैं", jo दोनों faster है और safer है।

[BRANCH: "consent boolean ke roop mein store hua tha jisse problem aai ek real example dikha sakte ho?"]
→ वैकल्पिक 2: examples

### Consent as Code

D P D P A §6 consent की maang करता है — free, specific, informed, unconditional और unambiguous, clear affirmative action से दिया गया, purpose के ज़रूरत वाले data तक limited, और dene जैसे aasane से withdrawable. एक boolean column un में से कोई भी satisfied नहीं करता:

| Requirement | boolean क्या record नहीं कर सकता |
|---|---|
| **Specific** | ye consent कौन से purpose को cover करता है — एक flag purpose को bind नहीं कर सकता |
| **Informed** | person ne actually kis version notice देखा था |
| **Affirmative** | grant को constitute किया क्या action था, और वह pre-ticked था |
| **Same aasane से withdrawable** | withdrawal कब और कैसे हुआ, ya ye की वह हुआ ही था |
| **Necessary data तक limited** | कुछ नहीं — और कुछ नहीं है ye finding |

engineering form एक **append-only consent event log है**, jise current state events से derived किया jata है, उनके साथ stored नहीं: subject और purpose, notice version, timestamp और mechanism, action (grant ya withdraw, दोनों first-class events के roop में), और evidence की एक affirmative act हुआ था।

do consequences follow करती हैं। **Notice version एक first-class field है.** अगर notice materially change होता है, पहले दिया गया consent एक alag disclosure के लिए था। **Purpose binding वह है जिससे withdrawal computable होता है.** "consent withdraw करें" unactionable है; "purpose X के लिए consent withdraw करें" एक query है। har derived store के लिए एक rule है: X के लिए consent withdrawn ho वाले records के लिए delete, tombstone ya rebuild.

> **Consent user में rehne वाला state नहीं है। ye specific processing authorise करने वाली events का series है, और ye वह purpose तक useful है jo ise naam देता है.**

§4 consent ya §7 के under specified legitimate use पर processing allow करता है। distinction ye determine करता है की withdrawal processing rok देता है: consent के साथ, processing rokni चाहिए; legitimate use के साथ, withdrawal apply नहीं होता लेकिन basis record किया जाना चाहिए। failure mode ye है की jab consent inconvenient ho jaaye to consent-based processing के लिए legitimate use को एक escape hatch के roop में use करना — ye एक legal judgement है jo counsel के पास होनी चाहिए, cheaper schema chun रहे engineer के पास नहीं।

### compliance surface, ek table mein

| Obligation | Section | engineering artefact |
|---|---|---|
| lawful basis recorded | §4 | §7 ground, har processing activity basis field |
| notice दिया गया, versioned | §5, §6 | notice version consent event के साथ stored |
| consent as events, purpose-bound | §6 | mechanism evidence append-only log |
| purpose-end ya withdrawal पर erasure | §6, §8(7), §12 | saat-jagah deletion, post-restore step, derived-store rule |
| security safeguards | §8(4), §8(5) | sink पर redaction canary test; access control; encryption |
| breach notification | §8(6) | subject-by-incident index; timing measured |
| children's data | §9 | age assurance, और कोई भी behavioural tracking ya targeted advertising नहीं |
| processor disclosure | §11 | processor register per subject queryable |
| correction | §12 | audit के साथ mutable; correction खुद recorded |
| grievance | §13 | clock वाले route, email address नहीं |
| cross-border destinations | §16 | routing as configuration, per data class asserted |

do rows में cautions हैं। **Children's data (§9)** child का age18 वर्ष रखता है और children के लिए directed tracking, behavioural monitoring और targeted advertising prohibit करता है — एक learning product के लिए ye edge case नहीं है, और engineering sawaal ye है की age assurance real है और क्या analytics pipeline के पास "track नहीं किया जाना चाहिए" का category है। **SDF designation (§10)** government के dwara impose किया jata है, chosen नहीं, और DPIA, India-based DPO और एक independent annual audit lata है। design consequence anticipatory है: DPIA ज़्यादा sasta है अगर data map, processor register और retention schedule पहले से ही artefacts के roop में exist कर रहे हैं।

### woh jo important hai

> **aap jo enumerate नहीं किया उसके delete नहीं कर सकते, और jo aap dhundh नहीं सकते उन्हें notify नहीं कर सकते.**

hook का deletion capable था और person रहा, kyoki record एक row नहीं है — वह एक row है har copy के साथ jo system acche reasons से बनाया था। ye chapter का पूरा apparatus is sentence से follow करता है: data map, owner वाले retention schedule, sink-level redaction test, post-restore step, consent event log, do indexes.

और ye jo professional habit है ye install करता है वह jurisdiction change से survive करता है: **jab कोई obligation duty के roop में likha जाता है, to pucho की aap us duty को discharge किया कैसे, phir artefact banao.** retention policy जिसके साथ deleting job नहीं है, canary test के बिना redaction function, contract folder में processor list — har एक aisi claim है जिसके पीछे कोई test नहीं है। privacy work में, untested claim वह है jise jor से padha jayega.

### closing — F4.2.1 se pehle kya sochna hai

तीन sawaal:

1. D P D P A §8(4) और §8(5) do engineering rules ban जाते हैं। वह क्या हैं, और कौन schema decision है pipeline decision कौन है?
2. backup restore legally erased data resurrect क्या karega, और क्या step restore drill को safe banati है?
3. §6 के under boolean column consent नहीं rakh सकता क्या vajah से, और क्या withdrawal को computable banati है?

F4.2.1 — Logs, Metrics and Traces — से पहले: ye chapter ne jo observability constrain किया है — क्या record किया जा सकता है, और क्या ज़रूरत है — evaluation, release gates और incidents दोनों के depend करने वाले evidence ban jati है।

---

## वैकल्पिक 1: analogy

> **trigger:** "D P D P A यहाँ असली में क्या maangti है? Act का zikr suna है — engineering form क्या है?"
> **purpose:** landlord-tenant analogy से D P D P A engineering consequences samjhana.
> **duration:** ~2 min

is तरह socho. privacy obligation landlord के duty का tenant के लिए wahi है जैसे। law kahta है की landlord tenant की personal information safe rakhni है, lease खत्म होने पर deposit return karni है, और tenant को बताना है की flat की chavi कौन से और logon के पास है।

लेकिन ye baat है — law duties के terms में likha गया है, landlord actual में क्या करता है is terms में नहीं। engineering form वह है jo actual में होता है। "personal information safe रखना" ban jata है: tenant का phone number public noticeboard पर नहीं likhna, mail को table पर नहीं chhodna जहाँ कोई भी read कर sake. "lease खत्म होने पर deposit return करना" ban jata है: tenant jaane पर flat khaali करना — सिर्फ़ उनके posters hatana नहीं, बल्कि उनके samaan को drawer से, cupboard से, basement storage unit से, और attic backup box से hatana.

deletion story yahi है। learner ne platform से अपने data erase करने को kaha — lease खत्म करने। platform ne database में row delete किया, jo tenant के posters hatane jaisa है। लेकिन data log में भी था (landlord ne likha हुआ note), embedding store में भी था (maintenance team के लिए key का copy), analytics export में भी था (accounts office को spreadsheet), और test fixture में भी था (problem dikhane के लिए model flat). person नहीं गया, kyoki record kabhi एक ही जगह नहीं था।

और landlord analogy consent वाले bhaag को भी samjhati है। boolean consent flag lease पर "tenant agrees" वाला एक single checkbox jaisi है। लेकिन D P D P A §6 specific consent की maang करता है — tenant *kis cheez* के लिए agree करता है? informed — lease terms की *kis version*? affirmative — tenant actually sign किया, ya वह pre-ticked था? और same aasane से withdrawable — tenant एक ही दूर से अंदर आया था wahi दूर से बाहर nikal सकता है? checkbox ye क्या भी record नहीं कर सकता। engineering form एक event log है: tenant har baar consent de ya wapas le, kis purpose के लिए, notice के kis version के under, क्या action से। consent tenant में rehne वाला state नहीं है — ye specific cheez authorise करने वाली events का series है।

to sawaal "ham compliant है?" is sense में नहीं है document होने का। sawaal है "duty को discharge किया ye prove करने वाली artefact क्या होगी?" — और phir us artefact को banao.

---

## वैकल्पिक 2: examples

> **trigger:** "consent boolean के roop में store हुआ था जिससे problem aai एक real example dikha सकते ho?"
> **purpose:** production में privacy और consent failures के concrete examples.
> **duration:** ~2 min

privacy और consent failures के tee examples हैं, और har एक क्या sikhata है।

**example 1: boolean jise withdraw नहीं किया जा saka.** एक learning platform ne user record पर एक single `consent = true` boolean column store किया। learner ne marketing emails के लिए consent withdraw किया। support engineer ne boolean false पर flip किया — और learner को emails ruk गए। लेकिन system के पास कोई record नहीं था की consent *कौन si* purpose को cover करता था, learner ne kis notice version dekhi थी, ya *कब* withdrawal हुई थी। mahino बाद, learner ne पूछा की §11 के under platform उसके पास क्या data है। platform user row produce कर सकता था, लेकिन ye नहीं keh सकता था की consent कौन si purposes को cover किया था, konse processors ne उनका data pakada था, ya withdrawal analytics export तक pahunchi थी ya नहीं। boolean ne record किया की एक decision exist करता था, लेकिन ye नहीं की decision किसके लिए था। lesson: consent state नहीं है, purpose binding वाले event log है।

**example 2: deletion jo vector index chhod gai.** एक knowledge-base assistant ne user queries को embeddings के roop में vector index में store किया retrieval के लिए। user ne erasure का adhikaar exercise किया। platform ne user row delete किया, profile, और enrolment. chhah hafton बाद, support engineer ne user का sawaal paya — embedded और raw text नहीं था लेकिन context से identifiable — vector index में reh रहा था। "derived data personal data नहीं है" ye belief थी जिससे वह deletion scope से बाहर rakhne दिया गया था। lesson: derived का मतलब exempt नहीं है; embedding reconstructable है, और built गया chunk aksar इसके साथ rehta है।

**example 3: backup jise erased data wapas aa गया.** एक SaaS platform ne nightly backups chalaye. user ne account delete किया और row erase हुआ। tee hafton बाद, database failure ne most recent backup से restore करना forced किया — और user का row reappear ho गया, kyoki backup snapshot erasure से पहले लिया गया था। platform के पास कोई post-restore erasure step नहीं था, इसलिए disaster recovery exercise भी एक privacy incident था, jise us person ne paya जिसका data wapas aa गया था। lesson: backup एक point-in-time copy है, इसलिए restore legally erased data को resurrect करता है; restore पर erasure fir से apply होनी चाहिए, documented और tested step के roop में।

teenon में pattern: failure document का kami ya बड़ा actor नहीं था। वह एक aisa system था jo decision को record करता था लेकिन उसका scope नहीं, primary store delete करता था लेकिन derived store नहीं, ya backup restore किया बिना erasure को wapas apply करता था — kyoki obligation intention में reduce की गई थी artefact में नहीं, और har एक use की ज़रूरत के waqt paya गया।

---

## branching points का सारांश

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "D P D P A यहाँ असली में क्या maangti है? Act का zikr suna है — engineering form क्या है?" | Opening के बाद — "Redaction वह layer fail होती है jo aap bhool गए" से पहले | alt 1: analogy |
| 2 | "consent boolean के roop में store हुआ था जिससे problem aai एक real example dikha सकते ho?" | "वह launch gate jo engineering का kaam नहीं है" के बाद — "Consent as Code" से पहले | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
