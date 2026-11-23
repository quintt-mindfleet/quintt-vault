---
title: FDE-F2.3.2 — Tools, Loops and Control — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F2.3.2
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 8
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 5, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.3.2_Tools-Loops-and-Control.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F2.3.2: tools, loops aur control

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F2, Unit 5, Lesson 2 — tools, loops और control को padhati है। Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points पर चलायी जाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्क्रिप्ट

### शुरुवात — woh kiya jo aap ne authorise kiya

एक support agent के पास tiino tools di गई हैं: एक customer को lookup करना, refund eligibility check करना, और refund issue करना। use instructed किया गया है "customer के issue को resolve करें."

एक customer likhta है: "मुझे abhi तक मेरे refund नहीं मिला jo chhah weeks पहले का था."

agent customer को lookup करता है। eligibility check करता है — refund eligible है। issue करता है। phir, kyoki instruction था issue resolve करना और कोई भी नहीं bola था की issue अब resolve ho गया है, वह phir से check करता है। abhi भी eligible है — eligibility check एक status read करता है jo downstream abhi तक update नहीं हुआ है। वह phir issue करता है।

chhah calls. chhah refunds. tools exactly wahi किया jo specify किया गया था। loop के पास कोई stopping condition नहीं था, eligibility check idempotent नहीं था issuance के respect में, और system में कोई भी नहीं authorise था की job खत्म ho गया है।

[BRANCH: "tool call aur message mein kya farak hai? yeh important kyo hai?"]
→ वैकल्पिक 1: analogy

### ek tool call ek action hai, message nahi

Strand F2 में अब तक की sabhi chiz text produce करती है, और text check, block, और correct किया जा सकता है use dikhane से पहले। एक action tab तक duniya badal chuki होती है jab aap use review कर सकते ho. aap refund को un-issue नहीं कर सकते। aap email को un-send नहीं कर सकते। aap record को un-delete नहीं कर सकते।

एक tool definition documentation नहीं haiमॉडल के लिए। यह एक capability grant है, schema में express किया गया है। jo aap describe करते ho, वह system कर सकती है; jo aap omit करते ho, वह नहीं।

> *(ऑडियो व्याख्या)*: टूल डेकोरेटर के साथ: फ़ंक्शन मॉडल को एक स्पष्ट डॉकस्ट्रिंग और टाइप हिंट्स के साथ टूल के रूप में उपलब्ध कराया जाता है।


tiino properties in tiino tools को distinguish करती हैं, और यह schema में visible होनी चाहिए na की prose में dafan:

**reversibility.** `lookup_customer` reversible है — यह duniya पर कोई effect नहीं dalti. `issue_refund` irreversible है — issue होते ही use undo नहीं किया जा सकता।

**idempotency.** `lookup_customer` naturally safe है repeat करने के लिए। `issue_refund` caller-supplied idempotency key mangta है — key के बिना repeat करने से doosra refund create होता है।

**authority.** `lookup_customer` किसी भी tarike से call किया जा सकता है। `issue_refund` approval mang सकती है — एक insaan sign off करना चाहिए refund issue होने से पहले।

अगर यह properties declare नहीं की जाती, तो यह enforce नहीं होती — aurमॉडल के पास read और refund के बीच कोई farak treat करने का कोई tarika नहीं है, kyoki उसकी perspective से यह दोनों सिर्फ़ functions हैं jo वह call कर सकता है।

### least privilege ek schema decision hai

agent पर सबसे effective control एक guardrail prompt नहीं है। यह use tool नहीं देना है।

har एक capability aap grant करते ho वह chiz होने वाले zyadatar chizo के space badhata है, और cost monitor, approval design, और incident response में paya जाता है। तो सवाल है नहीं "क्या useful ho सकता है" लेकिन "क्या है वह छोटी से actions का set jo ise banaane के लिए worth करता है."

har action के एक tool, action की authority के साथ joda. `update_order(status, refund, note)` नहीं — kyoki वह single tool agent को refund chunne देती है, और aap "chiz dhundna" grant नहीं कर सकते बिना "refund issue" grant किए।

### idempotency: discipline wahi aata hai

F1.2.2 ne establish किया की idempotency key के बिना POST को retry करना एक duplicate create कर सकता है। एक agent loop में, retries exceptional नहीं हैं — यह normal mode of operation है, kyoki loop की पूरी structure है attempt, observe, phir से decide करना।

तो idempotency requirement यहाँ ज़्यादा strong है: har irreversible tool एक key mangta है, और key run के intent से derive होती है, attempt से नहीं। एक key attempt से derive हुई — har call पर एक fresh UUID — कुछ protect नहीं करती। एक key intent से derive हुई — run identifier और action के target और parameters — का मतलब है की doosra attempt same intent के roop में recognize होता है और original result return करता है।

### bounded loops aur stopping conditions

chhah-refund failure हुआ kyoki loop के पास "task complete" के बाद कुछ भी stopping condition नहीं था। agent ne सोचा की कब rukna है, और वह गलत chuka.

har loop को tiino chiz चाहिए: एक per-run budget (maximum iterations), एक stopping condition jo checkable है और model से delegate नहीं की गई है, और एक tarika loop के stuck होने को detect करने का (same action, same result, कोई progress नहीं).

MindFleet Academy Platform का सबसे instructive control decision एक capability है jo use ship नहीं करने का फ़ैसला किया: Tutor read-only है v1 में, precisely kyoki एक surfaced response को un-surfaced नहीं किया जा सकता। वह restraint is chapter का subject है।

[BRANCH: "kya aap ek asli example dikha sakte hain ek agent loop failure ka?"]
→ वैकल्पिक 2: examples

### woh ek jo important hai

> **एक गलत jawab को agle sentence में correct किया जा सकता है। एक गलत action ho chuki है — और वह loop jo use produce किया उसके wapas khushi से phir से chalne में.**

text और action के बीच का farak एक galti का है jo aap fix कर सकते ho और एक galti का है jo duniya badal chuki है। Strand F2 में is point तक की sab chiz text produce करने के baare में थी — use specify करना, structure करना, ground करना, उसकी retrieval measure करना। यह chapter text कब action ban jata है us moment के baare में है, और kyo us moment को एक alag discipline की ज़रूरत होती है।

### closing — lesson 9 se pehle kya sochna hai

तीनों सवाल:

1. read tool और write tool में क्या farak है? schema में inhe alag kyo treat करना चाहिए?
2. kyo "least privilege" एक schema decision है prompt decision नहीं? क्या farak है?
3. kyo idempotency key intent से derive होनी चाहिए attempt से नहीं? यह क्या rokti है?

lesson 9 से पहले — ReAct, multi-agent और M C P — यह सोचना है: pichhla lesson ne agent को एक एक tool दिया। jab aap use multiple tools देते ho और use chunne देते ho तो क्या होता है? jab aap use multiple agents देते ho jo ek-dusre से baat करते हैं तो क्या होता है? यह सवाल है jo Strand F2 के aakhiri lesson answer करता है।

---

## वैकल्पिक 1: analogy

> **trigger:** विद्यार्थी poochta है "tool call और message में क्या farak है? यह important kyo है?"
> **purpose:** एक phone call की analogy से text और action के बीच farak samjhao.
> **duration:** ~2 min

aise socho. imagine करें की aap एक customer service representative हैं जिसके पास एक script है।

jab aap script padhte ho — "Hello, thank you for calling, how can I help you?" — वह text है। aap गलत padh सकते ho, अपनी words पर stumble कर सकते ho, ya एक line bhool सकते ho. लेकिन इससे duniya कुछ नहीं badalti. customer abhi भी wait कर रहा है, problem abhi भी unresolved है, और aap phir से shuru कर सकते ho.

jab aap एक action लेते ho — "main abhi aap का refund process कर रहा hoon" — वह एक tool call है। aap duniya badal chuke ho. refund process ho रहा है। aap use un-process नहीं कर सकते। aap phir से shuru karke "process नहीं करना" नहीं kah सकते। action ho chuki है।

अब imagine करें की aap के manager ne aap को एक script दिया jo kehti "customer के issue को resolve करें." aap script padhte ho. aap अपने पास available tools देखते ho. aap के पास एक "process refund" button है। aap use press करते ho. refund process ho jata है। लेकिन script भी to kehti थी "issue resolve करें" — और कोई भी नहीं bola था की button एक baar press करने से kaam खत्म ho jayega. तो aap use phir press करते ho. और phir. chhah baar.

tools exactly wahi किया jo specify किया गया था। button वह किया jo use करना था। problem button नहीं था — problem यह था की कोई भी नहीं bata रहा था की कब ruke. एक message correct किया जा सकता है: "oh, main ne abhi कर दिया है, main dobara नहीं karunga." एक action नहीं: refund abhi chhah baar process ho chuki है।

यह है text और action के बीच का farak. text use dikhane से पहले check, block, और correct किया जा सकता है। action tab तक duniya badal chuki होती है jab aap use review कर सकते ho.

---

## वैकल्पिक 2: examples

> **trigger:** विद्यार्थी poochta है "क्या aap एक असली example dikha सकते हैं एक agent loop failure का?"]
> **purpose:** production में agent loop failures के concrete examples.
> **duration:** ~2 min

यह हैं तीनों agent loop failures production systems से।

**example 1: email flood.** एक sales platform ne एक agent deploy किया jo potential customers को follow-up emails draft और send करता था। agent को instructed किया गया "customer respond kare tab तक follow up करें." agent के पास "customer respond करता है" के बाद कुछ भी stopping condition नहीं था। kabhi respond नहीं करते वाले customers के लिए, agent har din follow-up emails send करता था — 30 emails 30 dino में। customers ne spam की complaint की, और company की email reputation damage हुई। fix था एक per-run budget (max 5 emails) और एक stopping condition jo model से delegate नहीं की गई थी ("5 attempts ya 14 dino के बाद ruk jao").

**example 2: data overwrite.** एक data management platform ne एक agent deploy किया jo customer records update करता था। agent के पास एक tool था `update_record(field, value)`. agent को instructed किया "customer का address current ensure करें." agent address field update करता था, लेकिन kyoki कोई भी नहीं bola था की update खत्म ho गया है, वह address phir से update करता था — kabhi थोड़ा alag formatting के साथ, change log में duplicate entries create करते हुए। एक month में, change log 1,000 customers के लिए 10,000 entries तक badh गई। fix था tool को `lookup_address(customer_id)` और `update_address(customer_id, address)` में split करना — pehla read-only है, doosra idempotent है (यह check करता है की address change हुआ है ya नहीं likhne से पहले).

**example 3: self-modifying agent.** एक DevOps platform ne एक agent deploy किया jo cloud infrastructure manage करता था। agent के पास deploy, rollback, और scale करने के tools the. agent को instructed किया "application correct scale पर chal रहा है ensure करें." agent scale up करता था, check करता था, phir से scale up करता था kyoki check propagate नहीं हुआ था, और aise ही — 10 की ज़रूरत के wajood 200 instances create किए। cost spike एक din में $40,000 ho गया jab तक कोई नहीं notice किया। fix था एक per-run budget (max 3 scaling actions), एक stopping condition jo actual instance count check करती थी expected count के bajaye, और एक approval gate har action के लिए jo cost 20% से ज़्यादा badhaye.

har तीनों में pattern है: **agent ne exactly waha किया jo use authorise किया गया था, लेकिन कोई भी नहीं bata रहा था की कब ruke, और tools repeat होने पर safe नहीं banaye गए the.** fix kabhi "better prompts" नहीं है — यह bounded loops, idempotent tools, least privilege, और stopping conditions हैं jo checkable हैं और model से delegate नहीं की गई हैं।

---

## branching points summary

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "tool call और message में क्या farak है? यह important kyo है?" | शुरुवात के बाद — "एक tool call एक action है, message नहीं" से पहले | alt 1: analogy |
| 2 | "क्या aap एक असली example dikha सकते हैं एक agent loop failure का?" | "bounded loops और stopping conditions" के बाद — "वह एक jo important है" से पहले | alt 2: examples |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | initial draft — adapted format: MAIN + analogy + examples | Arena Agent |
