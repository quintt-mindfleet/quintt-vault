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
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F1-Foundations-and-Core-Engineering/F1.2.3_Model-Internals-and-Selection.md
estimated_audio_duration: 14 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# Tutor Script — FDE-F1.2.3: Model Internals and Selection (Hindi)

> **What this script does:** Voice tutor teaching FDE Strand F1, Unit 2, Lesson 3 — Model Internals and Selection. Conversational one-on-one teaching style in Hindi. Code examples are in English.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle.

---

## MAIN SCRIPT

### Opening — The Model Is a Component, Not the Product

धर AI product team mein ek aisa conversation frequently hota hai, aur yeh almost always wrong conversation hota hai:

> "K kaun sa model use karna chahiye?"

Yeh engineering question lagta hai. Yeh asli taur par paanch questions hain ek coat pehne hue. Aur woh team jo paanch mein se jawab deye baghair model choose karti hai, woh koi decision nahi lene rahi — woh ek default le rahi hai, aur woh trade-offs ko ek invoice ya ek incident ke saath ek ek karke discover kar legi.

Model ek component hai. Isme ek price hai, ek latency hai, aur ek failure mode hai. Yeh product nahi hai. Woh engineers jo yeh confuse karte hain woh kuch aisa build karte hain jo badla nahi ja sakta aur jo price nahi laga sakte.

Yeh strand F1 ka aakhri chapter hai, aur yeh woh chapter hai jahan tak ab tak ki saari baatein milti hain. F1.2.1 ne kaha ki endpoint failure ke under ek promise hai. F1.2.2 ne kaha ki throughput load ke under ek promise hai. Yeh chapter kahti hai ki model chunav ek aisi promise hai jo aap revise kar sakte hain — agar aap ne socha tha ki aap ne ise kya kiya.

[BRANCH: "Model chunav paanch sawal hain kyun? Woh kaun se hain?"]
→ Alternative 1: Analogy

### The Five Questions

Main sawal ka sahi jawab deta hoon. "Kaun sa model?" asli taur par paanch sawal hain:

**1. Kaun sa kaam?** Classification, extraction, reasoning, generation, summarisation — inmein alag quality ceilings hain. Aisa model jo classification mein behtar hai woh extraction mein bura ho sakta hai. Aap "kaun zyada buddhimaan hai" poochh rahe nahi hain. Aap poochh rahe hain "main jo twenty examples care karta hoon unmein kaun kam fail hota hai."

**2. Galat karne ke liye kaam ka kya kharcha hai?** Galat labels lage hue support ticket aur galat bataya gaya compliance obligation ek hi error nahi hain. Agar aapke system mein galat jawab ka ek regulatory fine hai, toh aapko ek expensive model chahiye jise galat jawab sirf ek confused email nahi hai.

**3. User kaunsa latency tolerate karta hai?** Ek paragraph padhne wale human ko streaming alag hai, kisi aisi API se synchronous call jismein doosra system wait kar raha hai. Streaming user ke liye time to first token perceived speed ko dominate karta hai. Synchronous caller ke liye total completion time dominate karta hai.

**4. Ek turn ki value kya hai?** ₹3 ka tuition turn ek ₹0.50 ka internal batch job se alag ceiling hai. Price per million tokens vendor ki unit hai. Aapki unit hai cost per completed turn — jismein prompt tokens, output tokens, retries, aur woh failed turns ka hissa shamil hai jo aap ne pay kiye aur phek diye.

**5. Data ke saath aap kya kar sakte hain?** Residency, retention, training use, processor terms. Yeh constraints hain, preferences nahi. Ek Indian enterprise deployment ke liye, yeh often deciding axis hai, aur yeh ek aisi engineering preference nahi hai jo aap baad mein negotiate kar sakte hain.

### Benchmarks Shortlist. Your Set Decides.

Leaderboards aise benchmarks par models ko rank karte hain jo aap run nahi karte, aise data par jo aapke paas nahi hai, aise kaam par jo aap build kar rahe ho sakte hain. Yeh shortlist ke liye starting point hain aur kuch nahi.

Sachy mein kya alag hota hai, aur aap khud kya measure karna chahiye:

**Task accuracy.** Do models benchmark par ek point ke andar ho sakte hain aur aapke extraction kaam par 30 percentage points alag ho sakte hain, kyunki aapka kaam ek specific structure rakhta hai — lambe documents, domain vocabulary, ek fixed output schema. Aapke khud ke 20-50 items wale evaluation set par score karein, aise jawabon ke against jinhe aap theek jante hain.

**Output validity.** Aisa model jo valid JSON reliably return karta hai woh aapke liye ek poora repair layer bacha leta hai. Aisa model jo occasionally JSON ko prose mein wrap karta hai aapko ek banane par force karta hai — aur woh repair layer ab ek component hai jise aap test aur maintain karna padega. Invalid outputs ko incorrect ke roop mein count karein, near miss nahi.

**Latency.** Aapke khud ke p50 aur p95 end-to-end, aapke asli payload sizes par measure karein. Vendor claims nahi.

**Cost per successful turn.** Aisa cheap model jo paanch mein ek turn fail hota hai aur retry ki zaroorat padti hai woh aksar expensive model se zyada costly ho jata hai jo succeed karta hai. Compare karne se pehle cost per *successful* outcome compute karein.

**Determinism.** Agar aapke tests generated content par assert karte hain aur model non-deterministic hai, toh aapke test suite mein ek hidden input hai: model ka mood. Determinism ko provider allow karta hai wahan pin karein, ya exact strings ke bajaye properties par assert karein.

### Tiers and Routing

Ek model almost always galat jawab hai. Real systems kai models ka use karte hain alag-alag kaam ke liye, kyunki product mein aise aksar requests aasan hote hain aur kamon mein se ek minority sakht hoti hai.

| Job | Characteristics | Appropriate tier |
|---|---|---|
| Classify, route, tag | Short input, fixed output set, high volume | Smallest capable model |
| Extract into a schema | Medium input, strict output shape | Small-to-mid, evaluated on schema validity |
| Generate over retrieved context | Long input, quality visible to user | Mid-to-large |
| Multi-step reasoning, planning | Long input, errors expensive | Largest you can justify, with evaluation proving it |

Ghantna: ek product jo din mein 10,000 turns kar raha hai socho. Model A ₹0.20 per turn lagta hai aur 82% accuracy prapt karta hai. Model B ₹2.00 per turn lagta hai aur 94% accuracy prapt karta hai. Barah points ke liye das gunna cost badhati hai. Yeh worth hai ya nahi yeh poori tarah se depends karta hai ki galat jawab ka kya kharcha hai.

Lekin asli taur par useful move tisra option hai: **difficulty ke basis par route karein.** Aasan 80% turns ko Model A bhejein, aur sakht 20% ko Model B bhejein. Agar routing accurate hai, toh aap B ki quality ka zyada hissa uske cost ka paanchwan hissa milta hai.

Pakad: router khud ek model call hai aur galat ho sakta hai. Aisa cheap classifier jo sakht sawal ko small tier mein misroutes karta hai woh ek confidently galat jawab banata hai — jo ek dheere achha jawab se bura hai. Routers components ke roop mein evaluate kiye jaane chahiye — apni accuracy measurement ke saath — plumbing nahi.

### Where the Routing Decision Lives

Yeh woh design decision hai jo changeable system ko locked system se alag karta hai.

```text
application  →  gateway (routing table)  →  provider A / provider B / self-hosted
```

Agar routing application code mein hai, toh tier adjustment ek code change, review, test cycle, aur deploy hai. Agar routing gateway ki configuration mein hai, toh yeh audit trail ke saath ek configuration change hai.

MindFleet Academy Platform ne doosra position deliberately liya tha. A swap ek config change hai, isliye kisi bhi single provider se bahar nikalna hamesha available hai aur re-architecture ki zaroorat nahi hai. Per-model rate limits aur budgets ek choke point par enforce kiye jaate hain na ki services mein scattered.

Is design ka kharcha asli hai aur kehna chahiye: gateway har model call ke liye critical path par ek dependency hai, isliye iski khud ki availability aur latency matter karti hain. Centralisation control leti hai aur ek single point of failure bech deti hai — jo exactly woh component hai jise health check, fallback route, aur timeout ki zaroorat hai.

[BRANCH: "Gate ke bina model swap kaisa dikhta hai yeh dikha sakte hain?"]
→ Alternative 2: Examples

### The Swap Gate: Eval-Equivalence Before Migration

Models aapke decision ke niche badalti hain — nai versions, deprecations, behtar prices, provider ka outage, ek sovereignty requirement. Aap eventual taur par swap karoge, aur sawal yeh hai ki swap ek decision hai ya accident.

Measurement ke bina swap, aapke users par ek uncontrolled experiment hai, aapke quality metrics dependent variable hain aur koi control group nahi hai.

Gate mein tin components hain:

**1. Fixed evaluation set.** Ek golden question-and-answer set, samay ke saath stable, isliye scores candidates ke across comparable ho sakte hain. Stability hi sawal hai — ek aisi set jo product ke saath badalti hai woh samay ke saath kuch nahi measure kar sakti.

**2. Candidate par quality threshold jo pura ho, incumbent par nahi.** Platform ka threshold golden set par **≥ 0.9** faithfulness score hai. Aisa candidate jo threshold se kam score karta hai woh migrate nahi hota, cost ya speed advantage hote hue bhi.

**3. Explicit approval.** Ek human evidence accept karta hai. Gate automatic nahi hai, kyunki threshold set par pura ho sakta hai aur phir bhi galat decision ho sakta hai aise reasons ke liye jo set capture nahi kar sakti.

**Faithfulness kaon liye accuracy nahi?** Retrieval-grounded systems aise fail ho sakte hain jise plain accuracy miss kar sakti hai: jawab fluent hai, plausible hai, aur **retrieved context se supported nahi hai.** Ek hallucination sirf galat nahi hai — woh unsupported hai, isliye retrieval basis nahi diya toh prompt tuning kuch nahi kar sakti.

Faithfulness khaas taur par yeh measure karta hai ki generated answer retrieved kiya gaya kya hai mein grounded hai. Ek governance platform ke liye yeh primary quality axis hai, kyunki ek ungrounded jawab ek liability hai aise imperfectly worded grounded jawab ke alawa.

### How to Run a Swap Safely

Chhat steps:

1. **incumbent** ko golden set par abhi score karein. Baseline ke bina, aap candidate ka score interpret nahi kar sakte.
2. **candidate** ko wahi set par score karein, wahi prompts, wahi retrieval.
3. sirf mean nahi compare karein balki **distribution** ko bhi — ek candidate average match kar sakta hai jabki ek category mein poori tarah fail ho raha ho.
4. system allow kare toh real traffic par **shadow** candidate, outputs compare karein offline jab tak koi user unhe nahi dekh raha.
5. system launch hone ke din se har call par `model_version` log karein, isliye swap ke baad quality, latency, ya cost mein kisi bhi change ko attribute kar sakte hain.
6. Routing configuration ko badalein — application code nahi — aur rollback ke liye old route ko available rakhein.

Step 5 woh hai jo teams aksar skip karti hain aur aksar regret karti hain. Agar model version har call par recorded nahi hai, toh swap ke baad har metric move karta hai aur aap yeh nahi bata sakte ki karan model tha, deploy, traffic shift, ya mausam tha.

### The One That Matters

> **Model ek aisa component hai jismein ek price hai, ek latency hai aur ek failure mode hai — product nahi.**

Woh engineers jo yeh galat karte hain woh kuch aisa build karte hain jo exactly wahi rahe jaise hai isliye defend kar sakta hai. Woh engineers jo yeh theek karte hain "why this model?" poochne par measured table ke saath jawab de sakte hain, aur "what happens when it is retired?" poochne par configuration change ke saath jawab de sakte hain.

Yeh same discipline hai strand ke baaki hisse ki, ek alag object par lagu kiya. F1.2.1 ne kaha ki endpoint failure ke under promise hai. F1.2.2 ne kaha ki throughput load ke under promise hai. Yeh chapter kahti hai ki model chunav ek aisi promise hai jo aap revise kar sakte hain — agar aap ne socha tha ki aap ne ise kya kiya.

### Closing — What to Think About Before Strand F2

Teen sawal:

1. "Kaun sa model?" paanch sawal hain. Unka naam bataein. Unmein se jawab deye baghair default choose karna dangerous hai kyun?
2. Cost per turn aur cost per successful turn mein kya farq hai? Doosra zyada important hai kyun?
3. Swap gate kya hai? Candidate ko incumbent ke saath wahi set par test karna zaroori hai kyun?

Before Strand F2 — Applied AI and Agentic Systems — isse sochein: Strand F1 ne aapko engineering foundations diye. Aap boundary par validate kar sakte hain, load ke under promises nibha sakte hain, aur ek model decision document kar sakte hain. Lekin ab sawal "kya service correct hai" ruk jata hai aur yeh ho jata hai "kaam ke liye sahi taur par specified hi tha ya nahi." Strand F2 kaam ko specify karne, working AI systems banane, aur yeh tay karne ke baare mein hai ki woh asli taur par kaam karti hain ya nahi.

**Strand F1 ka ant.** Aap ne ek validated boundary banaya hai, ek aisi service hai jo load ke under uska promise nibhati hai, aur ek documented model decision hai jiske badalne par gate hai.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "Model chunav paanch sawal hain kyun? Woh kaun se hain?"
> **Purpose:** Explain the five axes of model selection using a car-buying analogy.
> **Duration:** ~2 min

AI model choose karne ko kisi specific kaam ke liye vehicle kharidne ke roop mein imagine karein.

"Kaun sa vehicle kharidna chahiye?" ek sawal lagta hai. Yeh asli taur par paanch sawal hain:

**1. Kaun sa kaam?** Kya aap logon ko transport kar rahe hain, cargo haul kar rahe hain, off-road chal rahe hain, ya race kar rahe hain? Ek school bus aur ek sports car dono "vehicles" hain, lekin woh bilkul alag kaam ke liye built hain. Kaam ke baare mein na poochhte hue "kaun sa behtar vehicle hai?" poochna bekaar hai. "Kaun sa model, main jis par care karta hoon uske bees examples mein kam fail hota hai?" — "kaun zyada buddhimaan hai" na poochhte hue — sahi sawal hai.

**2. Galat karne ka kya kharcha hai?** Agar aap school bus chal rahe hain aur galat karte hain, bachche injured hote hain. Agar aap private track par go-kart chal rahe hain aur galat karte hain, aapki self hurt hoti hai. Error ka kharcha aapko model quality mein kitna kharcha karna chahiye — safety features — model quality decide karta hai.

**3. User kya tolerate karta hai?** Ek delivery van apne destination tak pahunchne mein das minute le sakta hai. Ek Formula 1 car seconds mein respond karna chahiye. Agar aapka user streaming response ke liye wait kar raha hai, time to first token important hai. Agar aapka user ek API caller hai, total completion time important hai. Latency tolerance ek user-experience constraint hai, ek technical preference nahi.

**4. Har trip ki value kya hai?** Ek taxi har kilometre par charge karta hai. Lekin jo important hai woh hai successful trip ka cost — woh trips shamil hain jo galat address par gaye aur wahan jane mein waste kiya gaya fuel. Aisa cheap car jo frequently breakdown hota hai woh aksar pricier car se zyada expensive ho jata hai jo nahi hota. Cost per successful turn, price per token nahi.

**5. Data ke saath aap kya kar sakte hain?** Kya aap public roads par chal sakte hain? Commercial licence ki zaroorat hai? Emission restrictions hain? Yeh legal constraints hain, preferences nahi. Model selection mein, data residency, retention policies, aur processor terms legal constraints hain jo ek otherwise ideal model ko eliminate kar sakte hain.

Woh team jo paanch mein se jawab deye baghair model choose karti hai woh koi decision nahi lene rahi. Woh ek default le rahi hai. Aur defaults consequences hain — invoices par, incident reports par, aur regulatory findings par.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Gate ke bina model swap kaisa dikhta hai yeh dikha sakte hain?"
> **Purpose:** Concrete examples of ungated model swaps and how they fail.
> **Duration:** ~2 min

Yahan do asli model swaps hain jo galat ho gaye, aur gate unhe rokne ka kaam karata.

**Example 1: The silent quality regression.** Ek customer support platform Model A ka use kar raha tha customer queries ka jawab banane ke liye. Model A ₹0.50 per turn lagta tha aur unke evaluation set par 88% accuracy prapt karta tha. Provider ne ek nai version announce kiya — Model B — better benchmark scores aur kam pricing (₹0.40 per turn) ke saath. Team ne unke khud ke set par test nahi kiya swap kiya, assuming ki benchmark improvement ka matlab quality improvement hai. Pehle do hafton tak, kuch galat nahi lag raha tha. Lekin unka evaluation set actual customer queries se 30 questions include karta tha — lambe, multi-part, domain-specific vocabulary ke saath. Model B ka benchmark improvement general knowledge tasks par tha, structured extraction par lambe documents par nahi. Team ke set par, Model B 79% score karta tha — 9-point drop. Ek month tak, customer responses subtle taur par behtar thi. Kisi ne notice nahi kiya kyunki responses fluent the — woh sirf sahi nahi the. Gate Model B ko golden set par ≥ 88% score karne par required karta. Swap proceed nahi hota.

**Example 2: The embedding invalidation.** Ek knowledge management platform retrieval ke liye documents ko vectors mein convert karne ke liye ek embedding model ka use kar raha tha. Ek saal baad, ek nai embedding model better benchmark scores ke saath aa gaya. Team ne consequences ko consider nahi kiya swap kiya. Nai model alag dimensional space mein vectors banati thi. Pehle stored kiya gaya har vector ab galat space mein tha — documents ke beech similarity scores bilkul bekaar the. Retrieval quality raat bhar collapse hui. Platform irrelevant documents return karta raha. Fix sirf model swap karna nahi tha — puura corpus ko re-embedding karna tha, ek aisa migration jo downtime ke saath do hafton ka tha aur significant compute ka kharcha tha. Lesson: **changing a generation model ek configuration change hai. Changing an embedding model aapke stored har vector ko invalidates kar deti hai.** Embedding models stickier hain — deliberately aur early choose karein, aur related corpora mein ek hi model rakhein.

Pattern: **measurement ke bina swap aapke users par ek uncontrolled experiment hai.** Gate — fixed set, quality threshold, human approval — wahi hai jo swap ko accident se decision bana deti hai. Har call par model version log karein, isliye swap ke baad aap yeh bata sakte hain ki kya badla. Aur rollback ke liye old route available rakhein, kyunki evaluation set capture nahi kar sakte reasons ke liye ek gated swap bhi galat ho sakta hai.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Model chunav paanch sawal hain kyun? Woh kaun se hain?" | After Opening — before "The Five Questions" | Alt 1: Analogy |
| 2 | "Gate ke bina model swap kaisa dikhta hai yeh dikha sakte hain?" | After "Where the Routing Decision Lives" — before "The Swap Gate" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
