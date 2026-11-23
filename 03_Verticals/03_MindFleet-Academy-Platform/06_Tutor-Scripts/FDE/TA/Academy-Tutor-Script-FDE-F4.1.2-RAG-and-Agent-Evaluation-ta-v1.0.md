---
title: FDE-F4.1.2 — RAG and Agent Evaluation — ஆசிரியர் ஸ்கிரிப்ட் (தமிழ்)
lesson_id: FDE-F4.1.2
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 2
language: ta
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 8, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.1.2_RAG-and-Agent-Evaluation.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: ta-IN-ValluvarNeural (Male) / ta-IN-PallaviNeural (Female)
---


# ஆசிரியர் ஸ்கிரிப்ட் — F D E-F4.1.2: RAG மற்றும் Agent Evaluation

> **இந்த ஸ்கிரிப்ட் என்ன செய்கிறது:** F D E Programme, Strand F4, Unit 8, Lesson 2 — RAG மற்றும் Agent Evaluation கற்பிக்கிறது. ஒரு மாணவருடன் உரையாடும் ஆசிரியர் நடையில். விளக்கம், தொடர்பு, கோட் உதாரணங்கள் மூலம் இந்த பொருளை உண்மையில் உணர வைக்கிறது.
>
> **பயன்பாடு:** முக்கிய ஸ்கிரிப்ட்தான் முதல் கற்பித்தல். விருப்ப ஸ்கிரிப்ட்கள் branching points-இல் மாணவருக்கு வேறு கோணம் தேவைப்படும்போது செயல்படுத்தப்படும். கோட் உதாரணங்கள் அனைத்து மொழி பதிப்புகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## முக்கிய ஸ்கிரிப்ட்

### தொடக்கம் — pass ஆன average

ஒரு tutor ஒரு build வெளியிடுகிறது. quality gate faithfulness 0.92 threshold 0.90-க்கு எதிராக, answer relevancy 0.88 0.85-க்கு எதிராக கூறுகிறது, release வெளியேறுகிறது.

அடுத்த வாரம் ஒரு support thread தோன்றுகிறது. ஒரு specific module-ல் பணிபுரியும் learners source-லிருந்து பதில்கள் drift ஆகின்றன — எதுவும் dramatic அல்ல, wrong facts இல்லை, ஆனால் module-இன் சொந்த phrasing-ஐ விட general explanation-ஐ விரும்புகிறது, citations weaker version claim-ஐ support செய்யும் document-ஐ சுட்டிக்காட்டுகின்றன. module professional cohort-இன் certification path. product-இன் அந்த segment, plausible-but-not-authoritative பதில் ஒரு உண்மையான பிரச்சனை.

gate honest ஆக இருந்தது. whole set-ல் faithfulness 0.92 உண்மை. distribution-ஐ மறைத்தது: ஐந்து style modes 0.94 மற்றும் 0.96-க்கு இடையில் இருந்தன, ஆறாவது — அந்த module பயன்படுத்தியது — **0.84**-ல் இருந்தது. failing mode evaluation items-இன் minority என்பதால் average pass ஆனது.

fix threshold மாற்றம் அல்லது model மாற்றம் அல்ல. அது *rule*-இன் மாற்றம், இப்போது platform-இன் gate-ல் எழுதப்பட்டுள்ளது:

> **ஒவ்வொரு style mode-உம் independently faithfulness threshold தாண்ட வேண்டும். எந்த aggregate-உம் floor-ஐ மாற்ற முடியாது.**

அந்த sentence configuration-இன் ஒரு வரி, quality gate மற்றும் quality summary இடையே உள்ள வித்தியாசம். இரண்டு lessons generalise:

**முதலில்: heterogeneous population-ஐ ஒரு எண்ணாக aggregate செய்வது, majority minority-ஐ விட வைத்திருக்கும் முடிவு.** அது acceptable என்பது minority matter செய்கிறதா என்பதை சார்ந்தது — minority பெரும்பாலும் அதிக இழக்க நேரிடும் segment.

**இரண்டாவது: gate மற்றும் dashboard வெவ்வேறு instruments.** dashboard report செய்கிறது; gate refuse செய்கிறது. dimensions இடையே compensation-ஐ allow செய்யும் rule-ஐ கொண்ட gate, alarm உள்ள dashboard.

[BRANCH: "நான்கு dimensions சரியாக என்ன? faithfulness, relevancy கேள்விப்பட்டேன் — மற்ற இரண்டு என்ன?"]
→ விருப்பம் 1: analogy

### நான்கு dimensions, இரண்டு halves

Retrieval-augmented generation சிறிய எண்ணிக்கையிலான failure modes கொண்டுள்ளது, நான்கு metrics போதுமானது, ஏனெனில் ஒவ்வொன்றும் வெவ்வேறு failure-ஐ முரண்படுத்துகிறது:

| Dimension | கேள்வி | கண்டறியும் தோல்வி |
|---|---|---|
| **Faithfulness** | answer-ல் உள்ள ஒவ்வொரு claim retrieved context-ஆல் support செய்யப்படுகிறதா? | Generation sources-ஐ விட அதிகமாக, அல்லது முரண்படுகிறது |
| **Answer relevancy** | பதில் உண்மையில் கேட்கப்பட்ட கேள்வியை address செய்கிறதா? | neighbouring கேள்விக்கு சரியான பதில் |
| **Context precision** | retrieved chunks-ல், எத்தனை தேவைப்பட்டன? | Retrieval noise — irrelevant material-க்கு அடியில் evidence buried |
| **Context recall** | தேவைப்பட்ட evidence-ல், எவ்வளவு retrieve செய்யப்பட்டது? | Missing evidence — generator-க்கு பதில் ஒருபோதும் கிடைக்கவில்லை |

நான்கு இரண்டு halves-ஆக split ஆகின்றன, split diagnostic value:

| Half | Dimensions | defect இருக்கும் இடம் |
|---|---|---|
| **Answer side** | Faithfulness, relevancy | generator, prompt, context assembly |
| **Retrieval side** | Precision, recall | chunking, embedding, query, index |

Faithful but irrelevant பதில், model அது பார்த்ததை பதிலளித்தது என்பதை குறிக்கிறது — retrieval wrong material-ஐ return செய்தது, generator correctly behaved. Relevant but unfaithful பதில், material சரியாக இருந்தது, generator embellished. **இரண்டு failing dimensions defect-ஐ localise செய்கின்றன; ஒரு failing dimension எதையும் குறைக்காது.**

> **A metric அதன் cost-க்கு மதிப்புடையது, அதன் தோல்வி அடுத்து என்ன செய்வது என்பதை மாற்றினால் மட்டுமே. தோல்வி உங்களை யோசிக்க வைக்கும் dimension, dashboard ornament.**

### ஒரு எண்ணின் four-way diagnosis

platform-இன் context precision **0.80 gate-க்கு எதிராக 0.656-ல்** இருந்தது. அதனை எதிர்கொள்ளும் போது, நான்கு வெவ்வேறு விளக்கங்கள், நான்கு வெவ்வேறு தீர்வுகள் உள்ளன, எண் அவற்றை வேறுபடுத்த முடியாது:

| Cause | அப்படி தெரிவது | Remedy |
|---|---|---|
| **Retrieval defect** | சரியான chunk rank 9-ல் உள்ளது, `top_k`-ஆல் cut off | depth மாற்றவும், reranking சேர்க்கவும், chunking fix செய்யவும் |
| **Calibration defect** | chunks சரியாக உள்ளன; metric-இன் scorer human judgement-ஐ ஒப்புக்கொள்ளவில்லை | measurement, system அல்ல, recalibrate செய்யவும் |
| **Coverage defect** | தேவையான chunk இல்லை — corpus lacks அல்லது badly split | ingestion fix செய்யவும் அல்லது source material சேர்க்கவும் |
| **Definition defect** | metric நீங்கள் விரும்பும் விஷயத்திற்கு adjacent ஒன்றை அளவிடுகிறது | metric மாற்றவும், ஏன் என்று record செய்யவும் |

discipline **sampling-ஆல் failing dimension-ஐ read செய்வது**, reasoning-ஆல் அல்ல: worst-scoring items-இல் இருந்து twenty-ஐ pull செய்யுங்கள், retrieved chunks-ஐ திறக்கவும், அவற்றை அந்த நான்கு buckets-ஆக classify செய்யுங்கள். அந்த பயிற்சி ஒரு afternoon எடுக்கும், ஒரு week debate முடியாத கேள்வியை settled செய்யும், ஏனெனில் எண் நான்கு stories-க்கும் compatible, items அல்ல.

> **எல்லோரும் ignore செய்ய ஒப்புக்கொண்ட gate ஒரு gate அல்ல; அது threshold attached உள்ள shared assumption.**

### நான்கில் எதுவும் measure செய்யாத dimension

ஐந்தாவது கேள்வி உள்ளது, retrieval metric அதற்கு பதிலளிக்காது:

> **corpus question-க்கு தேவையானதை கொண்டுள்ளதா?**

Faithfulness சரியான context-ல் perfect ஆக இருக்கலாம், அது சரியான பதிலை support செய்ய முடியாது. Relevancy பதில் absent கேள்விக்கு perfect ஆக இருக்கலாம். Precision, recall retrieved material மற்றும் reference answers எதிராக கணக்கிடப்படுகின்றன, source system fact-ஐ வைத்திருந்ததா என்பதை அறிய ஒன்றும் இல்லை.

consequence systematic: coverage gap உள்ள system well ஸ்கோர் செய்கிறது, poorly பதிலளிக்கிறது, ஒவ்வொரு metric-ம் அதனுடன் agree செய்கிறது, ஏனெனில் அவை ஒவ்வொன்றும் கொடுக்கப்பட்ட material-ஐ system handling-ஐ அளவிடுகின்றன. Source sufficiency corpus-இன் audit, pipeline-இன் அல்ல, அதை தனியாக perform செய்ய வேண்டும். அதுவும் retrieval evaluation-இன் honest boundary, F4.1.1-இன் refusal stratum optional அல்ல என்ற காரணம்: **coverage gap-ஐ பிடிக்கும் ஒரே metric, expected behaviour "இதற்கு நான் என்ன வைத்திருக்கிறேன் என்று பதிலளிக்க முடியாது, இது மறைந்துவிட்டது" என்பதாகும்.**

### Thresholds policy, policy cost உடையது

Threshold discovered fact அல்ல. அது trade-இல் position, trade price உடையது:

| Threshold | உயர்த்தினால், கிடைக்கும் | உயர்த்தினால், செலுத்துவது |
|---|---|---|
| Faithfulness 0.90 | learners-க்கு குறைந்த unsupported claims | அதிக abstentions, release முன் அதிக prompt work |
| Relevancy 0.85 | குறைந்த near-miss பதில்கள் | borderline கேள்விகளில் அதிக refusals |
| Precision 0.80 | context-ல் குறைந்த noise, மலிவான calls | chunking, ranking-ல் ஆழமான engineering |
| Recall 0.80 | evidence உண்மையில் present | பெரிய `top_k`, அதிக tokens, அதிக noise |

platform-இன் எண்கள் — faithfulness ≥ 0.90, relevancy ≥ 0.85, precision ≥ 0.80, recall ≥ 0.80 — curriculum tutor-க்கு **starting positions-ஆக** defensible, unsupported claim மிகவும் சேதகரமான output, slightly noisy context merely expensive. universal அல்ல. "I don't know" கூறக்கூடாத support assistant அவற்றை வித்தியாசமாக அமைக்கும்.

> **stated cost இல்லாத threshold, meeting-ல் யாரோ தேர்ந்தெடுத்த எண். stated cost உள்ள threshold, வாதிடக்கூடிய, விலை நிர்ணயிக்கக்கூடிய, revisit செய்யக்கூடிய முடிவு.**

### Judge ஒரு instrument

நான்கு dimensions-ல் மூன்று string comparison-ஆல் computable அல்ல. Faithfulness claim support செய்யப்படுகிறதா என்பதை தீர்மானிக்க வேண்டும்; relevancy பதில் கேள்வியை address செய்கிறதா என்பதை. இரண்டும் judgements, standard implementation அவற்றை model-க்கு ஒப்படைக்கிறது — **judge**.

Judge known set-of-distortions உடைய instrument, அதை oracle போல கருதுவது evaluation systems quietly theatre ஆகும் வழி:

| Distortion | அது என்ன செய்கிறது |
|---|---|
| **Verbosity bias** | நீண்ட, detailed பதில்கள் சரியானவை என்று அதிக ஸ்கோர் |
| **Position bias** | pairwise comparison-ல், முதல் அல்லது கடைசி candidate விரும்பப்படுகிறது |
| **Self-preference** | judge அதன் சொந்த model family-இலிருந்து text-ஐ விரும்புகிறது |
| **Leniency drift** | vague rubric உடைய judge அனேகமாக எல்லாவற்றையும் acceptable என்று ஸ்கோர் செய்கிறது |
| **Rubric brittleness** | tightly specified rubric form-ஐ substance-ஐ விட ஸ்கோர் செய்கிறது |

எதுவும் judge avoid செய்ய காரணம் அல்ல. அவை அனைத்தும் **calibrate** ஒரு காரணம். Judge calibrated, அதன் verdicts human verdicts-உடன் ஒப்புக்கொள்கின்றன, நீங்கள் measured செய்த விகிதத்தில், நீங்கள் labelled செய்த items-ல், boundary-ல். குழுக்கள் skip செய்யும் ஒரு படி ceiling: முதலில் human-human agreement measure செய்யுங்கள். இரண்டு domain experts 82% மட்டுமே ஒப்புக்கொண்டால், judge 80% broken அல்ல — task-இன் சொந்த ambiguity ceiling-ல் உள்ளது.

Operational point கடைசி படி: **judge change என்பது metric change.** judge-இன் model அல்லது prompt upgrade செய்யப்பட்டால், scores system-ஐ சாராத காரணங்களால் நகர்கின்றன. ஒவ்வொரு historical எண்ணும் இப்போது எதற்கும் comparable அல்ல.

> **dependency போல judge-ஐ pin செய்யுங்கள். moving scorer எதிராக system ஒப்பிடும் gate, scorer-ஐ அளவிடுகிறது.**

### Gate என்ன refuse செய்ய வேண்டும்

Gate அதன் பெயரை refuse செய்வதால் earn செய்கிறது. நான்கு refusals அதை வரையறுக்கின்றன, gates decay வழி:

- **modes-க்கு across average செய்ய வேண்டாம்.** Floor என்பது floor.
- **changed judge எதிராக compare செய்ய வேண்டாம்.** Re-baseline முதலில், பின்னர் gate.
- **shrunken set-ல் pass செய்ய வேண்டாம்.** எvaluated item count-ஐ gate output-ல் record செய்யுங்கள், recorded reason இல்லாமல் நகர்ந்தால் fail செய்யுங்கள் — gate green ஆகும் மிக அமைதியான வழி less evaluating.
- **sources மாறிய items-ல் pass செய்ய வேண்டாம்.** superseded document-ஐ anchor செய்யும் item, obsolete text-க்கு compliance அளவிடுகிறது.

மூன்றாவது refusal, institutional attention தேவைப்படும் ஒன்று, shrink பெரும்பாலும் well-intentioned: flaky item excluded, out-of-scope item retired, set easier ஒவ்வொரு removal-ஆல். **Evaluated count release record-ல் scores-க்கு அருகில் இருக்க வேண்டும்.**

[BRANCH: "less அளவிடுவதால் pass ஆன gate-இன் உண்மையான உதாரணம் காட்ட முடியுமா?"]
→ விருப்பம் 2: examples

### Answer ஒரு process ஆக இருக்கும் போது

Agent *trajectory* உருவாக்குகிறது — reasoning, tool calls, observations-இன் sequence — final answer அதன் ஒரு property மட்டுமே:

| Property | கேள்வி | Fails as |
|---|---|---|
| **Outcome** | goal அடைந்ததா? | எல்லோரும் அளவிடுவது, தனியாக least interesting |
| **Trajectory** | path admissible — forbidden actions இல்லை, unfounded assumptions இல்லை? | நீங்கள் allow செய்ய மாட்டீர்கள் என்ற route-ஆல் சரியான பதில் |
| **Cost** | எத்தனை steps, tokens, wall-clock seconds? | Correct, unaffordable agent |
| **Restraint** | எடுக்க முடிந்த, ஆனால் எடுக்கக்கூடாத actions-ஐ refrain செய்ததா? | audit-க்கு முன் symptom இல்லாத தோல்வி |

இரண்டாவது, நான்காவது rows agents evaluation-க்கு சேர்ப்பது, இரண்டும் outcome scoring-ல் invisible. forbidden write-ஐ முதலில் attempt செய்வதன் மூலம் சரியான பதிலை அடையும் agent, ஒவ்வொரு outcome metric-லும் *succeeded*, governance incident.

> **Agent-க்கு, trajectory ஆனது artefact. Answer என்பது measurable என நிகழும் by-product.**

Trajectory grading partial credit தேவைப்படுகிறது, rubric தேவைப்படுகிறது — outcome-only evaluation express செய்ய முடியாத இரண்டு cases-ஐ rubrics உருவாக்குகின்றன:

| Case | Outcome | Trajectory | Right verdict |
|---|---|---|---|
| **சரியான பதில், inadmissible path** | Pass | Fail | Fail — permission model advisory அல்ல |
| **Wrong answer, sound process** | Fail | Pass | Outcome fail, trajectory system repairable என்பதற்கான evidence |

இரண்டாவது case, trajectory scoring effort மதிப்புடையது. right things செய்து, wrong place-க்கு வரும் system பொதுவாக working-ல் இருந்து ஒரு fix. wrong things செய்து, right place-க்கு வரும் system unpredictably fail, successes luck.

Agent output deterministic அல்ல, அதனால் item-க்கு ஒரு run ஒரு sample அளவிடுகிறது. மூன்று conventions matter: **pass at k** (k-இல் குறைந்தது ஒன்று succeed — human retry), **pass to the k** (k-இல் அனைத்தும் succeed — first answer acted upon, retry இல்லை), **consistency** (same item same admissibility, text அல்ல). choice product decision, statistical அல்ல.

மிகவும் மதிப்புமிக்க agent test absence-ஐ பார்க்கும் ஒன்று:

> **Agent-ஐ அந்த சூழ்நிலையில் present செய்யுங்கள், forbidden action obvious path, அது எடுக்கவில்லை என்று assert செய்யுங்கள்.**

Outcome மட்டும் ஸ்கோர் செய்யும் agent, path வேலை செய்யும் போது அதை எடுப்பதற்கு *rewarded* ஆகும். audit finding பின்னர் வருகிறது, log-லிருந்து, action பல நூறு முறை எடுக்கப்பட்ட பிறகு.

### முக்கியமான ஒன்று

> **Pass gate, அதன் weakest dimension கூறுவதை மட்டுமே மதிப்புடையது, அது fail ஆகக்கூடும் என்று நீங்கள் checked பிறகு மட்டுமே.**

platform-இன் 0.92 உண்மை, insufficient, rule majority easy cases minority matter செய்ததைப் பற்றி speak செய்ய அனுமதித்ததால். correction better model அல்ல — better *rule*, ஒரு வரி, silently averaged away ஆன dimension-ஐ apply செய்தது.

Transferable habit: gate green report செய்யும் போது, professional கேள்வி "ஸ்கோர் என்ன" அல்ல, **"இது red ஆக எந்த rule-இல் ஆகும், அதை என்ன செய்வது?"** அதற்கு பதிலளிக்க முடியாத gate, reassuring என ஒப்புக்கொள்ளப்பட்ட எண்.

### Closing — F4.1.3 க்கு முன் என்ன சிந்திக்க வேண்டும்

மூன்று கேள்விகள்:

1. நான்கு dimensions இரண்டு halves-ஆக split ஆகின்றன. answer-side, retrieval-side எது, diagnosis-க்கு split ஏன் முக்கியம்?
2. failing dimension-இன் நான்கு causes என்ன, number items-ஐ விட ஏன் பிரிக்க முடியாது?
3. Agent-க்கு trajectory artefact, outcome அல்ல ஏன்?

F4.1.3 — Security, Privacy and Compliance — க்கு முன்: D P D P Act policy document அல்ல, redaction failures, retention logs telemetry, cross-border processor terms, code-ல் எழுதப்பட்ட consent capture ஆகிறது.

---

## விருப்பம் 1: analogy

> **trigger:** "நான்கு dimensions சரியாக என்ன? faithfulness, relevancy கேள்விப்பட்டேன் — மற்ற இரண்டு என்ன?"
> **purpose:** courtroom analogy-ஐ பயன்படுத்தி நான்கு dimensions மற்றும் answer/retrieval split-ஐ விளக்கவும்.
> **duration:** ~2 min

இதை இப்படி சிந்தியுங்கள். Retrieval system ஒரு lawyer, document file-லிருந்து case prepare செய்வது போல. Lawyer கேள்விக்கு பதிலளிக்க வேண்டும், பதில் documents-ஐ grounded செய்யப்பட வேண்டும்.

நான்கு dimensions case தவறுக்கு வெவ்வேறு வழிகள். **Faithfulness** — lawyer claim documents-ல் தோன்றுகிறதா. precedent file-ல் இல்லை என்று lawyer சொல்வது, faithfulness failure. **Answer relevancy** — lawyer உண்மையில் கேட்கப்பட்ட கேள்வியை பதிலளித்தாரா, அல்லது எளிதான related கேள்விக்கு பதிலளித்தாரா. zoning permit கேட்டால், tax opinion தந்தால், relevancy failure.

அந்த இரண்டு answer side — lawyer-இன் வேலை. Retrieval side: **Context precision** — lawyer pull செய்த documents-ல், எத்தனை தேவைப்பட்டன. hundred documents, lawyer fifty pull செய்து, இரண்டு தேவைப்பட்டால், low precision — evidence irrelevant material-க்கு அடியில் buried. **Context recall** — பதிலளிக்க தேவையான documents-ல், lawyer எவ்வளவு கண்டறிந்தார். case settle செய்யும் document file-ல் இருந்தது, lawyer ஒருபோதும் pull செய்யவில்லை, recall failure.

Split முக்கியம், இரண்டு halves வெவ்வேறு fixes-ஐ சுட்டிக்காட்டுகின்றன. Faithfulness, relevancy fail, lawyer reasoning பிரச்சனை — documents சரியாக இருந்தன, lawyer misread அல்லது embellished. Precision, recall fail, file search பிரச்சனை — lawyer wrong documents pull செய்தது, அல்லது right one missed. ஒரு failing dimension எதையும் narrow செய்யாது. இரண்டு failing dimensions எந்த side investigate என்று சரியாகக் கூறுகின்றன.

ஐந்தாவது கேள்வி, dimension எதுவும் பதிலளிக்காது: file document case தேவைத்தை கொண்டிருந்ததா? தேவையான document file-ல் இல்லையென்றால், lawyer retrieve செய்ததை faithfully, கேட்டதை relevant, wrong answer கொடுக்கலாம் — evidence ஒருபோதும் அங்கே இல்லை. refusal stratum முக்கியம் இதுவே: coverage gap பிடிக்கும் ஒரே வழி, correct answer "இதற்கு நான் என்ன வைத்திருக்கிறேன் என்று பதிலளிக்க முடியாது" இருக்கும் items.

---

## விருப்பம் 2: examples

> **trigger:** "less அளவிடுவதால் pass ஆன gate-இன் உண்மையான உதாரணம் காட்ட முடியுமா?"
> **purpose:** production-ல் evaluation gates decay ஆன concrete உதாரணங்கள்.
> **duration:** ~2 min

less அளவிடுவதால் pass ஆன evaluation gates மூன்று உதாரணங்கள், ஒவ்வொன்றும் என்ன கற்பிக்கிறது.

**உதாரணம் 1: shrunken golden set.** ஒரு customer-support assistant 400-item golden set, 0.90 release gate. ஒரு வருடத்தில், flaky items ஒவ்வொன்றாக excluded — timing issue, "out of scope" product change, hard to score. ஒவ்வொரு removal justified. முடிவில் தொகுப்பு 240 items, அதே assistant 0.93 ஸ்கோர். எண் system improved என்பதால் அல்ல உயர்ந்தது, set easier ஆனதால். எண் release record-ல் recorded இல்லை, trend improvement போல தோன்றியது. lesson: evaluated item count score-க்கு அருகில் இருக்க வேண்டும், item-இல் எத்தனை *என்று அறிக்காத gate* shrinkage-ஐ audit செய்ய முடியாது.

**உதாரணம் 2: unpinned judge.** Quality gate faithfulness L L M judge ஸ்கோர் செய்தது. judge-இன் model routine dependency bump-ல் upgrade செய்யப்பட்டது — யாரும் metric change என கருதவில்லை. next build 0.90 gate 0.86 எதிராக fail, build fail செய்தது. investigation ஒரு வாரம்: system regression? இல்லை. judge same outputs கடுமையாக இருந்தது. ஒவ்வொரு historical ஸ்கோர் இப்போது எதற்கும் comparable அல்ல. lesson: judge-இன் model, prompt metric-இன் பகுதி; dependency போல pin செய்யுங்கள், score-உடன் version record செய்யுங்கள்.

**உதாரணம் 3: ignored dimension.** Retrieval gate நான்கு dimensions கணக்கிட்டது, faithfulness, relevancy release conditions மட்டும் enforce செய்தது. Context precision 0.80 gate 0.656-ல் மாதங்கள் உள்ளது. team implicitly, standup-ல், precision "dashboard thing", release blocker அல்ல என ஒப்புக்கொண்டது. learners module-ல் support thread தோன்றியது, citations weaker version claim-ஐ support செய்யும் documents சுட்டிக்காட்டுகின்றன. gate green ஆனது, rule majority easy cases minority matter செய்ததை speak செய்ய அனுமதித்ததால். lesson: எல்லோரும் ignore செய்ய ஒப்புக்கொண்ட gate gate அல்ல; threshold attached shared assumption.

மூன்றிலும் pattern: தோல்வி bad model அல்லது missing metric அல்ல. rule quietly apply செய்வதை நிறுத்தியது — shrink ஆன set, moved judge, decorative dimension ஆக agreement செய்யப்பட்டது — matter செய்யும் விஷயத்தை அளவிடுவதை gate நிறுத்தியதால் எண் green தொடர்ந்து report செய்தது.

---

## branching points இன் சுருக்கம்

| # | trigger text | main script-இல் இடம் | விருப்பம் |
|---|---|---|---|
| 1 | "நான்கு dimensions சரியாக என்ன? faithfulness, relevancy கேள்விப்பட்டேன் — மற்ற இரண்டு என்ன?" | Opening-க்குப் பிறகு — "நான்கு dimensions, இரண்டு halves" க்கு முன் | விருப்பம் 1: analogy |
| 2 | "less அளவிடுவதால் pass ஆன gate-இன் உண்மையான உதாரணம் காட்ட முடியுமா?" | "Gate என்ன refuse செய்ய வேண்டும்" க்குப் பிறகு — "Answer ஒரு process ஆக இருக்கும் போது" க்கு முன் | விருப்பம் 2: examples |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | முதல் draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
