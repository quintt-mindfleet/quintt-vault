---
title: FDE-F4.1.1 — Evaluation Starts with Intended Use — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F4.1.1
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 1
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 8, Lesson 1
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.1.1_Evaluation-Starts-with-Intended-Use.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F4.1.1: intended use से शुरुवात evaluation

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F4, Unit 8, Lesson 1 — intended use से शुरुवात evaluation सिखाती है. एक-एक विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में. व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है.
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है. वैकल्पिक स्คริप्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए. कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं.

---

## मुख्य स्คริप्ट

### शुरुवात — 0.94 और बेकार

एक टीम एक document assistant एक बैंक के credit department के लिए भेजती है. शुरुवात से पहले वे एक evaluation चलाती है: 200 question-answer pairs, department के policy manual से लिए गए, hand-verified. assistant exact-match में 0.94, similarity metric में 0.91 प्राप्त करती है. शुरुवात अmaskinत कर दी जाती है.

पहला सप्ताह में, एक credit officer पूछता है कि एक विशेष restructuring specific treatment के लिए qualifications entertain करता है या नहीं. assistant confiance से उत्तर देती है, वह paragraph को cited करती है जो वह تاپقانी — वह paragraph लागू होगा, अगर department ने दो क्वार्टर पहले जारी किया गया एक circular इस manual में नहीं जोड़ा गया था, तो इसने उसे superseded कर दिया था.

evaluator ने गलत कुछ नहीं किया. 200 items वास्तविक प्रश्न थे, वास्तविक document से लिए गए और hand-checked. उनमें से हर एक का उत्तर assistant को दिए गए text से दिया जा सकता था. set internally flawless था और वह businesses की दीवानी बात पूछता है: **जब उत्तर किसी चीज़ पर निर्भर करता है जो source नहीं कहता तो क्या होता है?**

 उस test set की तीन विशेषताएं थीं जो विफलता को अनिवार्य बना देती थीं, और उनमें से कोई भी coding defect नहीं है:

| set की विशेषता | यह क्या सुनिश्चित किया |
|---|---|
| एक document से बनाया गया | दूसरी source की आवश्यकता वाली चीज़ external थी, इसलिए source conflict untested था |
| साफ, उत्तर देने योग्य प्रश्नों से बनाया गया | "corpus से उत्तर देने योग्य" inclusion की एक शर्त थी, इसलिए abstention untested था |
| reference answer से similarity से स्कोर किया गया | reference से resembling confidence wrong उत्तर ठीक स्कोर करता है, इसलिए *confidence under uncertainty* untested था |

0.94 का स्कोर सटीक था. यह गलत चीज़ की सटीक测量 थी, जो evaluation की साधारण विफलता mode है, और इसे असली items के साथ सुधार नहीं किया जा सकता. एक ही document से दो हज़ार प्रश्न अधिक तटस्थ 0.94 का उत्पादन करते हैं.

यह chapter है: **test set system के उद्देश्य के बारे में एक कथन है, और यदि उस कथन को कभी सकल्प से नहीं बनाया जाता है, तो examples को संयोजित करने वाले व्यक्ति द्वारा बनाया जाता है.**

[BRANCH: "evaluation यहाँ असली में क्या कर रहा है? हम model outputs测量 कर रहे हैं — यह केवल accuracy ही तो नहीं है?"]
→ वैकल्पिक 1: analogy

### intended use test की specification है

एक evaluation set को feature list से डिज़ाइन नहीं किया जा सकता. इसे intended use से डिज़ाइन किया जाता है, और intended use एक shape रखता है:

| Field | यह किस प्रश्न का उत्तर देता है | यह test set में क्या बनाता है |
|---|---|---|
| **Actor** | कौन इस्तेमाल करता है, क्या expertise के साथ | उत्तर कितने स्तर पर सही होने चाहिए |
| **Decision** | इसके बाद वे अलग से क्या करते हैं | कौन-से गलतियाँ consequence हैं और कौन-से cosmetic |
| **Consequence** | जब यह गलत होता है तो क्या होता है | metric को दर्शानी चाहिए error asymmetry |
| **Boundary** | यह क्याปฏิเสธ, defer या escalate करना चाहिए | abstention stratum, jota koi natural sample provide nahi karta |

चौथा field, evaluation को benchmark से अलग करता है. असली उपयोग से those प्रश्न पैदा होते हैं jota refusal ᠶᠣᠰᠣ चाहिए — out of scope, sources से उत्तर देने में असमर्थ, system को authorization न होने वाला judgement की आवश्यकता. "questions we could answer" से sampled test set मेंइनमें कोई नहीं है, इसलिए यह كەسپىي संदर्भ में सबसे महत्वपूर्ण विफलता को detect नहीं कर सकता: **refusal आवश्यक थाที่곳 एक fluent उत्तर.**

> **jo system refusal कर सकता है use wale har system ke liye refusal ke roop mein sahi output wale items ki stratum chahiye. agar set mein aisi koi stratum nahi hai, to system ka refusal behavior evaluated nahi hota, aur ise pehli baar ek user dwara test kiya jayega.**

### ek score ke liye teen comparisons chahiye

ek alag number evidence nahi hai. "0.91" kuch nahi kehta jab tak teen references ke against nahi laya jata:

| Reference | प्रश्न | absent hai, to number |
|---|---|---|
| **Baseline** | better than what? | Uninterpretable — lookup table, ya previous version, ya human, ya kuch nahi |
| **Population** | kaunse inputs pe? | Unscalable — traffic se similarity nahi rakhne wale sample pe score |
| **Each error ki cost** | kisi ek direction mein galat? | Misleading — asymmetric problem pe symmetric metric |

doosra row, bai evaluation projects kadhi chupke fail hota hai. set ko usage se nahi documents se ekthera kiya jata hai, isliye wo users ke sawaalon ko represent nahi karta corpus ke structure ko karta hai. ek system corpus mein 0.95 score kar sakta hai aur traffic pe mediocre ho sakta hai, aur dono numbers honest hai.

tisra row design decision hai. credit, insurance aur compliance work mein do error directions comparable nahi hain: ek false statement jise act kiya ja sake unexpected referral se kahin zyada cost karta hai. ek accuracy figure unhe average kar deti hai, unhe saman rate par pricing ka dusra tarika hai — kisi ne kiya hua decision nahi.

### metric hierarchy

teen tiers, system ko teeno chahiye:

| Tier | ye kya measure karta hai | strength | weakness |
|---|---|---|---|
| **Task metric** | output ne specification ko satisfy kiya | Cheap, automatable, stable | form ko substance ke baad reward karta hai |
| **Error-class metric** | failures mein, kaun sa | Actionable; dusra fix chalane wala | labelled taxonomy ki zaroorat hai |
| **Outcome metric** | decision improve hua? | business jo dekhta hai woh | slow, expensive, aksar available nahi |

middle tier, bai evaluation work actual mein kaam karta hai. "0.78" kehta hai kuch nahi karna. "22 failures mein se, 14 source-staleness the, 5 wrong-scope refusals, 3 formatting" agle kya fix karna hai aur fix karne ke baad kya numbers expected hai kehta hai.

### eval asset ek artefact hai, script nahi

ek evaluation set controlled document ki har property rakhta hai: versioned hai, its provenance recorded hai, its distribution known hai, aur access restricted hai. do reasons hain, dono non-negotiable hain:

**Contamination.** agar evaluation items prompt examples mein, few-shot set mein, ya system retrieve karta hai woh corpus mein dikhe, to score capability ka nahi test ka recall measure karta hai. ye hypothetical nahi hai; ye default outcome hai jab same engineer examples aur items donu likhe.

**Stationarity.** set deliberate change honi chahiye, score change system change ke liye kahe. agar items ad hoc har waqt add kiye jaate hain jab kuch break hota hai, to metric ka history quality ka record nahi set ki growth ka hai.

| rule | kyon |
|---|---|
| retrievable corpus mein eval items store nahi karna | warna retrieval answer key return karta hai |
| prompt examples ke roop mein eval items reuse nahi karna | warna examples test sikha dete hain |
| set ko version karo; reasons ke saath additions record karo | warna metric ka trend bekaar hai |
| set ke read access restrict karo | ek hi failure, doosra rasta: helpful colleague se leakage |

### resolution: gate uske item count se fine nahi ho sakta

ek evaluation set **resolution** rakhta hai, size se determine hota hai, aur resolution se fine threshold ek threshold nahi hai — decimal point ke saath noise hai.

N items ke saath, ek item 1/N worth hai. 20 items pe, ek 0.90 gate ka passing score 18 correct hai, aur 17 fail hai. ek flaky item result 5 points se move karta hai. 200 items pe, ek item half point worth hai, aur wahi gate measurement hai.

> **gate pass karne wale item count se item count chuno: allowed slack ke har point ke liye kam se kam 10 items, aur itne items jinpe threshold whole number of items pe rehti hai.**

2 points tolerance wale 0.90 gate ke liye, woh lagbhag 200 items hai. teams aksar 30 ke saath launch karti hain, fir ek-item regression real hai ya nahi par argument karti hain — ek aisa argument jo set solve nahi sakta, kyoki set itna chhota difference dekh nahi sakta.

[BRANCH: "refusal cases nahi dalne se fail hui evaluation set ka real example dikha sakte ho?"]
→ वैकल्पिक 2: examples

### Building a Set That Can Fail Honestly

real questions ka uniform random sample sahi shuruat hai aur kabhi bhi kafi nahi hai, kyoki interesting cases construction se rare hain. solution stratified sampling hai: jo categories matter hain unhe define karo, har ek mein sample karo, reporting mein weight karo.

| Stratum | ye kya present hona chahiye | Typical source |
|---|---|---|
| **Common intent** | traffic ka bulk; isme failure constant cost hai | Production logs |
| **Boundary of scope** | jahan system ko refusal karna chahiye | Expert construction |
| **Source conflict** | do documents disagree karte hain, ya ek stale hai | Document audit |
| **Thin evidence** | answer exists hai lekin barely supported | Retrieval analysis |
| **Ambiguous request** | ek human clarifying question puchhega | Expert construction |
| **Adversarial** | prompt injection, malformed input, off-policy asks | Red-team construction |
| **Multi-step** | do ya us se zyada sources combine karne ki zaroorat | Expert construction |

un sat mein se chhe logs se sample nahi kiye ja sakte, kyoki production unhe abhi produce nahi kiya hai — system unhe refusing kar raha hai, ya kisi ne koshish nahi ki. **logs se banai gayi evaluation set system ka past evaluate karti hai, edges nahi.** isiliye eval construction ek expert activity hai, data-extraction task nahi.

### contamination pass

set accept hote waqt pehle, tee check karo, ek-ek alag rasta pakadta hai:

| check | method |
|---|---|
| Corpus overlap | item text ko indexed corpus ke against compare karo; exact aur near-duplicate |
| Prompt overlap | usage mein har prompt template mein har example ke against compare karo |
| Historian leakage | confirm karo ki items system build hote waqt likhe gaye summary document se nahi lie gaye |

tisra subtle hai. agar items post-launch retrospective se likh gaye hain, to ye team ne failure se kya seekh tha encode karte hain, system exactly wahi cases pe achha score karega jisme woh pehle fail hua tha — kisi improvement nahi kyoki test hindsight ke saath likha tha.

### item ek record hai, sentence nahi

har item ek structured record hai, aur fields set maintain ho sakti hai ya rebuild karni pad sakti hain:

| Field | kyon |
|---|---|
| Input, user send karega waise | Verbatim traffic difficulty preserve karta hai; cleaned-up questions aasan hain |
| Expected output ya expected behaviour | "must refuse" ko first-class expectation ke roop mein include karo |
| Grounded fact aur uska source location | item re-verified ho sake jab corpus change ho |
| Stratum | per-stratum reporting aur coverage accounting possible banata hai |
| Author aur date | provenance turnover se survive karta hai |
| Difficulty ya confidence | set ko extend ke saath rebalance kiya ja sake |

tisra field, set ko survivable banata hai. documents change hote hain; jab source move ho, to uske saath rest wale har item ko re-verify ya retire karna padega. source anchors nahi wale questions ka set maintain nahi kiya ja sakta — sirf uske baare mein argument kiya ja sakta hai.

### failure se set badhana

sab se valuable items advance mein nahi likhe jaate. ye production mein paye gaye failures hain, jo definition se traffic distribution ke andar aur test set ki imagination se baahar hain.

discipline ek loop hai, aur owner ki zaroorat hai:

| step | artefact |
|---|---|
| A failure reported ya discover hua | Incident ya user report |
| Woh ek reproducible item mein reduce hua | New versioned item, stratum aur source anchor ke saath |
| item current system ke against fail karne ki confirm hui | ek red test, fix se pehle proven |
| fix kiya gaya | — |
| item pass karne ki confirm hui | regression permanent ban gayi |

ye F1 ka test-first discipline hai, code ke bajaye capability ke liye apply, aur uski wahi property hai: **ek bug jo ek baar mila, dubara sasti mein nahi mil sakta.** failures se nahi badhne wala evaluation set system ki original confidence ka monument ban jata hai.

### ek score kya nahi bata sakta

ek metric valid hai jab woh aisi construct measure karta hai jo aap claim karta ho. reference answer se similarity *resemblance* ka measure hai; ye claim ki woh *correctness* measure karta hai ek argument ki zaroorat hai, aur bank ke case mein argument false tha — fluent, well-sourced, stale answer correct answer se bahut resembling hai.

Messick ki framing yahan useful hai: validity inference ki property hai, instrument ki nahi. number valid ya invalid nahi; aapke liye jo sentence woh kahe uski property hai.

> **woh sentence likho jo score aapko kahne ke adhikaar deta hai. agar sentence measurement se zyada mazboot hai, to measurement over-read ho raha hai — aur defect metric nahi, over-reading hai.**

pratyaksh, isse report mein har metric apna entitlement leke aata hai: "200 document-sourced items pe reference answers se 0.91 similarity" honest hai. "0.91 accurate" nahi hai, aur difference tee words hai.

bai teams outcomes measure nahi kar sakti, isliye woh proxy measure karti hai. woh legitimate hai, itni der tak ki proxy evidence se outcome se joda hua hai aur connection re-checked kiya ja raha hai.

| Proxy | intended construct | capture nahi kar pata |
|---|---|---|
| reference se similarity | Correctness | well-paraphrasing confident wrongness |
| retrieved context se faithfulness | Grounding | context sufficient ya current tha |
| Citation presence | Attributability | citation claim ko support karta hai |
| User thumbs-up | Usefulness | user judge karne ki position mein tha |
| Latency percentiles | Experience | answer worth waiting tha |

ek aak number business ko business jo karna hai woh trade collapse kar deta hai. trade mein do levers hain, aur woh opposite directions mein move karte hain:

| Lever | ise badhane se | cost |
|---|---|---|
| **Coverage** — diye gaye answers | aur jawab dena, thin evidence ke saath bhi | aur galat jawabon ko act kiya ja sake |
| **Precision** — sahi answers | aur refusal karna, zyada mazboot evidence ki maang | humans ke liye aur sawaalon ka rukh |

"0.87" publish karna conceal karta hai ki system us curve pe kahan hai, aur curve ek business decision hai, engineering nahi. honest report uski ek point hai: *18% refusal rate mein, diye gaye answers mein 96% sahi the, aur 18% ne analyst time ka ek din 40 minutes cost kiya.*

woh sentence se argument kiya ja sakta hai, pricing kiya ja sakta hai, change kiya ja sakta hai. ek accuracy figure sirf trust kiya ja sakta hai ya doubt kiya ja sakta hai.

### evaluation ek permanent function hai, phase nahi

| activity | cadence | owner |
|---|---|---|
| har release pe set chalo | Continuous | Engineering |
| har failure se items add karo | per incident | Engineering, reviewed |
| changed sources ke against items re-verify karo | per corpus change | Content owner |
| traffic ke against strata re-audit karo | per quarter | Product |
| coverage/precision position re-decide karo | per quarter, business ke saath | Product aur commercial |

tisra row, jo quietly rot hoti hai. documents superseded ho jaate hain, aur superseded document ko anchor wale evaluation set ke liye kabhi bhi stale nahi hai — actively misleading hai, kyoki system abhi correctly ignoring ek obsolete source ko penalise kar sakta hai.

**Test set ek perishable asset hai.** iski maintenance cost hai, aur jo organisation first construction fund karti hai aur upkeep nahi, woh yaad rakha gaya number ke saath haath dhali jati hai, trusted measurement nahi.

### woh jo important hai

> **Evaluation woh discipline hai jo ye likhna hai ki aap kya evidence ko accept karoge — jab tak tumhein koi result pyara na ho.**

bank ka 0.94 lie nahi tha. woh ek set ke baare mein sach bolne wala tha jisme silently ye decide kiya gaya tha ki "good" kya hai — ek hi saaf document se answerable questions — aur baad ke har decision ne woh decision inherit kiya bina usko dekhe.

corrective ek behtar metric nahi hai. woh ordering hai: intended use, fir expected behaviour including refusal, fir strata, fir items, fir metric, fir gate. **har step ek aisi decision hai jise agle step depend karta hai, aur ek skip karna waqt bachata nahi hai — decision ko ek aise jagah par move kar deta hai jahan koi bhi usko review nahi kar sakta.**

### closing — F4.1.2 se pehle kya sochna hai

teen sawaal:

1. test set generate karne wale chaar intended-use fields kaunse hain, aur refusal stratum kaun ek generate karta hai?
2. ek score ko matlab ke liye teen references ki zaroorat hai. unhe naam do, aur ek-ek absent hone pe number kya ban jata hai.
3. validity inference ki property hai instrument ki nahi kis vajah se?

F4.1.2 — RAG and Agent Evaluation — se pehle: ye sets live measurement pipeline se milti hain. chaar dimensions, per-mode thresholds, ek judge jo khud ek model hai, aur ye bhi ki jab ek dimension gate ke niche hai aur baaki pass hain to kya karna hai.

---

## वैकल्पिक 1: analogy

> **trigger:** "evaluation यहाँ असली में क्या कर रहा है? हम model outputs测量 कर रहे हैं — यह केवल accuracy ही तो नहीं है?"
> **purpose:** driving-licence analogy se evaluation samjhana.
> **duration:** ~2 min

iska maan lo. accuracy ek car kitni tezi se chal sakti hai uski measure jaisa hai. lekin driving licence test "tum kitni tezi se drive kar sakte ho" nahi hai — "tum safely drive kar sakte ho, rules ke andar, tumhein jo actually conditions milenge unme" hai. examiner tumhari top speed se koi parwaah nahi karta. woh dekhta hai ki tum stop sign pe rukte ho, turn karne se pehle signal karte ho, aur weather bada hone par apni lane mein rahte ho.

evaluation wahi hai. ek set pe 0.94 score "candidate manoeuvres test mein 94% get kiya" ke jaisa hai — aur agar test ka har sawaal "wide, empty garage mein good lighting ke saath reverse karo" hai, to 94% ye tumhein rainy highway pe drive kar sakte ho ya nahi ke baare mein kuch nahi batati.

chaar fields test ki specification hain. **Actor** — test kis par kiya ja raha hai, aur kya standard ke against. learner driver professional racer se alag tarah judge hota hai. **Decision** — score kis kaam ke liye hai. main certification kar raha hoon, ya sirf curious hoon? **Consequence** — candidate stop sign pe na rukte to kya hota. parking lot mein near-miss intersection mein near-miss nahi hai. **Boundary** — candidate kya refuse karna chahiye, ya "main nahi jaanta" kehna chahiye.

aur boundary field woh hai jo har koi bhool jata hai. manoeuvre karna mumkin hai ye sirf puchta waala driving test, kabhi nahi puchta ki "manoeuvre nahi karna chahiye ye kabhi jaan lo". ek aisa system jo refuse kar sakta hai use refusal ke roop mein sahi output wale items ki stratum chahiye — aur agar woh stratum missing hai, to system first baar ek really unanswerable question se dur karega, woh test mein nahi, user ke saamne seekhega.

to sawaal "ye kitni accurate hai" nahi hai. sawaal hai "is number se main kaun sa statement banane ke adhikaar rakhta hoon, aur woh statement business actually kehna chahti hai woh hai?"

---

## वैकल्पिक 2: examples

> **trigger:** "refusal cases nahi dalne se fail hui evaluation set ka real example dikha sakte ho?"
> **purpose:** production mein evaluation-set failures ke concrete examples.
> **duration:** ~2 min

refusal cases nahi dalne se fail hui evaluation set ke tee examples hain, aur har ek kya sikhata hai.

**example 1: missing refusal stratum.** ek healthcare assistant hospital ke internal protocols ke sawaalon ka jawab dene ke liye banaya gaya tha. evaluation set mein 300 items the, protocols se liye gaye, har ek ke liye reference answer, similarity se score kiye gaye. assistant 0.92 score ki. ek mahine mein, ek patient ne specialist ki sign-off ki zaroorat padne wala treatment pucha — aur assistant ne superseded protocol se confidence ke saath jawab diya. set mein "specialist ki zaroorat hai; main iska jawab nahi de sakta" sahi jawab hone wala ek bhi item nahi tha. answerable questions se bana hua set system ka refusal behaviour evaluate nahi kar sakta, aur woh behaviour pehli baar user dwara test kiya jayega.

**example 2: contaminated set.** ek financial-reporting assistant quarterly-report sawaalon pe evaluate kiya gaya. eval items likhne waale same team ne prompt examples bhi likhe, aur kai items few-shot examples mein aa gaye. assistant 0.89 score kiya. ye number baari baat examples ki recall measured — system ne prompt construction ke dauran jawab dekha tha. jo sawaal examples mein nahi tha uske aate hi, performance gir gayi. lesson: agar evaluation items prompt examples mein ya corpus mein dikhte hain, to score capability ka nahi test ki recall measured karta hai.

**example 3: set with no source anchors.** ek internal policy assistant 200 items pe evaluate kiya gaya, har ek ke liye sawaal aur reference answer, lekin answer kaunse clause ya document par depend karta hai woh koi field nahi tha. policy revised hui to system woh items fail hone laga jo ab sahi the — kyoki eval ab bhi old wording expect kar rahi thi. system regressed hua ya set stale ho gayi kisi ko nahi pata chala, kyoki re-verify ke liye koi source anchor nahi tha. lesson: source anchors nahi wale questions ka set maintain nahi kiya ja sakta; sirf uske baare mein argument kiya ja sakta hai.

teenon mein pattern: failure missing metric ya bad model nahi tha. ek aisi set thi jo intended use ke against design nahi hui thi — woh aasaan measure kiya ja sakne waale cheez measured kar rahi thi, aur business ka risk tha waha gap paya gaya.

---

## branching points का सारांश

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "evaluation यहाँ असली में क्या कर रहा है? हम model outputs测量 कर रहे हैं — यह केवल accuracy ही तो नहीं है?" | Opening ke baad — "intended use test ki specification" se pehle | alt 1: analogy |
| 2 | "refusal cases nahi dalne se fail hui evaluation set ka real example dikha sakte ho?" | "failure se set badhana" ke baad — "ek score kya nahi bata sakta" se pehle | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
