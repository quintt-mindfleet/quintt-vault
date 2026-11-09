---
title: FDE-F4.2.1 — Logs, Metrics and Traces — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F4.2.1
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 4
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 9, Lesson 1
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.2.1_Logs-Metrics-and-Traces.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F4.2.1: Logs, Metrics और Traces

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F4, Unit 9, Lesson 1 — Logs, Metrics और Traces सिखाती है. एक-एक विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में. व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है.
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है. वैकल्पिक स्คริप्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए. कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं.

---

## मुख्य स्คริप्ट

### शुरुवात — tee signals, jawab nahi diya gaya ek sawaal

Tutor service learners ke ek subset ke liye fail hona shuru hoti hai. team ke paas telemetry hai — properly, vendor dashboard, fired alert:

| Signal | ye kya dikhaya |
|---|---|
| **Metrics** | HTTP 500 rate 0.2% se 4.1% tak eleven minutes mein; p95 latency 300 ms up |
| **Logs** | `ERROR upstream_model_call_failed` — 1,843 occurrences, stack trace har baar same |
| **Traces** | 412 sampled traces failing span: model gateway call, 30 seconds timeout |

har signal correct hai aur team ko Monday 09:40 par matter karna wala ek hi sawaal ka jawab nahi milta: **kaunse learners affect hain, aur unhein main kya batau?**

metric rate jaanti hai population nahi. log error jaanti hai, F4.1.3 constraint ki vajah se deliberately nahi jaanti ki kaun hai. trace failing call jaanti hai aur sampled hai, isliye count produce nahi kar sakti. tee accurate instruments, *logon* ke baare mein ek bhi sawaal ka jawab nahi de sakti, support queue bhar raha hai, engineer population hand se reconstruct kar raha hai.

team ne failure detect kiya tha. detect woh hissa hai jo monitoring aapko free mein dega. jo missing hai woh **context** hai — failure ke baare mein naye sawaal puchne ki kshamata, bina instrumentation add kare, bina redeploy kare, aur jawab more telemetry nahi tha. ye ek schema decision thi jo mahino pehle li gayi thi: learner ka session carry kar raha request tenant, release SHA ya correlation identifier ke saath model call path mein carry nahi kiya gaya tha, isliye tee signals join nahi ho sakte.

> **Monitoring woh sawaalon ka jawab deta hai jo aapne anticipate kiye the. Observability woh sawaalon ka jawab deta hai jo aapne nahi kiye. farak ye hai ki signals aapas mein aur aapke jo entities matter hain unhein join ho sakte hain ya nahi.**

[BRANCH: "logs, metrics, traces ka farak kya hai? interchangeably use karte suna hai."]
→ वैकल्पिक 1: analogy

### har signal ka kaam kya hai

sabse common instrumentation error logs, metrics, traces ko interchangeable evidence treat karna hai, jo ek zyada emit karti hai aur kam jawab deti hain. har ek structurally kuch sawaalon mein capable hai aur kuch mein incapable hai:

| Signal | cost ka shape | uniquely achha hai | structurally nahi kar sakta |
|---|---|---|---|
| **Metric** | har series constant; har naya label value expensive | aggregates, rates, trends, alerting | "kaun sa" ka jawab — cardinality ka cost hai |
| **Log** | har event; storage traffic ke saath badhti hai | ek single case ka exact detail | "kitne hain" ka jawab sasti — logs se counts compute ek har cheez ka query hai |
| **Trace** | har request, usually sampled | causality aur waqt kahan gaya | "kitne hain" — sample population nahi hai |

tisra column design ka content hai. ek sawaal ka jawab mumkin hai agar koi signal isse *capable* hai, to question list ke bina instrumenting capability guessing hai.

**Cardinality metrics "kaun sa" ke jawab nahi de sakti kis vajah se.** `user_id` label wale metric ke liye ek user ke liye ek time series create karta hai. das hazaar learners mein das hazaar series har metric har operation ke liye, aur series ki ginti store hold kar sakta hai isse zyada hone ki position par, system data silently drop karta hai ya fall over karta hai. ye vendor limitation nahi hai; ye data model ki arithmetic hai.

| Label | Cardinality | effect |
|---|---|---|
| `status_code`, `method`, `route` | Das se kam hundreds | Safe |
| `release_sha` |hafte mein chhota | Safe, retention se trimmed |
| `tenant_id` | Das se hazaar tak | Borderline; acceptable, monitor it |
| `user_id`, `session_id`, `request_id` | Unbounded | metric label nahi — yahan traces aur logs hain |

consequence ek division of labour hai jo preference nahi hai: **metrics batati hain ki population trouble mein hai; traces aur logs individual case pehchanti hain; join unhe population enumerate karta hai.** join ke bina, engineer interpolates, aur incident chal rahe waqt population interpolating se ek galat jawab customer tak pahunchta hai.

### Logs case ke liye hai, query ke liye structured

log line available richest evidence hai aur useless banana sabse aasan hai. do disciplines ise instrument banati hain: **fields emit karo, sentences nahi** — `user=u_2291 route=/tutor/ask status=500 code=upstream_timeout duration_ms=30012` queryable hai; "Error: upstream model call failed for user u_2291 while asking about..." readable hai aur aggregate nahi ho sakta. **narrative record se alag karo** — useful incident logs mein koi prose nahi hoti.

### Traces causality ka rehne wala jagah hai

trace ek request ke liye spans ka tree hai, aur uski unique contribution **timing ke saath causal structure** hai: kaun si call slow thi, kaun si parent ne kaun se child ke liye wait kiya, retry loop ne kahan kaam double kiya.

do rules traces ko incident mein usable banati hain: **failures force-sample karo** — 1% base rate par bhi 100% error traces rakho; aur **correlation identifier har hop mein propagate karo**, including kisi aisi cheez mein calls jise aap own nahi karte, warna trace failure rahne wali boundary par ekdum khatam ho jati hai.

### aap kya claim kar sakte ho iska faisla karne wali sampling arithmetic

sampling unavoidable hai aur woh chupke aapke liye kya kahna possible hai uski bounds set kar deti hai:

| Sample rate | aap kya kah sakte ho | aap kya nahi kah sakte |
|---|---|---|
| 100% | "1,843 requests fail kiye" | — |
| 1% | "lagbhag 1,800 fail kiye, ±" | "1,843 users affect hain" |
| 0.1% | "failure exist hai aur ye dikh rahi hai" | magnitude ke baare mein kuch bhi |

trap ye hai ki dusre row ko pehle ke roop mein read karna. ek dashboard 1,800 sampled mein 18 failing traces dikhati hai aur koi "18 learners affect hain" status update mein likh deta hai, jab honest statement hai "lagbhag 1,800 requests, jisme hamare paas 18 examples hain". **count estimate ka farak customer ke paas bhejne wala sentence hai.**

### correlation contract

distributed system mein har request ke liye ek single identifier ki zaroorat hai, entry se deepest outbound call tak exist karta hai, taaki tee signals join ho sakein:

| Requirement | ye kyon fail hota hai |
|---|---|
| **retries ke across stable** | har attempt ko naya ID mile, to retries alag incidents lagte hain |
| **har hop mein propagated** | boundary par ruke wala ID aapke own kare waale system ke aadhaar par hi join karta hai |
| **caller ko return kiya gaya** | response header mein nahi, to support conversation server evidence se tie nahi ho sakta |
| **har signal mein recorded** | metrics mein ek exemplar link ke roop mein, logs mein field ke roop mein, traces mein trace ya span identifier ke roop mein |
| **meaning se alag** | tenant ya user encode karta hua ID personal data aur routing input ban jata hai |

identifier alag reh kar logon ke baare mein sawaal ka jawab nahi de sakta. chaar attributes, consistently attached, kaam ka zyada hissa karti hain:

| Attribute | ye kya jawab deta hai | Notes |
|---|---|---|
| **Correlation identifier** | "is ek request ke baare mein sab kuch dikhao" | join key |
| **Release version ya commit SHA** | "ye deploy ke saath shuru hua tha?" | incident mein sabse highest-value attribute |
| **Tenant ya account** | "ek customer hai ya sabhi?" | bounded cardinality, metric label safe hai |
| **Outcome category** | "failure, refusal, ya slow success?" | degraded product ko broken se distinguish karta hai |

doosra row emphasis ki zaroorat hai. production regressions ke zaada tar, pehla useful sawaal hai "kuch change hua?", aur telemetry jisme release identity nahi carry karti woh system deploy log se us sawaal ka jawab dene par force karta hai jo hand mein maintain kiya gaya hai. **release identity ke bina observability stack, woh system hai jo aapko bata sakti hai ki woh tod diya gaya hai lekin ye nahi bata sakti ki kyon.**

chautha row AI systems ke liye specific hai. refusal, grounding failure aur timeout tee alag problems tee alag owners ke saath, aur woh sab ko `status=200` ya sab ko `status=500` record karna system unhe ek mein merge karta hai jise koi bhi act nahi kar sakta.

### question list design artefact hai

instrumentation decisions build time par saste hain aur incident chal rahe waqt expensive hain. woh unhe early moqarrird karne ka tarika ek likhi hui list hai:

> **incident mein aapke puchne waale das sawaal likh lo, aur ye check karo ki aapne jo telemetry banane wala ho uska har ek isse jawab de sakta hai.**

| # | sawaal | ye signal jawab deta hai |
|---|---|---|
| 1 | ye abhi ho raha hai, aur rate kya hai? | Metric |
| 2 | ye shuru hua kab, minute tak? | Metric, release SHA ke saath |
| 3 | ye release ke saath shuru hua tha? | SHA se Metric grouped |
| 4 | ek tenant hai, ek route hai, ya sab? | bounded labels se Metric |
| 5 | kaunse requests fail kar rahe hain, concretely? | Trace, force-sampled errors |
| 6 | request mein ye kahan fail hua? | Trace span |
| 7 | system ne kya decision liya, aur kya basis par? | outcome category ke saath Structured log |
| 8 | kya main ek learner ke report ko end tak follow kar sakta hoon? | response header se correlation identifier |
| 9 | ye failure reads, writes, ya dono ko affect karta hai? | method aur route se Metric |
| 10 | user-visible experience abhi kya hai? | synthetic check ya critical path pe metric |

question 8 woh hai jo telemetry ko support ki kshamata mein badalti hai, aur question 10 woh hai jo teams skip karti hain. dono aisi instrumentation ki zaroorat hai jo koi generic agent aapko nahi dega, aur dono build time mein saste hain.

[BRANCH: "ek aisa alert ka real example dikha sakte ho jo fire hua lekin help nahi kiya?"]
→ वैकल्पिक 2: examples

### jo users feel uspe alerting

alert raise karne ke do tarika hain, aur ek un pages banata hai jinhe koi nahi chahta:

| Basis | example | ye kyon fail hota hai |
|---|---|---|
| **Cause** | "CPU 80% se upar" | threshold ka user experience se koi fixed relation nahi hai |
| **Symptom** | "peeche ke 5 minutes mein 99% tutor requests succeed ke kam se kam" | ye tabhi fire hoti hai jab koi affect ho raha hai, jo wake kerne ke liye worth hai ki definition hai |

discipline ye hai ki **service-level objective** pe alert karo — users ko jo milta hai woh promise — aur cause metrics sirf alert explain karne ke liye use karo, kabhi raise karne ke liye nahi.

teen alert classes, tee responses:

| Class | meaning | response |
|---|---|---|
| **Page** | users affect hain abhi aur action help kar sakta hai | immediate, koi wake karo |
| **Ticket** | ek aisi deterioration jo din mein matter karega | agla kaam ka din, trend attached |
| **Record** | ek decision, change, outcome worth rakhna | koi nahi |

tisri class woh hai jisme ek bada hissa effort waste hota hai. un events pe alerts emit karna jinpe koi act nahi karega responders ko ignore channel train karta hai, jo pehli class ko degrade karta hai.

do summary choices real problems invisible banati hain, aur dono defaults hain. **Mean tail hide karta hai.** p50 latency 200 ms, 2% requests 30 seconds lete hain ye compatible hai, aur 2% support likhne wale hain. latency ko population ki tolerance ke moqarrird percentile par report karna chahiye — usually p95 aur p99 — request count ke saath taaki tail ki absolute size visible ho. **Pool cohort hide karta hai.** learners ke poore aggregate error rate 1% se kam ho sakta hai, jab ek institution, region ya device class 40% par ho. ye F4.1.2 ke per-mode rule ka wahi aggregation error hai, metrics mein dikha hua: **heterogeneous population par koi bhi aggregate majority ko minority ke liye bolne wali decision hai.**

### woh jo important hai

> **Observability ek running system ko bina change kiye naye sawaal puchne ki kshamata hai — aur aapke puchne waale sawaal, incident ki zaroorat se mahino pehle ek schema se decided hain.**

hook ki team ke paas tee accurate instruments the aur woh affected learner ka naam nahi le saka, kyoki chaar attributes kabhi kisi request se attach nahi kiye gaye the. koi cheez misconfigured nahi thi. koi cheez omitted thi, sasti, jab koi bhi aapko pata nahi tha ki aapko kya zaroorat padne waali hai us waqt likhi thi.

ye hai ki question list paperwork nahi hai. ye ek aisi mechanism hai jo imagined future incident ko aaj ke log line par ek field mein badalti hai — aur ye woh farak hai aane waale team jo kya hua ye seekhti hai aur team jo uske baare mein arguments karti hai.

### closing — F4.2.2 se pehle kya sochna hai

teen sawaal:

1. metric "kaun sa" ka jawab nahi de sakta kya vajah se, aur structural reason kaun hai vendor limitation nahi?
2. correlation identifier ko kaun tee requirements satisfy karni chahiye, aur woh meaning se alag hona kya vajah se chahiye?
3. mean incident hide karta hai kya vajah se, aur doosre instrument mein dekha hua wahi error kya hai?

F4.2.2 — Continuous Delivery and Release Gates — se pehle: ye evidence release refuse kare ke liye basis, running ka exactly verify, aur rollback woh version invent kiye bina hua hai.

---

## वैकल्पिक 1: analogy

> **trigger:** "logs, metrics, traces ka farak kya hai? interchangeably use karte suna hai."
> **purpose:** city-traffic analogy se tee signals samjhana.
> **duration:** ~2 min

is tarah socho. ek distributed system ek city ki tarah hai, aur observability city council ke road par kya ho raha hai uski samajh ki tarah hai. tee instruments hain, aur har ek structurally ek alag qisam ke sawaalon ke liye suited hai.

**Metrics** traffic counters hain — har intersection pe tally, gadi ek ghanta mein kakti hai uski ginti. ye rate batayi hain: "bridge pe 9am se 20% upar". ye har intersection ke liye saste hain aur ek naya road count karne ke liye expensive hain. aur crucially, traffic counter *kaun si gadi* problem ka kaaran hai ye nahi bata sakta. agar aap har individual license plate count karta counter lagao, to das hazaar series ho jayega aur system gir jayega. ye cardinality hai — "kaun sa" ka cost.

**Logs** incident reports hain — crash ke baad police officer ka notebook. ye ek specific case mein exactly kya hua batati hain: "car A 5th street intersection 9:14 par red light chada, weather clear thi". ye rich aur detailed hain, lekin count sasti nahin liya ja sakta — crash ki ginti ek-ek notebook padhne ki zaroorat hai. aur prose mein likha hua log — "driver upset tha aur weather kharab thi" — unqueryable hai; field-based form — "intersection=5th, status=red_light, duration_ms=30" — aggregateable hai.

**Traces** ek car ki journey ka GPS tracking hai. ye causal structure batayi hain — kaun si road slow thi, intersection ne kaun se wait kiya, kahan detour ne das minute add kiya. lekin ye sampled hain: aap har second har car track nahi kar sakte. to trace ye bataya sakta hai "ek fail request ne apna waqt kahan guzaya" lekin "kitne requests fail kiye" ye nahi — sample population nahi hai.

galat ye hai ki unhe interchangeable treat karna. "kaunsa learner affect hai" ka jawab traffic counter se nahi mil sakta, kyoki ye ek identity ka sawaal hai aur identity ka cardinality unbounded hai. "kitne affect hain" ka jawab ek single incident report se nahi mil sakta. tee signals, correlation identifier se join — license plate ya GPS tag entry exit tak carry — "rate up hai" (metric) se le kar "ye ek request fail hua" (log) tak "yahan population hai" (join) tak jane deti hain. join ke bina, aapke paas tee instruments hain jo har ek kaam karte hain aur jo bhi connect nahi hote.

---

## वैकल्पिक 2: examples

> **trigger:** "ek aisa alert ka real example dikha sakte ho jo fire hua lekin help nahi kiya?"
> **purpose:** production mein observability failures ke concrete examples.
> **duration:** ~2 min

observability failures ke tee examples hain, aur har ek kya sikhata hai.

**example 1: woh CPU alert jo sabhi ko wake karta tha.** platform ke paas ek cause-based alert tha: "CPU 80% se upar". ye rat 3am ke batch job ke dauraan nightly fire hoti thi, on-call engineer ko har baar wake karti thi, kisi affect nahi kerne wali condition ke liye — batch background kaam tha jiska koi deadline nahi tha. saath hi, ek real incident — peak hours mein model gateway timeout — CPU alert fire nahi hui kyoki requests queued hote waqt CPU low rehta tha. cause metric ka user experience se koi fixed relation nahi tha: ye affect nahi kerne wali conditions pe pages deti hai aur affect kerne wali ek pe silent rehti hai. fix symptom pe alert karna tha: "peeche ke 5 minutes mein 99% tutor requests succeed ke kam se kam". lesson: service-level objective pe alert karo, aur cause metrics sirf alert explain kare ke liye use karo, kabhi raise kare ke liye nahi.

**example 2: woh mean jo tail chupaya rahi.** ek dashboard p50 latency 200 ms report karti thi, tolerance ke andar thi. lekin 2% requests 30 seconds lete the — model gateway call timeout aur retry. 2% woh the jo support likh rahe the, aur p50 unke saath compatible tha kyoki zyadatar requests fast the. mean tail chupaya raha. latency ko population ki tolerance ke moqarrird percentile par report karna chahiye — usually p95 aur p99 — request count ke saath taaki tail ki absolute size visible ho. lesson: mean ek default hai jo real problems invisible banati hai.

**example 3: missing correlation identifier.** ek tutor service learners ke subset ke liye fail hona shuru hui. team ke paas metrics (rate 4.1% tak upar), logs (1,843 same errors), aur traces (412 sampled, gateway timeout dikhati thin). har signal correct tha. lekin learner ka session carry kar raha request, tenant, release SHA ya correlation identifier ke saath model call path mein carry nahi kiya gaya tha — isliye tee signals join nahi ho sakte the. engineer ne affected population ninety minutes mein hand se reconstruct kiya jab support queue bhar raha tha. lesson: question list design artefact hai; missing attribute ka cost line code nahi hai, woh ek aisa incident hai jo ek ghanta zyada leta hai.

teenon mein pattern: failure missing instrument ya bad threshold nahi tha. woh mahino pehle li hui ek schema decision thi — cause pe symptom ke bajaye alerting, mean ko tail ke bajaye report karna, correlation identifier omit karna — aur har omission incident dauraan answerable sawaal ko interpolation mein badal diya.

---

## branching points का सारांश

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "logs, metrics, traces ka farak kya hai? interchangeably use karte suna hai." | Opening ke baad — "har signal ka kaam kya hai" se pehle | alt 1: analogy |
| 2 | "ek aisa alert ka real example dikha sakte ho jo fire hua lekin help nahi kiya?" | "question list design artefact hai" ke baad — "jo users feel uspe alerting" se pehle | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
