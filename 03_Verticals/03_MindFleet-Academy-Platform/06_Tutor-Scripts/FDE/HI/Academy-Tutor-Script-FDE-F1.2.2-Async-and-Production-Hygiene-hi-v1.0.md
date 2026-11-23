---
title: FDE-F1.2.2 — Async and Production Hygiene — Tutor Script (Hindi)
lesson_id: FDE-F1.2.2
strand: F1
strand_title: "Foundations and Core Engineering"
sequence: 5
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F1, Unit 2, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F1-Foundations-and-Core-Engineering/F1.2.2_Async-and-Production-Hygiene.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# Tutor Script — F D E-F1.2.2: Async and Production Hygiene (Hindi)

> **What this script does:** Voice tutor teaching F D E Strand F1, Unit 2, Lesson 2 — Async and Production Hygiene. Conversational one-on-one teaching style in Hindi. Code examples are in English.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle.

---

## MAIN SCRIPT

### Opening — Throughput Is a Promise Under Load

पिछले पाठ में, आपका endpoint सही चीज़ों को promise करता था — सही status codes, सही error bodies, सही fail-closed behavior. लेकिन अब यह उस promise को निभाने के लिए four hundred callers waiting, retrying, और timing out रहते हैं। यह वह problem है जिसे यह पाठ solve करता है। Throughput. correctness नहीं — correctness done है. load के अंतर्गत throughput.

यह scenario है: आपका endpoint एक downstream dependency call करता है — model provider, database, iveć A P I. प्रत्येक call 100 milliseconds लेता है। आपको 100 requests प्राप्त होते हैं। अगर आप उन्हें एक एक करके process करते हैं, तो total 10 seconds. लेकिन अगर आप उन्हें concurrently process करते हैं — overlapping the waiting — तो यह 100 milliseconds total. ratio 100x है। वही ratio है जिसके लिए async मौजूद है। लेकिन async aussi चीज़ें catastrophically गलत होती हैं. async handler में एक blocking call केवल एक request slow नहीं करता — यह process में प्रत्येक request को stall करता है. event loop एक single lane है. lane block करने वाली एक कार, सभी को रुख करती है। 
[BRANCH: "concurrency और parallelism में क्या अंतर है? क्या वे एक ही चीज़ हैं?"]
→ Alternative 1: Analogy

### Concurrency vs Parallelism

ये एक नहीं हैं, और उन्हें confuse करना mauvaise architecture decisions का कारण बनाता है। 
**Concurrency** nhiều tasks के waiting periods को overlapping करना है। एक task database response के लिए waiting है, इसलिए system udić task पर switch करता है जो A P I response के लिए waiting है. machine work outstanding के दौरान idle नहीं है। लेकिन — critically — केवल एक task असल में anumang given instant पर running है. tasks interleaved हैं, simultaneous execution नहीं। 
**Parallelism** separate cores पर simultaneous computations को executing करना है। दो tasks genuinely एक साथ running हैं, अलग CPU cores पर। यह अंतर ज़रूरी क्यों है मैं बताता हूँ। Async — Python का `asyncio`, JavaScript का `async/await` — आपको concurrency देता है, parallelism नहीं। यह I/O problem को solve करता है: jab एक task network response के लिए wait कर रहा है, doosra task chalataca है। लेकिन अगर एक task CPU-intensive kaam करता है — एक बड़े document को parse करना, एक M L model chalatna — to async kaam नहीं आता। event loop computation से block ho jata है, और sabhi doosre tasks stall ho jate हैं।

rule: async I/O के लिए है। CPU-bound kaam को threads ya processes की ज़रूरत है। tool choose करने से पहले kaam को classify करें।

### The Event Loop Is a Single Lane

yhi है सबसे important jo आपको async के baare में समझना चाहिए। event loop cooperative है — वह एक waqt में एक task chalata है, और current task yield करता है tab ही doosre task में switch कर सकता है। अगर एक task kabhi yield नहीं करता — अगर वह blocking operation करता है जैसे `time.sleep()` ya synchronous file read — to event loop kabhi mauka नहीं paata doosre task में switch करने का। har doosra task stall ho jata है।

> *(ऑडियो व्याख्या)*: एसिंक कोड में ब्लॉकिंग कॉल जैसे `time.sleep` पूरे इवेंट लूप को रोक देती है; सही तरीका है `asyncio.sleep` का उपयोग करना जो कंट्रोल को वापस इवेंट लूप को सौंपता है।


> *(ऑडियो व्याख्या)*: नॉन-ब्लॉकिंग एसिंक कॉल कंट्रोल वापस सौंपती है, जिससे दूसरे टास्क बैकग्राउंड में बिना रुकावट चल सकते हैं।


farq एक second में एक request per second पर invisible है। hundred requests पर fatal है। async handler में एक single `time.sleep()` call, आपके throughput को "concurrent" से "sequential" तक lati है — और ज़्यादा bura, क्योंकि blocking call doosre sabhi requests को shuru होने से rok भी देती है।

### Bounded Concurrency, Not Maximum Concurrency

yhi है counterintuitive hissa. किसी dependency पर sau simultaneous calls को chalaana throughput strategy नहीं है। यह एक outage है jo aap किसी partner को bhej रहे हैं।

> *(ऑडियो व्याख्या)*: सेमाफ़ोर का उपयोग करके: हम कॉन्करेंट कॉल्स की संख्या को अधिकतम दस तक सीमित करते हैं, ताकि डाउनस्ट्रीम सर्विस ओवरलोड न हो।


दस का semaphore kehta है: ज़्यादा से ज़्यादा दस in flight, bacha हुआ queue. aap number choose करते हैं dependency के documented capacity और अपने connection pool के basis पर — नहीं की aap कैसे tezi से चलना चाहते हैं is पर।

unbounded fan-out तीनों specific problems paida करता है, is order में: dependency आपको rate-limits करती है, और अब aap 429 में retry कर रहे हैं। आपका connection pool saturate ho jata है, और unrelated endpoints queueing shuru ho jate हैं। memory बिना limit के badhti है, क्योंकि har queued task अपने request और response objects को hold करता है।

### Timeouts, Retries and the Idempotency Key

har outbound call को timeout की ज़रूरत है। kaafi H T T P clients में default timeout कोई timeout नहीं है — एक dependency jo response देना band कर chuki है लेकिन अपना connection band नहीं कर रही है, वह O S surrender करने तक hang rahti है, jo minutes ho सकता है।

Timeouts एक number नहीं, teenon हैं:

| Timeout | Bounds | Fails when |
|---|---|---|
| Connect | Establishing the TCP/TLS connection | DNS or network problem, host is down |
| Read | Waiting for the next byte after connecting | Server accepted and then stalled |
| Total | The entire call | Your real budget |

sabhi set करें। read timeout के बिना connect timeout एक aisa service है jo एक dead host पर fail fast करता है और एक sick one पर forever hang करता है।

**आपका total timeout आपके caller के timeout से छोटा होना चाहिए.** अगर आपके clients दस second में surrender करते हैं और aap thirty allow करते हैं, to aap un requests पर kaam करते रहेंगे जिसकी कोई sunn ही नहीं रहा — responses banate रहेंगे jo discard ho jati हैं, capacity burn करते रहेंगे।

अब, retries. a retry एक aisi statement है की failure transient थी। वह statement aksar गलत है।

| Condition | Retry? | Why |
|---|---|---|
| Connection reset, DNS failure | Yes | Transient by nature |
| `503`, `502`, `504` | Yes | Server said it's a capacity problem |
| `429` | Yes, after `Retry-After` | You were told to slow down |
| `400`, `422` | **No** | The request is wrong. It will be wrong again |
| `401`, `403` | **No** | Credentials or permission. Retrying is a lockout |
| `404` | **No** | Absence is an answer |
| Read timeout after request was sent | **Only if idempotent** | You may be retrying work that already succeeded |

वह last row है jo kaati है। read timeout का मतलब नहीं है server ne कुछ नहीं किया। इससे मतलब ho सकता है server ne kaam किया और response kho di. `POST` को idempotency key के बिना retry करना do cases, do invoices, do students bana सकता है।

solution: एक **idempotency key**. client har logical operation के लिए एक unique value generate करता है, header में send करता है, और server use record करता है। एक repeat same key के साथ, operation को dobara perform करने के bajaye original result return करता है।

> *(ऑडियो व्याख्या)*: आइडमपोटेंसी फ़ंक्शन में: अगर रिक्वेस्ट की की पहले से स्टोर में मौजूद है, तो पुराना रिस्पॉन्स दोबारा लौटा दिया जाता है ताकि डुप्लीकेट केस न बने।


key **atomically with the effect** के साथ record होनी चाहिए — create के बाद likha हुआ key, create और record के बीच crash में kho सकता है — और key operation और caller के लिए scoped होनी चाहिए, global नहीं।

### Backpressure: Honesty Under Load

unbounded queue buffer नहीं है। यह eventually memory खत्म करने की एक promise है, resilience के roop में dikhate हुए।

jab system से use jyada kaam दिया jata है jo वह pura कर सकता है, to उसके पास तीनों honest options हैं: **shed** (429 ya 503 के साथ reject करें), **least valuable shed करें** (priority), ya **producer slow करें** (bounded queue jo block करता है). sab कुछ memory में accept करना chafourth option है, और यह एक temporary overload को एक crash में badal देता है jo abhi accept किया गया kaam kho देता है।

एक request tezi से reject करना, use accept karke hours बाद fail होने से behtar service है। caller एक tezi 503 से react कर सकता है — retry, queue, human को batayein. caller minute forty में timeout पर react नहीं कर सकता।

### The Hygiene Checklist

yhi है defaults का set jo यह decide करता है की क्या service unattended rehkar healthy rehti है:

| Practice | Default failure if omitted |
|---|---|
| Timeout on every outbound call | Indefinite hangs under dependency stall |
| Bounded concurrency | Self-inflicted rate limiting, pool exhaustion |
| Retry only transient classes | Amplified load, retried validation errors |
| Idempotency keys on writes | Duplicate records after timeouts |
| Bounded queues | Memory exhaustion under sustained overload |
| Graceful shutdown | Partial writes during deploy |
| Structured logs with `request_id` | Untraceable incident reports |
| Tail latency measured | Blind to the users who suffer most |
| Secrets from environment | Credential committed to version control |

और एक और: tail experience है। average latency un users को chupati है jo ज़्यादा waqt inteezar करते हैं। अगर p50 200ms है और p99 8 seconds है, to यह एक tezi system with occasional hiccup नहीं है — एक user jo एक session में twenty calls करता है उसके लिए, tail को कम से कम एक baar hit करने की chance ज़्यादा है। p50, p95, और p99 report करें। tail optimise करें।

[BRANCH: "retry storm sach mein kaisa dikhta hai yeh dikha sakte hain?"]
→ Alternative 2: Examples

### The One That Matters

> **Throughput load के under एक aisi contract है jo aap nibhate हैं.**

is chapter का har design एक aise dheere dependency को har किसी का outage बनाने से inkar करता है। Timeouts damage को bound करते हैं। Bounded concurrency self-inflicted overload rokti है। Idempotency retries को safe banati है। Backpressure failure को tez और legible रखती है।

और pichhle chapter को इससे jodne वाली क्या है यह note करें: F1.2.1 का honest 503 tab ही reachable है jab एक timeout exists jo ise produce kare. timeout वाली system fail closed नहीं होती — वह hang कर रही है। jo available options में worst है, क्योंकि वह invisible है और capacity को hostage rakh रही है।

### Closing — What to Think About Before Lesson 6

तीन सवाल:

1. concurrency parallelism से कैसे alag है? async कब madad करता है और कब नहीं?
2. आपका timeout आपके caller के timeout से छोटा होना ज़रूरी है क्यों? अगर नहीं to क्या होता है?
3. idempotency key क्या है, और यह retries को safe कैसे banati है? कौन सा H T T P method specification के according idempotent नहीं है?

Lesson 6 — Model Internals and Selection — के लिए इससे sochein: aap अब load के under एक promise nibha सकते हैं। strand का aakhri chapter वह है jo aap use nibhate component के baare में है — models में असली taur पर क्या farq है jinke बीच aap choose करेंगे, और bill aane पर us chunav को defend करेंगे।

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "concurrency और parallelism में क्या farq है? क्या ve एक ही cheez हैं?"
> **Purpose:** Explain concurrency vs parallelism using a kitchen analogy.
> **Duration:** ~2 min

एक restaurant kitchen को imagine करें।

**Concurrency** एक chef kai dishes bana रहा है। chef dish A के लिए sabzi kat रहा है, और jab sabzi stove पर pak रही है, वह dish B के लिए sabzi katna shuru कर देता है। किसी भी waqt सिर्फ़ एक haath kaam कर रहा है, लेकिन kai dishes एक साथ tezi से आगे badh रही हैं। chef  waited के dauran dishes के बीच switch करता है — jab कोई chij simmering है, वह doosra kaam करता है। यह concurrency है: waiting periods को overlapping. एक chef, kai dishes, interleaved progress.

**Parallelism** kai chefs एक साथ bana रहे हैं। Chef A dish A bana रहा है, Chef B dish B, Chef C dish C. tihaai haath, tihaai dishes, असली taur पर एक साथ progress कर रही हैं। यह parallelism है: sach simultaneously execution.

अब, Python में async ek-chef kitchen की तरह है। यह concurrency देता है — chef waited के dauran dishes के बीच switch करता है। लेकिन अगर chef को कुछ aisa करना padhe जिसमें दोनों haath ज़रूरत हैं — जैसे एक heavy pot kitchen bhar maine lanea — to वह switch नहीं कर सकता। वह sab कुछ rakh देगा। यह blocking call है: chef stuck है, और sabhi dishes stall ho गई हैं।

rule: अगर kaam waiting involve करता है — paani gungunane के लिए, customer का order bhejne के लिए — to concurrency madad करता है। अगर kaam heavy computation involve करता है — जैसे bees minute तक एक gadha stew stirring — to आपको doosra chef चाहिए। यह parallelism है। async ek-chef kitchen है। यह I/O के लिए great है। यह CPU-bound kaam के लिए bekaar है।

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "retry storm sach में kaisa dikhta है यह dikha सकते हैं?"
> **Purpose:** Concrete examples of retry storms and how to prevent them.
> **Duration:** ~2 min

यहाँ do असली retry storms हैं, और unko rokne के लिए क्या करना चाहिए था।

**Example 1: The synchronized retry.** एक fintech platform transaction categories classify करने के लिए A I model का use कर रहा था। उनका endpoint में retry policy: failure पर, एक second wait करें और retry करें। model provider के पास एक छोटा outage था — 42 seconds. us window में, har request fail हुई और exactly एक second बाद retry हुई। sabhi clients — hundreds — lockstep में retry कर रहे the. एक second के mark पर, har client ne simultaneously retry send किया। model provider, already degrade, retry का एक burst paya jo उसके normal traffic से बड़ा था। outage 42 seconds रही लेकिन recover करने में 8 minute lage, क्योंकि retries recovering provider को लगता रहा और dobara down कर रही थी। solution: full jitter — fixed one-second delay के bajaye retry delay को एक window में randomize करें। sabhi clients के एक ही waqt में retry करने के bajaye, वह spread-out window में retry करते हैं। burst slope ban jati है।

> *(ऑडियो व्याख्या)*: रिट्राय में सभी का एक ही समय पर रिक्वेस्ट भेजना गलत है; सही तरीका है फुल जिटर के साथ एक्सपोनेंशियल बैकऑफ़ अपनाना।


**Example 2: The retried validation error.** एक healthcare platform का endpoint patient records process करने से पहले validate करता था। upstream system में एक bug था — वह malformed records bhej रहा था — `patient_id` missing — एक `400` status के साथ। retry policy `400` को retry करती थी। इसलिए har malformed record को तीन baar retry किया गया, har baar wahi `400` के साथ fail हुआ। upstream system malformed records bhejti रही, endpoint retry करता रहा, और queue badhti रही endpoint memory खत्म होने तक। solution: kabhi `400` ya `422` को retry na करें। request गलत है। वह dobara गलत होगी। एक validation error को retry करना aise है जैसे aap अपने math exam को fail करने के बाद dobara likh रहे ho — आपको padhai karni चाहिए, immediate dobara attempt नहीं karni चाहिए।

pattern: **retries एक aisi statement है की failure transient थी। वह statement aksar गलत है.** transient failures को retry करें — connection resets, 503s, 429s. permanent failures को kabhi retry na करें — 400s, 422s, 401s, 404s. और jab aap retry करें to delay को randomize करें। एक synchronized retry एक self-amplifying failure है jo recovering dependency को असली taur पर recover होने से rokti है।

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "concurrency और parallelism में क्या farq है? क्या ve एक ही cheez हैं?" | After Opening — before "Concurrency vs Parallelism" | Alt 1: Analogy |
| 2 | "retry storm sach में kaisa dikhta है यह dikha सकते हैं?" | After "The Hygiene Checklist" — before "The One That Matters" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
