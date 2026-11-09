---
title: FDE-F5.3.3 — Handover and Retrospective — टीचर स्क्रिप्ट (हिंदी)
lesson_id: FDE-F5.3.3
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 3
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 12, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.3.3_Handover-and-Retrospective.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# टीचर स्क्रिप्ट — FDE-F5.3.3: handover and retrospective

> **यह स्क्रिप्ट क्या करता है:** Voice tutor teaching FDE Strand F5, Unit 12, Lesson 3 — handover aur retrospective सिखाता है। बातचीत के one-on-one teaching style। explanation, connection, code se material real lagne lagta hai.
>
> **कैसे उपयोग:** Main script pehle teaching hai. Alternatives branching points par trigger hote hain, jab student ko alag angle chahiye. Code examples sabhi bhasha versions mein angrezi mein hain.

---

## MAIN SCRIPT

### शुरुआत — woh configuration jise explain karna kisi ke paas nahi tha

Ek safal handover ke chahe mahine baad, ek engineer configuration file dhool kar ek aise setting dhundti hai jo galat lagti hai. Ek retry limit ek particular path par set hai ek, jahan baki sabhi paanch allow karte hain. Yeh inconsistency hai, yeh undocumented hai, aur yeh ek workflow ko slow kar rahi hai jispe sabhi complaint karte hain. Woh use thik karti hai, samajhdari se, aur change weekly release ke saath baher jata hai.

Woh path ek operation do baar handle karta hai, aur yeh idempotent nahi hai. Paanch retry limit ke saath, timeout case ab duplicate record produce karta hai lagbhag chaar sau attempts mein se ek mein. Kisi ne notice nahi kiya chahe mahine tak, jab tak reconciliation transactions se zyada entries dikhana shuru nahi karti.

Setting correct tha. Yeh correct tha kyunki, pilot ke during, kisi ne dekha tha ki woh exact path duplicate record produce karta hai aur retries bound ki thi ussese roke ke liye — aur fix likhi thi commit message mein, ek sentence mein jo change batati thi ki woh kya kiya aur nahi ki kyun constraint exist karta tha. Engineer jise remove kiya uske paas jaanne ke liye koi tareeka nahi tha. Woh careless nahi thi; woh **aise handover se uninformed thi jise access transfer kiya gaya tha aur reasoning nahi.**

Is failure ke teenon facts ek saath rakhne chahiye. **Handover apne criteria ke by own complete tha.** Access granted tha, runbook delivered tha, repository transferred tha, team do din trained thi. Har checklist item ticked tha. **Woh information jo matter karti thi woh kabhi document mein nahi thi.** Woh exist karti thi incident, constraint, aur ek-line commit ke roop mein. Teeno mein se do vanish ho gai thi. **Failure mein koi villain nahi hai.** Engineer correctly act karti thi available information pe. Gap structural hai — aur yeh chapter ka subject hai.

> **Jo bhi cheez decide kiya gaya reason ke liye jo likhi nahi gayi woh akele undone kar diya jayega, kisi competency wale vyakti se, achhe iraade se.**

[BRANCH: "handover aur transfer mein difference kya hai? Ek jaise lagte hain."]
→ Alternative 1: Analogy

### teenon cheez transfer hoti hain, aur ek usually nahi

Ek handover jo receiving team ko genuinely operate kar sakne mein madad karta hai woh chhor components hai, aur unki transfer difficulty steeply ascend karti hai:

| Component | Yeh kya hai | Difficulty |
|---|---|---|
| **Access** | Credentials, repositories, environments, permissions | Mechanical, verifiable |
| **Procedure** | Runbook: kya karna hai, kaise check karna hai, kaise restore karna hai | Moderate; rehearsal se checkable |
| **Evidence** | Kya validate kiya gaya, kis build pe, aur kya bacha hai unverified | Moderate; exist karta hai agar F5.3.1 kiya tha |
| **Reasoning** | Kya kyun system is shape mein hai, aur kya reject kiya gaya tha | Hard; almost kabhi transfer nahi hota |

Pehle teenon artefacts hain. Chauta ek **decisions ka body hai unke reasons ke saath,** aur yeh wahi hai jo disappear ho jata hai, kyunki yeh logon ke heads mein rehta hai jo jaane wala hai aur conversations mein jo use produce kiya tha.

### why register

Chauta component ka instrument ek aise document hai jo runbook nahi hai. Use why register keh lo: future engineer jise reasonably reverse kar sakta hai uske liye har decision ek row.

| Column | Content | Example |
|---|---|---|
| **Decision** | Ab kya case hai | "Grant path pe retries limited hai ek tak" |
| **Reason** | Warna kya hota hai, specifically | "Operation idempotent nahi hai; retries duplicate grants produce karte hain" |
| **Evidence** | Yeh establish kaise hua | "Pilot ke during observe kiya; recovery run mein duplicate records" |
| **Woh kya badalega** | Woh condition jise revisit karna hoga | "Operation idempotent bana ke, uske saath test jo do baar perform karta hai" |
| **Kya uska cost hai** | Use rakhne ke liye keemat | "Genuine timeouts pe recovery slow; sirf ek retry" |

Chauta column yeh hai jo use professional instrument banata hai annotations ke set se. Ek decision jise record kiya "revisit nahi karenge" ke roop mein folklore hai aur aise treat kiya jayega. Ek decision jise **record kiya woh kya badalega** future engineer ko legitimate way dekta hai change kare ke — aur, importantly, use batata hai ki pehle kya karna hai.

Paanchwa column exist karta hai kyunki reverse failure bhi same tarah common hai: ek constraint preserved kiya jata hai aadha aaise waqt tak jise uska cost worth nahi raha, kyunki kisi ko nahi pata tha ki yeh ek trade tha. **Cost record karna hi future engineer ko allow karta hai ki trade ab worth nahi hai decide kare, sirf jaanne ke liye nahi ki yeh ek trade tha.**

### owner test

Handover actual mein landing hua hai ya nahi uska blunt instrument ek question hai har component ke liye:

> **Agar yeh break ho jaye to tihaare ko tees baje raat mein uthaya jayega?**

Agar answer delivery team mein koi vyakti hai, ya shared inbox hai, ya "vendor" hai, to component handover nahi hua hai — yeh loan kiya gaya hai. Yeh uncomfortable hai aur yeh correct standard hai, kyunki handover ka poora purpose yeh hai ki delivery team removable ho.

Do refinements worth hai, kyunki dono frequently assume kiya jata hai aur dono frequently false hain: "Receiving team hame escalate karna jaanti hai" — escalation likhi hai, trigger condition aur response time ke saath? Aur "Unke paas access hai jo unhe chahiye" — receiving team pe ek vyakti ne har operation perform kiya hai, bina madad, ek baar? Doosra rehearsal hai, checklist nahi hai. Access granted hua aur access exercised hua alag cheez hai, aur doosra wahi hai jo runbook ke liye tha.

### unverified list pehle travel karta hai

Boundary par jo kuch cross karta hai usse sabse valuable item F5.3.1 ka unverified list hai. Yeh wahi hai jo most likely drop kiya jayega, kyunki yeh closure ke moment par admission ki tarah read hota hai.

Professional handling yeh hai ki yeh handover ka pehla section banaya jaye, aur use wahi roop mein frame kiya jaye jo hai: **receiving team jo chiz karni chahiye unke liye list jab tak woh system pe trust nahi karte quiet afternoon pe.**

| Unverified list pe hai | Receiver kyun need karta hai |
|---|---|
| Ek path work karta hai lekin uske edges exercise nahi hue | Woh edges pe pahle pahunchenge, koi supervision nahi |
| Ek property reasoning pe believe kiya gaya hai | Woh reasoning galat tha shayad baad mein worst time pe discover karenge |
| Ek check environment mein run nahi ho saka | Woh run kar sakte hain, aur karna chahiye, scaling se pehle |

Writing mein transferred unverified list receiver ke liye ek gift hai. Woh same list baad mein discover hua — incident se, tees baje raat mein — ek grievance hai.

> **Jo jaante ho woh hand over karo, aur jo nahi jaante ho. Doosra list zyada worth hai, kyunki pehla ek koi bhi code padhne wala reconstruct kar sakta hai.**

### retrospective jo kuch badalta hai

Most retrospectives ek aise list produce karte hai jo engagement shuru hone se pehle likha ja sakta tha: communication better ho sakta tha, estimates optimistic the, requirements change hue, pehle testing zyada. Yeh true hai, isliye yeh survive karte hain, aur useless hai, isliye next engagement phir yeh produce karta hai.

Instrument lambi list nahi hai. Yeh hai **ek chhoti list teeth ke saath,** aur teenon questions use produce karte hain:

| Woh prompt | Woh kya deta hai |
|---|---|
| **Woh hum phir se kya karege, identically?** | Woh practices jise value produce kiya, specifically name kiya gaye repeat karne ke liye |
| **Woh hum phir se kya karna mana karege?** | Woh decisions jo necessary lage aur galat the, alternative identified |
| **Woh hum kya decide kiya bina notice liya ki decision le rahe hain?** | Woh default choices jise outcome shape kiya aur kabhi deliberate nahi kiya |

Teesra woh hai jo new information produce karta hai. Engagement outcome ko determine kare wali most cheez kabhi explicitly choose nahi ki gayi: kaam ka order, ek document likhne wale audience, kisi cheez specify kare wali detail ka level, woh vyakti jise question pehle answer mili. Yeh defaults se decisions hain, aur defaults invisible rehte hain jab tak kisi ne nahi pucha ki yeh kya the.

### blameless, aur still toothless — avoid karne wala trade-off

"Blameless" ek real aur necessary discipline hai: jo retrospective fault assign karta hai woh concealment produce karta hai, aur concealment defect se worse hai. Lekin blameless frequently kuch nahi kehne ki licence ke roop mein use kiya jata hai:

| Blameless aur useful | Blameless aur useless |
|---|---|
| "Release integration pass ke bina gaya. Humke paas ek nahi tha, aur hum use run nahi karenge." | "Release process mein kuch challenges the." |
| "Pilot ke date pane ke liye humne chhota scope choose kiya. Yeh sahi tha, aur humne keh ke nahi bola." | "Communication better ho sakta tha." |
| "Customer ne mind change kiya teenon baar. Humke paas pehle change se hi change record hona chahiye tha." | "Requirements expected tarah evolve hue." |

Difference blame nahi hai; yeh hai **specificity.** Ek blameless retrospective decision name karta hai, waqt ka reasoning, aur woh better version kya ho sakta tha — kisi vyakti ko uska cause ke roop mein name nahi karta.

### do outputs, dono likhein

Retrospective ke do outputs hai aur sirf conversation ban ke rehta hai jab tak dono exist nahi karte:

| Output | Content | Audience |
|---|---|---|
| **Practice record** | Teen se paanch items, har ek practice ke saath, woh kya roka ya produce kiya, aur woh kaise recognise hoga next time | Delivery team future engagements |
| **Residue list** | Har chiz undone chhor diya gaya, owner aur trigger ke saath — F5.1.3 deferral register aur F5.3.1 unverified list carry forward | Receiving team aur customer |

Doosra frequently bhula jata hai, aur uski absence closure document ek aise claim mein badal jati hai ki kuch bacha nahi hai. **Residue ke bina closure ya to ek bahut chhota engagement hai ya ek aise document hai jo reality describe karna band kar diya hai.**

### woh ek sawaal jo retrospective hamesha puchna chahiye

Agar sirf ek sawaal pucha ja sakta hai, to yeh hona chahiye:

> **Agar hum yeh engagement same log aur same constraints ke saath phir se run kare, woh ek chiz jo hum pehle badalege woh kya hai?**

Singular ek ranking force karta hai, aur ranking woh finding hai. EK retrospective jisme saat equal weighted improvements produce kiye hai woh ek bhi produce nahi karta, kyunki kisi ko nahi pata Monday ko kya karna hai.

### engagement band karna door band nahi karke

Engagement close hota hai jab ek aise document hai jo kisi anjaan vyakti ko saal baad samajhne de sake ki kya promise kiya gaya, kya delivered kiya gaya, kya nahi kiya gaya, aur kyun. Niche dee gaye aath criteria woh same structure hai F4.2.3 jise incident pe apply kiya gaya tha, deliberately: **closure ek claim hai, aur claim ko apne evidence aur exceptions same jagah mein chahiye.**

| # | Criterion | Yeh kya rokta hai |
|---|---|---|
| 1 | Agreed criteria, F5.1.3 se verbatim restated | After-fact likhe hue criteria ke against closure |
| 2 | Har ek ka evidence, version aur date se bound | Record ke liye "verified tha" substitute |
| 3 | Har deviation, aur kyun | Woh silent substitution jise customer baad mein discover karta hai |
| 4 | Benefits realized, unke bounds aur attribution ke saath | Woh unbounded claim jo finance review mein challenge hoga |
| 5 | Cost | Utpann karne ke liye achieve kiya hua benefit report kiya gaya |
| 6 | **Woh residual risk, named** | Yeh impression ki kuch bacha nahi hai |
| 7 | Accountable owner, handover date ke baad | Woh system jo kisi ke paas belong nahi karta |
| 8 | Date, aur kaun sign kar raha hai | Woh signed nahi document jo do organisations differently yaad karte hain |

Teesra woh hai jo most closure documents avoid karte hain, aur yeh wahi hai jo determine karta hai ki closure believe kiya jayega ya nahi. **Woh closure jo ek residual risk name karta hai, owner aur consequence ke saath, woh none name karne wala closure se zyada credible hai** — kyunki reader ne iss business mein kaam kiya hai aur janta hai ki kuch bhi cleanly nahi close hota.

### relationship asset hai

Next engagement ka strongest predictor satisfaction nahi hai. Yeh hai ki sponsor **woh decision defend kar sakta hai jo unhe liya tha** — jo F5.2.3 ka reframing hai, aakhir mein phir aa raha hai. EK sponsor jo apne board ko dikha sakta hai ki decision measured result produce kiya woh ek aur decision lega. EK sponsor jo nahi dikha sakta woh subject se bachega, aur avoidance dissatisfaction se indistinguishable hai.

Teesra practice woh hai jo quietly decisive hai. EK delivery team jiska system unke jaane ke baad bhi work karta hai woh ek aise team hai jiska kaam safely repeat ho sakta hai. EK team jiska system unke bina degrade karta hai woh apne aap ek aise cheez prove karta hai jo koi case study record nahi karega aur har future customer sunega.

### is programme ke baare mein akhri baat worth kehna

Tum is programme se agent ko apne reasoning ke liye puchna sikhne ke liye shuru kiya tha. Paanch strands baad, discipline change nahi hua hai; sirf subject hai. F1 pucha ki kya likhe jaana chahiye jab tak koi model kisi cheez ko touch nahi karta. F2 pucha ki system kya banaya jaana chahiye. F3 pucha ki yeh kahan run karta hai. F4 pucha ki aap kaise jaan sakte hain ki yeh work kiya. F5 puchta hai **ki kaam actual mein kya hai kaise dhundte ho, aur kya chhorte ho woh cheez jise kisi anjaan vyakti operate kar sake.**

Through-line ek rule raha hai, aur yeh har strand mein alag costume mein appear kiya hai: **number argument ke jagah rakho, aur argument change hone do.** EK evaluation percentile ban jata hai mean ke bajaye. EK process arrow pe duration ban jata hai box ke bajaye. EK scope dated promise ban jata hai feature list ke bajaye. EK benefit bounded claim ban jata hai projected saving ke bajaye. EK handover reasons ka register ban jata hai access transfer ke bajaye.

Yeh wahi hai jo yeh work engineering banata hai advocacy ke bajaye, aur yeh wahi hai jo customer actual mein purchase karta hai.

> **Tum ek system chhorte nahi ho. Tum ek aise system chhorte ho jo koi doosra vyakti samajh sake, operate kar sake, aur safely change kar sake — aur understanding wahi hissa hai jise hand over karna hard hai.**

### The one that matters

> **Jo bhi cheez kisi reason ke liye decide kiya gaya aur woh reason likhi nahi gayi, woh akele undone kar diya jayega — kisi competency wale vyakti se, achhe iraade se.**

Hook ka retry limit correct tha, aur yeh ek engineer ne remove kiya jo information use thik tarah se act kar rahi thi. Us story mein koi culprit nahi hai, jo exactly yeh hai kyun failure study karna worth hai: yeh care se nahi roki ja sakti, sirf ek aise document se jo exist nahi karta tha.

Yeh wahi lesson hai jo programme paanch registers mein repeat kiya hai — build se pehle ek specification, seam pe ek contract, digest se bound ek artefact, ek bounded claim, reasons ka register. **Jo cheez sirf tum jaante ho woh likh do, kisi aise roop mein jise doosra vyakti act kar sake.** Har strand is sentence ka ek version raha hai.

### Closing — Strand F5 ka end, programme canon ka end

Teen questions:

1. Handover mein chaar cheez transfer hoti hain. Woh ek jo usually nahi hoti hai woh kya hai, aur woh vanish kyun hoti hai?
2. Why register mein paanch columns hain. Chauta column kya hai, aur woh future engineer ko legitimate route kyun deta hai?
3. Woh ek sawaal jo retrospective hamesha puchna chahiye woh kya hai, aur singular ranking force karta hai kyun?

**Strand F5 end. Programme canon end.** Chaar strands aath chapters paper pe, Blueprint mein tees trisht; ab kaam mastery bank hai, strand register, aur Capstone — jahan tum ek real system se unfinished problem se handover tak le jate ho, aur artefacts pe assess kiye jate ho recalllation ke bajaye.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "handover aur transfer mein difference kya hai? Ek jaise lagte hain.**"
> **Purpose:** house-keys analogy उपयोग handover vs transfer explain karta hai.
> **duration:** ~2 min

Ek ghar ki tarah socho. Tum do hafta ke liye ghar chhorte ho aur use someone ke paas chhorte ho jo wahan rehega.

**Access ka transfer** keys dena hai. Key work karta hai, darwaza khul jata hai, vyakti andar aa jata hai. Yeh access hai — mechanical, verifiable. Tumne use andar jaane ke liye jo chahiye woh de diya hai.

**Understanding ka handover** yeh batana hai: "pehla darwaza humidity mein stuck ho jata hai, bas handle uthao; thermostat raat mein 22 set karna hai, kyunki pipes 18 se kam hone par freeze jaate hain; old toilet flush nahi karo, woh tees baar jam jata hai; aur smoke alarm toast pakaane par gooff jata hai — yeh false alarm hai, aag nahi hai." Yeh reasoning hai. Kya kyun system is shape mein hai, kya try kiya aur reject kiya gaya tha, aur unmein se kaun si properties load-bearing hai.

ab woh vyakti imagine karo jise sirf keys mili. Chahe mahine baad, woh dhool kar ek thermostat 18 pe set paya. "Yeh galat lag raha hai," woh sochta hai. "Baaki sab 22 hai." Woh use 22 pe turn karti hai — aur pipes freeze jaati hain, kyunki reasoning kabhi likhi nahi gayi thi: ghar renovation ho raha tha, heating contractor Tuesday aane wala tha, aur 18 se kam pipes vulnerable the us window ke during. Setting correct tha. Yeh correct tha kyunki, renovation ke during, kisi ne pipes freeze dekha tha aur thermostat low set kiya tha — aur change likhi thi sticky note pe, ek sentence mein jo batati thi ki kya kiya gaya aur nahi ki kyun constraint exist karta tha. Jisne use badla uske paas jaanne ke liye koi tareeka nahi tha. Woh careless nahi thi; woh **aise handover se uninformed thi jise access transfer kiya gaya tha aur reasoning nahi.**

To: access ka transfer keys dena hai. Understanding ka handover yeh batana hai ki ghar kyun is shape mein hai. Aur chaar cheez jo transfer hoti hain woh hain: access (keys), procedure (runbook — kya karna hai, kaise check karna hai, kaise restore karna hai), evidence (kya validate kiya gaya, kis build pe, kya bacha hai unverified), aur reasoning (kya kyun system is shape mein hai). Pehle teenon artefacts hain. Chauta wahi hai jo conversations mein rehta hai aur logon ke heads mein jo jaane wala hai.

Handover actual mein landing hua hai ya nahi uska blunt instrument ek sawaal hai: **agar yeh break ho jaye to tihaare ko tees baje raat mein uthaya jayega?** Agar answer delivery team mein koi vyakti hai, ya shared inbox hai, ya "vendor," to system loan kiya gaya tha, handover nahi. Handover ka poora purpose yeh hai ki delivery team removable ho.

Aur why register chauta component ka instrument hai: future engineer jise reasonably reverse kar sakta hai uske liye har decision ek row — decision, reason, evidence, woh kya badalega, aur uske rakhne ka cost. Chauta column yeh hai jo use professional instrument banata hai annotations ke set se. Ek decision jise record kiya "revisit nahi karenge" ke roop mein folklore hai. Ek decision jise record kiya "woh kya badalega" future engineer ko legitimate way deta hai change kare ke.

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "reasoning transfer nahi hua isliye handover fail hua woh real example dikha sakte hain?
> **purpose:** handover disciplines practice mein concrete examples.
> **duration:** ~2 min

Handover ke teenon examples hain, aur har ek kya sikhata hai.

**Example 1: woh retry limit jo remove hua.** Chahe mahine baad ek handover jisme har checklist item meet kiya hua tha — access granted, runbook delivered, repository transferred, team do din trained — ek engineer ne retry limit paya ek path par set jisme baaki sab paanch allow karte hain. Yeh inconsistency aur undocumented lag raha tha, to woh use paanch pe set kiya. Path idempotent nahi tha; paanch retry limit ke saath, timeout case lagbhag chaar sau attempts mein se ek mein duplicate record produce karta tha. Chahe mahine baad reconciliation transactions se zyada entries dikhana shuru hui. Setting correct tha — pilot ke during, kisi ne dekha tha ki woh path duplicate record produce karta hai aur retries bound ki thi — lekin reason kabhi likhi nahi gayi thi. Lesson: **jo bhi cheez decide kiya gaya reason ke liye jo likhi nahi gayi woh akele undone kar diya jayega, kisi competency wale vyakti se, achhe iraade se.** Koi villain nahi tha. Engineer information pe thik tarah se act kar rahi thi. Yeh sirf ek aise document se roki ja sakti hai jo exist nahi karta tha.

**Example 2: woh unverified list jo grievance ban gayi.** EK team ne system ek unverified list ke saath transfer kiya — ek path jo work karta tha lekin uske edges exercise nahi hue the, ek property reasoning pe believe kiya gaya, ek check jo environment mein run nahi ho saka. Receivers ne list ek lambe handover document ke beech dhundi, use admission ke roop mein padha, aur alag kar diya. Chahe mahine baad, exercise nahi hua edge ek incident ban gaya tees baje raat mein, aur receivers ne list paya aur bola, "humko yeh open bataya gaya tha." Lesson: **writing mein transferred unverified list receiver ke liye gift hai; woh same list baad mein discover hua, incident se, woh grievance hai.** Professional handling yeh hai ki yeh handover ka pehla section banaya jaye, use wahi roop mein frame kiya jaye jo hai: receiving team jo chiz karni chahiye unke liye list jab tak woh system pe trust nahi karte quiet afternoon pe.

**Example 3: woh closure jisme named residual risk tha.** EK team ne engagement close kiya. Closure record ne criteria restated ki, evidence versions se bound ki, har deviation aur reason lista diya, benefits unke bounds aur attribution ke saath report kiya, cost bataya, accountable owner nam kiya, aur sign-off dated kiya. Yeh ek residual risk bhi nam kiya: grant path doosri invocation ke liye unverified reh gaya, aur owner receiving team ka engineer tha, consequence stated ke saath — "retry pe duplicate grant, reconciliation se discover hua." Reader baad mein bola, "yeh pehla closure hai jise maine believe kiya." Lesson: **woh closure jo ek residual risk nam karta hai, owner aur consequence ke saath, woh none nam karne wala closure se zyada credible hai** — kyunki reader janta hai ki kuch bhi cleanly nahi close hota. Residue ke bina closure ya to ek bahut chhota engagement hai ya ek aise document hai jo reality describe karna band kar diya hai.

Teenon mein pattern: handover access transfer karta hai. Jo inheriting team ko jarurat hai woh understanding hai. Aur why register — future engineer jise reasonably reverse kar sakta hai uske liye har decision ek row — reasoning ka instrument hai, kyunki reasoning wahi hissa hai jise hand over karna hard hai. **Jo cheez sirf tum jaante ho woh likh do, kisi aise roop mein jise doosra vyakti act kar sake.**

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script mein sthan | Alternative |
|---|---|---|---|
| 1 | "handover aur transfer mein difference kya hai? Ek jaise lagte hain.**" | Opening ke baad — "teeon cheez transfer hoti hain" se pehle | Alt 1: Analogy |
| 2 | "reasoning transfer nahi hua isliye handover fail hua woh real example dikha sakte hain?" | "woh ek sawaal jo retrospective hamesha puchna chahiye" ke baad — "engagement band karna door band nahi karke" se pehle | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
