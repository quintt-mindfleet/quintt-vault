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
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.2.2_Scope-Objections-and-Change-Control.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# टीचर स्क्रिप्ट — F D E-F5.2.2: scope, objections and change control

> **यह स्क्रिप्ट क्या करता है:** Voice tutor teaching F D E Strand F5, Unit 11, Lesson 2 — scope, objections and change control सिखाता है। बातचीत के one-on-one teaching style। explanation, connection, code से material real लगने लगता है।
>
> **कैसे उपयोग:** Main script पहले teaching है। Alternatives branching points पर trigger होते हैं, जब छात्र को अलग angle चाहिए। Code examples सभी भाषा संस्करणों में अंग्रेज़ी में हैं।

---

## MAIN SCRIPT

### शुरुआत — woh change jo kisi ne record nahi kiya

Customer operations lead, weekly call में, एक छोटी cheez maangta है: export में customer के own reference number साथ system का भी होना चाहिए।

यह reasonable request है। छोटी है। Call में engineer yes kehta है, क्योंकि one-field change के लिए na kehna absurd होगा, और क्योंकि alternative process के baare में baat करना होगी jo change से lambi होगी।

कुछ भी likha नहीं गया। Field add ho गया। यह half a day लेता है, jo problem नहीं है।

Problem चार hafte बाद आता है, teenon instalments में। Field legacy records पर inconsistently populated ho jata है, इसलिए backfill चाहिए, jise data decision चाहिए, jise customer finance team चाहिए। Export format badh jata है, downstream reconciliation break ho jata है jo customer mention नहीं किया क्योंकि किसी ne पूछा नहीं की export कौन consume करता है। और original schedule, jisme slack थी bilkul नहीं, अब week में half-day का unplanned kaam है jisme aisa कुछ नहीं था।

Close पर, customer project manager kehta है की delivery late थी। Delivery team kehti है की एक change हुआ था। Change request exist नहीं करता, इसलिए discussion memory के baare में है, और memory वह vyakti के लिए favour करती है jise kaam करने के लिए नहीं पूछा गया था।

> **एक change का size field का size नहीं है। यह field jo cheez touch करता है उसका size है, और waqt nod के us moment पर किसी को नहीं pata.**

[BRANCH: "position aur interest mein difference kya hai? Ek jaise lagte hain."]
→ Alternative 1: Analogy

### Objection position hai interest ke upar

Almost har objection **position** के roop में आता है — objector क्या चाहता है उसकी statement — और almost har position एक **interest** का stand-in है — वह cheez jo वह protect कर रहा है। Position के साथ respond करना argument produce करता है; interest के साथ respond करना solution produce करता है।

| Position, stated | Interest, unstated |
|---|---|
| "हमारे data quality के साथ यह kabhi work नहीं karega." | "यह fail होगा to main blame किया jaunga, और jab यह live ho jayega to main rok नहीं सकता." |
| "Hame existing system में यह चाहिए, नए में नहीं." | "मेरा team और tool absorb नहीं कर सकता, और main headcount justify नहीं कर सकता." |
| "Pilot whole organisation होना चाहिए, एक team नहीं." | "एक छोटा pilot ignore किया jayega, और main इससे matter करने पर credibility stake किया है." |
| "Hame पहले से ही aise kaam करने वाला report है." | "यह मेरे kaam पर judgement की तरह lag रहा है." |
| "यह individual action तक auditable होना चाहिए." | "मेरे पास एक obligation है jo current design के under discharge नहीं ho सकता, और main इसके लिए accountable hoon." |

Paanchwa row वह है jo recognize करना important है, क्योंकि यह wahi objection है jo **correct** है और frequently obstruction के roop में suni jati है। Obligation name करने वाला position usually instrument पर grounded होता है — statute, regulator direction, internal policy — और F5.1.1 का discipline apply होता है: accommodate ho सकता है यह decide करने से पहले instrument trace करें। Frequently यह sound से कम cost होता है, और occasionally यह whole point है।

### teen kinds of objection, teen alag moves

Not all objections same kind हैं, और एक को doosre के roop में treat करना conversation waste करता है:

| Kind | यह क्या है | Move |
|---|---|---|
| **Factual** | Duniya के baare में claim, गलत ya सही | Test करें — सही है to immediately concede, गलत है to evidence produce करें |
| **Interest** | Objector protect कर रहा है किसी cheez के baare में concern | वह smallest accommodation khoojo jo us interest को protect करता है |
| **Authority** | Elsewhere से objector पर imposed constraint | Instrument trace करें; requirement के roop में treat करें, opinion के नहीं |

Diagnostic follow-up question है: **"अगर यह tumhe acceptable ho, to क्या true होना चाहिए?"** Factual objection test के साथ answer करता है। Interest objection condition के साथ answer करता है — usually original position suggest किया हुआ से छोटा। Authority objection who imposed को name karke answer करता है।

Chauta category objection ही नहीं है, और इसके साथ confusion expensive है:

| Not an objection | यह sach में क्या है |
|---|---|
| Meeting में silence, private में resistance | Unstated interest, usually objector के consequences के baare में |
| Repeatedly पूछा गया question | Concern answer नहीं हुई, address किया गया kitne baar ho |
| Conversation बिना sponsor तक escalation | Delivery ne recognize नहीं किया stake, वह जगह suni jati है |

Repeated questions most common और most misinterpreted हैं। यह sign नहीं है की objector listen नहीं किया; यह sign है की abhi तक jo कुछ bola गया उसमें वह cheez address नहीं हुई जिसके baare में वह worried है। **Answer the worry, not the question.**

### tone content nahi hai

Objections heat के साथ आते हैं, और heat usually objector exposure के baare में है delivery के baare में नहीं। Professional response do alag से separate करता है, thought में पहले speech में:

| Delivered as | Containing | Response |
|---|---|---|
| Group में sharp question | Legitimate factual challenge | Group में fully और answer करें; sharpness address नहीं करना jaruri है |
| Concerns की lambi list | Do real ones और पाँच rehearsed | Do name करें, और यह kehna: "यहाँ do हैं jo load-bearing लगते हैं" |
| Absolute refusal | Specific condition | "अगर hum X कर देते to क्या objection खत्म ho jata?" |
| Delivery team पर personal criticism | Usually accountability के baare में fear | Interest तक le jao: "अगर यह fail हुआ to tumhare लिए क्या होगा?" |

वह last question uncomfortable है और यह wahi है jo work करता है। यह competence के dispute को exposure conversation में convert करता है, jo objector actually चाहता है और shuru नहीं कर सकता।

### facts pe fast concede, structure ke saath refuse

अगर objection factually correct है, immediately completely keh do, और phir यह batao की यह क्या badalta है। Isme delay madad करता है aisa कोई version नहीं है।

Early concession credibility deposit है। Defence के बाद extracted concession defeat है, और objector और har एक dekhne वाला ise remember करता है। Early concession possible है F5.2.1 unverified list के पहले: jo team not verified items itemised कर chuki है वह concession कर सकती है बिना delivery concede किए।

Boundary सिर्फ़ name करने वाला refusal unwillingness के roop में suni jati है। Professional refusal के चार parts हैं:

| Part | Content | Example |
|---|---|---|
| **Acknowledgement** | Request क्या है उसके terms में | "आपको reference number चाहिए क्योंकि finance matches पर है." |
| **Boundary** | क्या नहीं ho सकता, willingness के baare में fact system के roop में stated | "Export format tumhare reconciliation consume करता है, इसलिए badalna उसका भी badal देता है." |
| **Alternative** | Interest serve करता है वह smallest cheez boundary में | "Hum field screen पर abhi add कर सकते हैं, और export change next window में format agree पहले karke daal देते हैं." |
| **Condition** | Full request possible होगा वह क्या | "अगर legacy records पर backfill ho सकता है, to export change next week fit ho सकता है." |

चार parts के साथ refusal usually accepted होती है, और reason rhetorical नहीं है। Requester interest alternative से serve होता है, और condition उन्हें बताता है की वह अपने लिए क्या maangne के लिए करना होगा। वह path के साथ chal देता है, wall नहीं।

### concession jo nahi hona chahiye

Request category एक है jisme correct answer no है और alternative available नहीं है: **a change jise engagement ability produce evidence remove करता है.** Baseline measurement skip करना, real team के बिना pilot करना, ya synthetic data पर demonstrate karke use validated kehna. यह small accommodations की तरह dikhte हैं और pilot purpose empty कर देते हैं।

| Request | यह refused क्यों है |
|---|---|
| "Baseline skip कर लेते हैं, hame roughly pata है" | Outcome criterion unfalsifiable ho jata है, और close assertion ban jata है |
| "Demo data pilot के लिए, यह faster है" | Pilot phir demo measure करता है, और adoption untested है |
| "Sabhi के लिए एक साथ go live करें, phased rollout skip करें" | Counterfactual नहीं है, rollback नहीं है, failure unrecoverable है |
| "Success criteria end पर decide कर सकते हैं" | Har criterion fir jo भी हुआ उसके fit likha jayega |

Language yahaan matter करता है। यह effort grounds पर refusal नहीं हैं, jo effort negotiation invite करते हैं। यह **evidentiary** grounds पर refusal हैं: change engagement work किया यह pata lagane से possible नहीं कर देगा, customer के साथ including. यह framework almost always accepted होती है, क्योंकि कोई भी sponsor aise pilot चाहता है jo कुछ भी prove नहीं करता।

### har change kuch buy karta hai ya kuch owe karta hai

Fixed engagement में capacity finite है। Accepted change consume करता है, और सिर्फ़ चार cheez हैं jo वह consume कर सकता है:

| Change consume कर सकता है | Unknowingly consume करने का symptom |
|---|---|
| **Time** | Date slips ho jata है, और reason late discover होता है |
| **Committed feature** | Delta में कुछ silently नहीं आता |
| **Test coverage ya validation** | Path unverified ship ho jata है, और user dhund लेता है |
| **A dependency** | Engagement के बाहर एक team अब critical path पर है |

Discipline decision record में एक sentence है: **"Accepting this displaces X."** अगर कुछ भी name नहीं किया जा सकता, to ya to change genuinely free है — occasionally true, configuration ya copy change के लिए — ya phir cost abhi तक नहीं मिला।

> **Named trade के बिना accepted change एक aise cost है jo किसी doosre vyakti से, बाद में, बिना context के discover होगा.**

### decision ke chaar fields

| Field | यह required क्यों है |
|---|---|
| **क्या decide किया जा रहा है** | एक sentence, behavior terms में, implementation के नहीं |
| **Why now** | Interest और उसकी urgency — इसके बिना decision intelligently revisit नहीं ho सकता |
| **क्या यह displace करता है** | Trade, named |
| **कौन decide karega, और कब तक** | एक vyakti, एक date, और date guzre to क्या होगा |

Chauta field informal accommodation end करता है, क्योंकि यह default explicit banata है। Decider बिना decision most available vyakti तक default ho jata है, usually call में engineer, jo yes kehti है।

### informal accommodation, aur yeh worst failure kyun hai

Hook में change fail हुआ एक reason के लिए jo precisely name करने worthy है: **यह नहीं था की change गलत था.** Reference number well right thing build ho सकता था। यह fail हुआ क्योंकि वह plan में aisi channel से enter हुआ जिसके पास कोई record नहीं था, इसलिए ise sequence, resource, ya defend नहीं किया जा सकता था।

तीन properties informal accommodation को uniquely destructive banati हैं। यह planning से invisible है — kaam किसी schedule में appear नहीं करता, इसलिए उसका cost kahin और slippage के roop में appear करता है, us week में jo भी bacha था usi के against attributed. यह boundary unfalsifiable banati है — jab एक request process के बाहर grant किया गया, har बाद की refusal preference होती है rule के roop में नहीं। और यह close पर defend नहीं ho सकती — record में original scope और missed date dikhta है, और miss jo हुआ उसका change किसी के document में नहीं है।

Remedy rigidity नहीं है। यह एक single, cheap convention है: **change request का answer moment में "yes" नहीं है — "yes, और यह है record".** Change log में ek-line entry, requester के samne likha गया, accommodation को decision में convert करता है, और decision ninety seconds लेता है।

[BRANCH: "named trade ke bina accepted change ka real example dikha sakte hain?"]
→ Alternative 2: Examples

### relationship spend nahi karte huye no kehna

Commercial reality यह है की har chiz refuse करता delivery team baarh wapas invited नहीं होता, और jo har chiz accept करता है वह doosri तरह से invited नहीं होता। Sustainable position है एक **boundary jo hold करता है और एक path jo exist करता है** का reputation:

| Practice | Effect |
|---|---|
| Request refuse करें, interest नहीं | Requester path के साथ chal देता है, wall नहीं |
| Har waqt trade out loud name करें | Requester decision receive नहीं करता है participate करता है |
| Har status note में deferred register visible rakho | Deferrals sequencing के roop में dekhe jate हैं, refusal के roop में नहीं |
| Har cycle में possible ho to एक छोटी request deliver करें | Rishte में flexibility का evidence है, सिर्फ़ process का नहीं |

### boundary customer ke liye service hai

Scope control usually self-protection के roop में taught है — team को customer से protect करना। यह framework वह behavior produce करता है jo वह predict करता है: rigid, adversarial, और akhir में circumvented.

Better framework boundary protect करता है **customer evidence.** Har request absorb करने वाला pilot late होता, ज़्यादा cheezon को test करता, और यह batane से reh jata है की कौन सा change कौन सा result produce किया। Customer interest bounded engagement है jo measurement produce करता है, activity produce करने वाला unbounded नहीं।

> **Tum अपनी capacity customer से protect नहीं कर रहे ho. Tum customer की ability protect कर रहे ho की pata chale की यह work किया.**

### The one that matters

> **Change request का answer moment में "yes" नहीं है। "Yes, और यह है record".**

यह convention ninety seconds lambi है और delivery के सबसे destructive failure को ordinary decision में convert करती है। Hook का change right thing build ho सकता था; यह fail हुआ क्योंकि ise sequence, defend, ya even remember नहीं किया जा सकता था — और unme से कोई भी engineering failure नहीं था।

### Closing — F5.2.3 ke pehle socho

तीन questions:

1. Objection position interest के ऊपर है। Position के साथ respond करना argument produce करता है, interest के साथ solution produce करता है क्यों?
2. Professional refusal के चार parts हैं। वह क्या हैं, और चार parts के साथ refusal usually accepted होती है क्यों?
3. Har change कुछ buy करता है ya कुछ owe करता है। Change consume कर sakne के चार cheez name करें, और "Accepting this displaces X" discipline क्यों है?

**Next: F5.2.3 — Value Realization,** jisme F5.1.3 outcome criterion finally measure किया jata है, और measurement honestly report किया jata है jab भी वह inconvenient ho.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "position और interest में difference क्या है? एक जैसे लगते हैं.**"
> **Purpose:** negotiation analogy उपयोग position vs interest explain करता है।
> **duration:** ~2 min

एक restaurant में socho. Tum customer के साथ meeting में आते ho jo export में एक new field add करना चाहता है। यह है **position** — "reference number add करें." लेकिन इसके niche एक interest है, jise tum dhundna होगा।

अब customer kehta है: "Hame reference number चाहिए क्योंकि finance matches पर है." यह position है। Interest है: "Finance data reconcile करना है, और abhi अपने numbers match नहीं कर सकते इसलिए manual करना padta है." Position के साथ respond करें — "Main field add नहीं karunga" — और argument मिलता है। Interest के साथ respond करें — "finance reconcile में hum कैसे madad कर सकते हैं?" — और tum solution kho सकते ho jo export से ही नहीं involve ho. Maybe mapping table, maybe एक एक baar backfill. Position interest का stand-in था।

तीन kinds of objections हैं, और तीन alag moves हैं:

**Factual** — "हमारे data quality के साथ यह kabhi work नहीं karega." यह duniya का claim है। Move test करना है। सही है to immediately concede — delay madad करता है aisa कोई version नहीं है। गलत है to evidence produce करें। लेकिन catch यह है: यह objection often fear का stand-in है। "यह fail होगा to blame किया jaunga, और jab यह live ho jayega to rok नहीं सकता." यह interest है।

**Interest** — "मेरा team और tool absorb नहीं कर सकता." Move यह है की वह smallest accommodation khoojo jo us interest को protect करता है — maybe phased rollout, maybe training session. Position नहीं — "existing system में यह चाहिए" — लेकिन niche interest है।

**Authority** — "यह individual action तक auditable होना चाहिए." यह obligation है jo elsewhere से imposed है — statute, regulator, policy. Move instrument trace करना है: कौन सा specific regulation? Statute है jise configuration satisfied किया जा सकता है, ya law required से stricter internal policy? Requirement opinion नहीं के roop में treat करें — क्योंकि objection correct है और frequently obstruction के roop में suni jati है।

और chauta category — वह एक jo objection ही नहीं है: **repeated questions.** Customer एक ही question teenon baar पूछता है। वह listen नहीं कर रहे हैं। Abhi तक jo कुछ bola गया उसमें वह cheez address नहीं हुई jise वह worried हैं। Answer the worry, not the question.

Surface करना वाला diagnostic question यह है: **"अगर यह tumhe acceptable ho, to क्या true होना चाहिए?"** Factual objection test के साथ answer करता है। Interest objection condition के साथ answer करता है — usually position suggest किया हुआ से छोटा। Authority objection who imposed को name karke answer करता है।

So: position के साथ respond करें और argument मिलता है। Interest के साथ respond करें और solution मिलता है। और paanchwa row — obligation name करने वाला objection — wahi है jo correct है और frequently obstruction के roop में suni jati है। Accommodate ho सकता है यह decide करने से पहले instrument trace करें।

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "named trade के बिना accepted change का real example dikha सकते हैं?
> **purpose:** change control disciplines practice में concrete examples.
> **duration:** ~2 min

Change control के तीन examples हैं, और har एक क्या sikhata है।

**Example 1: वह one-field change jo three weeks cost किया.** Customer operations lead ne export पर एक field maanga — reference number. Engineer ne weekly call में yes keh दिया। कुछ भी likha नहीं गया। चार hafte बाद, field legacy records पर inconsistently populated ho गया (backfill चाहिए), export format change ne downstream reconciliation jo किसी ne mention नहीं किया break किया (finance team चाहिए), और schedule में week में half-day का unplanned kaam था jisme aisa कुछ नहीं था। Close: customer kehti है delivery late थी; delivery team kehti है की एक change हुआ था; change request exist नहीं करता। Lesson: **change का size field का size नहीं है। Field touch करता है वह cheez का size है.** और remedy rigidity नहीं है — change log में ek-line entry है, requester के samne likha गया: "yes, और यह है record."

**Example 2: concession jo नहीं होना चाहिए था.** Sponsor पूछा, "Baseline skip कर लेते हैं — hame roughly pata है." Delivery team ne yes keh दिया, customer khush rakhne के लिए। Pilot run हुआ। Outcome criterion — "reconciliation two days से one day तक falls" — unfalsifiable ho गया, क्योंकि baseline नहीं था। Customer बाद में kehti है, "पहले से fast है, लेकिन क्या यह हमारे change था ya new temp था?" किसी को answer नहीं dikha. Lesson: **engagement ability produce evidence remove करता है change evidentiary grounds पर refused होता है.** Baseline skip करना, demo data use करना, sabhi के लिए एक साथ go live करना — यह small accommodations की तरह dikhe हैं, और pilot purpose empty कर देते हैं। यह effort grounds पर refusal नहीं हैं, evidentiary grounds पर हैं। "Change engagement work किया यह pata lagane से possible नहीं कर देगा, tumhe including." यह framework almost always accepted होती है।

**Example 3: चार parts के साथ refusal.** Finance team ne export format change maange. Delivery team ne refuse किया — लेकिन bare "no" नहीं kehte huye. वह kehte हैं: (acknowledgement) "आपको reference number चाहिए क्योंकि finance matches पर है." (boundary) "Export format tumhare reconciliation consume करता है, इसलिए badalna उसका भी badal देता है." (alternative) "Hum field screen पर abhi add कर सकते हैं, और export change next window में format agree पहले karke daal देते हैं." (condition) "अगर legacy records पर backfill ho सकता है, to export change next week fit ho सकता है." Finance lead accept कर गए, क्योंकि उनका interest alternative से serve हुआ और उन्हें full request तक jaane का path था। Lesson: **चार parts के साथ refusal usually accepted होती है,** क्योंकि requester interest serve होता है और condition उन्हें बताता है की अपने लिए क्या maangne के लिए करना होगा। वह path के साथ chal देते हैं, wall नहीं।

Teenon में pattern: change request का answer moment में "yes" नहीं है। "Yes, और यह है record." और har accepted change कुछ buy करता है — time, committed feature, validation, ya dependency. Trade name करें, ya phir cost किसी doosre vyakti से, बाद में, बिना context के discover होगा।

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script में sthan | Alternative |
|---|---|---|---|
| 1 | "position और interest में difference क्या है? एक जैसे लगते हैं.**" | Opening के बाद — "objection position है interest के ऊपर" से पहले | Alt 1: Analogy |
| 2 | "named trade के बिना accepted change का real example dikha सकते हैं?" | "informal accommodation" के बाद — "relationship spend नहीं करते huye no" से पहले | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
