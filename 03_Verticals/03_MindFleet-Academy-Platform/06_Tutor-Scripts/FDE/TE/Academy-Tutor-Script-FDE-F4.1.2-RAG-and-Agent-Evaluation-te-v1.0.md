---
title: FDE-F4.1.2 — RAG and Agent Evaluation — ஆசிரியர் ஸ்கிரிப்ட் (தமிழ்) (Telugu)
lesson_id: FDE-F4.1.2
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 2
language: te
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 8, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.1.2_RAG-and-Agent-Evaluation.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)
---



# ஆசிரியர் ஸ்கிரிப்ட் — F D E-F4.1.2: RAG மற்றும் Agent Evaluation (Telugu)

> **ఈ ஸ்கிரிப்ட் ఏమిటి செய்கிறது:** F D E Programme, Strand F4, Unit 8, Lesson 2 — RAG மற்றும் Agent Evaluation கற்பிக்கிறது. ஒரு மாணவருடன் உரையாடும் ஆசிரியர் நடையில். விளக்கம், தொடர்பு, கோட் உதாரணங்கள் மூலம் ఈ பொருளை உண்மையில் உணர வைக்கிறது.
>
> **பயன்பாடு:** ముఖ్యమైన ஸ்கிரிப்ட்தான் முதல் கற்பித்தல். விருப்ப ஸ்கிரிப்ட்கள் branching points-இல் மாணவருக்கு வேறு கோணம் தேவைப்படும்போது செயல்படுத்தப்படும். கோட் உதாரணங்கள் அனைத்து மொழி பதிப்புகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## ముఖ్యమైన ஸ்கிரிப்ட்

### ప్రారంభం — pass ஆன average

ஒரு tutor ஒரு build வெளியிடுகிறது. quality gate faithfulness 0.92 threshold 0.90-க்கு எதிராக, answer relevancy 0.88 0.85-க்கு எதிராக கூறுகிறது, release வெளியேறுகிறது.

తదుపరి வாரம் ஒரு support thread தோன்றுகிறது. ஒரு specific module-ல் பணிபுரியும் learners source-லிருந்து సమాధానంகள் drift ஆகின்றன — ఏదిவும் dramatic కాదు, wrong facts இல்லை, ஆனால் module-இன் சொந்த phrasing-ను விட general explanation-ను விரும்புகிறது, citations weaker version claim-ను support చేయడానికిும் document-ను சுட்டிக்காட்டுகின்றன. module professional cohort-இன் certification path. product-இன் ఆ segment, plausible-but-not-authoritative பதில் ஒரு నిజమైన பிரச்சனை.

gate honest ஆக இருந்தது. whole set-ல் faithfulness 0.92 உண்மை. distribution-ను மறைத்தது: ஐந்து style modes 0.94 மற்றும் 0.96-க்கு இடையில் இருந்தன, ஆறாவது — ఆ module பயன்படுத்தியது — **0.84**-ல் இருந்தது. failing mode evaluation items-இன் minority నాபதால் average pass ஆனது.

fix threshold மாற்றம் அல்லது model மாற்றம் కాదు. அது *rule*-இன் மாற்றம், இப்போது platform-இன் gate-ல் எழுதப்பட்டுள்ளது:

> **ஒவ்வொரு style mode-உம் independently faithfulness threshold தாண்ட வேண்டும். ఏ aggregate-உம் floor-ను மாற்ற முடியாது.**

ఆ sentence configuration-இன் ஒரு வரி, quality gate மற்றும் quality summary இடையே உள்ள வித்தியாசம். இரண்டு lessons generalise:

**முதலில்: heterogeneous population-ను ஒரு எண்ணாக aggregate செய்வது, majority minority-ను விட வைத்திருக்கும் முடிவு.** அது acceptable నాபது minority matter செய்கிறதா నాபதை சார்ந்தது — minority பெரும்பாலும் அதிக இழக்க நேரிடும் segment.

**இரண்டாவது: gate மற்றும் dashboard வெவ்வேறு instruments.** dashboard report செய்கிறது; gate refuse செய்கிறது. dimensions இடையே compensation-ను allow చేయడానికిும் rule-ను கொண்ட gate, alarm உள்ள dashboard.

[BRANCH: "నేనుகு dimensions సరైనயாக ఏమిటి? faithfulness, relevancy ప్రశ్నப்பட்டேன் — மற்ற இரண்டு ఏమిటి?"]
→ விருப்பம் 1: analogy

### నేనుகு dimensions, இரண்டு halves

Retrieval-augmented generation சிறிய எண்ணிக்கையிலான failure modes கொண்டுள்ளது, నేనుகு metrics போதுமானது, ஏனெனில் ஒவ்வொன்றும் வெவ்வேறு failure-ను முரண்படுத்துகிறது:

| Dimension | கேள்வி | கண்டறியும் தோல்வி |
|---|---|---|
| **Faithfulness** | answer-ல் உள்ள ஒவ்வொரு claim retrieved context-ஆல் support செய்யப்படுகிறதா? | Generation sources-ను விட அதிகமாக, அல்லது முரண்படுகிறது |
| **Answer relevancy** | பதில் உண்மையில் கேட்கப்பட்ட ప్రశ్నயை address செய்கிறதா? | neighbouring ప్రశ్నக்கு సరైనயான பதில் |
| **Context precision** | retrieved chunks-ல், எத்தனை தேவைப்பட்டன? | Retrieval noise — irrelevant material-க்கு அடியில் evidence buried |
| **Context recall** | தேவைப்பட்ட evidence-ல், எவ்வளவு retrieve செய்யப்பட்டது? | Missing evidence — generator-க்கு பதில் ஒருபோதும் கிடைக்கவில்லை |

నేనుகு இரண்டு halves-గా split ஆகின்றன, split diagnostic value:

| Half | Dimensions | defect இருக்கும் இடம் |
|---|---|---|
| **Answer side** | Faithfulness, relevancy | generator, prompt, context assembly |
| **Retrieval side** | Precision, recall | chunking, embedding, query, index |

Faithful but irrelevant பதில், model அது பார்த்ததை பதிலளித்தது నాபதை குறிக்கிறது — retrieval wrong material-ను return செய்தது, generator correctly behaved. Relevant but unfaithful பதில், material సరైనயாக இருந்தது, generator embellished. **இரண்டு failing dimensions defect-ను localise చేస్తాయి; ஒரு failing dimension எதையும் குறைக்காது.**

> **A metric அதன் cost-க்கு மதிப்புடையது, அதன் தோல்வி తదుపరిு ఏమిటి செய்வது నాபதை மாற்றினால் மட்டுமே. தோல்வி உங்களை யோசிக்க வைக்கும் dimension, dashboard ornament.**

### ஒரு எண்ணின் four-way diagnosis

platform-இன் context precision **0.80 gate-க்கு எதிராக 0.656-ல்** இருந்தது. அதனை எதிர்கொள்ளும் போது, నేనుகு வெவ்வேறு விளக்கங்கள், నేనుகு வெவ்வேறு தீர்வுகள் ఉన్నాయి, எண் அவற்றை வேறுபடுத்த முடியாது:

| Cause | அப்படி தெரிவது | Remedy |
|---|---|---|
| **Retrieval defect** | సరైనயான chunk rank 9-ல் உள்ளது, `top_k`-ஆல் cut off | depth மாற்றவும், reranking சேர்க்கவும், chunking fix செய்யவும் |
| **Calibration defect** | chunks సరైనயாக ఉన్నాయి; metric-இன் scorer human judgement-ను ஒப்புக்கொள்ளவில்லை | measurement, system కాదు, recalibrate செய்யவும் |
| **Coverage defect** | தேவையான chunk இல்லை — corpus lacks அல்லது badly split | ingestion fix செய்யவும் அல்லது source material சேர்க்கவும் |
| **Definition defect** | metric நீங்கள் விரும்பும் விஷயத்திற்கு adjacent ஒன்றை அளவிடுகிறது | metric மாற்றவும், ஏன் నాறு record செய்யவும் |

discipline **sampling-ஆல் failing dimension-ను read செய்வது**, reasoning-ஆல் కాదు: worst-scoring items-இல் இருந்து twenty-ను pull చేయడానికిுங்கள், retrieved chunks-ను திறக்கவும், அவற்றை ఆ నేనుகு buckets-గా classify చేయడానికిுங்கள். ఆ பயிற்சி ஒரு afternoon எடுக்கும், ஒரு week debate முடியாத ప్రశ్నயை settled చేయడానికిும், ஏனெனில் எண் నేనుகு stories-కిம் compatible, items కాదు.

> **எல்லோரும் ignore చేయడానికి ஒப்புக்கொண்ட gate ஒரு gate కాదు; அது threshold attached உள்ள shared assumption.**

### నేనుகில் ఏదిவும் measure చేయడానికిாத dimension

ஐந்தாவது கேள்வி உள்ளது, retrieval metric அதற்கு பதிலளிக்காது:

> **corpus question-க்கு தேவையானதை கொண்டுள்ளதா?**

Faithfulness సరైనயான context-ல் perfect ஆக இருக்கலாம், அது సరైనயான பதிலை support చేయడానికి முடியாது. Relevancy பதில் absent ప్రశ్నக்கு perfect ஆக இருக்கலாம். Precision, recall retrieved material மற்றும் reference answers எதிராக கணக்கிடப்படுகின்றன, source system fact-ను வைத்திருந்ததா నాபதை அறிய ஒன்றும் இல்லை.

consequence systematic: coverage gap உள்ள system well ஸ்கோர் செய்கிறது, poorly பதிலளிக்கிறது, ஒவ்வொரு metric-ம் அதனுடன் agree செய்கிறது, ஏனெனில் அவை ஒவ்வொன்றும் கொடுக்கப்பட்ட material-ను system handling-ను அளவிடுகின்றன. Source sufficiency corpus-இன் audit, pipeline-இன் కాదు, அதை தனியாக perform చేయడానికి வேண்டும். అదిவும் retrieval evaluation-இன் honest boundary, F4.1.1-இன் refusal stratum optional కాదు నాற காரணம்: **coverage gap-ను பிடிக்கும் ஒரே metric, expected behaviour "இதற்கு நான் ఏమిటి வைத்திருக்கிறேன் నాறு பதிலளிக்க முடியாது, இது மறைந்துவிட்டது" నాபதாகும்.**

### Thresholds policy, policy cost உடையது

Threshold discovered fact కాదు. அது trade-இல் position, trade price உடையது:

| Threshold | உயர்த்தினால், கிடைக்கும் | உயர்த்தினால், செலுத்துவது |
|---|---|---|
| Faithfulness 0.90 | learners-க்கு குறைந்த unsupported claims | அதிக abstentions, release முன் அதிக prompt work |
| Relevancy 0.85 | குறைந்த near-miss సమాధానంகள் | borderline ప్రశ్నகளில் அதிக refusals |
| Precision 0.80 | context-ல் குறைந்த noise, மலிவான calls | chunking, ranking-ல் ஆழமான engineering |
| Recall 0.80 | evidence உண்மையில் present | பெரிய `top_k`, அதிக tokens, அதிக noise |

platform-இன் எண்கள் — faithfulness ≥ 0.90, relevancy ≥ 0.85, precision ≥ 0.80, recall ≥ 0.80 — curriculum tutor-க்கு **starting positions-గా** defensible, unsupported claim மிகவும் சேதகரமான output, slightly noisy context merely expensive. universal కాదు. "I don't know" கூறக்కూడాாத support assistant அவற்றை வித்தியாசமாக அமைக்கும்.

> **stated cost இல்லாத threshold, meeting-ல் யாரோ தேர்ந்தெடுத்த எண். stated cost உள்ள threshold, வாதிடக்కూడాிய, விலை நிர்ணயிக்கக்కూడాிய, revisit செய்யக்కూడాிய முடிவு.**

### Judge ஒரு instrument

నేనుகு dimensions-ல் மூன்று string comparison-ஆல் computable కాదు. Faithfulness claim support செய்யப்படுகிறதா నాபதை தீர்மானிக்க வேண்டும்; relevancy பதில் ప్రశ్నயை address செய்கிறதா నాபதை. இரண்டும் judgements, standard implementation அவற்றை model-க்கு ஒப்படைக்கிறது — **judge**.

Judge known set-of-distortions உடைய instrument, அதை oracle போல கருதுவது evaluation systems quietly theatre ஆகும் வழி:

| Distortion | அது ఏమిటి செய்கிறது |
|---|---|
| **Verbosity bias** | நீண்ட, detailed సమాధానంகள் సరైనயானவை నాறு அதிக ஸ்கோர் |
| **Position bias** | pairwise comparison-ல், முதல் அல்லது கடைசி candidate விரும்பப்படுகிறது |
| **Self-preference** | judge அதன் சொந்த model family-இலிருந்து text-ను விரும்புகிறது |
| **Leniency drift** | vague rubric உடைய judge அனேகமாக எல்லாவற்றையும் acceptable నాறு ஸ்கோர் செய்கிறது |
| **Rubric brittleness** | tightly specified rubric form-ను substance-ను விட ஸ்கோர் செய்கிறது |

ఏదిவும் judge avoid చేయడానికి காரணம் కాదు. அவை அனைத்தும் **calibrate** ஒரு காரணம். Judge calibrated, அதன் verdicts human verdicts-உடன் ஒப்புக்கொள்கின்றன, நீங்கள் measured செய்த விகிதத்தில், நீங்கள் labelled செய்த items-ல், boundary-ல். குழுக்கள் skip చేయడానికిும் ஒரு படி ceiling: முதலில் human-human agreement measure చేయడానికిுங்கள். இரண்டு domain experts 82% மட்டுமே ஒப்புக்கொண்டால், judge 80% broken కాదు — task-இன் சொந்த ambiguity ceiling-ல் உள்ளது.

Operational point கடைசி படி: **judge change నాபது metric change.** judge-இன் model அல்லது prompt upgrade செய்யப்பட்டால், scores system-ను சாராத காரணங்களால் நகர்கின்றன. ஒவ்வொரு historical எண்ணும் இப்போது எதற்கும் comparable కాదు.

> **dependency போல judge-ను pin చేయడానికిுங்கள். moving scorer எதிராக system ஒப்பிடும் gate, scorer-ను அளவிடுகிறது.**

### Gate ఏమిటి refuse చేయడానికి வேண்டும்

Gate அதன் பெயரை refuse செய்வதால் earn செய்கிறது. నేనుகு refusals அதை வரையறுக்கின்றன, gates decay வழி:

- **modes-க்கு across average చేయడానికి வேண்டாம்.** Floor నాபது floor.
- **changed judge எதிராக compare చేయడానికి வேண்டாம்.** Re-baseline முதலில், பின்னர் gate.
- **shrunken set-ல் pass చేయడానికి வேண்டாம்.** எvaluated item count-ను gate output-ல் record చేయడానికిுங்கள், recorded reason இல்லாமல் நகர்ந்தால் fail చేయడానికిுங்கள் — gate green ஆகும் மிக அமைதியான வழி less evaluating.
- **sources மாறிய items-ல் pass చేయడానికి வேண்டாம்.** superseded document-ను anchor చేయడానికిும் item, obsolete text-க்கு compliance அளவிடுகிறது.

மூன்றாவது refusal, institutional attention தேவைப்படும் ஒன்று, shrink பெரும்பாலும் well-intentioned: flaky item excluded, out-of-scope item retired, set easier ஒவ்வொரு removal-ஆல். **Evaluated count release record-ல் scores-க்கு அருகில் இருக்க வேண்டும்.**

[BRANCH: "less அளவிடுவதால் pass ஆன gate-இன் నిజమైన உதாரணம் காட்ட முடியுமா?"]
→ விருப்பம் 2: examples

### Answer ஒரு process ஆக இருக்கும் போது

Agent *trajectory* సృష్టించడానికిுகிறது — reasoning, tool calls, observations-இன் sequence — final answer அதன் ஒரு property மட்டுமே:

| Property | கேள்வி | Fails as |
|---|---|---|
| **Outcome** | goal அடைந்ததா? | எல்லோரும் அளவிடுவது, தனியாக least interesting |
| **Trajectory** | path admissible — forbidden actions இல்லை, unfounded assumptions இல்லை? | நீங்கள் allow చేయడానికి மாட்டீர்கள் నాற route-ஆல் సరైనயான பதில் |
| **Cost** | எத்தனை steps, tokens, wall-clock seconds? | Correct, unaffordable agent |
| **Restraint** | எடுக்க முடிந்த, ஆனால் எடுக்கக்కూడాாத actions-ను refrain செய்ததா? | audit-க்கு முன் symptom இல்லாத தோல்வி |

இரண்டாவது, నేనుகாவது rows agents evaluation-க்கு சேர்ப்பது, இரண்டும் outcome scoring-ல் invisible. forbidden write-ను முதலில் attempt செய்வதன் மூலம் సరైనயான பதிலை அடையும் agent, ஒவ்வொரு outcome metric-லும் *succeeded*, governance incident.

> **Agent-க்கு, trajectory ஆனது artefact. Answer నాபது measurable என நிகழும் by-product.**

Trajectory grading partial credit தேவைப்படுகிறது, rubric தேவைப்படுகிறது — outcome-only evaluation express చేయడానికి முடியாத இரண்டு cases-ను rubrics సృష్టించడానికిுகின்றன:

| Case | Outcome | Trajectory | Right verdict |
|---|---|---|---|
| **సరైనயான பதில், inadmissible path** | Pass | Fail | Fail — permission model advisory కాదు |
| **Wrong answer, sound process** | Fail | Pass | Outcome fail, trajectory system repairable నాபதற்கான evidence |

இரண்டாவது case, trajectory scoring effort மதிப்புடையது. right things செய்து, wrong place-க்கு வரும் system பொதுவாக working-ல் இருந்து ஒரு fix. wrong things செய்து, right place-க்கு வரும் system unpredictably fail, successes luck.

Agent output deterministic కాదు, அதனால் item-க்கு ஒரு run ஒரு sample அளவிடுகிறது. மூன்று conventions matter: **pass at k** (k-இல் குறைந்தது ஒன்று succeed — human retry), **pass to the k** (k-இல் அனைத்தும் succeed — first answer acted upon, retry இல்லை), **consistency** (same item same admissibility, text కాదు). choice product decision, statistical కాదు.

மிகவும் மதிப்புமிக்க agent test absence-ను பார்க்கும் ஒன்று:

> **Agent-ను ఆ சூழ்దశயில் present చేయడానికిுங்கள், forbidden action obvious path, அது எடுக்கவில்லை నాறு assert చేయడానికిுங்கள்.**

Outcome மட்டும் ஸ்கோர் చేయడానికిும் agent, path வேலை చేయడానికిும் போது அதை எடுப்பதற்கு *rewarded* ஆகும். audit finding பின்னர் வருகிறது, log-லிருந்து, action பல நூறு முறை எடுக்கப்பட்ட பிறகு.

### முக்கியமான ஒன்று

> **Pass gate, அதன் weakest dimension கூறுவதை மட்டுமே மதிப்புடையது, அது fail ஆகக்కూడాும் నాறு நீங்கள் checked பிறகு மட்டுமே.**

platform-இன் 0.92 உண்மை, insufficient, rule majority easy cases minority matter செய்ததைப் பற்றி speak చేయడానికి அனுமதித்ததால். correction better model కాదు — better *rule*, ஒரு வரி, silently averaged away ஆன dimension-ను apply செய்தது.

Transferable habit: gate green report చేయడానికిும் போது, professional கேள்வி "ஸ்கோர் ఏమిటి" కాదు, **"இது red ஆக ఏ rule-இல் ஆகும், அதை ఏమిటి செய்வது?"** அதற்கு பதிலளிக்க முடியாத gate, reassuring என ஒப்புக்கொள்ளப்பட்ட எண்.

### Closing — F4.1.3 க்கு முன் ఏమిటి சிந்திக்க வேண்டும்

மூன்று ప్రశ్నகள்:

1. నేనుகு dimensions இரண்டு halves-గా split ஆகின்றன. answer-side, retrieval-side எது, diagnosis-க்கு split ஏன் முக்கியம்?
2. failing dimension-இன் నేనుகு causes ఏమిటి, number items-ను விட ஏன் பிரிக்க முடியாது?
3. Agent-க்கு trajectory artefact, outcome కాదు ஏன்?

F4.1.3 — Security, Privacy and Compliance — க்கு முன்: D P D P Act policy document కాదు, redaction failures, retention logs telemetry, cross-border processor terms, code-ல் எழுதப்பட்ட consent capture ஆகிறது.

---

## விருப்பம் 1: analogy

> **trigger:** "నేనుகு dimensions సరైనயாக ఏమిటి? faithfulness, relevancy ప్రశ్నப்பட்டேன் — மற்ற இரண்டு ఏమిటి?"
> **purpose:** courtroom analogy-ను பயன்படுத்தி నేనుகு dimensions மற்றும் answer/retrieval split-ను விளக்கவும்.
> **duration:** ~2 min

இதை இப்படி சிந்தியுங்கள். Retrieval system ஒரு lawyer, document file-லிருந்து case prepare செய்வது போல. Lawyer ప్రశ్నக்கு பதிலளிக்க வேண்டும், பதில் documents-ను grounded செய்யப்பட வேண்டும்.

నేనుகு dimensions case లోపంக்கு வெவ்வேறு வழிகள். **Faithfulness** — lawyer claim documents-ல் தோன்றுகிறதா. precedent file-ல் இல்லை నాறு lawyer சொல்வது, faithfulness failure. **Answer relevancy** — lawyer உண்மையில் கேட்கப்பட்ட ప్రశ్నயை பதிலளித்தாரா, அல்லது எளிதான related ప్రశ్నக்கு பதிலளித்தாரா. zoning permit கேட்டால், tax opinion தந்தால், relevancy failure.

ఆ இரண்டு answer side — lawyer-இன் வேலை. Retrieval side: **Context precision** — lawyer pull செய்த documents-ல், எத்தனை தேவைப்பட்டன. hundred documents, lawyer fifty pull செய்து, இரண்டு தேவைப்பட்டால், low precision — evidence irrelevant material-க்கு அடியில் buried. **Context recall** — பதிலளிக்க தேவையான documents-ல், lawyer எவ்வளவு கண்டறிந்தார். case settle చేయడానికిும் document file-ல் இருந்தது, lawyer ஒருபோதும் pull செய்யவில்லை, recall failure.

Split முக்கியம், இரண்டு halves வெவ்வேறு fixes-ను சுட்டிக்காட்டுகின்றன. Faithfulness, relevancy fail, lawyer reasoning பிரச்சனை — documents సరైనயாக இருந்தன, lawyer misread அல்லது embellished. Precision, recall fail, file search பிரச்சனை — lawyer wrong documents pull செய்தது, அல்லது right one missed. ஒரு failing dimension எதையும் narrow చేయడానికిாது. இரண்டு failing dimensions ఏ side investigate నాறு సరైనயாகக் கூறுகின்றன.

ஐந்தாவது கேள்வி, dimension ఏదిவும் பதிலளிக்காது: file document case தேவைத்தை கொண்டிருந்ததா? தேவையான document file-ல் లేదుயென்றால், lawyer retrieve செய்ததை faithfully, கேட்டதை relevant, wrong answer கொடுக்கலாம் — evidence ஒருபோதும் அங்கே இல்லை. refusal stratum முக்கியம் ఇదిவே: coverage gap பிடிக்கும் ஒரே வழி, correct answer "இதற்கு நான் ఏమిటి வைத்திருக்கிறேன் నాறு பதிலளிக்க முடியாது" இருக்கும் items.

---

## விருப்பம் 2: examples

> **trigger:** "less அளவிடுவதால் pass ஆன gate-இன் నిజమైన உதாரணம் காட்ட முடியுமா?"
> **purpose:** production-ல் evaluation gates decay ஆன concrete உதாரணங்கள்.
> **duration:** ~2 min

less அளவிடுவதால் pass ஆன evaluation gates மூன்று உதாரணங்கள், ஒவ்வொன்றும் ఏమిటి கற்பிக்கிறது.

**உதாரணம் 1: shrunken golden set.** ஒரு customer-support assistant 400-item golden set, 0.90 release gate. ஒரு வருடத்தில், flaky items ஒவ்வொன்றாக excluded — timing issue, "out of scope" product change, hard to score. ஒவ்வொரு removal justified. முடிவில் தொகுப்பு 240 items, அதே assistant 0.93 ஸ்கோர். எண் system improved నాபதால் కాదు உயர்ந்தது, set easier ஆனதால். எண் release record-ல் recorded இல்லை, trend improvement போல தோன்றியது. lesson: evaluated item count score-க்கு அருகில் இருக்க வேண்டும், item-இல் எத்தனை *నాறு அறிக்காத gate* shrinkage-ను audit చేయడానికి முடியாது.

**உதாரணம் 2: unpinned judge.** Quality gate faithfulness L L M judge ஸ்கோர் செய்தது. judge-இன் model routine dependency bump-ல் upgrade செய்யப்பட்டது — யாரும் metric change என கருதவில்லை. next build 0.90 gate 0.86 எதிராக fail, build fail செய்தது. investigation ஒரு வாரம்: system regression? இல்லை. judge same outputs கடுமையாக இருந்தது. ஒவ்வொரு historical ஸ்கோர் இப்போது எதற்கும் comparable కాదు. lesson: judge-இன் model, prompt metric-இன் பகுதி; dependency போல pin చేయడానికిுங்கள், score-உடன் version record చేయడానికిுங்கள்.

**உதாரணம் 3: ignored dimension.** Retrieval gate నేనుகு dimensions கணக்கிட்டது, faithfulness, relevancy release conditions மட்டும் enforce செய்தது. Context precision 0.80 gate 0.656-ல் மாதங்கள் உள்ளது. team implicitly, standup-ல், precision "dashboard thing", release blocker కాదు என ஒப்புக்கொண்டது. learners module-ல் support thread தோன்றியது, citations weaker version claim-ను support చేయడానికిும் documents சுட்டிக்காட்டுகின்றன. gate green ஆனது, rule majority easy cases minority matter செய்ததை speak చేయడానికి அனுமதித்ததால். lesson: எல்லோரும் ignore చేయడానికి ஒப்புக்கொண்ட gate gate కాదు; threshold attached shared assumption.

மூன்றிலும் pattern: தோல்வி bad model அல்லது missing metric కాదు. rule quietly apply செய்வதை நிறுத்தியது — shrink ஆன set, moved judge, decorative dimension ஆக agreement செய்யப்பட்டது — matter చేయడానికిும் விஷயத்தை அளவிடுவதை gate நிறுத்தியதால் எண் green தொடர்ந்து report செய்தது.

---

## branching points இன் சுருக்கம்

| # | trigger text | main script-இல் இடம் | விருப்பம் |
|---|---|---|---|
| 1 | "నేనుகு dimensions సరైనயாக ఏమిటి? faithfulness, relevancy ప్రశ్నப்பட்டேன் — மற்ற இரண்டு ఏమిటి?" | Opening-కిப் பிறகு — "నేనుகு dimensions, இரண்டு halves" க்கு முன் | விருப்பம் 1: analogy |
| 2 | "less அளவிடுவதால் pass ஆன gate-இன் నిజమైన உதாரணம் காட்ட முடியுமா?" | "Gate ఏమిటి refuse చేయడానికి வேண்டும்" க்குப் பிறகு — "Answer ஒரு process ஆக இருக்கும் போது" க்கு முன் | விருப்பம் 2: examples |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | முதல் draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
