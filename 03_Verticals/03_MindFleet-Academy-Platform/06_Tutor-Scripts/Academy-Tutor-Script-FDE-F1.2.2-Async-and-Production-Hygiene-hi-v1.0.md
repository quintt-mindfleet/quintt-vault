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
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F1-Foundations-and-Core-Engineering/F1.2.2_Async-and-Production-Hygiene.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# Tutor Script — FDE-F1.2.2: Async and Production Hygiene (Hindi)

> **What this script does:** Voice tutor teaching FDE Strand F1, Unit 2, Lesson 2 — Async and Production Hygiene. Conversational one-on-one teaching style in Hindi. Code examples are in English.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle.

---

## MAIN SCRIPT

### Opening — Throughput Is a Promise Under Load

पिछले पाठ में, आपका endpoint सही चीज़ों को promise करता था — सही status codes, सही error bodies, सही fail-closed behavior. लेकिन अब यह उस promise को निभाने के लिए four hundred callers waiting, retrying, और timing out रहते हैं 동안. यह वह problem है जिसे यह पाठ solve करता है.

Throughput. correctness नहीं — correctness done है. load के अंतर्गत throughput.

यह scenario है: आपका endpoint एक downstream dependency call करता है — model provider, database, iveć API. प्रत्येक call 100 milliseconds लेता है. आपको 100 requests प्राप्त होते हैं. अगर आप उन्हें एक एक करके process करते हैं, तो total 10 seconds. लेकिन अगर आप उन्हें concurrently process करते हैं — overlapping the waiting — तो यह대략 100 milliseconds total. ratio 100x है. वही ratio है जिसके लिए async मौजूद है.

लेकिन async aussi चीज़ें catastrophically गलत होती हैं. async handler में एक blocking call केवल एक request slow नहीं करता — यह process में प्रत्येक request को stall करता है. event loop एक single lane है. lane block करने वाली एक कार, सभी को रुख करती है.

[BRANCH: "concurrency और parallelism में क्या अंतर है? क्या वे एक ही चीज़ हैं?"]
→ Alternative 1: Analogy

### Concurrency vs Parallelism

ये एक नहीं हैं, और उन्हें confuse करना mauvaise architecture decisions का कारण बनाता है.

**Concurrency** nhiều tasks के waiting periods को overlapping करना है. एक task database response के लिए waiting है, इसलिए system udićཏ་ task पर switch करता है जो API response के लिए waiting है. machine work outstanding के दौरान idle नहीं है. लेकिन — critically — केवल एक task असल में anumang given instant पर running है. tasks interleaved हैं, simultaneous execution नहीं.

**Parallelism** separate cores पर simultaneous computations ko executing karna hai. दो tasks genuinely एक साथ running हैं, अलग CPU cores पर.

यह अंतर ज़रूरी क्यों है मैं बताता हूँ. Async — Python का `asyncio`, JavaScript का `async/await` — आपको concurrency देता है, parallelism नहीं. यह I/O problem ko solve karta hai: jab ek task network response ke liye wait kar raha hai, doosra task chalataca hai. lekin agar ek task CPU-intensive kaam karta hai — ek bade document ko parse karna, ek ML model chalatna — to async kaam nahi aata. event loop computation se block ho jata hai, aur sabhi doosre tasks stall ho jate hain.

rule: async I/O ke liye hai. CPU-bound kaam ko threads ya processes ki zaroorat hai. tool choose karne se pehle kaam ko classify karein.

### The Event Loop Is a Single Lane

yhi hai sabse important jo aapko async ke baare mein samajhna chahiye. event loop cooperative hai — woh ek waqt mein ek task chalata hai, aur current task yield karta hai tab hi doosre task mein switch kar sakta hai. agar ek task kabhi yield nahi karta — agar woh blocking operation karta hai jaise `time.sleep()` ya synchronous file read — to event loop kabhi mauka nahi paata doosre task mein switch karne ka. har doosra task stall ho jata hai.

```python
# WRONG: blocking call inside async — stalls everything
async def handler():
    time.sleep(0.1)  # This blocks the entire event loop
    await call_database()
```

```python
# RIGHT: non-blocking — yields control back to the event loop
async def handler():
    await asyncio.sleep(0.1)  # This yields, letting other tasks run
    await call_database()
```

farq ek second mein ek request per second par invisible hai. hundred requests par fatal hai. async handler mein ek single `time.sleep()` call, aapke throughput ko "concurrent" se "sequential" tak lati hai — aur zyada bura, kyunki blocking call doosre sabhi requests ko shuru hone se rok bhi deti hai.

### Bounded Concurrency, Not Maximum Concurrency

yhi hai counterintuitive hissa. kisi dependency par sau simultaneous calls ko chalaana throughput strategy nahi hai. yeh ek outage hai jo aap kisi partner ko bhej rahe hain.

```python
sem = asyncio.Semaphore(10)

async def bounded(call):
    async with sem:
        return await call()
```

das ka semaphore kehta hai: zyada se zyada das in flight, bacha hua queue. aap number choose karte hain dependency ke documented capacity aur apne connection pool ke basis par — nahi ki aap kaise tezi se chalna chahte hain is par.

unbounded fan-out teeno specific problems paida karta hai, is order mein: dependency aapko rate-limits karti hai, aur ab aap 429 mein retry kar rahe hain. aapka connection pool saturate ho jata hai, aur unrelated endpoints queueing shuru ho jate hain. memory bina limit ke badhti hai, kyunki har queued task apne request aur response objects ko hold karta hai.

### Timeouts, Retries and the Idempotency Key

har outbound call ko timeout ki zaroorat hai. kaafi HTTP clients mein default timeout koi timeout nahi hai — ek dependency jo response dena band kar chuki hai lekin apna connection band nahi kar rahi hai, woh OS surrender karne tak hang rahti hai, jo minutes ho sakta hai.

Timeouts ek number nahi, teenon hain:

| Timeout | Bounds | Fails when |
|---|---|---|
| Connect | Establishing the TCP/TLS connection | DNS or network problem, host is down |
| Read | Waiting for the next byte after connecting | Server accepted and then stalled |
| Total | The entire call | Your real budget |

sabhi set karein. read timeout ke bina connect timeout ek aisa service hai jo ek dead host par fail fast karta hai aur ek sick one par forever hang karta hai.

**aapka total timeout aapke caller ke timeout se chhota hona chahiye.** agar aapke clients das second mein surrender karte hain aur aap thirty allow karte hain, to aap un requests par kaam karte rahenge jiski koi sunn hi nahi raha — responses banate rahenge jo discard ho jati hain, capacity burn karte rahenge.

ab, retries. a retry ek aisi statement hai ki failure transient thi. woh statement aksar galat hai.

| Condition | Retry? | Why |
|---|---|---|
| Connection reset, DNS failure | Yes | Transient by nature |
| `503`, `502`, `504` | Yes | Server said it's a capacity problem |
| `429` | Yes, after `Retry-After` | You were told to slow down |
| `400`, `422` | **No** | The request is wrong. It will be wrong again |
| `401`, `403` | **No** | Credentials or permission. Retrying is a lockout |
| `404` | **No** | Absence is an answer |
| Read timeout after request was sent | **Only if idempotent** | You may be retrying work that already succeeded |

woh last row hai jo kaati hai. read timeout ka matlab nahi hai server ne kuch nahi kiya. isse matlab ho sakta hai server ne kaam kiya aur response kho di. `POST` ko idempotency key ke bina retry karna do cases, do invoices, do students bana sakta hai.

solution: ek **idempotency key**. client har logical operation ke liye ek unique value generate karta hai, header mein send karta hai, aur server use record karta hai. ek repeat same key ke saath, operation ko dobara perform karne ke bajaye original result return karta hai.

```python
def create_case(payload, idempotency_key: str):
    if (previous := store.get(idempotency_key)):
        return previous                    # replay the original answer
    result = _do_create(payload)
    store.put(idempotency_key, result)
    return result
```

key **atomically with the effect** ke saath record honi chahiye — create ke baad likha hua key, create aur record ke beech crash mein kho sakta hai — aur key operation aur caller ke liye scoped honi chahiye, global nahi.

### Backpressure: Honesty Under Load

unbounded queue buffer nahi hai. yeh eventually memory khatam karne ki ek promise hai, resilience ke roop mein dikhate hue.

jab system se use jyada kaam diya jata hai jo woh pura kar sakta hai, to uske paas teeno honest options hain: **shed** (429 ya 503 ke saath reject karein), **least valuable shed karein** (priority), ya **producer slow karein** (bounded queue jo block karta hai). sab kuch memory mein accept karna chafourth option hai, aur yeh ek temporary overload ko ek crash mein badal deta hai jo abhi accept kiya gaya kaam kho deta hai.

ek request tezi se reject karna, use accept karke hours baad fail hone se behtar service hai. caller ek tezi 503 se react kar sakta hai — retry, queue, human ko batayein. caller minute forty mein timeout par react nahi kar sakta.

### The Hygiene Checklist

yhi hai defaults ka set jo yeh decide karta hai ki kya service unattended rehkar healthy rehti hai:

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

aur ek aur: tail experience hai. average latency un users ko chupati hai jo zyada waqt inteezar karte hain. agar p50 200ms hai aur p99 8 seconds hai, to yeh ek tezi system with occasional hiccup nahi hai — ek user jo ek session mein twenty calls karta hai uske liye, tail ko kam se kam ek baar hit karne ki chance zyada hai. p50, p95, aur p99 report karein. tail optimise karein.

[BRANCH: "retry storm sach mein kaisa dikhta hai yeh dikha sakte hain?"]
→ Alternative 2: Examples

### The One That Matters

> **Throughput load ke under ek aisi contract hai jo aap nibhate hain.**

is chapter ka har design ek aise dheere dependency ko har kisi ka outage banane se inkar karta hai. Timeouts damage ko bound karte hain. Bounded concurrency self-inflicted overload rokti hai. Idempotency retries ko safe banati hai. Backpressure failure ko tez aur legible rakhti hai.

aur pichhle chapter ko isse jodne wali kya hai yeh note karein: F1.2.1 ka honest 503 tab hi reachable hai jab ek timeout exists jo ise produce kare. timeout wali system fail closed nahi hoti — woh hang kar rahi hai. jo available options mein worst hai, kyunki woh invisible hai aur capacity ko hostage rakh rahi hai.

### Closing — What to Think About Before Lesson 6

teen sawal:

1. concurrency parallelism se kaise alag hai? async kab madad karta hai aur kab nahi?
2. aapka timeout aapke caller ke timeout se chhota hona zaroori hai kyun? agar nahi to kya hota hai?
3. idempotency key kya hai, aur yeh retries ko safe kaise banati hai? kaunsa HTTP method specification ke according idempotent nahi hai?

Lesson 6 — Model Internals and Selection — ke liye isse sochein: aap ab load ke under ek promise nibha sakte hain. strand ka aakhri chapter woh hai jo aap use nibhate component ke baare mein hai — models mein asli taur par kya farq hai jinke beech aap choose karenge, aur bill aane par us chunav ko defend karenge.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "concurrency aur parallelism mein kya farq hai? kya ve ek hi cheez hain?"
> **Purpose:** Explain concurrency vs parallelism using a kitchen analogy.
> **Duration:** ~2 min

ek restaurant kitchen ko imagine karein.

**Concurrency** ek chef kai dishes bana raha hai. chef dish A ke liye sabzi kat raha hai, aur jab sabzi stove par pak rahi hai, woh dish B ke liye sabzi katna shuru kar deta hai. kisi bhi waqt sirf ek haath kaam kar raha hai, lekin kai dishes ek saath tezi se aage badh rahi hain. chef  waited ke dauran dishes ke beech switch karta hai — jab koi chij simmering hai, woh doosra kaam karta hai. yeh concurrency hai: waiting periods ko overlapping. ek chef, kai dishes, interleaved progress.

**Parallelism** kai chefs ek saath bana rahe hain. Chef A dish A bana raha hai, Chef B dish B, Chef C dish C. tihaai haath, tihaai dishes, asli taur par ek saath progress kar rahi hain. yeh parallelism hai: sach simultaneously execution.

ab, Python mein async ek-chef kitchen ki tarah hai. yeh concurrency deta hai — chef waited ke dauran dishes ke beech switch karta hai. lekin agar chef ko kuch aisa karna padhe jismein dono haath zaroorat hain — jaise ek heavy pot kitchen bhar maine lanea — to woh switch nahi kar sakta. woh sab kuch rakh dega. yeh blocking call hai: chef stuck hai, aur sabhi dishes stall ho gayi hain.

rule: agar kaam waiting involve karta hai — paani gungunane ke liye, customer ka order bhejne ke liye — to concurrency madad karta hai. agar kaam heavy computation involve karta hai — jaise bees minute tak ek gadha stew stirring — to aapko doosra chef chahiye. yeh parallelism hai. async ek-chef kitchen hai. yeh I/O ke liye great hai. yeh CPU-bound kaam ke liye bekaar hai.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "retry storm sach mein kaisa dikhta hai yeh dikha sakte hain?"
> **Purpose:** Concrete examples of retry storms and how to prevent them.
> **Duration:** ~2 min

yahan do asli retry storms hain, aur unko rokne ke liye kya karna chahiye tha.

**Example 1: The synchronized retry.** ek fintech platform transaction categories classify karne ke liye AI model ka use kar raha tha. unka endpoint mein retry policy: failure par, ek second wait karein aur retry karein. model provider ke paas ek chhota outage tha — 42 seconds. us window mein, har request fail hui aur exactly ek second baad retry hui. sabhi clients — hundreds — lockstep mein retry kar rahe the. ek second ke mark par, har client ne simultaneously retry send kiya. model provider, already degrade, retry ka ek burst paya jo uske normal traffic se bada tha. outage 42 seconds rahi lekin recover karne mein 8 minute lage, kyunki retries recovering provider ko lagta raha aur dobara down kar rahi thi. solution: full jitter — fixed one-second delay ke bajaye retry delay ko ek window mein randomize karein. sabhi clients ke ek hi waqt mein retry karne ke bajaye, woh spread-out window mein retry karte hain. burst slope ban jati hai.

```python
# Wrong: everyone retries at the same instant
await asyncio.sleep(1)

# Right: exponential growth with full jitter
delay = random.uniform(0, min(cap, base * 2 ** attempt))
await asyncio.sleep(delay)
```

**Example 2: The retried validation error.** ek healthcare platform ka endpoint patient records process karne se pehle validate karta tha. upstream system mein ek bug tha — woh malformed records bhej raha tha — `patient_id` missing — ek `400` status ke saath. retry policy `400` ko retry karti thi. isliye har malformed record ko tin baar retry kiya gaya, har baar wahi `400` ke saath fail hua. upstream system malformed records bhejti rahi, endpoint retry karta raha, aur queue badhti rahi endpoint memory khatam hone tak. solution: kabhi `400` ya `422` ko retry na karein. request galat hai. woh dobara galat hogi. ek validation error ko retry karna aise hai jaise aap apne math exam ko fail karne ke baad dobara likh rahe ho — aapko padhai karni chahiye, immediate dobara attempt nahi karni chahiye.

pattern: **retries ek aisi statement hai ki failure transient thi. woh statement aksar galat hai.** transient failures ko retry karein — connection resets, 503s, 429s. permanent failures ko kabhi retry na karein — 400s, 422s, 401s, 404s. aur jab aap retry karein to delay ko randomize karein. ek synchronized retry ek self-amplifying failure hai jo recovering dependency ko asli taur par recover hone se rokti hai.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "concurrency aur parallelism mein kya farq hai? kya ve ek hi cheez hain?" | After Opening — before "Concurrency vs Parallelism" | Alt 1: Analogy |
| 2 | "retry storm sach mein kaisa dikhta hai yeh dikha sakte hain?" | After "The Hygiene Checklist" — before "The One That Matters" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
