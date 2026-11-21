---
title: FDE-F4.1.3 — Security, Privacy and Compliance — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F4.1.3
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 3
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 8, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.1.3_Security-Privacy-and-Compliance.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F4.1.3: Security, Privacy और Compliance

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F4, Unit 8, Lesson 3 — Security, Privacy और Compliance सिखाती है. एक-एक विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में. व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है.
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है. वैकल्पिक स्คริप्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए. कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं.

---

## मुख्य स्คริप्ट

### शुरुवात — jo kaam kar di deletion

ek learner erasure ka apna adhikaar exercise karta hai. platform use properly karta hai: `users` mein row delete kiya gaya, profile gone, enrolment anonymised, aur request timestamp ke saath complete marked.

chhah hafton baad, ek unrelated payment issue investigate kar raha support engineer transaction reference ke liye logs mein search karta hai. search learner ka **pura email address aur unke employer ki salary structure ke baare mein paraphrased sawaal** return karti hai — debug log line mein captured, tutor call fail hone ke waqt, kyoki error handler socha ki request body diagnosis ke liye useful hogi.

aur tee aur searches, tee aur jagah:

| kahan | kya survive kiya | kyon ki koi expected nahi kiya |
|---|---|---|
| API application log | Email, sawaal ka text | redaction success path par apply hui; exception path whole request serialised |
| Vector index | Embedded sawaal ka text | embeddings derived data hai aur deletion ke scope mein kabhi nahi the |
| Analytics export | Ek din ka CSV, 400 din retained | export ek alag store hai ek alag schedule ke saath jise koi nahi own karta |
| Test fixture | ek real ticket se sanitised-looking example | sanitisation names hata diya lekin identifying detail nahi |

deletion kaam kiya. person nahi gaya, kyoki **record kabhi ek hi jagah nahi tha** — woh developer ne jo socha us jagah aur platform ne jaha use daala us jagah tha.

in chaar stores mein se har ek ek engineer ne real problem solve karne se banaya tha: debug log kyoki failure reproduce hard tha, embedding kyoki tutor ko retrieval chahiye thi, export kyoki dashboard ko history chahiye thi, fixture kyoki bug ko reproduction chahiye thi. **un sab mein se koi bhi us waqt mistake nahi tha jab woh kiya gaya tha.** woh ek-ek karke without ek model kiye gaye the ki personal data kahan jata hai, aur model ye chapter supply karta hai.

[BRANCH: "DPDPA yahan asli mein kya maangti hai? Act ka zikr suna hai — engineering form kya hai?"]
→ वैकल्पिक 1: analogy

### Redaction woh layer fail hoti hai jo aap bhool gaye

DPDPA §8(4) aur §8(5) Data Fiduciary ko appropriate technical organisational measures aur reasonable security safeguards implement karne ki maang karti hain. ye shabd statute hain; engineering form narrower hai aur zyada useful hai:

> **Personal data ko collection ke point par minimise kiya jaana chahiye aur persistence ke har point par mask kiya jaana chahiye jo data ke liye zaroorat nahi hai.**

do clauses hain, aur dono testable hain. minimisation ek schema decision hai. masking ek pipeline decision hai. policy se koi bhi satisfied nahi hota.

AI system CRUD application se zyada jagah mein personal data handle karta hai, aur escape routes uske according less obvious hain:

| Route | ye kaise hota hai | ye kyon miss hota hai |
|---|---|---|
| **Prompt aur context** | retrieved documents personal data contain karte hain aur model provider ke paas bheje jaate hain | provider ko system ke hisse ke roop mein treat kiya jata hai, recipient nahi |
| **Model output** | answer context se personal data paraphrases karta hai | output ko user ka apna data maana jata hai, disclosure nahi |
| **Application logs** | exception handlers request bodies serialise karte hain | success paths ko redaction milti hai; failure paths ko nahi |
| **Traces aur spans** | observability tooling default ke roop mein request aur response payloads record karti hai | tool setup par ek baar configured kiya gaya, jise setup kar raha tha |
| **Test fixtures aur eval items** | real cases ko examples ke roop mein use kiya jata hai | "woh anonymised tha" ek belief hai, check nahi |

pehla row ye domain ke liye specific hai aur architecture change karta hai. F3.2.2 establish kiya tha ki model egress ek boundary hai; privacy consequence ye hai ki **provider ek Data Processor hai, aur personal data uske paas bhejna legal terms attached ek disclosure hai.**

hook ka failure ek general pattern hai: redaction woh jagah apply kiya gaya jahan developer soch raha tha, data likha ja raha tha us jagah nahi. reliable placement **har sink ke boundary par** hai, call site par nahi. control ek scrubbing stage hai sink par, aur ek test jo ek known-personal string ko sink tak nahi pahunch sakta. **test hi artefact hai** — kyoki "redaction kahan apply hui hai?" ka jawab review mein nahi diya ja sakta, aur "canary string log tak pahunchti hai?" ek do-line assertion hai.

tee honest statements, kyoki privacy ke baare mein completeness claim karta hua chapter galat bolega:

- **Pattern-based detectors pattern nahi wale cheez miss karte hain.** ek naam, ek address, ek employer, free text mein ek health condition. Regex Aadhaar-format string aur card number dhundhta hai; ye nahi dhundhta ki "chennai plant mein operations manager jiske wife ki health achhi nahi hai".
- **Pseudonymisation anonymisation nahi hai.** identifier ko token se replace karna ab bhi ek retained field ya ek join se re-linkage allow karta hai.
- **Minimisation masking se better hai.** protect karne ke liye sasti data woh field hai jo aap kabhi collect nahi kiya.

tisra sentence designs change karta hai. stored question-and-answer history ek liability hai ek UX benefit ke saath; benefit worth hai ya nahi liability business decision hai, aur ye explicit kiya jaana chahiye "hame zaroorat pad sakti hai" defaulting ke bajaye.

### Retention: record rehne wala saat jagah

DPDPA §8(7) purpose served ya consent withdrawn hone par erasure ki maang karti hai, aur §12 Data Principal ko erasure ka adhikaar deti hai. engineering consequence ye hai ki **erasure ek operation nahi hai, ye ek inventory hai.** aap jo enumerate nahi kiya uske delete nahi kar sakte, aur enumeration ek data map hai — diagram nahi, ek register jise har entry ke liye owner hai.

ek modern system record ko uske primary table se zyada jagah par store karta hai:

| # | jagah | typical retention | deletion kyon miss karta hai |
|---|---|---|---|
| 1 | Primary database row | purpose khatam hone tak | jo har koi delete karta hai |
| 2 | Application aur access logs | 30–400 din | framework dwara likha gaya, feature se nahi |
| 3 | Traces aur telemetry | 7–90 din | setup par ek baar configured kiya gaya |
| 4 | Backups | 30–365 din | backup restore deleted data ko re-create karta hai |
| 5 | Caches aur derived stores | minutes se indefinite | ephemeral treat kiya gaya, jo ek assumption hai |
| 6 | Vector index aur embeddings | rebuild tak | derived hai, isliye "personal data nahi", isliye bhool gaya |
| 7 | Analytics aur warehouse exports | 1–7 saal | ek alag team ke paas ek alag schedule hai |

is mein do ko ek-ek sentence milna chahiye. **Backups:** backup ek point-in-time copy hai, isliye restore karna legally erased data ko resurrect karta hai. resolution ye hai ki restore par erasure *fir se* apply ki jaaye — F3.2.3 restore drill jo zaroorat hai uska ek documented, tested step. **Embeddings:** instinct ye hai ki vector personal data nahi hai kyoki woh readable nahi hai. ye instinct do baar galat hai — embedding invert kiya ya known text ke against match kiya ja sakta hai, aur woh *chunk* jise built kiya gaya tha woh aksar iske saath rehta hai. derived ka matlab exempt nahi hai.

> **Erasure aapke data map ki property hai. agar aap record rehne wali har jagah ko enumerate nahi kar sakte, to aap uske erase nahi kar sakte — aap sirf woh jagah erase kar sakte hai jo aapko yaad thi.**

### Act jo impose karta hai do schema requirements

do sections prose obligations ke roop mein padhne par columns mein directly translate hote hain:

**§11 — information ka adhikaar.** Data Principal processing ki ja rahi personal data ka summary maang sakta hai, processing activities, aur *data share kiya gaya hai uske saath all other Data Fiduciaries aur Data Processors ki identities.* engineering form ek **processor register hai jo per data subject queryable hai**: konse processors isse person ka data pakda, kaunse instrument ke under, kiske liye.

**§8(6) — breach notification.** Data Fiduciary Board aur affected Data Principals ko personal data breach ke baare mein notify karna chahiye. ye notification window ke andar jawab dene ki maang karta hai, **konse data subjects affect kiye gaye aur unke data ki kaun si categories** — aapke telemetry se.

> **DPDPA ki do obligations, engineering terms mein, index requirements hain: aap processors ko data subject se dekh sake, aur data subjects ko incident se dekh sake.**

### woh launch gate jo engineering ka kaam nahi hai

DPDPA ka cross-border regime F3.1.1 ka subject tha — notified negative list ke saath ek open list, isliye destinations configuration hain. yehan engineering ka addition ye hai ki **instrument traffic se pehle aage aata hai.**

processor relationship ko personal data flows se pehle ek executed data processing instrument ki zaroorat hai, aur ye ek aise gate ka nirman karta hai jiska peculiar property hai: ye ek aisa launch blocker hai jise engineering clear nahi kar sakta. platform ka apna record: launch inference provider ke liye ek compliant processing agreement ke executed hone se pehle gated hai, kisi bhi learner query data flow se pehle, aur constraint gateway par enforce hota hai — route synthetic data se test kiya ja sakta hai, aur real data instrument confirm hone tak blocked rehta hai.

| Element | engineering form |
|---|---|
| Instrument exist karta hai | Release checklist mein ek gate, counsel ke paas owned, engineering ke paas nahi |
| Data uske pehle nahi flow karta | Gateway-level block, documentation note nahi |
| Testing chal rahi hai | ek hi route par synthetic data, taaki readiness legal ke peeche serialise nahi ho |
| processing ka region | ek declared, per data class asserted value |

tisra row woh hai jo programme chalne rakhta hai: "legal signs hone tak test nahi kar sakte" ka alternative hai "synthetic data se test karte hain aur gateway par real data block karte hain", jo dono faster hai aur safer hai.

[BRANCH: "consent boolean ke roop mein store hua tha jisse problem aai ek real example dikha sakte ho?"]
→ वैकल्पिक 2: examples

### Consent as Code

DPDPA §6 consent ki maang karta hai — free, specific, informed, unconditional aur unambiguous, clear affirmative action se diya gaya, purpose ke zaroorat wale data tak limited, aur dene jaise aasane se withdrawable. ek boolean column un mein se koi bhi satisfied nahi karta:

| Requirement | boolean kya record nahi kar sakta |
|---|---|
| **Specific** | ye consent kaunse purpose ko cover karta hai — ek flag purpose ko bind nahi kar sakta |
| **Informed** | person ne actually kis version notice dekha tha |
| **Affirmative** | grant ko constitute kiya kya action tha, aur woh pre-ticked tha |
| **Same aasane se withdrawable** | withdrawal kab aur kaise hua, ya ye ki woh hua hi tha |
| **Necessary data tak limited** | kuch nahi — aur kuch nahi hai ye finding |

engineering form ek **append-only consent event log hai**, jise current state events se derived kiya jata hai, unke saath stored nahi: subject aur purpose, notice version, timestamp aur mechanism, action (grant ya withdraw, dono first-class events ke roop mein), aur evidence ki ek affirmative act hua tha.

do consequences follow karti hain. **Notice version ek first-class field hai.** agar notice materially change hota hai, pehle diya gaya consent ek alag disclosure ke liye tha. **Purpose binding woh hai jisse withdrawal computable hota hai.** "consent withdraw karo" unactionable hai; "purpose X ke liye consent withdraw karo" ek query hai. har derived store ke liye ek rule hai: X ke liye consent withdrawn ho wale records ke liye delete, tombstone ya rebuild.

> **Consent user mein rehne wala state nahi hai. ye specific processing authorise karne wali events ka series hai, aur ye woh purpose tak useful hai jo ise naam deta hai.**

§4 consent ya §7 ke under specified legitimate use par processing allow karta hai. distinction ye determine karta hai ki withdrawal processing rok deta hai: consent ke saath, processing rokni chahiye; legitimate use ke saath, withdrawal apply nahi hota lekin basis record kiya jaana chahiye. failure mode ye hai ki jab consent inconvenient ho jaaye to consent-based processing ke liye legitimate use ko ek escape hatch ke roop mein use karna — ye ek legal judgement hai jo counsel ke paas honi chahiye, cheaper schema chun rahe engineer ke paas nahi.

### compliance surface, ek table mein

| Obligation | Section | engineering artefact |
|---|---|---|
| lawful basis recorded | §4 | §7 ground, har processing activity basis field |
| notice diya gaya, versioned | §5, §6 | notice version consent event ke saath stored |
| consent as events, purpose-bound | §6 | mechanism evidence append-only log |
| purpose-end ya withdrawal par erasure | §6, §8(7), §12 | saat-jagah deletion, post-restore step, derived-store rule |
| security safeguards | §8(4), §8(5) | sink par redaction canary test; access control; encryption |
| breach notification | §8(6) | subject-by-incident index; timing measured |
| children's data | §9 | age assurance, aur koi bhi behavioural tracking ya targeted advertising nahi |
| processor disclosure | §11 | processor register per subject queryable |
| correction | §12 | audit ke saath mutable; correction khud recorded |
| grievance | §13 | clock wale route, email address nahi |
| cross-border destinations | §16 | routing as configuration, per data class asserted |

do rows mein cautions hain. **Children's data (§9)** child ka age十八岁 rakhta hai aur children ke liye directed tracking, behavioural monitoring aur targeted advertising prohibit karta hai — ek learning product ke liye ye edge case nahi hai, aur engineering sawaal ye hai ki age assurance real hai aur kya analytics pipeline ke paas "track nahi kiya jaana chahiye" ka category hai. **SDF designation (§10)** government ke dwara impose kiya jata hai, chosen nahi, aur DPIA, India-based DPO aur ek independent annual audit lata hai. design consequence anticipatory hai: DPIA zyada sasta hai agar data map, processor register aur retention schedule pehle se hi artefacts ke roop mein exist kar rahe hain.

### woh jo important hai

> **aap jo enumerate nahi kiya uske delete nahi kar sakte, aur jo aap dhundh nahi sakte unhe notify nahi kar sakte.**

hook ka deletion capable tha aur person raha, kyoki record ek row nahi hai — woh ek row hai har copy ke saath jo system acche reasons se banaya tha. ye chapter ka poora apparatus is sentence se follow karta hai: data map, owner wale retention schedule, sink-level redaction test, post-restore step, consent event log, do indexes.

aur ye jo professional habit hai ye install karta hai woh jurisdiction change se survive karta hai: **jab koi obligation duty ke roop mein likha jaata hai, to pucho ki aap us duty ko discharge kiya kaise, phir artefact banao.** retention policy jiske saath deleting job nahi hai, canary test ke bina redaction function, contract folder mein processor list — har ek aisi claim hai jiske peeche koi test nahi hai. privacy work mein, untested claim woh hai jise jor se padha jayega.

### closing — F4.2.1 se pehle kya sochna hai

teen sawaal:

1. DPDPA §8(4) aur §8(5) do engineering rules ban jaate hain. woh kya hain, aur kaun schema decision hai pipeline decision kaun hai?
2. backup restore legally erased data resurrect kya karega, aur kya step restore drill ko safe banati hai?
3. §6 ke under boolean column consent nahi rakh sakta kya vajah se, aur kya withdrawal ko computable banati hai?

F4.2.1 — Logs, Metrics and Traces — se pehle: ye chapter ne jo observability constrain kiya hai — kya record kiya ja sakta hai, aur kya zaroorat hai — evaluation, release gates aur incidents dono ke depend karne wale evidence ban jati hai.

---

## वैकल्पिक 1: analogy

> **trigger:** "DPDPA yahan asli mein kya maangti hai? Act ka zikr suna hai — engineering form kya hai?"
> **purpose:** landlord-tenant analogy se DPDPA engineering consequences samjhana.
> **duration:** ~2 min

is tarah socho. privacy obligation landlord ke duty ka tenant ke liye wahi hai jaise. law kahta hai ki landlord tenant ki personal information safe rakhni hai, lease khatam hone par deposit return karni hai, aur tenant ko batana hai ki flat ki chavi kaunse aur logon ke paas hai.

lekin ye baat hai — law duties ke terms mein likha gaya hai, landlord actual mein kya karta hai is terms mein nahi. engineering form woh hai jo actual mein hota hai. "personal information safe rakhna" ban jata hai: tenant ka phone number public noticeboard par nahi likhna, mail ko table par nahi chhodna jahan koi bhi read kar sake. "lease khatam hone par deposit return karna" ban jata hai: tenant jaane par flat khaali karna — sirf unke posters hatana nahi, balki unke samaan ko drawer se, cupboard se, basement storage unit se, aur attic backup box se hatana.

deletion story yahi hai. learner ne platform se apne data erase karne ko kaha — lease khatam karne. platform ne database mein row delete kiya, jo tenant ke posters hatane jaisa hai. lekin data log mein bhi tha (landlord ne likha hua note), embedding store mein bhi tha (maintenance team ke liye key ka copy), analytics export mein bhi tha (accounts office ko spreadsheet), aur test fixture mein bhi tha (problem dikhane ke liye model flat). person nahi gaya, kyoki record kabhi ek hi jagah nahi tha.

aur landlord analogy consent wale bhaag ko bhi samjhati hai. boolean consent flag lease par "tenant agrees" wala ek single checkbox jaisi hai. lekin DPDPA §6 specific consent ki maang karta hai — tenant *kis cheez* ke liye agree karta hai? informed — lease terms ki *kis version*? affirmative — tenant actually sign kiya, ya woh pre-ticked tha? aur same aasane se withdrawable — tenant ek hi door se andar aaya tha wahi door se bahar nikal sakta hai? checkbox ye kya bhi record nahi kar sakta. engineering form ek event log hai: tenant har baar consent de ya wapas le, kis purpose ke liye, notice ke kis version ke under, kya action se. consent tenant mein rehne wala state nahi hai — ye specific cheez authorise karne wali events ka series hai.

to sawaal "ham compliant hai?" is sense mein nahi hai document hone ka. sawaal hai "duty ko discharge kiya ye prove karne wali artefact kya hogi?" — aur phir us artefact ko banao.

---

## वैकल्पिक 2: examples

> **trigger:** "consent boolean ke roop mein store hua tha jisse problem aai ek real example dikha sakte ho?"
> **purpose:** production mein privacy aur consent failures ke concrete examples.
> **duration:** ~2 min

privacy aur consent failures ke tee examples hain, aur har ek kya sikhata hai.

**example 1: boolean jise withdraw nahi kiya ja saka.** ek learning platform ne user record par ek single `consent = true` boolean column store kiya. learner ne marketing emails ke liye consent withdraw kiya. support engineer ne boolean false par flip kiya — aur learner ko emails ruk gaye. lekin system ke paas koi record nahi tha ki consent *kaun si* purpose ko cover karta tha, learner ne kis notice version dekhi thi, ya *kab* withdrawal hui thi. mahino baad, learner ne pucha ki §11 ke under platform uske paas kya data hai. platform user row produce kar sakta tha, lekin ye nahi keh sakta tha ki consent kaun si purposes ko cover kiya tha, konse processors ne unka data pakada tha, ya withdrawal analytics export tak pahunchi thi ya nahi. boolean ne record kiya ki ek decision exist karta tha, lekin ye nahi ki decision kiske liye tha. lesson: consent state nahi hai, purpose binding wale event log hai.

**example 2: deletion jo vector index chhod gai.** ek knowledge-base assistant ne user queries ko embeddings ke roop mein vector index mein store kiya retrieval ke liye. user ne erasure ka adhikaar exercise kiya. platform ne user row delete kiya, profile, aur enrolment. chhah hafton baad, support engineer ne user ka sawaal paya — embedded aur raw text nahi tha lekin context se identifiable — vector index mein reh raha tha. "derived data personal data nahi hai" ye belief thi jisse woh deletion scope se bahar rakhne diya gaya tha. lesson: derived ka matlab exempt nahi hai; embedding reconstructable hai, aur built gaya chunk aksar iske saath rehta hai.

**example 3: backup jise erased data wapas aa gaya.** ek SaaS platform ne nightly backups chalaye. user ne account delete kiya aur row erase hua. tee hafton baad, database failure ne most recent backup se restore karna forced kiya — aur user ka row reappear ho gaya, kyoki backup snapshot erasure se pehle liya gaya tha. platform ke paas koi post-restore erasure step nahi tha, isliye disaster recovery exercise bhi ek privacy incident tha, jise us person ne paya jiska data wapas aa gaya tha. lesson: backup ek point-in-time copy hai, isliye restore legally erased data ko resurrect karta hai; restore par erasure fir se apply honi chahiye, documented aur tested step ke roop mein.

teenon mein pattern: failure document ka kami ya bada actor nahi tha. woh ek aisa system tha jo decision ko record karta tha lekin uska scope nahi, primary store delete karta tha lekin derived store nahi, ya backup restore kiya bina erasure ko wapas apply karta tha — kyoki obligation intention mein reduce ki gayi thi artefact mein nahi, aur har ek use ki zaroorat ke waqt paya gaya.

---

## branching points का सारांश

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "DPDPA yahan asli mein kya maangti hai? Act ka zikr suna hai — engineering form kya hai?" | Opening ke baad — "Redaction woh layer fail hoti hai jo aap bhool gaye" se pehle | alt 1: analogy |
| 2 | "consent boolean ke roop mein store hua tha jisse problem aai ek real example dikha sakte ho?" | "woh launch gate jo engineering ka kaam nahi hai" ke baad — "Consent as Code" se pehle | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
