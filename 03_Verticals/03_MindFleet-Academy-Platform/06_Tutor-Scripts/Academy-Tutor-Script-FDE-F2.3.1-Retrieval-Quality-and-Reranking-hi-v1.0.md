---
title: FDE-F2.3.1 — Retrieval Quality and Reranking — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F2.3.1
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 7
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 5, Lesson 1
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.3.1_Retrieval-Quality-and-Reranking.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F2.3.1: retrieval quality aur reranking

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F2, Unit 5, Lesson 1 — retrieval quality aur reranking ko padhati hai. Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्คริप्ट branching points पर चलायी जाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्क्रिप्ट

### शुरुवात — metric upar gaya

ek team ne apni retrieval improve kiya. unhonne ek reranker joda, use ek week tak tune kiya, aur context precision 0.66 se 0.79 aai — 0.80 gate ke paas. number asli hai, harness honest hai, aur improvement genuine hai.

phir unhonne use ship kiya. Aur product zyada galat ho gaya.

reranker precision optimize karne ke liye tune kiya gaya tha — retrieve kiye gaye chunks ka woh hissa jo relevant hai. Lekin precision fewer, zyada relevant chunks return karne par reward deta hai. reranker ne woh chunks return karne seekh liya jis par woh zyada confident tha, unsure wale chunks drop kar ke. recall 0.82 se 0.61 aa gayi. system chunks return karte samay zyada relevant chunks return kar rahi thi jab woh chunks return kar rahi thi — lekin woh overall fewer chunks return kar rahi thi, aur woh chunks miss kar rahi thi jo important the.

team ne ek metric optimize kiya jabki doosre ka naam report kiya. unhonne precision improve kiya aur use "retrieval quality" kaha. Lekin retrieval quality ek metric nahi hai. yeh do hain, aur yeh alag-alag sawal ka jawab dete hain.

[BRANCH: "precision aur recall mein kya farak hai? yeh alag-alag kyo important hain?"]
→ वैकल्पिक 1: analogy

### precision aur recall alag-alag sawal ka jawab dete hain

**precision** poochta hai: retrieve kiye gaye chunks mein, kon se relevant hain? yeh accuracy ki measure hai — main kam se kam irrelevant results return kar raha hoon?

**recall** poochta hai: exist karte wale relevant chunks mein, main ne kon se retrieve kiya? yeh completeness ki measure hai — main kon se relevant results miss kar raha hoon?

yeh ek hi chiz ke complementary views nahi hain. yeh alag-alag sawal hain alag-alag failure modes ke saath. ek system high precision aur low recall ho sakta hai — woh sirf woh chunks return karti hai jis par woh certain hai, jo relevant hain unme se bahut se miss karti hai. ek system low precision aur high recall ho sakta hai — woh sab relevant return karti hai, lekin bahut se irrelevant chunks bhi return karti hai.

upar wale reranker failure ek classic precision-recall tradeoff hai. reranker ne zyada selective banne se precision improve kiya, lekin woh chunks drop karne se recall reduce kiya jo relevant the lekin kam score kar rahe the.

### metric ka joda fault localise karta hai

yeh useful hissa hai. numbers ka ek pair, ek saath padha, aap ko batata hai ki problem kahan hai:

low precision, low recall: retrieval kaam hi nahi kar raha. embedding model, index, fusion check karo.

high precision, low recall: over-selection; reranker ya top_k zyada aggressive hai. reranking aur top_k check karo.

low precision, high recall: zyada kuch pull kiya ja raha hai; threshold zyada permissive hai. similarity floor aur top_k check karo.

high precision, high recall: retrieval theek hai. problem generation hai, retrieval nahi.

woh table metrics ko alag karne ka poora practical value hai. "retrieval bad hai" actionable nahi hai. "precision 0.79 hai aur recall 0.51 hai" directly over-selection aur ek top_k par point karta hai jo zyada chhota hai.

### recall ek floor hai jise aap tune nahi kar sakte

ek hard constraint worth bataana, kyoki yeh bahut se futile tuning ko khatam karta hai: agar relevant chunk exist nahi karta, toh koi bhi parameter setting use retrieve nahi karega.

agar chunking galat tha — agar jawab ek boundary par dislocate ho gaya tha — toh reranking, threshold tuning, ya hybrid search ki koi bhi amount use nahi dhund sakta. chunk exist nahi karta ek retrievable unit ke roop mein. jawab corpus mein hai lekin chunk mein nahi, aur retrieval system use dekh nahi sakti.

yeh hai kyo ingestion aur chunking foundation hain. koi bhi reranker corpus fix nahi kar sakta jo galat cut hua tha. floor tuning problem nahi hai — yeh ingestion problem hai.

### reranking: woh faisla jo justify kiya jaana chahiye

ek reranker initial search se retrieve kiye gaye chunks leta hai aur unhe reorder karta hai. yeh precision improve kar sakta hai un chunks ko promoting karke jo relevant hone ke zyada chance rakhte hain aur woh chunks demoting karke jo nahi hain.

lekin reranking ek faisla hai jo justify kiya jaana chahiye. reranker ki accuracy khud ek metric hai — woh kab correctly identify karta hai ki kon se chunks relevant hain? ek reranker jo relevant chunk ko irrelevant wale ke niche misrank karta hai woh sirf recall reduce nahi karta; woh precision ki ek false impression banata hai.

reranker evaluate karne ka sahi tarika hai uski khud ki accuracy measure karna — woh kab correctly relevant chunks identify karta hai — aur reranking ke baad system ki recall measure karna, sirf precision nahi.

[BRANCH: "kya aap ek asli example dikha sakte hain precision-recall tradeoff ka?"]
→ वैकल्पिक 2: examples

### woh ek jo important hai

> **precision aur recall alag-alag sawal ka jawab dete hain, aur ek team jo ek optimize karti hai jabki doosre ka naam report karti hai woh ek quarter spend kar degi ek number improve karne mein jo product ke zyada galat kiya.**

retrieval quality ek metric nahi hai. yeh do hain, aur inhe ek saath measure karna chahiye. ek system jo precision par achha dikhti hai lekin recall par bura hai woh ek achhi retrieval system nahi hai — woh ek system hai jo kam, accurate results return karti hai aur bahut se relevant miss karti hai. product galat hota hai kyoki users apne zaroorat ke jawab nahi dhund paate.

### closing — lesson 8 se pehle kya sochna hai

teeno sawal:

1. precision kya sawal ka jawab deta hai? recall kya sawal ka jawab deta hai? yeh alag kya hai?
2. jab aap recall measure kiye bina precision optimize karte hain toh kya hota hai? product kyo galat hota hai?
3. kyo recall ko ek certain floor se upar tune nahi kiya ja sakta? yeh chunking aur retrieval ke beech relationship batata hai kya?

lesson 8 se pehle — tools, loops aur control — yeh sochna hai: retrieval quality yeh decide karta hai ki system kya dhund sakti hai. lekin jab system ke paas sirf dhundne se zyada kaam karne ki capability hai toh kya hota hai? jab woh act kar sakti hai — tools call kar sakti hai, actions execute kar sakti hai, duniya badal sakti hai? yeh sawal hai jo agla lesson answer karta hai, aur yeh wahin hai jahan text action ban jata hai.

---

## वैकल्पिक 1: analogy

> **trigger:** विद्यार्थी poochta hai "precision aur recall mein kya farak hai? yeh alag-alag kyo important hain?"
> **purpose:** ek search party ki analogy se precision vs recall samjhao.
> **duration:** ~2 min

aise socho. imagine karo ki aap ek missing person ko forest mein dhund rahe hain. aap ke paas ek search team hai jo wahi log la sakti hai jo woh dhundti hai.

**precision** poochta hai: team jo log la rahi hai unmein se, kon sa missing person tha? agar team 10 log lati hai aur sirf 1 missing person hai, toh precision 10% hai. team bahut se irrelevant log la rahi hai.

**recall** poochta hai: missing person ke possible locations mein, team ne kon se search kiya? agar person 10 locations mein ho sakta hai aur team ne 8 mein search kiya, toh recall 80% hai. team ne 2 locations miss kiye.

ab yeh key insight hai. yeh alag-alag problems hain alag-alag fixes ke saath:

- agar precision low hai, toh team zyada irrelevant log la rahi hai. fix hai team ko zyada selective banana — sirf woh log lana jin par woh confident hai ki woh missing person hai. Lekin yeh recall reduce kar sakta hai, kyoki team woh locations skip kar sakti hai jis par woh unsure hai.

- agar recall low hai, toh team enough locations search nahi kar rahi hai. fix hai zyada locations search karna. Lekin yeh precision reduce kar sakta hai, kyoki team additional locations se zyada irrelevant log la sakti hai.

ek team jo sirf precision measure karti hai woh soch sakti hai ki woh achha kaam kar rahi hai — woh sirf woh log lati hai jin par woh sure hai. Lekin agar woh sirf 50% forest search kar rahi hai, toh woh half possible locations miss kar rahi hai. missing person woh 50% mein hai jise team ne search nahi kiya, aur searched areas mein precision ki koi bhi amount use nahi dhund sakti.

yeh bilkul wahi hai jo retrieval team ke saath hua. unhonne selective banne se precision improve kiya, lekin kam areas search karne se recall reduce kiya. product galat hua kyoki users system woh areas mein jawab nahi dhund sake jise woh ab search nahi kar rahi thi.

---

## वैकल्पिक 2: examples

> **trigger:** विद्यार्थी poochta hai "kya aap ek asli example dikha sakte hain precision-recall tradeoff ka?"
> **purpose:** production mein precision-recall tradeoffs ke concrete examples.
> **duration:** ~2 min

yeh hain teeno precision-recall tradeoff failures production systems se.

**example 1: aggressive reranker.** ek product support platform ne retrieval system reranker ke saath deploy kiya. reranker precision optimize karne ke liye tune kiya gaya — woh chunks promote karta tha jis par woh zyada confident tha aur baaki demot karta tha. ek week ke baad, precision 0.66 se 0.79 aai. Lekin recall 0.82 se 0.61 aa gayi. reranker correctly sabse relevant chunks identify kar raha tha — lekin woh chunks drop kar raha tha jo relevant the lekin kam score kar rahe the. niche features ke baare mein puchne wale users, jo lower-scoring chunks mein cover kiye gaye the, "no results" milne lage kyoki reranker ne woh chunks return threshold ke niche demot kiya tha. product zyada galat hua wahi users ke liye jinhe sabse zaroorat thi.

**example 2: permissive threshold.** ek regulatory compliance platform ne retrieval low similarity threshold ke saath deploy kiya — 0.30. team ko high recall chahiye tha, toh unhonne threshold low rakha taaki woh kabhi bhi relevant chunk miss nahi karein. Lekin low threshold ka matlab tha ki system bahut se irrelevant chunks return karti thi — unrelated regulations se compliance text, boilerplate legal language, general policy statements. precision 0.41 par aa gayi. users ko bahut se irrelevant results se ek relevant chunk dhundne ke liye sift karna padta tha. team ke paas high recall thi lekin low precision, aur user experience ekdam galat tha. fix arbitrarily threshold badhana nahi tha — yeh tha ek evaluation set banana, known-relevant chunks ke relevance scores ki distribution measure karna, aur dono metrics ko balance karne wali level par threshold set karna.

**example 3: small top_k.** ek knowledge management platform ne retrieval top_k set karke deploy kiya 3 — system sirf top 3 chunks return karti thi. team ne socha ki 3 enough hai kyoki sabse relevant chunk usually top 3 mein hota tha. Lekin complex questions ke liye jinhe multiple chunks se information ki zaroorat padti thi, top 3 enough nahi the — system relevant chunks miss kar rahi thi jo 4, 5, aur 6 rank par the. recall 0.58 aa gayi. complex questions puchne wale users ko incomplete jawab milte the. fix top_k 100 tak badhana nahi tha — yeh tha use 8 tak badhana, jo additional relevant chunks capture karta hai bina context window ko overwhelm karne.

har teeno mein pattern hai: **ek metric optimize kiye bina doosre ka measure kiye product galat kiya.** fix hamesha wahi hai — dono precision aur recall measure karo, samajho ki har ek metric aap ko kya batati hai, aur system ko us combination ke against tune karo, ek single number ke against nahi.

---

## branching points summary

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "precision aur recall mein kya farak hai? yeh alag-alag kyo important hain?" | शुरुवात ke baad — "precision aur recall alag-alag sawal ka jawab dete hain" se pehle | alt 1: analogy |
| 2 | "kya aap ek asli example dikha sakte hain precision-recall tradeoff ka?" | "reranking: woh faisla jo justify kiya jaana chahiye" ke baad — "woh ek jo important hai" se pehle | alt 2: examples |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | initial draft — adapted format: MAIN + analogy + examples | Arena Agent |
