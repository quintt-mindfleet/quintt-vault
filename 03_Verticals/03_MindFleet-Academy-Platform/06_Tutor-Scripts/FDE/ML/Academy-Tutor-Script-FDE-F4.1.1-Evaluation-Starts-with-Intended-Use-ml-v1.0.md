---
title: FDE-F4.1.1 — Evaluation Starts with Intended Use — ஆசிரியர் ஸ்கிரிப்ட் (தமிழ்) (Malayalam)
lesson_id: FDE-F4.1.1
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 1
language: ml
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 8, Lesson 1
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.1.1_Evaluation-Starts-with-Intended-Use.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)
---


# ஆசிரியர் ஸ்கிரிப்ட் — F D E-F4.1.1: intended use-ஐ தொடங்கும் evaluation (Malayalam)

> **ഈ ஸ்கிரிப்ட் എന്ത് செய்கிறது:** F D E Programme, Strand F4, Unit 8, Lesson 1 — intended use-നെ தொடங்கும் evaluation கற்பிக்கிறது. ஒரு மாணவருடன் உரையாடும் ஆசிரியர் நடையில். விளக்கம், தொடர்பு, கோட் உதாரணங்கள் மூலம் ഈ பொருளை உண்மையில் உணர வைக்கிறது.
>
> **பயன்பாடு:** പ്രധാന ஸ்கிரிப்ட்தான் முதல் கற்பித்தல். விருப்ப ஸ்கிரிப்ட்கள் branching points-இல் மாணவருக்கு வேறு கோணம் தேவைப்படும்போது செயல்படுத்தப்படும். கோட் உதாரணங்கள் அனைத்து மொழி பதிப்புகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## പ്രധാന ஸ்கிரிப்ட்

### തുടക്കം — 0.94 மற்றும் பயனற்றது

ஒரு குழு ஒரு document assistant-നെ ஒரு வங்கியின் credit department-க்கு வழங்குகிறது. தொடங்குவதற்கு முன் அவர்கள் ஒரு evaluation செய்கிறார்கள்: 200 question-answer pairs, department-இன் policy manual-லிருந்து எடுக்கப்பட்டு, கைமுறையாக ശരിபார்க்கப்பட்டவை. assistant exact-match-ல் 0.94, similarity metric-ல் 0.91 பெறுகிறது. தொடக்கம் அங்கீகரிக்கப்படுகிறது.

முதல் வாரத்தில், ஒரு credit officer ஒரு particular restructuring specific treatment-க்கு தகுதியானதா എൻ്റെறு கேட்கிறார். assistant நம்பிக்கையுடன் பதிலளிக்கிறது, அது கண்டறிந்த paragraph-നെ மேற்கோள் காட்டுகிறது — ആ paragraph பொருந்தக்പോലുംியது, ஆனால் department இரண்டு காலாண்டுகளுக்கு முன்பு வெளியிட்ட ஒரு circular-ஆல் superseded செய்யப்பட்டது, manual-ல் இணைக்கப்படவில்லை.

evaluator தவறாக ഏത്வும் செய்யவில்லை. ആ 200 பொருட்களும் യഥാർത്ഥ ചോദ്യംகள், യഥാർത്ഥ document-லிருந்து எடுக்கப்பட்டவை, கைமுறையாக ശരിபார்க்கப்பட்டவை. அவை அனைத்தும் assistant-க்கு வழங்கப்பட்ட text-லிருந்து பதிலளிக்க முடியும். தொகுப்பு உள்ளே முழுமையாக ശരിயானது, ஆனால் business உண்மையில் கவலைப்படும் ஒரே ചോദ്യംயை அது கேட்கவில்லை: **பதில் source-ல் கூறாத ஒன்றைச் சார்ந்திருந்தால் എന്ത് நடக்கும்?**

ആ test set-இன் மூன்று பண்புகள் പരാജയംயை தவிர்க்க முடியாததாக ஆக்கின, அவற்றில் ഏത്வும் ஒரு coding defect അല്ല:

| தொகுப்பின் பண்பு | அது എന്ത് உறுதிப்படுத்தியது |
|---|---|
| ஒரே document-லிருந்து கட்டமைக்கப்பட்டது | இரண்டாவது source தேவைப்படும் ഏത്வும் வெளியே இருந்தது, source conflict சோதிக்கப்படவில்லை |
| சுத்தமான, பதிலளிக்கக்പോലുംிய ചോദ്യംகளிலிருந்து கட்டமைக்கப்பட்டது | "corpus-லிருந்து பதிலளிக்க முடியும்" എൻ്റെபது inclusion-இன் முன்நிபந்தனை, abstention சோதிக்கப்படவில்லை |
| reference answer-க்கு similarity-ஆல் மதிப்பிடப்பட்டது | reference-നെ ஒத்த நம்பிக்கையான தவறான பதில் நன்றாக ஸ்கோர் ചെയ്യാൻும், confidence under uncertainty சோதிக்கப்படவில்லை |

0.94 എൻ്റെற ஸ்கோர் துல்லியமானது. அது தவறான விஷயத்தை துல்லியமாக அளவிட்டது, അത്வே evaluation-இன் சாதாரண தோல்வி முறை, அதை அதே வகையான மேலும் பொருட்களால் ശരിചെയ്യാൻ முடியாது. அதே document-லிருந்து இரண்டாயிரம் ചോദ്യംகள் இன்னும் நெருக்கமான 0.94-നെ கொடுத்திருக்கும்.

അത്தான் chapter: **test set എൻ്റെபது system எதற்காக എൻ്റെற கூற்று, ആ கூற்று வேண்டுமென்றே செய்யப்படவில்லை എൻ്റെறால், உதாரணங்களை தொகுத்தவர் அதை செய்கிறார்.**

[BRANCH: "evaluation இங்கே உண்மையில் എന്ത് செய்கிறது? நாம் model outputs-നെ அளவிடுகிறோம் — அது accuracy மட்டுமே அல்லவா?"]
→ விருப்பம் 1: analogy

### Intended use എൻ്റെபது test-இன் specification

ஒரு evaluation set-നെ feature list-லிருந்து வடிவமைக்க முடியாது. அது intended use-லிருந்து வடிவமைக்கப்படுகிறது, intended use ஒரு shape கொண்டது:

| Field | அது பதிலளிக்கும் கேள்வி | test set-ல் அது എന്ത് സൃഷ്ടിക്കാൻுகிறது |
|---|---|---|
| **Actor** | யார் பயன்படுத்துகிறார், എന്ത് expertise-யுடன் | മറുപടിகள் ഏത് அளவில் ശരിயாக இருக்க வேண்டும் |
| **Decision** | അതിൻ്റെபிறகு அவர்கள் എന്ത് வித்தியாசமாக செய்கிறார்கள் | ഏത് പിശക്கள் consequence மற்றும் எது cosmetic |
| **Consequence** | அது தவறாக இருந்தால் എന്ത് நடக்கும் | metric பிரதிபலிக்க வேண்டிய error asymmetry |
| **Boundary** | அது எதை refuse, defer அல்லது escalate ചെയ്യാൻ வேண்டும் | abstention stratum, natural sample ഏത്வும் வழங்காது |

ഞാൻகாவது field, evaluation-നെ benchmark-லிருந்து பிரிக்கும் ஒன்று. യഥാർത്ഥ பயன்பாடு refuse ചെയ്യാൻ வேண்டிய ചോദ്യംகளை സൃഷ്ടിക്കാൻுகிறது — out of scope, sources-லிருந்து பதிலளிக்க முடியாதவை, system-க்கு authorisation இல்லாத judgement தேவைப்படும். "நாம் பதிலளிக்க முடிந்த ചോദ്യംகள்"-லிருந்து எடுக்கப்பட்ட test set-ல் அவை ஒன்றும் இல்லை, அதனால் professional context-ல் மிகவும் முக்கியமான പരാജയംயை அது கண்டறிய முடியாது: **refusal தேவைப்பட்ட இடத்தில் fluent பதில்.**

> **refuse ചെയ്യാൻ முடியும் ஒவ்வொரு system-ലേക്ക്ம் refusal ആയി ശരിயான output இருக்கும் items-இன் stratum தேவை. தொகுப்பில் அத்தகைய stratum ഇല്ലயென்றால், system-இன் refusal behaviour evaluated செய்யப்படவில்லை, அது ஒரு பயனரால் ആദ്യமுறையாக சோதிக்கப்படும்.**

### ஒரு ஸ்கோருக்கு தேவையான மூன்று ஒப்பீடுகள்

தனியாக உள்ள எண் ஆதாரம் അല്ല. "0.91" എൻ്റെறு ഏത്வும் குறிப்பிடப்படாது, மூன்று references-க்கு எதிராக அமைக்கப்படும் வரை:

| Reference | கேள்வி | அது ഇല്ലயென்றால், எண் |
|---|---|---|
| **Baseline** | எதை விட சிறந்தது? | Uninterpretable — lookup table, அல்லது previous version, அல்லது human, அல்லது ഏത്வும் |
| **Population** | ഏത് inputs-ல்? | Unscalable — traffic-നെ ஒத்திராத sample-ல் ஸ்கோர் |
| **Error-இன் cost** | ഏത് திசையில் தவறு? | Misleading — asymmetric problem-ல் symmetric metric |

இரண்டாவது row, evaluation projects பல quietly പരാജയംயடையும் இடம். தொகுப்பு documents-லிருந்து பயன்பாட்டிலிருந்து അല്ല தொகுக்கப்படுகிறது, அதனால் அது users-இன் ചോദ്യംகளை விட corpus-இன் structure-നെ பிரதிபலிக்கிறது. ஒரு system corpus-ல் 0.95 ஸ்கோர் செய்யலாம், traffic-ல் mediocre ஆக இருக்கலாம், இரண்டு எண்களும் உண்மையானவை.

மூன்றாவது row design முடிவு. credit, insurance, compliance work-ல் இரண்டு error directions ஒப்பிடக்പോലുംியவை അല്ല: நடவடிக்கை எடுக்கப்பட்ட ஒரு false statement, unnecessary referral-നെ விட அதிக செலவு கொடுக்கலாம். ஒரு accuracy figure அவற்றை average செய்கிறது, அது அவற்றை சமமாக விலை நிர்ணயித்ததாக கூறுவதற்கு மற்றொரு வழி — யாரும் ചെയ്യാൻாத ஒரு முடிவு.

### metric hierarchy

மூன்று tiers, system மூன்றும் தேவை:

| Tier | அது എന്ത് அளவிடுகிறது | பலம் | பலவீனம் |
|---|---|---|---|
| **Task metric** | output specification-നെ பூர்த்தி செய்ததா | Cheap, automatable, stable | form-നെ substance-നെ விட பரிசளிக்கிறது |
| **Error-class metric** | പരാജയംகளில், ഏത് வகை | Actionable; അടുത്ത fix-നെ இயக்குகிறது | labelled taxonomy தேவை |
| **Outcome metric** | decision மேம்படுத்தப்பட்டதா | business கவலைப்படும் ஒன்று | மெதுவானது, செலவுமிக்கது, பெரும்பாலும் கிடைக்காது |

நடுவிலான tier, evaluation work உண்மையில் பயனளிக்கும் இடம். "0.78" എൻ്റെறு செய்வதற்கு ഏത്வும் கூறவில்லை. "22 failures-ல், 14 source-staleness, 5 wrong-scope refusals, 3 formatting" അടുത്തு എന്ത് ശരിசெய்வது, ശരിசெய்த பிறகு എന്ത് எண்கள் എൻ്റെபதை ശരിயாகக் கூறுகிறது.

### eval asset ஒரு artefact, script അല്ല

ஒரு evaluation set controlled document-இன் அனைத்து பண்புகளையும் கொண்டுள்ளது: versioned, provenance recorded, distribution known, access restricted. இரண்டு காரணங்கள், இரண்டும் பேச்சுவார்த்தைக்கு அப்பாற்பட்டவை:

**Contamination.** evaluation items prompt examples, few-shot set, அல்லது system retrieve ചെയ്യാൻும் corpus-ல் தோன்றினால், ஸ்கோர் capability-നെ விட test-இன் recall-നെ அளவிடுகிறது. இது hypothetical അല്ല; அதே engineer உதாரணங்களையும் items-ஐயும் எழுதும்போது default outcome ഇത്தான்.

**Stationarity.** தொகுப்பு வேண்டுமென்றே மாற வேண்டும், ஸ்கோர் மாற்றம் system மாற்றத்தை குறிக்கட்டும். items എപ്പോൾம் ad hoc ആയി சேர்க்கப்பட்டால், metric-இன் history quality-இன் குறிப்பு അല്ല, தொகுப்பு வளர்ச்சியின் குறிப்பு.

| விதி | ஏன் |
|---|---|
| retrievable corpus-ல் eval items சேமிக்க வேண்டாம் | ഇല്ലயென்றால் retrieval answer key-നെ திருப்புகிறது |
| prompt examples ആയി eval items பயன்படுத்த வேண்டாம் | ഇല്ലயென்றால் examples test-നെ கற்பிக்கின்றன |
| தொகுப்பை version ചെയ്യാൻுங்கள்; reason-உடன் additions-നെ record ചെയ്യാൻுங்கள் | ഇല്ലயென்றால் metric-இன் trend பொருளற்றது |
| தொகுப்பின் read access-നെ restrict ചെയ്യാൻுங்கள் | ஒரே தோல்வி, வேறு வழி: helpful colleague மூலம் leakage |

### Resolution: gate item count-നെ விட நுணுக்கமாக இருக்க முடியாது

ஒரு evaluation set **resolution** கொண்டுள்ளது, size-ஆல் தீர்மானிக்கப்படுகிறது, resolution-നെ விட நுணுக்கமான threshold എൻ്റെபது threshold അല്ല — decimal point-உள்ள noise.

N items-உடன், ஒரு item 1/N-க்கு சமம். 20 items-ல், 0.90 gate-இன் passing score 18 correct, 17 fail. ஒரு flaky item result-നെ ஐந்து points-ஆல் நகர்த்துகிறது. 200 items-ல், ஒரு item half point-க்கு சமம், அதே gate ஒரு measurement.

> **gate pass ചെയ്യാൻ வேண்டிய item count-லிருந்து item count-നെ தேர்ந்தெடுக்கவும்: allowed slack-இன் ஒவ்வொரு point-ലേക്ക്ம் குறைந்தது 10 items, threshold items-இன் whole number-ல் இருக்கும் போது.**

2 points tolerance-உள்ள 0.90 gate-க்கு, அது தோராயமாக 200 items. குழுக்கள் பெரும்பாலும் 30-உடன் launch ചെയ്യുന്നു, பின்னர் ஒரு item regression உண்மையானதா എൻ്റെறு வாதிடுகின்றன — தொகுப்பு தீர்க்க முடியாத வாதம், ஏனெனில் ആ சிறிய வித்தியாசத்தை தொகுப்பு பார்க்க முடியாது.

[BRANCH: "refusal cases சேர்க்காததால் പരാജയംயடைந்த evaluation set-இன் യഥാർത്ഥ உதாரணம் காட்ட முடியுமா?"]
→ விருப்பம் 2: examples

### Honestly പരാജയംயடையக்പോലുംிய தொகுப்பை கட்டமைத்தல்

യഥാർത്ഥ ചോദ്യംகளின் uniform random sample ശരിயான தொடக்கப் புள்ளி, போதுமானதாக அறவே இல்லை, ஏனெனில் interesting cases construction-ஆல் அரிதானவை. தீர்வு stratified sampling: matter ചെയ്യാൻும் categories-നെ வரையறுக்கவும், ஒவ்வொன்றிலும் sample செய்யவும், reporting-ல் weight செய்யவும்.

| Stratum | அது ஏன் present ஆக வேண்டும் | சாதாரண source |
|---|---|---|
| **Common intent** | traffic-இன் bulk; இங்கு தோல்வி constant cost | Production logs |
| **Boundary of scope** | system refuse ചെയ്യാൻ வேண்டிய இடம் | Expert construction |
| **Source conflict** | இரண்டு documents ஒத்துக்கொள்ளவில்லை, அல்லது ஒன்று stale | Document audit |
| **Thin evidence** | பதில் உள்ளது ஆனால் barely supported | Retrieval analysis |
| **Ambiguous request** | human clarifying question கேட்பார் | Expert construction |
| **Adversarial** | prompt injection, malformed input, off-policy asks | Red-team construction |
| **Multi-step** | இரண்டு அல்லது அதற்கு மேற்பட்ட sources தேவை | Expert construction |

ആ ஏழில் ഞാൻகு logs-லிருந்து sample ചെയ്യാൻ முடியாது, ஏனெனில் production அவற்றை இன்னும் உருவாக்கவில்லை — system அவற்றை refuse செய்துகொண்டிருந்தது, அல்லது யாரும் முயற்சிக்கவில்லை. **logs-லிருந்து மட்டும் கட்டமைக்கப்பட்ட evaluation set, system-இன் past-നെ evaluated செய்கிறது, edges-നെ അല്ല.** அதனால் eval construction ஒரு expert activity, data-extraction task അല്ല.

### Contamination pass

தொகுப்பு accept செய்யப்படுவதற்கு முன், மூன்று சோதனைகள் ചെയ്യാൻுங்கள், ஒவ்வொன்றும் வெவ்வேறு வழியை பிடிக்கிறது:

| சோதனை | முறை |
|---|---|
| Corpus overlap | item text-നെ indexed corpus-க்கு எதிராக ஒப்பிடவும்; exact மற்றும் near-duplicate |
| Prompt overlap | பயன்பாட்டில் உள்ள ஒவ்வொரு prompt template-இலும் உள்ள ஒவ்வொரு example-ஐயும் எதிராக ஒப்பிடவும் |
| Historian leakage | items system built செய்யப்பட்ட பிறகு எழுதப்பட்ட summary-லிருந்து எடுக்கப்படவில்லை എൻ്റെபதை உறுதி செய்யவும் |

மூன்றாவது subtle ஒன்று. items post-launch retrospective-നെ படித்து எழுதப்பட்டால், sources கூறுவதை விட team failure-லிருந்து கற்றதை அவை encode ചെയ്യുന്നു, system ஒருமுறை പരാജയംயடைந்த cases-ல் நன்றாக ஸ்கோர் ചെയ്യാൻும் — அது மேம்பட்டதால் അല്ല, test hindsight-உடன் எழுதப்பட்டதால்.

### Item ஒரு record, sentence അല്ല

ஒவ்வொரு item-உம் structured record, fields தொகுப்பை maintain ചെയ്യാൻ முடியுமா அல்லது மீண்டும் கட்டமைக்க வேண்டுமா എൻ്റെபதை தீர்மானிக்கின்றன:

| Field | ஏன் |
|---|---|
| Input, user அனுப்புவது போல | Verbatim traffic difficulty-നെ பாதுகாக்கிறது; cleaned-up questions எளிதானவை |
| Expected output அல்லது expected behaviour | "must refuse"-ஐ first-class expectation ആയി சேர்க்கவும் |
| Grounded fact மற்றும் அதன் source location | corpus மாறும்போது item-നെ re-verify ചെയ്യാൻ முடியும் |
| Stratum | per-stratum reporting மற்றும் coverage accounting சாத்தியமாக்குகிறது |
| Author மற்றும் date | provenance turnover-നെ பாதுகாக்கிறது |
| Difficulty அல்லது confidence | தொகுப்பை extend மட்டும் അല്ല, rebalance ചെയ്യാൻ முடியும் |

மூன்றாவது field, தொகுப்பை survivable ஆக்கும் ஒன்று. documents மாறுகின்றன; source நகரும்போது, அதன் மீது rest ചെയ്യാൻும் ஒவ்வொரு item-உம் re-verified அல்லது retired செய்யப்பட வேண்டும். source anchors இல்லாத ചോദ്യംகளின் தொகுப்பை maintain ചെയ്യാൻ முடியாது — argue மட்டும் ചെയ്യാൻ முடியும்.

### Failure-லிருந்து தொகுப்பை வளர்த்தல்

மிகவும் மதிப்புமிக்க items advance-ல் எழுதப்படுவதில்லை. அவை production-ல் கண்டறியப்பட்ட പരാജയംகள், அவை definition-ஆல் traffic distribution-ലേക്ക്ள் மற்றும் test set-இன் imagination-க்கு வெளியே ഉണ്ട്.

discipline ஒரு loop, owner தேவை:

| படி | Artefact |
|---|---|
| A failure reported அல்லது கண்டறியப்பட்டது | Incident அல்லது user report |
| அது reproducible item ആയി குறைக்கப்பட்டது | New versioned item, stratum மற்றும் source anchor-உடன் |
| item ஆனது current system-க்கு எதிராக fail செய்வது உறுதி செய்யப்பட்டது | A red test, fix-க்கு முன் proven |
| fix செய்யப்பட்டது | — |
| item pass செய்வது உறுதி செய்யப்பட்டது | regression permanent ஆகிறது |

அது F1-இன் test-first discipline, capability-க்கு applied, code-க்கு അല്ല, அதே பண்பு உள்ளது: **கண்டறியப்பட்ட bug ஒருமுறை குறைந்த செலவில் மீண்டும் கண்டறிய முடியாது.** failures-லிருந்து வளராத evaluation set, system-இன் original confidence-இன் monument ആയി decay ஆகிறது.

### ஸ்கோர் கூற முடியாதது എന്ത്

ஒரு metric நீங்கள் கூறும் construct-നെ அளவிடும் போது valid. reference answer-க்கு similarity *resemblance-இன்* அளவீடு; அது *correctness-നെ* அளவிடுகிறது എൻ്റെற கூற்று ஒரு argument தேவை, bank-இன் case-ல் argument false ஆக இருந்தது — fluent, well-sourced, stale answer correct answer-നെ நெருக்கமாக ஒத்திருக்கிறது.

Messick-இன் framing பயனுள்ள ஒன்று: validity inference-இன் பண்பு, instrument-இன் பண்பு അല്ല. எண் valid அல்லது invalid അല്ല; அதன் காரணமாக நீங்கள் கூற அனுமதிக்கப்பட்ட sentence.

> **ஸ்கோர் உங்களுக்கு அனுமதிக்கும் sentence-നെ எழுதுங்கள். sentence measurement-നെ விட வலிமையானதாக இருந்தால், measurement over-read செய்யப்படுகிறது — மேலும் defect metric അല്ല, over-reading.**

நடைமுறையில், report-ல் உள்ள ஒவ்வொரு metric-உம் அதன் entitlement-നെ சுமக்கிறது: "200 document-sourced items-ல் reference answers-க்கு 0.91 similarity" എൻ്റെபது honest. "0.91 accurate" അല്ല, வித்தியாசம் மூன்று சொற்கள்.

பெரும்பாலான குழுக்கள் outcomes அளவிட முடியாது, அதனால் அவை proxy அளவிடுகின்றன. அது legitimate, proxy evidence-ஆல் outcome-உடன் இணைக்கப்பட்டால் மற்றும் connection re-checked ஆகிறது.

| Proxy | Intended construct | கவனிக்க முடியாதது |
|---|---|---|
| Reference-க்கு similarity | Correctness | நன்றாக paraphrase ചെയ്യാൻும் confident wrongness |
| Retrieved context-க்கு faithfulness | Grounding | context sufficient அல்லது current എൻ്റെபது |
| Citation presence | Attributability | citation claim-നെ support செய்கிறதா |
| User thumbs-up | Usefulness | user judge ചെയ്യാൻும் ഘട്ടംயில் இருந்தாரா |
| Latency percentiles | Experience | பதில் காத்திருக்க தகுதியானதா |

ஒரு எண் business ചെയ്യാൻ வேண்டிய trade-നെ collapse செய்கிறது. trade-இல் இரண்டு levers ഉണ്ട്, அவை எதிர் திசையில் நகர்கின்றன:

| Lever | அதை உயர்த்தவும் | செலவு |
|---|---|---|
| **Coverage** — கொடுக்கப்பட்ட മറുപടിகள் | மேலும் பதிலளித்தல், thin evidence-ஐயும் சேர்த்து | மேலும் தவறான മറുപടിகள் |
| **Precision** — ശരിயான മറുപടിகள் | மேலும் refuse செய்தல், stronger evidence தேவை | human-க்கு மேலும் ചോദ്യംகள் |

"0.87" வெளியிடுவது system ആ curve-ல் இருக்கும் இடத்தை மறைக்கிறது, curve ஒரு business decision, engineering അല്ല. honest report அதன் மீதான ஒரு point: *18% refusal rate-இல், கொடுக்கப்பட்ட മറുപടിகளில் 96% ശരിயானது, மற்றும் 18% ஒரு நாளைக்கு 40 minutes analyst time செலவு.*

ആ sentence வாதிடலாம், விலை நிர்ணயிக்கலாம், மாற்றலாம். ஒரு accuracy figure நம்பலாம் அல்லது சந்தேகிக்கலாம்.

### Evaluation ஒரு permanent function, phase അല്ല

| Activity | Cadence | Owner |
|---|---|---|
| ஒவ்வொரு release-லும் தொகுப்பை run ചെയ്യാൻுங்கள் | Continuous | Engineering |
| ஒவ்வொரு failure-லிருந்தும் items சேர்க்கவும் | Per incident | Engineering, reviewed |
| changed sources-க்கு எதிராக items re-verify ചെയ്യാൻுங்கள் | Per corpus change | Content owner |
| traffic-க்கு எதிராக strata re-audit ചെയ്യാൻுங்கள் | Per quarter | Product |
| coverage/precision position re-decide ചെയ്യാൻுங்கள் | Per quarter, business-உடன் | Product மற்றும் commercial |

மூன்றாவது row, quietly rot ஆகும் ஒன்று. documents superseded ஆகின்றன, superseded document-നെ anchor ചെയ്യാൻும் evaluation set merely stale അല്ല — actively misleading, system இப்போது correctly ignoring obsolete source-നെ penalise செய்யலாம்.

**Test set ஒரு perishable asset.** அது maintenance cost கொண்டுள்ளது, first construction-ஐயும் upkeep-ஐயும் நிதியளிக்காத organisation, remembered எண்ணை முடிவு செய்கிறது, trusted measurement-നെ അല്ല.

### முக்கியமான ஒன்று

> **Evaluation എൻ്റെபது நீங்கள் ഏത് ஆதாரத்தை accept செய்வீர்கள் എൻ്റെறு எழுதும் discipline — நீங்கள் பிடிக்கும் result கிடைப்பதற்கு முன்.**

bank-இன் 0.94 ஒரு lie അല്ല. அது ஒரு தொகுப்பைப் பற்றிய യഥാർത്ഥ கூற்று — "good" എൻ്റെபது എന്ത് എൻ്റെறு silently முடிவு செய்தது — single clean document-லிருந்து answerable questions, അതിൻ്റെபிறகு ஒவ்வொரு ഉപസംഹാരംம் ആ முடிவை பார்க்காமல் inherited செய்தது.

corrective ஒரு சிறந்த metric അല്ല. அது ordering: intended use, பின்னர் refusal உட்பட expected behaviour, பின்னர் strata, பின்னர் items, பின்னர் metric, பின்னர் gate. **ஒவ்வொரு படியும் അടുത്ത படி சார்ந்த முடிவு, ஒன்றை தவிர்ப்பது நேரத்தை சேமிப்മറുപടിலை — முடிவை யாரும் review ചെയ്യാൻ முடியாத இடத்திற்கு நகர்த்துகிறது.**

### Closing — F4.1.2 க்கு முன் എന്ത് சிந்திக்க வேண்டும்

மூன்று ചോദ്യംகள்:

1. test set-നെ സൃഷ്ടിക്കാൻும் ഞാൻகு intended-use fields എന്ത്, refusal stratum எது സൃഷ്ടിക്കാൻுகிறது?
2. ஒரு ஸ்கோருக்கு மூன்று references தேவை. அவற்றை பெயரிடுங்கள், ஒவ்வொன்றும் ഇല്ലயென்றால் எண் എന്ത് ஆகும்.
3. validity instrument-இன் பண்பு അല്ല inference-இன் பண்பு ஏன்?

F4.1.2 — RAG and Agent Evaluation — க்கு முன்: ഈ தொகுப்புகள் live measurement pipeline-നെ சந்திக்கின்றன. ഞാൻகு dimensions, per-mode thresholds, ஒரு judge അത്வே model, ஒரு dimension அதன் gate-க்கு கீழே இருக்கும் போது மற்றவை pass എൻ്റെறால் എന്ത് செய்வது.

---

## விருப்பம் 1: analogy

> **trigger:** "evaluation இங்கே உண்மையில் എന്ത് செய்கிறது? நாம் model outputs-നെ அளவிடுகிறோம் — அது accuracy மட்டுமே அல்லவா?"
> **purpose:** driving-licence analogy-നെ பயன்படுத்தி evaluation-നെ விளக்கவும்.
> **duration:** ~2 min

இதை இப்படி சிந்தியுங்கள். accuracy എൻ്റെபது ஒரு கார் எவ்வளவு வேகமாக பயணிக்க முடியும் എൻ്റെபதை அளவிடுவது போல. ஆனால் driving licence test എൻ്റെபது "எவ்வளவு வேகமாக ஓட்ட முடியும்" അല്ല — "பாதுகாப்பாக, rules-க்கு உட்பட்டு, நீங்கள் உண்மையில் சந்திக்கும் conditions-ல் ஓட்ட முடியுமா" എൻ്റെபதாகும். examiner உங்கள் top speed-നെ பற்றி கவலைப்படவில்லை. நீங்கள் stop sign-ல் நிற்கிறீர்களா, திரும்புவதற்கு முன் signal செய்கிறீர்களா, weather மோசமான போது lane-ல் இருக்கிறீர்களா എൻ്റെபதில் அக்கறை.

Evaluation அதே. ചോദ്യംகளின் தொகுப்பில் 0.94 ஸ்கோர் "candidate manoeuvres test-ல் 94% பெற்றார்" എൻ്റെறு கூறுவது போல — test-ல் உள்ள ஒவ்வொரு ചോദ്യംயும் "wide, empty garage, good lighting-ல் reverse ചെയ്യാൻுங்கள்" എൻ്റെறால், 94% rainy highway-ல் ஓட்ட முடியுமா എന്നതിനെப் பற்றி உங்களுக்கு ഏത്வும் கூறவில்லை.

ഞാൻகு fields test-இன் specification. **Actor** — test செய்யப்படுபவர் யார், ഏത് standard-க்கு எதிராக. learner driver professional racer-നെ விட வித்தியாசமாக judged செய்யப்படுகிறார். **Decision** — ஸ்கோர் எதற்காக. நான் certifying செய்கிறேனா, அல்லது வெறும் curious ஆகிறேனா? **Consequence** — candidate stop sign-ல் நிற்க தவறினால் എന്ത് நடக்கும். parking lot-ல் near-miss intersection-ல் near-miss അല്ല. **Boundary** — candidate refuse ചെയ്യാൻ வேண்டியது எது, அல்லது "எனக்குத் தெரியாது" എൻ്റെறு கூற வேண்டியது எது.

boundary field எல்லோரும் மறக்கும் ஒன்று. "மனோவையை ചെയ്യാൻ முடியுமா" എൻ്റെறு மட்டும் கேட்கும் driving test, "மனோவையை செய்யக்പോലുംாது എൻ്റെபது எப்போது தெரியும்" എൻ്റെபதை ஒருபோதும் சோதிக்காது. refuse ചെയ്യാൻ முடியும் system-க்கு refusal ആയി ശരിயான output இருக்கும் items-இன் stratum தேவை — ആ stratum ഇല്ലயென்றால், system உண்மையில் unanswerable ചോദ്യംயை எதிர்கொள்ளும் முதல் முறை, அது test-ல் അല്ല, user-இன் முன் கற்றுக்கொள்ளும்.

அதனால் கேள்வி "அது எவ்வளவு accurate" അല്ല. "ഈ எண்ணிலிருந்து நான் ഏത് கூற்றை ചെയ്യാൻ அனுமதிக்கப்படுகிறேன், ആ கூற்று business உண்மையில் தேவைப்படும் கூற்றா?" എൻ്റെபதே.

---

## விருப்பம் 2: examples

> **trigger:** "refusal cases சேர்க்காததால் പരാജയംயடைந்த evaluation set-இன் യഥാർത്ഥ உதாரணம் காட்ட முடியுமா?"
> **purpose:** production-ல் evaluation-set പരാജയംகளின் concrete உதாரணங்கள்.
> **duration:** ~2 min

refusal cases சேர்க்காததால் evaluation-set പരാജയംயடைந்த மூன்று உதாரணங்கள், ஒவ்வொன்றும் എന്ത് கற்பிக்கிறது.

**உதாரணம் 1: missing refusal stratum.** ஒரு healthcare assistant hospital-இன் internal protocols பற்றிய ചോദ്യംகளுக்கு பதிலளிக்க கட்டமைக்கப்பட்டது. evaluation set-ல் 300 items, protocols-லிருந்து, reference answer, similarity-ஆல் ஸ்கோர். assistant 0.92. ஒரு மாதத்திற்குள், ஒரு patient specialist sign-off தேவைப்படும் treatment பற்றி கேட்டார் — assistant superseded protocol-லிருந்து நம்பிக்கையுடன் பதிலளித்தது. தொகுப்பில் "specialist தேவை; எனக்கு பதில் சொல்ல முடியாது" എൻ്റെற ശരിயான பதில் இருந்த ஒரே ஒரு item-നെ ஒருபோதும் கொண்டிருக்கவில்லை. answerable questions-லிருந்து மட்டும் கட்டமைக்கப்பட்ட தொகுப்பு system-இன் refusal behaviour evaluated ചെയ്യാൻ முடியாது, ആ behaviour ஒரு பயனரால் ആദ്യமுறையாக சோதிக்கப்படும்.

**உதாரணம் 2: contaminated set.** ஒரு financial-reporting assistant quarterly-report ചോദ്യംகளில் evaluated. eval items-നെ எழுதிய அதே team prompt examples-ஐயும் எழுதியது, பல items few-shot examples-ல் தோன்றின. assistant 0.89. ആ எண் பகுதியாக examples-இன் recall-നെ அளவிட்டது — system prompt construction-ல் பதிலை பார்த்தது. examples-ல் இல்லாத യഥാർത്ഥ கேள்வி வந்தபோது, performance கடுமையாக குறைந்தது. lesson: evaluation items prompt examples-ல் அல்லது corpus-ல் தோன்றினால், ஸ்கோர் capability-നെ விட test-இன் recall-നെ அளவிடுகிறது.

**உதாரணம் 3: source anchors இல்லாத தொகுப்பு.** ஒரு internal policy assistant 200 items-ல் evaluated, ஒவ்வொன்றும் question மற்றும் reference answer, ஆனால் பதில் ഏത് clause அல்லது document-നെ சார்ந்தது എൻ്റെற field இல்லை. policy revised ஆனபோது, system old wording-നെ இப்போது expect செய்த items-ல் fail ஆகத் தொடங்கியது — eval still old wording expect செய்தது. system regressed എൻ്റെறால் அல்லது தொகுப்பு stale ஆனதா എൻ്റെபதை யாரும் சொல்ல முடியவில்லை, source anchor re-verify ചെയ്യാൻ இல்லை. lesson: source anchors இல்லாத ചോദ്യംகளின் தொகுப்பை maintain ചെയ്യാൻ முடியாது; argue மட்டும் ചെയ്യാൻ முடியும்.

மூன்றிலும் pattern: தோல்வி missing metric அல்லது bad model അല്ല. intended use-க்கு எதிராக வடிவமைக்கப்படாத தொகுப்பு — அது எளிதாக அளவிட முடிந்ததை அளவிட்டது, business risk இருந்த இடத்தில் gap உள்ளது എന്നതിനെக் கண்டறிந்தது.

---

## branching points இன் சுருக்கம்

| # | trigger text | main script-இல் இடம் | விருப்பம் |
|---|---|---|---|
| 1 | "evaluation இங்கே உண்மையில் എന്ത് செய்கிறது? நாம் model outputs-നെ அளவிடுகிறோம் — அது accuracy மட்டுமே அல்லவா?" | Opening-ലേക്ക്ப் பிறகு — "Intended use എൻ്റെபது test-இன் specification" க்கு முன் | விருப்பம் 1: analogy |
| 2 | "refusal cases சேர்க்காததால் പരാജയംயடைந்த evaluation set-இன் യഥാർത്ഥ உதாரணம் காட்ட முடியுமா?" | "failure-லிருந்து தொகுப்பை வளர்த்தல்" க்குப் பிறகு — "ஸ்கோர் கூற முடியாதது എന്ത്" க்கு முன் | விருப்பம் 2: examples |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | முதல் draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
