---
title: FDE-F2.3.2 — Tools, Loops and Control — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F2.3.2
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 8
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 5, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.3.2_Tools-Loops-and-Control.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F2.3.2: tools, loops aur control

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F2, Unit 5, Lesson 2 — tools, loops aur control ko padhati hai. Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्คริप्ट branching points पर चलायी जाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्क्रिप्ट

### शुरुवात — woh kiya jo aap ne authorise kiya

ek support agent ke paas tiino tools di gayi hain: ek customer ko lookup karna, refund eligibility check karna, aur refund issue karna. use instructed kiya gaya hai "customer ke issue ko resolve karo."

ek customer likhta hai: "mujhe abhi tak mere refund nahi mila jo chhah weeks pehle ka tha."

agent customer ko lookup karta hai. eligibility check karta hai — refund eligible hai. issue karta hai. phir, kyoki instruction tha issue resolve karna aur koi bhi nahi bola tha ki issue ab resolve ho gaya hai, woh phir se check karta hai. abhi bhi eligible hai — eligibility check ek status read karta hai jo downstream abhi tak update nahi hua hai. woh phir issue karta hai.

chhah calls. chhah refunds. tools exactly wahi kiya jo specify kiya gaya tha. loop ke paas koi stopping condition nahi tha, eligibility check idempotent nahi tha issuance ke respect mein, aur system mein koi bhi nahi authorise tha ki job khatam ho gaya hai.

[BRANCH: "tool call aur message mein kya farak hai? yeh important kyo hai?"]
→ वैकल्पिक 1: analogy

### ek tool call ek action hai, message nahi

Strand F2 mein ab tak ki sabhi chiz text produce karti hai, aur text check, block, aur correct kiya ja sakta hai use dikhane se pehle. ek action tab tak duniya badal chuki hoti hai jab aap use review kar sakte ho. aap refund ko un-issue nahi kar sakte. aap email ko un-send nahi kar sakte. aap record ko un-delete nahi kar sakte.

ek tool definition documentation nahi hai模特兒 ke liye. yeh ek capability grant hai, schema mein express kiya gaya hai. jo aap describe karte ho, woh system kar sakti hai; jo aap omit karte ho, woh nahi.

```python
@tool
def lookup_customer(customer_id: str) -> Customer:
    """Read-only. Returns the customer record."""

@tool
def issue_refund(order_id: str, amount_minor: int, idempotency_key: str) -> Refund:
    """Irreversible. Issues a refund; requires an idempotency key."""
```

tiino properties in tiino tools ko distinguish karti hain, aur yeh schema mein visible honi chahiye na ki prose mein dafan:

**reversibility.** `lookup_customer` reversible hai — yeh duniya par koi effect nahi dalti. `issue_refund` irreversible hai — issue hote hi use undo nahi kiya ja sakta.

**idempotency.** `lookup_customer` naturally safe hai repeat karne ke liye. `issue_refund` caller-supplied idempotency key mangta hai — key ke bina repeat karne se doosra refund create hota hai.

**authority.** `lookup_customer` kisi bhi tarike se call kiya ja sakta hai. `issue_refund` approval mang sakti hai — ek insaan sign off karna chahiye refund issue hone se pehle.

agar yeh properties declare nahi ki jaati, toh yeh enforce nahi hoti — aur模特兒 ke paas read aur refund ke beech koi farak treat karne ka koi tarika nahi hai, kyoki uski perspective se yeh dono sirf functions hain jo woh call kar sakta hai.

### least privilege ek schema decision hai

agent par sabse effective control ek guardrail prompt nahi hai. yeh use tool nahi dena hai.

har ek capability aap grant karte ho woh chiz hone wale zyadatar chizo ke space badhata hai, aur cost monitor, approval design, aur incident response mein paya jaata hai. toh sawal hai nahi "kya useful ho sakta hai" lekin "kya hai woh chhoti se actions ka set jo ise banaane ke liye worth karta hai."

har action ke ek tool, action ki authority ke saath joda. `update_order(status, refund, note)` nahi — kyoki woh single tool agent ko refund chunne deti hai, aur aap "chiz dhundna" grant nahi kar sakte bina "refund issue" grant kiye.

### idempotency: discipline wahi aata hai

F1.2.2 ne establish kiya ki idempotency key ke bina POST ko retry karna ek duplicate create kar sakta hai. ek agent loop mein, retries exceptional nahi hain — yeh normal mode of operation hai, kyoki loop ki poori structure hai attempt, observe, phir se decide karna.

toh idempotency requirement yahan zyada strong hai: har irreversible tool ek key mangta hai, aur key run ke intent se derive hoti hai, attempt se nahi. ek key attempt se derive hui — har call par ek fresh UUID — kuch protect nahi karti. ek key intent se derive hui — run identifier aur action ke target aur parameters — ka matlab hai ki doosra attempt same intent ke roop mein recognize hota hai aur original result return karta hai.

### bounded loops aur stopping conditions

chhah-refund failure hua kyoki loop ke paas "task complete" ke baad kuch bhi stopping condition nahi tha. agent ne socha ki kab rukna hai, aur woh galat chuka.

har loop ko tiino chiz chahiye: ek per-run budget (maximum iterations), ek stopping condition jo checkable hai aur model se delegate nahi ki gayi hai, aur ek tarika loop ke stuck hone ko detect karne ka (same action, same result, koi progress nahi).

MindFleet Academy Platform ka sabse instructive control decision ek capability hai jo use ship nahi karne ka faisla kiya: Tutor read-only hai v1 mein, precisely kyoki ek surfaced response ko un-surfaced nahi kiya ja sakta. woh restraint is chapter ka subject hai.

[BRANCH: "kya aap ek asli example dikha sakte hain ek agent loop failure ka?"]
→ वैकल्पिक 2: examples

### woh ek jo important hai

> **ek galat jawab ko agle sentence mein correct kiya ja sakta hai. ek galat action ho chuki hai — aur woh loop jo use produce kiya uske wapas khushi se phir se chalne mein.**

text aur action ke beech ka farak ek galti ka hai jo aap fix kar sakte ho aur ek galti ka hai jo duniya badal chuki hai. Strand F2 mein is point tak ki sab chiz text produce karne ke baare mein thi — use specify karna, structure karna, ground karna, uski retrieval measure karna. yeh chapter text kab action ban jata hai us moment ke baare mein hai, aur kyo us moment ko ek alag discipline ki zaroorat hoti hai.

### closing — lesson 9 se pehle kya sochna hai

teeno sawal:

1. read tool aur write tool mein kya farak hai? schema mein inhe alag kyo treat karna chahiye?
2. kyo "least privilege" ek schema decision hai prompt decision nahi? kya farak hai?
3. kyo idempotency key intent se derive honi chahiye attempt se nahi? yeh kya rokti hai?

lesson 9 se pehle — ReAct, multi-agent aur MCP — yeh sochna hai: pichhla lesson ne agent ko ek ek tool diya. jab aap use multiple tools dete ho aur use chunne dete ho toh kya hota hai? jab aap use multiple agents dete ho jo ek-dusre se baat karte hain toh kya hota hai? yeh sawal hai jo Strand F2 ke aakhiri lesson answer karta hai.

---

## वैकल्पिक 1: analogy

> **trigger:** विद्यार्थी poochta hai "tool call aur message mein kya farak hai? yeh important kyo hai?"
> **purpose:** ek phone call ki analogy se text aur action ke beech farak samjhao.
> **duration:** ~2 min

aise socho. imagine karo ki aap ek customer service representative hain jiske paas ek script hai.

jab aap script padhte ho — "Hello, thank you for calling, how can I help you?" — woh text hai. aap galat padh sakte ho, apni words par stumble kar sakte ho, ya ek line bhool sakte ho. Lekin isse duniya kuch nahi badalti. customer abhi bhi wait kar raha hai, problem abhi bhi unresolved hai, aur aap phir se shuru kar sakte ho.

jab aap ek action lete ho — "main abhi aap ka refund process kar raha hoon" — woh ek tool call hai. aap duniya badal chuke ho. refund process ho raha hai. aap use un-process nahi kar sakte. aap phir se shuru karke "process nahi karna" nahi kah sakte. action ho chuki hai.

ab imagine karo ki aap ke manager ne aap ko ek script diya jo kehti "customer ke issue ko resolve karo." aap script padhte ho. aap apne paas available tools dekhte ho. aap ke paas ek "process refund" button hai. aap use press karte ho. refund process ho jata hai. Lekin script bhi to kehti thi "issue resolve karo" — aur koi bhi nahi bola tha ki button ek baar press karne se kaam khatam ho jayega. toh aap use phir press karte ho. Aur phir. chhah baar.

tools exactly wahi kiya jo specify kiya gaya tha. button woh kiya jo use karna tha. problem button nahi tha — problem yeh tha ki koi bhi nahi bata raha tha ki kab ruke. ek message correct kiya ja sakta hai: "oh, main ne abhi kar diya hai, main dobara nahi karunga." ek action nahi: refund abhi chhah baar process ho chuki hai.

yeh hai text aur action ke beech ka farak. text use dikhane se pehle check, block, aur correct kiya ja sakta hai. action tab tak duniya badal chuki hoti hai jab aap use review kar sakte ho.

---

## वैकल्पिक 2: examples

> **trigger:** विद्यार्थी poochta hai "kya aap ek asli example dikha sakte hain ek agent loop failure ka?"]
> **purpose:** production mein agent loop failures ke concrete examples.
> **duration:** ~2 min

yeh hain teeno agent loop failures production systems se.

**example 1: email flood.** ek sales platform ne ek agent deploy kiya jo potential customers ko follow-up emails draft aur send karta tha. agent ko instructed kiya gaya "customer respond kare tab tak follow up karo." agent ke paas "customer respond karta hai" ke baad kuch bhi stopping condition nahi tha. kabhi respond nahi karte wale customers ke liye, agent har din follow-up emails send karta tha — 30 emails 30 dino mein. customers ne spam ki complaint ki, aur company ki email reputation damage hui. fix tha ek per-run budget (max 5 emails) aur ek stopping condition jo model se delegate nahi ki gayi thi ("5 attempts ya 14 dino ke baad ruk jao").

**example 2: data overwrite.** ek data management platform ne ek agent deploy kiya jo customer records update karta tha. agent ke paas ek tool tha `update_record(field, value)`. agent ko instructed kiya "customer ka address current ensure karo." agent address field update karta tha, lekin kyoki koi bhi nahi bola tha ki update khatam ho gaya hai, woh address phir se update karta tha — kabhi thoda alag formatting ke saath, change log mein duplicate entries create karte hue. ek month mein, change log 1,000 customers ke liye 10,000 entries tak badh gayi. fix tha tool ko `lookup_address(customer_id)` aur `update_address(customer_id, address)` mein split karna — pehla read-only hai, doosra idempotent hai (yeh check karta hai ki address change hua hai ya nahi likhne se pehle).

**example 3: self-modifying agent.** ek DevOps platform ne ek agent deploy kiya jo cloud infrastructure manage karta tha. agent ke paas deploy, rollback, aur scale karne ke tools the. agent ko instructed kiya "application correct scale par chal raha hai ensure karo." agent scale up karta tha, check karta tha, phir se scale up karta tha kyoki check propagate nahi hua tha, aur aise hi — 10 ki zaroorat ke wajood 200 instances create kiye. cost spike ek din mein $40,000 ho gaya jab tak koi nahi notice kiya. fix tha ek per-run budget (max 3 scaling actions), ek stopping condition jo actual instance count check karti thi expected count ke bajaye, aur ek approval gate har action ke liye jo cost 20% se zyada badhaye.

har teeno mein pattern hai: **agent ne exactly waha kiya jo use authorise kiya gaya tha, lekin koi bhi nahi bata raha tha ki kab ruke, aur tools repeat hone par safe nahi banaye gaye the.** fix kabhi "better prompts" nahi hai — yeh bounded loops, idempotent tools, least privilege, aur stopping conditions hain jo checkable hain aur model se delegate nahi ki gayi hain.

---

## branching points summary

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "tool call aur message mein kya farak hai? yeh important kyo hai?" | शुरुवात ke baad — "ek tool call ek action hai, message nahi" se pehle | alt 1: analogy |
| 2 | "kya aap ek asli example dikha sakte hain ek agent loop failure ka?" | "bounded loops aur stopping conditions" ke baad — "woh ek jo important hai" se pehle | alt 2: examples |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | initial draft — adapted format: MAIN + analogy + examples | Arena Agent |
