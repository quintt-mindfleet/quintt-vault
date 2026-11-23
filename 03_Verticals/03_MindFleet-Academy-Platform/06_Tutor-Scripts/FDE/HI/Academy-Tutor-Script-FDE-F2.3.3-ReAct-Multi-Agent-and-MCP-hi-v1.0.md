---
title: FDE-F2.3.3 — ReAct, Multi-Agent and MCP — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F2.3.3
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 9
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 5, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.3.3_ReAct-Multi-Agent-and-MCP.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F2.3.3: ReAct, multi-agent aur M C P

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F2, Unit 5, Lesson 3 — ReAct, multi-agent और M C P को padhati है। Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points पर चलायी जाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्क्रिप्ट

### शुरुवात — agent joda toh coordination problem joda

एक team ne एक hard problem एक agent से solve किया: वह long tasks पर context limits exceed कर jati है। jo fix architecture के instincts के साथ आती है वह यह है use split करना — sub-agents के ऊपर एक coordinator रखना, har एक task के part पर kaam करना।

sub-agents behad achhe से kaam करती हैं। har एक अपने context budget में rehti है, एक focused result return करती है, और coordinator jawab assemble करता है। system ज़्यादा lambe tasks handle करती है, unme से ज़्यादा handle करती है, और aisa ज़्यादा tezi से करती है।

phir एक user कुछ poochta है jise एक sub-agent के पास रखा एक fact को doosre sub-agent के use होना चाहिए। coordinator request उनके बीच pass करता है, har sub-agent fact की  बजाय उसकी summary return करता है, और summary original के पास रखता detail kho देती है। jawab plausible है और गलत है, और कोई भी नहीं dhund सकता की यह गलत कहाँ हुआ kyoki यह tiino agents से guzri, har एक ne summarize किया।

team ne एक agent नहीं बनाया। unhonne एक coordination problem बनाया, और वह coordination problem ne एक correctness problem बनाया, और वह correctness problem ne एक trust problem बनाया।

[BRANCH: "ReAct kya hai? yeh ek normal agent loop se kya farak hai?"]
→ वैकल्पिक 1: analogy

### Layer C: platform ka agents par stance

MindFleet Academy Platform multi-agent patterns को अपने Canon में address करती है। Layer C — Agentic and Autonomy Canon — यह सोचता है की model intelligence को model layer में manage किया jata है jabki platform stateful, deterministic, compliant, और observable है। academic ReAct pattern, Thought-Action-Observation loops, एक technical exercise के roop में incorporate किए गए हैं और उन्हें govern करने वाला architectural decision यह है की loop state platform के पास है, na की model के।

यह एक असली फ़ैसला है, rhetorical नहीं। अगर loop state — thoughts, actions, और observations की history — conversation में model के पास है, तो aap use deterministically replay, audit, ya recover नहीं कर सकते jabमॉडल एक mismatched Thought/Action pair produce करता है। अगर loop state platform के पास है, तो aap कर सकते हैं।

### ReAct: thought, action, observation

ReAct pattern reasoning traces को actions के साथ interleave करता है: Thought — main क्या कर रहा hoon; Action — main क्या call karunga; Observation — tool ne क्या return किया।

> *(ऑडियो व्याख्या)*: रीएक्ट (ReAct) लूप में: एजेंट पहले थॉट बनाता है, फिर टूल एक्शन लेता है, ऑब्ज़र्वेशन देखता है, और अंत में फ़ाइनल उत्तर देता है।


critical requirement यह है की Thought और Action pair किए गए हैं — action us reasoning के साथ correspond करना चाहिए jo उसके पहले था। एक Thought jo kehti "main refund eligibility check करना चाहता hoon" और उसके आगे एक Action jo refund issue करती है वह एक mismatch है, और यह वह failure mode है jise ReAct की structure expose करने के लिए exist करती है।

### thought-action mismatch ek asli failure hai

एक Thought-Action mismatch theoretical problem नहीं है। यह वह failure mode है jo tab आती है jab model की reasoning और उसकी actions diverge करती है।

Thought kehta है: "main check करना चाहता hoon की refund already issue हुआ है ya नहीं." Action kehta है: "issue_refund(order_id, amount, idempotency_key)." reasoning एक check तक pahunchi; action एक issuance perform किया। mismatch loop से नहीं catch होती — loop सिर्फ़ Thought record करता है, Action execute करता है, और Observation store करता है। mismatch सिर्फ़ tab catch होती है jab कुछ check करता है की Action कोई Thought से follow हुई थी ya नहीं।

MindFleet Academy Platform में, यह layer है jo एक academic ReAct demonstration को एक governed agent से alag करता है: platform pairing validate करता है। एक mismatch malformed message नहीं है — यह loop contract का एक violation है।

### context growth practical limit hai

har एक thought, action, और observation conversation history का hissa ban jata है। history har step पर badhti है। एक task jo tiino steps लेती है usme context window में tiino thoughts, tiino actions, और tiino observations होती हैं — और kahin na kahin, history model के context window से exceed ho jati है।

यह theoretical concern नहीं है। यह practical limit है की एक ReAct loop itna complex ho सकती है us से पहले की use sub-agents में split किया जाना चाहिए, और यह है kyo multi-agent architectures exist करती हैं: har एक agent के पास रखा context bound करने के लिए।

### multi-agent: tradeoff

task को sub-agents में split करना har एक agent के context bounded कर देता है। लेकिन यह tiino नए problems introduce करता है:

**summarisation loss.** agents के बीच pass की jaane वाली information summarize की jati है, और summarisation detail kho देती है। एक fact jo एक sub-agent के पास है, jab doosre के पास pass की jati है, तो एक summary के roop में आती है — और summary में वह detail नहीं ho सकती jo receiving agent को चाहिए।

**coordination failure.** jab एक task agents के बीच coordination की ज़रूरत लेती है, तो coordinator यह decide करना होता है की वह kon से agent से puche, क्या puche, और response को कैसे interpret kare. अगर coordinator गलत agent से पूछता है, ya response गलत interpret करता है, तो jawab गलत है — और error को trace करने के लिए पूरी coordination history trace karni padti है।

**trust dilution.** jab एक jawab tiino agents से guzri है, har एक ne summarize किया है, तो user इसकी कोई भी part verify नहीं कर सकता। jawab plausible है लेकिन unverifiable है, और user की system में rakhee trust tiino layers of summarisation में dilute ho jati है।

### M C P: tool interfaces ka emerging standard

Model Context Protocol agents को tools और data sources से connect करने का एक emerging standard है। यह tool discovery, invocation, और result formatting के लिए एक standardised interface provide करता है।

M C P का key value यह नहीं है की यह नई capabilities enable करता है। यह है की यह capabilities को describe, discover, और invoke कैसे किया जाता है यह standardise करता है — एक tool को adding का cost एक custom integration project से एक configuration change तक कम करता है।

लेकिन M C P यह requirements change नहीं करता jo is chapter ne establish किए हैं: tool abhi भी एक capability grant है, schema abhi भी reversibility और idempotency declare करती है, और loop abhi भी bounded iterations और checkable stopping conditions की ज़रूरत लेती है। एक unbounded loop तक standardised interface abhi भी एक unbounded loop है।

[BRANCH: "kya aap ek asli example dikha sakte hain ek multi-agent failure ka?"]
→ वैकल्पिक 2: examples

### woh ek jo important hai

> **agent joda jaane से capability नहीं jodi जाती। coordination problem jodi जाती है, और वह coordination problem correctness problem banati है, और वह correctness problem trust problem banati है.**

har एक agent jo aap jodte ho वह information khone, coordination fail होने, और trust dilute होने का एक नया जगह है। सवाल है नहीं "किया architecture ज़्यादा agents support कर सकती है?" लेकिन "किया task ज़्यादा agents की ज़रूरत लेती है, और अगर han, तो यह kon से नए problems introduce करती है?"

### closing — Strand F3 se pehle kya sochna hai

तीनों सवाल:

1. ReAct में Thought और Action में क्या farak है? यह paired kyo होनी चाहिए?
2. multi-agent architectures jo tiino problems introduce करती हैं उनका naam batao. kon sa detect करना सबसे hard है?
3. kyo context growth multi-agent splitting force करता है? tradeoff क्या है?

Strand F3 से पहले — enterprise integration और architecture — यह सोचना है: Strand F2 individual patterns के baare में रही है। ReAct, embeddings, tools, loops. Strand F3 यह है की यह patterns enterprise scale पर एक साथ कैसे fit होती हैं — multiple models, multiple data sources, multiple tenants, और वह architecture jo inhe एक साथ rok रही है।

---

## वैकल्पिक 1: analogy

> **trigger:** विद्यार्थी poochta है "ReAct क्या है? यह एक normal agent loop से क्या farak है?"
> **purpose:** एक detective investigation की analogy से ReAct samjhao.
> **duration:** ~2 min

aise socho. imagine करें की aap एक detective हैं एक case solve कर रहे हैं। aap सिर्फ़ evidence gather karke एक conclusion produce कर सकते हैं। लेकिन एक achha detective out loud सोचता है — record करता है की वह क्या soch रहा है, वह क्या करने वाला है, और use क्या मिला।

यह ReAct है। इसकी tiino parts हैं:

**Thought:** "main सोचता hoon की suspect scene पर था। main security camera footage check करना चाहता hoon."

**Action:** "Building A, entrance B, time window 8:00-9:00 PM के security camera footage mango."

**Observation:** "Footage एक person dikhata है jo suspect की description match करता है 8:15 PM में entering."

key यह है की Thought और Action match करना चाहिए। अगर aap की Thought है "main security camera footage check करना चाहता hoon" लेकिन aap की Action है "arrest warrant issue करें," तो वह एक mismatch है — aap evidence gather करने से action लेना तक jump किया बिना evidence के support के।

अब imagine करें की aap के पास एक detective है jo out loud नहीं सोचता। वह सिर्फ़ kehta है "suspect guilty है" और arrest warrant issue करता है। aap check नहीं कर सकते की क्या उसकी reasoning उसके action तक pahunchi. aap dekh नहीं सकते की वह कहाँ गलत हुआ। ReAct reasoning expose करता है, इसलिए aap check कर सकते ho की action कोई thought से follow हुई थी ya नहीं।

लेकिन यह catch है। har Thought, Action, और Observation detective के notebook में जगह लेती है। tiino steps के बाद, notebook full ho jata है। aap sab yaad नहीं rakh सकते। यह context growth है — एक ReAct loop itni complex ho सकती है उसकी practical limit. और यह है kyo multi-agent architectures exist करती हैं: case को multiple detectives में split करने के लिए, har एक के अपने notebook के साथ।

---

## वैकल्पिक 2: examples

> **trigger:** विद्यार्थी poochta है "क्या aap एक असली example dikha सकते हैं एक multi-agent failure का?"
> **purpose:** production में multi-agent failures के concrete examples.
> **duration:** ~2 min

यह हैं तीनों multi-agent failures production systems से।

**example 1: summarisation cascade.** एक financial analysis platform ne एक multi-agent system deploy किया: एक agent financial reports retrieve करती थी, एक agent उन्हें analyse करती थी, एक agent analysis summarize करती थी, और एक agent final response likh रही थी। एक user poochta है "Company Y का Q3 2025 में revenue growth क्या था?" retrieval agent ne relevant report dhundi. analysis agent ne growth rate compute किया — 12.3%. summarisation agent ne use "approximately 12%" के roop में summarize किया। response agent ne likha "Company Y का revenue growth Q3 2025 में 12% था." user, 12% dekhke, समझता है की यह precise है। asal figure 12.3% था, और difference investment decisions के लिए important है। error summarisation step में introduce हुआ, response step में amplified हुआ, और chain में किसी एक point पर undetectable था।

**example 2: coordination deadlock.** एक DevOps platform ne incident response के लिए एक multi-agent system deploy किया: एक agent infrastructure monitor करती थी, एक agent remediation scripts likh रही थी, एक agent उन्हें execute करती थी। एक critical incident हुआ। monitoring agent ne detect किया और remediation agent को notified किया। remediation agent ne एक script likha लेकिन infrastructure agent से confirm चाहिए था target environment का। infrastructure agent busy monitoring थी, immediately respond नहीं किया। remediation agent wait kara. incident escalate ho गया। root cause technical नहीं था — वह coordination failure था: कोई भी नहीं specify किया था की handoff का responsibility किसके थी, ya expected response time क्या था।

**example 3: trust dilution.** एक customer support platform ne complex queries के लिए एक multi-agent system deploy किया। एक user poochta है "मेरा refund reject क्या गया?" query agent ne सवाल receive किया और billing agent को delegate किया। billing agent ne refund policy check किया और return किया "refund reject हुआ kyoki order 30-din window से बाहर था." query agent ne यह response agent को pass किया। response agent ne likha: "aap का refund एक policy issue के karan reject हुआ." user, "policy issue" dekhke, verify नहीं कर सकता की reason 30-din window था, fraud flag, ya system error. specific, verifiable fact — "30-din window से बाहर" — response में kho गया। user jawab पर trust नहीं कर सकता kyoki यह generalise ho गई थी किसी भी एक agent verify करने से ज़्यादा।

har तीनों में pattern है: **chain में har एक agent interpretation की एक layer add की, और interpretation की har layer information kho ya badal di.** final answer plausible था लेकिन unverifiable, और user use trust नहीं कर saka. multi-agent architectures free नहीं हैं — यह coordination complexity को context bounds के लिए trade करती हैं, और tradeoff worth होती है सिर्फ़ tab jab task genuinely multiple context-bounded agents की ज़रूरत लेती है।

---

## branching points summary

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "ReAct क्या है? यह एक normal agent loop से क्या farak है?" | शुरुवात के बाद — "Layer C: platform का agents पर stance" से पहले | alt 1: analogy |
| 2 | "क्या aap एक असली example dikha सकते हैं एक multi-agent failure का?" | "M C P: tool interfaces का emerging standard" के बाद — "वह एक jo important है" से पहले | alt 2: examples |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | initial draft — adapted format: MAIN + analogy + examples | Arena Agent |
