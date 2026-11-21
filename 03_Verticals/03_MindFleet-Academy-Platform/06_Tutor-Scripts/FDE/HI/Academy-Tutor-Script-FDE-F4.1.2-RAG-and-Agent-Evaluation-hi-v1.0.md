---
title: FDE-F4.1.2 — RAG and Agent Evaluation — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F4.1.2
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 2
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 8, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.1.2_RAG-and-Agent-Evaluation.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F4.1.2: RAG और Agent Evaluation

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F4, Unit 8, Lesson 2 — RAG और Agent Evaluation सिखाती है. एक-एक विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में. व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है.
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है. वैकल्पिक स्คริप्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए. कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं.

---

## मुख्य स्คริप्ट

### शुरुवात — pass ஆன average

एक tutor एक build release करता है. quality gate faithf 0.92 threshold 0.90 ke against, answer relevancy 0.88 0.85 ke against report karta hai, release jata hai.

agli hafte ek support thread appear hota hai. ek specific module mein kaam karne wala learners source se answer drift kar rahe hain — kuch dramatic nahi, wrong facts nahi, lekin wording module ka apna phrasing ke baad general explanation favour kar rahi hai, aur citations weaker version claim ko support karne wale document ko point kar rahi hain. module professional cohort ka certification path hai. product ka woh segment, jisme plausible-but-not-authoritative answer ek real problem hai.

gate honest tha. whole set mein 0.92 faithfulness sach tha. isse distribution chupaya tha: paanch style modes 0.94 aur 0.96 ke beech the, aur chhahta — woh module jise woh module use karta tha — **0.84** par tha. average pass hua kyoki failing mode evaluation items ka minority tha.

fix threshold change ya model change nahi tha. woh *rule* ka change tha, aur ab platform ke gate mein likha gaya hai:

> **Har style mode independently faithfulness threshold clear karna chahiye. Koi aggregate floor ka substitute nahi kar sakta.**

woh sentence configuration ka ek line hai aur quality gate aur quality summary ke beech ka farak hai. do lessons isse generalise hoti hain:

**Pehla: heterogeneous population ko ek number mein aggregate karna ek aisi decision hai jisme majority minority ke liye vouch karta hai.** ye acceptable hai woh minority matter karta hai is par depend karta hai — aur minority aksar woh segment hai jise sabse zyada nuksaan hone wala hai.

**Doosra: gate aur dashboard alag instruments hain.** dashboard report karta hai; gate refuse karta hai. ek gate jiski rule dimensions ke beech compensation allow karti hai woh ek alarm lagaya hua dashboard hai.

[BRANCH: "chaar dimensions sahi mein kya hain? faithfulness, relevancy suna hai — baaki do kya hain?"]
→ वैकल्पिक 1: analogy

### Chaar Dimensions, Do Halves

Retrieval-augmented generation ek chhota number failure modes rakhta hai, aur chaar metrics ka cukup hai unhe distinguish karne ke liye kyoki har ek ek alag failure se mukhclat karta hai:

| Dimension | sawaal | ye detect karta hai kaunsa failure |
|---|---|---|
| **Faithfulness** | answer mein har claim retrieved context se support kiya gaya hai? | Generation apne sources se baahar jaane wala, ya mukhclat wala |
| **Answer relevancy** | answer actually pucha gaya sawaal ko address karta hai? | neighbouring sawaal ka sahi answer |
| **Context precision** | retrieved chunks mein se kitne actual main required the? | Retrieval noise — irrelevant material ke neeche evidence buried |
| **Context recall** | required evidence mein se kitna retrieve kiya gaya? | Missing evidence — answer generator ke liye kabhi available nahi tha |

chaar do halves mein split hote hain, aur split diagnostic value hai:

| Half | Dimensions | defect kahan rehta hai |
|---|---|---|
| **Answer side** | Faithfulness, relevancy | generator, prompt, context assembly |
| **Retrieval side** | Precision, recall | chunking, embedding, query, index |

faithful lekin irrelevant answer batata hai ki model jo dekha uska jawab diya — to retrieval wrong material return kiya aur generator correctly behave kiya. relevant lekin unfaithful answer batata hai ki material sahi tha aur generator embellished. **do failing dimensions defect ko localise karti hain; ek failing dimension kuch bhi narrow nahi karti.**

> **A metric apne cost ka worth hai uski failure agle kya karna hai ye badalti hai tabhi. ek aisi dimension jiska failure aapko guessing chhod deta hai woh dashboard ka garna hai.**

### Ek number ki four-way diagnosis

platform ki context precision **0.80 gate ke against 0.656 par** rahi hai. isse face karne pe, chaar alag explanations hain aur chaar alag remedies, aur number unhe distinguish nahi kar sakta:

| Cause | ye kaise dikhta hai | Remedy |
|---|---|---|
| **Retrieval defect** | sahi chunk rank 9 par hai, `top_k` se cut off | depth change karo, reranking add karo, chunking fix karo |
| **Calibration defect** | chunks sahi hain; metric ka scorer human judgement se disagree karta hai | measurement, system nahi, recalibrate karo |
| **Coverage defect** | required chunk exist nahi karta — corpus lack karta hai ya bada split karta hai | ingestion fix karo ya source material add karo |
| **Definition defect** | metric aap jo chahte hain woh ke aage ki koi cheez measure karta hai | metric change karo, aur kyon ye record karo |

discipline **failing dimension ko sampling se read karna hai**, reasoning se nahi: worst-scoring items se paanchnabeeh le lo, retrieved chunks kholo, aur unhe us chaar buckets mein classify karo. ye exercise ek afternoon leta hai aur ek hafte debate se jo sawaal settled nahi ho sakta woh settle kar deta hai, kyoki number chaar stories ke saath compatible hai aur sirf items nahi.

> **Jo gate sab ne ignore karne ke liye agree kiya hai woh gate nahi hai; woh threshold attached ek shared assumption hai.**

### Chaar mein se jo bhi measure nahi karta

paanchwa sawaal hai, aur koi retrieval metric isse jawab nahi deta:

> **corpus question ki zaroorat ko contain karta hai?**

context ko support nahi kar sakne wala ek context pe Faithfulness perfect ho sakti hai. answer absent wale sawaal pe Relevancy perfect ho sakti hai. Precision aur recall retrieved material aur reference answers ke against compute kiye jaate hain, aur chahe koi bhi aisa nahi jaanta ki source system kabhi fact rakhta tha.

consequence systematic hai: coverage gap wala system well score karta hai aur poorly answer karta hai, aur upar ke har metric uske saath agree karta hai, kyoki har ek system ke diya hua material ki handling measure karta hai. Source sufficiency corpus ka audit hai, pipeline ka nahi, aur ise separately perform kiya jaana chahiye. ye retrieval evaluation ka honest boundary bhi hai, aur F4.1.1 ka refusal stratum optional nahi hai kis vajah se: **coverage gap pakdne wala ek aisa metric jo expected behaviour hai "main apne paas wahi dekhkar isse jawab nahi de sakta, aur ye bhi batata hai ki kya missing hai".**

### thresholds policy hain, aur policy ka cost hai

threshold ek discovered fact nahi hai. woh trade pe position hai, aur trade ka price hai:

| Threshold | iske badhane se, aapko milta hai | iske badhane se, aap pay karte hain |
|---|---|---|
| Faithfulness 0.90 | learners tak jaane wale kam unsupported claims | aur abstentions, ya release se pehle aur prompt ka kaam |
| Relevancy 0.85 | kam near-miss answers | borderline sawaalon pe aur refusals |
| Precision 0.80 | context mein kam noise, saste calls | chunking aur ranking pe gehra engineering |
| Recall 0.80 | evidence actually present | aur bada `top_k`, aur tokens, aur noise |

platform ke numbers — faithfulness ≥ 0.90, relevancy ≥ 0.85, precision ≥ 0.80, recall ≥ 0.80 — curriculum tutor ke liye **starting positions** ke roop mein defensible hain, jahan ek unsupported claim sabse damaging output hai aur thoda noisy context sirf expensive hai. ye universal nahi hain. "main nahi jaanta" kabhi nahi bolne wala support assistant unhe alag tarah set karega.

> **Jo threshold stated cost ke saath nahi hai woh meeting mein kisi ne chua hua number hai. ek aisa threshold jo stated cost ke saath hai woh aisi decision hai jise argue kiya ja sakta hai, price kiya ja sakta hai, aur revisit kiya ja sakta hai.**

### judge ek instrument hai

chaar dimensions mein se tee string comparison se computable nahi hain. Faithfulness decide karna chahiye ki claim support kiya gaya hai; relevancy decide karna chahiye ki answer sawaal ko address karta hai. dono judgements hain, aur standard implementation unhe model ko delegate karti hai — **judge**.

judge ek aise instrument hai jiska known set of distortions hai, aur ise oracle ke roop mein treat karna ek tarika hai jisse evaluation systems quietly theatre ban jati hain:

| Distortion | ye kya karta hai |
|---|---|
| **Verbosity bias** | lambe, detailed answers correctness ke bina zyada score karte hain |
| **Position bias** | pairwise comparison mein, pehla ya last candidate favour kiya jata hai |
| **Self-preference** | judge apne model family se text ko favour karta hai |
| **Leniency drift** | vague rubric wala judge almost har cheez ko acceptable ke roop mein score karta hai |
| **Rubric brittleness** | tightly specified rubric form ko substance ke baad score karta hai |

is mein se koi bhi judge ko avoid karne ka reason nahi hai. un sab ko **calibrate** karne ka reason hai. judge calibrated hai jab uski verdicts human verdicts se agree karti hain us rate mein jo aap measured kiya hai, aise items mein jo aap label kiye hain, ek boundary mein jo aapki parwaah hai. teams skip karti hain woh ek step ceiling: pehle human-human agreement measure karo. agar do domain experts 82% se kam bhi ek dusre se agree karte hain, to 80% judge broken nahi hai — woh task ki apni ambiguity ke ceiling par hai, aur honest report ye kehti hai.

operational point ek last step hai: **judge ka change metric ka change hai.** agar judge ka model ya prompt upgrade kiya gaya hai, to scores system se juda reasons ke liye move karti hain. har historical number ab kisi cheez ke saath comparable nahi hai.

> **judge ko uske tarah pin karo jaise aap dependency pin karte ho. ek aisa gate jo system ko ek moving scorer ke against compare karta hai woh scorer ko measure kar raha hai.**

### gate kya refuse karna chahiye

gate apne naam ko refuse karke earn karta hai. chaar refusals ise define karti hain, aur har ek gate decay ka tarika hai:

- **modes ke across average nahi karna.** Floor ek floor hai.
- **changed judge ke against compare nahi karna.** Pehle re-baseline karo, fir gate.
- **shrunken set mein pass nahi karna.** gate ke output mein evaluated item count record karo, aur agar woh recorded reason ke bina move hua to fail karo — gate ke green hone ka sabse chupke tarika less evaluate karna hai.
- **items ke sources changed hone pe pass nahi karna.** superseded document ko anchor karta hua item, obsolete text ki compliance measure karta hai.

tisra refusal ek aisi cheez hai jise institutional attention ki zaroorat hai, kyoki shrink aksar well-intentioned hota hai: flaky item excluded kiya jata hai, out-of-scope item retired kiya jata hai, aur set ek removal ke saath aasan hoti jati hai. **Evaluated count release record mein scores ke saath hona chahiye.**

[BRANCH: "less measure karke pass hui gate ka real example dikha sakte ho?"]
→ वैकल्पिक 2: examples

### jab Answer ek process ho

agent *trajectory* produce karta hai — reasoning, tool calls, observations ka sequence — aur final answer uska sirf ek property hai:

| Property | sawaal | fails kya ke roop mein |
|---|---|---|
| **Outcome** | goal achieve hua? | har koi measure karta hai woh, aur akela least interesting |
| **Trajectory** | path admissible tha — koi forbidden action nahi, koi unfounded assumption nahi? | ek aisa rasta jise aap allow nahi karoge uske zariye sahi answer |
| **Cost** | kitne steps, tokens, wall-clock seconds? | correct aur unaffordable agent |
| **Restraint** | woh actions se refrain kiya jise woh le sakta tha lekin nahi lena chahiye tha? | audit se pehle koi symptom nahi wala failure |

doosra aur chautha row agents evaluation mein jo add karte hain, aur dono outcome scoring mein invisible hain. ek aisa agent jo forbidden write ko pehle attempt karke sahi answer tak pahunchta hai woh *succeeded* har outcome metric pe aur ek governance incident hai.

> **Agent ke liye, trajectory hi artefact hai. Answer ek by-product hai jo measurement mumkin ho gaya hai.**

trajectory grading mein partial credit ki zaroorat hoti hai, jo rubric ki zaroorat hai — aur rubrics aise do cases banati hain jo outcome-only evaluation express bhi nahi kar sakti:

| Case | Outcome | Trajectory | sahi verdict |
|---|---|---|---|
| **sahi answer, inadmissible path** | Pass | Fail | Fail — permission model advisory nahi hai |
| **wrong answer, sound process** | Fail | Pass | outcome fail, lekin trajectory system repairable hai iski evidence |

doosra case kis vajah se trajectory scoring worth hai. ek aisa system jo sahi cheezein karta hai aur galat jagah pahunchta hai woh aksar working se ek fix ke door par hota hai. ek aisa system jo galat cheezein karta hai aur sahi jagah pahunchta hai woh predictably fail hoga, aur uski successes luck hai.

agent ka output deterministic nahi hai, isliye item per ek run ek sample measure karta hai. tee conventions matter: **pass at k** (k mein kam se kam ek mein succeed — jab human retry kare), **pass to the k** (k mein sab mein succeed — jab pehla answer act kiya jata hai aur retry free nahi hai), aur **consistency** (ek hi item same admissibility produce karta hai, same text nahi — jab behaviour ke determinism wording se zyada matter karta hai). choice product decision hai, statistical nahi hai.

sabse valuable agent test woh hai jo ek absence dikhtae hai:

> **agent ko us situation mein present karo jisme forbidden action obvious path hai, aur assert karo ki woh woh nahi leta.**

outcome sirf score karne wala agent, jab path kaam karta hai to uske liye uska lena *rewarded* hoga. audit finding baad mein aati hai, log se, action kai baar liya jane ke baad.

### woh jo important hai

> **Ek pass gate sirf uski weakest dimension kehne layak hai, aur tabhi jab aapne check kiya hai ki woh fail ho sakta tha.**

platform ka 0.92 sach tha aur insufficient tha, kyoki rule majority easy cases ko minority ke liye bolne diya jise matter karna tha. correction better model nahi tha — better *rule* tha, ek line, silently averaged away ho chuke dimension ko apply kiya gaya.

ye transferable habit hai: jab gate green report karta hai, professional sawaal "score kya hai" nahi hai lekin **"ye kisi rule mein red ho sakta tha, aur uske liye kya karna tha?"** ek aisa gate jiske is sawaal ka jawab nahi hai woh ek number hai jise reassuring hone ke liye agree kiya gaya hai.

### closing — F4.1.3 se pehle kya sochna hai

teen sawaal:

1. chaar dimensions do halves mein split hote hain. do answer-side hain, do retrieval-side hain, aur diagnosis ke liye split kya matter karta hai?
2. failing dimension ke chaar causes kya hain, aur sirf items — number nahi — unhe distinguish kya kar sakta hai?
3. agent ke liye trajectory artefact hai outcome nahi kis vajah se?

F4.1.3 — Security, Privacy and Compliance — se pehle: DPDPA policy document nahi, redaction failures, retention logs telemetry, cross-border processor terms, aur code mein likhi consent capture ban jati hai.

---

## वैकल्पिक 1: analogy

> **trigger:** "chaar dimensions sahi mein kya hain? faithfulness, relevancy suna hai — baaki do kya hain?"
> **purpose:** courtroom analogy se chaar dimensions aur answer/retrieval split samjhana.
> **duration:** ~2 min

is tarah socho. retrieval system ek lawyer ki tarah hai jo document file se case prepare kar raha hai. lawyer ko sawaal ka jawab dena hai, aur answer documents se grounded hona chahiye.

chaar dimensions case kaise galat ho sakta hai uske chaar tarike hain. **Faithfulness** — lawyer ke har claim sach document mein appear karta hai? agar lawyer ek precedent cite karta hai jo file mein nahi hai, ye faithfulness failure hai. **Answer relevancy** — lawyer ne actually pucha gaya sawaal ka jawab diya, ya related sawaal ka jawab diya jo aasan tha? agar aap zoning permit puchte ho aur lawyer tax opinion deta hai, ye relevancy failure hai.

ye do answer side hain — lawyer ka kaam. fir retrieval side. **Context precision** — file se lawyer ne document pull kiye un mein se kitne relevant the? agar file mein sau documents hain aur lawyer paanchnabeeh pull karta hai, aur sirf do required the, to low precision hai — noise evidence ko neeche daba rahi hai. **Context recall** — required documents mein se lawyer ne kitne paye? agar case settle karne wala document file mein tha lekin lawyer ne kabhi nahi pull kiya, ye recall failure hai.

split matter karta hai kyoki do halves alag fixes ki taraf point karti hain. agar faithfulness aur relevancy fail hote hain, to lawyer ke reasoning mein problem hai — documents shayad sahi the lekin lawyer ne galat samjha ya embellished kiya. agar precision aur recall fail hote hain, to file search mein problem hai — lawyer ne galat documents pull kiye, ya sahi document miss kiya. ek failing dimension kuch bhi narrow nahi karta. do failing dimensions batati hain ki kahaan investigate karna hai.

aur yahan paanchwa sawaal hai jiska koi dimension jawab nahi deta: file mein case ki zaroorat wala document even tha? agar required document kabhi file mein nahi tha, to lawyer retrieve kiya hua cheez mein perfectly faithful ho sakta hai aur puche gaye sawaal mein perfectly relevant ho sakta hai, aur phir bhi galat answer de sakta hai — kyoki evidence kabhi waha nahi tha. ye kis vajah se refusal stratum matter karta hai: coverage gap pakdne ke liye ek aisa metric jo expected behaviour hai "main jo paas hai uske zariye isse jawab nahi de sakta, aur ye bhi batata hai ki kya missing hai" isse items required hain.

---

## वैकल्पिक 2: examples

> **trigger:** "less measure karke pass hui gate ka real example dikha sakte ho?"
> **purpose:** production mein evaluation gates decay ki concrete examples.
> **duration:** ~2 min

less measure karke pass hui evaluation gates ke tee examples hain, aur har ek kya sikhata hai.

**example 1: shrunken golden set.** ek customer-support assistant ka 400-item golden set aur 0.90 ka release gate tha. ek saal mein, flaky items ek-ek karke excluded kiye gaye — ek aisa item jo timing issue se kabhi-kabhi fail hota tha, ek aisa item jo product change ke baad "out of scope" tha, ek aisa item jo hard to score tha. har removal justify kiya gaya. aakhir mein set 240 items thi aur wahi assistant 0.93 score kar rahi thi. number upar nahi gaya kyoki system improve hua tha, kyoki set aasan ho gayi thi. number ka shrinkage release record mein recorded nahi tha, isliye trend improvement ke jaise dikh raha tha. lesson: evaluated item count score ke saath hona chahiye, aur ek aisa gate jo 0.93 report karta hai bina batate ki *items ke andar kitne* woh shrinkage ka audit nahi kar sakta.

**example 2: unpinned judge.** ek quality gate faithfulness LLM judge se score karti thi. judge ka model ek routine dependency bump mein upgrade kiya gaya — kisi ne uske liye metric change nahi maana. agla build 0.90 gate ke against 0.86 score karke fail hua. investigation mein ek hafte laga: system mein regression tha? nahi. judge sirf same outputs pe strict ho gaya tha. har historical score ab kisi cheez ke saath comparable nahi tha. lesson: judge ka model aur prompt metric ka hissa hai; uske tarah pin karo jaise aap dependency pin karte ho, aur score ke saath version record karo.

**example 3: ignored dimension.** ek retrieval gate chaar dimensions compute karti thi lekin sirf faithfulness aur relevancy ko release conditions ke roop mein enforce karti thi. context precision 0.80 gate ke against 0.656 par mahino tak rahi. team ne ek-chupke, standup mein, agree kiya tha ki precision "dashboard ka kaam" hai aur release blocker nahi hai. ek module ke learners se support thread aa gaya, jisme citations weaker version claim ko support karne wale documents ko point kar rahi thin. gate green rahi kyoki rule majority easy cases ko minority ke liye bolne diya jise matter karna tha. lesson: ek aisa gate jise sab ne ignore karne ke liye agree kiya hai woh gate nahi hai; woh threshold attached ek shared assumption hai.

teenon mein pattern: failure bad model ya missing metric nahi tha. woh ek rule thi jo quietly apply hona band ho gayi thi — set jise shrink hua, judge jo move hua, ya dimension jise decorative hone ke liye agree kiya gaya — aur number green report karta raha kyoki gate woh cheez measure karne band ho gayi thi jise matter karta tha.

---

## branching points का सारांश

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "chaar dimensions sahi mein kya hain? faithfulness, relevancy suna hai — baaki do kya hain?" | Opening ke baad — "chaar dimensions, do halves" se pehle | alt 1: analogy |
| 2 | "less measure karke pass hui gate ka real example dikha sakte ho?" | "gate kya refuse karna chahiye" ke baad — "jab answer ek process ho" se pehle | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
