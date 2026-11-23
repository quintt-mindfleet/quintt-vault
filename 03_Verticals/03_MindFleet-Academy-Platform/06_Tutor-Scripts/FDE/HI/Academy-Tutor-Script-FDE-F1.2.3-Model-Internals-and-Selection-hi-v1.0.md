---
title: FDE-F1.2.3 — Model Internals and Selection — Tutor Script (Hindi)
lesson_id: FDE-F1.2.3
strand: F1
strand_title: "Foundations and Core Engineering"
sequence: 6
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F1, Unit 2, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F1-Foundations-and-Core-Engineering/F1.2.3_Model-Internals-and-Selection.md
estimated_audio_duration: 14 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# Tutor Script — F D E-F1.2.3: Model Internals and Selection (Hindi)

> **What this script does:** Voice tutor teaching F D E Strand F1, Unit 2, Lesson 3 — Model Internals and Selection. Conversational one-on-one teaching style in Hindi. Code examples are in English.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle.

---

## MAIN SCRIPT

### Opening — The Model Is a Component, Not the Product

धर A I product team में एक aisa conversation frequently होता है, और यह almost always wrong conversation होता है:

> "K कौन sa model use करना चाहिए?"

यह engineering question लगता है। यह असली taur पर पाँच questions हैं एक coat pehne हुए। और वह team jo पाँच में से jawab deye baghair model choose करती है, वह कोई decision नहीं lene रही — वह एक default le रही है, और वह trade-offs को एक invoice ya एक incident के साथ एक एक karke discover कर लेगी।

Model एक component है। Isme एक price है, एक latency है, और एक failure mode है। यह product नहीं है। वह engineers jo यह confuse करते हैं वह कुछ aisa build करते हैं jo badla नहीं जा सकता और jo price नहीं लगा सकते।

यह strand F1 का aakhri chapter है, और यह वह chapter है जहाँ तक अब तक की saari baatein मिलती हैं। F1.2.1 ne kaha की endpoint failure के under एक promise है। F1.2.2 ne kaha की throughput load के under एक promise है। यह chapter kahti है की model chunav एक aisi promise है jo aap revise कर सकते हैं — अगर aap ne सोचा था की aap ne ise क्या किया।

[BRANCH: "Model chunav paanch sawal hain kyun? Woh kaun se hain?"]
→ Alternative 1: Analogy

### The Five Questions

Main सवाल का सही jawab देता hoon. "कौन sa model?" असली taur पर पाँच सवाल हैं:

**1. कौन sa kaam?** Classification, extraction, reasoning, generation, summarisation — इनमें alag quality ceilings हैं। Aisa model jo classification में behtar है वह extraction में bura ho सकता है। Aap "कौन ज़्यादा buddhimaan है" poochh रहे नहीं हैं। Aap poochh रहे हैं "main jo twenty examples care करता hoon उनमें कौन कम fail होता है."

**2. गलत करने के लिए kaam का क्या kharcha है?** गलत labels lage हुए support ticket और गलत बताया गया compliance obligation एक ही error नहीं हैं। अगर आपके system में गलत jawab का एक regulatory fine है, तो आपको एक expensive model चाहिए jise गलत jawab सिर्फ़ एक confused email नहीं है।

**3. User कौन सा latency tolerate करता है?** एक paragraph padhne वाले human को streaming alag है, किसी aisi A P I से synchronous call जिसमें doosra system wait कर रहा है। Streaming user के लिए time to first token perceived speed को dominate करता है। Synchronous caller के लिए total completion time dominate करता है।

**4. एक turn की value क्या है?** 3 रुपये का tuition turn एक 0 रुपये.50 का internal batch job से alag ceiling है। Price per million tokens vendor की unit है। आपकी unit है cost per completed turn — जिसमें prompt tokens, output tokens, retries, और वह failed turns का hissa शामिल है jo aap ne pay किए और phek दिए।

**5. Data के साथ aap क्या कर सकते हैं?** Residency, retention, training use, processor terms. यह constraints हैं, preferences नहीं। एक Indian enterprise deployment के लिए, यह often deciding axis है, और यह एक aisi engineering preference नहीं है jo aap बाद में negotiate कर सकते हैं।

### Benchmarks Shortlist. Your Set Decides.

Leaderboards aise benchmarks पर models को rank करते हैं jo aap run नहीं करते, aise data पर jo आपके पास नहीं है, aise kaam पर jo aap build कर रहे ho सकते हैं। यह shortlist के लिए starting point हैं और कुछ नहीं।

Sachy में क्या alag होता है, और aap खुद क्या measure करना चाहिए:

**Task accuracy.** Do models benchmark पर एक point के अंदर ho सकते हैं और आपके extraction kaam पर 30 percentage points alag ho सकते हैं, क्योंकि आपका kaam एक specific structure रखता है — lambe documents, domain vocabulary, एक fixed output schema. आपके खुद के 20-50 items वाले evaluation set पर score करें, aise jawabon के against जिन्हें aap theek jante हैं।

**Output validity.** Aisa model jo valid J SON reliably return करता है वह आपके लिए एक पूरा repair layer bacha लेता है। Aisa model jo occasionally J SON को prose में wrap करता है आपको एक बनाने पर force करता है — और वह repair layer अब एक component है jise aap test और maintain करना padega. Invalid outputs को incorrect के roop में count करें, near miss नहीं।

**Latency.** आपके खुद के p50 और p95 end-to-end, आपके असली payload sizes पर measure करें। Vendor claims नहीं।

**Cost per successful turn.** Aisa cheap model jo पाँच में एक turn fail होता है और retry की ज़रूरत padti है वह aksar expensive model से ज़्यादा costly ho jata है jo succeed करता है। Compare करने से पहले cost per *successful* outcome compute करें।

**Determinism.** अगर आपके tests generated content पर assert करते हैं और model non-deterministic है, तो आपके test suite में एक hidden input है: model का mood. Determinism को provider allow करता है वहाँ pin करें, ya exact strings के bajaye properties पर assert करें।

### Tiers and Routing

एक model almost always गलत jawab है। Real systems kai models का use करते हैं alag-alag kaam के लिए, क्योंकि product में aise aksar requests आसान होते हैं और kamon में से एक minority sakht होती है।

| Job | Characteristics | Appropriate tier |
|---|---|---|
| Classify, route, tag | Short input, fixed output set, high volume | Smallest capable model |
| Extract into a schema | Medium input, strict output shape | Small-to-mid, evaluated on schema validity |
| Generate over retrieved context | Long input, quality visible to user | Mid-to-large |
| Multi-step reasoning, planning | Long input, errors expensive | Largest you can justify, with evaluation proving it |

Ghantna: एक product jo din में 10,000 turns कर रहा है socho. Model A 0 रुपये.20 per turn लगता है और 82% accuracy prapt करता है। Model B 2 रुपये.00 per turn लगता है और 94% accuracy prapt करता है। Barah points के लिए दस gunna cost badhati है। यह worth है ya नहीं यह पूरी तरह से depends करता है की गलत jawab का क्या kharcha है।

लेकिन असली taur पर useful move tisra option है: **difficulty के basis पर route करें.** आसान 80% turns को Model A bhejein, और sakht 20% को Model B bhejein. अगर routing accurate है, तो aap B की quality का ज़्यादा hissa उसके cost का paanchwan hissa मिलता है।

Pakad: router खुद एक model call है और गलत ho सकता है। Aisa cheap classifier jo sakht सवाल को small tier में misroutes करता है वह एक confidently गलत jawab banata है — jo एक dheere achha jawab से bura है। Routers components के roop में evaluate किए jaane चाहिए — अपनी accuracy measurement के साथ — plumbing नहीं।

### Where the Routing Decision Lives

यह वह design decision है jo changeable system को locked system से alag करता है।

> *(ऑडियो व्याख्या)*: गेटवे राउटिंग में: एप्लिकेशन रिक्वेस्ट पहले गेटवे को जाती है, जो राउटिंग टेबल के आधार पर प्रोवाइडर A, B या सेल्फ़-होस्टेड मॉडल को कॉल करता है।


अगर routing application code में है, तो tier adjustment एक code change, review, test cycle, और deploy है। अगर routing gateway की configuration में है, तो यह audit trail के साथ एक configuration change है।

MindFleet Academy Platform ne doosra position deliberately लिया था। A swap एक config change है, इसलिए किसी भी single provider से बाहर nikalna hamesha available है और re-architecture की ज़रूरत नहीं है। Per-model rate limits और budgets एक choke point पर enforce किए जाते हैं na की services में scattered.

Is design का kharcha असली है और kehna चाहिए: gateway har model call के लिए critical path पर एक dependency है, इसलिए इसकी खुद की availability और latency matter करती हैं। Centralisation control लेती है और एक single point of failure bech देती है — jo exactly वह component है jise health check, fallback route, और timeout की ज़रूरत है।

[BRANCH: "Gate ke bina model swap kaisa dikhta hai yeh dikha sakte hain?"]
→ Alternative 2: Examples

### The Swap Gate: Eval-Equivalence Before Migration

Models आपके decision के niche badalti हैं — nai versions, deprecations, behtar prices, provider का outage, एक sovereignty requirement. Aap eventual taur पर swap karoge, और सवाल यह है की swap एक decision है ya accident.

Measurement के बिना swap, आपके users पर एक uncontrolled experiment है, आपके quality metrics dependent variable हैं और कोई control group नहीं है।

Gate में तीन components हैं:

**1. Fixed evaluation set.** एक golden question-and-answer set, samay के साथ stable, इसलिए scores candidates के across comparable ho सकते हैं। Stability ही सवाल है — एक aisi set jo product के साथ badalti है वह samay के साथ कुछ नहीं measure कर सकती।

**2. Candidate पर quality threshold jo pura ho, incumbent पर नहीं.** Platform का threshold golden set पर **≥ 0.9** faithfulness score है। Aisa candidate jo threshold से कम score करता है वह migrate नहीं होता, cost ya speed advantage होते हुए भी।

**3. Explicit approval.** एक human evidence accept करता है। Gate automatic नहीं है, क्योंकि threshold set पर pura ho सकता है और phir भी गलत decision ho सकता है aise reasons के लिए jo set capture नहीं कर सकती।

**Faithfulness kaon लिए accuracy नहीं?** Retrieval-grounded systems aise fail ho सकते हैं jise plain accuracy miss कर सकती है: jawab fluent है, plausible है, और **retrieved context से supported नहीं है.** एक hallucination सिर्फ़ गलत नहीं है — वह unsupported है, इसलिए retrieval basis नहीं दिया तो prompt tuning कुछ नहीं कर सकती।

Faithfulness khaas taur पर यह measure करता है की generated answer retrieved किया गया क्या है में grounded है। एक governance platform के लिए यह primary quality axis है, क्योंकि एक ungrounded jawab एक liability है aise imperfectly worded grounded jawab के alawa.

### How to Run a Swap Safely

Chhat steps:

1. **incumbent** को golden set पर abhi score करें। Baseline के बिना, aap candidate का score interpret नहीं कर सकते।
2. **candidate** को wahi set पर score करें, wahi prompts, wahi retrieval.
3. सिर्फ़ mean नहीं compare करें बल्कि **distribution** को भी — एक candidate average match कर सकता है jabki एक category में पूरी तरह fail ho रहा ho.
4. system allow kare तो real traffic पर **shadow** candidate, outputs compare करें offline jab तक कोई user उन्हें नहीं dekh रहा।
5. system launch होने के din से har call पर `model_version` log करें, इसलिए swap के बाद quality, latency, ya cost में किसी भी change को attribute कर सकते हैं।
6. Routing configuration को badalein — application code नहीं — और rollback के लिए old route को available रखें।

Step 5 वह है jo teams aksar skip करती हैं और aksar regret करती हैं। अगर model version har call पर recorded नहीं है, तो swap के बाद har metric move करता है और aap यह नहीं bata सकते की karan model था, deploy, traffic shift, ya mausam था।

### The One That Matters

> **Model एक aisa component है जिसमें एक price है, एक latency है और एक failure mode है — product नहीं.**

वह engineers jo यह गलत करते हैं वह कुछ aisa build करते हैं jo exactly wahi रहे जैसे है इसलिए defend कर सकता है। वह engineers jo यह theek करते हैं "why this model?" poochne पर measured table के साथ jawab de सकते हैं, और "what happens when it is retired?" poochne पर configuration change के साथ jawab de सकते हैं।

यह same discipline है strand के baaki hisse की, एक alag object पर lagu किया। F1.2.1 ne kaha की endpoint failure के under promise है। F1.2.2 ne kaha की throughput load के under promise है। यह chapter kahti है की model chunav एक aisi promise है jo aap revise कर सकते हैं — अगर aap ne सोचा था की aap ne ise क्या किया।

### Closing — What to Think About Before Strand F2

तीन सवाल:

1. "कौन sa model?" पाँच सवाल हैं। उनका naam bataein. उनमें से jawab deye baghair default choose करना dangerous है क्यों?
2. Cost per turn और cost per successful turn में क्या farq है? Doosra ज़्यादा important है क्यों?
3. Swap gate क्या है? Candidate को incumbent के साथ wahi set पर test करना ज़रूरी है क्यों?

Before Strand F2 — Applied A I and Agentic Systems — इससे sochein: Strand F1 ne आपको engineering foundations दिए। Aap boundary पर validate कर सकते हैं, load के under promises nibha सकते हैं, और एक model decision document कर सकते हैं। लेकिन अब सवाल "क्या service correct है" ruk jata है और यह ho jata है "kaam के लिए सही taur पर specified ही था ya नहीं." Strand F2 kaam को specify करने, working A I systems बनाने, और यह tay करने के baare में है की वह असली taur पर kaam करती हैं ya नहीं।

**Strand F1 का ant.** Aap ne एक validated boundary बनाया है, एक aisi service है jo load के under उसका promise nibhati है, और एक documented model decision है जिसके badalne पर gate है।

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "Model chunav पाँच सवाल हैं क्यों? वह कौन से हैं?"
> **Purpose:** Explain the five axes of model selection using a car-buying analogy.
> **Duration:** ~2 min

A I model choose करने को किसी specific kaam के लिए vehicle kharidne के roop में imagine करें।

"कौन sa vehicle kharidna चाहिए?" एक सवाल लगता है। यह असली taur पर पाँच सवाल हैं:

**1. कौन sa kaam?** क्या aap logon को transport कर रहे हैं, cargo haul कर रहे हैं, off-road chal रहे हैं, ya race कर रहे हैं? एक school bus और एक sports car दोनों "vehicles" हैं, लेकिन वह bilkul alag kaam के लिए built हैं। Kaam के baare में na poochhte हुए "कौन sa behtar vehicle है?" poochna bekaar है। "कौन sa model, main jis पर care करता hoon उसके bees examples में कम fail होता है?" — "कौन ज़्यादा buddhimaan है" na poochhte हुए — सही सवाल है।

**2. गलत करने का क्या kharcha है?** अगर aap school bus chal रहे हैं और गलत करते हैं, bachche injured होते हैं। अगर aap private track पर go-kart chal रहे हैं और गलत करते हैं, आपकी self hurt होती है। Error का kharcha आपको model quality में kitna kharcha करना चाहिए — safety features — model quality decide करता है।

**3. User क्या tolerate करता है?** एक delivery van अपने destination तक pahunchne में दस minute le सकता है। एक Formula 1 car seconds में respond करना चाहिए। अगर आपका user streaming response के लिए wait कर रहा है, time to first token important है। अगर आपका user एक A P I caller है, total completion time important है। Latency tolerance एक user-experience constraint है, एक technical preference नहीं।

**4. Har trip की value क्या है?** एक taxi har kilometre पर charge करता है। लेकिन jo important है वह है successful trip का cost — वह trips शामिल हैं jo गलत address पर गए और वहाँ jane में waste किया गया fuel. Aisa cheap car jo frequently breakdown होता है वह aksar pricier car से ज़्यादा expensive ho jata है jo नहीं होता। Cost per successful turn, price per token नहीं।

**5. Data के साथ aap क्या कर सकते हैं?** क्या aap public roads पर chal सकते हैं? Commercial licence की ज़रूरत है? Emission restrictions हैं? यह legal constraints हैं, preferences नहीं। Model selection में, data residency, retention policies, और processor terms legal constraints हैं jo एक otherwise ideal model को eliminate कर सकते हैं।

वह team jo पाँच में से jawab deye baghair model choose करती है वह कोई decision नहीं lene रही। वह एक default le रही है। और defaults consequences हैं — invoices पर, incident reports पर, और regulatory findings पर।

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Gate के बिना model swap kaisa dikhta है यह dikha सकते हैं?"
> **Purpose:** Concrete examples of ungated model swaps and how they fail.
> **Duration:** ~2 min

यहाँ do असली model swaps हैं jo गलत ho गए, और gate उन्हें rokne का kaam karata.

**Example 1: The silent quality regression.** एक customer support platform Model A का use कर रहा था customer queries का jawab बनाने के लिए। Model A 0 रुपये.50 per turn लगता था और उनके evaluation set पर 88% accuracy prapt करता था। Provider ne एक nai version announce किया — Model B — better benchmark scores और कम pricing (0 रुपये.40 per turn) के साथ। Team ne उनके खुद के set पर test नहीं किया swap किया, assuming की benchmark improvement का मतलब quality improvement है। पहले do hafton तक, कुछ गलत नहीं lag रहा था। लेकिन उनका evaluation set actual customer queries से 30 questions include करता था — lambe, multi-part, domain-specific vocabulary के साथ। Model B का benchmark improvement general knowledge tasks पर था, structured extraction पर lambe documents पर नहीं। Team के set पर, Model B 79% score करता था — 9-point drop. एक month तक, customer responses subtle taur पर behtar थी। किसी ne notice नहीं किया क्योंकि responses fluent the — वह सिर्फ़ सही नहीं the. Gate Model B को golden set पर ≥ 88% score करने पर required करता। Swap proceed नहीं होता।

**Example 2: The embedding invalidation.** एक knowledge management platform retrieval के लिए documents को vectors में convert करने के लिए एक embedding model का use कर रहा था। एक saal बाद, एक nai embedding model better benchmark scores के साथ aa गया। Team ne consequences को consider नहीं किया swap किया। Nai model alag dimensional space में vectors banati थी। पहले stored किया गया har vector अब गलत space में था — documents के बीच similarity scores bilkul bekaar the. Retrieval quality raat bhar collapse हुई। Platform irrelevant documents return करता रहा। Fix सिर्फ़ model swap करना नहीं था — puura corpus को re-embedding करना था, एक aisa migration jo downtime के साथ do hafton का था और significant compute का kharcha था। Lesson: **changing a generation model एक configuration change है। Changing an embedding model आपके stored har vector को invalidates कर देती है.** Embedding models stickier हैं — deliberately और early choose करें, और related corpora में एक ही model रखें।

Pattern: **measurement के बिना swap आपके users पर एक uncontrolled experiment है.** Gate — fixed set, quality threshold, human approval — wahi है jo swap को accident से decision bana देती है। Har call पर model version log करें, इसलिए swap के बाद aap यह bata सकते हैं की क्या badla. और rollback के लिए old route available रखें, क्योंकि evaluation set capture नहीं कर सकते reasons के लिए एक gated swap भी गलत ho सकता है।

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Model chunav पाँच सवाल हैं क्यों? वह कौन से हैं?" | After Opening — before "The Five Questions" | Alt 1: Analogy |
| 2 | "Gate के बिना model swap kaisa dikhta है यह dikha सकते हैं?" | After "Where the Routing Decision Lives" — before "The Swap Gate" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
