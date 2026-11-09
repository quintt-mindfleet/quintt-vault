---
title: FDE-F2.1.2 — Examples and Context — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F2.1.2
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 2
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 3, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.1.2_Examples-and-Context.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F2.1.2: उदाहरण aur context

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F2, Unit 3, Lesson 2 — उदाहरण aur context ko padhati hai. Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्คริप्ट branching points पर चलायी जाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्คริप्ट

### शुरुवात — teeno examples jo aap jaldi mein chun rahe ho

यूज़ करें कि ek team product-feedback tickets ka ek classifier bana rahi hai. Woh pichhle lesson ki specification likh rahi hai — saaf, saat fields, closed vocabulary. Phir woh examples jodi hai, kyoki examples accuracy badhati hain. Woh teeno chun rahe hain yaad se, us week ki inbox se:

"App crashes on launch after the update" → bug. "Please add dark mode" → feature_request. "Charged twice for the same order" → billing.

yeh kaam karta hai. unki spot check par accuracy high hai. teeno weeks baad, complaints aati hain. "The export button does nothing on Safari" —模特兒 feature_request kahti hai. Woh bug hona chahiye. "Why is there no dark mode on mobile?" —模特兒 feature_request kahti hai. Woh question hona chahiye. "Invoice for March never arrived" —模特兒 billing kahti hai. Woh question hona chahiye.

doosre example par nazar do. Yeh模特兒 yeh sikhaya ki ek request jo request ki shape mein hai woh ek request hai — jab woh question ho us shape mein bhi. Aur teeno examples mein koi bhi chiz question aur request ke beech farak nahi dikhati, kyoki team ne woh examples chune jo categories ko confirm karte the na ki unhe alag karte.

set chhota nahi tha. Woh unrepresentative tha, aur ek specific direction mein unrepresentative tha: har example saaf, single-issue, aur unambiguous tha. asal tickets nahi hain.

[BRANCH: "unrepresentative ka matlab kya hai? aap kaise jaanate hain ki aap ke examples biased hain?"]
→ वैकल्पिक 1: analogy

### ek example asal mein kya sikhaati hai

jab aap ek demonstration supply karte hain,模特兒 isse sabse kuch sikhta hai — sirf woh input-to-label mapping nahi jo aap ne intend kiya.

aap ne category sikhaane ka intend kiya. example ne typical input ki length bhi sikhaaya — "hamare sab tickets do lines ke hain।" aap ne vocabulary sikhaane ka intend kiya. example ne tone bhi sikhaaya — "hamesha formal।" aap ne mapping sikhaane ka intend kiya. example ne output format bhi sikhaaya, including kisi bhi incidental phrasing. Aur aap ne task sikhaane ka intend kiya. example ne inputs ki distribution bhi sikhaaya — ki ek normal ticket kaisa dikhta hai.

woh last one sabse dangerous hai. agar har example chhota hai, toh模特兒 long inputs ko achhe se nahi handle karega aur woh aap se nahi bataega. agar har example अंग्रेज़ी में hai, toh ek Hindi ticket out-of-distribution hai aur woh bhi behaviour milega jo out-of-distribution produce karta hai.

ek example set模特兒 yeh sikhaata hai ki "normal" kya hai. agar aap ki set production ki representative nahi hai, toh aap ne use galat normal sikha hai.

### representation quantity se better hai

intuitive fix hai zyada examples. Yeh help karta hai, lekin sirf agar additions bias kam karte hain confirm karte nahi. behtar billing tickets twenty hian se模特 yeh nahi sikhata ki ek ambiguous ticket kaisa hota hai; yeh sikhaata hai ki ambiguity hota hi nahi hai.

useful axis hai decision boundary ka coverage, count nahi. paanch categories of example:

**typical** — normal case aur vocabulary established karti hai. **boundary** — woh jodi jo exactly ek respect mein differ karti hai; yeh jagah模特兒 rule sikhta hai, surface nahi. **negative** — ek input jo category A ki like karta hai lekin B hai, kisi ek specific feature ke karan. **edge** — khaali, malformed, multi-issue, galat bhasha, adversarial. **abstain** — woh input jismein sahi output "cannot determine" hai.

boundary pairs typical examples se zyada kaam karti hain per token spent. agar aap sirf chhah demonstration afford kar sakte hain, toh do ko boundary pair banao.

### negative examples woh hain jo log skip karte hain

ek positive example kahti hai "yeh ek bug hai।" ek negative example kahti hai "yeh bug nahi hai, jabki yeh ek resembles karta hai।"

```text
Positive: "Button does nothing on click" → bug
Negative: "Button does nothing on click — please make it open the report
           in a new tab instead" → feature_request
```

doosra ek discriminating feature lekar aata hai — ek explicit request different behaviour ki — jo pehla express nahi kar sakta. negatives ke bina,模特兒 surface form se generalise karta hai, kyoki surface form hi woh hai jo use dikhaya gaya hai.

[BRANCH: "kya aap ek asli example dikha sakte hain bad examples se production failure ka?"]
→ वैकल्पिक 2: examples

### ordering aur recency effects

models position effects dikhaati hain. prompt ke aakhiri demonstrations zyada weigh karte hain, aur example set mein label distributions predictions mein leak hoti hain — ek set jo 70% bug hai, woh predictions ko bug toward bias karti hai bina content ki parwaah.

teeno practical rules. examples mein class distribution balance karo, ya ek prior accept karo jo aap ne intend nahi kiya. order sensitivity test karo apne examples ko shuffle karke aur evaluation re-run karke — agar accuracy materially move karti hai, toh aap ki set koi aur chiz sikha rahi hai rule nahi. agar aap ko ek position chunna hai toh sabse instructive example ko last rakho, sabse common nahi.

aur inference time par examples ko shuffle nahi karna chahiye robustness ki umeed mein. random ordering ka matlab non-reproducible behaviour hai, aur ek test suite jo reproduce nahi ho sakti woh aap ko protect nahi kar sakti.

### context budget aur middle

har example aur context ka token ek hi window ke liye compete karta hai. jab window overflow ho jati hai, kuch truncate ho jata hai — aur truncation aksar caller ko invisible rehti hai.

teeno consequences: cost prompt tokens par scale karta hai har call forever. latency badhta hai, aur user time-to-first-token mahsoos karta hai. Aur quality context zyada karne se monotonically nahi badhti — yeh bigad bhi sakta hai.

woh last point counter-intuitive hai aur well documented hai. models long context mein unevenly attend karti hain. ek long prompt ke shuru aur aakhir mein information zyada reliably use hoti hai middle ki information se. yeh effect ek chhota calibration error nahi hai — retrieval-style tasks par yeh correct aur incorrect answer ke beech farak ho sakta hai.

engineering implication direct hai: placement aap ke design ka hissa hai, assembly order ka accident nahi.

### woh ek jo important hai

> **ek example set模特兒 yeh sikhaata hai ki "normal" kya hai. agar aap ki set production ki representative nahi hai, toh aap ne use galat normal sikha hai.**

examples aap supply karte hain ek specification hai demonstration mein likha hua. aap ki set woh curriculum hai jo aap ne intend nahi kiya tha. examples chuna ek afterthought nahi hai — yeh ek specification ka faisla hai, aur yeh wahi discipline deserve karti hai jo aap ne pichhle lesson ke saat specification fields par apply kiya tha.

### closing — lesson 3 se pehle kya sochna hai

teeno sawal:

1. woh paanch categories of example ka naam batao jo apne jagah earn karti hain. kon sa sabse zyada skip kiya jaata hai?
2. kyo ek example set模特兒 aap intended input-to-label mapping se zyada sikhaati hai?
3. more examples aur better examples mein kya farak hai? kab quantity help nahi karta?

lesson 3 se pehle — structured outputs aur rationale — yeh sochna hai: ek specification batati hai ki output par kya true hona chahiye. examples woh dikhati hain. lekin agar output machine-checkable hona chahiye, sirf readable nahi? yeh sawal hai jo agla lesson answer karta hai.

---

## वैकल्पिक 1: analogy

> **trigger:** विद्यार्थी poochta hai "unrepresentative ka matlab kya hai? aap kaise jaanate hain ki aap ke examples biased hain?"
> **purpose:** training data ki analogy se example bias samjhao.
> **duration:** ~2 min

aise socho. imagine karo ki aap kisi ko fruits identify karna sikhaoge pictures dikha ke. aap teeno pictures dikhaoge: ek lal apple, ek hare apple, aur phir ek lal apple. woh shaqs yeh sikhta hai ki fruits round, lal ya hare hote hain, aur apple ke aas-paas ke size ke hote hain.

ab aap use ek banana dikhaoge. Woh use fruit kah sakta hai — woh extended hai, pila hai, aur sahi size hai. Lekin woh use apple bhi kah sakta hai, kyoki jo bhi aap ne sikhaaya woh kahta hai ki fruits round aur lal ya hare hote hain. unhe galat "normal" sikha diya gaya hai.

aap ki example set unrepresentative thi — usme koi bhi extended fruit, koi pila fruit, ya koi aisa fruit jo roughly spherical nahi hai woh nahi tha. woh shaqs "fruit" ki ek definition sikha jiska matlab asli definition se narrower tha, aur woh us narrow definition ko har chiz par apply karega jo woh dekhega.

ab imagine karo ki aap ho सर्vivor modeller. aap ke examples is task par aap ke training data hain. agar har example chhota, saaf, aur unambiguous hai, toh aap ne sikha hai ki "normal" ka matlab chhota, saaf, aur unambiguous hai. jab ek long, messy, ambiguous input aata hai, toh aap ke paas use handle karne ka koi framework nahi hai — toh aap guess karta hai closest "normal" ko dekhke jo aap ne dekha hai, jo saaf examples hain. Aur aap ke guess confidently wrong hoga, kyoki aap ki training mein koi bhi chiz nahi thi jo batayi ki asal inputs messy hain.

fix zyada apples nahi hai. Yeh banana, watermelon, kiwi hai, aur ek aisa fruit jo sada aur identify karne mein tough hai. decision boundary ka coverage — count nahi — yeh hai jo ek example set useful banata hai.

---

## वैकल्पिक 2: examples

> **trigger:** विद्यार्थी poochta hai "kya aap ek asli example dikha sakte hain bad examples se production failure ka?"
> **purpose:** example bias se production failures ke concrete examples.
> **duration:** ~2 min

yeh hain teeno asli failures jo unrepresentative example sets se hue.

**example 1: language bias.** ek customer support platform ne ek chatbot deploy kiya jo incoming messages ko categories mein classify karta tha: billing, technical, complaint, aur general. team ne examples अंग्रेज़ी mein likhe — sab. chatbot ko India mein deploy kiya gaya, jahan bahut se customers Hindi aur Tamil mein likhte the. chatbot ne Hindi messages "general" classify kiya kyoki use Hindi apne examples mein kabhi nahi dikhi. doo mahine tak, Hindi-bolne wale customers ki billing complaints general queues mein route hui billing mein nahi, aur billing team kabhi nahi dekhi unhe. fix zyada English examples nahi tha — woh tha Hindi aur Tamil examples set mein jodna.

**example 2: format bias.** ek document classification system ne legal documents ko types mein classify kiya: contract, agreement, policy, aur procedure. team ne examples formal, structured legal language mein likhe — "This Agreement is entered into as of the Effective Date." system formal documents par achhe se kaam karta tha. Lekin jab use informal internal memos mili — "Quick reminder about the new holiday schedule" — toh use "policy" classify kiya kyoki yeh chhota the aur "policy" lafz kabhi-kabhi use hua tha. team ne kabhi bhi模特 informal document nahi dikha tha, toh use informal format ka koi concept nahi tha. fix tha edge-case examples jodna: informal memos, emails, aur chat messages.

**example 3: single-issue bias.** ek ticket triage system ne customer support tickets classify kiya. team ne har example single-issue ticket likha: "App crashes on launch." "Please add dark mode." "Charged twice." system single-issue tickets par achhe se kaam karta tha. Lekin asal tickets aksar multi-issue hoti hain: "My app crashes AND I was charged twice." system inhe pehli category classify karta tha jo use recognize hui, doosre issue ko ignore karte hue. teeno weeks tak, multi-issue wale customers ka ek issue addressed hua aur doosra ignore hua. fix tha multi-issue examples jodna aur output contract mein specify karna ki unhe kaise handle karna hai — "sab categories return karo jo apply hoti hain, sirf pehli nahi."

har teeno mein pattern hai: **example set ne模特 ek definition sikha "normal" ki jo production reality se narrower thi.** fix hamesha wahi hai — bias ki dimension identify karo, aise examples jodte jo woh dimension cover karte hain, aur verify karo ek test set se jo production ko mirror karti hai. behtar examples twenty unambiguous examples help nahi karte agar woh sab ek hi bias share karte hain.

---

## branching points summary

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "unrepresentative ka matlab kya hai? aap kaise jaanate hain ki aap ke examples biased hain?" | शुरुवात ke baad — "ek example asal mein kya sikhaati hai" se pehle | alt 1: analogy |
| 2 | "kya aap ek asli example dikha sakte hain bad examples se production failure ka?" | "negative examples woh hain jo log skip karte hain" ke baad — "ordering aur recency effects" se pehle | alt 2: examples |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | initial draft — adapted format: MAIN + analogy + examples | Arena Agent |
