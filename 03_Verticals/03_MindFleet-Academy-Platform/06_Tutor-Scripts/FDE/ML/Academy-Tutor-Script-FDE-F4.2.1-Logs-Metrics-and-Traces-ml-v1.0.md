---
title: FDE-F4.2.1 — Logs, Metrics and Traces — ஆசிரியர் ஸ்கிரிப்ட் (தமிழ்) (Malayalam)
lesson_id: FDE-F4.2.1
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 4
language: ml
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 9, Lesson 1
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.2.1_Logs-Metrics-and-Traces.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)
---


# ஆசிரியர் ஸ்கிரிப்ட் — F D E-F4.2.1: Logs, Metrics மற்றும் Traces (Malayalam)

> **ഈ ஸ்கிரிப்ட் എന്ത് செய்கிறது:** F D E Programme, Strand F4, Unit 9, Lesson 1 — Logs, Metrics மற்றும் Traces கற்பிக்கிறது. ஒரு மாணவருடன் உரையாடும் ஆசிரியர் நடையில். விளக்கம், தொடர்பு, கோட் உதாரணங்கள் மூலம் ഈ பொருளை உண்மையில் உணர வைக்கிறது.
>
> **பயன்பாடு:** പ്രധാന ஸ்கிரிப்ட்தான் முதல் கற்பித்தல். விருப்ப ஸ்கிரிப்ட்கள் branching points-இல் மாணவருக்கு வேறு கோணம் தேவைப்படும்போது செயல்படுத்தப்படும். கோட் உதாரணங்கள் அனைத்து மொழி பதிப்புகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## പ്രധാന ஸ்கிரிப்ட்

### തുടക്കം — மூன்று signals, பதிலளிக்கப்படாத ஒரு கேள்வி

Tutor service learners subset-க்கு fail செய்யத் தொடங்குகிறது. Team telemetry வைத்திருக்கிறது — properly, vendor dashboard, fired alert:

| Signal | அது എന്ത് காட்டியது |
|---|---|
| **Metrics** | H T T P 500 rate 0.2% 4.1% வரை eleven minutes; p95 latency 300 ms உயர்ந்தது |
| **Logs** | `ERROR upstream_model_call_failed` — 1,843 occurrences, stack trace ஒரே மாதிரி ஒவ்வொரு முறையும் |
| **Traces** | 412 sampled traces failing span: model gateway call, 30 seconds timeout |

ஒவ்வொரு signal-உம் correct, team இன்னும் Monday 09:40-ல் matters എൻ്റെற ஒரே ചോദ്യംக்கு பதிலளிக்க முடியாது: **ഏത് learners affected, அவர்களிடம் நான் എന്ത് சொல்வது?**

Metric rate அறியும், population அறியாது. Log error அறியும், F4.1.3 constraint காரணமாக deliberately யார் എൻ്റെறு அறியாது. Trace failing call அறியும், sampled, count produce முடியாது. Three accurate instruments, *people* பற்றி ஒரு ചോദ്യംக்கும் பதிலளிக்க முடியாது, support queue நிரப்புகிறது, engineer population கைமுறையாக reconstruct செய்கிறார்.

Team failure detect செய்தது. Detection monitoring இலவசமாக தரும் பகுதி. Missing **context** — failure பற்றி new questions ask ചെയ്യാൻும் திறன், instrumentation சேர்க்காமல், redeploy ചെയ്യാൻாமல், பதில் more telemetry അല്ല. schema decision மாதங்களுக்கு முன்பு எடுக்கப்பட்டது: learner session carry செய்த request, tenant, release SHA அல்லது correlation identifier model call path-ஆல் carry செய்யவில்லை, three signals join முடியாது.

> **Monitoring நீங்கள் anticipated செய்த ചോദ്യംகளுக்கு பதிலளிக்கிறது. Observability நீங்கள் ചെയ്യാൻாத ചോദ്യംகளுக்கு பதிலளிக்கிறது. வித்தியாசம் signals ஒன்றுக்கொன்று, நீங்கள் care ചെയ്യാൻும் entities join ചെയ്യാൻ முடியுமா എൻ്റെபது.**

[BRANCH: "logs, metrics, traces வித்தியாசம் എന്ത്? interchangeably பயன்படுத்துவதை ചോദ്യംப்படுகிறேன்."]
→ விருப்பம் 1: analogy

### What Each Signal Is For

பொதுவான instrumentation error logs, metrics, traces interchangeable evidence என treat செய்வது, emit அதிகம் answer குறைவு systems സൃഷ്ടിക്കാൻுகிறது. ஒவ்வொன்றும் structurally certain questions capable, structurally மற்றவை incapable:

| Signal | Cost shape | Uniquely good at | Structurally cannot |
|---|---|---|---|
| **Metric** | Constant per series; new label value per expensive | Aggregates, rates, trends, alerting | "Which one" பதிலளிக்க — cardinality cost |
| **Log** | Per event; storage traffic உடன் வளர்கிறது | Single case exact detail | "How many" மலிவாக பதிலளிக்க — logs-லிருந்து count compute எல்லாவற்றின் மீதான query |
| **Trace** | Per request, usually sampled | Causality time எங்கு போனது എൻ്റെபது | "How many" — sample population അല്ല |

மூன்றாவது column design content. ஒரு கேள்வி பதிலளிக்க முடியும், சில signal *capable* എൻ്റെறால் மட்டுமே, question list இல்லாமல் instrumenting capability guessing ஆகும்.

**Cardinality metrics "which one" பதிலளிக்க முடியாது காரணம்.** `user_id` label metric, user-க்கு ஒரு time series. ten thousand learners-ல் metric operation-க்கு ten thousand series, series number store hold முடியும் அளவை விட அதிகமாகும் தருணத்தில், system data silently drop அல்லது fall over. vendor limitation അല്ല; data model arithmetic.

| Label | Cardinality | Effect |
|---|---|---|
| `status_code`, `method`, `route` | Tens low hundreds | Safe |
| `release_sha` | Week-க்கு சில | Safe, retention-ஆல் trimmed |
| `tenant_id` | Tens thousands | Borderline; acceptable, monitor |
| `user_id`, `session_id`, `request_id` | Unbounded | Metric label അല്ല — traces logs இதற்காக |

Consequence division of labour preference അല്ല: **metrics population trouble-ல் இருக்கிறது എൻ്റെறு கூறுகின்றன; traces logs individual case identify ചെയ്യുന്നു; join population enumerate செய்கிறது.** Join இல்லாமல், engineer interpolates, incident செயல்படும் போது population interpolating customer வரை wrong answer எப்படி அடைகிறது.

### Logs case-க்கானவை, query-க்கான structured

Log line available richest evidence, useless ஆக்க எளிதானது. Two disciplines instrument ஆக்குகின்றன: **fields emit, sentences അല്ല** — `user=u_2291 route=/tutor/ask status=500 code=upstream_timeout duration_ms=30012` queryable; "Error: upstream model call failed for user u_2291 while asking about..." readable, aggregate முடியாது. **narrative record-നെ விட பிரிக்கவும்** — useful incident logs prose இல்லை.

### Traces causality வாழும் இடம்

Trace request-க்கு spans tree, unique contribution **timing உடன் causal structure**: ഏത് call slow, ഏത് parent which child wait, retry loop வேலை double செய்த இடம்.

Two rules traces incident-ல் usable ஆக்குகின்றன: **failures force-sample** — 1% base rate-லும் 100% error traces வைக்கவும்; **correlation identifier ஒவ்வொரு hop-ஐயும் propagate செய்யவும்**, நீங்கள் own ചെയ്യാൻாத எதற்கும் calls உட்பட, trace failure வாழும் boundary-ல் precise ആയി முடிவடைகிறது.

### நீங்கள் claim ചെയ്യാൻ முடியும் എൻ്റെபதை தீர்மானிக்கும் sampling arithmetic

Sampling unavoidable, silently bounds நீங்கள் கூற முடியும்:

| Sample rate | நீங்கள் கூறலாம் | நீங்கள் கூறக்പോലുംாது |
|---|---|---|
| 100% | "1,843 requests failed" | — |
| 1% | "about 1,800 failed, ±" | "1,843 users affected" |
| 0.1% | "failure exists, இப்படி தோன்றுகிறது" | magnitude பற்றி ഏത്வும் |

Trap முதல் row-നെ போல நடுவு row read. Dashboard 1,800 sampled-ல் 18 failing traces காட்டுகிறது, ஒருவர் status update-ல் "18 learners affected" எழுதுகிறார், honest statement "approximately 1,800 requests, 18 examples". **Count estimate வித்தியாசம் customer-க்கு அனுப்பும் sentence.**

### Correlation Contract

Distributed system-ல் ஒவ்வொரு request-ലേക്ക്ம் ஒரு single identifier தேவை, entry முதல் deepest outbound call வரை exists, three signals join:

| Requirement | வித்தியாசமாக fail ஏன் |
|---|---|
| **Retries stable** | ஒவ்வொரு attempt new ID, retries separate incidents |
| **Every hop propagated** | Boundary நிறுத்த ID நீங்கள் own ചെയ്യാൻும் system half மட்டும் join |
| **Caller-ஏ திரும்பியது** | Response header இல்லை, support conversation server evidence tie முடியாது |
| **Every signal recorded** | Metrics exemplar link, logs field, traces trace span identifier |
| **Meaning இல்லாமல் free** | tenant user encode ID personal data routing input ஆகிறது |

Identifier தனியாக people பற்றிய ചോദ്യംக்கு பதிலளிக்க முடியாது. Four attributes, consistently attached, வேலையில் பெரும்பாலானவை:

| Attribute | பதிலளிக்கும் | Notes |
|---|---|---|
| **Correlation identifier** | "ഈ ஒரு request பற்றி எல்லாம் show ചെയ്യാൻுங்கள்" | Join key |
| **Release version commit SHA** | "Deploy உடன் தொடங்கியதா?" | Incident-ல் highest-value attribute |
| **Tenant account** | "One customer அல்லது அனைவரும்?" | Bounded cardinality, metric label safe |
| **Outcome category** | "failure, refusal, slow success?" | Degraded product broken-നെ விட distinguishes |

இரண்டாவது row emphasis  deserves. Production regressions பெரும்பாலானவற்றில், first useful கேள்வி "what changed", telemetry release identity carry ചെയ്യാൻாத system deploy log கைமுறையாக maintained-ல் ആ ചോദ്യംக்கு பதிலளிக்க கட்டாயப்படுத்துகிறது. **Release identity இல்லாத observability stack, தாங்கள் broken എൻ്റെறு கூறும் system, ஏன் എൻ്റെறு கூறாது.**

ഞാൻகாவது row A I systems specific. Refusal, grounding failure, timeout மூன்று வெவ்வேறு problems மூன்று வெவ்வேறு owners, அனைத்தையும் `status=200` அல்லது அனைத்தையும் `status=500` ஆக record ചെയ്യാൻும் system, act ചെയ്യാൻ முடியாத ஒன்றாக merge செய்கிறது.

### Question list design artefact

Instrumentation decisions build time-ல் cheap, incident செயல்படும் போது expensive. அவற்றை early முறையாக்கும் method எழுதப்பட்ட list:

> **Incident-ல் நீங்கள் ask ചെയ്യാൻும் பத்து ചോദ്യംகளை எழுதுங்கள், telemetry build ചെയ്യാൻ விருக்கும் ஒவ்வொன்றும் பதிலளிக்க முடியுமா എൻ്റെறு check ചെയ്യാൻுங்கள்.**

| # | கேள்வி | Signal பதிலளிக்கிறது |
|---|---|---|
| 1 | இப்போது நடக்கிறதா, rate எவ்வளவு? | Metric |
| 2 | எப்போது தொடங்கியது, minute-க்கு? | Metric, release SHA உடன் |
| 3 | Release உடன் தொடங்கியதா? | SHA-ஆல் Metric grouped |
| 4 | One tenant, one route, அல்லது அனைத்தும்? | Bounded labels Metric |
| 5 | Which requests fail, concretely? | Trace, force-sampled errors |
| 6 | Request-ல் எங்கு fail ஆனது? | Trace span |
| 7 | System decision, basis എന്ത്? | Outcome category Structured log |
| 8 | One learner report end end follow ചെയ്യാൻ முடியுமா? | Response header correlation identifier |
| 9 | Failure reads, writes, இரண்டும் affect செய்கிறதா? | Method route Metric |
| 10 | User-visible experience right now എന്ത്? | Synthetic check critical path metric |

Question 8 telemetry support capability ആയി மாற்றும் ஒன்று, question 10 teams skip ஒன்று. generic agent தரும் instrumentation இரண்டும் இல்லை, build time-ல் இரண்டும் cheap.

[BRANCH: "help அளிக்காத alert fired യഥാർത്ഥ உதாரணம் காட்ட முடியுமா?"]
→ விருப்பம் 2: examples

### Alerting What Users Feel

Alert raise இரண்டு வழிகள், ஒன்று pages யாரும் விரும்பாதது:

| Basis | உதாரணம் | Fails ஏன் |
|---|---|---|
| **Cause** | "CPU 80%-க்கு மேல்" | Threshold user experience fixed relation இல்லை |
| **Symptom** | "கடைசி 5 minutes-ல் 99% tutor requests succeeded-നെ விட குறைவு" | அது affected ஆனால் மட்டும் fire, wake விடுவதற்கு worth എൻ്റെபதன் definition |

Discipline alert **service-level objective** — users பெறுவது promise — cause metrics explain alert மட்டும், raise ஒருபோதும் இல்லை.

Three alert classes, three responses:

| Class | பொருள் | Response |
|---|---|---|
| **Page** | Users affected, action help ചെയ്യാൻ முடியும் | Immediate, wake ஒருவர் |
| **Ticket** | Days-ல் matter ചെയ്യാൻும் deterioration | അടുത്ത வேலை நாள், trend attached |
| **Record** | Decision, change, outcome worth keeping | யாரும் இல்லை |

மூன்றாவது class effort waste ஆகும் ஒன்று. Events எதிலும் act ചെയ്യാൻாத alerts emit, responders ignore channel பயிற்சி, first class degrade.

இரண்டு summary choices real problems invisible, defaults. **Mean tail hide செய்கிறது.** p50 latency 200 ms, 2% requests 30 seconds எடுக்க compatible, 2% support எழுதுகிறவர்கள். Latency population tolerance-க்கு ஏற்ற percentile report ചെയ്യാൻ வேண்டும் — பொதுவாக p95 p99 — request count tail absolute size visible. **Pool cohort hide செய்கிறது.** learners முழுவதும் aggregate error rate 1%-க்கு கீழே இருக்கலாம், ஒரு institution, region, device class 40%-ல் உள்ளது. F4.1.2 per-mode rule தீர்க்கும் அதே aggregation error, metrics-ல் appearing: **heterogeneous population மீது aggregate, majority minority பேச விடும் முடிவு.**

### முக்கியமான ஒன்று

> **Observability running system-നെ மாற்றாமல் new question ask ചെയ്യാൻும் திறன் — நீங்கள் ask ചെയ്യാൻ முடியும் ചോദ്യംகள், incident தேவைப்படும் மாதங்களுக்கு முன்பு schema ஆல் decided.**

Hook-இல் team three accurate instruments, affected learner name முடியாது, four attributes ஒருபோதும் request attach செய்யப்படவில்லை. Nothing misconfigured. Something omitted, cheaply, நீங்கள் എന്ത് தேவைப்படும் എൻ്റെறு எழுதிய தருணத்தில்.

Question list paperwork അല്ല എൻ്റെபது ஏன். அது imagined future incident-നെ today log line field ആയി மாற்றும் ஒரே mechanism — happened എന്ത് എൻ്റെறு learn ചെയ്യാൻும் team arguments എൻ്റെறு வாதிடும் team வித்தியாசம்.

### Closing — F4.2.2 க்கு முன் എന്ത് சிந்திக்க வேண்டும்

மூன்று ചോദ്യംகள்:

1. Metric "which one" பதிலளிக்க முடியாது ஏன், vendor limitation structural reason എന്ത്?
2. Correlation identifier ഏത് ஐந்து requirements satisfy ചെയ്യാൻ வேண்டும், meaning free ஏன் இருக்க வேண்டும்?
3. Mean incident hide ஏன், வேறு instrument-ல் தெரியும் அதே error എന്ത്?

F4.2.2 — Continuous Delivery and Release Gates — க்கு முன்: ഈ evidence release refuse ചെയ്യാൻும் basis, exactly running എന്ത് verify, rollback இல்லாத version invent ചെയ്യാൻாமல் ஆகிறது.

---

## விருப்பம் 1: analogy

> **trigger:** "logs, metrics, traces வித்தியாசம் എന്ത്? interchangeably பயன்படுத்துவதை ചോദ്യംப்படுகிறேன்."
> **purpose:** city-traffic analogy பயன்படுத்தி மூன்று signals விளக்கவும்.
> **duration:** ~2 min

Distributed system-നെ city என சிந்தியுங்கள், observability city council roads-ல் എന്ത് நடக்கிறது എൻ്റെறு அறிந்துகொள்ளும் விதம். மூன்று instruments, ஒவ்வொன்றும் structurally different கேள்வி வகை.

**Metrics** traffic counters — intersection ஒவ்வொன்றிலும் tally, cars hour எத்தனை கடந்தன. rate கூறுகின்றன: "bridge 9am-ல் 20% உயர்ந்தது." per intersection cheap, new road count ചെയ്യാൻ per expensive. crucially, traffic counter *which car* causing problem கூற முடியாது. every individual license plate count counter put, ten thousand series, system fall over. cardinality — "which one" cost.

**Logs** incident reports — crash பின் police officer notebook. ஒரு specific case நடந்தது ശരിயாக கூறுகின்றன: "car A 5th street intersection 9:14 red light ஓடியது, weather clear." rich detailed, count cheaply பெற முடியாது — crash count ஒவ்வொரு notebook read தேவை. prose ആയി எழுத log — "driver upset, weather bad" — unqueryable; field-based form — "intersection=5th, status=red_light, duration_ms=30" — aggregateable.

**Traces** one car GPS tracking. causal structure கூறுகின்றன — ഏത് road slow, intersection which wait, detour ten minutes சேர்த்த இடம். sampled: ஒவ்வொரு second ஒவ்வொரு car track முடியாது. trace "one failing request time எப்படி spent" എൻ്റെறு கூறலாம் "how many requests failed" അല്ല — sample population അല്ല.

Mistake interchangeable என treat செய்வது. "which learner affected" traffic counter-லிருந்து பதிலளிக்க முடியாது, identity கேள்வி, identity unbounded cardinality. "how many affected" single incident report-லிருந்து பதிலளிக்க முடியாது. மூன்று signals, correlation identifier-ஆல் join — license plate GPS tag entry exit வரை carry — "rate up" (metric) "ഈ ஒரு request fail" (log) "population இது" (join). Join இல்லாமல், ஒவ்வொன்றும் work ചെയ്യാൻும் மூன்று instruments, connect ഏത്வும் இல்லை.

---

## விருப்பம் 2: examples

> **trigger:** "help அளிக்காத alert fired യഥാർത്ഥ உதாரணம் காட்ட முடியுமா?"
> **purpose:** production-ல் observability failures concrete உதாரணங்கள்.
> **duration:** ~2 min

Observability failures மூன்று உதாரணங்கள், ஒவ்வொன்றும் എന്ത് கற்பிக்கிறது.

**உதாரணம் 1: யாரையும் wake ചെയ്യാൻாத CPU alert.** Platform cause-based alert: "CPU 80% மேல்". nightly batch job 3am-ல் fire, on-call engineer ஒவ்வொரு முறை wake, no users affect ചെയ്യാൻும் நிலை — batch deadline இல்லாத background work. real incident — peak hours model gateway timeout — CPU alert raise ஆகவில்லை, requests queued போது CPU low இருந்தது. cause metric user experience fixed relation இல்லை: affect ഏത്வும் இல்லாத conditions pages, affect ചെയ്യാൻும் ஒன்றுக்கு silent. fix symptom alert: "கடைசி 5 minutes-ல் 99% tutor requests succeeded-നെ விட குறைவு". lesson: service-level objective alert, cause metrics alert explain மட்டும், raise ஒருபோதும் இல்லை.

**உதாரணம் 2: tail hide செய்த mean.** Dashboard p50 latency 200 ms report, tolerance உள்ளளவு. 2% requests 30 seconds எடுத்தன — model gateway timeout retry. 2% support எழுதுகிறவர்கள், p50 fast பெரும்பாலான requests എൻ്റെபதால் compatible. mean tail hide செய்கிறது. Latency population tolerance-க்கு ஏற்ற percentile report — பொதுவாக p95 p99 — request count tail absolute size visible. lesson: mean default, real problems invisible.

**உதாரணம் 3: missing correlation identifier.** Tutor service learners subset-க்கு fail. metrics (rate 4.1% வரை), logs (1,843 identical errors), traces (412 sampled, gateway timeout) team வைத்திருந்தது. ஒவ்வொரு signal correct. learner session carry செய்த request, tenant, release SHA correlation identifier model call path-ஆல் carry செய்யவில்லை — three signals join முடியாது. Engineer affected population ninety minutes கைமுறையாக reconstruct, support queue நிரப்பியது. lesson: question list design artefact; missing attribute cost line code അല്ല, hour அதிகம் எடுக்கும் incident.

மூன்றிலும் pattern: தோல்வி missing instrument bad threshold അല്ല. months முன்பு எடுக்கப்பட்ட schema decision — cause symptom இன்றி alerting, mean tail അല്ല report, correlation identifier omit — ஒவ்வொரு omission incident போது answerable question interpolation ஆக மாற்றியது.

---

## branching points இன் சுருக்கம்

| # | trigger text | main script-இல் இடம் | விருப்பம் |
|---|---|---|---|
| 1 | "logs, metrics, traces வித்தியாசம் എന്ത്? interchangeably பயன்படுத்துவதை ചോദ്യംப்படுகிறேன்." | Opening-ലേക്ക്ப் பிறகு — "What Each Signal Is For" க்கு முன் | விருப்பம் 1: analogy |
| 2 | "help அளிக்காத alert fired യഥാർത്ഥ உதாரணம் காட்ட முடியுமா?" | "Question list design artefact" க்குப் பிறகு — "Alerting What Users Feel" க்கு முன் | விருப்பம் 2: examples |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | முதல் draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
