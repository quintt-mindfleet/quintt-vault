---
title: FDE-F1.2.3 — Model Internals and Selection — Tutor Script (Kannada)
lesson_id: FDE-F1.2.3
strand: F1
strand_title: "Foundations and Core Engineering"
sequence: 6
language: kn
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F1, Unit 2, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F1-Foundations-and-Core-Engineering/F1.2.3_Model-Internals-and-Selection.md
estimated_audio_duration: 14 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)
---


# Tutor Script — F D E-F1.2.3: Model Internals and Selection (Kannada)

> **What this script does:** Voice tutor teaching F D E Strand F1, Unit 2, Lesson 3 — Model Internals and Selection. Conversational one-on-one teaching style in Tamil. Code examples are in English.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle.

---

## MAIN SCRIPT

### Opening — The Model Is a Component, Not the Product

ஒவ்வொரு A I தயாரிப்பு குழுவிலும் தொடர்ந்து வரும் ஒரு உரையாடல் உள்ளது, அது அநேகமாக தவறான உரையாடல்:

> "நாம் ಯಾವ model ಅನ್ನು பயன்படுத்த வேண்டும்?"

இது ஒரு பொறியியல் கேள்வி போல் தெரிகிறது. இது உண்மையில் ஒரு கோட்டுடன் ஐந்து ಪ್ರಶ್ನೆகள். மேலும் ಆ ஐந்திற்கு பதிலளிக்காமல் model ಅನ್ನು தேர்ந்தெடுக்கும் குழு, ஒரு முடிவை எடுக்கவில்லை. அது ஒரு default ಅನ್ನು எடுத்தது, மேலும் ஒரு invoice அல்லது ஒரு incident-ன் மூலம் ஒவ்வொரு trade-off-ஐயும் கண்டறியும்.

Model ஒரு கூறு. அதற்கு ஒரு விலை, ஒரு latency, மற்றும் ஒரு தோல்வி முறை ಇವೆ. அது தயாரிப்பு ಅಲ್ಲ. இதை குழப்பும் பொறியாளர்கள், மாற்ற முடியாத மற்றும் விலை கணக்கிட முடியாத ஒன்றை கட்டுகிறார்கள்.

இது Strand F1-ன் கடைசி பாடம், ಇದುவரை அனைத்தும் ஒன்றிணைக்கும் பாடம். F1.2.1 எண்ட்பொயிண்ட் ವೈಫಲ್ಯயின் கீழ் ஒரு வாக்குறுதி ನನ್ನறு சொன்னது. F1.2.2 throughput load-ன் கீழ் ஒரு வாக்குறுதி ನನ್ನறு சொன்னது. ಈ பாடம் model தேர்வு, நீங்கள் அதை செய்த காரணத்தை எழுதியிருந்தால், மாற்றக்ಸಹிய ஒரு வாக்குறுதி ನನ್ನறு சொல்கிறது.

[BRANCH: "Model தேர்வு ஐந்து ಪ್ರಶ್ನೆகள் ஏன்? அவை ಏನು?"]
→ Alternative 1: Analogy

### The Five Questions

ಪ್ರಶ್ನೆக்கு ಸರಿயாக பதிலளிக்கிறேன். "ಯಾವ model?" ನನ್ನபது உண்மையில் ஐந்து ಪ್ರಶ್ನೆகள்:

**1. ಯಾವ பணி?** Classification, extraction, reasoning, generation, summarisation — இவை வெவ்வேறு quality ceilings கொண்டுள்ளன. Classification-ல் சிறந்த model, extraction-ல் மோசமாக இருக்கலாம். நீங்கள் "எது புத்திசாலி" ನನ್ನறு கேட்கவில்லை. "நான் அக்கறை கொள்ளும் இருபது எடுக்கப்பட்ட வழக்குகளில் எது குறைவாக ವೈಫಲ್ಯயடைகிறது" ಎನ್ನುವುದುதான் கேள்வி.

**2. தவறாக செய்வதற்கு பணி ಏನು செலவு?** தவறாக லேபிளிடப்பட்ட support ticket மற்றும் தவறாக கூறப்பட்ட compliance கடமை ஒரே பிழை ಅಲ್ಲ. உங்கள் அமைப்பில் தவறான பதிலுக்கு ஒரு விதிமுறை அபராதம் ನನ್ನறால், தவறான பதிலுக்கு ஒரு வாடிக்கையாளர் குழப்பமான மின்னஞ்சல் பெறுவதை விட அதிக செலவான மாதிரி தேவை.

**3. பயனர் ಯಾವ latency ಅನ್ನು பொறுத்துக்கொள்கிறார்?** ஒரு பத்தியைப் படிக்கும் மனிதருக்கு streaming வித்தியாசமானது, மற்றொரு அமைப்பு காத்திருக்கும் A P I ಗೆள் synchronous call. ஸ்ட்ரீமிங் பயனருக்கு perceived speed ಅನ್ನು Time to first token ஆதிக்கம் செலுத்துகிறது. Synchronous caller-க்கு Total completion time ஆதிக்கம் செலுத்துகிறது.

**4. ஒரு turn-ன் மதிப்பு ಏನು?** ₹3-க்கு விலை நிர்ணயிக்கப்பட்ட ஒரு tutor turn, ஒரு உள் batch job ಅನ್ನು விட வித்தியாசமான ceiling கொண்டுள்ளது. Price per million tokens ನನ್ನபது விற்பனையாளரின் அலகு. உங்கள் அலகு cost per completed turn — prompt tokens, output tokens, retries, மற்றும் நீங்கள் பணம் செலுத்தி வீசிய ವೈಫಲ್ಯயடைந்த turns-ன் பங்கு ஆகியவை அடங்கும்.

**5. தரவை ಏನು ಮಾಡಲು உங்களுக்கு அனுமதி உள்ளது?** Residency, retention, training use, processor terms. இவை constraints, preferences ಅಲ್ಲ. ஒரு ಈிய நிறுவன deployment-க்கு, இது பெரும்பாலும் தீர்மானிக்கும் அச்சு, மேலும் இது நீங்கள் பின்னர் பேசமுடியாத ஒரு பொறியியல் preference ಅಲ್ಲ.

### Benchmarks Shortlist. Your Set Decides.

Leaderboards, நீங்கள் ஓட்டாத benchmarks-ல், உங்களிடம் இல்லாத தரவில், நீங்கள் கட்ட வேண்டியிருக்காத பணிகளில், models ಅನ್ನು தரவரிசைப்படுத்துகின்றன. அவை shortlist-க்கு ஒரு தொடக்கம் மட்டுமே.

உண்மையில் ಏನು வேறுபடுகிறது, மற்றும் நீங்கள் சொந்தமாக ಏನು அளவிட வேண்டும்:

**Task accuracy.** இரண்டு models benchmark-ல் ஒரு புள்ளிக்குள் இருக்கலாம், மேலும் உங்கள் extraction பணியில் 30 சதவீத புள்ளிகள் வேறுபடலாம், ஏனெனில் உங்கள் பணி ஒரு குறிப்பிட்ட கட்டமைப்பை கொண்டுள்ளது — நீண்ட ஆவணங்கள், domain vocabulary, ஒரு fixed output schema. உங்கள் சொந்த 20-50 உருப்படி evaluation set-ல், நீங்கள் சரி ನನ್ನறு தெரிந்த ಉತ್ತರகளுக்கு எதிராக ஸ்கோர் செய்யவும்.

**Output validity.** Valid J SON ಅನ್ನು நம்பகமாக திருப்பி தரும் model, உங்களுக்கு ஒரு முழு repair layer ಅನ್ನು சேமிக்கிறது. J SON ಅನ್ನು prose-உடன் wrap ಮಾಡಲುும் model, ஒன்றை கட்ட உங்களை கட்டாயப்படுத்துகிறது — மேலும் ಆ repair layer, நீங்கள் சோதித்து பராமரிக்க வேண்டிய ஒரு கூறாகும். Invalid outputs ಅನ್ನು incorrect என கணக்கிடவும், near miss ಅಲ್ಲ.

**Latency.** உங்கள் சொந்த p50 மற்றும் p95 end-to-end, உங்கள் ನೈಜ payload sizes-ல் அளவிடவும். Vendor claims ಅಲ್ಲ.

**Cost per successful turn.** ஐந்தில் ஒரு turn ವೈಫಲ್ಯயடைந்து retry தேவைப்படும் ஒரு மலிவான model, ಯಶಸ್ಸುபெறும் விலையுயர்ந்த model ಅನ್ನು விட அதிக செலவாகும். ஒப்பிடுவதற்கு முன் ஒரு *successful* outcome-க்கான செலவை கணக்கிடவும்.

**Determinism.** உங்கள் சோதனைகள் generated content-ல் assert செய்து, model non-deterministic ನನ್ನறால், உங்கள் சோதனை suite-ல் ஒரு மறைந்த உள்ளீடு உள்ளது: model-ன் மனநிலை. Provider அனுமதிக்கும் இடத்தில் determinism ಅನ್ನು pin செய்யவும், அல்லது exact strings-க்கு பதிலாக properties-ல் assert செய்யவும்.

### Tiers and Routing

ஒரு model அநேகமாக தவறான பதில். ನೈಜ ವ್ಯವಸ್ಥೆகள் வெவ்வேறு வேலைகளுக்கு பல models ಅನ್ನು பயன்படுத்துகின்றன. காரணம் புதுமை ಅಲ್ಲ. **ஒரு தயாரிப்பில் அநேக கோரிக்கைகள் எளிதானவை, ஒரு சில கடினமானவை**, மற்றும் எளிய பெரும்பான்மைக்கு பிரீமியம் விலை செலுத்துவது நேரடியான வீண்செலவு.

| Job | Characteristics | Appropriate tier |
|---|---|---|
| Classify, route, tag | Short input, fixed output set, high volume | Smallest capable model |
| Extract into a schema | Medium input, strict output shape | Small-to-mid, evaluated on schema validity |
| Generate over retrieved context | Long input, quality visible to user | Mid-to-large |
| Multi-step reasoning, planning | Long input, errors expensive | Largest you can justify, with evaluation proving it |

கணக்கீடு: ஒரு நாளைக்கு 10,000 turns ಅನ್ನು ಮಾಡಲುும் ஒரு தயாரிப்பை கவனியுங்கள். Model A ₹0.20 per turn செலவாகிறது, 82% accuracy. Model B ₹2.00 per turn செலவாகிறது, 94% accuracy. பன்னிரண்டு புள்ளிகளுக்கு பத்து மடங்கு செலவு அதிகரிப்பு. அது பயனுள்ளதா ನನ್ನபது முற்றிலும் தவறான பதிலுக்கு ಏನು செலவு ಎನ್ನುವುದನ್ನುப் பொறுத்தது.

ஆனால் உண்மையில் பயனுள்ள நகர்வு மூன்றாவது விருப்பம்: **difficulty-ஆல் route செய்யவும்.** எளிமையான 80% turns ಅನ್ನು Model A-க்கு அனுப்பவும், கடினமான 20%-ஐ Model B-க்கு அனுப்பவும். Routing துல்லியமாக இருந்தால், நீங்கள் B-ன் quality-ல் பெரும்பாலானவற்றை அதன் செலவில் ஐந்தில் ஒரு பங்கு பெறுகிறீர்கள்.

பிடிப்பு: router ஒரு model call மற்றும் தவறாக இருக்கலாம். ஒரு மலிவான classifier, கடினமான ಪ್ರಶ್ನೆயை small tier-க்கு misroutes செய்கிறது, நம்பிக்கையுடன் தவறான பதிலை ರಚಿಸಲುுகிறது, இது மெதுவான நல்ல பதிலை விட மோசமானது. Routers components ಆಗಿ மதிப்பீடு செய்யப்பட வேண்டும் — அவற்றின் சொந்த accuracy measurement-உடன் — plumbing ಅಲ್ಲ.

### Where the Routing Decision Lives

மாற்றக்ಸಹிய அமைப்பை பூட்டப்பட்ட அமைப்பிலிருந்து பிரிக்கும் வடிவமைப்பு முடிவு இது.

> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಗೇಟ್‌ವೇ ರೂಟಿಂಗ್‌ನಲ್ಲಿ: ಅಪ್ಲಿಕೇಶನ್ ವಿನಂತಿಯು ಗೇಟ್‌ವೇಗೆ ಹೋಗುತ್ತದೆ, ಅದು ರೂಟಿಂಗ್ ಟೇಬಲ್ ಆಧಾರದ ಮೇಲೆ ಪ್ರೊವೈಡರ್ A, B ಅಥವಾ ಸೆಲ್ಫ್-ಹೋಸ್ಟೆಡ್ ಮಾಡೆಲ್ ಅನ್ನು ಕರೆಯುತ್ತದೆ.


Routing application code-ல் இருந்தால், tier adjustment ஒரு குறியீடு மாற்றம், review, test cycle, deploy. Routing gateway-ன் configuration-ல் இருந்தால், அது audit trail-உடன் ஒரு configuration மாற்றம்.

MindFleet Academy Platform இரண்டாவது ಹಂತப்பாட்டை வேண்டுமென்றே எடுத்தது. A swap ஒரு config மாற்றம், அதனால் ஒரு விற்பனையாளரிடமிருந்து வெளியேறுவது ಯಾವಾಗம் கிடைக்கும் மற்றும் re-architecture தேவையில்லை. Per-model rate limits மற்றும் budgets ஒரு choke point-ல் enforce செய்யப்படுகின்றன. ஒவ்வொரு call-ம் ஒரே இடத்தில் கடந்து செல்கிறது, அதனால் model, latency, cost uniformly log செய்யப்படுகின்றன.

ಈ வடிவமைப்பின் செலவு உண்மையானது: gateway ஒவ்வொரு model call ಗೆம் critical path-ல் ஒரு சார்பு. Centralisation control ಅನ್ನು வாங்குகிறது மற்றும் ஒரு single point of failure ಅನ್ನು விற்கிறது — ಅದುதான் health check, fallback route, மற்றும் timeout தேவைப்படும் கூறு.

[BRANCH: "Gate இல்லாமல் model swap எப்படி இருக்கும் ನನ್ನறு காட்ட முடியுமா?"]
→ Alternative 2: Examples

### The Swap Gate: Eval-Equivalence Before Migration

Models உங்கள் முடிவின் கீழ் மாறுகின்றன — புதிய வெர்ஷன்கள், deprecations, சிறந்த விலைகள், விற்பனையாளரின் செயலிழப்பு, sovereignty requirement. நீங்கள் இறுதியில் swap செய்வீர்கள், கேள்வி ನನ್ನனவென்றால் swap ஒரு முடிவா அல்லது விபத்தா ನನ್ನபது.

அளவீடு இல்லாத swap, உங்கள் பயனர்கள் மீது செய்யப்படும் ஒரு uncontrolled experiment, உங்கள் quality metrics dependent variable மற்றும் control group இல்லாமல்.

Gate-ல் மூன்று கூறுகள் ಇವೆ:

**1. Fixed evaluation set.** ஒரு golden question-and-answer set, காலப்போக்கில் ಹಂತயானது, candidates ಅನ್ನು across ஒப்பிட ஸ்கோர்கள் comparable. ಹಂತத்தன்மைதான் பாய்ச்சல் — தயாரிப்புடன் மாறும் ஒரு set, காலப்போக்கில் எதையும் அளவிடாது.

**2. Candidate-ல் மட்டும் முடியும் quality threshold, incumbent-ல் ಅಲ್ಲ.** பிளாட்ஃபார்மின் threshold golden set-ல் **≥ 0.9** faithfulness score. Threshold-க்கு கீழே ஸ்கோர் ಮಾಡಲುும் candidate, cost அல்லது speed advantage இருந்தபோதிலும் migrate ಮಾಡಲುாது.

**3. Explicit approval.** ஒரு மனிதர் சான்றுகளை ஏற்கிறார். Gate automatic ಅಲ್ಲ, ஏனெனில் set-ல் threshold முடியும், ஆனால் set capture ಮಾಡಲುாத காரணங்களுக்காக தவறான முடிவாக இருக்கலாம்.

**Faithfulness ஏன், accuracy ಅಲ್ಲ?** Retrieval-grounded ವ್ಯವಸ್ಥೆகள் plain accuracy தவறவிடும் வகையில் ವೈಫಲ್ಯயடையலாம்: பதில் fluent, plausible, மற்றும் **retrieved context-ஆல் ஆதரிக்கப்படவில்லை**. A hallucination வெறும் தவறானது மட்டுமல்ல — ஆதரிக்கப்படவில்லை, அதாவது retrieval basis வழங்காவிட்டால் prompt tuning ಯಾವುದುவும் அதை சரி ಮಾಡಲುாது.

Faithfulness குறிப்பாக generated answer retrieved ಅನ್ನು அடிப்படையாக கொண்டதா ನನ್ನபதை அளவிடுகிறது. A governance தளத்திற்கு இது முதன்மை quality அச்சு, ஏனெனில் ungrounded பதில் imperfectly worded grounded பதிலை விட ஒரு liability.

### How to Run a Swap Safely

ஆறு படிகள்:

1. இப்போது **incumbent**-ஐ golden set-ல் ஸ்கோர் செய்யவும். Baseline இல்லாமல், candidate-ன் ஸ்கோரை நீங்கள் விளக்க முடியாது.
2. ஒரே set, ஒரே prompts, ஒரே retrieval-ல் **candidate**-ஐ ஸ்கோர் செய்யவும்.
3. சராಸರಿயை மட்டும் ஒப்பிடாமல் **distribution**-ஐ ஒப்பிடவும் — ஒரு candidate சராಸರಿயை பொருத்தலாம், ஆனால் ஒரு category-ல் முற்றிலும் ವೈಫಲ್ಯயடையலாம்.
4. சாத்தியமானால், ನೈಜ போக்குவரத்தில் **shadow** candidate, ಯಾವ பயனரும் பார்க்கும் முன் offline ಉತ್ತರகளை ஒப்பிடுங்கள்.
5. அமைப்பு launch-ஆன நாளிலிருந்து ஒவ்வொரு call-லும் `model_version` log செய்யவும், swap ಗೆப் பிறகு quality, latency, cost-ல் ஏதேனும் மாற்றத்தை attribute ಮಾಡಲು.
6. Routing configuration ಅನ್ನು மாற்றவும் — application code ಅಲ್ಲ — rollback-க்காக பழைய route ಅನ್ನು available ಆಗಿ வைத்திருக்கவும்.

படி 5 அநேக குழுக்கள் skip செய்வது மற்றும் regret செய்வது. model version per call record செய்யப்படாவிட்டால், swap ಗೆப் பிறகு ஒவ்வொரு metric-ம் மாறுகிறது, model, deploy, traffic shift, அல்லது season காரணம் ನನ್ನறு சொல்ல முடியாது.

### The One That Matters

> **Model ನನ್ನபது ஒரு விலை, ஒரு latency, மற்றும் ஒரு தோல்வி முறை கொண்ட கூறு — தயாரிப்பு ಅಲ್ಲ.**

இதை தவறாக ಅರ್ಥಮಾಡಿಕೊಳ್ಳಲುும் பொறியாளர்கள், அது அப்படியே இருப்பதன் மூலம் மட்டுமே நியாயப்படுத்தக்ಸಹிய ஒன்றை கட்டுகிறார்கள். ಸರಿயாக புரிந்து கொள்பவர்கள் "ಈ model ஏன்?" ನನ್ನற ಪ್ರಶ್ನೆக்கு அளவிடப்பட்ட அட்டவணையுடன் பதிலளிக்கலாம், மேலும் "அது retire ஆனால் ಏನು நடக்கும்?" ನನ್ನற ಪ್ರಶ್ನೆக்கு configuration மாற்றத்துடன் பதிலளிக்கலாம்.

இது Strand-ன் மற்ற பகுதியின் ஒரே ஒழுக்கம், வேறு ஒரு object-ல் பயன்படுத்தப்படுகிறது. F1.2.1 எண்ட்பொயிண்ட் ವೈಫಲ್ಯயின் கீழ் ஒரு வாக்குறுதி ನನ್ನறு சொன்னது. F1.2.2 throughput load-ன் கீழ் ஒரு வாக்குறுதி ನನ್ನறு சொன்னது. ಈ பாடம் model தேர்வு, நீங்கள் அதை செய்த காரணத்தை எழுதியிருந்தால், மாற்றக்ಸಹிய ஒரு வாக்குறுதி ನನ್ನறு சொல்கிறது.

### Closing — What to Think About Before Strand F2

மூன்று ಪ್ರಶ್ನೆகள்:

1. "ಯಾವ model?" ನನ್ನபது ஐந்து ಪ್ರಶ್ನೆகள். அவற்றை பெயரிடவும். அவற்றிற்கு பதிலளிக்காமல் default ಅನ್ನು தேர்ந்தெடுப்பது ஏன் அபாயகரமானது?
2. Cost per turn மற்றும் cost per successful turn-க்கு வித்தியாசம் ಏನು? இரண்டாவது ஏன் மிகவும் முக்கியமானது?
3. Swap gate ಏನು? Candidate ಅನ್ನು incumbent-உடன் ஒரே set-ல் ஏன் சோதிக்க வேண்டும்?

Strand F2 — Applied A I and Agentic Systems — க்கு முன் இதை சிந்தியுங்கள்: Strand F1 உங்களுக்கு பொறியியல் அடித்தளங்களை தந்தது. எல்லையில் ಸರಿபார்க்கலாம், load-ன் கீழ் ಭರವಸೆகளை காப்பாற்றலாம், model முடிவை ஆவணப்படுத்தலாம். ஆனால் இப்போது கேள்வி "சேவை ಸರಿயானதா" ನನ್ನபதில் இருந்து நிறுத்தி, "பணி ಸರಿயாக இருக்க ಸರಿயாக வரையறுக்கப்பட்டதா" ನನ್ನற ಪ್ರಶ್ನೆயாகிறது. Strand F2 பணியை வரையறுப்பது, வேலை ಮಾಡಲುும் A I ವ್ಯವಸ್ಥೆகளை கட்டுவது, அவை உண்மையில் வேலை செய்கின்றனவா ನನ್ನபதை மதிப்பீடு செய்வது பற்றியது.

**End of Strand F1.** நீங்கள் ஒரு validated boundary, load-ன் கீழ் ಭರವಸೆயை காப்பாற்றும் ஒரு சேவை, மற்றும் gate உடன் மாற்றும் ஒரு documented model முடிவை கட்டியுள்ளீர்கள்.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "Model தேர்வு ஐந்து ಪ್ರಶ್ನೆகள் ஏன்? அவை ಏನು?"
> **Purpose:** Explain the five axes of model selection using a car-buying analogy.
> **Duration:** ~2 min

A I model ಅನ್ನು தேர்ந்தெடுப்பதை, ஒரு குறிப்பிட்ட வேலைக்கு வாகனத்தை வாங்குவது போல கற்பனை ಮಾಡಲುுங்கள்.

"ಯಾವ வாகனத்தை வாங்க வேண்டும்?" ஒரு கேள்வி போல் தெரிகிறது. இது உண்மையில் ஐந்து:

**1. ಯಾವ பணி?** நீங்கள் மக்களை கொண்டு செல்கிறீர்களா, cargo haul செய்கிறீர்களா, off-road ஓட்டுகிறீர்களா, அல்லது race செய்கிறீர்களா? ஒரு school bus மற்றும் ஒரு sports car இரண்டும் "vehicles", ஆனால் அவை முற்றிலும் வேறுபட்ட வேலைகளுக்கு கட்டப்பட்டவை. பணியைத் தெரியாமல் "ಯಾವ வாகனம் சிறந்தது?" ನನ್ನறு கேட்பது அர்த்தமற்றது. "ಯಾವ model, நான் அக்கறை கொள்ளும் எடுக்கப்பட்ட வழக்குகளில் ವೈಫಲ್ಯயடைகிறது?" — "எது புத்திசாலி" ನನ್ನறு கேட்காமல் — ಸರಿயான கேள்வி.

**2. தவறாக செய்வதற்கு ಏನು செலவு?** நீங்கள் ஒரு school bus ஓட்டுகிறீர்கள், தவறாக செய்தால், குழந்தைகள் காயமடைகிறார்கள். நீங்கள் ஒரு private track-ல் go-kart ஓட்டுகிறீர்கள், தவறாக செய்தால், உங்கள் பெருமை காயமடைகிறது. பிழையின் செலவு, நீங்கள் model quality-க்கு எவ்வளவு செலவழிக்க வேண்டும் — safety features — model quality ಅನ್ನು தீர்மானிக்கிறது.

**3. பயனர் எதை பொறுத்துக்கொள்கிறார்?** ஒரு delivery van அதன் இலக்கை அடைய பத்து நிமிடங்கள் எடுக்கலாம். ஒரு Formula 1 கார் வினாடிகளில் பதிலளிக்க வேண்டும். உங்கள் பயனர் streaming பதிலுக்கு காத்திருந்தால், time to first token முக்கியம். உங்கள் பயனர் ஒரு A P I caller ನನ್ನறால், total completion time முக்கியம். Latency tolerance ஒரு user-experience constraint, தொழில்நுட்ப preference ಅಲ್ಲ.

**4. ஒவ்வொரு பயணமும் ಏನು மதிப்பு?** ஒரு taxi பயணத்திற்கு கிலோமீட்டருக்கு கட்டணம் வசூலிக்கிறது. ஆனால் முக்கியமானது successful trip-க்கான செலவு — தவறான இடத்திற்கு சென்ற பயணங்கள் மற்றும் அங்கு செல்ல வீணான எரிபொருள் ஆகியவை அடங்கும். அடிக்கடி பழுதடையும் ஒரு மலிவான கார், பழுதடையாத விலையுயர்ந்த காரை விட ஒரு successful trip-க்கு அதிக செலவாகும். Cost per successful turn, price per token ಅಲ್ಲ.

**5. ಏನು ಮಾಡಲು உங்களுக்கு அனுமதி உள்ளது?** Public roads-ல் ஓட்டலாமா? Commercial licence தேவையா? Emission restrictions உள்ளனவா? இவை legal constraints, preferences ಅಲ್ಲ. Model selection-ல், data residency, retention policies, processor terms ஆகியவை legal constraints, அவை மற்றொருத்தரமான model ಅನ್ನು eliminate செய்யலாம்.

ಆ ஐந்திற்கு பதிலளிக்காமல் model ಅನ್ನು தேர்ந்தெடுக்கும் குழு, ஒரு முடிவை எடுக்கவில்லை. அது ஒரு default ಅನ್ನು எடுத்தது. மேலும் defaults consequences ಇವೆ — invoices, incident reports, regulatory findings.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Gate இல்லாமல் model swap எப்படி இருக்கும் ನನ್ನறு காட்ட முடியுமா?"
> **Purpose:** Concrete examples of ungated model swaps and how they fail.
> **Duration:** ~2 min

இரண்டு ನೈಜ model swaps, தவறாக நடந்தவை, மற்றும் gate அவற்றை எவ்வாறு தடுத்திருக்கும்.

**உதாரணம் 1: Silent quality regression.** ஒரு customer support தளம் customer queries-க்கு பதிலளிக்க Model A ಅನ್ನು பயன்படுத்தியது. Model A ₹0.50 per turn செலவாகிறது, evaluation set-ல் 88% accuracy பெற்றது. விற்பனையாளர் ஒரு புதிய வெர்ஷனை அறிவித்தார் — Model B — சிறந்த benchmark scores மற்றும் குறைந்த விலை (₹0.40 per turn). குழு அவர்களின் சொந்த set-ல் சோதிக்காமல் swap செய்தது, benchmark முன்னேற்றம் quality முன்னேற்றத்தை அர்த்தப்படுத்துகிறது ನನ್ನறு கருதி. முதல் இரண்டு வாரங்களுக்கு, ಯಾವುದುவும் தவறாக இல்லை. ஆனால் அவர்களின் evaluation set ನೈಜ customer queries-ல் இருந்து 30 ಪ್ರಶ್ನೆகளை உள்ளடக்கியது — நீண்ட, பல பகுதி, domain-specific vocabulary உடன். Model B-ன் benchmark முன்னேற்றம் general knowledge பணிகளில் இருந்தது, long documents-ல் கட்டமைக்கப்பட்ட extraction-ல் ಅಲ್ಲ. குழுவின் set-ல், Model B 79% ஸ்கோர் செய்தது — 9-புள்ளி வீழ்ச்சி. ஒரு மாதம், customer ಉತ್ತರகள் subtle ಆಗಿ மோசமாக இருந்தன. யாரும் கவனிக்கவில்லை, ஏனெனில் ಉತ್ತರகள் fluent — அவை ಸರಿயாக இல்லை. Gate Model B golden set-ல் ≥ 88% ஸ்கோர் ಮಾಡಲು வேண்டும் ನನ್ನறு தேவைப்படும். Swap proceed ஆகாது.

**உதாரணம் 2: Embedding invalidation.** ஒரு knowledge management தளம் retrieval-க்கு vectors ಆಗಿ documents ಅನ್ನು மாற்ற ஒரு embedding model ಅನ್ನು பயன்படுத்தியது. ஒரு வருடத்திற்குப் பிறகு, சிறந்த benchmark scores உடன் ஒரு புதிய embedding model கிடைத்தது. குழு consequences ಅನ್ನು பரிசீலிக்காமல் swap செய்தது. புதிய model வெவ்வேறு dimensional space-ல் vectors ಅನ್ನು தயாரித்தது. முன்பு சேமிக்கப்பட்ட ஒவ்வொரு vector-ம் இப்போது தவறான space-ல் இருந்தது — documents-க்கிடையேயான similarity scores அர்த்தமற்றவை. Retrieval quality overnight collapse ஆனது. தளம் irrelevant documents ಅನ್ನು திருப்பி தந்தது. தீர்வு வெறும் model ಅನ್ನು swap செய்வது மட்டுமல்ல — முழு corpus ಅನ್ನು re-embedding செய்வது, downtime உடன் ಸಹிய migration, மற்றும் significant compute செலவு. பாடம்: **changing a generation model ஒரு configuration மாற்றம். Changing an embedding model நீங்கள் சேமித்த ஒவ்வொரு vector-ஐயும் invalidates செய்கிறது.** Embedding models stickier — deliberately மற்றும் early தேர்ந்தெடுக்கவும், மற்றும் தொடர்புடைய corpora-ல் ஒரே model ಅನ್ನು வைத்திருக்கவும்.

முறை: **measurement இல்லாத swap ನನ್ನபது உங்கள் பயனர்கள் மீது ஒரு uncontrolled experiment.** Gate — fixed set, quality threshold, human approval — swap ಅನ್ನು accident ஒரு முடிவாக மாற்றுவது. ஒவ்வொரு call-லும் model version log செய்யவும், swap ಗೆப் பிறகு ಏನು மாறியது ನನ್ನபதை attribute ಮಾಡಲು. Rollback-க்காக பழைய route ಅನ್ನು available ಆಗಿ வைத்திருக்கவும், ஏனெனில் evaluation set capture ಮಾಡಲುாத காரணங்களுக்காக gated swap ಸಹ தவறாக இருக்கலாம்.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Model தேர்வு ஐந்து ಪ್ರಶ್ನೆகள் ஏன்? அவை ಏನು?" | After Opening — before "The Five Questions" | Alt 1: Analogy |
| 2 | "Gate இல்லாமல் model swap எப்படி இருக்கும் ನನ್ನறு காட்ட முடியுமா?" | After "Where the Routing Decision Lives" — before "The Swap Gate" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
