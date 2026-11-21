---
title: FDE-F1.2.3 — Model Internals and Selection — Tutor Script (Malayalam)
lesson_id: FDE-F1.2.3
strand: F1
strand_title: "Foundations and Core Engineering"
sequence: 6
language: ml
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F1, Unit 2, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F1-Foundations-and-Core-Engineering/F1.2.3_Model-Internals-and-Selection.md
estimated_audio_duration: 14 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)
---


# Tutor Script — F D E-F1.2.3: Model Internals and Selection (Malayalam)

> **What this script does:** Voice tutor teaching F D E Strand F1, Unit 2, Lesson 3 — Model Internals and Selection. Conversational one-on-one teaching style in Tamil. Code examples are in English.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle.

---

## MAIN SCRIPT

### Opening — The Model Is a Component, Not the Product

ஒவ்வொரு A I தயாரிப்பு குழுவிலும் தொடர்ந்து வரும் ஒரு உரையாடல் உள்ளது, அது அநேகமாக தவறான உரையாடல்:

> "நாம் ഏത് model-നെ பயன்படுத்த வேண்டும்?"

இது ஒரு பொறியியல் கேள்வி போல் தெரிகிறது. இது உண்மையில் ஒரு கோட்டுடன் ஐந்து ചോദ്യംகள். மேலும் ആ ஐந்திற்கு பதிலளிக்காமல் model-നെ தேர்ந்தெடுக்கும் குழு, ஒரு முடிவை எடுக்கவில்லை. அது ஒரு default-നെ எடுத்தது, மேலும் ஒரு invoice அல்லது ஒரு incident-ன் மூலம் ஒவ்வொரு trade-off-ஐயும் கண்டறியும்.

Model ஒரு கூறு. அதற்கு ஒரு விலை, ஒரு latency, மற்றும் ஒரு தோல்வி முறை ഉണ്ട്. அது தயாரிப்பு അല്ല. இதை குழப்பும் பொறியாளர்கள், மாற்ற முடியாத மற்றும் விலை கணக்கிட முடியாத ஒன்றை கட்டுகிறார்கள்.

இது Strand F1-ன் கடைசி பாடம், ഇത്வரை அனைத்தும் ஒன்றிணைக்கும் பாடம். F1.2.1 எண்ட்பொயிண்ட் പരാജയംயின் கீழ் ஒரு வாக்குறுதி എൻ്റെறு சொன்னது. F1.2.2 throughput load-ன் கீழ் ஒரு வாக்குறுதி എൻ്റെறு சொன்னது. ഈ பாடம் model தேர்வு, நீங்கள் அதை செய்த காரணத்தை எழுதியிருந்தால், மாற்றக்പോലുംிய ஒரு வாக்குறுதி എൻ്റെறு சொல்கிறது.

[BRANCH: "Model தேர்வு ஐந்து ചോദ്യംகள் ஏன்? அவை എന്ത്?"]
→ Alternative 1: Analogy

### The Five Questions

ചോദ്യംக்கு ശരിயாக பதிலளிக்கிறேன். "ഏത് model?" എൻ്റെபது உண்மையில் ஐந்து ചോദ്യംகள்:

**1. ഏത് பணி?** Classification, extraction, reasoning, generation, summarisation — இவை வெவ்வேறு quality ceilings கொண்டுள்ளன. Classification-ல் சிறந்த model, extraction-ல் மோசமாக இருக்கலாம். நீங்கள் "எது புத்திசாலி" എൻ്റെறு கேட்கவில்லை. "நான் அக்கறை கொள்ளும் இருபது எடுக்கப்பட்ட வழக்குகளில் எது குறைவாக പരാജയംயடைகிறது" എന്നത്தான் கேள்வி.

**2. தவறாக செய்வதற்கு பணி എന്ത് செலவு?** தவறாக லேபிளிடப்பட்ட support ticket மற்றும் தவறாக கூறப்பட்ட compliance கடமை ஒரே பிழை അല്ല. உங்கள் அமைப்பில் தவறான பதிலுக்கு ஒரு விதிமுறை அபராதம் എൻ്റെறால், தவறான பதிலுக்கு ஒரு வாடிக்கையாளர் குழப்பமான மின்னஞ்சல் பெறுவதை விட அதிக செலவான மாதிரி தேவை.

**3. பயனர் ഏത് latency-നെ பொறுத்துக்கொள்கிறார்?** ஒரு பத்தியைப் படிக்கும் மனிதருக்கு streaming வித்தியாசமானது, மற்றொரு அமைப்பு காத்திருக்கும் A P I-ലേക്ക്ள் synchronous call. ஸ்ட்ரீமிங் பயனருக்கு perceived speed-നെ Time to first token ஆதிக்கம் செலுத்துகிறது. Synchronous caller-க்கு Total completion time ஆதிக்கம் செலுத்துகிறது.

**4. ஒரு turn-ன் மதிப்பு എന്ത്?** ₹3-க்கு விலை நிர்ணயிக்கப்பட்ட ஒரு tutor turn, ஒரு உள் batch job-നെ விட வித்தியாசமான ceiling கொண்டுள்ளது. Price per million tokens എൻ്റെபது விற்பனையாளரின் அலகு. உங்கள் அலகு cost per completed turn — prompt tokens, output tokens, retries, மற்றும் நீங்கள் பணம் செலுத்தி வீசிய പരാജയംயடைந்த turns-ன் பங்கு ஆகியவை அடங்கும்.

**5. தரவை എന്ത് ചെയ്യാൻ உங்களுக்கு அனுமதி உள்ளது?** Residency, retention, training use, processor terms. இவை constraints, preferences അല്ല. ஒரு ഈிய நிறுவன deployment-க்கு, இது பெரும்பாலும் தீர்மானிக்கும் அச்சு, மேலும் இது நீங்கள் பின்னர் பேசமுடியாத ஒரு பொறியியல் preference അല്ല.

### Benchmarks Shortlist. Your Set Decides.

Leaderboards, நீங்கள் ஓட்டாத benchmarks-ல், உங்களிடம் இல்லாத தரவில், நீங்கள் கட்ட வேண்டியிருக்காத பணிகளில், models-നെ தரவரிசைப்படுத்துகின்றன. அவை shortlist-க்கு ஒரு தொடக்கம் மட்டுமே.

உண்மையில் എന്ത് வேறுபடுகிறது, மற்றும் நீங்கள் சொந்தமாக എന്ത് அளவிட வேண்டும்:

**Task accuracy.** இரண்டு models benchmark-ல் ஒரு புள்ளிக்குள் இருக்கலாம், மேலும் உங்கள் extraction பணியில் 30 சதவீத புள்ளிகள் வேறுபடலாம், ஏனெனில் உங்கள் பணி ஒரு குறிப்பிட்ட கட்டமைப்பை கொண்டுள்ளது — நீண்ட ஆவணங்கள், domain vocabulary, ஒரு fixed output schema. உங்கள் சொந்த 20-50 உருப்படி evaluation set-ல், நீங்கள் சரி എൻ്റെறு தெரிந்த മറുപടിகளுக்கு எதிராக ஸ்கோர் செய்யவும்.

**Output validity.** Valid J SON-നെ நம்பகமாக திருப்பி தரும் model, உங்களுக்கு ஒரு முழு repair layer-നെ சேமிக்கிறது. J SON-നെ prose-உடன் wrap ചെയ്യാൻும் model, ஒன்றை கட்ட உங்களை கட்டாயப்படுத்துகிறது — மேலும் ആ repair layer, நீங்கள் சோதித்து பராமரிக்க வேண்டிய ஒரு கூறாகும். Invalid outputs-നെ incorrect என கணக்கிடவும், near miss അല്ല.

**Latency.** உங்கள் சொந்த p50 மற்றும் p95 end-to-end, உங்கள் യഥാർത്ഥ payload sizes-ல் அளவிடவும். Vendor claims അല്ല.

**Cost per successful turn.** ஐந்தில் ஒரு turn പരാജയംயடைந்து retry தேவைப்படும் ஒரு மலிவான model, വിജയംபெறும் விலையுயர்ந்த model-നെ விட அதிக செலவாகும். ஒப்பிடுவதற்கு முன் ஒரு *successful* outcome-க்கான செலவை கணக்கிடவும்.

**Determinism.** உங்கள் சோதனைகள் generated content-ல் assert செய்து, model non-deterministic എൻ്റെறால், உங்கள் சோதனை suite-ல் ஒரு மறைந்த உள்ளீடு உள்ளது: model-ன் மனநிலை. Provider அனுமதிக்கும் இடத்தில் determinism-നെ pin செய்யவும், அல்லது exact strings-க்கு பதிலாக properties-ல் assert செய்யவும்.

### Tiers and Routing

ஒரு model அநேகமாக தவறான பதில். യഥാർത്ഥ സംവിധാനംகள் வெவ்வேறு வேலைகளுக்கு பல models-നെ பயன்படுத்துகின்றன. காரணம் புதுமை അല്ല. **ஒரு தயாரிப்பில் அநேக கோரிக்கைகள் எளிதானவை, ஒரு சில கடினமானவை**, மற்றும் எளிய பெரும்பான்மைக்கு பிரீமியம் விலை செலுத்துவது நேரடியான வீண்செலவு.

| Job | Characteristics | Appropriate tier |
|---|---|---|
| Classify, route, tag | Short input, fixed output set, high volume | Smallest capable model |
| Extract into a schema | Medium input, strict output shape | Small-to-mid, evaluated on schema validity |
| Generate over retrieved context | Long input, quality visible to user | Mid-to-large |
| Multi-step reasoning, planning | Long input, errors expensive | Largest you can justify, with evaluation proving it |

கணக்கீடு: ஒரு நாளைக்கு 10,000 turns-നെ ചെയ്യാൻும் ஒரு தயாரிப்பை கவனியுங்கள். Model A ₹0.20 per turn செலவாகிறது, 82% accuracy. Model B ₹2.00 per turn செலவாகிறது, 94% accuracy. பன்னிரண்டு புள்ளிகளுக்கு பத்து மடங்கு செலவு அதிகரிப்பு. அது பயனுள்ளதா എൻ്റെபது முற்றிலும் தவறான பதிலுக்கு എന്ത് செலவு എന്നതിനെப் பொறுத்தது.

ஆனால் உண்மையில் பயனுள்ள நகர்வு மூன்றாவது விருப்பம்: **difficulty-ஆல் route செய்யவும்.** எளிமையான 80% turns-നെ Model A-க்கு அனுப்பவும், கடினமான 20%-ஐ Model B-க்கு அனுப்பவும். Routing துல்லியமாக இருந்தால், நீங்கள் B-ன் quality-ல் பெரும்பாலானவற்றை அதன் செலவில் ஐந்தில் ஒரு பங்கு பெறுகிறீர்கள்.

பிடிப்பு: router ஒரு model call மற்றும் தவறாக இருக்கலாம். ஒரு மலிவான classifier, கடினமான ചോദ്യംயை small tier-க்கு misroutes செய்கிறது, நம்பிக்கையுடன் தவறான பதிலை സൃഷ്ടിക്കാൻுகிறது, இது மெதுவான நல்ல பதிலை விட மோசமானது. Routers components ആയി மதிப்பீடு செய்யப்பட வேண்டும் — அவற்றின் சொந்த accuracy measurement-உடன் — plumbing അല്ല.

### Where the Routing Decision Lives

மாற்றக்പോലുംிய அமைப்பை பூட்டப்பட்ட அமைப்பிலிருந்து பிரிக்கும் வடிவமைப்பு முடிவு இது.

> *(ഓഡിയോ വിവരണം)*: ഗേറ്റ്‌വേ റൂട്ടിംഗിൽ: ആപ്ലിക്കേഷൻ അഭ്യർത്ഥന ഗേറ്റ്‌വേയിലേക്ക് പോകുന്നു, റൂട്ടിംഗ് ടേബിളിന്റെ അടിസ്ഥാനത്തിൽ പ്രൊവൈഡർ A, B അല്ലെങ്കിൽ സെൽഫ് ഹോസ്റ്റഡ് മോഡലിനെ വിളിക്കുന്നു.


Routing application code-ல் இருந்தால், tier adjustment ஒரு குறியீடு மாற்றம், review, test cycle, deploy. Routing gateway-ன் configuration-ல் இருந்தால், அது audit trail-உடன் ஒரு configuration மாற்றம்.

MindFleet Academy Platform இரண்டாவது ഘട്ടംப்பாட்டை வேண்டுமென்றே எடுத்தது. A swap ஒரு config மாற்றம், அதனால் ஒரு விற்பனையாளரிடமிருந்து வெளியேறுவது എപ്പോൾம் கிடைக்கும் மற்றும் re-architecture தேவையில்லை. Per-model rate limits மற்றும் budgets ஒரு choke point-ல் enforce செய்யப்படுகின்றன. ஒவ்வொரு call-ம் ஒரே இடத்தில் கடந்து செல்கிறது, அதனால் model, latency, cost uniformly log செய்யப்படுகின்றன.

ഈ வடிவமைப்பின் செலவு உண்மையானது: gateway ஒவ்வொரு model call-ലേക്ക്ம் critical path-ல் ஒரு சார்பு. Centralisation control-നെ வாங்குகிறது மற்றும் ஒரு single point of failure-നെ விற்கிறது — അത്தான் health check, fallback route, மற்றும் timeout தேவைப்படும் கூறு.

[BRANCH: "Gate இல்லாமல் model swap எப்படி இருக்கும் എൻ്റെறு காட்ட முடியுமா?"]
→ Alternative 2: Examples

### The Swap Gate: Eval-Equivalence Before Migration

Models உங்கள் முடிவின் கீழ் மாறுகின்றன — புதிய வெர்ஷன்கள், deprecations, சிறந்த விலைகள், விற்பனையாளரின் செயலிழப்பு, sovereignty requirement. நீங்கள் இறுதியில் swap செய்வீர்கள், கேள்வி എൻ്റെனவென்றால் swap ஒரு முடிவா அல்லது விபத்தா എൻ്റെபது.

அளவீடு இல்லாத swap, உங்கள் பயனர்கள் மீது செய்யப்படும் ஒரு uncontrolled experiment, உங்கள் quality metrics dependent variable மற்றும் control group இல்லாமல்.

Gate-ல் மூன்று கூறுகள் ഉണ്ട്:

**1. Fixed evaluation set.** ஒரு golden question-and-answer set, காலப்போக்கில் ഘട്ടംயானது, candidates-നെ across ஒப்பிட ஸ்கோர்கள் comparable. ഘട്ടംத்தன்மைதான் பாய்ச்சல் — தயாரிப்புடன் மாறும் ஒரு set, காலப்போக்கில் எதையும் அளவிடாது.

**2. Candidate-ல் மட்டும் முடியும் quality threshold, incumbent-ல் അല്ല.** பிளாட்ஃபார்மின் threshold golden set-ல் **≥ 0.9** faithfulness score. Threshold-க்கு கீழே ஸ்கோர் ചെയ്യാൻும் candidate, cost அல்லது speed advantage இருந்தபோதிலும் migrate ചെയ്യാൻாது.

**3. Explicit approval.** ஒரு மனிதர் சான்றுகளை ஏற்கிறார். Gate automatic അല്ല, ஏனெனில் set-ல் threshold முடியும், ஆனால் set capture ചെയ്യാൻாத காரணங்களுக்காக தவறான முடிவாக இருக்கலாம்.

**Faithfulness ஏன், accuracy അല്ല?** Retrieval-grounded സംവിധാനംகள் plain accuracy தவறவிடும் வகையில் പരാജയംயடையலாம்: பதில் fluent, plausible, மற்றும் **retrieved context-ஆல் ஆதரிக்கப்படவில்லை**. A hallucination வெறும் தவறானது மட்டுமல்ல — ஆதரிக்கப்படவில்லை, அதாவது retrieval basis வழங்காவிட்டால் prompt tuning ഏത്வும் அதை சரி ചെയ്യാൻாது.

Faithfulness குறிப்பாக generated answer retrieved-നെ அடிப்படையாக கொண்டதா എൻ്റെபதை அளவிடுகிறது. A governance தளத்திற்கு இது முதன்மை quality அச்சு, ஏனெனில் ungrounded பதில் imperfectly worded grounded பதிலை விட ஒரு liability.

### How to Run a Swap Safely

ஆறு படிகள்:

1. இப்போது **incumbent**-ஐ golden set-ல் ஸ்கோர் செய்யவும். Baseline இல்லாமல், candidate-ன் ஸ்கோரை நீங்கள் விளக்க முடியாது.
2. ஒரே set, ஒரே prompts, ஒரே retrieval-ல் **candidate**-ஐ ஸ்கோர் செய்யவும்.
3. சராശരിயை மட்டும் ஒப்பிடாமல் **distribution**-ஐ ஒப்பிடவும் — ஒரு candidate சராശരിயை பொருத்தலாம், ஆனால் ஒரு category-ல் முற்றிலும் പരാജയംயடையலாம்.
4. சாத்தியமானால், യഥാർത്ഥ போக்குவரத்தில் **shadow** candidate, ഏത് பயனரும் பார்க்கும் முன் offline മറുപടിகளை ஒப்பிடுங்கள்.
5. அமைப்பு launch-ஆன நாளிலிருந்து ஒவ்வொரு call-லும் `model_version` log செய்யவும், swap-ലേക്ക്ப் பிறகு quality, latency, cost-ல் ஏதேனும் மாற்றத்தை attribute ചെയ്യാൻ.
6. Routing configuration-നെ மாற்றவும் — application code അല്ല — rollback-க்காக பழைய route-നെ available ആയി வைத்திருக்கவும்.

படி 5 அநேக குழுக்கள் skip செய்வது மற்றும் regret செய்வது. model version per call record செய்யப்படாவிட்டால், swap-ലേക്ക്ப் பிறகு ஒவ்வொரு metric-ம் மாறுகிறது, model, deploy, traffic shift, அல்லது season காரணம் എൻ്റെறு சொல்ல முடியாது.

### The One That Matters

> **Model എൻ്റെபது ஒரு விலை, ஒரு latency, மற்றும் ஒரு தோல்வி முறை கொண்ட கூறு — தயாரிப்பு അല്ല.**

இதை தவறாக മനസ്സിലാക്കാൻும் பொறியாளர்கள், அது அப்படியே இருப்பதன் மூலம் மட்டுமே நியாயப்படுத்தக்പോലുംிய ஒன்றை கட்டுகிறார்கள். ശരിயாக புரிந்து கொள்பவர்கள் "ഈ model ஏன்?" എൻ്റെற ചോദ്യംக்கு அளவிடப்பட்ட அட்டவணையுடன் பதிலளிக்கலாம், மேலும் "அது retire ஆனால் എന്ത് நடக்கும்?" എൻ്റെற ചോദ്യംக்கு configuration மாற்றத்துடன் பதிலளிக்கலாம்.

இது Strand-ன் மற்ற பகுதியின் ஒரே ஒழுக்கம், வேறு ஒரு object-ல் பயன்படுத்தப்படுகிறது. F1.2.1 எண்ட்பொயிண்ட் പരാജയംயின் கீழ் ஒரு வாக்குறுதி എൻ്റെறு சொன்னது. F1.2.2 throughput load-ன் கீழ் ஒரு வாக்குறுதி എൻ്റെறு சொன்னது. ഈ பாடம் model தேர்வு, நீங்கள் அதை செய்த காரணத்தை எழுதியிருந்தால், மாற்றக்പോലുംிய ஒரு வாக்குறுதி എൻ്റെறு சொல்கிறது.

### Closing — What to Think About Before Strand F2

மூன்று ചോദ്യംகள்:

1. "ഏത് model?" എൻ്റെபது ஐந்து ചോദ്യംகள். அவற்றை பெயரிடவும். அவற்றிற்கு பதிலளிக்காமல் default-നെ தேர்ந்தெடுப்பது ஏன் அபாயகரமானது?
2. Cost per turn மற்றும் cost per successful turn-க்கு வித்தியாசம் എന്ത്? இரண்டாவது ஏன் மிகவும் முக்கியமானது?
3. Swap gate എന്ത്? Candidate-നെ incumbent-உடன் ஒரே set-ல் ஏன் சோதிக்க வேண்டும்?

Strand F2 — Applied A I and Agentic Systems — க்கு முன் இதை சிந்தியுங்கள்: Strand F1 உங்களுக்கு பொறியியல் அடித்தளங்களை தந்தது. எல்லையில் ശരിபார்க்கலாம், load-ன் கீழ் വാഗ്ദാനംகளை காப்பாற்றலாம், model முடிவை ஆவணப்படுத்தலாம். ஆனால் இப்போது கேள்வி "சேவை ശരിயானதா" എൻ്റെபதில் இருந்து நிறுத்தி, "பணி ശരിயாக இருக்க ശരിயாக வரையறுக்கப்பட்டதா" എൻ്റെற ചോദ്യംயாகிறது. Strand F2 பணியை வரையறுப்பது, வேலை ചെയ്യാൻும் A I സംവിധാനംகளை கட்டுவது, அவை உண்மையில் வேலை செய்கின்றனவா എൻ്റെபதை மதிப்பீடு செய்வது பற்றியது.

**End of Strand F1.** நீங்கள் ஒரு validated boundary, load-ன் கீழ் വാഗ്ദാനംயை காப்பாற்றும் ஒரு சேவை, மற்றும் gate உடன் மாற்றும் ஒரு documented model முடிவை கட்டியுள்ளீர்கள்.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "Model தேர்வு ஐந்து ചോദ്യംகள் ஏன்? அவை എന്ത്?"
> **Purpose:** Explain the five axes of model selection using a car-buying analogy.
> **Duration:** ~2 min

A I model-നെ தேர்ந்தெடுப்பதை, ஒரு குறிப்பிட்ட வேலைக்கு வாகனத்தை வாங்குவது போல கற்பனை ചെയ്യാൻுங்கள்.

"ഏത് வாகனத்தை வாங்க வேண்டும்?" ஒரு கேள்வி போல் தெரிகிறது. இது உண்மையில் ஐந்து:

**1. ഏത് பணி?** நீங்கள் மக்களை கொண்டு செல்கிறீர்களா, cargo haul செய்கிறீர்களா, off-road ஓட்டுகிறீர்களா, அல்லது race செய்கிறீர்களா? ஒரு school bus மற்றும் ஒரு sports car இரண்டும் "vehicles", ஆனால் அவை முற்றிலும் வேறுபட்ட வேலைகளுக்கு கட்டப்பட்டவை. பணியைத் தெரியாமல் "ഏത് வாகனம் சிறந்தது?" എൻ്റെறு கேட்பது அர்த்தமற்றது. "ഏത് model, நான் அக்கறை கொள்ளும் எடுக்கப்பட்ட வழக்குகளில் പരാജയംயடைகிறது?" — "எது புத்திசாலி" എൻ്റെறு கேட்காமல் — ശരിயான கேள்வி.

**2. தவறாக செய்வதற்கு എന്ത് செலவு?** நீங்கள் ஒரு school bus ஓட்டுகிறீர்கள், தவறாக செய்தால், குழந்தைகள் காயமடைகிறார்கள். நீங்கள் ஒரு private track-ல் go-kart ஓட்டுகிறீர்கள், தவறாக செய்தால், உங்கள் பெருமை காயமடைகிறது. பிழையின் செலவு, நீங்கள் model quality-க்கு எவ்வளவு செலவழிக்க வேண்டும் — safety features — model quality-നെ தீர்மானிக்கிறது.

**3. பயனர் எதை பொறுத்துக்கொள்கிறார்?** ஒரு delivery van அதன் இலக்கை அடைய பத்து நிமிடங்கள் எடுக்கலாம். ஒரு Formula 1 கார் வினாடிகளில் பதிலளிக்க வேண்டும். உங்கள் பயனர் streaming பதிலுக்கு காத்திருந்தால், time to first token முக்கியம். உங்கள் பயனர் ஒரு A P I caller എൻ്റെறால், total completion time முக்கியம். Latency tolerance ஒரு user-experience constraint, தொழில்நுட்ப preference അല്ല.

**4. ஒவ்வொரு பயணமும் എന്ത് மதிப்பு?** ஒரு taxi பயணத்திற்கு கிலோமீட்டருக்கு கட்டணம் வசூலிக்கிறது. ஆனால் முக்கியமானது successful trip-க்கான செலவு — தவறான இடத்திற்கு சென்ற பயணங்கள் மற்றும் அங்கு செல்ல வீணான எரிபொருள் ஆகியவை அடங்கும். அடிக்கடி பழுதடையும் ஒரு மலிவான கார், பழுதடையாத விலையுயர்ந்த காரை விட ஒரு successful trip-க்கு அதிக செலவாகும். Cost per successful turn, price per token അല്ല.

**5. എന്ത് ചെയ്യാൻ உங்களுக்கு அனுமதி உள்ளது?** Public roads-ல் ஓட்டலாமா? Commercial licence தேவையா? Emission restrictions உள்ளனவா? இவை legal constraints, preferences അല്ല. Model selection-ல், data residency, retention policies, processor terms ஆகியவை legal constraints, அவை மற்றொருத்தரமான model-നെ eliminate செய்யலாம்.

ആ ஐந்திற்கு பதிலளிக்காமல் model-നെ தேர்ந்தெடுக்கும் குழு, ஒரு முடிவை எடுக்கவில்லை. அது ஒரு default-നെ எடுத்தது. மேலும் defaults consequences ഉണ്ട് — invoices, incident reports, regulatory findings.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Gate இல்லாமல் model swap எப்படி இருக்கும் എൻ്റെறு காட்ட முடியுமா?"
> **Purpose:** Concrete examples of ungated model swaps and how they fail.
> **Duration:** ~2 min

இரண்டு യഥാർത്ഥ model swaps, தவறாக நடந்தவை, மற்றும் gate அவற்றை எவ்வாறு தடுத்திருக்கும்.

**உதாரணம் 1: Silent quality regression.** ஒரு customer support தளம் customer queries-க்கு பதிலளிக்க Model A-നെ பயன்படுத்தியது. Model A ₹0.50 per turn செலவாகிறது, evaluation set-ல் 88% accuracy பெற்றது. விற்பனையாளர் ஒரு புதிய வெர்ஷனை அறிவித்தார் — Model B — சிறந்த benchmark scores மற்றும் குறைந்த விலை (₹0.40 per turn). குழு அவர்களின் சொந்த set-ல் சோதிக்காமல் swap செய்தது, benchmark முன்னேற்றம் quality முன்னேற்றத்தை அர்த்தப்படுத்துகிறது എൻ്റെறு கருதி. முதல் இரண்டு வாரங்களுக்கு, ഏത്வும் தவறாக இல்லை. ஆனால் அவர்களின் evaluation set യഥാർത്ഥ customer queries-ல் இருந்து 30 ചോദ്യംகளை உள்ளடக்கியது — நீண்ட, பல பகுதி, domain-specific vocabulary உடன். Model B-ன் benchmark முன்னேற்றம் general knowledge பணிகளில் இருந்தது, long documents-ல் கட்டமைக்கப்பட்ட extraction-ல் അല്ല. குழுவின் set-ல், Model B 79% ஸ்கோர் செய்தது — 9-புள்ளி வீழ்ச்சி. ஒரு மாதம், customer മറുപടിகள் subtle ആയി மோசமாக இருந்தன. யாரும் கவனிக்கவில்லை, ஏனெனில் മറുപടിகள் fluent — அவை ശരിயாக இல்லை. Gate Model B golden set-ல் ≥ 88% ஸ்கோர் ചെയ്യാൻ வேண்டும் എൻ്റെறு தேவைப்படும். Swap proceed ஆகாது.

**உதாரணம் 2: Embedding invalidation.** ஒரு knowledge management தளம் retrieval-க்கு vectors ആയി documents-നെ மாற்ற ஒரு embedding model-നെ பயன்படுத்தியது. ஒரு வருடத்திற்குப் பிறகு, சிறந்த benchmark scores உடன் ஒரு புதிய embedding model கிடைத்தது. குழு consequences-നെ பரிசீலிக்காமல் swap செய்தது. புதிய model வெவ்வேறு dimensional space-ல் vectors-നെ தயாரித்தது. முன்பு சேமிக்கப்பட்ட ஒவ்வொரு vector-ம் இப்போது தவறான space-ல் இருந்தது — documents-க்கிடையேயான similarity scores அர்த்தமற்றவை. Retrieval quality overnight collapse ஆனது. தளம் irrelevant documents-നെ திருப்பி தந்தது. தீர்வு வெறும் model-നെ swap செய்வது மட்டுமல்ல — முழு corpus-നെ re-embedding செய்வது, downtime உடன் പോലുംிய migration, மற்றும் significant compute செலவு. பாடம்: **changing a generation model ஒரு configuration மாற்றம். Changing an embedding model நீங்கள் சேமித்த ஒவ்வொரு vector-ஐயும் invalidates செய்கிறது.** Embedding models stickier — deliberately மற்றும் early தேர்ந்தெடுக்கவும், மற்றும் தொடர்புடைய corpora-ல் ஒரே model-നെ வைத்திருக்கவும்.

முறை: **measurement இல்லாத swap എൻ്റെபது உங்கள் பயனர்கள் மீது ஒரு uncontrolled experiment.** Gate — fixed set, quality threshold, human approval — swap-നെ accident ஒரு முடிவாக மாற்றுவது. ஒவ்வொரு call-லும் model version log செய்யவும், swap-ലേക്ക്ப் பிறகு എന്ത് மாறியது എൻ്റെபதை attribute ചെയ്യാൻ. Rollback-க்காக பழைய route-നെ available ആയി வைத்திருக்கவும், ஏனெனில் evaluation set capture ചെയ്യാൻாத காரணங்களுக்காக gated swap പോലും தவறாக இருக்கலாம்.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Model தேர்வு ஐந்து ചോദ്യംகள் ஏன்? அவை എന്ത്?" | After Opening — before "The Five Questions" | Alt 1: Analogy |
| 2 | "Gate இல்லாமல் model swap எப்படி இருக்கும் എൻ്റെறு காட்ட முடியுமா?" | After "Where the Routing Decision Lives" — before "The Swap Gate" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
