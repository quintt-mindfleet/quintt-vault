---
title: FDE-F2.1.3 — Structured Outputs and Rationale — விரிவுரை உரை (தமிழ்)
lesson_id: FDE-F2.1.3
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 3
language: ta
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 3, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.1.3_Structured-Outputs-and-Rationale.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# விரிவுரை உரை — FDE-F2.1.3: structured outputs மற்றும் rationale

> **இந்த உரை என்ன செய்கிறது:** FDE பாடத்திட்டம், Strand F2, Unit 3, Lesson 3 — structured outputs மற்றும் rationale என்பதை கற்பிக்கும் குரல் ஆசிரியர். ஒருவருக்கு ஒருவர் உரையாடும் பாணி. விளக்கம், தொடர்பு, குறியீட்டு உதாரணங்கள் மூலம் இந்த உள்ளடக்கத்தை உண்மையாக உணர வைக்கிறது.
>
> **பயன்படுத்தும் முறை:** முதன்மை உரையே பிரதான கற்பித்தல். மாற்று உரைகள், ஒரு மாணவர் வேறு கோணம் தேவைப்படும்போது தூண்டுதல் புள்ளிகளில் செயல்படுத்தப்படும். குறியீட்டு உதாரணங்கள் அனைத்து மொழிகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## முதன்மை உரை

### துவக்கம் — நம்பிக்கையுடன், சரளமாக, கண்டறிய முடியாதது

ஒரு உதவியாளர் ஒரு compliance case-ஐ சுருக்கி இதைத் திரும்பத் தருகிறது என்று கற்பனை செய்து பாருங்கள்: "The case appears to involve a data-retention concern raised during Q3. Given the pattern, the matter likely requires escalation to the Data Protection Officer, and the vendor's processing agreement may need review."

ஒவ்வொரு வாக்கியமும் நன்கு அமைக்கப்பட்டது. அதை இருமுறை படியுங்கள், நீங்கள் ஒரு விஷயத்தைக் கவனிப்பீர்கள்: அதில் நீங்கள் case-உடன் சரிபார்க்கக்கூடிய ஒரு fact கிடையாது. "Appears to involve," "given the pattern," "likely requires," "may need review." வெளியீடு unfalsifiable, மேலும் இது சரியாக அந்த வெளியீடுதான் — specification-இல் எதுவும் அதை cite செய்யும்படி கோரவில்லை, schema-இல் எதுவும் observation-ஐ inference-இலிருந்து பிரிக்கும்படி கோரவில்லை.

இப்போது அதே case, structured:

```json
{
  "finding": "retention_period_exceeded",
  "evidence_field": "records_retained_after_retention_date",
  "confidence": "high",
  "recommended_action": "escalate_to_dpo",
  "requires_human_review": true,
  "basis": "the case record states 18 months retained against a 12-month policy"
}
```

இரண்டாவது பதிப்பு குறைவான அச்சுப்பிரமாணமான உரை, ஆனால் மிக அதிக பயனுள்ளது. அதை schema-உடன் சரிபார்க்கலாம். confidence high எத்தனை முறை thin evidence-உடன் வருகிறது என எண்ணலாம். requires_human_review true-ஐ ஒரு queue-க்கு route செய்யலாம். evidence_field input-இல் இருக்கும் ஒரு புலத்தின் பெயரைக் குறிப்பிடுகிறதா என்பதை ஒரு test-இல் assert செய்யலாம்.

அந்த மாற்றம் — ஒரு பொறியாளர் படிக்கும் prose-விலிருந்து ஒரு program சரிபார்க்கும் structure-க்கு — இதுதான் இந்த chapter.

[BRANCH: "structure ஏன் இவ்வளவு முக்கியம்? அது உண்மையில் உங்களுக்கு என்ன தருகிறது?"]
→ மாற்று 1: உவமை

### output-ஐ machine-checkable ஆக்குதல்

structure அலங்காரம் அல்ல. அது உங்களுக்குத் தருவது:

ஒரு prose output-ஐ படிப்பதன் மூலம் மட்டுமே validate செய்யலாம். ஒரு structured output-ஐ ஒரு schema மூலம் தானாக validate செய்யலாம். ஒரு prose output-ஐ fragile string assertions-உடன் test செய்யலாம். ஒரு structured output-ஐ field-level assertions-உடன் test செய்யலாம். ஒரு prose output-ஐ parsing-இன் மூலம் மட்டுமே route செய்யலாம். ஒரு structured output-இல் requires_human_review ஒரு branch. ஒரு prose output-ஐ per item judgment-ஆல் மட்டுமே அளவிடலாம். ஒரு structured output-ஐ agreement across items-ஆல் அளவிடலாம். மேலும் ஒரு prose output-ஐ மாற்றுவது பாதுகாப்பானதல்ல — எந்த rewording-ம் ஒரு breaking change. ஒரு structured output schema versioning-ஐ ஆதரிக்கிறது.

சரிபார்க்க முடியாத வெளியீடு கொண்ட ஒரு அமைப்புக்கு loudly fail செய்ய எந்த வழியும் இல்லை. அது quietly fail செய்கிறது, ஒரு downstream process-இல், பின்னர்.

### schema ஒரு ஒப்பந்தம்

output வடிவத்தை ஒருமுறை, code-இல், runtime enforce செய்யக்கூடிய வடிவத்தில் declare செய்யுங்கள்:

```json
{
  "type": "object",
  "required": ["finding", "evidence_field", "confidence", "recommended_action", "requires_human_review", "basis"],
  "additionalProperties": false,
  "properties": {
    "finding":            { "enum": ["retention_period_exceeded", "consent_missing", "transfer_unmapped", "none_identified"] },
    "evidence_field":     { "type": "string", "minLength": 1 },
    "confidence":         { "enum": ["high", "medium", "low"] },
    "recommended_action": { "enum": ["escalate_to_dpo", "request_evidence", "close_no_action"] },
    "requires_human_review": { "type": "boolean" },
    "basis":              { "type": "string", "minLength": 1, "maxLength": 400 }
  }
}
```

அந்த schema-இல் ஐந்து design decisions, அவை ஒவ்வொன்றும் நீங்கள் conscious ஆக எடுக்க வேண்டிய முடிவு.

**free string-க்கு enum.** திரட்டலை சாத்தியமாக்குவது closed vocabularies தான். "finding: retention issue" மற்றும் "finding: retention_period_exceeded" ஒரே கருத்து, வேறுபட்ட தரவு.

**additionalProperties false.** இது இல்லாமல், மாதிரி புலங்களைச் சேர்க்கலாம், அந்த புலங்கள் சத்தமில்லாமல் உங்கள் storage-இல் பாயும். இது F1.1.2-இன் "extra field" தோல்வி வகை generation நேரத்தில் வருவது.

**எல்லாவற்றிலும் required.** optional புலங்கள் மாதிரி uncertain ஆக இருக்கும்போது தவிர்க்கும் புலங்கள், இது downstream-இல் தெரியும் தோல்வியை missing value-ஆக மாற்றுகிறது.

**ஒரு none_identified enum member.** F2.1.1-இன் வெளிப்படையான காலி நிலை. schema-இல் "எதுவும் கிடைக்கவில்லை" என்று சொல்ல எந்த வழியும் இல்லையெனில், மாதிரி ஏதாவது கண்டுபிடிக்கும் — எதுவும் திரும்பத் தராமல் ஒரு வகையைக் கற்பனை செய்யும்.

**ஒரு first-class boolean-ஆக requires_human_review.** முடிவெடுக்கும் அதிகாரம், prose-ஆக அல்ல, caller interpret செய்ய வேண்டிய prose-ஆக அல்ல, data-ஆக express செய்யப்படுகிறது.

### constrained decoding

சில providers strict schema adherence-ஐ வழங்குகின்றன — sampler constrained, அதனால் schema-valid tokens மட்டுமே வெளியிட முடியும். அது உண்மையில் instruction-following-ஐ விட வலிமையானது, அது கிடைக்கும் இடத்தில் நீங்கள் பயன்படுத்த வேண்டும். ஆனால் மூன்று எச்சரிக்கைகள்: இது providers இடையே பொதுவானதல்ல, இது syntax-ஐ constrained செய்கிறது semantics அல்ல, மேலும் இது validation-ஐ மாற்றுவதில்லை — எப்போதும் boundary-இல் validate செய்யுங்கள்.

[BRANCH: "structured outputs பயன்படுத்தாமல் இருந்தால் என்ன நடக்கும் என்று காட்ட முடியுமா?"]
→ மாற்று 2: உதாரணங்கள்

### rationale: reasoning பற்றிய ஒரு claim, transcript அல்ல

ஒரு rationale field மாதிரி reasoning-இன் transcript அல்ல. இது reasoning பற்றிய ஒரு claim — மாதிரி எந்த evidence-ஐப் பயன்படுத்தியது, அந்த evidence-இலிருந்து என்ன conclusion எடுத்தது என்பதைப் பற்றிய ஒரு கூற்று. இந்த வேறுபாடு முக்கியமானது, ஏனெனில் மாதிரியின் உண்மையான reasoning வேறுபட்டிருந்தாலும் coherent-sounding rationales-ஐ உருவாக்குகிறது.

rationale சரிபார்க்க முடியும்போது பயனுள்ளதாக இருக்கிறது: "evidence_field input-இல் இருக்கும் ஒரு புலத்தின் பெயரைக் குறிப்பிடுகிறது" ஒரு checkable claim. "The model considered all relevant factors" அல்ல.

### முக்கியமான ஒன்று

> **நீங்கள் படிக்க வேண்டிய வெளியீடு நீங்கள் test செய்ய முடியாத வெளியீடு. structure தான் ஒரு generated response-ஐ ஒரு checkable artefact-ஆக மாற்றுகிறது — மேலும் rationale என்பது reasoning பற்றிய ஒரு claim, அதன் transcript அல்ல.**

prose-விலிருந்து structure-க்கு உள்ள மாற்றம் wish-இலிருந்து specification-க்கு உள்ள மாற்றத்தின் அதே discipline. இரண்டு நிலைகளிலும், நீங்கள் test செய்ய முடியாத ஒன்றை test செய்ய முடியும் ஒன்றால் மாற்றுகிறீர்கள். structured output என்பது executable வடிவத்தில் உள்ள specification.

### முடிவு — பாடம் 4-க்கு முன் என்ன சிந்திக்க வேண்டும்

மூன்று கேள்விகள்:

1. structure prose-ஐ விட உங்களுக்குத் தரும் ஐந்து பண்புகளுக்குப் பெயரிடுங்கள். பயன்பாட்டில் எது மிக முக்கியம்?
2. syntax-ஐ constrained செய்யும் schema மற்றும் semantics-ஐ constrained செய்யும் schema இடையே என்ன வேறுபாடு? ஓர் உதாரணம் தாருங்கள்.
3. rationale field ஏன் reasoning-இன் transcript அல்ல, reasoning பற்றிய ஒரு claim?

பாடம் 4-க்கு முன் — ingestion மற்றும் chunking — இதைச் சிந்தியுங்கள்: structured outputs மாதிரியிலிருந்து வெளியே வருவதைக் கட்டுப்படுத்துகின்றன. ஆனால் உள்ளே செல்வதை எது கட்டுப்படுத்துகிறது? அடுத்த மூன்று பாடங்கள் corpus-ஐப் பற்றியது — documents எப்படி ingest, chunk, embed, மற்றும் retrieve செய்யப்படுகின்றன. ஒவ்வொரு பதிலின் தரமும் ingestion நேரத்தில் எடுக்கப்பட்ட முடிவுகளால் வரையறுக்கப்படுகிறது, யாரும் ஒரு கேள்வி கேட்பதற்கு மாதங்களுக்கு முன்பு.

---

## மாற்று 1: உவமை

> **தூண்டுதல்:** "structure ஏன் இவ்வளவு முக்கியம்? அது உண்மையில் உங்களுக்கு என்ன தருகிறது?"
> **நோக்கம்:** ஒரு filing cabinet உவமையைப் பயன்படுத்தி structured outputs-ஐ விளக்கவும்.
> **கால அளவு:** ~2 min

இப்படிச் சிந்தியுங்கள். நீங்கள் ஒரு shipping company நடத்துகிறீர்கள் என்று கற்பனை செய்து பாருங்கள். தினமும், உங்கள் ஊழியர்கள் தாங்கள் என்ன அனுப்பினார்கள், அது எங்கு சென்றது, அது எப்போது வந்தது என்பதை விவரிக்கும் forms-ஐப் பூர்த்தி செய்கிறார்கள்.

forms free text-ஆக இருந்தால் — "நாங்கள் நேற்று சில பெட்டிகளை warehouse-க்கு அனுப்பினோம்" — அந்தத் தரவைக் கொண்டு உங்களால் எதுவும் செய்ய முடியாது. எத்தனை பெட்டிகள் அனுப்பப்பட்டன என எண்ண முடியாது. எந்த warehouse அவற்றைப் பெற்றன என்பதைக் கண்காணிக்க முடியாது. ஏதாவது நேரத்தில் வந்ததா என்பதைச் சரிபார்க்க முடியாது. தகவல் அங்கு உள்ளது, ஆனால் ஒரு மனிதர் மட்டுமே படிக்கக்கூடிய prose-இல் பூட்டப்பட்டுள்ளது.

forms structured-ஆக இருந்தால் — "Shipment ID: S-4471, Destination: Warehouse B, Arrival: 2026-10-28, Items: 12" — இப்போது நீங்கள் விஷயங்களைச் செய்யலாம். ஒரு நாளில் shipments-ஐ எண்ணலாம். எந்த warehouse அதிக அளவு பெறுகிறது என்பதைக் கண்காணிக்கலாம். தாமதமான shipments-ஐக் குறிக்கலாம். பிரச்சினைகளை சரியான குழுவிற்குத் தானாக route செய்யலாம்.

structured form prose form-ஐ விட "குறைவான அச்சுப்பிரமாணமானது" அல்ல. அது மிக அதிக பயனுள்ளது. அது தகவலைத் தரவாக மாற்றுகிறது — ஒரு program process, check, route, மற்றும் அளவிடக்கூடிய ஒன்று.

அதே மாதிரி model outputs-க்கும் பொருந்தும். ஒரு prose summary ஒரு மனிதர் மட்டுமே படிக்கக்கூடிய ஒரு வடிவம். ஒரு structured output ஒரு program schema-உடன் validate செய்யக்கூடிய, field-level assertions-உடன் test செய்யக்கூடிய, boolean flags-அடிப்படையில் route செய்யக்கூடிய, மற்றும் items across அளவிடக்கூடிய ஒரு வடிவம். மாதிரி எந்த வழியிலும் ஒரே content-ஐ உருவாக்குகிறது — வேறுபாடு அதற்குப் பிறகு அதை நீங்கள் என்ன செய்யலாம் என்பதுதான்.

---

## மாற்று 2: உதாரணங்கள்

> **தூண்டுதல்:** "structured outputs பயன்படுத்தாமல் இருந்தால் என்ன நடக்கும் என்று காட்ட முடியுமா?"
> **நோக்கம்:** பயன்பாட்டில் unstructured output தோல்விகளின் உறுதியான உதாரணங்கள்.
> **கால அளவு:** ~2 min

இங்கே unstructured outputs-ஆல் ஏற்பட்ட மூன்று தோல்விகள் உள்ளன.

**உதாரணம் 1: திசைதிருப்ப முடியாத ஏற்றுமதி.** ஒரு compliance platform cases-ஐ வகைப்படுத்தி நடவடிக்கைகளைப் பரிந்துரைத்தது. வெளியீடு prose: "This case may require escalation to the Data Protection Officer." compliance குழு இதைப் படித்து மனித அளவில் ஏற்றுமதி செய்தது. ஆனால் platform-இல் வெளியீட்டில் "escalate to DPO" என்ற string-ஐத் தேடும் ஒரு தானியங்கி routing system கூட இருந்தது. prose ஒருபோதும் அந்த சரியான string-ஐக் கொண்டிருக்கவில்லை, எனவே தானியங்கி routing ஒருபோதும் செயல்படவில்லை. தானாக route செய்யப்பட வேண்டிய cases நாட்களுக்கு மனித queue-இல் உட்கார்ந்திருந்தன. தீர்வு "escalate_to_dpo" கொண்ட recommended_action enum-உடன் structured output — இப்போது routing system prose-ஐ parse செய்வதற்குப் பதிலாக ஒரு boolean அல்லது enum value-ஐ அடிப்படையாகக் கொண்டு branch செய்யலாம்.

**உதாரணம் 2: அளவிட முடியாத drift.** ஒரு support platform வாடிக்கையாளர் cases-ஐ சுருக்கியது. வெளியீடு prose. குழு சுருக்கங்கள் எத்தனை முறை துல்லியமாக இருந்தன என்பதை அளவிட விரும்பியது, ஆனால் அதைச் சரிபார்க்க ஒரு தானியங்கி வழி இல்லை — அவர்கள் samples-ஐ மனித அளவில் மதிப்பாய்வு செய்ய வேண்டியிருந்தது. ஒரு model update-க்குப் பிறகு, சுருக்கங்கள் subtler குறைவான துல்லியமாக மாறின, ஆனால் யாரும் ஆறு வாரங்களுக்குக் கவனிக்கவில்லை, ஏனெனில் யாரும் அளவிடவில்லை. தீர்வு confidence field-உடன் structured output — இப்போது குழு confidence high எத்தனை முறை thin evidence-உடன் வருகிறது என்பதை எண்ணலாம், மேலும் ratio மோசமடையும்போது ஒரு alert அமைக்கலாம்.

**உதாரணம் 3: கண்டறிய முடியாத கற்பனை.** ஒரு legal tech platform contracts-ஐ சுருக்கியது. வெளியீடு prose. ஒரு model update, அமைப்பைச் சில சமயங்களில் contract-இல் இல்லாத terms-ஐச் சேர்க்க வைத்தது — மாதிரி தனது training data-இலிருந்து உருவாக்கிய நம்பத்தகுந்த legal மொழி. யாரும் கவனிக்கவில்லை, ஏனெனில் வெளியீடு படிக்கக்கூடிய prose, மேலும் யாரும் ஒவ்வொரு சுருக்கத்தையும் மூல contract-உடன் சரிபார்க்கவில்லை. ஒரு client, actual contract-ஐப் பொருத்தமற்ற contract சுருக்கத்தைப் பற்றி புகார் செய்த பிறகு, குழு finding பெறுவதற்கான குறிப்பிட்ட contract clause-ஐ quote செய்ய வேண்டிய basis field-உடன் ஒரு structured output சேர்த்தது. இப்போது ஒவ்வொரு finding-ஐயும் source-உடன் சரிபார்க்கலாம் — மேலும் கற்பனை findings சரிபார்ப்பில் தோல்வியுறும்.

மூன்றிலும் உள்ள முறை: **prose outputs தானாக validate, test, route, அல்லது அளவிட முடியாது.** அவை quietly fail செய்கின்றன, downstream processes-இல், அவற்றை ஏற்படுத்திய model update-க்கு வாரங்களுக்குப் பிறகு. structured outputs அதே content-ஐ ஒரு program check செய்யக்கூடிய தரவாக மாற்றுகின்றன — மேலும் சரிபார்க்கக்கூடியது பராமரிக்கப்படலாம்.

---

## branching points summary

| # | trigger text | main script இல் இருப்பிடம் | alternative |
|---|---|---|---|
| 1 | "structure ஏன் இவ்வளவு முக்கியம்? அது உண்மையில் உங்களுக்கு என்ன தருகிறது?" | துவக்கத்திற்குப் பிறகு — "output-ஐ machine-checkable ஆக்குதல்" க்கு முன் | alt 1: உவமை |
| 2 | "structured outputs பயன்படுத்தாமல் இருந்தால் என்ன நடக்கும் என்று காட்ட முடியுமா?" | "constrained decoding" க்குப் பிறகு — "rationale" க்கு முன் | alt 2: உதாரணங்கள் |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
