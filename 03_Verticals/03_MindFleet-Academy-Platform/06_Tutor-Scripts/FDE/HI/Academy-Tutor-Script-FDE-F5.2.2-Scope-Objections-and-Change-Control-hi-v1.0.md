---
title: FDE-F5.2.2 — Scope, Objections and Change Control — टीचर स्क्रिप्ट (हिंदी)
lesson_id: FDE-F5.2.2
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 2
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 11, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.2.2_Scope-Objections-and-Change-Control.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# टीचर स्क्रिप्ट — FDE-F5.2.2: scope, objections and change control

> **यह स्क्रिप्ट क्या करता है:** Voice tutor teaching FDE Strand F5, Unit 11, Lesson 2 — scope, objections and change control सिखाता है। बातचीत के one-on-one teaching style। explanation, connection, code से material real लगने लगता है।
>
> **कैसे उपयोग:** Main script पहले teaching है। Alternatives branching points पर trigger होते हैं, जब छात्र को अलग angle चाहिए। Code examples सभी भाषा संस्करणों में अंग्रेज़ी में हैं।

---

## MAIN SCRIPT

### शुरुआत — woh change jo kisi ne record nahi kiya

Customer operations lead, weekly call mein, ek chhoti cheez maangta hai: export mein customer ke own reference number saath system ka bhi hona chahiye.

Yeh reasonable request hai. Chhoti hai. Call mein engineer yes kehta hai, kyunki one-field change ke liye na kehna absurd hoga, aur kyunki alternative process ke baare mein baat karna hogi jo change se lambi hogi.

Kuch bhi likha nahi gaya. Field add ho gaya. Yeh half a day leta hai, jo problem nahi hai.

Problem chaar hafte baad aata hai, teenon instalments mein. Field legacy records par inconsistently populated ho jata hai, isliye backfill chahiye, jise data decision chahiye, jise customer finance team chahiye. Export format badh jata hai, downstream reconciliation break ho jata hai jo customer mention nahi kiya kyunki kisi ne pucha nahi ki export kaun consume karta hai. Aur original schedule, jisme slack thi bilkul nahi, ab week mein half-day ka unplanned kaam hai jisme aisa kuch nahi tha.

Close par, customer project manager kehta hai ki delivery late thi. Delivery team kehti hai ki ek change hua tha. Change request exist nahi karta, isliye discussion memory ke baare mein hai, aur memory woh vyakti ke liye favour karti hai jise kaam karne ke liye nahi pucha gaya tha.

> **Ek change ka size field ka size nahi hai. Yeh field jo cheez touch karta hai uska size hai, aur waqt nod ke us moment par kisi ko nahi pata.**

[BRANCH: "position aur interest mein difference kya hai? Ek jaise lagte hain."]
→ Alternative 1: Analogy

### Objection position hai interest ke upar

Almost har objection **position** ke roop mein aata hai — objector kya chahta hai uski statement — aur almost har position ek **interest** ka stand-in hai — woh cheez jo woh protect kar raha hai. Position ke saath respond karna argument produce karta hai; interest ke saath respond karna solution produce karta hai.

| Position, stated | Interest, unstated |
|---|---|
| "Hamare data quality ke saath yeh kabhi work nahi karega." | "Yeh fail hoga to main blame kiya jaunga, aur jab yeh live ho jayega to main rok nahi sakta." |
| "Hame existing system mein yeh chahiye, naye mein nahi." | "Mera team aur tool absorb nahi kar sakta, aur main headcount justify nahi kar sakta." |
| "Pilot whole organisation hona chahiye, ek team nahi." | "Ek chhota pilot ignore kiya jayega, aur main isse matter karne pe credibility stake kiya hai." |
| "Hame pehle se hi aise kaam karne wala report hai." | "Yeh mere kaam pe judgement ki tarah lag raha hai." |
| "Yeh individual action tak auditable hona chahiye." | "Mere paas ek obligation hai jo current design ke under discharge nahi ho sakta, aur main iske liye accountable hoon." |

Paanchwa row woh hai jo recognize karna important hai, kyunki yeh wahi objection hai jo **correct** hai aur frequently obstruction ke roop mein suni jati hai. Obligation name karne wala position usually instrument pe grounded hota hai — statute, regulator direction, internal policy — aur F5.1.1 ka discipline apply hota hai: accommodate ho sakta hai yeh decide karne se pehle instrument trace karo. Frequently yeh sound se kam cost hota hai, aur occasionally yeh whole point hai.

### teen kinds of objection, teen alag moves

Not all objections same kind hain, aur ek ko doosre ke roop mein treat karna conversation waste karta hai:

| Kind | Yeh kya hai | Move |
|---|---|---|
| **Factual** | Duniya ke baare mein claim, galat ya sahi | Test karo — sahi hai to immediately concede, galat hai to evidence produce karo |
| **Interest** | Objector protect kar raha hai kisi cheez ke baare mein concern | Woh smallest accommodation khoojo jo us interest ko protect karta hai |
| **Authority** | Elsewhere se objector pe imposed constraint | Instrument trace karo; requirement ke roop mein treat karo, opinion ke nahi |

Diagnostic follow-up question hai: **"agar yeh tumhe acceptable ho, to kya true hona chahiye?"** Factual objection test ke saath answer karta hai. Interest objection condition ke saath answer karta hai — usually original position suggest kiya hua se chhota. Authority objection who imposed ko name karke answer karta hai.

Chauta category objection hi nahi hai, aur iske saath confusion expensive hai:

| Not an objection | Yeh sach mein kya hai |
|---|---|
| Meeting mein silence, private mein resistance | Unstated interest, usually objector ke consequences ke baare mein |
| Repeatedly pucha gaya question | Concern answer nahi hui, address kiya gaya kitne baar ho |
| Conversation bina sponsor tak escalation | Delivery ne recognize nahi kiya stake, woh jagah suni jati hai |

Repeated questions most common aur most misinterpreted hain. Yeh sign nahi hai ki objector listen nahi kiya; yeh sign hai ki abhi tak jo kuch bola gaya usmein woh cheez address nahi hui jiske baare mein woh worried hai. **Answer the worry, not the question.**

### tone content nahi hai

Objections heat ke saath aate hain, aur heat usually objector exposure ke baare mein hai delivery ke baare mein nahi. Professional response do alag se separate karta hai, thought mein pehle speech mein:

| Delivered as | Containing | Response |
|---|---|---|
| Group mein sharp question | Legitimate factual challenge | Group mein fully aur answer karo; sharpness address nahi karna jaruri hai |
| Concerns ki lambi list | Do real ones aur paanch rehearsed | Do name karo, aur yeh kehna: "yahan do hain jo load-bearing lagte hain" |
| Absolute refusal | Specific condition | "Agar hum X kar dete to kya objection khatam ho jata?" |
| Delivery team pe personal criticism | Usually accountability ke baare mein fear | Interest tak le jao: "agar yeh fail hua to tumhare liye kya hoga?" |

Woh last question uncomfortable hai aur yeh wahi hai jo work karta hai. Yeh competence ke dispute ko exposure conversation mein convert karta hai, jo objector actually chahta hai aur shuru nahi kar sakta.

### facts pe fast concede, structure ke saath refuse

Agar objection factually correct hai, immediately completely keh do, aur phir yeh batao ki yeh kya badalta hai. Isme delay madad karta hai aisa koi version nahi hai.

Early concession credibility deposit hai. Defence ke baad extracted concession defeat hai, aur objector aur har ek dekhne wala ise remember karta hai. Early concession possible hai F5.2.1 unverified list ke pehle: jo team not verified items itemised kar chuki hai woh concession kar sakti hai bina delivery concede kiye.

Boundary sirf name karne wala refusal unwillingness ke roop mein suni jati hai. Professional refusal ke chaar parts hain:

| Part | Content | Example |
|---|---|---|
| **Acknowledgement** | Request kya hai uske terms mein | "Aapko reference number chahiye kyunki finance matches pe hai." |
| **Boundary** | Kya nahi ho sakta, willingness ke baare mein fact system ke roop mein stated | "Export format tumhare reconciliation consume karta hai, isliye badalna uska bhi badal deta hai." |
| **Alternative** | Interest serve karta hai woh smallest cheez boundary mein | "Hum field screen par abhi add kar sakte hain, aur export change next window mein format agree pehle karke daal dete hain." |
| **Condition** | Full request possible hoga woh kya | "Agar legacy records pe backfill ho sakta hai, to export change next week fit ho sakta hai." |

Chaar parts ke saath refusal usually accepted hoti hai, aur reason rhetorical nahi hai. Requester interest alternative se serve hota hai, aur condition unhe batata hai ki woh apne liye kya maangne ke liye karna hoga. Woh path ke saath chal deta hai, wall nahi.

### concession jo nahi hona chahiye

Request category ek hai jisme correct answer no hai aur alternative available nahi hai: **a change jise engagement ability produce evidence remove karta hai.** Baseline measurement skip karna, real team ke bina pilot karna, ya synthetic data par demonstrate karke use validated kehna. Yeh small accommodations ki tarah dikhte hain aur pilot purpose empty kar dete hain.

| Request | Yeh refused kyun hai |
|---|---|
| "Baseline skip kar lete hain, hame roughly pata hai" | Outcome criterion unfalsifiable ho jata hai, aur close assertion ban jata hai |
| "Demo data pilot ke liye, yeh faster hai" | Pilot phir demo measure karta hai, aur adoption untested hai |
| "Sabhi ke liye ek saath go live karo, phased rollout skip karo" | Counterfactual nahi hai, rollback nahi hai, failure unrecoverable hai |
| "Success criteria end par decide kar sakte hain" | Har criterion fir jo bhi hua uske fit likha jayega |

Language yahaan matter karta hai. Yeh effort grounds pe refusal nahi hain, jo effort negotiation invite karte hain. Yeh **evidentiary** grounds pe refusal hain: change engagement work kiya yeh pata lagane se possible nahi kar dega, customer ke saath including. Yeh framework almost always accepted hoti hai, kyunki koi bhi sponsor aise pilot chahta hai jo kuch bhi prove nahi karta.

### har change kuch buy karta hai ya kuch owe karta hai

Fixed engagement mein capacity finite hai. Accepted change consume karta hai, aur sirf chaar cheez hain jo woh consume kar sakta hai:

| Change consume kar sakta hai | Unknowingly consume karne ka symptom |
|---|---|
| **Time** | Date slips ho jata hai, aur reason late discover hota hai |
| **Committed feature** | Delta mein kuch silently nahi aata |
| **Test coverage ya validation** | Path unverified ship ho jata hai, aur user dhund leta hai |
| **A dependency** | Engagement ke bahar ek team ab critical path pe hai |

Discipline decision record mein ek sentence hai: **"Accepting this displaces X."** Agar kuch bhi name nahi kiya ja sakta, to ya to change genuinely free hai — occasionally true, configuration ya copy change ke liye — ya phir cost abhi tak nahi mila.

> **Named trade ke bina accepted change ek aise cost hai jo kisi doosre vyakti se, baad mein, bina context ke discover hoga.**

### decision ke chaar fields

| Field | Yeh required kyun hai |
|---|---|
| **Kya decide kiya ja raha hai** | Ek sentence, behavior terms mein, implementation ke nahi |
| **Why now** | Interest aur uski urgency — iske bina decision intelligently revisit nahi ho sakta |
| **Kya yeh displace karta hai** | Trade, named |
| **Kaun decide karega, aur kab tak** | Ek vyakti, ek date, aur date guzre to kya hoga |

Chauta field informal accommodation end karta hai, kyunki yeh default explicit banata hai. Decider bina decision most available vyakti tak default ho jata hai, usually call mein engineer, jo yes kehti hai.

### informal accommodation, aur yeh worst failure kyun hai

Hook mein change fail hua ek reason ke liye jo precisely name karne worthy hai: **yeh nahi tha ki change galat tha.** Reference number well right thing build ho sakta tha. Yeh fail hua kyunki woh plan mein aisi channel se enter hua jiske paas koi record nahi tha, isliye ise sequence, resource, ya defend nahi kiya ja sakta tha.

Teen properties informal accommodation ko uniquely destructive banati hain. Yeh planning se invisible hai — kaam kisi schedule mein appear nahi karta, isliye uska cost kahin aur slippage ke roop mein appear karta hai, us week mein jo bhi bacha tha usi ke against attributed. Yeh boundary unfalsifiable banati hai — jab ek request process ke bahar grant kiya gaya, har baad ki refusal preference hoti hai rule ke roop mein nahi. Aur yeh close pe defend nahi ho sakti — record mein original scope aur missed date dikhta hai, aur miss jo hua uska change kisi ke document mein nahi hai.

Remedy rigidity nahi hai. Yeh ek single, cheap convention hai: **change request ka answer moment mein "yes" nahi hai — "yes, aur yeh hai record".** Change log mein ek-line entry, requester ke samne likha gaya, accommodation ko decision mein convert karta hai, aur decision ninety seconds leta hai.

[BRANCH: "named trade ke bina accepted change ka real example dikha sakte hain?"]
→ Alternative 2: Examples

### relationship spend nahi karte huye no kehna

Commercial reality yeh hai ki har chiz refuse karta delivery team baarh wapas invited nahi hota, aur jo har chiz accept karta hai woh doosri tarah se invited nahi hota. Sustainable position hai ek **boundary jo hold karta hai aur ek path jo exist karta hai** ka reputation:

| Practice | Effect |
|---|---|
| Request refuse karo, interest nahi | Requester path ke saath chal deta hai, wall nahi |
| Har waqt trade out loud name karo | Requester decision receive nahi karta hai participate karta hai |
| Har status note mein deferred register visible rakho | Deferrals sequencing ke roop mein dekhe jate hain, refusal ke roop mein nahi |
| Har cycle mein possible ho to ek chhoti request deliver karo | Rishte mein flexibility ka evidence hai, sirf process ka nahi |

### boundary customer ke liye service hai

Scope control usually self-protection ke roop mein taught hai — team ko customer se protect karna. Yeh framework woh behavior produce karta hai jo woh predict karta hai: rigid, adversarial, aur akhir mein circumvented.

Better framework boundary protect karta hai **customer evidence.** Har request absorb karne wala pilot late hota, zyada cheezon ko test karta, aur yeh batane se reh jata hai ki kaunsa change kaunsa result produce kiya. Customer interest bounded engagement hai jo measurement produce karta hai, activity produce karne wala unbounded nahi.

> **Tum apni capacity customer se protect nahi kar rahe ho. Tum customer ki ability protect kar rahe ho ki pata chale ki yeh work kiya.**

### The one that matters

> **Change request ka answer moment mein "yes" nahi hai. "Yes, aur yeh hai record".**

Yeh convention ninety seconds lambi hai aur delivery ke sabse destructive failure ko ordinary decision mein convert karti hai. Hook ka change right thing build ho sakta tha; yeh fail hua kyunki ise sequence, defend, ya even remember nahi kiya ja sakta tha — aur unme se koi bhi engineering failure nahi tha.

### Closing — F5.2.3 ke pehle socho

Teen questions:

1. Objection position interest ke upar hai. Position ke saath respond karna argument produce karta hai, interest ke saath solution produce karta hai kyun?
2. Professional refusal ke chaar parts hain. Woh kya hain, aur chaar parts ke saath refusal usually accepted hoti hai kyun?
3. Har change kuch buy karta hai ya kuch owe karta hai. Change consume kar sakne ke chaar cheez name karo, aur "Accepting this displaces X" discipline kyun hai?

**Next: F5.2.3 — Value Realization,** jisme F5.1.3 outcome criterion finally measure kiya jata hai, aur measurement honestly report kiya jata hai jab bhi woh inconvenient ho.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "position aur interest mein difference kya hai? Ek jaise lagte hain.**"
> **Purpose:** negotiation analogy उपयोग position vs interest explain karta hai.
> **duration:** ~2 min

Ek restaurant mein socho. Tum customer ke saath meeting mein aate ho jo export mein ek new field add karna chahta hai. Yeh hai **position** — "reference number add karo." Lekin iske niche ek interest hai, jise tum dhundna hoga.

ab customer kehta hai: "Hame reference number chahiye kyunki finance matches pe hai." Yeh position hai. Interest hai: "Finance data reconcile karna hai, aur abhi apne numbers match nahi kar sakte isliye manual karna padta hai." Position ke saath respond karo — "Main field add nahi karunga" — aur argument milta hai. Interest ke saath respond karo — "finance reconcile mein hum kaise madad kar sakte hain?" — aur tum solution kho sakte ho jo export se hi nahi involve ho. Maybe mapping table, maybe ek ek baar backfill. Position interest ka stand-in tha.

Teen kinds of objections hain, aur teen alag moves hain:

**Factual** — "Hamare data quality ke saath yeh kabhi work nahi karega." Yeh duniya ka claim hai. Move test karna hai. Sahi hai to immediately concede — delay madad karta hai aisa koi version nahi hai. Galat hai to evidence produce karo. Lekin catch yeh hai: yeh objection often fear ka stand-in hai. "Yeh fail hoga to blame kiya jaunga, aur jab yeh live ho jayega to rok nahi sakta." Yeh interest hai.

**Interest** — "Mera team aur tool absorb nahi kar sakta." Move yeh hai ki woh smallest accommodation khoojo jo us interest ko protect karta hai — maybe phased rollout, maybe training session. Position nahi — "existing system mein yeh chahiye" — lekin niche interest hai.

**Authority** — "Yeh individual action tak auditable hona chahiye." Yeh obligation hai jo elsewhere se imposed hai — statute, regulator, policy. Move instrument trace karna hai: kaunsa specific regulation? Statute hai jise configuration satisfied kiya ja sakta hai, ya law required se stricter internal policy? Requirement opinion nahi ke roop mein treat karo — kyunki objection correct hai aur frequently obstruction ke roop mein suni jati hai.

Aur chauta category — woh ek jo objection hi nahi hai: **repeated questions.** Customer ek hi question teenon baar puchta hai. Woh listen nahi kar rahe hain. Abhi tak jo kuch bola gaya usmein woh cheez address nahi hui jise woh worried hain. Answer the worry, not the question.

Surface karna wala diagnostic question yeh hai: **"agar yeh tumhe acceptable ho, to kya true hona chahiye?"** Factual objection test ke saath answer karta hai. Interest objection condition ke saath answer karta hai — usually position suggest kiya hua se chhota. Authority objection who imposed ko name karke answer karta hai.

So: position ke saath respond karo aur argument milta hai. Interest ke saath respond karo aur solution milta hai. Aur paanchwa row — obligation name karne wala objection — wahi hai jo correct hai aur frequently obstruction ke roop mein suni jati hai. Accommodate ho sakta hai yeh decide karne se pehle instrument trace karo.

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "named trade ke bina accepted change ka real example dikha sakte hain?
> **purpose:** change control disciplines practice mein concrete examples.
> **duration:** ~2 min

Change control ke teen examples hain, aur har ek kya sikhata hai.

**Example 1: woh one-field change jo three weeks cost kiya.** Customer operations lead ne export par ek field maanga — reference number. Engineer ne weekly call mein yes keh diya. Kuch bhi likha nahi gaya. Chaar hafte baad, field legacy records par inconsistently populated ho gaya (backfill chahiye), export format change ne downstream reconciliation jo kisi ne mention nahi kiya break kiya (finance team chahiye), aur schedule mein week mein half-day ka unplanned kaam tha jisme aisa kuch nahi tha. Close: customer kehti hai delivery late thi; delivery team kehti hai ki ek change hua tha; change request exist nahi karta. Lesson: **change ka size field ka size nahi hai. Field touch karta hai woh cheez ka size hai.** Aur remedy rigidity nahi hai — change log mein ek-line entry hai, requester ke samne likha gaya: "yes, aur yeh hai record."

**Example 2: concession jo nahi hona chahiye tha.** Sponsor pucha, "Baseline skip kar lete hain — hame roughly pata hai." Delivery team ne yes keh diya, customer khush rakhne ke liye. Pilot run hua. Outcome criterion — "reconciliation two days se one day tak falls" — unfalsifiable ho gaya, kyunki baseline nahi tha. Customer baad mein kehti hai, "pehle se fast hai, lekin kya yeh hamare change tha ya new temp tha?" Kisi ko answer nahi dikha. Lesson: **engagement ability produce evidence remove karta hai change evidentiary grounds pe refused hota hai.** Baseline skip karna, demo data use karna, sabhi ke liye ek saath go live karna — yeh small accommodations ki tarah dikhe hain, aur pilot purpose empty kar dete hain. Yeh effort grounds pe refusal nahi hain, evidentiary grounds pe hain. "Change engagement work kiya yeh pata lagane se possible nahi kar dega, tumhe including." Yeh framework almost always accepted hoti hai.

**Example 3: chaar parts ke saath refusal.** Finance team ne export format change maange. Delivery team ne refuse kiya — lekin bare "no" nahi kehte huye. Woh kehte hain: (acknowledgement) "Aapko reference number chahiye kyunki finance matches pe hai." (boundary) "Export format tumhare reconciliation consume karta hai, isliye badalna uska bhi badal deta hai." (alternative) "Hum field screen par abhi add kar sakte hain, aur export change next window mein format agree pehle karke daal dete hain." (condition) "Agar legacy records pe backfill ho sakta hai, to export change next week fit ho sakta hai." Finance lead accept kar gaye, kyunki unka interest alternative se serve hua aur unhe full request tak jaane ka path tha. Lesson: **chaar parts ke saath refusal usually accepted hoti hai,** kyunki requester interest serve hota hai aur condition unhe batata hai ki apne liye kya maangne ke liye karna hoga. Woh path ke saath chal dete hain, wall nahi.

Teenon mein pattern: change request ka answer moment mein "yes" nahi hai. "Yes, aur yeh hai record." Aur har accepted change kuch buy karta hai — time, committed feature, validation, ya dependency. Trade name karo, ya phir cost kisi doosre vyakti se, baad mein, bina context ke discover hoga.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script mein sthan | Alternative |
|---|---|---|---|
| 1 | "position aur interest mein difference kya hai? Ek jaise lagte hain.**" | Opening ke baad — "objection position hai interest ke upar" se pehle | Alt 1: Analogy |
| 2 | "named trade ke bina accepted change ka real example dikha sakte hain?" | "informal accommodation" ke baad — "relationship spend nahi karte huye no" se pehle | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
