---
title: FDE-F4.1.1 — Evaluation Starts with Intended Use — ஆசிரியர் ஸ்கிரிப்ட் (தமிழ்)
lesson_id: FDE-F4.1.1
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 1
language: ta
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 8, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.1.1_Evaluation-Starts-with-Intended-Use.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: ta-IN-ValluvarNeural (Male) / ta-IN-PallaviNeural (Female)
---


# ஆசிரியர் ஸ்கிரிப்ட் — F D E-F4.1.1: intended use-ஐ தொடங்கும் evaluation

> **இந்த ஸ்கிரிப்ட் என்ன செய்கிறது:** F D E Programme, Strand F4, Unit 8, Lesson 1 — intended use-ஐ தொடங்கும் evaluation கற்பிக்கிறது. ஒரு மாணவருடன் உரையாடும் ஆசிரியர் நடையில். விளக்கம், தொடர்பு, கோட் உதாரணங்கள் மூலம் இந்த பொருளை உண்மையில் உணர வைக்கிறது.
>
> **பயன்பாடு:** முக்கிய ஸ்கிரிப்ட்தான் முதல் கற்பித்தல். விருப்ப ஸ்கிரிப்ட்கள் branching points-இல் மாணவருக்கு வேறு கோணம் தேவைப்படும்போது செயல்படுத்தப்படும். கோட் உதாரணங்கள் அனைத்து மொழி பதிப்புகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## முக்கிய ஸ்கிரிப்ட்

### தொடக்கம் — 0.94 மற்றும் பயனற்றது

ஒரு குழு ஒரு document assistant-ஐ ஒரு வங்கியின் credit department-க்கு வழங்குகிறது. தொடங்குவதற்கு முன் அவர்கள் ஒரு evaluation செய்கிறார்கள்: 200 question-answer pairs, department-இன் policy manual-லிருந்து எடுக்கப்பட்டு, கைமுறையாக சரிபார்க்கப்பட்டவை. assistant exact-match-ல் 0.94, similarity metric-ல் 0.91 பெறுகிறது. தொடக்கம் அங்கீகரிக்கப்படுகிறது.

முதல் வாரத்தில், ஒரு credit officer ஒரு particular restructuring specific treatment-க்கு தகுதியானதா என்று கேட்கிறார். assistant நம்பிக்கையுடன் பதிலளிக்கிறது, அது கண்டறிந்த paragraph-ஐ மேற்கோள் காட்டுகிறது — அந்த paragraph பொருந்தக்கூடியது, ஆனால் department இரண்டு காலாண்டுகளுக்கு முன்பு வெளியிட்ட ஒரு circular-ஆல் superseded செய்யப்பட்டது, manual-ல் இணைக்கப்படவில்லை.

evaluator தவறாக எதுவும் செய்யவில்லை. அந்த 200 பொருட்களும் உண்மையான கேள்விகள், உண்மையான document-லிருந்து எடுக்கப்பட்டவை, கைமுறையாக சரிபார்க்கப்பட்டவை. அவை அனைத்தும் assistant-க்கு வழங்கப்பட்ட text-லிருந்து பதிலளிக்க முடியும். தொகுப்பு உள்ளே முழுமையாக சரியானது, ஆனால் business உண்மையில் கவலைப்படும் ஒரே கேள்வியை அது கேட்கவில்லை: **பதில் source-ல் கூறாத ஒன்றைச் சார்ந்திருந்தால் என்ன நடக்கும்?**

அந்த test set-இன் மூன்று பண்புகள் தோல்வியை தவிர்க்க முடியாததாக ஆக்கின, அவற்றில் எதுவும் ஒரு coding defect அல்ல:

| தொகுப்பின் பண்பு | அது என்ன உறுதிப்படுத்தியது |
|---|---|
| ஒரே document-லிருந்து கட்டமைக்கப்பட்டது | இரண்டாவது source தேவைப்படும் எதுவும் வெளியே இருந்தது, source conflict சோதிக்கப்படவில்லை |
| சுத்தமான, பதிலளிக்கக்கூடிய கேள்விகளிலிருந்து கட்டமைக்கப்பட்டது | "corpus-லிருந்து பதிலளிக்க முடியும்" என்பது inclusion-இன் முன்நிபந்தனை, abstention சோதிக்கப்படவில்லை |
| reference answer-க்கு similarity-ஆல் மதிப்பிடப்பட்டது | reference-ஐ ஒத்த நம்பிக்கையான தவறான பதில் நன்றாக ஸ்கோர் செய்யும், confidence under uncertainty சோதிக்கப்படவில்லை |

0.94 என்ற ஸ்கோர் துல்லியமானது. அது தவறான விஷயத்தை துல்லியமாக அளவிட்டது, அதுவே evaluation-இன் சாதாரண தோல்வி முறை, அதை அதே வகையான மேலும் பொருட்களால் சரிசெய்ய முடியாது. அதே document-லிருந்து இரண்டாயிரம் கேள்விகள் இன்னும் நெருக்கமான 0.94-ஐ கொடுத்திருக்கும்.

அதுதான் chapter: **test set என்பது system எதற்காக என்ற கூற்று, அந்த கூற்று வேண்டுமென்றே செய்யப்படவில்லை என்றால், உதாரணங்களை தொகுத்தவர் அதை செய்கிறார்.**

[BRANCH: "evaluation இங்கே உண்மையில் என்ன செய்கிறது? நாம் model outputs-ஐ அளவிடுகிறோம் — அது accuracy மட்டுமே அல்லவா?"]
→ விருப்பம் 1: analogy

### Intended use என்பது test-இன் specification

ஒரு evaluation set-ஐ feature list-லிருந்து வடிவமைக்க முடியாது. அது intended use-லிருந்து வடிவமைக்கப்படுகிறது, intended use ஒரு shape கொண்டது:

| Field | அது பதிலளிக்கும் கேள்வி | test set-ல் அது என்ன உருவாக்குகிறது |
|---|---|---|
| **Actor** | யார் பயன்படுத்துகிறார், என்ன expertise-யுடன் | பதில்கள் எந்த அளவில் சரியாக இருக்க வேண்டும் |
| **Decision** | அதன்பிறகு அவர்கள் என்ன வித்தியாசமாக செய்கிறார்கள் | எந்த தவறுகள் consequence மற்றும் எது cosmetic |
| **Consequence** | அது தவறாக இருந்தால் என்ன நடக்கும் | metric பிரதிபலிக்க வேண்டிய error asymmetry |
| **Boundary** | அது எதை refuse, defer அல்லது escalate செய்ய வேண்டும் | abstention stratum, natural sample எதுவும் வழங்காது |

நான்காவது field, evaluation-ஐ benchmark-லிருந்து பிரிக்கும் ஒன்று. உண்மையான பயன்பாடு refuse செய்ய வேண்டிய கேள்விகளை உருவாக்குகிறது — out of scope, sources-லிருந்து பதிலளிக்க முடியாதவை, system-க்கு authorisation இல்லாத judgement தேவைப்படும். "நாம் பதிலளிக்க முடிந்த கேள்விகள்"-லிருந்து எடுக்கப்பட்ட test set-ல் அவை ஒன்றும் இல்லை, அதனால் professional context-ல் மிகவும் முக்கியமான தோல்வியை அது கண்டறிய முடியாது: **refusal தேவைப்பட்ட இடத்தில் fluent பதில்.**

> **refuse செய்ய முடியும் ஒவ்வொரு system-க்கும் refusal-ஆக சரியான output இருக்கும் items-இன் stratum தேவை. தொகுப்பில் அத்தகைய stratum இல்லையென்றால், system-இன் refusal behaviour evaluated செய்யப்படவில்லை, அது ஒரு பயனரால் முதல்முறையாக சோதிக்கப்படும்.**

### ஒரு ஸ்கோருக்கு தேவையான மூன்று ஒப்பீடுகள்

தனியாக உள்ள எண் ஆதாரம் அல்ல. "0.91" என்று எதுவும் குறிப்பிடப்படாது, மூன்று references-க்கு எதிராக அமைக்கப்படும் வரை:

| Reference | கேள்வி | அது இல்லையென்றால், எண் |
|---|---|---|
| **Baseline** | எதை விட சிறந்தது? | Uninterpretable — lookup table, அல்லது previous version, அல்லது human, அல்லது எதுவும் |
| **Population** | எந்த inputs-ல்? | Unscalable — traffic-ஐ ஒத்திராத sample-ல் ஸ்கோர் |
| **Error-இன் cost** | எந்த திசையில் தவறு? | Misleading — asymmetric problem-ல் symmetric metric |

இரண்டாவது row, evaluation projects பல quietly தோல்வியடையும் இடம். தொகுப்பு documents-லிருந்து பயன்பாட்டிலிருந்து அல்ல தொகுக்கப்படுகிறது, அதனால் அது users-இன் கேள்விகளை விட corpus-இன் structure-ஐ பிரதிபலிக்கிறது. ஒரு system corpus-ல் 0.95 ஸ்கோர் செய்யலாம், traffic-ல் mediocre ஆக இருக்கலாம், இரண்டு எண்களும் உண்மையானவை.

மூன்றாவது row design முடிவு. credit, insurance, compliance work-ல் இரண்டு error directions ஒப்பிடக்கூடியவை அல்ல: நடவடிக்கை எடுக்கப்பட்ட ஒரு false statement, unnecessary referral-ஐ விட அதிக செலவு கொடுக்கலாம். ஒரு accuracy figure அவற்றை average செய்கிறது, அது அவற்றை சமமாக விலை நிர்ணயித்ததாக கூறுவதற்கு மற்றொரு வழி — யாரும் செய்யாத ஒரு முடிவு.

### metric hierarchy

மூன்று tiers, system மூன்றும் தேவை:

| Tier | அது என்ன அளவிடுகிறது | பலம் | பலவீனம் |
|---|---|---|---|
| **Task metric** | output specification-ஐ பூர்த்தி செய்ததா | Cheap, automatable, stable | form-ஐ substance-ஐ விட பரிசளிக்கிறது |
| **Error-class metric** | தோல்விகளில், எந்த வகை | Actionable; அடுத்த fix-ஐ இயக்குகிறது | labelled taxonomy தேவை |
| **Outcome metric** | decision மேம்படுத்தப்பட்டதா | business கவலைப்படும் ஒன்று | மெதுவானது, செலவுமிக்கது, பெரும்பாலும் கிடைக்காது |

நடுவிலான tier, evaluation work உண்மையில் பயனளிக்கும் இடம். "0.78" என்று செய்வதற்கு எதுவும் கூறவில்லை. "22 failures-ல், 14 source-staleness, 5 wrong-scope refusals, 3 formatting" அடுத்து என்ன சரிசெய்வது, சரிசெய்த பிறகு என்ன எண்கள் என்பதை சரியாகக் கூறுகிறது.

### eval asset ஒரு artefact, script அல்ல

ஒரு evaluation set controlled document-இன் அனைத்து பண்புகளையும் கொண்டுள்ளது: versioned, provenance recorded, distribution known, access restricted. இரண்டு காரணங்கள், இரண்டும் பேச்சுவார்த்தைக்கு அப்பாற்பட்டவை:

**Contamination.** evaluation items prompt examples, few-shot set, அல்லது system retrieve செய்யும் corpus-ல் தோன்றினால், ஸ்கோர் capability-ஐ விட test-இன் recall-ஐ அளவிடுகிறது. இது hypothetical அல்ல; அதே engineer உதாரணங்களையும் items-ஐயும் எழுதும்போது default outcome இதுதான்.

**Stationarity.** தொகுப்பு வேண்டுமென்றே மாற வேண்டும், ஸ்கோர் மாற்றம் system மாற்றத்தை குறிக்கட்டும். items எப்போதும் ad hoc-ஆக சேர்க்கப்பட்டால், metric-இன் history quality-இன் குறிப்பு அல்ல, தொகுப்பு வளர்ச்சியின் குறிப்பு.

| விதி | ஏன் |
|---|---|
| retrievable corpus-ல் eval items சேமிக்க வேண்டாம் | இல்லையென்றால் retrieval answer key-ஐ திருப்புகிறது |
| prompt examples-ஆக eval items பயன்படுத்த வேண்டாம் | இல்லையென்றால் examples test-ஐ கற்பிக்கின்றன |
| தொகுப்பை version செய்யுங்கள்; reason-உடன் additions-ஐ record செய்யுங்கள் | இல்லையென்றால் metric-இன் trend பொருளற்றது |
| தொகுப்பின் read access-ஐ restrict செய்யுங்கள் | ஒரே தோல்வி, வேறு வழி: helpful colleague மூலம் leakage |

### Resolution: gate item count-ஐ விட நுணுக்கமாக இருக்க முடியாது

ஒரு evaluation set **resolution** கொண்டுள்ளது, size-ஆல் தீர்மானிக்கப்படுகிறது, resolution-ஐ விட நுணுக்கமான threshold என்பது threshold அல்ல — decimal point-உள்ள noise.

N items-உடன், ஒரு item 1/N-க்கு சமம். 20 items-ல், 0.90 gate-இன் passing score 18 correct, 17 fail. ஒரு flaky item result-ஐ ஐந்து points-ஆல் நகர்த்துகிறது. 200 items-ல், ஒரு item half point-க்கு சமம், அதே gate ஒரு measurement.

> **gate pass செய்ய வேண்டிய item count-லிருந்து item count-ஐ தேர்ந்தெடுக்கவும்: allowed slack-இன் ஒவ்வொரு point-க்கும் குறைந்தது 10 items, threshold items-இன் whole number-ல் இருக்கும் போது.**

2 points tolerance-உள்ள 0.90 gate-க்கு, அது தோராயமாக 200 items. குழுக்கள் பெரும்பாலும் 30-உடன் launch செய்கின்றன, பின்னர் ஒரு item regression உண்மையானதா என்று வாதிடுகின்றன — தொகுப்பு தீர்க்க முடியாத வாதம், ஏனெனில் அந்த சிறிய வித்தியாசத்தை தொகுப்பு பார்க்க முடியாது.

[BRANCH: "refusal cases சேர்க்காததால் தோல்வியடைந்த evaluation set-இன் உண்மையான உதாரணம் காட்ட முடியுமா?"]
→ விருப்பம் 2: examples

### Honestly தோல்வியடையக்கூடிய தொகுப்பை கட்டமைத்தல்

உண்மையான கேள்விகளின் uniform random sample சரியான தொடக்கப் புள்ளி, போதுமானதாக அறவே இல்லை, ஏனெனில் interesting cases construction-ஆல் அரிதானவை. தீர்வு stratified sampling: matter செய்யும் categories-ஐ வரையறுக்கவும், ஒவ்வொன்றிலும் sample செய்யவும், reporting-ல் weight செய்யவும்.

| Stratum | அது ஏன் present ஆக வேண்டும் | சாதாரண source |
|---|---|---|
| **Common intent** | traffic-இன் bulk; இங்கு தோல்வி constant cost | Production logs |
| **Boundary of scope** | system refuse செய்ய வேண்டிய இடம் | Expert construction |
| **Source conflict** | இரண்டு documents ஒத்துக்கொள்ளவில்லை, அல்லது ஒன்று stale | Document audit |
| **Thin evidence** | பதில் உள்ளது ஆனால் barely supported | Retrieval analysis |
| **Ambiguous request** | human clarifying question கேட்பார் | Expert construction |
| **Adversarial** | prompt injection, malformed input, off-policy asks | Red-team construction |
| **Multi-step** | இரண்டு அல்லது அதற்கு மேற்பட்ட sources தேவை | Expert construction |

அந்த ஏழில் நான்கு logs-லிருந்து sample செய்ய முடியாது, ஏனெனில் production அவற்றை இன்னும் உருவாக்கவில்லை — system அவற்றை refuse செய்துகொண்டிருந்தது, அல்லது யாரும் முயற்சிக்கவில்லை. **logs-லிருந்து மட்டும் கட்டமைக்கப்பட்ட evaluation set, system-இன் past-ஐ evaluated செய்கிறது, edges-ஐ அல்ல.** அதனால் eval construction ஒரு expert activity, data-extraction task அல்ல.

### Contamination pass

தொகுப்பு accept செய்யப்படுவதற்கு முன், மூன்று சோதனைகள் செய்யுங்கள், ஒவ்வொன்றும் வெவ்வேறு வழியை பிடிக்கிறது:

| சோதனை | முறை |
|---|---|
| Corpus overlap | item text-ஐ indexed corpus-க்கு எதிராக ஒப்பிடவும்; exact மற்றும் near-duplicate |
| Prompt overlap | பயன்பாட்டில் உள்ள ஒவ்வொரு prompt template-இலும் உள்ள ஒவ்வொரு example-ஐயும் எதிராக ஒப்பிடவும் |
| Historian leakage | items system built செய்யப்பட்ட பிறகு எழுதப்பட்ட summary-லிருந்து எடுக்கப்படவில்லை என்பதை உறுதி செய்யவும் |

மூன்றாவது subtle ஒன்று. items post-launch retrospective-ஐ படித்து எழுதப்பட்டால், sources கூறுவதை விட team failure-லிருந்து கற்றதை அவை encode செய்கின்றன, system ஒருமுறை தோல்வியடைந்த cases-ல் நன்றாக ஸ்கோர் செய்யும் — அது மேம்பட்டதால் அல்ல, test hindsight-உடன் எழுதப்பட்டதால்.

### Item ஒரு record, sentence அல்ல

ஒவ்வொரு item-உம் structured record, fields தொகுப்பை maintain செய்ய முடியுமா அல்லது மீண்டும் கட்டமைக்க வேண்டுமா என்பதை தீர்மானிக்கின்றன:

| Field | ஏன் |
|---|---|
| Input, user அனுப்புவது போல | Verbatim traffic difficulty-ஐ பாதுகாக்கிறது; cleaned-up questions எளிதானவை |
| Expected output அல்லது expected behaviour | "must refuse"-ஐ first-class expectation-ஆக சேர்க்கவும் |
| Grounded fact மற்றும் அதன் source location | corpus மாறும்போது item-ஐ re-verify செய்ய முடியும் |
| Stratum | per-stratum reporting மற்றும் coverage accounting சாத்தியமாக்குகிறது |
| Author மற்றும் date | provenance turnover-ஐ பாதுகாக்கிறது |
| Difficulty அல்லது confidence | தொகுப்பை extend மட்டும் அல்ல, rebalance செய்ய முடியும் |

மூன்றாவது field, தொகுப்பை survivable ஆக்கும் ஒன்று. documents மாறுகின்றன; source நகரும்போது, அதன் மீது rest செய்யும் ஒவ்வொரு item-உம் re-verified அல்லது retired செய்யப்பட வேண்டும். source anchors இல்லாத கேள்விகளின் தொகுப்பை maintain செய்ய முடியாது — argue மட்டும் செய்ய முடியும்.

### Failure-லிருந்து தொகுப்பை வளர்த்தல்

மிகவும் மதிப்புமிக்க items advance-ல் எழுதப்படுவதில்லை. அவை production-ல் கண்டறியப்பட்ட தோல்விகள், அவை definition-ஆல் traffic distribution-க்குள் மற்றும் test set-இன் imagination-க்கு வெளியே உள்ளன.

discipline ஒரு loop, owner தேவை:

| படி | Artefact |
|---|---|
| A failure reported அல்லது கண்டறியப்பட்டது | Incident அல்லது user report |
| அது reproducible item-ஆக குறைக்கப்பட்டது | New versioned item, stratum மற்றும் source anchor-உடன் |
| item ஆனது current system-க்கு எதிராக fail செய்வது உறுதி செய்யப்பட்டது | A red test, fix-க்கு முன் proven |
| fix செய்யப்பட்டது | — |
| item pass செய்வது உறுதி செய்யப்பட்டது | regression permanent ஆகிறது |

அது F1-இன் test-first discipline, capability-க்கு applied, code-க்கு அல்ல, அதே பண்பு உள்ளது: **கண்டறியப்பட்ட bug ஒருமுறை குறைந்த செலவில் மீண்டும் கண்டறிய முடியாது.** failures-லிருந்து வளராத evaluation set, system-இன் original confidence-இன் monument-ஆக decay ஆகிறது.

### ஸ்கோர் கூற முடியாதது என்ன

ஒரு metric நீங்கள் கூறும் construct-ஐ அளவிடும் போது valid. reference answer-க்கு similarity *resemblance-இன்* அளவீடு; அது *correctness-ஐ* அளவிடுகிறது என்ற கூற்று ஒரு argument தேவை, bank-இன் case-ல் argument false ஆக இருந்தது — fluent, well-sourced, stale answer correct answer-ஐ நெருக்கமாக ஒத்திருக்கிறது.

Messick-இன் framing பயனுள்ள ஒன்று: validity inference-இன் பண்பு, instrument-இன் பண்பு அல்ல. எண் valid அல்லது invalid அல்ல; அதன் காரணமாக நீங்கள் கூற அனுமதிக்கப்பட்ட sentence.

> **ஸ்கோர் உங்களுக்கு அனுமதிக்கும் sentence-ஐ எழுதுங்கள். sentence measurement-ஐ விட வலிமையானதாக இருந்தால், measurement over-read செய்யப்படுகிறது — மேலும் defect metric அல்ல, over-reading.**

நடைமுறையில், report-ல் உள்ள ஒவ்வொரு metric-உம் அதன் entitlement-ஐ சுமக்கிறது: "200 document-sourced items-ல் reference answers-க்கு 0.91 similarity" என்பது honest. "0.91 accurate" அல்ல, வித்தியாசம் மூன்று சொற்கள்.

பெரும்பாலான குழுக்கள் outcomes அளவிட முடியாது, அதனால் அவை proxy அளவிடுகின்றன. அது legitimate, proxy evidence-ஆல் outcome-உடன் இணைக்கப்பட்டால் மற்றும் connection re-checked ஆகிறது.

| Proxy | Intended construct | கவனிக்க முடியாதது |
|---|---|---|
| Reference-க்கு similarity | Correctness | நன்றாக paraphrase செய்யும் confident wrongness |
| Retrieved context-க்கு faithfulness | Grounding | context sufficient அல்லது current என்பது |
| Citation presence | Attributability | citation claim-ஐ support செய்கிறதா |
| User thumbs-up | Usefulness | user judge செய்யும் நிலையில் இருந்தாரா |
| Latency percentiles | Experience | பதில் காத்திருக்க தகுதியானதா |

ஒரு எண் business செய்ய வேண்டிய trade-ஐ collapse செய்கிறது. trade-இல் இரண்டு levers உள்ளன, அவை எதிர் திசையில் நகர்கின்றன:

| Lever | அதை உயர்த்தவும் | செலவு |
|---|---|---|
| **Coverage** — கொடுக்கப்பட்ட பதில்கள் | மேலும் பதிலளித்தல், thin evidence-ஐயும் சேர்த்து | மேலும் தவறான பதில்கள் |
| **Precision** — சரியான பதில்கள் | மேலும் refuse செய்தல், stronger evidence தேவை | human-க்கு மேலும் கேள்விகள் |

"0.87" வெளியிடுவது system அந்த curve-ல் இருக்கும் இடத்தை மறைக்கிறது, curve ஒரு business decision, engineering அல்ல. honest report அதன் மீதான ஒரு point: *18% refusal rate-இல், கொடுக்கப்பட்ட பதில்களில் 96% சரியானது, மற்றும் 18% ஒரு நாளைக்கு 40 minutes analyst time செலவு.*

அந்த sentence வாதிடலாம், விலை நிர்ணயிக்கலாம், மாற்றலாம். ஒரு accuracy figure நம்பலாம் அல்லது சந்தேகிக்கலாம்.

### Evaluation ஒரு permanent function, phase அல்ல

| Activity | Cadence | Owner |
|---|---|---|
| ஒவ்வொரு release-லும் தொகுப்பை run செய்யுங்கள் | Continuous | Engineering |
| ஒவ்வொரு failure-லிருந்தும் items சேர்க்கவும் | Per incident | Engineering, reviewed |
| changed sources-க்கு எதிராக items re-verify செய்யுங்கள் | Per corpus change | Content owner |
| traffic-க்கு எதிராக strata re-audit செய்யுங்கள் | Per quarter | Product |
| coverage/precision position re-decide செய்யுங்கள் | Per quarter, business-உடன் | Product மற்றும் commercial |

மூன்றாவது row, quietly rot ஆகும் ஒன்று. documents superseded ஆகின்றன, superseded document-ஐ anchor செய்யும் evaluation set merely stale அல்ல — actively misleading, system இப்போது correctly ignoring obsolete source-ஐ penalise செய்யலாம்.

**Test set ஒரு perishable asset.** அது maintenance cost கொண்டுள்ளது, first construction-ஐயும் upkeep-ஐயும் நிதியளிக்காத organisation, remembered எண்ணை முடிவு செய்கிறது, trusted measurement-ஐ அல்ல.

### முக்கியமான ஒன்று

> **Evaluation என்பது நீங்கள் எந்த ஆதாரத்தை accept செய்வீர்கள் என்று எழுதும் discipline — நீங்கள் பிடிக்கும் result கிடைப்பதற்கு முன்.**

bank-இன் 0.94 ஒரு lie அல்ல. அது ஒரு தொகுப்பைப் பற்றிய உண்மையான கூற்று — "good" என்பது என்ன என்று silently முடிவு செய்தது — single clean document-லிருந்து answerable questions, அதன்பிறகு ஒவ்வொரு முடிவும் அந்த முடிவை பார்க்காமல் inherited செய்தது.

corrective ஒரு சிறந்த metric அல்ல. அது ordering: intended use, பின்னர் refusal உட்பட expected behaviour, பின்னர் strata, பின்னர் items, பின்னர் metric, பின்னர் gate. **ஒவ்வொரு படியும் அடுத்த படி சார்ந்த முடிவு, ஒன்றை தவிர்ப்பது நேரத்தை சேமிப்பதில்லை — முடிவை யாரும் review செய்ய முடியாத இடத்திற்கு நகர்த்துகிறது.**

### Closing — F4.1.2 க்கு முன் என்ன சிந்திக்க வேண்டும்

மூன்று கேள்விகள்:

1. test set-ஐ உருவாக்கும் நான்கு intended-use fields என்ன, refusal stratum எது உருவாக்குகிறது?
2. ஒரு ஸ்கோருக்கு மூன்று references தேவை. அவற்றை பெயரிடுங்கள், ஒவ்வொன்றும் இல்லையென்றால் எண் என்ன ஆகும்.
3. validity instrument-இன் பண்பு அல்ல inference-இன் பண்பு ஏன்?

F4.1.2 — RAG and Agent Evaluation — க்கு முன்: இந்த தொகுப்புகள் live measurement pipeline-ஐ சந்திக்கின்றன. நான்கு dimensions, per-mode thresholds, ஒரு judge அதுவே model, ஒரு dimension அதன் gate-க்கு கீழே இருக்கும் போது மற்றவை pass என்றால் என்ன செய்வது.

---

## விருப்பம் 1: analogy

> **trigger:** "evaluation இங்கே உண்மையில் என்ன செய்கிறது? நாம் model outputs-ஐ அளவிடுகிறோம் — அது accuracy மட்டுமே அல்லவா?"
> **purpose:** driving-licence analogy-ஐ பயன்படுத்தி evaluation-ஐ விளக்கவும்.
> **duration:** ~2 min

இதை இப்படி சிந்தியுங்கள். accuracy என்பது ஒரு கார் எவ்வளவு வேகமாக பயணிக்க முடியும் என்பதை அளவிடுவது போல. ஆனால் driving licence test என்பது "எவ்வளவு வேகமாக ஓட்ட முடியும்" அல்ல — "பாதுகாப்பாக, rules-க்கு உட்பட்டு, நீங்கள் உண்மையில் சந்திக்கும் conditions-ல் ஓட்ட முடியுமா" என்பதாகும். examiner உங்கள் top speed-ஐ பற்றி கவலைப்படவில்லை. நீங்கள் stop sign-ல் நிற்கிறீர்களா, திரும்புவதற்கு முன் signal செய்கிறீர்களா, weather மோசமான போது lane-ல் இருக்கிறீர்களா என்பதில் அக்கறை.

Evaluation அதே. கேள்விகளின் தொகுப்பில் 0.94 ஸ்கோர் "candidate manoeuvres test-ல் 94% பெற்றார்" என்று கூறுவது போல — test-ல் உள்ள ஒவ்வொரு கேள்வியும் "wide, empty garage, good lighting-ல் reverse செய்யுங்கள்" என்றால், 94% rainy highway-ல் ஓட்ட முடியுமா என்பதைப் பற்றி உங்களுக்கு எதுவும் கூறவில்லை.

நான்கு fields test-இன் specification. **Actor** — test செய்யப்படுபவர் யார், எந்த standard-க்கு எதிராக. learner driver professional racer-ஐ விட வித்தியாசமாக judged செய்யப்படுகிறார். **Decision** — ஸ்கோர் எதற்காக. நான் certifying செய்கிறேனா, அல்லது வெறும் curious ஆகிறேனா? **Consequence** — candidate stop sign-ல் நிற்க தவறினால் என்ன நடக்கும். parking lot-ல் near-miss intersection-ல் near-miss அல்ல. **Boundary** — candidate refuse செய்ய வேண்டியது எது, அல்லது "எனக்குத் தெரியாது" என்று கூற வேண்டியது எது.

boundary field எல்லோரும் மறக்கும் ஒன்று. "மனோவையை செய்ய முடியுமா" என்று மட்டும் கேட்கும் driving test, "மனோவையை செய்யக்கூடாது என்பது எப்போது தெரியும்" என்பதை ஒருபோதும் சோதிக்காது. refuse செய்ய முடியும் system-க்கு refusal-ஆக சரியான output இருக்கும் items-இன் stratum தேவை — அந்த stratum இல்லையென்றால், system உண்மையில் unanswerable கேள்வியை எதிர்கொள்ளும் முதல் முறை, அது test-ல் அல்ல, user-இன் முன் கற்றுக்கொள்ளும்.

அதனால் கேள்வி "அது எவ்வளவு accurate" அல்ல. "இந்த எண்ணிலிருந்து நான் எந்த கூற்றை செய்ய அனுமதிக்கப்படுகிறேன், அந்த கூற்று business உண்மையில் தேவைப்படும் கூற்றா?" என்பதே.

---

## விருப்பம் 2: examples

> **trigger:** "refusal cases சேர்க்காததால் தோல்வியடைந்த evaluation set-இன் உண்மையான உதாரணம் காட்ட முடியுமா?"
> **purpose:** production-ல் evaluation-set தோல்விகளின் concrete உதாரணங்கள்.
> **duration:** ~2 min

refusal cases சேர்க்காததால் evaluation-set தோல்வியடைந்த மூன்று உதாரணங்கள், ஒவ்வொன்றும் என்ன கற்பிக்கிறது.

**உதாரணம் 1: missing refusal stratum.** ஒரு healthcare assistant hospital-இன் internal protocols பற்றிய கேள்விகளுக்கு பதிலளிக்க கட்டமைக்கப்பட்டது. evaluation set-ல் 300 items, protocols-லிருந்து, reference answer, similarity-ஆல் ஸ்கோர். assistant 0.92. ஒரு மாதத்திற்குள், ஒரு patient specialist sign-off தேவைப்படும் treatment பற்றி கேட்டார் — assistant superseded protocol-லிருந்து நம்பிக்கையுடன் பதிலளித்தது. தொகுப்பில் "specialist தேவை; எனக்கு பதில் சொல்ல முடியாது" என்ற சரியான பதில் இருந்த ஒரே ஒரு item-ஐ ஒருபோதும் கொண்டிருக்கவில்லை. answerable questions-லிருந்து மட்டும் கட்டமைக்கப்பட்ட தொகுப்பு system-இன் refusal behaviour evaluated செய்ய முடியாது, அந்த behaviour ஒரு பயனரால் முதல்முறையாக சோதிக்கப்படும்.

**உதாரணம் 2: contaminated set.** ஒரு financial-reporting assistant quarterly-report கேள்விகளில் evaluated. eval items-ஐ எழுதிய அதே team prompt examples-ஐயும் எழுதியது, பல items few-shot examples-ல் தோன்றின. assistant 0.89. அந்த எண் பகுதியாக examples-இன் recall-ஐ அளவிட்டது — system prompt construction-ல் பதிலை பார்த்தது. examples-ல் இல்லாத உண்மையான கேள்வி வந்தபோது, performance கடுமையாக குறைந்தது. lesson: evaluation items prompt examples-ல் அல்லது corpus-ல் தோன்றினால், ஸ்கோர் capability-ஐ விட test-இன் recall-ஐ அளவிடுகிறது.

**உதாரணம் 3: source anchors இல்லாத தொகுப்பு.** ஒரு internal policy assistant 200 items-ல் evaluated, ஒவ்வொன்றும் question மற்றும் reference answer, ஆனால் பதில் எந்த clause அல்லது document-ஐ சார்ந்தது என்ற field இல்லை. policy revised ஆனபோது, system old wording-ஐ இப்போது expect செய்த items-ல் fail ஆகத் தொடங்கியது — eval still old wording expect செய்தது. system regressed என்றால் அல்லது தொகுப்பு stale ஆனதா என்பதை யாரும் சொல்ல முடியவில்லை, source anchor re-verify செய்ய இல்லை. lesson: source anchors இல்லாத கேள்விகளின் தொகுப்பை maintain செய்ய முடியாது; argue மட்டும் செய்ய முடியும்.

மூன்றிலும் pattern: தோல்வி missing metric அல்லது bad model அல்ல. intended use-க்கு எதிராக வடிவமைக்கப்படாத தொகுப்பு — அது எளிதாக அளவிட முடிந்ததை அளவிட்டது, business risk இருந்த இடத்தில் gap உள்ளது என்பதைக் கண்டறிந்தது.

---

## branching points இன் சுருக்கம்

| # | trigger text | main script-இல் இடம் | விருப்பம் |
|---|---|---|---|
| 1 | "evaluation இங்கே உண்மையில் என்ன செய்கிறது? நாம் model outputs-ஐ அளவிடுகிறோம் — அது accuracy மட்டுமே அல்லவா?" | Opening-க்குப் பிறகு — "Intended use என்பது test-இன் specification" க்கு முன் | விருப்பம் 1: analogy |
| 2 | "refusal cases சேர்க்காததால் தோல்வியடைந்த evaluation set-இன் உண்மையான உதாரணம் காட்ட முடியுமா?" | "failure-லிருந்து தொகுப்பை வளர்த்தல்" க்குப் பிறகு — "ஸ்கோர் கூற முடியாதது என்ன" க்கு முன் | விருப்பம் 2: examples |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | முதல் draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
