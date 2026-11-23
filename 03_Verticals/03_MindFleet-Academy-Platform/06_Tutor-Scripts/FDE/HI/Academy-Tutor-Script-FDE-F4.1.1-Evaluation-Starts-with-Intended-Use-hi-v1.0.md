---
title: FDE-F4.1.1 — Evaluation Starts with Intended Use — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F4.1.1
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 1
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 8, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.1.1_Evaluation-Starts-with-Intended-Use.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F4.1.1: intended use से शुरुवात evaluation

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F4, Unit 8, Lesson 1 — intended use से शुरुवात evaluation सिखाती है। एक-एक विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है। 
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं। 
---

## मुख्य स्प्ट

### शुरुवात — 0.94 और बेकार

एक टीम एक document assistant एक बैंक के credit department के लिए भेजती है। शुरुवात से पहले वे एक evaluation चलाती है: 200 question-answer pairs, department के policy manual से लिए गए, hand-verified. assistant exact-match में 0.94, similarity metric में 0.91 प्राप्त करती है। शुरुवात अmaskinत कर दी जाती है। पहला सप्ताह में, एक credit officer पूछता है कि एक विशेष restructuring specific treatment के लिए qualifications entertain करता है या नहीं. assistant confiance से उत्तर देती है, वह paragraph को cited करती है जो वह पायाी — वह paragraph लागू होगा, अगर department ने दो क्वार्टर पहले जारी किया गया एक circular इस manual में नहीं जोड़ा गया था, तो इसने उसे superseded कर दिया था। 
evaluator ने गलत कुछ नहीं किया. 200 items वास्तविक प्रश्न थे, वास्तविक document से लिए गए और hand-checked. उनमें से हर एक का उत्तर assistant को दिए गए text से दिया जा सकता था. set internally flawless था और वह businesses की दीवानी बात पूछता है: **जब उत्तर किसी चीज़ पर निर्भर करता है जो source नहीं कहता तो क्या होता है?**

 उस test set की तीन विशेषताएं थीं जो विफलता को अनिवार्य बना देती थीं, और उनमें से कोई भी coding defect नहीं है:

| set की विशेषता | यह क्या सुनिश्चित किया |
|---|---|
| एक document से बनाया गया | दूसरी source की आवश्यकता वाली चीज़ external थी, इसलिए source conflict untested था |
| साफ, उत्तर देने योग्य प्रश्नों से बनाया गया | "corpus से उत्तर देने योग्य" inclusion की एक शर्त थी, इसलिए abstention untested था |
| reference answer से similarity से स्कोर किया गया | reference से resembling confidence wrong उत्तर ठीक स्कोर करता है, इसलिए *confidence under uncertainty* untested था |

0.94 का स्कोर सटीक था। यह गलत चीज़ की सटीकमापना थी, जो evaluation की साधारण विफलता mode है, और इसे असली items के साथ सुधार नहीं किया जा सकता। एक ही document से दो हज़ार प्रश्न अधिक तटस्थ 0.94 का उत्पादन करते हैं। यह chapter है: **test set system के उद्देश्य के बारे में एक कथन है, और यदि उस कथन को कभी सकल्प से नहीं बनाया जाता है, तो examples को संयोजित करने वाले व्यक्ति द्वारा बनाया जाता है.**

[BRANCH: "evaluation यहाँ असली में क्या कर रहा है? हम model outputsमापना कर रहे हैं — यह केवल accuracy ही तो नहीं है?"]
→ वैकल्पिक 1: analogy

### intended use test की specification है

एक evaluation set को feature list से डिज़ाइन नहीं किया जा सकता। इसे intended use से डिज़ाइन किया जाता है, और intended use एक shape रखता है:

| Field | यह किस प्रश्न का उत्तर देता है | यह test set में क्या बनाता है |
|---|---|---|
| **Actor** | कौन इस्तेमाल करता है, क्या expertise के साथ | उत्तर कितने स्तर पर सही होने चाहिए |
| **Decision** | इसके बाद वे अलग से क्या करते हैं | कौन-से गलतियाँ consequence हैं और कौन-से cosmetic |
| **Consequence** | जब यह गलत होता है तो क्या होता है | metric को दर्शानी चाहिए error asymmetry |
| **Boundary** | यह क्याअस्वीकार, defer या escalate करना चाहिए | abstention stratum, jota कोई natural sample provide नहीं करता |

चौथा field, evaluation को benchmark से अलग करता है। असली उपयोग से those प्रश्न पैदा होते हैं jota refusal  चाहिए — out of scope, sources से उत्तर देने में असमर्थ, system को authorization न होने वाला judgement की आवश्यकता. "questions we could answer" से sampled test set मेंइनमें कोई नहीं है, इसलिए यह पेशेवर संदर्भ में सबसे महत्वपूर्ण विफलता को detect नहीं कर सकता: **refusal आवश्यक थाजो एक fluent उत्तर.**

> **jo system refusal कर सकता है use वाले har system के लिए refusal के roop में सही output वाले items की stratum चाहिए। अगर set में aisi कोई stratum नहीं है, to system का refusal behavior evaluated नहीं होता, और ise pehli baar एक user dwara test किया jayega.**

### ek score ke liye teen comparisons chahiye

एक alag number evidence नहीं है। "0.91" कुछ नहीं kehta jab तक तीन references के against नहीं laya jata:

| Reference | प्रश्न | absent है, to number |
|---|---|---|
| **Baseline** | better than what? | Uninterpretable — lookup table, ya previous version, ya human, ya कुछ नहीं |
| **Population** | कौन से inputs पर? | Unscalable — traffic से similarity नहीं rakhne वाले sample पर score |
| **Each error की cost** | किसी एक direction में गलत? | Misleading — asymmetric problem पर symmetric metric |

doosra row, bai evaluation projects kadhi chupke fail होता है। set को usage से नहीं documents से ekthera किया jata है, इसलिए wo users के sawaalon को represent नहीं करता corpus के structure को करता है। एक system corpus में 0.95 score कर सकता है और traffic पर mediocre ho सकता है, और दोनों numbers honest है।

tisra row design decision है। credit, insurance और compliance work में do error directions comparable नहीं हैं: एक false statement jise act किया जा sake unexpected referral से kahin ज़्यादा cost करता है। एक accuracy figure उन्हें average कर देती है, उन्हें saman rate पर pricing का dusra tarika है — किसी ne किया हुआ decision नहीं।

### metric hierarchy

तीन tiers, system को तीनों चाहिए:

| Tier | ye क्या measure करता है | strength | weakness |
|---|---|---|---|
| **Task metric** | output ne specification को satisfy किया | Cheap, automatable, stable | form को substance के बाद reward करता है |
| **Error-class metric** | failures में, कौन sa | Actionable; dusra fix chalane वाला | labelled taxonomy की ज़रूरत है |
| **Outcome metric** | decision improve हुआ? | business jo देखता है वह | slow, expensive, aksar available नहीं |

middle tier, bai evaluation work actual में kaam करता है। "0.78" kehta है कुछ नहीं करना। "22 failures में से, 14 source-staleness the, 5 wrong-scope refusals, 3 formatting" agle क्या fix करना है और fix करने के बाद क्या numbers expected है kehta है।

### eval asset ek artefact hai, script nahi

एक evaluation set controlled document की har property रखता है: versioned है, its provenance recorded है, its distribution known है, और access restricted है। do reasons हैं, दोनों non-negotiable हैं:

**Contamination.** अगर evaluation items prompt examples में, few-shot set में, ya system retrieve करता है वह corpus में dikhe, to score capability का नहीं test का recall measure करता है। ye hypothetical नहीं है; ye default outcome है jab same engineer examples और items donu likhe.

**Stationarity.** set deliberate change होनी चाहिए, score change system change के लिए kahe. अगर items ad hoc har waqt add किए जाते हैं jab कुछ break होता है, to metric का history quality का record नहीं set की growth का है।

| rule | kyon |
|---|---|
| retrievable corpus में eval items store नहीं करना | warna retrieval answer key return करता है |
| prompt examples के roop में eval items reuse नहीं करना | warna examples test sikha देते हैं |
| set को version करें; reasons के साथ additions record करें | warna metric का trend bekaar है |
| set के read access restrict करें | एक ही failure, doosra rasta: helpful colleague से leakage |

### resolution: gate uske item count se fine nahi ho sakta

एक evaluation set **resolution** रखता है, size से determine होता है, और resolution से fine threshold एक threshold नहीं है — decimal point के साथ noise है।

N items के साथ, एक item 1/N worth है। 20 items पर, एक 0.90 gate का passing score 18 correct है, और 17 fail है। एक flaky item result 5 points से move करता है। 200 items पर, एक item half point worth है, और wahi gate measurement है।

> **gate pass करने वाले item count से item count chuno: allowed slack के har point के लिए कम से कम 10 items, और itne items jinpe threshold whole number of items पर rehti है.**

2 points tolerance वाले 0.90 gate के लिए, वह lagbhag 200 items है। teams aksar 30 के साथ launch करती हैं, fir ek-item regression real है ya नहीं पर argument करती हैं — एक aisa argument jo set solve नहीं सकता, kyoki set itna छोटा difference dekh नहीं सकता।

[BRANCH: "refusal cases nahi dalne se fail hui evaluation set ka real example dikha sakte ho?"]
→ वैकल्पिक 2: examples

### Building a Set That Can Fail Honestly

real questions का uniform random sample सही शुरुआत है और kabhi भी kafi नहीं है, kyoki interesting cases construction से rare हैं। solution stratified sampling है: jo categories matter हैं उन्हें define करें, har एक में sample करें, reporting में weight करें।

| Stratum | ye क्या present होना चाहिए | Typical source |
|---|---|---|
| **Common intent** | traffic का bulk; isme failure constant cost है | Production logs |
| **Boundary of scope** | जहाँ system को refusal करना चाहिए | Expert construction |
| **Source conflict** | do documents disagree करते हैं, ya एक stale है | Document audit |
| **Thin evidence** | answer exists है लेकिन barely supported | Retrieval analysis |
| **Ambiguous request** | एक human clarifying question puchhega | Expert construction |
| **Adversarial** | prompt injection, malformed input, off-policy asks | Red-team construction |
| **Multi-step** | do ya us से ज़्यादा sources combine करने की ज़रूरत | Expert construction |

un sat में से chhe logs से sample नहीं किए जा सकते, kyoki production उन्हें abhi produce नहीं किया है — system उन्हें refusing कर रहा है, ya किसी ne koshish नहीं की। **logs से banai गई evaluation set system का past evaluate करती है, edges नहीं.** isiliye eval construction एक expert activity है, data-extraction task नहीं।

### contamination pass

set accept होते waqt पहले, tee check करें, ek-ek alag rasta pakadta है:

| check | method |
|---|---|
| Corpus overlap | item text को indexed corpus के against compare करें; exact और near-duplicate |
| Prompt overlap | usage में har prompt template में har example के against compare करें |
| Historian leakage | confirm करें की items system build होते waqt likhe गए summary document से नहीं lie गए |

tisra subtle है। अगर items post-launch retrospective से likh गए हैं, to ye team ne failure से क्या seekh था encode करते हैं, system exactly wahi cases पर achha score karega jisme वह पहले fail हुआ था — किसी improvement नहीं kyoki test hindsight के साथ likha था।

### item ek record hai, sentence nahi

har item एक structured record है, और fields set maintain ho सकती है ya rebuild karni pad सकती हैं:

| Field | kyon |
|---|---|
| Input, user send karega waise | Verbatim traffic difficulty preserve करता है; cleaned-up questions आसान हैं |
| Expected output ya expected behaviour | "must refuse" को first-class expectation के roop में include करें |
| Grounded fact और उसका source location | item re-verified ho sake jab corpus change ho |
| Stratum | per-stratum reporting और coverage accounting possible banata है |
| Author और date | provenance turnover से survive करता है |
| Difficulty ya confidence | set को extend के साथ rebalance किया जा sake |

tisra field, set को survivable banata है। documents change होते हैं; jab source move ho, to उसके साथ rest वाले har item को re-verify ya retire करना padega. source anchors नहीं वाले questions का set maintain नहीं किया जा सकता — सिर्फ़ उसके baare में argument किया जा सकता है।

### failure se set badhana

sab से valuable items advance में नहीं likhe जाते। ye production में paye गए failures हैं, jo definition से traffic distribution के अंदर और test set की imagination से baahar हैं।

discipline एक loop है, और owner की ज़रूरत है:

| step | artefact |
|---|---|
| A failure reported ya discover हुआ | Incident ya user report |
| वह एक reproducible item में reduce हुआ | New versioned item, stratum और source anchor के साथ |
| item current system के against fail करने की confirm हुई | एक red test, fix से पहले proven |
| fix किया गया | — |
| item pass करने की confirm हुई | regression permanent ban गई |

ye F1 का test-first discipline है, code के bajaye capability के लिए apply, और उसकी wahi property है: **एक bug jo एक baar मिला, dubara sasti में नहीं mil सकता.** failures से नहीं badhne वाला evaluation set system की original confidence का monument ban jata है।

### ek score kya nahi bata sakta

एक metric valid है jab वह aisi construct measure करता है jo aap claim करता ho. reference answer से similarity *resemblance* का measure है; ye claim की वह *correctness* measure करता है एक argument की ज़रूरत है, और bank के case में argument false था — fluent, well-sourced, stale answer correct answer से बहुत resembling है।

Messick की framing यहाँ useful है: validity inference की property है, instrument की नहीं। number valid ya invalid नहीं; आपके लिए jo sentence वह kahe उसकी property है।

> **वह sentence likho jo score आपको kahne के adhikaar देता है। अगर sentence measurement से ज़्यादा mazboot है, to measurement over-read ho रहा है — और defect metric नहीं, over-reading है.**

pratyaksh, इससे report में har metric अपना entitlement leke आता है: "200 document-sourced items पर reference answers से 0.91 similarity" honest है। "0.91 accurate" नहीं है, और difference tee words है।

bai teams outcomes measure नहीं कर सकती, इसलिए वह proxy measure करती है। वह legitimate है, itni der तक की proxy evidence से outcome से joda हुआ है और connection re-checked किया जा रहा है।

| Proxy | intended construct | capture नहीं कर pata |
|---|---|---|
| reference से similarity | Correctness | well-paraphrasing confident wrongness |
| retrieved context से faithfulness | Grounding | context sufficient ya current था |
| Citation presence | Attributability | citation claim को support करता है |
| User thumbs-up | Usefulness | user judge करने की position में था |
| Latency percentiles | Experience | answer worth waiting था |

एक aak number business को business jo करना है वह trade collapse कर देता है। trade में do levers हैं, और वह opposite directions में move करते हैं:

| Lever | ise badhane से | cost |
|---|---|---|
| **Coverage** — दिए गए answers | और jawab देना, thin evidence के साथ भी | और गलत jawabon को act किया जा sake |
| **Precision** — सही answers | और refusal करना, ज़्यादा mazboot evidence की maang | humans के लिए और sawaalon का rukh |

"0.87" publish करना conceal करता है की system us curve पर कहाँ है, और curve एक business decision है, engineering नहीं। honest report उसकी एक point है: *18% refusal rate में, दिए गए answers में 96% सही the, और 18% ne analyst time का एक din 40 minutes cost किया.*

वह sentence से argument किया जा सकता है, pricing किया जा सकता है, change किया जा सकता है। एक accuracy figure सिर्फ़ trust किया जा सकता है ya doubt किया जा सकता है।

### evaluation ek permanent function hai, phase nahi

| activity | cadence | owner |
|---|---|---|
| har release पर set chalo | Continuous | Engineering |
| har failure से items add करें | per incident | Engineering, reviewed |
| changed sources के against items re-verify करें | per corpus change | Content owner |
| traffic के against strata re-audit करें | per quarter | Product |
| coverage/precision position re-decide करें | per quarter, business के साथ | Product और commercial |

tisra row, jo quietly rot होती है। documents superseded ho जाते हैं, और superseded document को anchor वाले evaluation set के लिए kabhi भी stale नहीं है — actively misleading है, kyoki system abhi correctly ignoring एक obsolete source को penalise कर सकता है।

**Test set एक perishable asset है.** इसकी maintenance cost है, और jo organisation first construction fund करती है और upkeep नहीं, वह yaad रखा गया number के साथ haath dhali jati है, trusted measurement नहीं।

### woh jo important hai

> **Evaluation वह discipline है jo ye likhna है की aap क्या evidence को accept karoge — jab तक tumhein कोई result pyara na ho.**

bank का 0.94 lie नहीं था। वह एक set के baare में sach bolne वाला था jisme silently ye decide किया गया था की "good" क्या है — एक ही saaf document से answerable questions — और बाद के har decision ne वह decision inherit किया बिना usko dekhe.

corrective एक behtar metric नहीं है। वह ordering है: intended use, fir expected behaviour including refusal, fir strata, fir items, fir metric, fir gate. **har step एक aisi decision है jise agle step depend करता है, और एक skip करना waqt bachata नहीं है — decision को एक aise जगह पर move कर देता है जहाँ कोई भी usko review नहीं कर सकता.**

### closing — F4.1.2 se pehle kya sochna hai

तीन sawaal:

1. test set generate करने वाले चार intended-use fields कौन से हैं, और refusal stratum कौन एक generate करता है?
2. एक score को मतलब के लिए तीन references की ज़रूरत है। उन्हें naam do, और ek-ek absent होने पर number क्या ban jata है।
3. validity inference की property है instrument की नहीं kis vajah से?

F4.1.2 — R A G and Agent Evaluation — से पहले: ye sets live measurement pipeline से मिलती हैं। चार dimensions, per-mode thresholds, एक judge jo खुद एक model है, और ye भी की jab एक dimension gate के niche है और baaki pass हैं to क्या करना है।

---

## वैकल्पिक 1: analogy

> **trigger:** "evaluation यहाँ असली में क्या कर रहा है? हम model outputsमापना कर रहे हैं — यह केवल accuracy ही तो नहीं है?"
> **purpose:** driving-licence analogy से evaluation samjhana.
> **duration:** ~2 min

इसका maan lo. accuracy एक car kitni tezi से chal सकती है उसकी measure jaisa है। लेकिन driving licence test "tum kitni tezi से drive कर सकते ho" नहीं है — "tum safely drive कर सकते ho, rules के अंदर, tumhein jo actually conditions milenge unme" है। examiner tumhari top speed से कोई parwaah नहीं करता। वह देखता है की tum stop sign पर rukte ho, turn करने से पहले signal करते ho, और weather बड़ा होने पर अपनी lane में rahte ho.

evaluation wahi है। एक set पर 0.94 score "candidate manoeuvres test में 94% get किया" के jaisa है — और अगर test का har sawaal "wide, empty garage में good lighting के साथ reverse करें" है, to 94% ye tumhein rainy highway पर drive कर सकते ho ya नहीं के baare में कुछ नहीं बताती।

चार fields test की specification हैं। **Actor** — test kis पर किया जा रहा है, और क्या standard के against. learner driver professional racer से alag तरह judge होता है। **Decision** — score kis kaam के लिए है। main certification कर रहा hoon, ya सिर्फ़ curious hoon? **Consequence** — candidate stop sign पर na rukte to क्या होता। parking lot में near-miss intersection में near-miss नहीं है। **Boundary** — candidate क्या refuse करना चाहिए, ya "main नहीं जानता" kehna चाहिए।

और boundary field वह है jo har कोई bhool jata है। manoeuvre करना mumkin है ye सिर्फ़ पूछता waala driving test, kabhi नहीं पूछता की "manoeuvre नहीं करना चाहिए ye kabhi jaan lo". एक aisa system jo refuse कर सकता है use refusal के roop में सही output वाले items की stratum चाहिए — और अगर वह stratum missing है, to system first baar एक really unanswerable question से dur karega, वह test में नहीं, user के saamne seekhega.

to sawaal "ye kitni accurate है" नहीं है। sawaal है "is number से main कौन sa statement बनाने के adhikaar रखता hoon, और वह statement business actually kehna चाहती है वह है?"

---

## वैकल्पिक 2: examples

> **trigger:** "refusal cases नहीं dalne से fail हुई evaluation set का real example dikha सकते ho?"
> **purpose:** production में evaluation-set failures के concrete examples.
> **duration:** ~2 min

refusal cases नहीं dalne से fail हुई evaluation set के tee examples हैं, और har एक क्या sikhata है।

**example 1: missing refusal stratum.** एक healthcare assistant hospital के internal protocols के sawaalon का jawab dene के लिए बनाया गया था। evaluation set में 300 items the, protocols से लिए गए, har एक के लिए reference answer, similarity से score किए गए। assistant 0.92 score की। एक mahine में, एक patient ne specialist की sign-off की ज़रूरत padne वाला treatment पूछा — और assistant ne superseded protocol से confidence के साथ jawab दिया। set में "specialist की ज़रूरत है; main इसका jawab नहीं de सकता" सही jawab होने वाला एक भी item नहीं था। answerable questions से bana हुआ set system का refusal behaviour evaluate नहीं कर सकता, और वह behaviour pehli baar user dwara test किया jayega.

**example 2: contaminated set.** एक financial-reporting assistant quarterly-report sawaalon पर evaluate किया गया। eval items likhne waale same team ne prompt examples भी likhe, और kai items few-shot examples में aa गए। assistant 0.89 score किया। ye number baari baat examples की recall measured — system ne prompt construction के dauran jawab देखा था। jo sawaal examples में नहीं था उसके आते ही, performance gir गई। lesson: अगर evaluation items prompt examples में ya corpus में dikhte हैं, to score capability का नहीं test की recall measured करता है।

**example 3: set with no source anchors.** एक internal policy assistant 200 items पर evaluate किया गया, har एक के लिए sawaal और reference answer, लेकिन answer कौन से clause ya document पर depend करता है वह कोई field नहीं था। policy revised हुई to system वह items fail होने लगा jo अब सही the — kyoki eval अब भी old wording expect कर रही थी। system regressed हुआ ya set stale ho गई किसी को नहीं pata चला, kyoki re-verify के लिए कोई source anchor नहीं था। lesson: source anchors नहीं वाले questions का set maintain नहीं किया जा सकता; सिर्फ़ उसके baare में argument किया जा सकता है।

teenon में pattern: failure missing metric ya bad model नहीं था। एक aisi set थी jo intended use के against design नहीं हुई थी — वह aasaan measure किया जा sakne waale cheez measured कर रही थी, और business का risk था waha gap paya गया।

---

## branching points का सारांश

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "evaluation यहाँ असली में क्या कर रहा है? हम model outputsमापना कर रहे हैं — यह केवल accuracy ही तो नहीं है?" | Opening के बाद — "intended use test की specification" से पहले | alt 1: analogy |
| 2 | "refusal cases नहीं dalne से fail हुई evaluation set का real example dikha सकते ho?" | "failure से set badhana" के बाद — "एक score क्या नहीं bata सकता" से पहले | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
