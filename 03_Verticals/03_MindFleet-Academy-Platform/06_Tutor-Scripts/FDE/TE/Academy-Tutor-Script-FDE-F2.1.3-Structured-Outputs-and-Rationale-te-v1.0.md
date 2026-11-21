---
title: FDE-F2.1.3 — Structured Outputs and Rationale — விரிவுரை உரை (தமிழ்) (Telugu)
lesson_id: FDE-F2.1.3
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 3
language: te
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 3, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.1.3_Structured-Outputs-and-Rationale.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)
---



# விரிவுரை உரை — F D E-F2.1.3: structured outputs மற்றும் rationale (Telugu)

> **ఈ உரை ఏమిటి செய்கிறது:** F D E பாடத்திட்டம், Strand F2, Unit 3, Lesson 3 — structured outputs மற்றும் rationale నాபதை கற்பிக்கும் குரல் ஆசிரியர். ஒருவருக்கு ஒருவர் உரையாடும் பாணி. விளக்கம், தொடர்பு, குறியீட்டு உதாரணங்கள் மூலம் ఈ உள்ளடக்கத்தை உண்மையாக உணர வைக்கிறது.
>
> **பயன்படுத்தும் முறை:** முதன்மை உரையே பிரதான கற்பித்தல். மாற்று உரைகள், ஒரு மாணவர் வேறு கோணம் தேவைப்படும்போது தூண்டுதல் புள்ளிகளில் செயல்படுத்தப்படும். குறியீட்டு உதாரணங்கள் அனைத்து மொழிகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## முதன்மை உரை

### துவக்கம் — நம்பிக்கையுடன், சரளமாக, கண்டறிய முடியாதது

ஒரு సహాయంயாளர் ஒரு compliance case-ను சுருக்கி దీనినిத் திரும்பத் தருகிறது నాறு கற்பனை செய்து பாருங்கள்: "The case appears to involve a data-retention concern raised during Q3. Given the pattern, the matter likely requires escalation to the Data Protection Officer, and the vendor's processing agreement may need review."

ஒவ்வொரு வாக்கியமும் நன்கு அமைக்கப்பட்டது. அதை இருமுறை படியுங்கள், நீங்கள் ஒரு விஷயத்தைக் கவனிப்பீர்கள்: அதில் நீங்கள் case-உடன் సరైనபார்க்கக்కూడాிய ஒரு fact கிடையாது. "Appears to involve," "given the pattern," "likely requires," "may need review." வெளியீடு unfalsifiable, மேலும் இது సరైనயாக ఆ வெளியீடுதான் — specification-இல் ఏదిவும் அதை cite చేసేபடி கோரவில்லை, schema-இல் ఏదిவும் observation-ను inference-இலிருந்து பிரிக்கும்படி கோரவில்லை.

இப்போது அதே case, structured:

> *(ஆடியோ விளக்கம்)*: கட்டமைப்பு அவுட்புட்டில்: மாதிரி ஒரு தெளிவான J SON ஆப்ஜெக்ட்டை సృష్టించడానికిுகிறது, அதில் கண்டுபிடிப்பு 'finding' மற்றும் ஆதாரம் 'evidence_field' ஆகியவை துல்லியமாக வரையறுக்கப்பட்டுள்ளன.


இரண்டாவது பதிப்பு குறைவான அச்சுப்பிரமாணமான உரை, ஆனால் மிக அதிக பயனுள்ளது. அதை schema-உடன் సరైనபார்க்கலாம். confidence high எத்தனை முறை thin evidence-உடன் வருகிறது என எண்ணலாம். requires_human_review true-ను ஒரு queue-க்கு route செய்யலாம். evidence_field input-இல் இருக்கும் ஒரு புலத்தின் பெயரைக் குறிப்பிடுகிறதா నాபதை ஒரு test-இல் assert செய்யலாம்.

ఆ மாற்றம் — ஒரு பொறியாளர் படிக்கும் prose-விலிருந்து ஒரு program సరైనபார்க்கும் structure-க்கு — ఇదిதான் ఈ chapter.

[BRANCH: "structure ஏன் இவ்வளவு முக்கியம்? அது உண்மையில் உங்களுக்கு ఏమిటి தருகிறது?"]
→ மாற்று 1: உவமை

### output-ను machine-checkable ஆக்குதல்

structure அலங்காரம் కాదు. அது உங்களுக்குத் தருவது:

ஒரு prose output-ను படிப்பதன் மூலம் மட்டுமே validate செய்யலாம். ஒரு structured output-ను ஒரு schema மூலம் தானாக validate செய்யலாம். ஒரு prose output-ను fragile string assertions-உடன் test செய்யலாம். ஒரு structured output-ను field-level assertions-உடன் test செய்யலாம். ஒரு prose output-ను parsing-இன் மூலம் மட்டுமே route செய்யலாம். ஒரு structured output-இல் requires_human_review ஒரு branch. ஒரு prose output-ను per item judgment-ஆல் மட்டுமே அளவிடலாம். ஒரு structured output-ను agreement across items-ஆல் அளவிடலாம். மேலும் ஒரு prose output-ను மாற்றுவது பாதுகாப்பானதல்ல — ఏ rewording-ம் ஒரு breaking change. ஒரு structured output schema versioning-ను ஆதரிக்கிறது.

సరైనபார்க்க முடியாத வெளியீடு கொண்ட ஒரு వ్యవస్థக்கு loudly fail చేయడానికి ఏ வழியும் இல்லை. அது quietly fail செய்கிறது, ஒரு downstream process-இல், பின்னர்.

### schema ஒரு ஒப்பந்தம்

output வடிவத்தை ஒருமுறை, code-இல், runtime enforce செய்யக்కూడాிய வடிவத்தில் declare చేయడానికిுங்கள்:

> *(ஆடியோ விளக்கம்)*: கட்டமைப்பு அவுட்புட்டில்: மாதிரி ஒரு தெளிவான J SON ஆப்ஜெக்ட்டை సృష్టించడానికిுகிறது, அதில் கண்டுபிடிப்பு 'finding' மற்றும் ஆதாரம் 'evidence_field' ஆகியவை துல்லியமாக வரையறுக்கப்பட்டுள்ளன.


ఆ schema-இல் ஐந்து design decisions, அவை ஒவ்வொன்றும் நீங்கள் conscious ஆக எடுக்க வேண்டிய முடிவு.

**free string-க்கு enum.** திரட்டலை சாத்தியமாக்குவது closed vocabularies தான். "finding: retention issue" மற்றும் "finding: retention_period_exceeded" ஒரே கருத்து, வேறுபட்ட தரவு.

**additionalProperties false.** இது இல்லாமல், மாதிரி புலங்களைச் சேர்க்கலாம், ఆ புலங்கள் சத்தமில்லாமல் உங்கள் storage-இல் பாயும். இது F1.1.2-இன் "extra field" தோல்வி வகை generation நேரத்தில் வருவது.

**எல்லாவற்றிலும் required.** optional புலங்கள் மாதிரி uncertain ஆக ఉంటుందిபோது தவிர்க்கும் புலங்கள், இது downstream-இல் தெரியும் వైఫల్యంயை missing value-గా மாற்றுகிறது.

**ஒரு none_identified enum member.** F2.1.1-இன் வெளிப்படையான காலி நிலை. schema-இல் "ఏదిவும் கிடைக்கவில்லை" నాறு சொல்ல ఏ வழியும் లేదుயெனில், மாதிரி ஏதாவது கண்டுபிடிக்கும் — ఏదిவும் திரும்பத் தராமல் ஒரு வகையைக் கற்பனை చేయడానికిும்.

**ஒரு first-class boolean-గా requires_human_review.** முடிவெடுக்கும் அதிகாரம், prose-గా కాదు, caller interpret చేయడానికి வேண்டிய prose-గా కాదు, data-గా express செய்யப்படுகிறது.

### constrained decoding

சில providers strict schema adherence-ను வழங்குகின்றன — sampler constrained, அதனால் schema-valid tokens மட்டுமே வெளியிட முடியும். அது உண்மையில் instruction-following-ను விட வலிமையானது, அது கிடைக்கும் இடத்தில் நீங்கள் பயன்படுத்த வேண்டும். ஆனால் மூன்று எச்సరైనக்கைகள்: இது providers இடையே பொதுவானதல்ல, இது syntax-ను constrained செய்கிறது semantics కాదు, மேலும் இது validation-ను மாற்றுவதில்லை — ఎప్పుడుம் boundary-இல் validate చేయడానికిுங்கள்.

[BRANCH: "structured outputs பயன்படுத்தாமல் இருந்தால் ఏమిటి நடக்கும் నాறு காட்ட முடியுமா?"]
→ மாற்று 2: உதாரணங்கள்

### rationale: reasoning பற்றிய ஒரு claim, transcript కాదు

ஒரு rationale field மாதிரி reasoning-இன் transcript కాదు. இது reasoning பற்றிய ஒரு claim — மாதிரி ఏ evidence-ஐப் பயன்படுத்தியது, ఆ evidence-இலிருந்து ఏమిటి conclusion எடுத்தது అనే విషయాన్నిப் பற்றிய ஒரு கூற்று. ఈ வேறுபாடு முக்கியமானது, ஏனெனில் மாதிரியின் నిజమైన reasoning வேறுபட்டிருந்தாலும் coherent-sounding rationales-ను సృష్టించడానికిுகிறது.

rationale సరైనபார்க்க సాధ్యంபோது பயனுள்ளதாக இருக்கிறது: "evidence_field input-இல் இருக்கும் ஒரு புலத்தின் பெயரைக் குறிப்பிடுகிறது" ஒரு checkable claim. "The model considered all relevant factors" కాదు.

### முக்கியமான ஒன்று

> **நீங்கள் படிக்க வேண்டிய வெளியீடு நீங்கள் test చేయడానికి முடியாத வெளியீடு. structure தான் ஒரு generated response-ను ஒரு checkable artefact-గా மாற்றுகிறது — மேலும் rationale నాபது reasoning பற்றிய ஒரு claim, அதன் transcript కాదు.**

prose-விலிருந்து structure-க்கு உள்ள மாற்றம் wish-இலிருந்து specification-க்கு உள்ள மாற்றத்தின் அதே discipline. இரண்டு దశகளிலும், நீங்கள் test చేయడానికి முடியாத ஒன்றை test చేయడానికి முடியும் ஒன்றால் மாற்றுகிறீர்கள். structured output నాபது executable வடிவத்தில் உள்ள specification.

### ముగింపు — பாடம் 4-க்கு முன் ఏమిటి சிந்திக்க வேண்டும்

மூன்று ప్రశ్నகள்:

1. structure prose-ను விட உங்களுக்குத் தரும் ஐந்து பண்புகளுக்குப் பெயரிடுங்கள். பயன்பாட்டில் எது மிக முக்கியம்?
2. syntax-ను constrained చేయడానికిும் schema மற்றும் semantics-ను constrained చేయడానికిும் schema இடையே ఏమిటి வேறுபாடு? ஓர் உதாரணம் தாருங்கள்.
3. rationale field ஏன் reasoning-இன் transcript కాదు, reasoning பற்றிய ஒரு claim?

பாடம் 4-க்கு முன் — ingestion மற்றும் chunking — దీనినిச் சிந்தியுங்கள்: structured outputs மாதிரியிலிருந்து வெளியே வருவதைக் கட்டுப்படுத்துகின்றன. ஆனால் உள்ளே செல்வதை எது கட்டுப்படுத்துகிறது? తదుపరి மூன்று பாடங்கள் corpus-ஐப் பற்றியது — documents எப்படி ingest, chunk, embed, மற்றும் retrieve செய்யப்படுகின்றன. ஒவ்வொரு பதிலின் தரமும் ingestion நேரத்தில் எடுக்கப்பட்ட ముగింపుகளால் வரையறுக்கப்படுகிறது, யாரும் ஒரு கேள்வி கேட்பதற்கு மாதங்களுக்கு முன்பு.

---

## மாற்று 1: உவமை

> **தூண்டுதல்:** "structure ஏன் இவ்வளவு முக்கியம்? அது உண்மையில் உங்களுக்கு ఏమిటి தருகிறது?"
> **நோக்கம்:** ஒரு filing cabinet உவமையைப் பயன்படுத்தி structured outputs-ను விளக்கவும்.
> **கால அளவு:** ~2 min

இப்படிச் சிந்தியுங்கள். நீங்கள் ஒரு shipping company நடத்துகிறீர்கள் నాறு கற்பனை செய்து பாருங்கள். தினமும், உங்கள் ஊழியர்கள் தாங்கள் ఏమిటి அனுப்பினார்கள், அது எங்கு சென்றது, அது எப்போது வந்தது నాபதை விவரிக்கும் forms-ஐப் பூர்த்தி செய்கிறார்கள்.

forms free text-గా இருந்தால் — "நாங்கள் நேற்று சில பெட்டிகளை warehouse-க்கு அனுப்பினோம்" — அந்தத் தரவைக் கொண்டு உங்களால் ఏదిவும் చేయడానికి முடியாது. எத்தனை பெட்டிகள் அனுப்பப்பட்டன என எண்ண முடியாது. ఏ warehouse వాటినిப் பெற்றன అనే విషయాన్నిக் கண்காணிக்க முடியாது. ஏதாவது நேரத்தில் வந்ததா అనే విషయాన్నిச் సరైనபார்க்க முடியாது. தகவல் அங்கு உள்ளது, ஆனால் ஒரு மனிதர் மட்டுமே படிக்கக்కూడాிய prose-இல் பூட்டப்பட்டுள்ளது.

forms structured-గా இருந்தால் — "Shipment ID: S-4471, Destination: Warehouse B, Arrival: 2026-10-28, Items: 12" — இப்போது நீங்கள் விஷயங்களைச் செய்யலாம். ஒரு நாளில் shipments-ను எண்ணலாம். ఏ warehouse அதிக அளவு பெறுகிறது అనే విషయాన్నిக் கண்காணிக்கலாம். தாமதமான shipments-ஐக் குறிக்கலாம். பிரச்சினைகளை సరైనயான குழுவிற்குத் தானாக route செய்யலாம்.

structured form prose form-ను விட "குறைவான அச்சுப்பிரமாணமானது" కాదు. அது மிக அதிக பயனுள்ளது. அது தகவலைத் தரவாக மாற்றுகிறது — ஒரு program process, check, route, மற்றும் அளவிடக்కూడాிய ஒன்று.

அதே மாதிரி model outputs-కిம் பொருந்தும். ஒரு prose summary ஒரு மனிதர் மட்டுமே படிக்கக்కూడాிய ஒரு வடிவம். ஒரு structured output ஒரு program schema-உடன் validate செய்யக்కూడాிய, field-level assertions-உடன் test செய்யக்కూడాிய, boolean flags-அடிப்படையில் route செய்யக்కూడాிய, மற்றும் items across அளவிடக்కూడాிய ஒரு வடிவம். மாதிரி ఏ வழியிலும் ஒரே content-ను సృష్టించడానికిுகிறது — வேறுபாடு దానికిப் பிறகு அதை நீங்கள் ఏమిటి செய்யலாம் అనేదిதான்.

---

## மாற்று 2: உதாரணங்கள்

> **தூண்டுதல்:** "structured outputs பயன்படுத்தாமல் இருந்தால் ఏమిటి நடக்கும் నాறு காட்ட முடியுமா?"
> **நோக்கம்:** பயன்பாட்டில் unstructured output వైఫల్యంகளின் உறுதியான உதாரணங்கள்.
> **கால அளவு:** ~2 min

இங்கே unstructured outputs-ஆல் ஏற்பட்ட மூன்று వైఫల్యంகள் ఉన్నాయి.

**உதாரணம் 1: திசைதிருப்ப முடியாத ஏற்றுமதி.** ஒரு compliance platform cases-ను வகைப்படுத்தி நடவடிக்கைகளைப் பரிந்துரைத்தது. வெளியீடு prose: "This case may require escalation to the Data Protection Officer." compliance குழு దీనినిப் படித்து மனித அளவில் ஏற்றுமதி செய்தது. ஆனால் platform-இல் வெளியீட்டில் "escalate to DPO" నాற string-ஐத் தேடும் ஒரு தானியங்கி routing system కూడా இருந்தது. prose ஒருபோதும் ఆ సరైనயான string-ஐக் கொண்டிருக்கவில்லை, எனவே தானியங்கி routing ஒருபோதும் செயல்படவில்லை. தானாக route செய்யப்பட வேண்டிய cases நாட்களுக்கு மனித queue-இல் உட்கார்ந்திருந்தன. தீர்வு "escalate_to_dpo" கொண்ட recommended_action enum-உடன் structured output — இப்போது routing system prose-ను parse செய்வதற்குப் பதிலாக ஒரு boolean அல்லது enum value-ను அடிப்படையாகக் கொண்டு branch செய்யலாம்.

**உதாரணம் 2: அளவிட முடியாத drift.** ஒரு support platform வாடிக்கையாளர் cases-ను சுருக்கியது. வெளியீடு prose. குழு சுருக்கங்கள் எத்தனை முறை துல்லியமாக இருந்தன నాபதை அளவிட விரும்பியது, ஆனால் దానినిச் సరైనபார்க்க ஒரு தானியங்கி வழி இல்லை — அவர்கள் samples-ను மனித அளவில் மதிப்பாய்வு చేయడానికి வேண்டியிருந்தது. ஒரு model update-కిப் பிறகு, சுருக்கங்கள் subtler குறைவான துல்லியமாக மாறின, ஆனால் யாரும் ஆறு வாரங்களுக்குக் கவனிக்கவில்லை, ஏனெனில் யாரும் அளவிடவில்லை. தீர்வு confidence field-உடன் structured output — இப்போது குழு confidence high எத்தனை முறை thin evidence-உடன் வருகிறது నాபதை எண்ணலாம், மேலும் ratio மோசமடையும்போது ஒரு alert அமைக்கலாம்.

**உதாரணம் 3: கண்டறிய முடியாத கற்பனை.** ஒரு legal tech platform contracts-ను சுருக்கியது. வெளியீடு prose. ஒரு model update, அமைப்பைச் சில சமயங்களில் contract-இல் இல்லாத terms-ஐச் சேர்க்க வைத்தது — மாதிரி தனது training data-இலிருந்து సృష్టించడానికిிய நம்பத்தகுந்த legal மொழி. யாரும் கவனிக்கவில்லை, ஏனெனில் வெளியீடு படிக்கக்కూడాிய prose, மேலும் யாரும் ஒவ்வொரு சுருக்கத்தையும் மூல contract-உடன் సరైనபார்க்கவில்லை. ஒரு client, actual contract-ஐப் பொருத்தமற்ற contract சுருக்கத்தைப் பற்றி புகார் செய்த பிறகு, குழு finding பெறுவதற்கான குறிப்பிட்ட contract clause-ను quote చేయడానికి வேண்டிய basis field-உடன் ஒரு structured output சேர்த்தது. இப்போது ஒவ்வொரு finding-ஐயும் source-உடன் సరైనபார்க்கலாம் — மேலும் கற்பனை findings సరైనபார்ப்பில் వైఫల్యంயுறும்.

மூன்றிலும் உள்ள முறை: **prose outputs தானாக validate, test, route, அல்லது அளவிட முடியாது.** அவை quietly fail చేస్తాయి, downstream processes-இல், அவற்றை ஏற்படுத்திய model update-க்கு வாரங்களுக்குப் பிறகு. structured outputs அதே content-ను ஒரு program check செய்யக்కూడాிய தரவாக மாற்றுகின்றன — மேலும் సరైనபார்க்கக்కూడాியது பராமரிக்கப்படலாம்.

---

## branching points summary

| # | trigger text | main script இல் இருப்பிடம் | alternative |
|---|---|---|---|
| 1 | "structure ஏன் இவ்வளவு முக்கியம்? அது உண்மையில் உங்களுக்கு ఏమిటి தருகிறது?" | துவக்கத்திற்குப் பிறகு — "output-ను machine-checkable ஆக்குதல்" க்கு முன் | alt 1: உவமை |
| 2 | "structured outputs பயன்படுத்தாமல் இருந்தால் ఏమిటి நடக்கும் నాறு காட்ட முடியுமா?" | "constrained decoding" க்குப் பிறகு — "rationale" க்கு முன் | alt 2: உதாரணங்கள் |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
