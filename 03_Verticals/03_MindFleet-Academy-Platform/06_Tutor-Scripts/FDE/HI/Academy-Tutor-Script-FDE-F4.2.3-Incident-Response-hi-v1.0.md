---
title: FDE-F4.2.3 — Incident Response — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F4.2.3
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 6
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 9, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.2.3_Incident-Response.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F4.2.3: Incident Response

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F4, Unit 9, Lesson 3 — Incident Response सिखाती है. एक-एक विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में. व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है.
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है. वैकल्पिक स्คริप्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए. कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं.

---

## मुख्य स्คริप्ट

### शुरुवात — woh theory jo fix ban jati thi

learning platform pe ek administrator route HTTP 500 return karne lagti hai. administrator login kar sakta hai, learner-facing product use kar sakta hai, modules browse kar sakta hai aur lessons complete kar sakta hai. sirf student-provisioning page fail hota hai.

ek ghante ke andar team ke paas ek theory hai, aur ye achha theory hai. platform ka user table mein row-level security policies hain jo helper functions ko call karti hain caller administrator hai ya trainer hai ye determine karne ke liye. ye helpers same table query karti hain. ek specific mitigation ke bina — helpers ko elevated rights aur fixed search path ke saath run karne se — ye pattern recursive policy evaluation cause karta hai, aur ek multi-user tenant pe database stack-depth failure produce kar sakta hai. mitigation ek known migration hai, aur symptom match karta hai: ek route, tenant-wide query, baaki sab theek.

**Woh pehle se apply ho chuki thi.** production ke against read-only verification ne dekha ki migration present hai, migration range repository ke saath sync hai, pending migrations zero hai, aur dono helper functions pehle se hi elevated-rights aur fixed-search-path properties carry kar rahi hain theory ki zaroorat thein. theory sirf unproven nahi thi; woh disproved thi, minutes mein gather ki gayi evidence se.

near-miss ye hai. plausible remediation — pending migration apply karna, ya functions hand-edit karna, ya **error jaane ke liye row-level security weak karna** — ek production database par apply hogi woh cheez fix karne ke liye jo toot nahi hui thi. in tee mein se do actions difficulty se reversible hain. tee-sa number ek security regression hai, incident ke dauran deliberately introduced, achhe theory wale capable logon se.

> **woh hypothesis jo symptom explain karta hai woh uske caused ki evidence nahi hai. dono ke beech ki doori, kisi bhi cheez ko change karne se pehle, ek query hai, read-only run.**

evidence jo akhir mein dikhi woh narrow thi: route ne upstream authentication service ko call kiya aur response ek bare array hai ye assume kiya, jabki production wrapped object return kar sakta tha. wrapper ko list ke roop mein iterate karna, response assembled hone se pehle throw kar diya, aur route ne exception ko 500 mein convert kar diya. database mein kuch bhi galat nahi tha.

ye chapter ka arc hai: **bai extended outages hard problem se caused nahi hote hain. woh confident wrong diagnosis ko act kiya jaane se, aur uske baad undo ka kaam kiye jaane se hote hain.**

[BRANCH: "incident aane pe pehla kaam kya hai? cause hunt shuru karte ho?"]
→ वैकल्पिक 1: analogy

### scope pehle cause se

09:40 pe team cause chahti hai. professional sequence scope pehle hai, kyoki scope ye determine karta hai ki aapki pressure kahan hai, kya batana padega, aur kya cause hunt calmly chal sakta hai.

| scoping sawaal | ye jawab deta hai | ye galat karne ka cost |
|---|---|---|
| **kya affect hua hai?** | surface, concretely | customer jo experience nahi kar raha us symptom fix karna |
| **kaun affect hua hai?** | ek population, ya "abhi tak nahi bata sakte" | galat logon ko notification bhejna, ya koi nahi bhejna |
| **kab se?** | timestamp, minute tak | wrong window par root-cause search |
| **ye aur zyada kharab ho raha hai?** | trend | slow bleed ko steady state treat karna |
| **kya abhi bhi kaam kar raha hai?** | verified remainder | ek aisi cheez disable kar dena jo theek thi |

aakhri row woh hai jo pehle ghante ka sabse valuable artefact banati hai: **what still works ka ek surface-by-surface statement.** incident mein, learner path assume nahi kiya gaya tha ki woh unaffected hai, woh *verified* hui thi — authentication, dashboard, module aur lesson access, aur ek complete lesson sab independently check kiye gaye the jab administrator route fail ho rahi thi.

> **"ye isolated hai" ek claim hai jab tak har ek surface check nahi hua. fir woh ek finding ban jati hai, aur ye woh finding hai jo aise incident ko escalate rok deti hai jo escalate ki zaroorat nahi hai — aur zyada important hai, aise incident ko miss rok deti hai jise zaroorat hai.**

severity aksar wrong signal se assign ki jati hai: status code, stack trace, channel ka noise. sahi input ek person ka consequence hai. incident moderate band mein hai, aur uska record wahi kehta hai — *operator workflow impaired, learner path unaffected* — error ke roop mein describe kiye bajaye affected surface ko naam dete hue. woh sentence tee cheezein ek saath kar rahi thi: response tempo set ki, team ko bata rahi thi ki kya customer ko interrupt karna hai, aur ye define kar rahi thi ki kya regression kaisi escalate worth hogi.

do failure modes correct behaviour ke aage-peeche hain. **Under-scoping:** failing route ko problem ki extent maan liya jata hai kyoki ye report kiya gaya ek waqt thi. remedy verified surface ki list hai, aur symptom se reasoning ke bajaye usko check karne ki discipline hai. **Over-scoping by association:** recent wahi system jo same system touch kiya woh sab suspect kiya jata hai, jo incident ko deployment review mein badal deta hai. remedy timestamps ke saath evidence hai: first failure se pehle kya change hua, nahi uske aas-paas kya change hua.

ye dusra hai ki release identity telemetry (F4.2.1) ka worth hai. "ye release ke saath shuru hua?" ek query mein jawab woh do ghante argument ko collapse kar deta hai ek fact mein.

### remediate se pehle hypothesis verify karo

incident ke dauran remediation ek live system par ek action hai, aur uncertainty ke under actions ek specific cost asymmetry rakhte hain: **hypothesis ko verify karna minutes leta hai aur reversible hai; galat hypothesis par act karna hours leta hai aur woh nahi ho sakta.**

| action | agar hypothesis sahi hai | agar woh galat hai |
|---|---|---|
| production par read-only query | cause confirm karta hai, minutes | kuch confirm nahi karta, minutes, koi nuksaan nahi |
| migration apply karna | fix kar sakta hai | ek production schema bina kisi reason ke change karta hai |
| function hand-edit | fix kar sakta hai | production ko uski definition se diverge kar deta hai (F3.2.3 ka drift) |
| access control weak karna | symptom unblock kar sakta hai | security regression, deliberately introduced |
| error chhupane ke liye frontend patch | woh chhupat hai | **failure unobserved continue karti hai** |

aakhri row ye hai jise rule ke roop mein memorise hona chahiye kahan caution nahi: **failure ko suppress karna fix nahi hai, aur woh ek visible incident ko invisible mein badal deti hai.** client failure gracefully present kar sakti hai — ye product decision hai — lekin woh kabhi bhi success report nahi kar sakti jo woh nahi mili thi.

### verification standard

hypothesis verify kiya jata hai jab **ek read-only observation jise alag taraf se aana possible tha** ye support karta hai. tee properties:

| Property | kyon |
|---|---|
| **Read-only** | incident ka waqt aapke diagnostic ne state change kiya ye discover karne ka jagah nahi hai |
| **Falsifiable** | query ke paas theory ko disprove karne ki kshamata honi chahiye; warna woh confirmation ritual hai |
| **Recorded** | queries aur unka results record mein rehna chahiye, agla person unhe repeat nahi karega |

> **verification ka maqsad apne explanation confirm karna nahi hai. ye aapke explanation ko sasti mein marne ka ek chance dena hai.**

### jab theory disproved ho jaaye, systematically widen karo search

disproved theory ke baad failure mode guesswork mein drift hai, jahan har naya candidate plausibility se choose kiya jata hai structure ke bajaye. remedy ek checklist hai jo request path ko ek khaas order mein walk karta hai:

| Layer | sawaal | typical findings |
|---|---|---|
| Entry | authorization is route pe intended behave kar raha hai? | dusri routes se route ka claim ya role check differ karta hai |
| Data boundary | tenancy context bound hai, aur query uske saath carry karta hai? | F3.1.3 ka missing predicate |
| Query | query ek shape ya constraint assume karta hai? | ordering, nulls ya cardinality ka assumption |
| Dependencies | ye route kya call karta hai jo doosri nahi? | upstream service, aur uski response contract |
| Assembly | response kahan construct kiya jata hai, aur kya throw kar sakta hai? | fetch aur serialise ke beech ek unguarded assumption |
| Conversion | exception status code kahan hua? | ek catch-all jo category ke bina 500 report karta hai |

teeno aur chhahte rows woh hain jha incident actually rehti thi — route ne upstream authentication service call kiya, aur assembly step ne jo aaya uski shape assume ki. path ko ek order mein walk karna ek pass mein us tak pahunchega, aur plausibility-driven guessing ke doosre round se sooner pahunchega.

**ye diagnostic worth carry karne hai:** jab theory expire ho jaaye, to "aur kya ho sakta hai" puchna nahi hai. puchna hai "ye route kya karta hai jo working routes nahi karte" — kyoki working routes ek control group hain, aur woh pura waqt wahi rahi thin.

### upstream contract woh hypothesis hai jo aap kabhi nahi likhte

deeper lesson invisible assumptions ke baare mein hai jo kabhi stating nahi kiye jaane ki vajah se. route ne assume kiya ki uski dependency list return karta hai. woh route ke test kiye gaye environments mein list return karna tha, aur production mein object, aur koi bhi test uske catch nahi sakta tha kyoki tests bhi wahi list supply karti thin.

**apne control nahi kiye hui cheez ko kisi ko call karne se ek unverified hypothesis contract ke baare mein.** tee practices exposure kam karti hain, aur un mein se koi bhi exotic nahi hai: **boundary par normalise karo** — documented shapes ko accept karo, jo nahi hain woh reject karo; **response ke bajaye field fail karo** — incident ka fix optional email lookup ko non-fatal banata hai aur placeholder return karta hai. ek optional enrichment degrade hona chahiye; ek required field fail hona chahiye. ye decide karna design ka kaam hai, aur uske *baad* incident mein karna pressure ke under karna hai; **verify kiya ja sakne wala type ke bajaye expected type pe trust nahi karna chahiye.**

> **ek optional dependency jo whole response fail kar sakta hai woh ek bug ke costume mein aai hui design defect hai.**

[BRANCH: "ek aisa incident ka real example dikha sakte ho jisme obvious theory galat thi?"]
→ वैकल्पिक 2: examples

### incident honest mein closing karna

remediation ko form ke roop mein study worth hai, kyoki woh average incident fix se zyada disciplined hai:

| Element | ye kya kiya | ye generalise kyon karta hai |
|---|---|---|
| **boundary par normalise** | anki hui do response shapes ko accept kiya | aap apne control nahi kare hui contracts drift karti hain; drift ko ek jagah absorb karo |
| **validate aur filter** | malformed entries ko trust karne ke bajaye discard kiya | partial data exception se better hai |
| **optional field degrade** | email lookup failure ke liye placeholder, failure nahi | optional enrichment response fail nahi kar sakti |
| **sirf implicated cheez change** | koi bhi database, schema, access-control ya client change nahi | chaar layers change karne wala fix kuch bhi naam nahi de sakta |
| **release path se ship karo** | built, gated, named version deployed, prior version retained | F4.2.2 ka poora argument, pressure ke under apply kiya gaya |
| **verification ke baad accept karo** | route success return kiya, search kaam kiya, unauthenticated case abhi bhi refuse kiya, regressions check kiye | acceptance evidence hai, deployment message nahi |

chhahte row woh hai jo incident ke dauran hold karna hardest hai, aur woh woh hai jo incident ke baad diagnosable banati hai. **chaar cheezein change karne wala fix kuch bhi naam nahi de sakta.**

incience system kaam karna se close nahi hota. woh advance mein likhi hui criteria ko satisfy karke close hota hai, kyoki system kaam karta hai woh waqt har kisi ka attention evaporate hota hai. closure list mein environmental facts, failing operation approved account ke liye success return karna, secondary operation (search) error ke bina kaam karna, unauthenticated case abhi bhi refuse karna, unaffected surfaces apne smoke checks pass karna, log incident ki signature record nahi kar raha, aur — jo records sabse jaada omit karti hain — ek aisi deferred criterion ko separately verify kiye bina chhoda jaana hai.

> **ek incident jise ek naam diya hua residual risk ke saath close kiya jaaye woh woh cheez ke saath close kiye jaane wale incident se zyada trustworthy hai, kyoki doosra aksar dekhne ka decision nahi hai.**

record ke teeno audiences hain aur ek test hai. test hai: **koi anjaan insaan ye reconstruct kar sakta hai ki ye kaise hua, aur kya kiya gaya aur kya nahi kiya gaya?** ek aisa record jo "v18 deploy karke fix kiya" kehta hai woh ispe fail karta hai. ek aisa record jo kehta hai ki theory X thi, use khatam karne wali evidence Y thi, cause Z tha, fix sirf W change kiya, aur ek capability abhi bhi verify nahi hui hai, woh pass karta hai.

### woh jo important hai

> **incident ka sabse expensive hissa aksar defect nahi hai. woh confident wrong diagnosis hai, aur uske undo ka kaam hai.**

incident ki theory plausible thi, known failure class se match karti thi, aur ek aisi remediation ko point karti thi jo production database change kar degi aur — uske worst form mein — error jaane ke liye access control weak kar degi. property read-only query, touched hone se pehle run kiye, ek single pass mein uske khatam kar diya.

ye hai woh habit jiske taraf ye strand chhah chapters se build ho rahi thi. evaluation ne aapko system kabhi achha hai ye jaanne ki kshamata di. observability ne aapko puchna sikhaya ki kya ho raha hai. release discipline ne aapko batana sikhaya ki kya chal raha hai aur wapas jaana possible hai. incident response woh jagah hai jahan tee dono time pressure ke under use kiye jaate hain, tired logon se — aur uske baad jo bhi survive karta hai woh ek aise method hai jo advance likha gaya hai aur aisi evidence hai jise check kiya ja sake arguments ke bajaye.

### closing — strand F4 ka end

teen sawaal:

1. incident ka pehla sawaal kya hai, aur "why" nahi "who" kya vajah se hai?
2. verification check ko tee properties kya honi chahiye, aur suppressed failure kabhi bhi fix nahi kya vajah se?
3. ek incident jise ek naam diya hua residual risk ke saath close kiya jaaye woh all-green close se trustworthy kya vajah se hai?

**Strand F4 ka end — Evaluation, Safety and Observability.** Chhah lessons. **Next: Strand F5 — Consulting and Customer Delivery,** chhah lessons tee units, jahan programme ka technical sab kisi kaam wale engagement mein convert ho jayega: workflow evidence interview, opportunity framing, scoping, audience communicating, objections handling, aur value proving.

---

## वैकल्पिक 1: analogy

> **trigger:** "incident aane pe pehla kaam kya hai? cause hunt shuru karte ho?"
> **purpose:** medical triage analogy se scope-before-cause samjhana.
> **duration:** ~2 min

is tarah socho. ek patient emergency department aata hai. doctor pehla kaam CT scan order karna aur cause hunt nahi karta. pehla kaam triage hai: patient breathe kar raha hai? heart beating hai? conscious hai? pulse, blood pressure, pain level kya hai? woh scope hai — ye kitni urgent hai, kya affect hua hai, aur kya abhi bhi kaam kar raha hai.

cause ke baad hi doctor sochta hai. engineering mein bhi wahi reason hai: scope pressure determine karta hai, kya bataya jaana chahiye, aur kya cause hunt calmly chal sakta hai. agar aap cause hunt shuru kar dete ho bina pata lgaye ki kya affect hua hai, to aap symptom fix kar sakte ho jo customer experience nahi kar raha tha — ya, zyada bura, aap galat logon ko notification bhej sakte ho, ya koi nahi bhej sakte.

paanch scoping sawaal triage ka form hain: kya affect hua hai, kya affect hua hai, kab se, ye aur kharab ho raha hai, aur kya abhi bhi kaam kar raha hai. aakhri — what still works — pehle ghante ka sabse valuable artefact banata hai. incident mein, learner path assume nahi kiya gaya tha ki woh unaffected hai. ye verified hui: authentication, dashboard, modules, lessons — admin route fail ho rahi thi uske dauran har ek independently check kiya gaya. "ye isolated hai" ek claim tha jab tak har ek surface check nahi hua; fir woh ek finding ban gayi.

aur severity consequence se assign ki jaati hai, error se nahi. broken arm wala patient emergency nahi hai agar heart theek hai; chest pain wala patient emergency hai, symptom minor lagne par bhi. incident moderate band mein hai kyoki ek operator workflow impaired tha aur learner path unaffected tha — aur woh sentence response tempo set ki, team ko batayi ki customer ko interrupt karna hai ya nahi, aur regression kaisi escalate worth hogi ye define kiya.

to sequence hai: scope pehle, fir cause. kyoki scope galat karne ka cost — wrong fix, wrong notification, missed escalation — cause dhundhne se pehle hi dena padta hai.

---

## वैकल्पिक 2: examples

> **trigger:** "ek aisa incident ka real example dikha sakte ho jisme obvious theory galat thi?"
> **purpose:** incident-response failures aur disciplines ke concrete examples.
> **duration:** ~2 min

incident-response situations ke tee examples hain, aur har ek kya sikhata hai.

**example 1: woh theory jo already apply ho chuki thi.** administrator route HTTP 500 return karne lagi. team ke paas strong theory tha: recursive row-level security policy evaluation database stack-depth failure, known migration fix ke saath. act karne se pehle, unhone production par read-only checks chale — aur paya ki migration pehle se hi apply ho chuki hai, range sync hai, pending nahi hai, aur helper functions pehle se hi required properties ke saath hain. theory minutes mein disproved ho gayi. plausible remediation — migration dobara apply karna, ya security policy weak karna — production database ko toot nahi hui cheez fix karne ke liye change kar dega. lesson: symptom explain karta hua hypothesis caused ki evidence nahi hai; dono ke beech ki doori ek read-only query hai.

**example 2: suppressed failure.** model-gateway timeout tutor errors cause kar raha tha. ek developer ne frontend patch kiya friendly message dikhane ke liye error ke bajaye, taaki support queue chup ho jaaye. gateway timeout continue hui, lekin koi nahi dekh raha tha — failure unobserved continue hui. weeks baad, ek learner ko ungrounded answer mili kyoki system parametric memory mein fallback ho gaya tha kisi indication ke bina. lesson: failure ko suppress karna fix nahi hai; ye visible incident ko invisible mein badal deti hai. client failure gracefully present kar sakti hai, lekin success report kar sakti hai jo woh receive nahi ki thi kabhi bhi nahi.

**example 3: unverified upstream contract.** route ne upstream authentication service ko call kiya aur response bare array hai ye assume kiya. test environments mein woh list return karta tha; production mein wrapped object. wrapper ko list ke roop mein iterate karna, response assembled hone se pehle throw ho gaya, aur route ne exception ko 500 mein convert kiya. koi bhi test iske catch nahi sakta tha, kyoki tests bhi wahi shape supply karti thin. fix ne boundary par anki hui do observed shapes normalise kiya, optional email lookup ko non-fatal banaya taaki failure placeholder degrade de sake 500 ke bajaye — aur aur kuch nahi change kiya — koi bhi database, koi bhi schema, koi bhi access control, koi bhi client nahi. lesson: aapke control nahi karne wali cheez ko call karna contract ke baare mein ek unverified hypothesis hai; boundary par normalise karo, aur har field ke liye decide karo ki failure degrade karni hai ya fail karni hai.

teenon mein pattern: incident ka expensive hissa defect nahi tha. woh confident wrong diagnosis aur uske undo ka kaam tha — ek aisi theory jo pehle se disproved thi, ek failure jo fix ke bajaye suppress hui, ek contract jo assume kiya gaya verified ke bajaye — aur har ek aise waqt par paya gaya jab uski zaroorat thi.

---

## branching points का सारांश

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "incident aane pe pehla kaam kya hai? cause hunt shuru karte ho?" | Opening ke baad — "scope pehle cause se" se pehle | alt 1: analogy |
| 2 | "ek aisa incident ka real example dikha sakte ho jisme obvious theory galat thi?" | "upstream contract woh hypothesis hai jo aap kabhi nahi likhte" ke baad — "incident honest mein closing karna" se pehle | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
