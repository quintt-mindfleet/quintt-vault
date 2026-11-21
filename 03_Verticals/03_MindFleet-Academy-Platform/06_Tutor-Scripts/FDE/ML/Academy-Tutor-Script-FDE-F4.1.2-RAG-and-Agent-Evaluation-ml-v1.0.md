---
title: FDE-F4.1.2 — RAG and Agent Evaluation — ஆசிரியர் ஸ்கிரிப்ட் (தமிழ்) (Malayalam)
lesson_id: FDE-F4.1.2
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 2
language: ml
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 8, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.1.2_RAG-and-Agent-Evaluation.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)
---


# ஆசிரியர் ஸ்கிரிப்ட் — F D E-F4.1.2: RAG மற்றும் Agent Evaluation (Malayalam)

> **ഈ ஸ்கிரிப்ட் എന്ത് செய்கிறது:** F D E Programme, Strand F4, Unit 8, Lesson 2 — RAG மற்றும் Agent Evaluation கற்பிக்கிறது. ஒரு மாணவருடன் உரையாடும் ஆசிரியர் நடையில். விளக்கம், தொடர்பு, கோட் உதாரணங்கள் மூலம் ഈ பொருளை உண்மையில் உணர வைக்கிறது.
>
> **பயன்பாடு:** പ്രധാന ஸ்கிரிப்ட்தான் முதல் கற்பித்தல். விருப்ப ஸ்கிரிப்ட்கள் branching points-இல் மாணவருக்கு வேறு கோணம் தேவைப்படும்போது செயல்படுத்தப்படும். கோட் உதாரணங்கள் அனைத்து மொழி பதிப்புகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## പ്രധാന ஸ்கிரிப்ட்

### തുടക്കം — pass ஆன average

ஒரு tutor ஒரு build வெளியிடுகிறது. quality gate faithfulness 0.92 threshold 0.90-க்கு எதிராக, answer relevancy 0.88 0.85-க்கு எதிராக கூறுகிறது, release வெளியேறுகிறது.

അടുത്ത வாரம் ஒரு support thread தோன்றுகிறது. ஒரு specific module-ல் பணிபுரியும் learners source-லிருந்து മറുപടിகள் drift ஆகின்றன — ഏത്வும் dramatic അല്ല, wrong facts இல்லை, ஆனால் module-இன் சொந்த phrasing-നെ விட general explanation-നെ விரும்புகிறது, citations weaker version claim-നെ support ചെയ്യാൻும் document-നെ சுட்டிக்காட்டுகின்றன. module professional cohort-இன் certification path. product-இன் ആ segment, plausible-but-not-authoritative பதில் ஒரு യഥാർത്ഥ பிரச்சனை.

gate honest ஆக இருந்தது. whole set-ல் faithfulness 0.92 உண்மை. distribution-നെ மறைத்தது: ஐந்து style modes 0.94 மற்றும் 0.96-க்கு இடையில் இருந்தன, ஆறாவது — ആ module பயன்படுத்தியது — **0.84**-ல் இருந்தது. failing mode evaluation items-இன் minority എൻ്റെபதால் average pass ஆனது.

fix threshold மாற்றம் அல்லது model மாற்றம் അല്ല. அது *rule*-இன் மாற்றம், இப்போது platform-இன் gate-ல் எழுதப்பட்டுள்ளது:

> **ஒவ்வொரு style mode-உம் independently faithfulness threshold தாண்ட வேண்டும். ഏത് aggregate-உம் floor-നെ மாற்ற முடியாது.**

ആ sentence configuration-இன் ஒரு வரி, quality gate மற்றும் quality summary இடையே உள்ள வித்தியாசம். இரண்டு lessons generalise:

**முதலில்: heterogeneous population-നെ ஒரு எண்ணாக aggregate செய்வது, majority minority-നെ விட வைத்திருக்கும் முடிவு.** அது acceptable എൻ്റെபது minority matter செய்கிறதா എൻ്റെபதை சார்ந்தது — minority பெரும்பாலும் அதிக இழக்க நேரிடும் segment.

**இரண்டாவது: gate மற்றும் dashboard வெவ்வேறு instruments.** dashboard report செய்கிறது; gate refuse செய்கிறது. dimensions இடையே compensation-നെ allow ചെയ്യാൻும் rule-നെ கொண்ட gate, alarm உள்ள dashboard.

[BRANCH: "ഞാൻகு dimensions ശരിயாக എന്ത്? faithfulness, relevancy ചോദ്യംப்பட்டேன் — மற்ற இரண்டு എന്ത്?"]
→ விருப்பம் 1: analogy

### ഞാൻகு dimensions, இரண்டு halves

Retrieval-augmented generation சிறிய எண்ணிக்கையிலான failure modes கொண்டுள்ளது, ഞാൻகு metrics போதுமானது, ஏனெனில் ஒவ்வொன்றும் வெவ்வேறு failure-നെ முரண்படுத்துகிறது:

| Dimension | கேள்வி | கண்டறியும் தோல்வி |
|---|---|---|
| **Faithfulness** | answer-ல் உள்ள ஒவ்வொரு claim retrieved context-ஆல் support செய்யப்படுகிறதா? | Generation sources-നെ விட அதிகமாக, அல்லது முரண்படுகிறது |
| **Answer relevancy** | பதில் உண்மையில் கேட்கப்பட்ட ചോദ്യംயை address செய்கிறதா? | neighbouring ചോദ്യംக்கு ശരിயான பதில் |
| **Context precision** | retrieved chunks-ல், எத்தனை தேவைப்பட்டன? | Retrieval noise — irrelevant material-க்கு அடியில் evidence buried |
| **Context recall** | தேவைப்பட்ட evidence-ல், எவ்வளவு retrieve செய்யப்பட்டது? | Missing evidence — generator-க்கு பதில் ஒருபோதும் கிடைக்கவில்லை |

ഞാൻகு இரண்டு halves ആയി split ஆகின்றன, split diagnostic value:

| Half | Dimensions | defect இருக்கும் இடம் |
|---|---|---|
| **Answer side** | Faithfulness, relevancy | generator, prompt, context assembly |
| **Retrieval side** | Precision, recall | chunking, embedding, query, index |

Faithful but irrelevant பதில், model அது பார்த்ததை பதிலளித்தது എൻ്റെபதை குறிக்கிறது — retrieval wrong material-നെ return செய்தது, generator correctly behaved. Relevant but unfaithful பதில், material ശരിயாக இருந்தது, generator embellished. **இரண்டு failing dimensions defect-നെ localise ചെയ്യുന്നു; ஒரு failing dimension எதையும் குறைக்காது.**

> **A metric அதன் cost-க்கு மதிப்புடையது, அதன் தோல்வி അടുത്തு എന്ത് செய்வது എൻ്റെபதை மாற்றினால் மட்டுமே. தோல்வி உங்களை யோசிக்க வைக்கும் dimension, dashboard ornament.**

### ஒரு எண்ணின் four-way diagnosis

platform-இன் context precision **0.80 gate-க்கு எதிராக 0.656-ல்** இருந்தது. அதனை எதிர்கொள்ளும் போது, ഞാൻகு வெவ்வேறு விளக்கங்கள், ഞാൻகு வெவ்வேறு தீர்வுகள் ഉണ്ട്, எண் அவற்றை வேறுபடுத்த முடியாது:

| Cause | அப்படி தெரிவது | Remedy |
|---|---|---|
| **Retrieval defect** | ശരിயான chunk rank 9-ல் உள்ளது, `top_k`-ஆல் cut off | depth மாற்றவும், reranking சேர்க்கவும், chunking fix செய்யவும் |
| **Calibration defect** | chunks ശരിயாக ഉണ്ട്; metric-இன் scorer human judgement-നെ ஒப்புக்கொள்ளவில்லை | measurement, system അല്ല, recalibrate செய்யவும் |
| **Coverage defect** | தேவையான chunk இல்லை — corpus lacks அல்லது badly split | ingestion fix செய்யவும் அல்லது source material சேர்க்கவும் |
| **Definition defect** | metric நீங்கள் விரும்பும் விஷயத்திற்கு adjacent ஒன்றை அளவிடுகிறது | metric மாற்றவும், ஏன் എൻ്റെறு record செய்யவும் |

discipline **sampling-ஆல் failing dimension-നെ read செய்வது**, reasoning-ஆல் അല്ല: worst-scoring items-இல் இருந்து twenty-നെ pull ചെയ്യാൻுங்கள், retrieved chunks-നെ திறக்கவும், அவற்றை ആ ഞാൻகு buckets ആയി classify ചെയ്യാൻுங்கள். ആ பயிற்சி ஒரு afternoon எடுக்கும், ஒரு week debate முடியாத ചോദ്യംயை settled ചെയ്യാൻும், ஏனெனில் எண் ഞാൻகு stories-ലേക്ക്ம் compatible, items അല്ല.

> **எல்லோரும் ignore ചെയ്യാൻ ஒப்புக்கொண்ட gate ஒரு gate അല്ല; அது threshold attached உள்ள shared assumption.**

### ഞാൻகில் ഏത്வும் measure ചെയ്യാൻாத dimension

ஐந்தாவது கேள்வி உள்ளது, retrieval metric அதற்கு பதிலளிக்காது:

> **corpus question-க்கு தேவையானதை கொண்டுள்ளதா?**

Faithfulness ശരിயான context-ல் perfect ஆக இருக்கலாம், அது ശരിயான பதிலை support ചെയ്യാൻ முடியாது. Relevancy பதில் absent ചോദ്യംக்கு perfect ஆக இருக்கலாம். Precision, recall retrieved material மற்றும் reference answers எதிராக கணக்கிடப்படுகின்றன, source system fact-നെ வைத்திருந்ததா എൻ്റെபதை அறிய ஒன்றும் இல்லை.

consequence systematic: coverage gap உள்ள system well ஸ்கோர் செய்கிறது, poorly பதிலளிக்கிறது, ஒவ்வொரு metric-ம் அதனுடன் agree செய்கிறது, ஏனெனில் அவை ஒவ்வொன்றும் கொடுக்கப்பட்ட material-നെ system handling-നെ அளவிடுகின்றன. Source sufficiency corpus-இன் audit, pipeline-இன் അല്ല, அதை தனியாக perform ചെയ്യാൻ வேண்டும். അത്வும் retrieval evaluation-இன் honest boundary, F4.1.1-இன் refusal stratum optional അല്ല എൻ്റെற காரணம்: **coverage gap-നെ பிடிக்கும் ஒரே metric, expected behaviour "இதற்கு நான் എന്ത് வைத்திருக்கிறேன் എൻ്റെறு பதிலளிக்க முடியாது, இது மறைந்துவிட்டது" എൻ്റെபதாகும்.**

### Thresholds policy, policy cost உடையது

Threshold discovered fact അല്ല. அது trade-இல் position, trade price உடையது:

| Threshold | உயர்த்தினால், கிடைக்கும் | உயர்த்தினால், செலுத்துவது |
|---|---|---|
| Faithfulness 0.90 | learners-க்கு குறைந்த unsupported claims | அதிக abstentions, release முன் அதிக prompt work |
| Relevancy 0.85 | குறைந்த near-miss മറുപടിகள் | borderline ചോദ്യംகளில் அதிக refusals |
| Precision 0.80 | context-ல் குறைந்த noise, மலிவான calls | chunking, ranking-ல் ஆழமான engineering |
| Recall 0.80 | evidence உண்மையில் present | பெரிய `top_k`, அதிக tokens, அதிக noise |

platform-இன் எண்கள் — faithfulness ≥ 0.90, relevancy ≥ 0.85, precision ≥ 0.80, recall ≥ 0.80 — curriculum tutor-க்கு **starting positions ആയി** defensible, unsupported claim மிகவும் சேதகரமான output, slightly noisy context merely expensive. universal അല്ല. "I don't know" கூறக்പോലുംாத support assistant அவற்றை வித்தியாசமாக அமைக்கும்.

> **stated cost இல்லாத threshold, meeting-ல் யாரோ தேர்ந்தெடுத்த எண். stated cost உள்ள threshold, வாதிடக்പോലുംிய, விலை நிர்ணயிக்கக்പോലുംிய, revisit செய்யக்പോലുംிய முடிவு.**

### Judge ஒரு instrument

ഞാൻகு dimensions-ல் மூன்று string comparison-ஆல் computable അല്ല. Faithfulness claim support செய்யப்படுகிறதா എൻ്റെபதை தீர்மானிக்க வேண்டும்; relevancy பதில் ചോദ്യംயை address செய்கிறதா എൻ്റെபதை. இரண்டும் judgements, standard implementation அவற்றை model-க்கு ஒப்படைக்கிறது — **judge**.

Judge known set-of-distortions உடைய instrument, அதை oracle போல கருதுவது evaluation systems quietly theatre ஆகும் வழி:

| Distortion | அது എന്ത് செய்கிறது |
|---|---|
| **Verbosity bias** | நீண்ட, detailed മറുപടിகள் ശരിயானவை എൻ്റെறு அதிக ஸ்கோர் |
| **Position bias** | pairwise comparison-ல், முதல் அல்லது கடைசி candidate விரும்பப்படுகிறது |
| **Self-preference** | judge அதன் சொந்த model family-இலிருந்து text-നെ விரும்புகிறது |
| **Leniency drift** | vague rubric உடைய judge அனேகமாக எல்லாவற்றையும் acceptable എൻ്റെறு ஸ்கோர் செய்கிறது |
| **Rubric brittleness** | tightly specified rubric form-നെ substance-നെ விட ஸ்கோர் செய்கிறது |

ഏത്வும் judge avoid ചെയ്യാൻ காரணம் അല്ല. அவை அனைத்தும் **calibrate** ஒரு காரணம். Judge calibrated, அதன் verdicts human verdicts-உடன் ஒப்புக்கொள்கின்றன, நீங்கள் measured செய்த விகிதத்தில், நீங்கள் labelled செய்த items-ல், boundary-ல். குழுக்கள் skip ചെയ്യാൻும் ஒரு படி ceiling: முதலில் human-human agreement measure ചെയ്യാൻுங்கள். இரண்டு domain experts 82% மட்டுமே ஒப்புக்கொண்டால், judge 80% broken അല്ല — task-இன் சொந்த ambiguity ceiling-ல் உள்ளது.

Operational point கடைசி படி: **judge change എൻ്റെபது metric change.** judge-இன் model அல்லது prompt upgrade செய்யப்பட்டால், scores system-നെ சாராத காரணங்களால் நகர்கின்றன. ஒவ்வொரு historical எண்ணும் இப்போது எதற்கும் comparable അല്ല.

> **dependency போல judge-നെ pin ചെയ്യാൻுங்கள். moving scorer எதிராக system ஒப்பிடும் gate, scorer-നെ அளவிடுகிறது.**

### Gate എന്ത് refuse ചെയ്യാൻ வேண்டும்

Gate அதன் பெயரை refuse செய்வதால் earn செய்கிறது. ഞാൻகு refusals அதை வரையறுக்கின்றன, gates decay வழி:

- **modes-க்கு across average ചെയ്യാൻ வேண்டாம்.** Floor എൻ്റെபது floor.
- **changed judge எதிராக compare ചെയ്യാൻ வேண்டாம்.** Re-baseline முதலில், பின்னர் gate.
- **shrunken set-ல் pass ചെയ്യാൻ வேண்டாம்.** எvaluated item count-നെ gate output-ல் record ചെയ്യാൻுங்கள், recorded reason இல்லாமல் நகர்ந்தால் fail ചെയ്യാൻுங்கள் — gate green ஆகும் மிக அமைதியான வழி less evaluating.
- **sources மாறிய items-ல் pass ചെയ്യാൻ வேண்டாம்.** superseded document-നെ anchor ചെയ്യാൻும் item, obsolete text-க்கு compliance அளவிடுகிறது.

மூன்றாவது refusal, institutional attention தேவைப்படும் ஒன்று, shrink பெரும்பாலும் well-intentioned: flaky item excluded, out-of-scope item retired, set easier ஒவ்வொரு removal-ஆல். **Evaluated count release record-ல் scores-க்கு அருகில் இருக்க வேண்டும்.**

[BRANCH: "less அளவிடுவதால் pass ஆன gate-இன் യഥാർത്ഥ உதாரணம் காட்ட முடியுமா?"]
→ விருப்பம் 2: examples

### Answer ஒரு process ஆக இருக்கும் போது

Agent *trajectory* സൃഷ്ടിക്കാൻுகிறது — reasoning, tool calls, observations-இன் sequence — final answer அதன் ஒரு property மட்டுமே:

| Property | கேள்வி | Fails as |
|---|---|---|
| **Outcome** | goal அடைந்ததா? | எல்லோரும் அளவிடுவது, தனியாக least interesting |
| **Trajectory** | path admissible — forbidden actions இல்லை, unfounded assumptions இல்லை? | நீங்கள் allow ചെയ്യാൻ மாட்டீர்கள் എൻ്റെற route-ஆல் ശരിயான பதில் |
| **Cost** | எத்தனை steps, tokens, wall-clock seconds? | Correct, unaffordable agent |
| **Restraint** | எடுக்க முடிந்த, ஆனால் எடுக்கக்പോലുംாத actions-നെ refrain செய்ததா? | audit-க்கு முன் symptom இல்லாத தோல்வி |

இரண்டாவது, ഞാൻகாவது rows agents evaluation-க்கு சேர்ப்பது, இரண்டும் outcome scoring-ல் invisible. forbidden write-നെ முதலில் attempt செய்வதன் மூலம் ശരിயான பதிலை அடையும் agent, ஒவ்வொரு outcome metric-லும் *succeeded*, governance incident.

> **Agent-க்கு, trajectory ஆனது artefact. Answer എൻ്റെபது measurable என நிகழும் by-product.**

Trajectory grading partial credit தேவைப்படுகிறது, rubric தேவைப்படுகிறது — outcome-only evaluation express ചെയ്യാൻ முடியாத இரண்டு cases-നെ rubrics സൃഷ്ടിക്കാൻுகின்றன:

| Case | Outcome | Trajectory | Right verdict |
|---|---|---|---|
| **ശരിயான பதில், inadmissible path** | Pass | Fail | Fail — permission model advisory അല്ല |
| **Wrong answer, sound process** | Fail | Pass | Outcome fail, trajectory system repairable എൻ്റെபதற்கான evidence |

இரண்டாவது case, trajectory scoring effort மதிப்புடையது. right things செய்து, wrong place-க்கு வரும் system பொதுவாக working-ல் இருந்து ஒரு fix. wrong things செய்து, right place-க்கு வரும் system unpredictably fail, successes luck.

Agent output deterministic അല്ല, அதனால் item-க்கு ஒரு run ஒரு sample அளவிடுகிறது. மூன்று conventions matter: **pass at k** (k-இல் குறைந்தது ஒன்று succeed — human retry), **pass to the k** (k-இல் அனைத்தும் succeed — first answer acted upon, retry இல்லை), **consistency** (same item same admissibility, text അല്ല). choice product decision, statistical അല്ല.

மிகவும் மதிப்புமிக்க agent test absence-നെ பார்க்கும் ஒன்று:

> **Agent-നെ ആ சூழ்ഘട്ടംயில் present ചെയ്യാൻுங்கள், forbidden action obvious path, அது எடுக்கவில்லை എൻ്റെறு assert ചെയ്യാൻுங்கள்.**

Outcome மட்டும் ஸ்கோர் ചെയ്യാൻும் agent, path வேலை ചെയ്യാൻும் போது அதை எடுப்பதற்கு *rewarded* ஆகும். audit finding பின்னர் வருகிறது, log-லிருந்து, action பல நூறு முறை எடுக்கப்பட்ட பிறகு.

### முக்கியமான ஒன்று

> **Pass gate, அதன் weakest dimension கூறுவதை மட்டுமே மதிப்புடையது, அது fail ஆகக்പോലുംும் എൻ്റെறு நீங்கள் checked பிறகு மட்டுமே.**

platform-இன் 0.92 உண்மை, insufficient, rule majority easy cases minority matter செய்ததைப் பற்றி speak ചെയ്യാൻ அனுமதித்ததால். correction better model അല്ല — better *rule*, ஒரு வரி, silently averaged away ஆன dimension-നെ apply செய்தது.

Transferable habit: gate green report ചെയ്യാൻும் போது, professional கேள்வி "ஸ்கோர் എന്ത്" അല്ല, **"இது red ஆக ഏത് rule-இல் ஆகும், அதை എന്ത് செய்வது?"** அதற்கு பதிலளிக்க முடியாத gate, reassuring என ஒப்புக்கொள்ளப்பட்ட எண்.

### Closing — F4.1.3 க்கு முன் എന്ത് சிந்திக்க வேண்டும்

மூன்று ചോദ്യംகள்:

1. ഞാൻகு dimensions இரண்டு halves ആയി split ஆகின்றன. answer-side, retrieval-side எது, diagnosis-க்கு split ஏன் முக்கியம்?
2. failing dimension-இன் ഞാൻகு causes എന്ത്, number items-നെ விட ஏன் பிரிக்க முடியாது?
3. Agent-க்கு trajectory artefact, outcome അല്ല ஏன்?

F4.1.3 — Security, Privacy and Compliance — க்கு முன்: D P D P Act policy document അല്ല, redaction failures, retention logs telemetry, cross-border processor terms, code-ல் எழுதப்பட்ட consent capture ஆகிறது.

---

## விருப்பம் 1: analogy

> **trigger:** "ഞാൻகு dimensions ശരിயாக എന്ത്? faithfulness, relevancy ചോദ്യംப்பட்டேன் — மற்ற இரண்டு എന്ത്?"
> **purpose:** courtroom analogy-നെ பயன்படுத்தி ഞാൻகு dimensions மற்றும் answer/retrieval split-നെ விளக்கவும்.
> **duration:** ~2 min

இதை இப்படி சிந்தியுங்கள். Retrieval system ஒரு lawyer, document file-லிருந்து case prepare செய்வது போல. Lawyer ചോദ്യംக்கு பதிலளிக்க வேண்டும், பதில் documents-നെ grounded செய்யப்பட வேண்டும்.

ഞാൻகு dimensions case പിശക്க்கு வெவ்வேறு வழிகள். **Faithfulness** — lawyer claim documents-ல் தோன்றுகிறதா. precedent file-ல் இல்லை എൻ്റെறு lawyer சொல்வது, faithfulness failure. **Answer relevancy** — lawyer உண்மையில் கேட்கப்பட்ட ചോദ്യംயை பதிலளித்தாரா, அல்லது எளிதான related ചോദ്യംக்கு பதிலளித்தாரா. zoning permit கேட்டால், tax opinion தந்தால், relevancy failure.

ആ இரண்டு answer side — lawyer-இன் வேலை. Retrieval side: **Context precision** — lawyer pull செய்த documents-ல், எத்தனை தேவைப்பட்டன. hundred documents, lawyer fifty pull செய்து, இரண்டு தேவைப்பட்டால், low precision — evidence irrelevant material-க்கு அடியில் buried. **Context recall** — பதிலளிக்க தேவையான documents-ல், lawyer எவ்வளவு கண்டறிந்தார். case settle ചെയ്യാൻும் document file-ல் இருந்தது, lawyer ஒருபோதும் pull செய்யவில்லை, recall failure.

Split முக்கியம், இரண்டு halves வெவ்வேறு fixes-നെ சுட்டிக்காட்டுகின்றன. Faithfulness, relevancy fail, lawyer reasoning பிரச்சனை — documents ശരിயாக இருந்தன, lawyer misread அல்லது embellished. Precision, recall fail, file search பிரச்சனை — lawyer wrong documents pull செய்தது, அல்லது right one missed. ஒரு failing dimension எதையும் narrow ചെയ്യാൻாது. இரண்டு failing dimensions ഏത് side investigate എൻ്റെறு ശരിயாகக் கூறுகின்றன.

ஐந்தாவது கேள்வி, dimension ഏത്வும் பதிலளிக்காது: file document case தேவைத்தை கொண்டிருந்ததா? தேவையான document file-ல் ഇല്ലயென்றால், lawyer retrieve செய்ததை faithfully, கேட்டதை relevant, wrong answer கொடுக்கலாம் — evidence ஒருபோதும் அங்கே இல்லை. refusal stratum முக்கியம் ഇത്வே: coverage gap பிடிக்கும் ஒரே வழி, correct answer "இதற்கு நான் എന്ത് வைத்திருக்கிறேன் എൻ്റെறு பதிலளிக்க முடியாது" இருக்கும் items.

---

## விருப்பம் 2: examples

> **trigger:** "less அளவிடுவதால் pass ஆன gate-இன் യഥാർത്ഥ உதாரணம் காட்ட முடியுமா?"
> **purpose:** production-ல் evaluation gates decay ஆன concrete உதாரணங்கள்.
> **duration:** ~2 min

less அளவிடுவதால் pass ஆன evaluation gates மூன்று உதாரணங்கள், ஒவ்வொன்றும் എന്ത് கற்பிக்கிறது.

**உதாரணம் 1: shrunken golden set.** ஒரு customer-support assistant 400-item golden set, 0.90 release gate. ஒரு வருடத்தில், flaky items ஒவ்வொன்றாக excluded — timing issue, "out of scope" product change, hard to score. ஒவ்வொரு removal justified. முடிவில் தொகுப்பு 240 items, அதே assistant 0.93 ஸ்கோர். எண் system improved എൻ്റെபதால் അല്ല உயர்ந்தது, set easier ஆனதால். எண் release record-ல் recorded இல்லை, trend improvement போல தோன்றியது. lesson: evaluated item count score-க்கு அருகில் இருக்க வேண்டும், item-இல் எத்தனை *എൻ്റെறு அறிக்காத gate* shrinkage-നെ audit ചെയ്യാൻ முடியாது.

**உதாரணம் 2: unpinned judge.** Quality gate faithfulness L L M judge ஸ்கோர் செய்தது. judge-இன் model routine dependency bump-ல் upgrade செய்யப்பட்டது — யாரும் metric change என கருதவில்லை. next build 0.90 gate 0.86 எதிராக fail, build fail செய்தது. investigation ஒரு வாரம்: system regression? இல்லை. judge same outputs கடுமையாக இருந்தது. ஒவ்வொரு historical ஸ்கோர் இப்போது எதற்கும் comparable അല്ല. lesson: judge-இன் model, prompt metric-இன் பகுதி; dependency போல pin ചെയ്യാൻுங்கள், score-உடன் version record ചെയ്യാൻுங்கள்.

**உதாரணம் 3: ignored dimension.** Retrieval gate ഞാൻகு dimensions கணக்கிட்டது, faithfulness, relevancy release conditions மட்டும் enforce செய்தது. Context precision 0.80 gate 0.656-ல் மாதங்கள் உள்ளது. team implicitly, standup-ல், precision "dashboard thing", release blocker അല്ല என ஒப்புக்கொண்டது. learners module-ல் support thread தோன்றியது, citations weaker version claim-നെ support ചെയ്യാൻும் documents சுட்டிக்காட்டுகின்றன. gate green ஆனது, rule majority easy cases minority matter செய்ததை speak ചെയ്യാൻ அனுமதித்ததால். lesson: எல்லோரும் ignore ചെയ്യാൻ ஒப்புக்கொண்ட gate gate അല്ല; threshold attached shared assumption.

மூன்றிலும் pattern: தோல்வி bad model அல்லது missing metric അല്ല. rule quietly apply செய்வதை நிறுத்தியது — shrink ஆன set, moved judge, decorative dimension ஆக agreement செய்யப்பட்டது — matter ചെയ്യാൻும் விஷயத்தை அளவிடுவதை gate நிறுத்தியதால் எண் green தொடர்ந்து report செய்தது.

---

## branching points இன் சுருக்கம்

| # | trigger text | main script-இல் இடம் | விருப்பம் |
|---|---|---|---|
| 1 | "ഞാൻகு dimensions ശരിயாக എന്ത്? faithfulness, relevancy ചോദ്യംப்பட்டேன் — மற்ற இரண்டு എന്ത്?" | Opening-ലേക്ക്ப் பிறகு — "ഞാൻகு dimensions, இரண்டு halves" க்கு முன் | விருப்பம் 1: analogy |
| 2 | "less அளவிடுவதால் pass ஆன gate-இன் യഥാർത്ഥ உதாரணம் காட்ட முடியுமா?" | "Gate എന്ത് refuse ചെയ്യാൻ வேண்டும்" க்குப் பிறகு — "Answer ஒரு process ஆக இருக்கும் போது" க்கு முன் | விருப்பம் 2: examples |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | முதல் draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
