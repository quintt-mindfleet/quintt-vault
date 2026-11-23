---
title: FDE-F2.1.2 — Examples and Context — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F2.1.2
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 2
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 3, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.1.2_Examples-and-Context.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F2.1.2: उदाहरण aur context

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F2, Unit 3, Lesson 2 — उदाहरण और context को padhati है। Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points पर चलायी जाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्प्ट

### शुरुवात — teeno examples jo aap jaldi mein chun rahe ho

यूज़ करें कि एक team product-feedback tickets का एक classifier bana रही है। वह pichhle lesson की specification likh रही है — saaf, सात fields, closed vocabulary. Phir वह examples jodi है, kyoki examples accuracy badhati हैं। वह तीनों chun रहे हैं yaad से, us week की inbox से:

"App crashes on launch after the update" → bug. "Please add dark mode" → feature_request. "Charged twice for the same order" → billing.

यह kaam करता है। उनकी spot check पर accuracy high है। तीनों weeks बाद, complaints आती हैं। "The export button does nothing on Safari" —मॉडल feature_request kahti है। वह bug होना चाहिए। "Why is there no dark mode on mobile?" —मॉडल feature_request kahti है। वह question होना चाहिए। "Invoice for March never arrived" —मॉडल billing kahti है। वह question होना चाहिए।

doosre example पर nazar do. Yehमॉडल यह sikhaya की एक request jo request की shape में है वह एक request है — jab वह question ho us shape में भी। और तीनों examples में कोई भी chiz question और request के बीच farak नहीं dikhati, kyoki team ne वह examples chune jo categories को confirm करते the na की उन्हें alag करते।

set छोटा नहीं था। वह unrepresentative था, और एक specific direction में unrepresentative था: har example saaf, single-issue, और unambiguous था। asal tickets नहीं हैं।

[BRANCH: "unrepresentative ka matlab kya hai? aap kaise jaanate hain ki aap ke examples biased hain?"]
→ वैकल्पिक 1: analogy

### ek example asal mein kya sikhaati hai

jab aap एक demonstration supply करते hain,मॉडल इससे सबसे कुछ sikhta है — सिर्फ़ वह input-to-label mapping नहीं jo aap ne intend किया।

aap ne category sikhaane का intend किया। example ne typical input की length भी sikhaaya — "हमारे sab tickets do lines के हैं।" aap ne vocabulary sikhaane का intend किया। example ne tone भी sikhaaya — "hamesha formal।" aap ne mapping sikhaane का intend किया। example ne output format भी sikhaaya, including किसी भी incidental phrasing. और aap ne task sikhaane का intend किया। example ne inputs की distribution भी sikhaaya — की एक normal ticket kaisa dikhta है।

वह last one सबसे dangerous है। अगर har example छोटा है, tohमॉडल long inputs को achhe से नहीं handle karega और वह aap से नहीं bataega. अगर har example अंग्रेज़ी में है, तो एक Hindi ticket out-of-distribution है और वह भी behaviour milega jo out-of-distribution produce करता है।

एक example setमॉडल यह sikhaata है की "normal" क्या है। अगर aap की set production की representative नहीं है, तो aap ne use गलत normal sikha है।

### representation quantity se better hai

intuitive fix है ज़्यादा examples. यह help करता है, लेकिन सिर्फ़ अगर additions bias कम करते हैं confirm करते नहीं। behtar billing tickets twenty hian seमॉडल यह नहीं sikhata की एक ambiguous ticket kaisa होता है; यह sikhaata है की ambiguity होता ही नहीं है।

useful axis है decision boundary का coverage, count नहीं। पाँच categories of example:

**typical** — normal case और vocabulary established करती है। **boundary** — वह jodi jo exactly एक respect में differ करती है; यह jagahमॉडल rule sikhta है, surface नहीं। **negative** — एक input jo category A की like करता है लेकिन B है, किसी एक specific feature के karan. **edge** — khaali, malformed, multi-issue, गलत bhasha, adversarial. **abstain** — वह input जिसमें सही output "cannot determine" है।

boundary pairs typical examples से ज़्यादा kaam करती हैं per token spent. अगर aap सिर्फ़ chhah demonstration afford कर सकते हैं, तो do को boundary pair banao.

### negative examples woh hain jo log skip karte hain

एक positive example kahti है "यह एक bug है।" एक negative example kahti है "यह bug नहीं है, jabki यह एक resembles करता है।"

> *(ऑडियो व्याख्या)*: इन-कॉन्टेक्स्ट एग्ज़ांपल्स में: हम मॉडल को पॉज़िटिव और नेगेटिव उदाहरण देकर सिखाते हैं कि कौन सा इनपुट बग है और कौन सा फ़ीचर रिक्वेस्ट।


doosra एक discriminating feature lekar आता है — एक explicit request different behaviour की — jo pehla express नहीं कर सकता। negatives के bina,मॉडल surface form से generalise करता है, kyoki surface form ही वह है jo use dikhaya गया है।

[BRANCH: "kya aap ek asli example dikha sakte hain bad examples se production failure ka?"]
→ वैकल्पिक 2: examples

### ordering aur recency effects

models position effects dikhaati हैं। prompt के aakhiri demonstrations ज़्यादा weigh करते हैं, और example set में label distributions predictions में leak होती हैं — एक set jo 70% bug है, वह predictions को bug toward bias करती है बिना content की parwaah.

तीनों practical rules. examples में class distribution balance करें, ya एक prior accept करें jo aap ne intend नहीं किया। order sensitivity test करें अपने examples को shuffle karke और evaluation re-run karke — अगर accuracy materially move करती है, तो aap की set कोई और chiz sikha रही है rule नहीं। अगर aap को एक position chunna है तो सबसे instructive example को last rakho, सबसे common नहीं।

और inference time पर examples को shuffle नहीं करना चाहिए robustness की umeed में। random ordering का मतलब non-reproducible behaviour है, और एक test suite jo reproduce नहीं ho सकती वह aap को protect नहीं कर सकती।

### context budget aur middle

har example और context का token एक ही window के लिए compete करता है। jab window overflow ho jati है, कुछ truncate ho jata है — और truncation aksar caller को invisible rehti है।

तीनों consequences: cost prompt tokens पर scale करता है har call forever. latency badhta है, और user time-to-first-token महसूस करता है। और quality context ज़्यादा करने से monotonically नहीं badhti — यह bigad भी सकता है।

वह last point counter-intuitive है और well documented है। models long context में unevenly attend करती हैं। एक long prompt के shuru और aakhir में information ज़्यादा reliably use होती है middle की information से। यह effect एक छोटा calibration error नहीं है — retrieval-style tasks पर यह correct और incorrect answer के बीच farak ho सकता है।

engineering implication direct है: placement aap के design का hissa है, assembly order का accident नहीं।

### woh ek jo important hai

> **एक example setमॉडल यह sikhaata है की "normal" क्या है। अगर aap की set production की representative नहीं है, तो aap ne use गलत normal sikha है.**

examples aap supply करते हैं एक specification है demonstration में likha हुआ। aap की set वह curriculum है jo aap ne intend नहीं किया था। examples chuna एक afterthought नहीं है — यह एक specification का फ़ैसला है, और यह wahi discipline deserve करती है jo aap ne pichhle lesson के सात specification fields पर apply किया था।

### closing — lesson 3 se pehle kya sochna hai

तीनों सवाल:

1. वह पाँच categories of example का naam batao jo अपने जगह earn करती हैं। kon sa सबसे ज़्यादा skip किया जाता है?
2. kyo एक example setमॉडल aap intended input-to-label mapping से ज़्यादा sikhaati है?
3. more examples और better examples में क्या farak है? कब quantity help नहीं करता?

lesson 3 से पहले — structured outputs और rationale — यह सोचना है: एक specification बताती है की output पर क्या true होना चाहिए। examples वह dikhati हैं। लेकिन अगर output machine-checkable होना चाहिए, सिर्फ़ readable नहीं? यह सवाल है jo agla lesson answer करता है।

---

## वैकल्पिक 1: analogy

> **trigger:** विद्यार्थी poochta है "unrepresentative का मतलब क्या है? aap कैसे jaanate हैं की aap के examples biased हैं?"
> **purpose:** training data की analogy से example bias samjhao.
> **duration:** ~2 min

aise socho. imagine करें की aap किसी को fruits identify करना sikhaoge pictures dikha के। aap तीनों pictures dikhaoge: एक lal apple, एक hare apple, और phir एक lal apple. वह shaqs यह sikhta है की fruits round, lal ya hare होते हैं, और apple के aas-paas के size के होते हैं।

अब aap use एक banana dikhaoge. वह use fruit kah सकता है — वह extended है, pila है, और सही size है। लेकिन वह use apple भी kah सकता है, kyoki jo भी aap ne sikhaaya वह kahta है की fruits round और lal ya hare होते हैं। उन्हें गलत "normal" sikha दिया गया है।

aap की example set unrepresentative थी — usme कोई भी extended fruit, कोई pila fruit, ya कोई aisa fruit jo roughly spherical नहीं है वह नहीं था। वह shaqs "fruit" की एक definition sikha जिसका मतलब असली definition से narrower था, और वह us narrow definition को har chiz पर apply karega jo वह dekhega.

अब imagine करें की aap ho सर्vivor modeller. aap के examples is task पर aap के training data हैं। अगर har example छोटा, saaf, और unambiguous है, तो aap ne sikha है की "normal" का मतलब छोटा, saaf, और unambiguous है। jab एक long, messy, ambiguous input आता है, तो aap के पास use handle करने का कोई framework नहीं है — तो aap guess करता है closest "normal" को dekhke jo aap ne देखा है, jo saaf examples हैं। और aap के guess confidently wrong होगा, kyoki aap की training में कोई भी chiz नहीं थी jo batayi की asal inputs messy हैं।

fix ज़्यादा apples नहीं है। यह banana, watermelon, kiwi है, और एक aisa fruit jo sada और identify करने में tough है। decision boundary का coverage — count नहीं — यह है jo एक example set useful banata है।

---

## वैकल्पिक 2: examples

> **trigger:** विद्यार्थी poochta है "क्या aap एक असली example dikha सकते हैं bad examples से production failure का?"
> **purpose:** example bias से production failures के concrete examples.
> **duration:** ~2 min

यह हैं तीनों असली failures jo unrepresentative example sets से हुए।

**example 1: language bias.** एक customer support platform ne एक chatbot deploy किया jo incoming messages को categories में classify करता था: billing, technical, complaint, और general. team ne examples अंग्रेज़ी में likhe — sab. chatbot को India में deploy किया गया, जहाँ बहुत से customers Hindi और Tamil में likhte the. chatbot ne Hindi messages "general" classify किया kyoki use Hindi अपने examples में kabhi नहीं dikhi. doo mahine तक, Hindi-bolne वाले customers की billing complaints general queues में route हुई billing में नहीं, और billing team kabhi नहीं dekhi उन्हें। fix ज़्यादा English examples नहीं था — वह था Hindi और Tamil examples set में jodna.

**example 2: format bias.** एक document classification system ne legal documents को types में classify किया: contract, agreement, policy, और procedure. team ne examples formal, structured legal language में likhe — "This Agreement is entered into as of the Effective Date." system formal documents पर achhe से kaam करता था। लेकिन jab use informal internal memos mili — "Quick reminder about the new holiday schedule" — तो use "policy" classify किया kyoki यह छोटा the और "policy" lafz kabhi-kabhi use हुआ था। team ne kabhi bhiमॉडल informal document नहीं dikha था, तो use informal format का कोई concept नहीं था। fix था edge-case examples jodna: informal memos, emails, और chat messages.

**example 3: single-issue bias.** एक ticket triage system ne customer support tickets classify किया। team ne har example single-issue ticket likha: "App crashes on launch." "Please add dark mode." "Charged twice." system single-issue tickets पर achhe से kaam करता था। लेकिन asal tickets aksar multi-issue होती हैं: "My app crashes AND I was charged twice." system inhe pehli category classify करता था jo use recognize हुई, doosre issue को ignore करते हुए। तीनों weeks तक, multi-issue वाले customers का एक issue addressed हुआ और doosra ignore हुआ। fix था multi-issue examples jodna और output contract में specify करना की उन्हें कैसे handle करना है — "sab categories return करें jo apply होती हैं, सिर्फ़ pehli नहीं."

har तीनों में pattern है: **example set neमॉडल एक definition sikha "normal" की jo production reality से narrower थी.** fix hamesha wahi है — bias की dimension identify करें, aise examples jodte jo वह dimension cover करते हैं, और verify करें एक test set से jo production को mirror करती है। behtar examples twenty unambiguous examples help नहीं करते अगर वह sab एक ही bias share करते हैं।

---

## branching points summary

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "unrepresentative का मतलब क्या है? aap कैसे jaanate हैं की aap के examples biased हैं?" | शुरुवात के बाद — "एक example asal में क्या sikhaati है" से पहले | alt 1: analogy |
| 2 | "क्या aap एक असली example dikha सकते हैं bad examples से production failure का?" | "negative examples वह हैं jo log skip करते हैं" के बाद — "ordering और recency effects" से पहले | alt 2: examples |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | initial draft — adapted format: MAIN + analogy + examples | Arena Agent |
