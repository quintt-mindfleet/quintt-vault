# FDE M02 U02 L01 — Tamil Master Script (Parallel Bilingual)

> Internal identifier only — not spoken. Each segment below gives the verbatim English source
> followed by the Tamil (spoken) block voiced by Pallavi (ta-IN-PallaviNeural).
> Audio uses the Tamil block only. Mirrors EN FDE M02 U02 L01 v0.1.

---

## Segment 01

**English (source):**
A fictional team asks an A I application, “What should happen when a support request has no case identifier?” The answer is present in an approved procedure, but the application retrieves a fragment that mentions identifiers without the relevant instruction. The model responds confidently and incorrectly. Was the problem only the model, or did the system lose the useful context earlier?

**Tamil (spoken):**
உதாரணத்துக்கான ஒரு team, ஒரு A I application-கிட்ட 'support request-க்கு case identifier இல்லைனா என்ன நடக்கணும்?'னு கேக்குது. Approved procedure-ல பதில் இருக்கு, ஆனா application relevant instruction-ஐ இல்லாம identifiers-பத்தி mention பண்ணுற ஒரு fragment-ஐ retrieve பண்ணுது. Model confident-ஆ, தப்பா respond பண்ணுது. பிரச்னை model-மட்டும்தானா, இல்ல system முன்னாடியே useful context-ஐ தொலைச்சிட்டுச்சா?

---

## Segment 02

**English (source):**
Explain ingestion, admission, chunking, overlap and metadata; compare chunking choices; and describe how to check that retrieved material can be traced, updated or removed. These concepts precede the next lesson's retrieval methods. A coding agent may help create an exercise, but the learner must understand the decisions and inspect the evidence.

**Tamil (spoken):**
Ingestion, admission, chunking, overlap, மற்றும் metadata-ஐ explain பண்ணுங்க; chunking choices-ஐ compare பண்ணுங்க; மற்றும் retrieved material trace, update, remove பண்ணமுடியுனு எப்படி check பண்ணுறதுனு describe பண்ணுங்க. இந்த concepts அடுத்த lesson-இன் retrieval methods-க்கு முன்னாடி வருது. ஒரு coding agent exercise உருவாக்க உதவலாம், ஆனா decisions-ஐப் புரிஞ்சுக்கிறதும் evidence-ஐ inspect பண்ணிறதும் learner செய்யணும்.

---

## Segment 03

**English (source):**
Ingestion is the process of taking source material, checking and transforming it into a form an application can later search. It can include selecting a document, extracting readable text, recording its identity and splitting it into pieces. It is not simply copying every available file into a model.

Before admission, ask: Who owns this source? Is it permitted for this purpose and audience? Is it current and accurate enough? Does it contain personal, confidential or protected information? What should be excluded, such as navigation, internal review notes or unapproved draft material? A file's presence in a repository does not grant permission to expose it to learners or an A I tool. In this lesson we use only a fictional source.

A source can be updated or withdrawn. Preserve a reference to the source and version, and decide how derived pieces will be updated or removed. Reprocessing the same unchanged source should not silently create duplicate searchable entries. This desirable repeatability is often called idempotency; it needs actual tests rather than a label.

**Tamil (spoken):**
Ingestion-னு சொன்னா, source material-ஐ எடுத்து, check பண்ணி, application அப்புறம் search பண்ண முடியுற ஒரு form-ஆ transform பண்ணிற process. ஒரு document select பண்ணிறது, readable text extract பண்ணிறது, அதோட identity record பண்ணிறது, மற்றும் pieces-ஆ split பண்ணிறது இதுல அடக்கம். ஒவ்வொரு available file-ஐயும் model-க்குள copy பண்ணிறது மட்டும் இல்ல.

Admission-க்கு முன்னாடி கேளுங்க: இந்த source-ஐ யார் own பண்ணுதாங்க? இந்த purpose மற்றும் audience-க்கு அது permit பண்ணப்பட்டிருக்கா? அது current-ஆ, accurate-ஆ போதுமான அளவு இருக்கா? அது personal, confidential, இல்ல protected information-ஐ contain பண்ணுதா? Navigation, internal review notes, இல்ல unapproved draft material-மாதிரி எதை exclude பண்ணணும்? ஒரு repository-ல ஒரு file இருக்குனு, learners-க்கு இல்ல ஒரு A I tool-க்கு அதை expose பண்ண permission கிடைக்கும்னு அர்த்தம் இல்ல. இந்த lesson-ல நாம் உதாரணத்துக்கான source-ஐ மட்டும்தான் யூஸ் பண்ணுவோம்.

ஒரு source update இல்ல withdraw ஆகலாம். Source மற்றும் version-க்கான reference-ஐ preserve பண்ணி, derived pieces எப்படி update இல்ல remove ஆகும்னு decide பண்ணுங்க. அதே unchanged source-ஐ reprocess பண்ணிறது silent-ஆ duplicate searchable entries-ஐ உருவாக்கணும் கூடாது. இந்த desirable repeatability-ஐ அடிக்கடி idempotency-அப்படின்னு சொல்வாங்க; ஒரு label-க்குப் பதிலா அதுக்கு actual tests வேண்டும்.

---

## Segment 04

**English (source):**
A chunk is a piece of extracted material chosen for retrieval. A system searches over these pieces; a model may see only the selected chunks, not the whole original document. A chunk that cuts a rule away from its exception can be misleading even if both fragments exist somewhere in the index.

Three common approaches are:

Fixed-length splitting is simple but can cut meaning apart. Structure-based splitting can preserve a heading and its context but a long section may be too large. A hybrid approach combines structure and size limits, with extra rules to test.

An overlap repeats some content between adjacent chunks. It can keep boundary context, but can also introduce duplicates, consume context budget and make the same statement appear more prevalent than it is. A token is a model-processing unit, not necessarily a word. Choose and measure size and overlap for the actual sources, model and task; the older chapter's platform-specific values are not universal settings or evidence of a current implementation.

**Tamil (spoken):**
Retrieval-க்காக select பண்ணப்படிற extracted material-இன் ஒரு piece தான் chunk. System இந்த pieces-மேல search பண்ணுது; model, தேர்ந்தெடுத்த chunks-ஐ மட்டும்தான் பாக்கலாம், முழு original document-ஐ இல்ல. ஒரு rule-ஐ அதோட exception-லிருந்து வெட்டுற chunk, ரெண்டு fragments-உம் index-ல எங்கயோ இருந்தாலும் misleading ஆ இருக்கலாம்.

மூணு common approaches:
Fixed-length splitting simple, ஆனா meaning-ஐ cut பண்ணிடலாம். Structure-based splitting, heading-ஐயும் அதோட context-ஐயும் preserve பண்ணலாம், ஆனா நெடமான section ரொம்ப large-ஆ இருக்கலாம். Hybrid approach, structure-ஐயும் size limits-ஐயும் combine பண்ணி, test பண்ணிறதுக்கான extra rules சேர்த்துக்கும்.

ஒரு overlap, adjacent chunks-க்குள் சில content-ஐ repeat பண்ணுது. Boundary context-ஐ வைச்சிருக்கலாம், ஆனா duplicates introduce பண்ணலாம், context budget-ஐ consume பண்ணலாம், மேலும் அதே statement, நிஜத்துல இருக்கிறதை விட more prevalent-ஆ தெரியலாம். ஒரு token ஒரு model-processing unit — necessarily ஒரு word இல்ல. Actual sources, model, மற்றும் task-க்கு size மற்றும் overlap-ஐ choose பண்ணி measure பண்ணுங்க; பழைய chapter-இன் platform-specific values universal settings இல்ல current implementation-க்கான evidence இல்ல.

---

## Segment 05

**English (source):**
Imagine a fictional procedure:

The fictional source says: to create a case, a case identifier is required. If it is missing, ask for the identifier and do not create a case. The next section says a human reviewer checks the request when available.

A fixed-length splitter might put “A case identifier is required” at the end of one chunk and “If the identifier is missing…” at the start of another without its heading. A structural splitter may keep the complete “Create a case” section together. If that section becomes too long, a hybrid could split at a paragraph while retaining the heading or another traceable context indicator. These are candidate designs, not a claim that one strategy always wins.

Test whether a chunk includes the rule and its condition; whether any fragment exceeds the agreed limit; and whether the same source produces the same identifiers on a repeat run under the chosen versioning rules. Inspect results when the text has a long section, an empty section, a list or a missing heading.

**Tamil (spoken):**
உதாரணத்துக்கான ஒரு procedure-ஐ imagine பண்ணுங்க:

உதாரணத்துக்கான source-ல இப்படி இருக்கு: case-ஐ உருவாக்க, case identifier தேவை. அது missing-ஆ இருந்தா, identifier-ஐக் கேளுங்க, case-ஐ உருவாக்ணாதீங்க. அடுத்த section-ல, available-ஆ இருந்தா human reviewer request-ஐ check பண்ணுதுனு இருக்கு.

ஒரு fixed-length splitter, 'A case identifier is required'-ஐ ஒரு chunk-இன் கடைசியிலும், 'If the identifier is missing…'-ஐ heading-இல்லாம இன்னொரு chunk-இன் ஆரம்பத்திலும் வைக்கலாம். ஒரு structural splitter, முழு 'Create a case' section-ஐ ஒண்ணா வைக்கலாம். அந்த section ரொம்ப long-ஆனா, heading-ஐ இல்ல traceable context indicator-ஐ வைச்சுக்கிட்டே paragraph-ல split பண்ணுற hybrid இருக்கலாம். இது candidate designs — ஒரு strategy எப்போதும் win பண்ணும்னு claim இல்ல.

Chunk, rule-ஐயும் அதோட condition-ஐயும் contain பண்ணுதானு; எந்த fragment agreed limit-ஐ exceed பண்ணுதானு; chosen versioning rules-க்கீழ repeat run-ல அதே source அதே identifiers-ஐ produce பண்ணுதானு test பண்ணுங்க. Text-ல நெடமான section, empty section, list, இல்ல missing heading இருந்தா results-ஐ inspect பண்ணுங்க.

---

## Segment 06

**English (source):**
Metadata is information about the chunk rather than the teaching text itself. Useful fields might include source identifier, document version, section title, position and permitted audience. Depending on an approved design, a source locator may let a reviewer find the original passage. A title alone is not a reliable unique identity, and a filename or folder does not enforce access.

Metadata also supports lifecycle actions: when a source is corrected or withdrawn, an authorised process must locate its derived chunks. Track which source and transformation produced them, and test that replacing or removing one source does not leave stale copies or affect a different source. The index is a derived artefact, not the source of truth. Actual access, retention, deletion and technical design are separate decisions.

**Tamil (spoken):**
Chunk-பத்திய information — teaching text-ஐ இல்ல — தான் metadata. Useful fields-ல source identifier, document version, section title, position, மற்றும் permitted audience அடங்கலாம். Approved design-ஐ வச்சு, ஒரு source locator, reviewer-க்கு original passage-ஐக் கண்டுபிடிக்க விடலாம். Title மட்டும் reliable unique identity இல்ல, filename இல்ல folder access-ஐ enforce பண்ணாது.

Metadata lifecycle actions-ஐயும் support பண்ணுது: ஒரு source correct ஆனா இல்ல withdraw ஆனா, ஒரு authorized process அதோட derived chunks-ஐ locate பண்ணணும். எந்த source மற்றும் transformation அவற்றை உருவாக்குச்சுனு track பண்ணுங்க, ஒரு source-ஐ replace பண்ணிறது இல்ல remove பண்ணிறது stale copies-ஐ விட்டுடாது, இல்ல வேற source-ஐ affect பண்ணாதுனு test பண்ணுங்க. Index ஒரு derived artefact — source of truth இல்ல. Actual access, retention, deletion, மற்றும் technical design தனித்தனி decisions.

---

## Segment 07

**English (source):**
Ask the tutor: “Explain why overlapping chunks might help and also cause duplicates.” Then describe one example where a small chunk loses a condition and one where a very large chunk contains unnecessary information. If your answer implies an exact chunk size is always correct, revisit the trade-off rather than memorise a number.

**Tamil (spoken):**
Tutor-கிட்ட கேளுங்க: 'Overlapping chunks ஏன் உதவலாம், ஆனா duplicates-உம் ஏன் உண்டாக்கலாம்?' அப்புறம் சின்ன chunk ஒரு condition-ஐ இழக்குற ஒரு example-ஐயும், ரொம்ப பெரிய chunk unnecessary information-ஐ contain பண்ணுற ஒரு example-ஐயும் describe பண்ணுங்க. உங்க பதில், ஒரு exact chunk size எப்போதும் சரினு imply பண்ணா, ஒரு number-ஐ memorise பண்ணிறதுக்குப் பதிலா trade-off-ஐ revisit பண்ணுங்க.

---

## Segment 08

**English (source):**
Create a short fictional document with headings, a rule and an exception. Give it a fictional source identifier and version.
Specify two simulated splitters: fixed-length and heading-aware. Ask a coding agent to explain its proposed logic and tests before generating code.
Predict which chunks contain the complete rule. Check size limits, traceable metadata, empty sections, repeated processing and a simulated source change. Do not include real organisational files, private vault content or personal data.
When an authorised environment exists, inspect and run the tests. Record actual chunks and one trade-off; do not treat a mock result as evidence of live infrastructure.

**Tamil (spoken):**
Headings, rule, exception இருக்கிற சின்ன உதாரண document-ஐ create பண்ணுங்க. அதுக்கு உதாரணத்துக்கான source identifier மற்றும் version கொடுங்க.
Fixed-length மற்றும் heading-aware — ரெண்டு simulated splitters-ஐ specify பண்ணுங்க. Code generate பண்ணிறதுக்கு முன்னாடி, அதோட proposed logic மற்றும் tests-ஐ explain பண்ண சொல்லி coding agent-கிட்ட கேளுங்க.
முழு rule-ஐ contain பண்ணுற chunks எவைனு predict பண்ணுங்க. Size limits, traceable metadata, empty sections, repeated processing, மற்றும் simulated source change-ஐ check பண்ணுங்க. நிஜமான organizational files, private vault content, இல்ல personal data-ஐ சேர்க்காதீங்க.
Authorized environment இருந்தா tests-ஐ inspect பண்ணி run பண்ணுங்க. நிஜமான chunks-ஐயும் ஒரு trade-off-ஐயும் record பண்ணுங்க; mock result-ஐ live infrastructure-க்கான evidence-ஆ treat பண்ணாதீங்க.

---

## Segment 09

**English (source):**
What decisions happen before a source is admitted? Why can a chunk be accurate text yet misleading in isolation? How do metadata and idempotency help when a source changes? Revisit or ask for a different explanation as needed. The next lesson examines how a system finds candidate chunks.

**Tamil (spoken):**
Source admit ஆறதுக்கு முன்னாடி என்ன decisions நடக்குது? ஒரு chunk accurate-ஆ இருந்தும் isolated-ல misleading ஆனா ஏன்? Source மாறும்போது metadata மற்றும் idempotency எப்படி உதவுது? தேவைப்பட்டா revisit பண்ணுங்க இல்ல வேற explanation கேளுங்க. அடுத்து, system எப்படி candidate chunks-ஐக் கண்டுபிடிக்குதுனு examine பண்ணுவோம்.

---

## Branch 01 — Alternative explanation

**English (source):**
Ingestion is controlled preparation for later search: select an allowed source, preserve its identity and divide it in ways that keep meaning.

Before splitting the material, check whether the source is permitted, current and suitable for the audience. Preserve a source identifier and version so derived pieces can be traced when the source changes or is withdrawn.

**Tamil (spoken):**
Ingestion, அப்புறம் வரிற search-க்கான controlled preparation: allow ஆன source-ஐ select பண்ணி, அதோட identity-ஐ preserve பண்ணி, meaning-ஐ வைச்சிருக்கிற வழிகள்ல divide பண்ணுறது.

Material-ஐ split பண்ணிறதுக்கு முன்னாடி, source permit ஆகியிருக்கா, current-ஆ இருக்கா, audience-க்கு suitable-ஆ இருக்கானு check பண்ணுங்க. Source identifier மற்றும் version-ஐ preserve பண்ணுங்க — source மாறும்போது இல்ல withdraw ஆனப்போ derived pieces trace பண்ணமுடிய.

---

## Branch 02 — Different analogy

**English (source):**
Cutting a book into loose pages without retaining titles or page numbers makes it harder to find or update the source. Actual retrieval systems need more than this analogy.

Keeping page numbers is useful, but a real system also needs access rules, version control and a way to update derived pieces. The comparison illustrates traceability, not a complete retrieval design.

**Tamil (spoken):**
Titles இல்ல page numbers-ஐ வைச்சுக்காம புத்தகத்தை loose pages-ஆ வெட்டிறது, source-ஐ find இல்ல update பண்ண கஷ்டமாக்குது. Actual retrieval systems இந்த ஒப்பீட்டை விட அதிகம் வேண்டும்.

Page numbers-ஐ வைச்சிருக்கிறது useful, ஆனா நிஜமான system-க்கு access rules, version control, மற்றும் derived pieces-ஐ update பண்ணுற வழியும் வேண்டும். இந்த ஒப்பீடு traceability-ஐ illustrate பண்ணுது — முழு retrieval design-ஐ இல்ல.

---

## Branch 03 — Additional example

**English (source):**
A fictional policy heading and its exception should remain connected when the text is split into searchable pieces.

If the rule and exception land in separate chunks, a search may retrieve only the rule and produce a misleading answer. Test the chosen splitting method with that fictional document rather than assuming a fixed size always works.

**Tamil (spoken):**
உதாரணத்துக்கான ஒரு policy heading மற்றும் அதோட exception, text searchable pieces-ஆ split ஆனாம இணைஞ்சே இருக்கணும்.

Rule exception-ம் separate chunks-ல விழுந்தா, search rule-ஐ மட்டும்தான் retrieve பண்ணி misleading answer produce பண்ணலாம். Fixed size எப்போதும் work பண்ணும்னு assume பண்ணிறதுக்குப் பதிலா, அந்த உதாரண document-ோட தேர்ந்தெடுத்த splitting method-ஐ test பண்ணுங்க.

---

## CHANGELOG

- v0.1 — Tamil (spoken) block added in parallel-bilingual format per locked academy register (Conversational Tanglish, professional tone; no நண்பர்களே/டேய்; Tamil numerals as words; "fictional" → உதாரணத்துக்கான; A I spaced initialism). Mirrors EN FDE M02 U02 L01 v0.1. Technical identifiers (ingestion, chunk, overlap, metadata, idempotency, token, splitter, etc.) kept in Latin.
