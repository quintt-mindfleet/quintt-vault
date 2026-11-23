---
title: FDE-F2.2.3 — Grounded Generation and Citations — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F2.2.3
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 6
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 4, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.2.3_Grounded-Generation-and-Citations.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F2.2.3: grounded generation aur citations

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F2, Unit 4, Lesson 3 — grounded generation और citations को padhati है। Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points पर चलायी जाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्क्रिप्ट

### शुरुवात — woh citation jo kahi aur point karti hai

एक student Tutor से poochta है की evaluation gate release को block kyon करता है। jawab आता है: "evaluation gate release को block करता है kyoki system का faithfulness score golden set पर threshold से niche gir गया। यह platform documentation के Section 3.2 के consistent है, jo faithfulness requirement describe करता है."

citation present है। यह एक asal section का naam लेता है। और वह section यह नहीं kehta jo jawab claim करता है। Section 3.2 evaluation methodology describe करता है। यह नहीं बताता की gate release को block kyon करता है। citation असली है, claim fabricated है, और jawab unfalsifiable है jab तक कोई cited section jaakar नहीं padhta — jo ज़्यादा tar callers नहीं kareinge.

यह chapter का central problem है: citation एक promise है की एक claim check ho सकता है। ज़्यादा tar systems यह promise formatting में करती हैं और content में break करती हैं — jawab एक असली section cite करता है, और वह section यह नहीं kehta jo jawab claim करता है।

[BRANCH: "'grounded' ka matlab kya hai? iska sirf cite karne se kya farak hai?"]
→ वैकल्पिक 1: analogy

### grounding: jawab retrieve kiye gaye text se aana chahiye

grounding यह requirement है की एक generated answer retrieve किए गए context से derive ho, na की model के parametric memory से। अगर retrieve किए गए chunks में jawab है, tohमॉडल use kare. अगर नहीं है, tohमॉडल abstain kare.

यह F2.1.1 से abstention contract है, अब generation layer पर apply हुआ। specification kahti थी "सिर्फ़ दिया गया case record से answer do; अगर record में information नहीं है, तो 'not recorded' bolo और ruk jao." अब hum puch रहे हैं: generation actually यह instruction follow करती है?

grounding सिर्फ़ citations के baare में नहीं है। यह jawab के content के baare में है। एक jawab real chunks cite कर सकता है और phir भी aise claims fabricate कर सकता है jo वह chunks support नहीं karte.मॉडल kah सकता है "Section 3.2 के according" और phir वह content invent कर सकता है jo Section 3.2 contain नहीं करता।

### citation validity: promise checkable hona chahiye

citation useful है सिर्फ़ tab jab यह verified ho सकता है। citation एक real chunk पर point करना चाहिए, और वह chunk actually claim को contain करना चाहिए jo किया जा रहा है।

tiin failure modes:

**citation एक real chunk पर point करती है jo claim contain नहीं करता.** jawab kehta है "Section 3.2 के according" लेकिन Section 3.2 कुछ और ही discuss करता है। citation असली है, claim fabricated है।

**citation एक nonexistent chunk पर point करती है.** jawab "Section 9.4" cite करता है लेकिन retrieved context में कोई Section 9.4 नहीं hai.मॉडल jawab को grounded dikhane के लिए एक citation invent करता है।

**citation absent है.** jawab कोई citation के बिना claims banata hai.मॉडल retrieve किए गए context से नहीं parametric memory से generate कर रहा है।

pehla failure सबसे dangerous है, kyoki citation असली लगती है और claim plausible sunai देती है। यह सिर्फ़ tab detect होती है jab cited chunk को claim के against check किया jata है — jo bilkul वह है jo एक evaluation set करना चाहिए।

### abstention: jab context ke paas jawab nahi hai

jab retrieve किए गए context में jawab नहीं है तो सही behaviour guess करना नहीं है। यह है abstain करना — kehna "retrieved context में X के baare में information नहीं है" और ruk जाना।

abstention एक specified failure behaviour है, bug नहीं। यह वह behaviour है jo model को khaali जगह एक plausible invention से bharne से rokti है। MindFleet Academy Platform abstention को एक required, enumerated behaviour के roop में treat करता है named triggers के साथ: no relevant chunks retrieved, insufficient similarity, question out of corpus scope.

student एक well-formed abstention देखता है plausible invention के bajaye. यह farak cosmetic नहीं है — यह difference है एक system के बीच jo trustworthy है और एक system jo merely fluent है।

### verification: aap kaise jaante hain ki yeh kaam kiya?

aap grounding verify नहीं कर सकते jawab padhke. aap use verify कर सकते ho claim को cited chunk के against check karke.

MindFleet Academy Platform का approach architectural है: answers एक citation carry karni चाहिए chapter title, chapter_id, और section heading का, retrieve किए गए chunk metadata से derive किया गया। citation jawab की validity का hissa है, बाद में decoration add नहीं। एक claim बिना valid citation के ungrounded treat किया जाता है।

यह है kyo F1.2.3 से evaluation gate kaam करता है: यह faithfulness check करता है — की generated answer retrieve किए गए context से support होता है ya नहीं — एक golden set of question-and-answer pairs के against. एक candidate model jo faithfulness पर 0.9 से niche score करता है वह migrate नहीं होता, cost ya speed advantage के बिना parwaah.

[BRANCH: "kya aap ek asli example dikha sakte hain ungrounded generation ka?"]
→ वैकल्पिक 2: examples

### woh ek jo important hai

> **citation एक promise है की claim check ho सकता है। ज़्यादा tar systems यह promise formatting में करती हैं और content में break करती हैं — jawab एक असली section cite करता है, और वह section यह नहीं kehta jo jawab claim करता है.**

grounding एक formatting का concern नहीं है। यह एक correctness का concern है। एक ungrounded answer सिर्फ़ imprecise नहीं है — यह unsupported है, मतलब अगर retrieval basis supply नहीं किया तो prompt tuning की कोई भी amount use fix नहीं कर सकती। chapter की discipline citation किए गए promise को verify करने की discipline है।

### closing — lesson 7 se pehle kya sochna hai

तीनों सवाल:

1. citation और grounding में क्या farak है? aap एक के बिना doosre को rakh सकते ho?
2. tiino citation failure modes का naam batao. kon sa detect करना सबसे hard है?
3. kyo abstention एक specified behaviour है bug नहीं? यह क्या rokti है?

lesson 7 से पहले — retrieval quality और reranking — यह सोचना है: grounding ensure करता है की jawab retrieve किए गए text से आता है। लेकिन अगर retrieval खुद गलत है — अगर गलत chunks retrieve किए गए हैं? यह सवाल है jo agla lesson answer करता है: aap कैसे measure करते हैं की retrieval actually kaam कर रही है?

---

## वैकल्पिक 1: analogy

> **trigger:** विद्यार्थी poochta है "'grounded' का मतलब क्या है? इसका सिर्फ़ cite करने से क्या farak है?"
> **purpose:** एक trial evidence की analogy से grounding samjhao.
> **duration:** ~2 min

aise socho. imagine करें की aap एक lawyer हैं court में एक case present कर रहे हैं। aap एक claim करते हैं: "defendant crime के scene पर था." aap phir kehte हैं "यह Witness A की testimony से support होता है."

Witness A को cite करना aap के claim को grounding का मतलब नहीं है। अगर Witness A actually कुछ और ही testimony देता है — us din की weather, ya car का rang — तो aap की citation असली है लेकिन aap का claim ungrounded है। aap ne एक असली witness cite किया, लेकिन witness aap के claim को support नहीं करता।

grounding का मतलब है की aap का claim actually retrieve किए गए text में jo है usi से आता है। retrieve किए गए text aap के evidence है। अगर evidence में jawab है, तो aap use करें। अगर नहीं है, तो aap fabricate नहीं करते — aap kehte हैं "evidence में इसकी baare में information नहीं है" और ruk जाते हैं।

citation एक promise है की claim check ho सकता है। grounding यह requirement है की claim actually cited evidence से support होता है। ज़्यादा tar systems यह promise formatting में करती हैं — वह एक citation jodi है — और content में break करती हैं — cited text claim को support नहीं करता। citation और grounding के बीच का farak "this is supported" kahne और actually check करने के बीच का farak है की यह है ya नहीं।

---

## वैकल्पिक 2: examples

> **trigger:** विद्यार्थी poochta है "क्या aap एक असली example dikha सकते हैं ungrounded generation का?"]
> **purpose:** production systems में ungrounded generation के concrete examples.
> **duration:** ~2 min

यह हैं तीनों ungrounded generation failures production systems से।

**example 1: असली citation, fabricated claim.** एक legal research platform ne court filings पर retrieval-augmented generation system deploy किया। एक user poochta है "Case X में ruling क्या था?" system return करता है: "Case X की ruling यह थी की contract Indian Contract Act के Section 13 के tahat voidable था, jaisa judgment में cited किया गया." citation असली थी — Section 13 judgment में cited किया गया था। लेकिन Section 13 consideration के baare में था, voidability के baare में nahi.मॉडल claim fabricate किया और use grounded dikhane के लिए एक असली citation jodi. user, एक असली citation dekhke, समझता है की claim accurate है। failure सिर्फ़ tab detect हुआ jab एक lawyer ne cited section को claim के against check किया।

**example 2: invented citation.** एक product support platform ne documentation पर retrieval-augmented chatbot deploy किया। एक user poochta है "main A P I gateway configure कैसे karu?" chatbot return करता है: "A P I gateway configure करने के लिए, Settings > A P I Gateway > Advanced Configuration में jao, jaisa Admin Guide के Section 12.3 में describe किया गया है." retrieved context में कोई Section 12.3 नहीं tha.मॉडल jawab को grounded dikhane के लिए एक section number invent किया। user, एक specific section reference dekhke, समझता है की यह असली है और waqt barbaad करता है एक aise section को dhundne में jo exist नहीं करता।

**example 3: parametric leak.** एक financial analysis platform ne financial reports पर retrieval-augmented generation system deploy किया। एक user poochta है "Company Y का Q3 2025 में revenue growth क्या था?" retrieve किए गए chunks Company Y के Q3 2024 report से the, जिसमें 2025 data नहीं tha.मॉडल, abstain करने के bajaye, एक plausible revenue growth figure generate करता है अपने parametric memory से — एक figure jo realistic sunai देता है लेकिन किसी भी retrieve किए गए data पर aadhar नहीं था। user को एक confident, specific number मिला jo fabricated था। failure सिर्फ़ tab detect हुआ jab एक analyst ne generated figure को actual Q3 2025 report के against compare किया, jo system retrieve नहीं किया था।

har तीनों में pattern है: **citation असली लगती थी, jawab plausible sunai देता था, और claim retrieve किए गए text से support नहीं होता था.** fix better citations नहीं है — यह verification है। har claim को उसके cited chunk के against check करना चाहिए, और claims jo support नहीं होती उन्हें failures के roop में treat करना चाहिए। abstention bug नहीं है — यह सही behaviour है jab context के पास jawab नहीं है।

---

## branching points summary

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "'grounded' का मतलब क्या है? इसका सिर्फ़ cite करने से क्या farak है?" | शुरुवात के बाद — "grounding: jawab retrieve किए गए text से आना चाहिए" से पहले | alt 1: analogy |
| 2 | "क्या aap एक असली example dikha सकते हैं ungrounded generation का?" | "abstention: jab context के पास jawab नहीं है" के बाद — "verification" से पहले | alt 2: examples |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | initial draft — adapted format: MAIN + analogy + examples | Arena Agent |
