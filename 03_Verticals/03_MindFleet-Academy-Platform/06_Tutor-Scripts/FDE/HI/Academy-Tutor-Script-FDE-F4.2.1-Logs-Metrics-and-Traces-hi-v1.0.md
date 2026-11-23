---
title: FDE-F4.2.1 — Logs, Metrics and Traces — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F4.2.1
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 4
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 9, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.2.1_Logs-Metrics-and-Traces.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F4.2.1: Logs, Metrics और Traces

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F4, Unit 9, Lesson 1 — Logs, Metrics और Traces सिखाती है। एक-एक विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है। 
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं। 
---

## मुख्य स्प्ट

### शुरुवात — tee signals, jawab nahi diya gaya ek sawaal

Tutor service learners के एक subset के लिए fail होना shuru होती है। team के पास telemetry है — properly, vendor dashboard, fired alert:

| Signal | ye क्या dikhaya |
|---|---|
| **Metrics** | H T T P 500 rate 0.2% से 4.1% तक eleven minutes में; p95 latency 300 ms up |
| **Logs** | `ERROR upstream_model_call_failed` — 1,843 occurrences, stack trace har baar same |
| **Traces** | 412 sampled traces failing span: model gateway call, 30 seconds timeout |

har signal correct है और team को Monday 09:40 पर matter करना वाला एक ही sawaal का jawab नहीं मिलता: **कौन से learners affect हैं, और unhein main क्या batau?**

metric rate जानती है population नहीं। log error जानती है, F4.1.3 constraint की vajah से deliberately नहीं जानती की कौन है। trace failing call जानती है और sampled है, इसलिए count produce नहीं कर सकती। tee accurate instruments, *logon* के baare में एक भी sawaal का jawab नहीं de सकती, support queue bhar रहा है, engineer population hand से reconstruct कर रहा है।

team ne failure detect किया था। detect वह hissa है jo monitoring आपको free में देगा। jo missing है वह **context** है — failure के baare में नए sawaal पूछने की kshamata, बिना instrumentation add kare, बिना redeploy kare, और jawab more telemetry नहीं था। ye एक schema decision थी jo mahino पहले li गई थी: learner का session carry कर रहा request tenant, release SHA ya correlation identifier के साथ model call path में carry नहीं किया गया था, इसलिए tee signals join नहीं ho सकते।

> **Monitoring वह sawaalon का jawab देता है jo aapne anticipate किए the. Observability वह sawaalon का jawab देता है jo aapne नहीं किए। farak ye है की signals aapas में और आपके jo entities matter हैं unhein join ho सकते हैं ya नहीं.**

[BRANCH: "logs, metrics, traces ka farak kya hai? interchangeably use karte suna hai."]
→ वैकल्पिक 1: analogy

### har signal ka kaam kya hai

सबसे common instrumentation error logs, metrics, traces को interchangeable evidence treat करना है, jo एक ज़्यादा emit करती है और कम jawab देती हैं। har एक structurally कुछ sawaalon में capable है और कुछ में incapable है:

| Signal | cost का shape | uniquely achha है | structurally नहीं कर सकता |
|---|---|---|---|
| **Metric** | har series constant; har नया label value expensive | aggregates, rates, trends, alerting | "कौन sa" का jawab — cardinality का cost है |
| **Log** | har event; storage traffic के साथ badhti है | एक single case का exact detail | "kitne हैं" का jawab sasti — logs से counts compute एक har cheez का query है |
| **Trace** | har request, usually sampled | causality और waqt कहाँ गया | "kitne हैं" — sample population नहीं है |

tisra column design का content है। एक sawaal का jawab mumkin है अगर कोई signal इससे *capable* है, to question list के बिना instrumenting capability guessing है।

**Cardinality metrics "कौन sa" के jawab नहीं de सकती kis vajah से.** `user_id` label वाले metric के लिए एक user के लिए एक time series create करता है। दस hazaar learners में दस hazaar series har metric har operation के लिए, और series की ginti store hold कर सकता है इससे ज़्यादा होने की position पर, system data silently drop करता है ya fall over करता है। ye vendor limitation नहीं है; ye data model की arithmetic है।

| Label | Cardinality | effect |
|---|---|---|
| `status_code`, `method`, `route` | दस से कम hundreds | Safe |
| `release_sha` |hafte में छोटा | Safe, retention से trimmed |
| `tenant_id` | दस से hazaar तक | Borderline; acceptable, monitor it |
| `user_id`, `session_id`, `request_id` | Unbounded | metric label नहीं — यहाँ traces और logs हैं |

consequence एक division of labour है jo preference नहीं है: **metrics बताती हैं की population trouble में है; traces और logs individual case pehchanti हैं; join उन्हें population enumerate करता है.** join के बिना, engineer interpolates, और incident chal रहे waqt population interpolating से एक गलत jawab customer तक pahunchta है।

### Logs case ke liye hai, query ke liye structured

log line available richest evidence है और useless banana सबसे आसान है। do disciplines ise instrument banati हैं: **fields emit करें, sentences नहीं** — `user=u_2291 route=/tutor/ask status=500 code=upstream_timeout duration_ms=30012` queryable है; "Error: upstream model call failed for user u_2291 while asking about..." readable है और aggregate नहीं ho सकता। **narrative record से alag करें** — useful incident logs में कोई prose नहीं होती।

### Traces causality ka rehne wala jagah hai

trace एक request के लिए spans का tree है, और उसकी unique contribution **timing के साथ causal structure** है: कौन si call slow थी, कौन si parent ne कौन से child के लिए wait किया, retry loop ne कहाँ kaam double किया।

do rules traces को incident में usable banati हैं: **failures force-sample करें** — 1% base rate पर भी 100% error traces rakho; और **correlation identifier har hop में propagate करें**, including किसी aisi cheez में calls jise aap own नहीं करते, warna trace failure rahne वाली boundary पर ekdum खत्म ho jati है।

### aap kya claim kar sakte ho iska faisla karne wali sampling arithmetic

sampling unavoidable है और वह chupke आपके लिए क्या kahna possible है उसकी bounds set कर देती है:

| Sample rate | aap क्या kah सकते ho | aap क्या नहीं kah सकते |
|---|---|---|
| 100% | "1,843 requests fail किए" | — |
| 1% | "lagbhag 1,800 fail किए, ±" | "1,843 users affect हैं" |
| 0.1% | "failure exist है और ye dikh रही है" | magnitude के baare में कुछ भी |

trap ye है की dusre row को पहले के roop में read करना। एक dashboard 1,800 sampled में 18 failing traces dikhati है और कोई "18 learners affect हैं" status update में likh देता है, jab honest statement है "lagbhag 1,800 requests, jisme हमारे पास 18 examples हैं". **count estimate का farak customer के पास bhejne वाला sentence है.**

### correlation contract

distributed system में har request के लिए एक single identifier की ज़रूरत है, entry से deepest outbound call तक exist करता है, taaki tee signals join ho sakein:

| Requirement | ye kyon fail होता है |
|---|---|
| **retries के across stable** | har attempt को नया ID mile, to retries alag incidents लगते हैं |
| **har hop में propagated** | boundary पर ruke वाला ID आपके own kare waale system के aadhaar पर ही join करता है |
| **caller को return किया गया** | response header में नहीं, to support conversation server evidence से tie नहीं ho सकता |
| **har signal में recorded** | metrics में एक exemplar link के roop में, logs में field के roop में, traces में trace ya span identifier के roop में |
| **meaning से alag** | tenant ya user encode करता हुआ ID personal data और routing input ban jata है |

identifier alag reh कर logon के baare में sawaal का jawab नहीं de सकता। चार attributes, consistently attached, kaam का ज़्यादा hissa करती हैं:

| Attribute | ye क्या jawab देता है | Notes |
|---|---|---|
| **Correlation identifier** | "is एक request के baare में sab कुछ dikhao" | join key |
| **Release version ya commit SHA** | "ye deploy के साथ shuru हुआ था?" | incident में सबसे highest-value attribute |
| **Tenant ya account** | "एक customer है ya sabhi?" | bounded cardinality, metric label safe है |
| **Outcome category** | "failure, refusal, ya slow success?" | degraded product को broken से distinguish करता है |

doosra row emphasis की ज़रूरत है। production regressions के zaada tar, pehla useful sawaal है "कुछ change हुआ?", और telemetry jisme release identity नहीं carry करती वह system deploy log से us sawaal का jawab dene पर force करता है jo hand में maintain किया गया है। **release identity के बिना observability stack, वह system है jo आपको bata सकती है की वह tod दिया गया है लेकिन ye नहीं bata सकती की kyon.**

chautha row A I systems के लिए specific है। refusal, grounding failure और timeout tee alag problems tee alag owners के साथ, और वह sab को `status=200` ya sab को `status=500` record करना system उन्हें एक में merge करता है jise कोई भी act नहीं कर सकता।

### question list design artefact hai

instrumentation decisions build time पर saste हैं और incident chal रहे waqt expensive हैं। वह उन्हें early moqarrird करने का tarika एक likhi हुई list है:

> **incident में आपके पूछने waale दस sawaal likh lo, और ye check करें की aapne jo telemetry बनाने वाला ho उसका har एक इससे jawab de सकता है.**

| # | sawaal | ye signal jawab देता है |
|---|---|---|
| 1 | ye abhi ho रहा है, और rate क्या है? | Metric |
| 2 | ye shuru हुआ कब, minute तक? | Metric, release SHA के साथ |
| 3 | ye release के साथ shuru हुआ था? | SHA से Metric grouped |
| 4 | एक tenant है, एक route है, ya sab? | bounded labels से Metric |
| 5 | कौन से requests fail कर रहे हैं, concretely? | Trace, force-sampled errors |
| 6 | request में ye कहाँ fail हुआ? | Trace span |
| 7 | system ne क्या decision लिया, और क्या basis पर? | outcome category के साथ Structured log |
| 8 | क्या main एक learner के report को end तक follow कर सकता hoon? | response header से correlation identifier |
| 9 | ye failure reads, writes, ya दोनों को affect करता है? | method और route से Metric |
| 10 | user-visible experience abhi क्या है? | synthetic check ya critical path पर metric |

question 8 वह है jo telemetry को support की kshamata में badalti है, और question 10 वह है jo teams skip करती हैं। दोनों aisi instrumentation की ज़रूरत है jo कोई generic agent आपको नहीं देगा, और दोनों build time में saste हैं।

[BRANCH: "ek aisa alert ka real example dikha sakte ho jo fire hua lekin help nahi kiya?"]
→ वैकल्पिक 2: examples

### jo users feel uspe alerting

alert raise करने के do tarika हैं, और एक un pages banata है जिन्हें कोई नहीं चाहता:

| Basis | example | ye kyon fail होता है |
|---|---|---|
| **Cause** | "CPU 80% से ऊपर" | threshold का user experience से कोई fixed relation नहीं है |
| **Symptom** | "पीछे के 5 minutes में 99% tutor requests succeed के कम से कम" | ye tabhi fire होती है jab कोई affect ho रहा है, jo wake kerne के लिए worth है की definition है |

discipline ye है की **service-level objective** पर alert करें — users को jo मिलता है वह promise — और cause metrics सिर्फ़ alert explain करने के लिए use करें, kabhi raise करने के लिए नहीं।

तीन alert classes, tee responses:

| Class | meaning | response |
|---|---|---|
| **Page** | users affect हैं abhi और action help कर सकता है | immediate, कोई wake करें |
| **Ticket** | एक aisi deterioration jo din में matter karega | agla kaam का din, trend attached |
| **Record** | एक decision, change, outcome worth रखना | कोई नहीं |

tisri class वह है jisme एक बड़ा hissa effort waste होता है। un events पर alerts emit करना jinpe कोई act नहीं karega responders को ignore channel train करता है, jo pehli class को degrade करता है।

do summary choices real problems invisible banati हैं, और दोनों defaults हैं। **Mean tail hide करता है.** p50 latency 200 ms, 2% requests 30 seconds लेते हैं ye compatible है, और 2% support likhne वाले हैं। latency को population की tolerance के moqarrird percentile पर report करना चाहिए — usually p95 और p99 — request count के साथ taaki tail की absolute size visible ho. **Pool cohort hide करता है.** learners के पूरे aggregate error rate 1% से कम ho सकता है, jab एक institution, region ya device class 40% पर ho. ye F4.1.2 के per-mode rule का wahi aggregation error है, metrics में dikha हुआ: **heterogeneous population पर कोई भी aggregate majority को minority के लिए bolne वाली decision है.**

### woh jo important hai

> **Observability एक running system को बिना change किए नए sawaal पूछने की kshamata है — और आपके पूछने waale sawaal, incident की ज़रूरत से mahino पहले एक schema से decided हैं.**

hook की team के पास tee accurate instruments the और वह affected learner का naam नहीं le saka, kyoki चार attributes kabhi किसी request से attach नहीं किए गए the. कोई cheez misconfigured नहीं थी। कोई cheez omitted थी, sasti, jab कोई भी आपको pata नहीं था की आपको क्या ज़रूरत padne waali है us waqt likhi थी।

ye है की question list paperwork नहीं है। ye एक aisi mechanism है jo imagined future incident को aaj के log line पर एक field में badalti है — और ye वह farak है aane waale team jo क्या हुआ ye सीखती है और team jo उसके baare में arguments करती है।

### closing — F4.2.2 se pehle kya sochna hai

तीन sawaal:

1. metric "कौन sa" का jawab नहीं de सकता क्या vajah से, और structural reason कौन है vendor limitation नहीं?
2. correlation identifier को कौन tee requirements satisfy karni चाहिए, और वह meaning से alag होना क्या vajah से चाहिए?
3. mean incident hide करता है क्या vajah से, और doosre instrument में देखा हुआ wahi error क्या है?

F4.2.2 — Continuous Delivery and Release Gates — से पहले: ye evidence release refuse kare के लिए basis, running का exactly verify, और rollback वह version invent किए बिना हुआ है।

---

## वैकल्पिक 1: analogy

> **trigger:** "logs, metrics, traces का farak क्या है? interchangeably use करते suna है."
> **purpose:** city-traffic analogy से tee signals samjhana.
> **duration:** ~2 min

is तरह socho. एक distributed system एक city की तरह है, और observability city council के road पर क्या ho रहा है उसकी samajh की तरह है। tee instruments हैं, और har एक structurally एक alag qisam के sawaalon के लिए suited है।

**Metrics** traffic counters हैं — har intersection पर tally, gadi एक ghanta में kakti है उसकी ginti. ye rate batayi हैं: "bridge पर 9am से 20% ऊपर". ye har intersection के लिए saste हैं और एक नया road count करने के लिए expensive हैं। और crucially, traffic counter *कौन si gadi* problem का कारण है ye नहीं bata सकता। अगर aap har individual license plate count करता counter lagao, to दस hazaar series ho jayega और system gir jayega. ye cardinality है — "कौन sa" का cost.

**Logs** incident reports हैं — crash के बाद police officer का notebook. ye एक specific case में exactly क्या हुआ बताती हैं: "car A 5th street intersection 9:14 पर red light chada, weather clear थी". ye rich और detailed हैं, लेकिन count sasti नहीं लिया जा सकता — crash की ginti ek-ek notebook padhne की ज़रूरत है। और prose में likha हुआ log — "driver upset था और weather kharab थी" — unqueryable है; field-based form — "intersection=5th, status=red_light, duration_ms=30" — aggregateable है।

**Traces** एक car की journey का GPS tracking है। ye causal structure batayi हैं — कौन si road slow थी, intersection ne कौन से wait किया, कहाँ detour ne दस minute add किया। लेकिन ye sampled हैं: aap har second har car track नहीं कर सकते। to trace ye बताया सकता है "एक fail request ne अपना waqt कहाँ guzaya" लेकिन "kitne requests fail किए" ye नहीं — sample population नहीं है।

गलत ye है की उन्हें interchangeable treat करना। "कौन सा learner affect है" का jawab traffic counter से नहीं mil सकता, kyoki ye एक identity का sawaal है और identity का cardinality unbounded है। "kitne affect हैं" का jawab एक single incident report से नहीं mil सकता। tee signals, correlation identifier से join — license plate ya GPS tag entry exit तक carry — "rate up है" (metric) से le कर "ye एक request fail हुआ" (log) तक "यहाँ population है" (join) तक jane देती हैं। join के बिना, आपके पास tee instruments हैं jo har एक kaam करते हैं और jo भी connect नहीं होते।

---

## वैकल्पिक 2: examples

> **trigger:** "एक aisa alert का real example dikha सकते ho jo fire हुआ लेकिन help नहीं किया?"
> **purpose:** production में observability failures के concrete examples.
> **duration:** ~2 min

observability failures के tee examples हैं, और har एक क्या sikhata है।

**example 1: वह CPU alert jo sabhi को wake करता था.** platform के पास एक cause-based alert था: "CPU 80% से ऊपर". ye rat 3am के batch job के dauraan nightly fire होती थी, on-call engineer को har baar wake करती थी, किसी affect नहीं kerne वाली condition के लिए — batch background kaam था जिसका कोई deadline नहीं था। साथ ही, एक real incident — peak hours में model gateway timeout — CPU alert fire नहीं हुई kyoki requests queued होते waqt CPU low rehta था। cause metric का user experience से कोई fixed relation नहीं था: ye affect नहीं kerne वाली conditions पर pages देती है और affect kerne वाली एक पर silent rehti है। fix symptom पर alert करना था: "पीछे के 5 minutes में 99% tutor requests succeed के कम से कम". lesson: service-level objective पर alert करें, और cause metrics सिर्फ़ alert explain kare के लिए use करें, kabhi raise kare के लिए नहीं।

**example 2: वह mean jo tail chupaya रही.** एक dashboard p50 latency 200 ms report करती थी, tolerance के अंदर थी। लेकिन 2% requests 30 seconds लेते the — model gateway call timeout और retry. 2% वह the jo support likh रहे the, और p50 उनके साथ compatible था kyoki zyadatar requests fast the. mean tail chupaya रहा। latency को population की tolerance के moqarrird percentile पर report करना चाहिए — usually p95 और p99 — request count के साथ taaki tail की absolute size visible ho. lesson: mean एक default है jo real problems invisible banati है।

**example 3: missing correlation identifier.** एक tutor service learners के subset के लिए fail होना shuru हुई। team के पास metrics (rate 4.1% तक ऊपर), logs (1,843 same errors), और traces (412 sampled, gateway timeout dikhati thin). har signal correct था। लेकिन learner का session carry कर रहा request, tenant, release SHA ya correlation identifier के साथ model call path में carry नहीं किया गया था — इसलिए tee signals join नहीं ho सकते the. engineer ne affected population ninety minutes में hand से reconstruct किया jab support queue bhar रहा था। lesson: question list design artefact है; missing attribute का cost line code नहीं है, वह एक aisa incident है jo एक ghanta ज़्यादा लेता है।

teenon में pattern: failure missing instrument ya bad threshold नहीं था। वह mahino पहले li हुई एक schema decision थी — cause पर symptom के bajaye alerting, mean को tail के bajaye report करना, correlation identifier omit करना — और har omission incident dauraan answerable sawaal को interpolation में badal दिया।

---

## branching points का सारांश

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "logs, metrics, traces का farak क्या है? interchangeably use करते suna है." | Opening के बाद — "har signal का kaam क्या है" से पहले | alt 1: analogy |
| 2 | "एक aisa alert का real example dikha सकते ho jo fire हुआ लेकिन help नहीं किया?" | "question list design artefact है" के बाद — "jo users feel uspe alerting" से पहले | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
