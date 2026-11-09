---
title: FDE-F2.1.1 — Specifying the Task — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F2.1.1
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 1
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 3, Lesson 1
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.1.1_Specifying-the-Task.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F2.1.1: task ko specify karna

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F2, Unit 3, Lesson 1 — task ko specify karna padhati hai. Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्คริप्ट branching points परचालित होती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्คริप्ट

### शुरुवात — मॉडल ने वही किया जो आप ने कहा

यूज़ करें कि ek team ek feature ship kar rahi hai jo customer complaints के लिए reply draft करती है। prompt kahati hai: "is complaint पर एक helpful response लिखो। empathetic aur concise raho।"

demo में यह काम करता है। phir production में:

ek customer kahti hai "is mahine tiha delay ho gaya।"模特 warm apology aur 10% discount ka offer deta hai। jo chahiye tha ek apology aur ek escalation। ek customer kahti hai "aapka driver rude tha।"模特 ek sympathetic note delivery times par deta hai। jo chahiye tha ek acknowledgement aur ek callback। ek customer kahti hai "3 weeks ho gaye refund nahi mila।"模特 ek gracious thank-you patience ka deta hai। jo chahiye tha ek refund status aur ek date।

in sab outputs में कुछ भी wrong नहीं है, ठीक है।模特 ने वही किया jo prompt ne kaha tha। prompt ne helpful, empathetic aur concise manga, aurเขา punya produced text diya jo tino hai।उसने discount invent kiya kyoki discount helpful hota hai।उसने kabhi refund ka naam nahi liya kyoki koi bhi nahi bola tha ki refunds kare hain।

paardha yeh hai ki "model reliable nahi hai" nahi hai। paardha yeh hai ki **"be helpful" ek specification nahi hai** — ek aspiration hai, aur模特 iski har khaali jagah ko ek maqbool guess se bhar deta hai। jo bhi khaali jagah aap chhodte hain woh ek faisla hai jo aap ne us chiz ko diya hai jise uske liye responsible nahin tha.

[BRANCH: "specification ka matlab kya hai? iska prompt se kya farak hai?"]
→ वैकल्पिक 1: analogy

### ek task ek specification hai, wish nahi

prakriya mein, model-backed features chhah predictable jagah par fail hoti hain, aur har ek aise chiz se milta hai jo aap ne likha nahi tha:

**input boundary** —模特 malformed, khaali ya out-of-domain input ko bina bataye handle kar leta hai। aap ko likhana chahiye ki valid input kya hai, aur jab woh nahi hai tab kya karna hai।

**output shape** —模特 apna format, length aur structure chun leta hai। aap ko exact shape likhna chahiye, aur ki khaali result kaisa dikhta hai।

**decision authority** —模特 yeh faisla karta hai ki woh kya faisla kar sakta hai। aap ko likhna chahiye ki woh kya faisla kar sakta hai, kya escalate karna chahiye, kya refuse karna chahiye।

**failure behaviour** —模特 ek maqbool chiz invent karta hai। aap ko likhna chahiye ki jab woh comply nahi kar sakta tab kya karna hai।

har ek upar wala ek specification ka sawal hai, aur har ek ka jawab aap prompt likhne se pehle de sakte hain.

### adjectives constraints nahi hain

jab ek prompt inconsisten output deta hai, toh pehla reaction adjectives jodna hai — be more precise, be accurate, do not hallucinate। yeh kuch nahi karta, kyoki adjectives constraints nahi hain।模特 "be accurate" ko pura karne ka koi tarika nahi hai siwaye zyada confident banane ke liye.

```text
Wish:      "is case ko accurate aur concise summarise karo।"
Spec:      "3 bullet points do। har ek verb se shuru ho। har ek batae ki woh case ke kon se field se aaya hai। agar case mein koi findings nahi hain, toh 3 bullets mein 'no findings recorded' dohrao aur kuch nahi।"
```

doosra version checkable hai। aap bullets ginti hain, verbs check kar sakte hain, confirm kar sakte hain ki citations asal fields ka naam leti hain, aur khaali case ko detect kar sakte hain। pehla version bilkul checkable nahi hai — matlab woh testable nahi hai, matlab maintainable nahi hai.

**ek specification woh hai jo aap test kar sakte hain। baaki sab ek hope hai jo sahi punctuation के साथ।**

### saat specification fields

saat fields। yaad karne ki koi framework nahi — ek checklist hai taaki kuch bhi chhodne ko na chore —模特 se invent nahi karna pade.

**1. task statement** — ek sentence, ek verb। "ek customer complaint aur uske case record de, uske reply ka ek skeleton banao jismein: ek acknowledgement, current status, aur next action ho।" agar aap ko "aur bhi" chahiye, toh aap ke do tasks hain aur unhe alag alag specify karna chahiye.

**2. input contract** — kya aata hai, aur kya aane nahi hai। required fields, optional fields, domain limits, size limits। last one hai jahan systems chupke se toot jati hain — truncation se overflow input apne aap ko jo bhi half drop hua uske jawab模特 confidently deta hai.

**3. output contract** — shape, sentiment nahi। format, length (ek ginti ke roop mein, adjective nahi), required elements, khaali result, forbidden elements। tone tab ek enforceable constraint ban jati hai ek hope nahi.

**4. decision authority** — woh kya faisla kar sakta hai, kya escalate karna chahiye, kya refuse karna chahiye। bina is field ke, system woh faisla karega jo aap ne authorize nahi kiya — burai se nahi, kyoki koi bhi nahi bola tha ki woh faisle aap ke the.

**5. grounding requirement** — kisi source se। "jab tak diya gaya case record se answer do। agar record mein information nahi hai, toh 'not recorded in the case' bolo aur ruk jao।" woh single sentence ek system mein difference hai jo abstain karta hai aur ek system jo khaali jagah ko ek maqbool invention se bhar deta hai.

**6. failure behaviour** — naam diya gaya, implied nahi। har failure class ke liye, required response likho: missing required input, input out of scope, context insufficient, conflicting constraints.

**7. success criteria** — ek achha output kaisa dikhta hai, measure karke। "accurate aur helpful" nahi। kuch aisa jise koi anjaan bhi score kar sake। yeh aap ke evaluation set banegi Strand F4 mein.

### determinism ek specification ki property hai

ek useful mental model:模特 ek function hai prompt se outputs ki distribution tak। aap wish karke us function ko deterministic nahi bana sakte। aap constraints jodke distribution ko narrow karte hain, jab tak bacha hua variance acceptable ya detectable ho.

agar aap nahi bata sakte ki kya count hoga ek galat jawab ka, toh aap ne task specify nahi kiya — aap ne ek mood bataya hai.

### specification prompt se pehle aati hai

specification ek document hai ki system kya karna chahiye, jo team ka jo bhi requirements ka form hai usme likha gaya hai। prompt iske ek implementation hai.

jab spec sirf prompt string ke andar rahti hai, toh teeno chiz hoti hain: iske koi bina prompt syntax padhe review nahi kar sakta, iske model se alag test nahi kiya ja sakta, aur yeh chupke se badal jati hai jab koi "wording improve" karta hai.

[BRANCH: "kya aap ek asli example dikha sakte hain ek specification failure ka?"]
→ वैकल्पिक 2: examples

### jab task specify nahi ho sakti

chapter ke aakhir mein honesty confidence se zyada value rakhti hai.

kuch tasks genuinely open-ended hain। "is onboarding flow ko improve karne ke teeno tarike suggest karo" ka koi closed output contract nahi hai, aur force karne se dull compliance milti hai। open-ended kaam ke liye, specification output shape se process aur constraints tak shift hoti hai.

uncertainty ek specification failure nahi hai — silence hai। ek spec jo kehti hai "hum nahi jaante ki模特 multi-issue tickets kare handle karegi; record karo aur escalate karo" ek valid specification hai। ismein ek input contract, ek output contract, aur ek failure behaviour hai। yeh unknown hone mein honest hai aur unknown ko observable banati hai.

failure mode uncertainty nahi hai. yeh ek specification hai jo pretend karti hai ki uncertainty exist nahi karta, isliye kuch measure nahi karta aur koi nahi sikhta asal behavior tab jabki koi customer kar raha hai.

### woh ek jo important hai

> **ek specification woh hai jo aap test kar sakte hain. baaki sab ek hope hai sahi punctuation के साथ.**

aap ka validator lab mein extra credit item nahi hai — yeh proof hai ki specification asli hai. agar aap ek function nahi likh sakte jo ek bura output fail karta hai, toh aap ne task specify nahi kiya; aap ne ek feeling batayi hai aur模特 se uske saath share karne ko kaha hai.

### closing — lesson 2 se pehle kya sochna hai

teeno sawal:

1. un chhah gaps ka naam batao jo model-backed features hamesha fail hoti hain. ek kon sa hardest hai close karna?
2. wish aur specification mein kya farak hai? ek example do.
3. kyo khaali case sabse commonly omitted field hai ek output contract mein?

lesson 2 se pehle — examples aur context — yeh sochna hai: ek specification batati hai ki output par kya true hona chahiye। examples woh dikhati hain. agla chapter hai woh examples deliberately chunne ka baare mein na ki umeed karte raho ki aap ne jo pehle teeno soche woh representative hain.

---

## वैकल्पिक 1: analogy

> **trigger:** विद्यार्थी poochta hai "specification ka matlab kya hai? iska prompt se kya farak hai?"
> **purpose:** ek building ki analogy se specification aur prompt ke beech farak samjhao.
> **duration:** ~2 min

aise socho. ek specification hai architectural blueprint. ek prompt hai contractor ka instructions construction crew ke liye.

blueprint kahati hai: "yeh building mein teeno floors hain, ek reinforced foundation hai, fire-rated walls hain, aur har floor par ek exit hai।" yeh ek specification hai. checkable hai. ek inspector walk karke har item verify kar sakta hai.

contractor ka instructions kahati hai: "ek achha building banao. sturdy banao. wiring mein careful raho।" yeh ek prompt hai. ismein achhe intentions hain, lekin koi bhi testable nahi hai. crew "nice" aur "sturdy" ko us din jo bhi reasonable lagega us tarah interpret karegi.

ab yeh critical difference hai. agar blueprint kahati hai "teeno floors" aur building mein chaar hain, toh inspector immediately flag karta hai. agar prompt kahati hai "sturdy banao" aur building ka foundation crack hai, toh koi bhi notice nahi karta tab tak jab tak woh collapse nahi ho jati — kyoki "sturdy" kabhi define nahi hua tha koi check karne wale ke liye.

ek specification ko koi bhi review kar sakta hai — aap ko architectural notation padhe ki zaroorat nahi hai building mein teeno floors hai yeh check karne ke liye. ek prompt ko sirf woh review kar sakta hai jo prompt syntax padhta hai, aur yeh chupke se badal jati hai jab koi "wording improve" karta hai.

specification prompt se pehle aati hai. aap pehle blueprint likhte hain, approve hoti hai, phir contractor usse build karta hai. aap crew ko blank page dediye aur nahi kehte "koi achhi chiz banao".

---

## वैकल्पिक 2: examples

> **trigger:** विद्यार्थी poochta hai "kya aap ek asli example dikha sakte hain ek specification failure ka?"
> **purpose:** production AI systems mein specification failures ke concrete examples.
> **duration:** ~2 min

yeh hain teeno asli specification failures production AI systems mein.

**example 1: discount inventor.** ek fintech company ne ek chatbot banaya customer complaints ka reply karne ke liye. prompt kahati thi "ek helpful, empathetic response likhna।" jab ek customer ne delayed refund ki complaint ki, toh chatbot ne next transaction par 15% discount diya. kyo? kyoki "helpful" undefined tha।模特 khaali jagah bhar di ek sabse common helpful action se jo usne training data mein dekhi thi: discount offer karna. company ne specify nahi kiya tha ki chatbot kabhi discount offer nahi karna chahiye, ya ki woh sirf refund status discuss karegi. teeno weeks tak, customers ko refund complaints ke liye discount offers milte rahe, aur finance team ne pattern notice kiya jab unhe ek unusual spike discount redemptions mein dikhi.

**example 2: medical advisor.** ek healthcare platform ne AI assistant deploy kiya patients ko apne symptoms samjhaane ke liye. prompt kahati thi "patient ke sawal ka accurate aur compassionate jawab do।" ek patient poochta hai "mera headache brain tumor ki sign hai?"模特 helpful aur accurate banne ki koshish karta hai, brain tumor symptoms ki detail discuss karta hai — kyoki koi bhi nahi bola tha ki medical advice refuse karni hai. platform ne specify nahi kiya tha ek decision authority field jo kehti "medical diagnosis requests must refuse karni hai।"模特 ek faisla kiya jo use kabhi authorize nahi kiya tha, aur platform ko regulatory investigation ka saamna karna pada.

**example 3: silent fabrication.** ek legal tech company ne ek tool banaya court filings ka summary banane wala. prompt kahati thi "is filing ko concise summarise karo।" jab filing incomplete thi ya missing sections the, toh模特 uske jo tha uska summarise kiya aur missing parts ke liye plausible content bhar diya. prompt mein koi grounding requirement nahi thi — koi instruction nahi tha jo kehti "sirf filing mein jo hai uska summarise karo; agar section missing hai toh batao." un lawyers ne jin pe summary ke aadhar par bharosa kiya unhe fabricated content mila jo authoritative dikhta tha. failure ka discovery hua jab ek lawyer ne summary ko original filing ke saath compare kiya aur significant discrepancies paye.

har teeno mein pattern hai: **模特兒 khaali jagah bhar di ek maqbool guess se, kyoki khaali jagah kabhi specification mein close nahi hui thi।** fix hamesha wahi hai — har case mein likh do ki模特兒 kya kare, ek aise form mein jo test ho sake. "helpful bano" ek hope hai. "kabhi discount offer nahi karna; sirf refund status discuss karna; agar information missing hai toh 'not recorded' bolna" ek specification hai.

---

## branching points summary

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "specification ka matlab kya hai? iska prompt se kya farak hai?" | शुरुवात ke baad — "ek task ek specification hai, wish nahi" se pehle | alt 1: analogy |
| 2 | "kya aap ek asli example dikha sakte hain ek specification failure ka?" | "saat specification fields" ke baad — "jab task specify nahi ho sakti" se pehle | alt 2: examples |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | initial draft — adapted format: MAIN + analogy + examples | Arena Agent |
