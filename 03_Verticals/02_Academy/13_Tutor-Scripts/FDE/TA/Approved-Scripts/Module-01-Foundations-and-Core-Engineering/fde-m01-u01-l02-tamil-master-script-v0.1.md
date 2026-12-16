# FDE M01 U01 L02 — Tamil Master Script (Parallel Bilingual)

> Internal identifier only — not spoken. Each segment below gives the verbatim English source
> followed by the Tamil (spoken) block voiced by Pallavi (ta-IN-PallaviNeural).
> Audio uses the Tamil block only. Mirrors EN FDE M01 U01 L02 v0.1.

---

## Segment 01

**English (source):**
A fictional support application receives a case from another system. Yesterday the case identifier was text; today it is a number. The screen still looks plausible, but a later search fails. We need to understand the data that arrives, not merely assume it fits the application.

**Tamil (spoken):**
உதாரணத்துக்கான ஒரு support application, வேற ஒரு system-லிருந்து case receive பண்ணுது. நேத்து case identifier text-ஆ இருந்துச்சு; இன்னைக்கு அது number. Screen இன்னும் plausible-ஆ தெரியுது, ஆனா அப்புறம் வரிற search fail ஆகுது. வரிற data-ஐப் புரிஞ்சுக்கணும் — application-க்கு ஏத்த மாதிரி இருக்குனு assume பண்ணிறது மட்டும் போதாது.

---

## Segment 02

**English (source):**
JavaScript runs in browsers and other environments. TypeScript adds ways to describe expected shapes and check code before JavaScript runs. A compiler translates TypeScript into JavaScript. These checks can reveal some mismatches, but the types do not generally remain as runtime guards after compilation.

A case record might expect a text identifier and a status that is either open or closed. That description is a contract about expectations. It does not prove that an outside system actually supplied those values. Python and TypeScript can serve different parts of the same application; choose each based on the task, environment and team.

**Tamil (spoken):**
JavaScript browsers மற்றும் வேற environments-ல run ஆகுது. TypeScript, JavaScript run ஆறதுக்கு முன்னாடி expected shapes-ஐ describe பண்ணவும் code-ஐ check பண்ணவும் வழிகளைச் சேர்க்குது. ஒரு compiler, TypeScript-ஐ JavaScript-ஆ translate பண்ணுது. இந்த checks சில mismatches-ஐ reveal பண்ணலாம், ஆனா compilation-க்கு அப்புறம் அந்த types generally runtime guards-ஆ மீதம் இருக்காது.

ஒரு case record, text identifier மற்றும் open இல்ல closed-ஆ இருக்கிற status expect பண்ணலாம். அந்த description expectations-பத்திய ஒரு contract. வெளியில் இருக்கிற system, அந்த values-ஐ supply பண்ணிச்சுனு அது நிரூபிக்காது. Python மற்றும் TypeScript, ஒரே application-இன் different parts-க்கு serve பண்ண முடியும்; task, environment, மற்றும் team-ஐ வச்சு ஒவ்வொண்ணையும் choose பண்ணுங்க.

---

## Segment 03

**English (source):**
J SON is a text format used to exchange structured data. The receiving application parses the text and validates the resulting values. Text can be valid J SON but still break the business contract: it might omit the case identifier, supply a number instead of text, or include an unexpected field.

Decide which fields are required, whether extra fields are rejected or ignored, and how invalid input is handled. Treat an outside value as unknown until it is checked. A library may help with validation, but the library's presence does not prove that its rules or tests are correct. Telling a compiler to trust a value is not a runtime check.

**Tamil (spoken):**
J SON-னு சொன்னா, structured data-ஐ exchange பண்ணிறதுக்காக யூஸ் பண்ணப்படிற ஒரு text format. Receiving application, text-ஐ parse பண்ணி, வரிற values-ஐ validate பண்ணுது. Text valid J SON-ஆ இருந்தாலும் business contract-ஐ break பண்ணலாம்: case identifier-ஐ omit பண்ணலாம், text-க்குப் பதிலா number supply பண்ணலாம், இல்ல unexpected field-ஐச் சேர்த்திடலாம்.

எந்த fields required-னு, extra fields reject ஆகுமானு இல்ல ignore ஆகுமானு, invalid input எப்படி handle ஆகும்னு decide பண்ணுங்க. Check ஆறது வரைக்கும் வெளியில் இருக்கிற value-ஐ unknown-ஆ treat பண்ணுங்க. Validation-க்கு ஒரு library உதவலாம், ஆனா library இருக்குனு அதோட rules இல்ல tests சரினு நிரூபிக்காது. ஒரு value-ஐ trust பண்ண சொல்லி compiler-கிட்டச் சொல்லிறது, ஒரு runtime check இல்ல.

---

## Segment 04

**English (source):**
In the fictional exercise, require a non-empty text identifier and accept open or closed status regardless of letter case. Normalise the status to lowercase. An amount may be absent; if present, decide explicitly whether numeric text is allowed. Do not silently convert a numeric identifier to text: leading zeros can matter.

A careful parser checks that the input is an object rather than null or an array, then checks each required field. It rejects an empty or numeric identifier and an unsupported status. The short example in the written lesson does not implement amount or batch handling, so those remain separate work.

**Tamil (spoken):**
உதாரணத்துக்கான exercise-ல, non-empty text identifier-ஐ require பண்ணி, letter case-ஐ பொருட்படுத்தாம open இல்ல closed status-ஐ accept பண்ணுங்க. Status-ஐ lowercase-ஆ normalise பண்ணுங்க. Amount absent-ஆ இருக்கலாம்; இருந்தா, numeric text allow பண்ணப்படுமானு explicit-ஆ decide பண்ணுங்க. Numeric identifier-ஐ silent-ஆ text-ஆ convert பண்ணாதீங்க: leading zeros முக்கியமா இருக்கலாம்.

ஒரு careful parser, input null இல்ல array-இல்லாம object-ஆ இருக்கானு check பண்ணி, அப்புறம் ஒவ்வொரு required field-ஐயும் check பண்ணுது. Empty இல்ல numeric identifier-ஐயும் unsupported status-ஐயும் reject பண்ணுது. எழுதப்படிற lesson-ல இருக்கிற சின்ன example, amount இல்ல batch handling-ஐ implement பண்ணாது, அதனால அவை separate work-ஆவே இருக்கும்.

---

## Segment 05

**English (source):**
Before asking an agent for code, predict the outcome for valid input, uppercase status, an unsupported status, an empty identifier and a numeric identifier. Include a missing optional amount, an unexpected field and an input that is an array. If processing a batch, define whether valid records continue when another is rejected.

Use fictional data. Review the proposed files and commands, and only run checks in an authorised environment. Compare observed results to the contract; an agent's summary alone is not proof.

**Tamil (spoken):**
Agent-கிட்ட code கேட்டுறதுக்கு முன்னாடி, valid input, uppercase status, unsupported status, empty identifier, numeric identifier-க்கு result-ஐ predict பண்ணுங்க. Missing optional amount, unexpected field, array-ஆ இருக்கிற input-ஐயும் சேர்த்துக்கோங்க. Batch process பண்ணா, ஒண்ணு reject ஆனா valid records continue பண்ணுமானு define பண்ணுங்க.

உதாரணத்துக்கான data-ஐயே யூஸ் பண்ணுங்க. Proposed files மற்றும் commands-ஐ review பண்ணி, authorized environment-ல மட்டும்தான் checks run பண்ணுங்க. Observed results-ஐ contract-ோட compare பண்ணுங்க; agent-இன் summary மட்டும் proof இல்ல.

---

## Branch 01 — Alternative explanation

**English (source):**
A type describes what the application expects. Runtime validation checks whether an actual incoming value meets that expectation. Both are useful, but one is not a replacement for the other.

Imagine a value that arrives as an array where a case record is expected. The type in the written code describes what should arrive, but the running application still needs a check before it trusts the value.

**Tamil (spoken):**
ஒரு type, application என்ன expect பண்ணுதுனு சொல்லுது. Runtime validation, நிஜமாவே வரிற value, அந்த expectation-ஐ meet பண்ணுதானு check பண்ணுது. ரெண்டும் useful, ஆனா ஒண்ணு இன்னொண்ணுக்கான replacement இல்ல.

ஒரு case record expect பண்ணிற இடத்துல array-ஆ value வருதுனு imagine பண்ணுங்க. எழுதப்படிற code-ல இருக்கிற type, என்ன வரணும்னு describe பண்ணுது, ஆனா run ஆகிற application, value-ஐ trust பண்ணிறதுக்கு முன்னாடி ஒரு check-ஐ இன்னும் தேவைப்படுது.

---

## Branch 02 — Different analogy

**English (source):**
A parcel label can describe what should be inside; inspecting the parcel checks what actually arrived. The analogy has limits: software validation needs precise rules for each field.

The person opening the parcel must know which contents are permitted and what to do when they are missing. In software, those rules belong to a defined contract and its actual runtime checks.

**Tamil (spoken):**
ஒரு parcel label, உள்ள என்ன இருக்கணும்னு describe பண்ணலாம்; parcel-ஐ inspect பண்ணிறது, நிஜமா என்ன வந்துச்சுனு check பண்ணுது. இந்த ஒப்பீட்டுக்கு limits இருக்கு: software validation-க்கு ஒவ்வொரு field-க்கும் precise rules வேண்டும்.

Parcel-ஐத் திறக்கிற ஆள், எந்த contents allow பண்ணப்பட்டிருக்கு, அவை missing-ஆ இருந்தா என்ன பண்ணணும்னு தெரிஞ்சுக்கணும். Software-ல, அந்த rules ஒரு defined contract-க்கும் அதோட actual runtime checks-க்கும் சொந்தம்.

---

## Branch 03 — Additional example

**English (source):**
A fictional library record can be valid J SON but contain a missing member identifier. The text format is valid; the application contract is not satisfied.

The receiving component can report the missing field instead of treating a well-formed message as a complete record. Decide separately whether an unexpected field should be ignored or rejected.

**Tamil (spoken):**
உதாரணத்துக்கான ஒரு library record, valid J SON-ஆ இருந்தாலும் missing member identifier-ஐக் கொண்டிருக்கலாம். Text format valid; application contract satisfy ஆகல.

Receiving component, well-formed message-ஐ complete record-ஆ treat பண்ணாம, missing field-ஐ report பண்ண முடியும். Unexpected field ignore ஆகணுமானு reject ஆகணுமானு தனியா decide பண்ணுங்க.

---

## CHANGELOG

- v0.1 — Tamil (spoken) block added in parallel-bilingual format per locked academy register (Conversational Tanglish, professional tone; no நண்பர்களே/டேய்; Tamil numerals as words; "fictional" → உதாரணத்துக்கான). Mirrors EN FDE M01 U01 L02 v0.1. Technical identifiers (JavaScript, TypeScript, J SON, Python, compiler, parser, etc.) kept in Latin.
