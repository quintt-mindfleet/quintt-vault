# FDE M02 U01 L03 — Tamil Master Script (Parallel Bilingual)

> Internal identifier only — not spoken. Each segment below gives the verbatim English source
> followed by the Tamil (spoken) block voiced by Pallavi (ta-IN-PallaviNeural).
> Audio uses the Tamil block only. Mirrors EN FDE M02 U01 L03 v0.1.

---

## Segment 01

**English (source):**
A fictional support application needs to show a human reviewer whether a request needs more information. The model produces a confident paragraph, but the application cannot reliably identify the result, and the explanation cites a detail that was not in the request. How can the system make the output easier to check without mistaking a neat structure for truth?

**Tamil (spoken):**
உதாரணத்துக்கான ஒரு support application, ஒரு request-க்கு அதிக info தேவையானு human reviewer-க்குக் காட்ணும். Model ஒரு confident paragraph produce பண்ணுது, ஆனா result-ஐ reliably identify பண்ண application-ஆல முடியல, மேலும் அந்த explanation, request-ல இல்லாத ஒரு detail-ஐ cite பண்ணுது. Truth-க்குப் பதிலா neat structure-ஐ mistake பண்ணாம, system output-ஐ check பண்ண எளிதாக்குறது எப்படி?

---

## Segment 02

**English (source):**
Explain schemas, structured outputs, validation and bounded repair. Distinguish a model's stated explanation from the evidence that supports a claim and from records of what the system actually did. Recognise when a human review is required and why format validation cannot establish factual accuracy.

**Tamil (spoken):**
Schemas, structured outputs, validation, மற்றும் bounded repair-ஐ explain பண்ணுங்க. Model-இன் stated explanation-ஐ, claim-ஐ support பண்ணுற evidence-லிருந்தும், system நிஜமா என்ன பண்ணுச்சுனு இருக்கிற records-லிருந்தும் வேறுபடுத்துங்க. Human review எப்போ தேவைனும், format validation factual accuracy-ஐ establish பண்ண முடியாதது ஏன்னும் recognize பண்ணுங்க.

---

## Segment 03

**English (source):**
A structured output organises a response into fields with defined meanings. A schema describes which fields are expected and which values are allowed. For a fictional summary, a contract might include summary as text, missing information as a boolean and basis as a short description of the supplied evidence.

For example, a fictional response may contain a summary, a true or false missing-information flag, and a short description of its evidence.

The application can check that the output is a valid object, required fields are present, values have the right types and any permitted categories are respected. For example, the text value true is not the same J SON value as the boolean value true. A schema might disallow unexpected fields if the use case requires it. It should also represent a genuine “unknown” or “nothing found” state where appropriate, rather than force a false choice.

Some providers offer structured-output or constrained-decoding features; support and limitations vary. Validate at your own application's boundary even when a provider offers assistance. A structurally valid response can still be unsupported, misleading or inappropriate for the task.

**Tamil (spoken):**
ஒரு structured output, defined meanings இருக்கிற fields-ல response-ஐ organize பண்ணுது. ஒரு schema, எந்த fields expect பண்ணப்படுது, எந்த values allow பண்ணப்படுதுனு describe பண்ணுது. உதாரணத்துக்கான summary-க்கு, ஒரு contract, summary-ஐ text-ஆ, missing information-ஐ boolean-ஆ, basis-ஐ supply பண்ணப்படிற evidence-இன் சின்ன description-ஆ contain பண்ணலாம்.

உதாரணத்துக்கு, உதாரணத்துக்கான ஒரு response, summary, true இல்ல false ஆ இருக்குற missing-information flag, மற்றும் அதோட evidence-இன் சின்ன description-ஐ contain பண்ணலாம்.

Output valid object-ஆ இருக்கா, required fields இருக்கா, values-க்கு சரியான types இருக்கா, permit பண்ணப்படிற categories respect ஆகுதானு application check பண்ண முடியும். உதாரணத்துக்கு, text value true, boolean value true-ஓட ஒரே J SON value இல்ல. Use case தேவைப்படுத்தினா schema unexpected fields-ஐ disallow பண்ணலாம். Appropriate இடத்துல genuine 'unknown' இல்ல 'nothing found' state-ஐ represent பண்ணணும் — false choice-ஐ force பண்ணிறதுக்குப் பதிலா.

சில providers structured-output இல்ல constrained-decoding features-ஐ வழங்குறாங்க; support மற்றும் limitations வேறுபடும். ஒரு provider assistance வழங்குனாலும், உங்க சொந்த application-இன் boundary-ல validate பண்ணுங்க. Structurally valid-ஆ இருக்கிற response, unsupported, misleading, இல்ல task-க்கு inappropriate ஆ இருக்கலாம்.

---

## Segment 04

**English (source):**
Compare two responses. One is invalid J SON. The other is valid J SON but says “refund approved” when the fictional input only asked for a refund. The first fails a format check. The second may pass a format check while failing a factual and authority check.

Design checks at two points: when output enters the application, so malformed responses are not blindly used; and in the test suite, so changes to prompts, schemas or models can be compared against known cases. A test might verify required fields, permitted values, the missing-information case and whether a statement refers to information actually supplied. Some checks require human judgment or a separately validated method; a simple keyword match cannot prove a claim is supported.

**Tamil (spoken):**
ரெண்டு responses-ஐ compare பண்ணுங்க. ஒண்ணு invalid J SON. இன்னொண்ணு valid J SON, ஆனா உதாரணத்துக்கான input refund மட்டும்தான் கேட்டுச்சு, refund approved-னு சொல்லுது. முதல்லாவது format check-ல fail ஆகுது. இரண்டாவது format check pass பண்ணலாம், factual மற்றும் authority check-ல fail ஆகி.

ரெண்டு points-ல checks design பண்ணுங்க: output application-க்குள் வரும்போது — malformed responses blindly use ஆகாம இருக்க; மேலும் test suite-ல — prompts, schemas, இல்ல models-ல வர்ற changes known cases-ோட compare பண்ண முடிய. ஒரு test, required fields, permitted values, missing-information case, மற்றும் ஒரு statement நிஜமா supply பண்ணப்படிற information-ஐ reference பண்ணுதானு verify பண்ணலாம். சில checks human judgment இல்ல separately validated method-ஐ தேவைப்படுத்தும்; ஒரு simple keyword match, claim support ஆகியிருக்குனு நிரூபிக்க முடியாது.

---

## Segment 05

**English (source):**
If validation fails, the application might reject the result, retry under a defined limit, apply a narrowly justified mechanical correction, or use a disclosed safe fallback. These choices have different safety, availability and cost implications. A retry can repeat the failure and incurs additional time or cost; silent unlimited retries are not a safeguard.

Mechanical correction must not invent substantive information. Converting a numeric string to a number can be acceptable only if the contract explicitly permits it and the conversion is validated. Filling an absent evidence field with an invented source is not a repair. Record and review failures or repairs under appropriate privacy and access rules; a rising failure rate can signal a regression. A human-review flag is useful only if the system has an authorised process that actually handles it.

**Tamil (spoken):**
Validation fail ஆனா, application result-ஐ reject பண்ணலாம், defined limit-க்குள retry பண்ணலாம், narrow-ஆ justify ஆன mechanical correction apply பண்ணலாம், இல்ல disclosed safe fallback யூஸ் பண்ணலாம். இந்த choices-க்கு வித்தியாசமான safety, availability, மற்றும் cost implications இருக்கு. ஒரு retry failure-ஐ repeat பண்ணலாம், additional time இல்ல cost-ஐ incur பண்ணும்; silent unlimited retries ஒரு safeguard இல்ல.

Mechanical correction substantive information-ஐ invent பண்ணக்கூடாது. ஒரு numeric string-ஐ number-ஆ convert பண்ணிறது, contract explicit-ஆ permit பண்ணி conversion validate ஆனா மட்டும்தான் acceptable ஆ இருக்கும். Absent evidence field-ஐ invent பண்ணப்படிற source-ல fill பண்ணிறது ஒரு repair இல்ல. Appropriate privacy மற்றும் access rules-க்கீழ failures இல்ல repairs-ஐ record பண்ணி review பண்ணுங்க; failure rate ஏறிக்கிட்டே போனா அது ஒரு regression-க்கு signal பண்ணலாம். System-க்கு authorized process இருந்து, அது human-review flag-ஐ நிஜமா handle பண்ணுதுனா மட்டும்தான் அந்த flag useful.

---

## Segment 06

**English (source):**
A model can produce a stated rationale: a brief explanation of its response. This may help a reviewer understand what to check, but it is not a reliable transcript of the model's internal process and can itself be incorrect. Separate three things:
Claim: what the model says happened or should happen.
Evidence or stated basis: information actually available that a reviewer can check.
System record: appropriately governed information about inputs, outputs, versions or actions that actually occurred.

None automatically proves the other. Do not present a plausible explanation as proof that a decision was fair, legally compliant or performed by an authorised person. Avoid collecting or exposing private data unnecessarily, and do not require disclosure of hidden model reasoning. Whether a short, evidence-linked explanation is useful depends on the task and audience.

**Tamil (spoken):**
Model ஒரு stated rationale produce பண்ண முடியும்: அதோட response-க்கான சின்ன explanation. இது reviewer-க்கு என்ன check பண்ணணும்னு புரிஞ்சுக்க உதவலாம், ஆனா அது model-இன் internal process-க்கான reliable transcript இல்ல, அது தப்பாவும் இருக்கலாம். மூணு விஷயங்களைத் தனியா வைச்சிருங்க:
Claim: model என்ன நடந்துச்சு இல்ல நடக்கணும்னு சொல்லுது.
Evidence இல்ல stated basis: reviewer check பண்ண முடியிற, நிஜமா available-ஆ இருக்கிற information.
System record: inputs, outputs, versions, இல்ல நிஜமா நடந்த actions-பத்திய appropriately governed information.

எதுவும் automatic-ஆ இன்னொண்ணை நிரூபிக்காது. ஒரு decision fair-ஆ, legally compliant-ஆ, இல்ல authorized person ஆல perform ஆனதுனு proof-ஆ plausible explanation-ஐ present பண்ணாதீங்க. Private data-ஐ unnecessary-ஆ collect பண்ணிறதையோ expose பண்ணிறதையோ தவிருங்க, hidden model reasoning-ஐ disclosure பண்ண சொல்லி require பண்ணாதீங்க. ஒரு சின்ன, evidence-linked explanation useful-ஆ இருக்குதானு task மற்றும் audience-ஐ வச்சு இருக்கு.

---

## Segment 07

**English (source):**
Specify a three-field output for the fictional support-summary task: a summary, a missing-information indicator and a brief evidence reference. Decide which fields are required and how “unknown” is expressed.
Prepare fictional fixtures: a valid object, malformed J SON, a missing required field, the wrong type, an extra field and a well-formed answer containing an unsupported claim. Predict which checks can catch each issue.
Ask a coding agent to propose a small validator and tests using mocked responses, not a real provider. Review what each test checks; don't assume the generated test catches the same error the generated code makes.
In an authorised environment, inspect commands and run the checks. Record actual results and one limitation. Decide what the application should do when it cannot establish a safe result rather than fabricating one.

This is formative. The continuing project and its assessment use separate materials and approved rules.

**Tamil (spoken):**
உதாரணத்துக்கான support-summary task-க்கு மூணு-field output-ஐ specify பண்ணுங்க: summary, missing-information indicator, மற்றும் சின்ன evidence reference. எந்த fields required-னும் 'unknown' எப்படி express ஆகுதுனும் decide பண்ணுங்க.
உதாரணத்துக்கான fixtures-ஐ prepare பண்ணுங்க: ஒரு valid object, malformed J SON, ஒரு missing required field, wrong type, extra field, மற்றும் unsupported claim இருக்கிற well-formed answer. எந்த checks ஒவ்வொரு issue-ஐயும் catch பண்ண முடியும்னு predict பண்ணுங்க.
Mocked responses-ோட — real provider இல்லாம — சின்ன validator மற்றும் tests propose பண்ண சொல்லி coding agent-கிட்ட கேளுங்க. ஒவ்வொரு test என்ன check பண்ணுதுனு review பண்ணுங்க; generated test, generated code பண்ணுற அதே error-ஐ catch பண்ணும்னு assume பண்ணாதீங்க.
Authorized environment-ல commands-ஐ inspect பண்ணி checks-ஐ run பண்ணுங்க. நிஜமான results-ஐயும் ஒரு limitation-ஐயும் record பண்ணுங்க. Safe result-ஐ establish பண்ண முடியாதப்போ application என்ன பண்ணணும்னு decide பண்ணுங்க — ஒண்ணை fabricate பண்ணிறதுக்குப் பதிலா.

இது formative. தொடர்ற project மற்றும் அதோட assessment தனியான materials மற்றும் approved rules-ஐ யூஸ் பண்ணுது.

---

## Segment 08

**English (source):**
Give one example of output that passes schema validation but is not supported. Why should a retry be limited and visible? Why is a model's stated explanation not conclusive evidence of its internal reasoning? Revisit or ask the tutor for an alternative example. The next unit explores how source information is ingested and retrieved.

**Tamil (spoken):**
Schema validation pass பண்ணிற, support ஆகாத output-க்கு ஒரு example கொடுங்க. ஒரு retry limit ஆகி visible-ஆ இருக்கணும்னு ஏன்? Model-இன் stated explanation, அதோட internal reasoning-க்கான conclusive evidence-ஆனா ஏன் இல்ல? Revisit பண்ணுங்க இல்ல tutor-கிட்ட ஒரு alternative example கேளுங்க. அடுத்து, source information எப்படி ingest ஆகுது retrieve ஆகுதுனு explore பண்ணும் unit.

---

## Branch 01 — Alternative explanation

**English (source):**
A response can fit the required fields and still make an unsupported claim. Check structure and factual support separately.

The application can reject a response with a missing field or wrong value type. It must separately determine whether the content is supported and within the task’s authority; those checks can require human judgment.

**Tamil (spoken):**
ஒரு response, required fields-ஐ fit பண்ணி, இன்னும் unsupported claim பண்ணலாம். Structure மற்றும் factual support-ஐ தனியா check பண்ணுங்க.

Application, missing field இல்ல wrong value type இருக்கிற response-ஐ reject பண்ண முடியும். Content support ஆகியிருக்கா, task-இன் authority-க்குள இருக்கானு அது தனியா determine பண்ணணும்; அந்த checks human judgment-ஐ தேவைப்படுத்தலாம்.

---

## Branch 02 — Different analogy

**English (source):**
A correctly filled form can still contain a false statement. A schema checks the form, not the truth of every statement.

A form may have every required box completed, while the description inside one box is mistaken. Check the claim against the evidence rather than concluding that a valid format makes it true.

**Tamil (spoken):**
சரியா fill பண்ணப்படிற ஒரு form, இன்னும் false statement contain பண்ணலாம். ஒரு schema, form-ஐ check பண்ணுது — ஒவ்வொரு statement-இன் truth-ஐ இல்ல.

ஒரு form-ல எல்லா required boxes-உம் complete ஆகியிருக்கலாம், ஒரு box-க்குள் இருக்கிற description தப்பா இருக்கலாம். Valid format அதை உண்மை ஆக்குதுனு conclude பண்ணிறதுக்குப் பதிலா, evidence-ோட claim-ஐ check பண்ணுங்க.

---

## Branch 03 — Additional example

**English (source):**
A fictional summary includes a valid missing-information flag but claims a delivery date that the source never supplied.

The application might accept the shape and still need a reviewer to challenge the unsupported date. A bounded retry or safe fallback can be designed, but a repair must not invent the missing evidence.

**Tamil (spoken):**
உதாரணத்துக்கான ஒரு summary, valid missing-information flag-ஐச் சேர்த்து, source எப்போதும் supply பண்ணாத ஒரு delivery date-ஐ claim பண்ணுது.

Shape-ஐ application accept பண்ணலாம், இன்னும் unsupported date-ஐ reviewer challenge பண்ணணும். Bounded retry இல்ல safe fallback design பண்ணலாம், ஆனா ஒரு repair missing evidence-ஐ invent பண்ணக்கூடாது.

---

## CHANGELOG

- v0.1 — Tamil (spoken) block added in parallel-bilingual format per locked academy register (Conversational Tanglish, professional tone; no நண்பர்களே/டேய்; Tamil numerals as words; "fictional" → உதாரணத்துக்கான). Mirrors EN FDE M02 U01 L03 v0.1. Technical identifiers (schema, J SON, boolean, validator, mocked responses, bounded repair, etc.) kept in Latin.
