---
title: FDE-F5.1.2 — Process Mapping and Opportunity Framing — टीचर स्क्रिप्ट (हिंदी)
lesson_id: FDE-F5.1.2
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 2
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 10, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.1.2_Process-Mapping-and-Opportunity-Framing.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# टीचर स्क्रिप्ट — F D E-F5.1.2: process mapping and opportunity framing

> **यह स्क्रिप्ट क्या करता है:** Voice tutor teaching F D E Strand F5, Unit 10, Lesson 2 — process mapping and opportunity framing सिखाता है। बातचीत के one-on-one teaching style। explanation, connection, code से material real लगने लगता है।
>
> **कैसे उपयोग:** Main script पहले teaching है। Alternatives branching points पर trigger होते हैं, जब छात्र को अलग angle चाहिए। Code examples सभी भाषा संस्करणों में अंग्रेज़ी में हैं।

---

## MAIN SCRIPT

### शुरुआत — जिस map से सबने accord किया

A process map customer operations team को presented किया जाता है। Six boxes, tidy arrows, two decision diamonds, performs role के नाम। यह correct है। room में हर कोई agree करता है।

यह useless भी है, और reason एक number में visible है जो map पर नहीं है। Six steps total में **forty minutes of human work** लेते हैं। Process, यह शुरू होने से customer के answer मिलने तक, **fifteen days** लेता है। Map सभी work दिखाया, समय का कोई नहीं।

Fifteen days में step diagram नहीं खींचता unusual things से composed है: queue documents someone return के लिए wait करता है, batch month end पर ही processed होता है, handoff जहाँ email inbox में sits, query which earlier stage goes back and sequence restarts। None steps में से कोई है। All customer pain यहीं है, क्योंकि **customer whole elapsed interval अनुभव करता है, touch time नहीं**।

Waiting drawn होने पर, बातचीत character बदल जाती है। Question "how do we speed up the six steps" होने से रोक जाती है — एक framing जो forty minutes automation justify करती और लगभग कुछ नहीं बचाती — और "which waiting intervals worth removing" बन जाती है, जो batching, handoffs और authority के बारे में question है, और आमतौर पर automation से कम cost लगाता है।

> **Map the elapsed interval पहले। यदि आप केवल steps map करते हैं, आप process के उस हिस्से को optimize करने का proposal करेंगे जो कभी problem नहीं था।**

[BRANCH: "process time और lead time में अंतर क्या है? एक जैसे लगते हैं।"]
→ Alternative 1: Analogy

### समय वास्तव में कहाँ रहता है

Every process में दो measurable durations हैं, और उनमें ratio सबसे diagnostic single number उपलब्ध है:

| Measure | definition | कौन महसूस करता है |
|---|---|---|
| **Process time** | actual work performed minutes | work करने वाले लोग |
| **Lead time** | trigger से outcome तक elapsed time | customer, manager, money |

Service processes में ratio नियमित रूप से extreme होता है — work के एक handful minutes days के elapsed time के अंदर। Consequence systematic misallocation है: **improvement effort work के पीछे चलता है, क्योंकि work वह है जिसे लोग देख सकते हैं और describe कर सकते हैं, जबकि cost waiting में रहता है, जिसे कोई activity के रूप में experience नहीं करता।**

Corollary rule के रूप में stating worth है, क्योंकि यह proposed what gets बदलता है:

> **A change process time halved करता है और lead time untouched छोड़ता है वह change customer notice नहीं करेगा।**

### map को show करना चाहिए चार चीजें

Decisions support map four elements carry करता है, और केवल पहला conventional है:

| Element | Drawn as | क्या reveal करता है |
|---|---|---|
| **Steps** | verb और system used | work कहाँ होता है, और कितने systems cross करता है |
| **Handoffs** | दो roles के बीच interface | information degradation और ownership loss कहाँ |
| **Waits** | steps के बीच elapsed time, units में | lead time कहाँ खर्च होता है |
| **Exceptions** | पहले step back loop | सबसे costly path, और "not normal" के रूप में described |

चौथा है जो map description से instrument बदलता है। Every process rework loop है — query, correction, rejection work back भेजता है — और loop आमतौर पर three steps पहले handoff trigger होता है। Loops न होने पर map happy path describe करता है, जो process design के लिए path है और least होता है।

**Handoffs own rule deserves**, क्योंकि वे सबसे reliable रूप से underestimated element हैं:

> **Every handoff एक translation है, और every translation कुछ lose करता है। Defect आमतौर पर handoff पर introduced होता है और end पर discovered।**

यह single sentence एक class problem explain करता है जो otherwise carelessness looks: final report wrong number, value traced back re-keyed third party two days पहले; approval जो refuse होना चाहिए, क्योंकि approver case बजाय summary देखता है।

### Batching एक decision है, आमतौर पर unrecorded

Any process में waiting का अधिकांश batching है: work threshold meet होने तक accumulate करता है। Threshold आमतौर पर batch size है — every Friday semua invoices, month end all counts, daily meeting all approvals।

| Batch trigger | क्या buy करता है | क्या cost करता है |
|---|---|---|
| **Time** — weekly, monthly | work करने वाले व्यक्ति के लिए predictability | period के बराबर lead time, प्रत्येक item के लिए |
| **Quantity** — full truck, fifty tickets | per unit efficiency | Queueing; batch just बाद arrived item full cycle waits |
| **Authority** — manager एक sitting में approves | decision consistency | delay जो एक व्यक्ति calendar function है |

Batching mistake नहीं है। यह someone constraint rational response है — आमतौर पर work करने वाले व्यक्ति constraint। Mapping question "why do they batch" नहीं है, जो defensiveness invite करता है, लेकिन **"whose constraint है यह batch protecting, और एक छोटे batch के लिए वे क्या needed होगा?"** यह reframing recommendation के बीच difference है जो lands और एक जो quietly ignored है।

### map stop: system boundary

एक गदर्श distinction एक embarrassing category error रोकता है। Map human work describe करता है; system part intercept करता है। step performed platform के अंदर होता है जहाँ, map so कहना चाहिए — क्योंकि improvement options बिल्कुल अलग होते हैं:

| Step है | Improvement options |
|---|---|
| Manual, system के बाहर | Automate, या need हटाएं |
| Manual, system के अंदर | Interaction cost कम करें; system data पहले से hold करता है |
| Automatic, लेकिन output elsewhere re-keyed | Integration fix करें; re-keying cost है |
| Automatic, और trusted | Leave it alone — यह money यहीं है |

तीसरा row enterprise processes में सबसे common hidden cost है: system report produce करता है, human numbers copy करता है another system में, और map एक arrow खींचता है जहाँ दो translations हैं। यह row भी longest survive करता है, क्योंकि involved हर कोई copying normal consider करता है।

[BRANCH: "process map का एक real example दिखा सकते हैं जिसने constraint locate किया जिसे किसी नहीं देखा?"]
→ Alternative 2: Examples

### Constraint, और Delta

Process में queue है जो never empties, या stage सब कुछ wait करता है behind, that stage govern करता है process कितना deliver कर सकता है। Improvement any other stage produce करता है output increase नहीं — constraint के सामने अधिक inventory।

Practical procedure छोटा है:

| Step | question |
|---|---|
| 1 | work queue करता है और नहीं drain करता है कहाँ? |
| 2 | that stage capacity per period क्या है, और demand क्या है? |
| 3 | यदि हम everywhere capacity raised, कुछ बदलता? |
| 4 | क्या *this* stage capacity raised करेगा, या pass through what reduce करेगा? |

चौथा question है जहाँ A I work आमतौर पर belongs, और answer अक्सर "process it faster" नहीं है बल्कि **"stop sending it there"** — fewer items needing that decision, अलग decision rule, या cases exemption which authority नहीं needed। यह software नहीं process design change है, और नियमित रूप से cheaper है।

Reason यह commercially matters क्योंकि proposal non-constraint improve करता है वह worst way unfalsifiable है: यह work appear करेगा, क्योंकि nothing worse gets, और customer throughput move नहीं करेगा। Engagement then consultant puzzled और customer polite के साथ समाप्त होता है।

### तीन maps, और केवल एक scope है

Process change delivery को papel पर तीन versions need करता है, और conflating them है why scope arguments happen:

| Map | Content | उद्देश्य |
|---|---|---|
| **As-is** | आज क्या होता है, times, handoffs, exceptions के साथ | cost established करता है, credibly |
| **Should-be** | constraint हटाने वाली smallest version | target define करता है |
| **Delta** | उनमें differences | **scope है** |

Discipline है कि **delta ही वह एक चीज़ है जो आप build करते हैं**। should-be में सब कुछ जो पहले से exist है work नहीं है; as-is में सब कुछ जो नहीं बदलता work नहीं है। Scope statement should-be map list करता है customer invite करता है belief की har box deliverable है, और first status meeting पता लगाता है कि half already running हैं।

"Smallest version" phrase real work doing है भी। Should-be map whole process redesign करता है delta produce करता है जिसे कोई pilot में deliver नहीं कर सकता, और यह moment evidence defers करता है — जिसे F5.1.1 एक criterion के लिए reason ranked किया।

### mapping output के रूप में Reversibility

Delta एक property है जो map पर belong करता है: **which parts undone हो सकते हैं।** कुछ changes configurations हैं जो switch back हो सकते हैं। Others irreversible — retired process, redeployed team, decommissioned spreadsheet जो किसी चीज़ का एकमात्र copy hold करता है।

| Delta element | Reversibility | sequencing के लिए consequence |
|---|---|---|
| A new field, capture या step | Reversible | trial safe |
| A changed approval threshold | instruction के साथ Reversible | trial written fallback need करता है |
| A retired system या spreadsheet | **Not reversible** | data migrated और verified होने तक pilot critical path में नहीं होना चाहिए |
| A changed reporting line | practice में Not reversible | pilot के बाद belong करता है, उसमें नहीं |

Map पर यह marking एक column cost करता है और failure mode रोकता है जहाँ pilot success step depend करता है जिसे कोई put back नहीं कर सकता।

### Map communication instrument है, analysis artefact नहीं

Form पर एक final note। Map work describe करने वाले लोगों को दिखाया जाता है, और दो conventions उस बातचीत को productive बनाते हैं defensive:

**Work draw करें, लोग नहीं।** Box "Approval (Manager)" कहता है person के बारे में discussion invite करता है; box "Approval step, 1.5 days average wait, 4% rework" process के बारे में discussion invite करता है। दूसरा answerable है।

**समय arrows पर रखें, work boxes में।** फिर map सबसे visible feature waiting है, जो किसी का fault नहीं है और हर किसी का cost है। step blame करता है map defend किया जाता है; elapsed time show करता है map questioned किया जाता है।

### Constraint से Opportunity तक

Constraint और delta given, opportunity तीन sizes में framed हो सकता है, और deliberately चुनना craft का part है:

| Size | क्या claim करता है | यह सही कब है |
|---|---|---|
| **Relieve** | Waiting या rework हटाएं, process keep करते हुए | Constraint batching या handoff artefact है |
| **Reroute** | Fewer items constraint के माध्यम से भेजें | Decision rule over-applied है |
| **Replace** | Process purpose बदलें | Constraint process purpose consequence है |

Temptation हमेशा third size पर frame करना है, क्योंकि यह सबसे impressive है। Discipline measurable outcome move करने वाली smallest size पर frame करना है, और कहना है कि why larger अभी necessary नहीं है। Customer relief offer और receive करेगा rerouting के बारे में दूसरी बातचीत accept करेगा। Customer replacement offer, और reorganisation receive करेगा उन्होंने पूछा नहीं, will not।

> **Number move करने वाली smallest change frame करें। First engagement में delivered नहीं होने वाली ambition दूसरे में खर्च होती है, जो नहीं होगा।**

### The one that matters

> **Map cost locate करने के लिए exist करता है, और cost लगभग हमेशा boxes के बीच gaps में है।**

Six tidy steps और forty minutes work fifteen days के अंदर enterprise process का ordinary shape है, और activity diagram के लिए invisible है। Gaps drawn होने पर, बातचीत effort के बारे में होने से रोक जाती है — जो work करने वाले लोगों belong करता है और इसलिए defended है — और elapsed time के बारे में बन जाती है, जो customer belong करता है और इसलिए negotiable है।

यह वही move है जिसे इस programme throughout किया है: **number argument यहीं रखें, और argument change allow।** F4 में यह mean instead percentile था; यहाँ यह box के बजाय arrow पर duration है।

### Closing — F5.1.3 के पहले सोचें

तीन प्रश्न:

1. Process time और lead time दो clocks हैं। उनके बीच ratio why matter करता है alinman एक alone से अधिक?
2. Every handoff translation है और every translation कुछ lose करता है। यह single sentence enterprise processes में अधिकांश "carelessness" कैसे explain करता है?
3. तीन maps exist: as-is, should-be, और delta। कौन सा scope है, और should-be map scope के रूप में list करना scope arguments invite क्यों करता है?

F5.1.3 — Success Criteria and Scope — के पहले, यह सोचें: delta scoped commitment बन जाता है written success criteria, deferral register, और definition of "done" के साथ customer agree किया जिसने कुछ भी built होने से पहले।

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "process time और lead time में अंतर क्या है? एक जैसे लगते हैं।"
> **Purpose:** restaurant analogy उपयोग process time vs lead time explain करता है।
> **Duration:** ~2 min

इसे इस तरह सोचें। Restaurant में meal order करते हैं। दो clocks running हैं।

**Process time** kitchen cooking time spend करता है वास्तव में। Chef sauce 6:10 शुरू करता है, waiter 6:35 deliver करता है। Human work का 25 minutes — chopping, sautéing, plating। यह है kitchen staff feel करते हैं: वे work कर रहे हैं, busy हैं, describe कर सकते हैं setiap step।

**Lead time** time है order place किए से eating तक। You ordered 6:02, eating 6:37। 35 minutes — लेकिन उनमें से केवल 25 cooking थे। बाद में 10 मिनट हैं: waiter order take करने के लिए wait, ticket kitchen तक पहुँचने के लिए wait, server pick up के लिए wait, table तक आने के लिए wait। यह है customer feel करता है: chopping के बारे में concern नहीं। Whole elapsed interval "I'm hungry" से "I'm eating" तक concern है।

 अब restaurant कल्पना करें जो proudly reports "we cooking time reduced 30 minutes से 15!" — और customer still waits 45 minutes क्योंकि order tickets kitchen के सामने queue में accumulate होते हैं, या waiter plate deliver करने में 10 मिनट लेता है। Customer improvement notice नहीं करेगा। Process time halved, lead time same रहा। यह corollary rule है: **a change process time halved करता है और lead time untouched छोड़ता है वह change customer notice नहीं करेगा।**

 और map चालीं चीजें process show करना चाहिए — steps, handoffs, waits, exceptions — restaurant version हैं: steps cooking actions; handoffs ticket waiter से chef से server passes; waits queue time और delivery time; exceptions "the sauce is broken, we're starting over" loop dish stove back भेजता है। Exception loop है जिसे हर कोई "not normal" के रूप में describe करता है लेकिन जो सबसे cost लगाता है — क्योंकि sauce टूटने पर, आप केवल एक चीज़ दोबारा नहीं कर रहे, whole 25 minutes work दोबारा कर रहे, और customer lead time doubled।

So: process time work करने वाले लोग feel करते हैं। Lead time customer, manager, money feel करते हैं। उनमें ratio diagnosis है। और अधिकांश process maps steps दिखाते हैं — cooking — और arrows खींचते हैं, लेकिन arrows पर waiting कभी नहीं रखते। Map सही लगता है। सब agree करता है। और यह useless है, क्योंकि cost boxes में कभी नहीं था।

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** "process map का एक real example दिखा सकते हैं जिसने constraint locate किया जिसे किसी नहीं देखा?
> **Purpose:** process-mapping disciplines practice में concrete उदाहरण।
> **duration:** ~2 min

Process mapping तीन उदाहरण, और प्रत्येक क्या सिखाता है।

**Example 1: constraint request-rate limit था।** A platform team throughput capped गया और assumption की machine capacity problem है। They process map किया और पाया work itself केवल कुछ मिनट लेता है। Queue never drains। Four-step procedure follow, they question 4 पूछा — "what would raise this stage capacity?" — और पाया answer "process faster" नहीं है बल्कि "stop sending this there।" Constraint upstream system द्वारा imposed request-rate limit था, machine capacity नहीं। Fix decision rule change करके fewer items constraint के माध्यम से भेजना था, प्रत्येक item faster process करना नहीं। Lesson: useful answer अक्सर "stop sending it there" है बजाय "process it faster," और यह software नहीं process design change है।

**Example 2: batch जिसे explain नहीं कर सकता।** A logistics team monthly reconciliation process map किया। Map पर waits दो handoffs के बीच 3 days showed। Team पूछा whose constraint यह batch protected। Manager said "to ensure consistency." But mapping question follow — "what would they need for a smaller batch to be acceptable?" — answer daily automated summary था, जो existing data के साथ पहले से possible था। Batch manager preference single sitting protect कर रहा था, कोई real constraint नहीं। Fix daily छोटा batch same consistency के साथ था, lead time 80% कम। Lesson: wait जिसे आप attribute नहीं कर सकते finding है, map में gap नहीं। Batching someone constraint rational response है — whose constraint है यह पता करें।

**Example 3: map जो re-keying show करता है।** A financial services team report-generation process map किया। Map system report produce showing था, फिर human numbers copying another system में अतिरिक्त processing के लिए। Map एक arrow खींचता है, लेकिन improvement options प्रत्येक के लिए बिल्कुल अलग होते हैं: first step (system report produce) automatic और trusted था — "leave it alone"; दूसरा step (human numbers copy) system के अंदर manual था — "reduce the interaction cost।" Team copying real cost था, दो systems के बीच handoff पर introduced पाया। Integration fix — second system first से सीधे read करना — re-keying पूरी तरह हटा दिया। Lesson: every handoff translation है, और every translation कुछ lose करता है। Defect interface पर introduced होता है और end पर discovered।

तीनों में pattern: map better documents produce नहीं किया। यह reference point produce किया jota process judged हो सकता है — और gaps drawn होने पर, बातचीत effort के बारे में होने से रोक गई (work करने वाले लोग defended) और elapsed time के बारे में बन गई (customer owned और इसलिए negotiable)।

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script में स्थान | Alternative |
|---|---|---|---|
| 1 | "process time और lead time में अंतर क्या है? एक जैसे लगते हैं।" | Opening के बाद — "समय वास्तव में कहाँ रहता है" से पहले | Alt 1: Analogy |
| 2 | "process map का एक real example दिखा सकते हैं जिसने constraint locate किया जिसे किसी नहीं देखा?" | "map stop: system boundary" के बाद — "Constraint, और Delta" से पहले | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
