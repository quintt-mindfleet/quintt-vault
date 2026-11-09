---
title: FDE-F2.2.3 — Grounded Generation and Citations — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F2.2.3
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 6
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 4, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.2.3_Grounded-Generation-and-Citations.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F2.2.3: grounded generation aur citations

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F2, Unit 4, Lesson 3 — grounded generation aur citations ko padhati hai. Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्คริप्ट branching points पर चलायी जाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्क्रिप्ट

### शुरुवात — woh citation jo kahi aur point karti hai

ek student Tutor se poochta hai ki evaluation gate release ko block kyon karta hai. jawab aata hai: "evaluation gate release ko block karta hai kyoki system ka faithfulness score golden set par threshold se niche gir gaya. yeh platform documentation ke Section 3.2 ke consistent hai, jo faithfulness requirement describe karta hai."

citation present hai. yeh ek asal section ka naam leta hai. Aur woh section yeh nahi kehta jo jawab claim karta hai. Section 3.2 evaluation methodology describe karta hai. yeh nahi batata ki gate release ko block kyon karta hai. citation asli hai, claim fabricated hai, aur jawab unfalsifiable hai jab tak koi cited section jaakar nahi padhta — jo zyada tar callers nahi kareinge.

yeh chapter ka central problem hai: citation ek promise hai ki ek claim check ho sakta hai. zyada tar systems yeh promise formatting mein karti hain aur content mein break karti hain — jawab ek asli section cite karta hai, aur woh section yeh nahi kehta jo jawab claim karta hai.

[BRANCH: "'grounded' ka matlab kya hai? iska sirf cite karne se kya farak hai?"]
→ वैकल्पिक 1: analogy

### grounding: jawab retrieve kiye gaye text se aana chahiye

grounding yeh requirement hai ki ek generated answer retrieve kiye gaye context se derive ho, na ki model ke parametric memory se. agar retrieve kiye gaye chunks mein jawab hai, toh模特兒 use kare. agar nahi hai, toh模特兒 abstain kare.

yeh F2.1.1 se abstention contract hai, ab generation layer par apply hua. specification kahti thi "sirf diya gaya case record se answer do; agar record mein information nahi hai, toh 'not recorded' bolo aur ruk jao." ab hum puch rahe hain: generation actually yeh instruction follow karti hai?

grounding sirf citations ke baare mein nahi hai. yeh jawab ke content ke baare mein hai. ek jawab real chunks cite kar sakta hai aur phir bhi aise claims fabricate kar sakta hai jo woh chunks support nahi karte.模特兒 kah sakta hai "Section 3.2 ke according" aur phir woh content invent kar sakta hai jo Section 3.2 contain nahi karta.

### citation validity: promise checkable hona chahiye

citation useful hai sirf tab jab yeh verified ho sakta hai. citation ek real chunk par point karna chahiye, aur woh chunk actually claim ko contain karna chahiye jo kiya ja raha hai.

tiin failure modes:

**citation ek real chunk par point karti hai jo claim contain nahi karta.** jawab kehta hai "Section 3.2 ke according" lekin Section 3.2 kuch aur hi discuss karta hai. citation asli hai, claim fabricated hai.

**citation ek nonexistent chunk par point karti hai.** jawab "Section 9.4" cite karta hai lekin retrieved context mein koi Section 9.4 nahi hai.模特兒 jawab ko grounded dikhane ke liye ek citation invent karta hai.

**citation absent hai.** jawab koi citation ke bina claims banata hai.模特兒 retrieve kiye gaye context se nahi parametric memory se generate kar raha hai.

pehla failure sabse dangerous hai, kyoki citation asli lagti hai aur claim plausible sunai deti hai. yeh sirf tab detect hoti hai jab cited chunk ko claim ke against check kiya jata hai — jo bilkul woh hai jo ek evaluation set karna chahiye.

### abstention: jab context ke paas jawab nahi hai

jab retrieve kiye gaye context mein jawab nahi hai toh sahi behaviour guess karna nahi hai. yeh hai abstain karna — kehna "retrieved context mein X ke baare mein information nahi hai" aur ruk jaana.

abstention ek specified failure behaviour hai, bug nahi. yeh woh behaviour hai jo model ko khaali jagah ek plausible invention se bharne se rokti hai. MindFleet Academy Platform abstention ko ek required, enumerated behaviour ke roop mein treat karta hai named triggers ke saath: no relevant chunks retrieved, insufficient similarity, question out of corpus scope.

student ek well-formed abstention dekhta hai plausible invention ke bajaye. yeh farak cosmetic nahi hai — yeh difference hai ek system ke beech jo trustworthy hai aur ek system jo merely fluent hai.

### verification: aap kaise jaante hain ki yeh kaam kiya?

aap grounding verify nahi kar sakte jawab padhke. aap use verify kar sakte ho claim ko cited chunk ke against check karke.

MindFleet Academy Platform ka approach architectural hai: answers ek citation carry karni chahiye chapter title, chapter_id, aur section heading ka, retrieve kiye gaye chunk metadata se derive kiya gaya. citation jawab ki validity ka hissa hai, baad mein decoration add nahi. ek claim bina valid citation ke ungrounded treat kiya jaata hai.

yeh hai kyo F1.2.3 se evaluation gate kaam karta hai: yeh faithfulness check karta hai — ki generated answer retrieve kiye gaye context se support hota hai ya nahi — ek golden set of question-and-answer pairs ke against. ek candidate model jo faithfulness par 0.9 se niche score karta hai woh migrate nahi hota, cost ya speed advantage ke bina parwaah.

[BRANCH: "kya aap ek asli example dikha sakte hain ungrounded generation ka?"]
→ वैकल्पिक 2: examples

### woh ek jo important hai

> **citation ek promise hai ki claim check ho sakta hai. zyada tar systems yeh promise formatting mein karti hain aur content mein break karti hain — jawab ek asli section cite karta hai, aur woh section yeh nahi kehta jo jawab claim karta hai.**

grounding ek formatting ka concern nahi hai. yeh ek correctness ka concern hai. ek ungrounded answer sirf imprecise nahi hai — yeh unsupported hai, matlab agar retrieval basis supply nahi kiya toh prompt tuning ki koi bhi amount use fix nahi kar sakti. chapter ki discipline citation kiye gaye promise ko verify karne ki discipline hai.

### closing — lesson 7 se pehle kya sochna hai

teeno sawal:

1. citation aur grounding mein kya farak hai? aap ek ke bina doosre ko rakh sakte ho?
2. tiino citation failure modes ka naam batao. kon sa detect karna sabse hard hai?
3. kyo abstention ek specified behaviour hai bug nahi? yeh kya rokti hai?

lesson 7 se pehle — retrieval quality aur reranking — yeh sochna hai: grounding ensure karta hai ki jawab retrieve kiye gaye text se aata hai. lekin agar retrieval khud galat hai — agar galat chunks retrieve kiye gaye hain? yeh sawal hai jo agla lesson answer karta hai: aap kaise measure karte hain ki retrieval actually kaam kar rahi hai?

---

## वैकल्पिक 1: analogy

> **trigger:** विद्यार्थी poochta hai "'grounded' ka matlab kya hai? iska sirf cite karne se kya farak hai?"
> **purpose:** ek trial evidence ki analogy se grounding samjhao.
> **duration:** ~2 min

aise socho. imagine karo ki aap ek lawyer hain court mein ek case present kar rahe hain. aap ek claim karte hain: "defendant crime ke scene par tha." aap phir kehte hain "yeh Witness A ki testimony se support hota hai."

Witness A ko cite karna aap ke claim ko grounding ka matlab nahi hai. agar Witness A actually kuch aur hi testimony deta hai — us din ki weather, ya car ka rang — toh aap ki citation asli hai lekin aap ka claim ungrounded hai. aap ne ek asli witness cite kiya, lekin witness aap ke claim ko support nahi karta.

grounding ka matlab hai ki aap ka claim actually retrieve kiye gaye text mein jo hai usi se aata hai. retrieve kiye gaye text aap ke evidence hai. agar evidence mein jawab hai, toh aap use karo. agar nahi hai, toh aap fabricate nahi karte — aap kehte hain "evidence mein iski baare mein information nahi hai" aur ruk jaate hain.

citation ek promise hai ki claim check ho sakta hai. grounding yeh requirement hai ki claim actually cited evidence se support hota hai. zyada tar systems yeh promise formatting mein karti hain — woh ek citation jodi hai — aur content mein break karti hain — cited text claim ko support nahi karta. citation aur grounding ke beech ka farak "this is supported" kahne aur actually check karne ke beech ka farak hai ki yeh hai ya nahi.

---

## वैकल्पिक 2: examples

> **trigger:** विद्यार्थी poochta hai "kya aap ek asli example dikha sakte hain ungrounded generation ka?"]
> **purpose:** production systems mein ungrounded generation ke concrete examples.
> **duration:** ~2 min

yeh hain teeno ungrounded generation failures production systems se.

**example 1: asli citation, fabricated claim.** ek legal research platform ne court filings par retrieval-augmented generation system deploy kiya. ek user poochta hai "Case X mein ruling kya tha?" system return karta hai: "Case X ki ruling yeh thi ki contract Indian Contract Act ke Section 13 ke tahat voidable tha, jaisa judgment mein cited kiya gaya." citation asli thi — Section 13 judgment mein cited kiya gaya tha. Lekin Section 13 consideration ke baare mein tha, voidability ke baare mein nahi.模特兒 claim fabricate kiya aur use grounded dikhane ke liye ek asli citation jodi. user, ek asli citation dekhke, samajhta hai ki claim accurate hai. failure sirf tab detect hua jab ek lawyer ne cited section ko claim ke against check kiya.

**example 2: invented citation.** ek product support platform ne documentation par retrieval-augmented chatbot deploy kiya. ek user poochta hai "main API gateway configure kaise karu?" chatbot return karta hai: "API gateway configure karne ke liye, Settings > API Gateway > Advanced Configuration mein jao, jaisa Admin Guide ke Section 12.3 mein describe kiya gaya hai." retrieved context mein koi Section 12.3 nahi tha.模特兒 jawab ko grounded dikhane ke liye ek section number invent kiya. user, ek specific section reference dekhke, samajhta hai ki yeh asli hai aur waqt barbaad karta hai ek aise section ko dhundne mein jo exist nahi karta.

**example 3: parametric leak.** ek financial analysis platform ne financial reports par retrieval-augmented generation system deploy kiya. ek user poochta hai "Company Y ka Q3 2025 mein revenue growth kya tha?" retrieve kiye gaye chunks Company Y ke Q3 2024 report se the, jismein 2025 data nahi tha.模特兒, abstain karne ke bajaye, ek plausible revenue growth figure generate karta hai apne parametric memory se — ek figure jo realistic sunai deta hai lekin kisi bhi retrieve kiye gaye data par aadhar nahi tha. user ko ek confident, specific number mila jo fabricated tha. failure sirf tab detect hua jab ek analyst ne generated figure ko actual Q3 2025 report ke against compare kiya, jo system retrieve nahi kiya tha.

har teeno mein pattern hai: **citation asli lagti thi, jawab plausible sunai deta tha, aur claim retrieve kiye gaye text se support nahi hota tha.** fix better citations nahi hai — yeh verification hai. har claim ko uske cited chunk ke against check karna chahiye, aur claims jo support nahi hoti unhe failures ke roop mein treat karna chahiye. abstention bug nahi hai — yeh sahi behaviour hai jab context ke paas jawab nahi hai.

---

## branching points summary

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "'grounded' ka matlab kya hai? iska sirf cite karne se kya farak hai?" | शुरुवात ke baad — "grounding: jawab retrieve kiye gaye text se aana chahiye" se pehle | alt 1: analogy |
| 2 | "kya aap ek asli example dikha sakte hain ungrounded generation ka?" | "abstention: jab context ke paas jawab nahi hai" ke baad — "verification" se pehle | alt 2: examples |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | initial draft — adapted format: MAIN + analogy + examples | Arena Agent |
