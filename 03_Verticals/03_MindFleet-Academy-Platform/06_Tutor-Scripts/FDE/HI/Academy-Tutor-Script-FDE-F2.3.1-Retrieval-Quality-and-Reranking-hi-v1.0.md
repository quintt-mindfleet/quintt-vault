---
title: FDE-F2.3.1 — Retrieval Quality and Reranking — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F2.3.1
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 7
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 5, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.3.1_Retrieval-Quality-and-Reranking.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F2.3.1: retrieval quality aur reranking

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F2, Unit 5, Lesson 1 — retrieval quality और reranking को padhati है। Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points पर चलायी जाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्क्रिप्ट

### शुरुवात — metric upar gaya

एक team ne अपनी retrieval improve किया। unhonne एक reranker joda, use एक week तक tune किया, और context precision 0.66 से 0.79 aai — 0.80 gate के पास। number असली है, harness honest है, और improvement genuine है।

phir unhonne use ship किया। और product ज़्यादा गलत ho गया।

reranker precision optimize करने के लिए tune किया गया था — retrieve किए गए chunks का वह hissa jo relevant है। लेकिन precision fewer, ज़्यादा relevant chunks return करने पर reward देता है। reranker ne वह chunks return करने seekh लिया jis पर वह ज़्यादा confident था, unsure वाले chunks drop कर के। recall 0.82 से 0.61 aa गई। system chunks return करते samay ज़्यादा relevant chunks return कर रही थी jab वह chunks return कर रही थी — लेकिन वह overall fewer chunks return कर रही थी, और वह chunks miss कर रही थी jo important the.

team ne एक metric optimize किया jabki doosre का naam report किया। unhonne precision improve किया और use "retrieval quality" kaha. लेकिन retrieval quality एक metric नहीं है। यह do हैं, और यह alag-alag सवाल का jawab देते हैं।

[BRANCH: "precision aur recall mein kya farak hai? yeh alag-alag kyo important hain?"]
→ वैकल्पिक 1: analogy

### precision aur recall alag-alag sawal ka jawab dete hain

**precision** poochta है: retrieve किए गए chunks में, kon से relevant हैं? यह accuracy की measure है — main कम से कम irrelevant results return कर रहा hoon?

**recall** poochta है: exist करते वाले relevant chunks में, main ne kon से retrieve किया? यह completeness की measure है — main kon से relevant results miss कर रहा hoon?

यह एक ही chiz के complementary views नहीं हैं। यह alag-alag सवाल हैं alag-alag failure modes के साथ। एक system high precision और low recall ho सकता है — वह सिर्फ़ वह chunks return करती है jis पर वह certain है, jo relevant हैं unme से बहुत से miss करती है। एक system low precision और high recall ho सकता है — वह sab relevant return करती है, लेकिन बहुत से irrelevant chunks भी return करती है।

ऊपर वाले reranker failure एक classic precision-recall tradeoff है। reranker ne ज़्यादा selective banne से precision improve किया, लेकिन वह chunks drop करने से recall reduce किया jo relevant the लेकिन कम score कर रहे the.

### metric ka joda fault localise karta hai

यह useful hissa है। numbers का एक pair, एक साथ padha, aap को बताता है की problem कहाँ है:

low precision, low recall: retrieval kaam ही नहीं कर रहा। embedding model, index, fusion check करें।

high precision, low recall: over-selection; reranker ya top_k ज़्यादा aggressive है। reranking और top_k check करें।

low precision, high recall: ज़्यादा कुछ pull किया जा रहा है; threshold ज़्यादा permissive है। similarity floor और top_k check करें।

high precision, high recall: retrieval theek है। problem generation है, retrieval नहीं।

वह table metrics को alag करने का पूरा practical value है। "retrieval bad है" actionable नहीं है। "precision 0.79 है और recall 0.51 है" directly over-selection और एक top_k पर point करता है jo ज़्यादा छोटा है।

### recall ek floor hai jise aap tune nahi kar sakte

एक hard constraint worth bataana, kyoki यह बहुत से futile tuning को खत्म करता है: अगर relevant chunk exist नहीं करता, तो कोई भी parameter setting use retrieve नहीं karega.

अगर chunking गलत था — अगर jawab एक boundary पर dislocate ho गया था — तो reranking, threshold tuning, ya hybrid search की कोई भी amount use नहीं dhund सकता। chunk exist नहीं करता एक retrievable unit के roop में। jawab corpus में है लेकिन chunk में नहीं, और retrieval system use dekh नहीं सकती।

यह है kyo ingestion और chunking foundation हैं। कोई भी reranker corpus fix नहीं कर सकता jo गलत cut हुआ था। floor tuning problem नहीं है — यह ingestion problem है।

### reranking: woh faisla jo justify kiya jaana chahiye

एक reranker initial search से retrieve किए गए chunks लेता है और उन्हें reorder करता है। यह precision improve कर सकता है un chunks को promoting karke jo relevant होने के ज़्यादा chance रखते हैं और वह chunks demoting karke jo नहीं हैं।

लेकिन reranking एक फ़ैसला है jo justify किया जाना चाहिए। reranker की accuracy खुद एक metric है — वह कब correctly identify करता है की kon से chunks relevant हैं? एक reranker jo relevant chunk को irrelevant वाले के niche misrank करता है वह सिर्फ़ recall reduce नहीं करता; वह precision की एक false impression banata है।

reranker evaluate करने का सही tarika है उसकी खुद की accuracy measure करना — वह कब correctly relevant chunks identify करता है — और reranking के बाद system की recall measure करना, सिर्फ़ precision नहीं।

[BRANCH: "kya aap ek asli example dikha sakte hain precision-recall tradeoff ka?"]
→ वैकल्पिक 2: examples

### woh ek jo important hai

> **precision और recall alag-alag सवाल का jawab देते हैं, और एक team jo एक optimize करती है jabki doosre का naam report करती है वह एक quarter spend कर देगी एक number improve करने में jo product के ज़्यादा गलत किया.**

retrieval quality एक metric नहीं है। यह do हैं, और inhe एक साथ measure करना चाहिए। एक system jo precision पर achha dikhti है लेकिन recall पर bura है वह एक achhi retrieval system नहीं है — वह एक system है jo कम, accurate results return करती है और बहुत से relevant miss करती है। product गलत होता है kyoki users अपने ज़रूरत के jawab नहीं dhund paate.

### closing — lesson 8 se pehle kya sochna hai

तीनों सवाल:

1. precision क्या सवाल का jawab देता है? recall क्या सवाल का jawab देता है? यह alag क्या है?
2. jab aap recall measure किए बिना precision optimize करते हैं तो क्या होता है? product kyo गलत होता है?
3. kyo recall को एक certain floor से ऊपर tune नहीं किया जा सकता? यह chunking और retrieval के बीच relationship बताता है क्या?

lesson 8 से पहले — tools, loops और control — यह सोचना है: retrieval quality यह decide करता है की system क्या dhund सकती है। लेकिन jab system के पास सिर्फ़ dhundne से ज़्यादा kaam करने की capability है तो क्या होता है? jab वह act कर सकती है — tools call कर सकती है, actions execute कर सकती है, duniya badal सकती है? यह सवाल है jo agla lesson answer करता है, और यह wahin है जहाँ text action ban jata है।

---

## वैकल्पिक 1: analogy

> **trigger:** विद्यार्थी poochta है "precision और recall में क्या farak है? यह alag-alag kyo important हैं?"
> **purpose:** एक search party की analogy से precision vs recall samjhao.
> **duration:** ~2 min

aise socho. imagine करें की aap एक missing person को forest में dhund रहे हैं। aap के पास एक search team है jo wahi log la सकती है jo वह dhundti है।

**precision** poochta है: team jo log la रही है उनमें से, kon sa missing person था? अगर team 10 log lati है और सिर्फ़ 1 missing person है, तो precision 10% है। team बहुत से irrelevant log la रही है।

**recall** poochta है: missing person के possible locations में, team ne kon से search किया? अगर person 10 locations में ho सकता है और team ne 8 में search किया, तो recall 80% है। team ne 2 locations miss किए।

अब यह key insight है। यह alag-alag problems हैं alag-alag fixes के साथ:

- अगर precision low है, तो team ज़्यादा irrelevant log la रही है। fix है team को ज़्यादा selective banana — सिर्फ़ वह log lana jin पर वह confident है की वह missing person है। लेकिन यह recall reduce कर सकता है, kyoki team वह locations skip कर सकती है jis पर वह unsure है।

- अगर recall low है, तो team enough locations search नहीं कर रही है। fix है ज़्यादा locations search करना। लेकिन यह precision reduce कर सकता है, kyoki team additional locations से ज़्यादा irrelevant log la सकती है।

एक team jo सिर्फ़ precision measure करती है वह soch सकती है की वह achha kaam कर रही है — वह सिर्फ़ वह log lati है jin पर वह sure है। लेकिन अगर वह सिर्फ़ 50% forest search कर रही है, तो वह half possible locations miss कर रही है। missing person वह 50% में है jise team ne search नहीं किया, और searched areas में precision की कोई भी amount use नहीं dhund सकती।

यह bilkul wahi है jo retrieval team के साथ हुआ। unhonne selective banne से precision improve किया, लेकिन कम areas search करने से recall reduce किया। product गलत हुआ kyoki users system वह areas में jawab नहीं dhund sake jise वह अब search नहीं कर रही थी।

---

## वैकल्पिक 2: examples

> **trigger:** विद्यार्थी poochta है "क्या aap एक असली example dikha सकते हैं precision-recall tradeoff का?"
> **purpose:** production में precision-recall tradeoffs के concrete examples.
> **duration:** ~2 min

यह हैं तीनों precision-recall tradeoff failures production systems से।

**example 1: aggressive reranker.** एक product support platform ne retrieval system reranker के साथ deploy किया। reranker precision optimize करने के लिए tune किया गया — वह chunks promote करता था jis पर वह ज़्यादा confident था और baaki demot करता था। एक week के बाद, precision 0.66 से 0.79 aai. लेकिन recall 0.82 से 0.61 aa गई। reranker correctly सबसे relevant chunks identify कर रहा था — लेकिन वह chunks drop कर रहा था jo relevant the लेकिन कम score कर रहे the. niche features के baare में पूछने वाले users, jo lower-scoring chunks में cover किए गए the, "no results" milne lage kyoki reranker ne वह chunks return threshold के niche demot किया था। product ज़्यादा गलत हुआ wahi users के लिए जिन्हें सबसे ज़रूरत थी।

**example 2: permissive threshold.** एक regulatory compliance platform ne retrieval low similarity threshold के साथ deploy किया — 0.30. team को high recall चाहिए था, तो unhonne threshold low रखा taaki वह kabhi भी relevant chunk miss नहीं करें। लेकिन low threshold का मतलब था की system बहुत से irrelevant chunks return करती थी — unrelated regulations से compliance text, boilerplate legal language, general policy statements. precision 0.41 पर aa गई। users को बहुत से irrelevant results से एक relevant chunk dhundne के लिए sift करना padta था। team के पास high recall थी लेकिन low precision, और user experience ekdam गलत था। fix arbitrarily threshold badhana नहीं था — यह था एक evaluation set banana, known-relevant chunks के relevance scores की distribution measure करना, और दोनों metrics को balance करने वाली level पर threshold set करना।

**example 3: small top_k.** एक knowledge management platform ne retrieval top_k set karke deploy किया 3 — system सिर्फ़ top 3 chunks return करती थी। team ne सोचा की 3 enough है kyoki सबसे relevant chunk usually top 3 में होता था। लेकिन complex questions के लिए जिन्हें multiple chunks से information की ज़रूरत padti थी, top 3 enough नहीं the — system relevant chunks miss कर रही थी jo 4, 5, और 6 rank पर the. recall 0.58 aa गई। complex questions पूछने वाले users को incomplete jawab मिलते the. fix top_k 100 तक badhana नहीं था — यह था use 8 तक badhana, jo additional relevant chunks capture करता है बिना context window को overwhelm करने।

har तीनों में pattern है: **एक metric optimize किए बिना doosre का measure किए product गलत किया.** fix hamesha wahi है — दोनों precision और recall measure करें, samajho की har एक metric aap को क्या बताती है, और system को us combination के against tune करें, एक single number के against नहीं।

---

## branching points summary

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "precision और recall में क्या farak है? यह alag-alag kyo important हैं?" | शुरुवात के बाद — "precision और recall alag-alag सवाल का jawab देते हैं" से पहले | alt 1: analogy |
| 2 | "क्या aap एक असली example dikha सकते हैं precision-recall tradeoff का?" | "reranking: वह फ़ैसला jo justify किया जाना चाहिए" के बाद — "वह एक jo important है" से पहले | alt 2: examples |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | initial draft — adapted format: MAIN + analogy + examples | Arena Agent |
