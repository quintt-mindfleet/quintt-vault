# FDE M02 U02 L02 — Tamil Master Script (Parallel Bilingual)

> Internal identifier only — not spoken. Each segment below gives the verbatim English source
> followed by the Tamil (spoken) block voiced by Pallavi (ta-IN-PallaviNeural).
> Audio uses the Tamil block only. Mirrors EN FDE M02 U02 L02 v0.1.

---

## Segment 01

**English (source):**
A fictional help application searches for “What happens if a case identifier is missing?” It returns a passage about valid case identifiers but omits the sentence about missing ones. The words are related, yet the passage does not answer the question. Retrieval quality is not the same as a plausible similarity score.

**Tamil (spoken):**
உதாரணத்துக்கான ஒரு help application, 'case identifier missing-ஆ இருந்தா என்ன ஆகும்?'னு search பண்ணுது. Valid case identifiers-பத்திய ஒரு passage return பண்ணுது, missing ones-பத்திய sentence-ஐ omit பண்ணுது. வார்த்தைகள் related, ஆனா அந்த passage கேள்விக்குப் பதில் சொல்லல. Retrieval quality, plausible similarity score-ஓட ஒரே இல்ல.

---

## Segment 02

**English (source):**
Describe embeddings, dense and lexical retrieval, hybrid approaches, ranking and thresholds. Explain why a similarity score does not prove truth or authorisation, how to calibrate an abstention boundary and why changing an embedding model can require re-indexing. The exercise uses toy data, not a real provider.

**Tamil (spoken):**
Embeddings, dense மற்றும் lexical retrieval, hybrid approaches, ranking, மற்றும் thresholds-ஐ describe பண்ணுங்க. ஒரு similarity score truth-ஐயும் authorisation-ஐயும் நிரூபிக்காதது ஏன்னும், abstention boundary-ஐ எப்படி calibrate பண்ணுறதுனும், ஒரு embedding model-ஐ மாத்திறது re-indexing-ஐ ஏன் தேவைப்படுத்தலாம்னும் explain பண்ணுங்க. இந்த exercise toy data-ஐ யூஸ் பண்ணுது, real provider இல்ல.

---

## Segment 03

**English (source):**
An embedding model transforms text into a vector: an ordered set of numbers. A retrieval system can compare a query vector with stored chunk vectors to find items whose representations are close according to a chosen measure. Dense retrieval can find related wording even when the exact words differ. The meaning of closeness depends on the embedding model, data and measure; a high score is not a guarantee that a passage is correct, current or permitted for the user.

Dense methods can miss exact identifiers, negation or a small but consequential condition. For example, “create a case with an identifier” and “do not create a case without an identifier” share many words but differ in action. Test the actual task rather than assuming semantic similarity captures every important distinction.

**Tamil (spoken):**
ஒரு embedding model, text-ஐ vector-ஆ transform பண்ணுது: numbers-இன் ordered set. ஒரு retrieval system, query vector-ஐ stored chunk vectors-ோட compare பண்ணி, chosen measure-க்கு ஏத்த மாதிரி representations close-ஆ இருக்குற items-ஐக் கண்டுபிடிக்க முடியும். Dense retrieval, exact words வித்தியாசமா இருந்தாலும் related wording-ஐக் கண்டுபிடிக்க முடியும். Closeness-இன் meaning, embedding model, data, மற்றும் measure-ஐ வச்சு இருக்கு; ஒரு high score, passage correct-ஆ, current-ஆ, user-க்கு permitted-ஆ இருக்குனு guarantee இல்ல.

Dense methods, exact identifiers, negation, இல்ல சின்னதா, ஆனா consequential ஆ இருக்கிற condition-ஐ miss பண்ணலாம். உதாரணத்துக்கு, 'create a case with an identifier' மற்றும் 'do not create a case without an identifier' அதிக வார்த்தைகளை share பண்ணுது, ஆனா action-ல வித்தியாசம். ஒவ்வொரு முக்கியமான distinction-ஐயும் semantic similarity capture பண்ணுதுனு assume பண்ணிறதுக்குப் பதிலா நிஜமான task-ஐ test பண்ணுங்க.

---

## Segment 04

**English (source):**
Lexical retrieval matches terms in the query and documents, often using a ranking method that accounts for term frequency and rarity. It can be useful for an exact case number or product code but may miss a synonym. Dense retrieval can complement it by finding conceptually similar text. A hybrid design combines evidence from both; it is a design option, not an automatic improvement for every corpus.

A fusion method must account for scores from different systems not necessarily being on the same scale. One option is reciprocal rank fusion: for each document, add contributions based on its position in each ranking, such as one divided by the sum of a chosen constant and the rank, where the constant is selected in advance. The calculation uses ranks rather than assuming a dense score of zero point eight means the same as a lexical score of zero point eight. The constant, participating lists and handling of ties are design decisions to test.

A reranker is a later step that reorders an initial candidate set using a different relevance assessment. It can add quality, latency and cost; its decision should be measured rather than assumed. Unit three studies this in more detail.

**Tamil (spoken):**
Lexical retrieval, query மற்றும் documents-ல இருக்கிற terms-ஐ match பண்ணுது — term frequency மற்றும் rarity-ஐ account பண்ணுற ranking method-ஐ commonly use பண்ணி. Exact case number இல்ல product code-க்கு useful ஆ இருக்கலாம், ஆனா synonym miss பண்ணலாம். Dense retrieval, conceptually similar text-ஐக் கண்டுபிடிச்சு complement பண்ண முடியும். ஒரு hybrid design, ரெண்டுலயுமிருந்து evidence-ஐ combine பண்ணுது; இது ஒரு design option — ஒவ்வொரு corpus-க்கும் automatic improvement இல்ல.

ஒரு fusion method, வித்தியாசமான systems-லிருந்து வர்ற scores same scale-ல இருக்கணும்னு assume பண்ணமுடியாதுனு account பண்ணணும். ஒரு option reciprocal rank fusion: ஒவ்வொரு document-க்கும், அது ஒவ்வொரு ranking-ல இருக்கிற position-ஐ வச்சு contributions add பண்ணுங்க — chosen constant மற்றும் rank-இன் sum-லிருந்து divide ஆன ஒண்ணுமாதிரி, constant-ஐ advance-ல select பண்ணுறோம். இந்த calculation, dense score zero point eight lexical score zero point eight-ஓட ஒரே அர்த்தம்னு assume பண்ணாம ranks-ஐ யூஸ் பண்ணுது. Constant, participating lists, மற்றும் ties handle பண்ணிறது — test பண்ணிறதுக்கான design decisions.

ஒரு reranker, வேற relevance assessment-ோட ஒரு initial candidate set-ஐ reorder பண்ணுற ஒரு later step. அது quality, latency, cost-ஐ add பண்ணலாம்; அதோட decision assume பண்ணிறதுக்குப் பதிலா measure பண்ணணும். Unit மூணு இதை இன்னும் detail-ல study பண்ணுது.

---

## Segment 05

**English (source):**
Suppose the query is “missing case identifier” and there are three fictional chunks:
The first passage says: “If the case identifier is missing, ask for the identifier before creating a case.”
The second passage says: “A case identifier is shown in the case header.”
The third passage says: “The reviewer responds when information is incomplete.”

Lexical search may favour chunks containing the exact words “case identifier”; a dense search may also find the third passage because “information is incomplete” is related. A useful result needs the first passage’s condition, not merely any related text. Record the ranking of each method and check the text itself. Even if the first passage appears first, verify the source version and whether the learner is authorised to see it.

**Tamil (spoken):**
Query 'missing case identifier'னு இருக்கட்டும், மூணு உதாரண chunks இருக்கட்டும்:
முதல் passage இப்படி சொல்லுது: 'If the case identifier is missing, ask for the identifier before creating a case.'
இரண்டாவது passage: 'A case identifier is shown in the case header.'
மூணாவது passage: 'The reviewer responds when information is incomplete.'

Lexical search, 'case identifier' exact words இருக்குற chunks-ஐ favour பண்ணலாம்; dense search, 'information is incomplete' related இருக்கிறதால மூணாவது passage-ஐயும் கண்டுபிடிக்கலாம். ஒரு useful result-க்கு முதல் passage-இன் condition வேண்டும் — எந்த related text-ம் போதாது. ஒவ்வொரு method-இன் ranking-ஐ record பண்ணி, text-ஐ தானே check பண்ணுங்க. முதல் passage முதல்ல வந்தாலும், source version-ஐயும் learner அதைப் பார்க்க authorized-ஆ இருக்கானும் verify பண்ணுங்க.

---

## Segment 06

**English (source):**
A retrieval threshold is a decision rule about what scores or evidence are sufficient to return material; the top number of candidates limits the number of candidates. A stricter threshold may reduce irrelevant results but also exclude a relevant passage. A larger chosen number may improve coverage but introduce distracting or duplicated text and increase processing cost. Neither number is inherently correct.

Test queries that should retrieve a clear answer, queries with ambiguous wording, exact identifiers, and queries for which the fictional corpus contains no answer. In the last case, a well-designed application should be able to report insufficient evidence rather than manufacture support. Calibrate using representative cases and record the chosen trade-off; a threshold from a historic system or another model is not portable by assumption.

Changing an embedding model can change vectors and scores. Existing vectors may no longer be comparable to new query vectors, so an authorised change may require a planned rebuild, validation and rollback of derived indexes. This lesson does not authorise a migration or claim any database implementation exists.

**Tamil (spoken):**
ஒரு retrieval threshold, எந்த scores இல்ல evidence போதுமானதுனு material return பண்ணிறதுக்கான ஒரு decision rule; top number of candidates, candidates-எண்ணிக்கை-ஐ limit பண்ணுது. ஒரு stricter threshold, irrelevant results-ஐ reduce பண்ணலாம், ஆனா relevant passage-ஐயும் exclude பண்ணலாம். தேர்ந்தெடுத்த பெரிய number, coverage-ஐ improve பண்ணலாம், ஆனா distracting இல்ல duplicated text-ஐ introduce பண்ணி processing cost-ஐ increase பண்ணலாம். ரெண்டு numbers-லயும் எதுவும் inherent-ஆ correct இல்ல.

Clear answer retrieve பண்ணணும்னு இருக்கிற queries, ambiguous wording இருக்குற queries, exact identifiers, மற்றும் உதாரணத்துக்கான corpus-ல answer இல்லாத queries-ஐ test பண்ணுங்க. கடைசி case-ல, well-designed application, support-ஐ manufacture பண்ணிறதுக்குப் பதிலா insufficient evidence-ஐ report பண்ண முடியணும். Representative cases-ோட calibrate பண்ணி, தேர்ந்தெடுத்த trade-off-ஐ record பண்ணுங்க; historic system இல்ல வேற model-லிருந்து வந்த threshold assume பண்ணி portable இல்ல.

ஒரு embedding model-ஐ மாத்துறது vectors மற்றும் scores-ஐ மாத்தலாம். இருக்கிற vectors, புதிய query vectors-ஓட compare பண்ண முடியாம போகலாம், அதனால ஒரு authorized change-க்கு planned rebuild, validation, மற்றும் derived indexes-இன் rollback தேவைப்படலாம். இந்த lesson, ஒரு migration-ஐ authorize பண்ணாது, இல்ல எந்த database implementationயும் இருக்குனு claim பண்ணாது.

---

## Segment 07

**English (source):**
Ask the tutor to explain why an exact term search and a semantic search can disagree. Then describe what a score tells you and what it does not tell you about truth, currency and access. If the score scale is unfamiliar, do not infer a percentage chance of correctness.

**Tamil (spoken):**
Exact term search மற்றும் semantic search ஏன் disagree பண்ணலாம்னு tutor-கிட்ட கேட்டு explain பண்ண சொல்லுங்க. அப்புறம் ஒரு score truth, currency, மற்றும் access-பத்தி என்ன சொல்லுது, என்ன சொல்லாதுனு describe பண்ணுங்க. Score scale familiar-ஆ இல்லைனா, correctness-க்கான percentage chance-ஐ infer பண்ணாதீங்க.

---

## Segment 08

**English (source):**
Create a small fictional corpus and a query set with expected relevant chunks and explicit no-answer cases. Keep evaluation queries separate from examples used to design the toy retriever.
Ask a coding agent to build or explain a deterministic, simulated lexical ranking and a toy vector ranking. A toy encoder illustrates ordering; it does not measure a real embedding model.
Compare rankings with and without a candidate threshold and result limit. Test an exact identifier, a synonym, a negated condition and no relevant result.
In an authorised environment, inspect and run the checks; record misses and false matches as well as successes. Do not send real documents to an external service.

**Tamil (spoken):**
சின்ன உதாரணத்துக்கான corpus மற்றும் expected relevant chunks மற்றும் explicit no-answer cases இருக்கிற query set-ஐ create பண்ணுங்க. Evaluation queries-ஐ toy retriever-ஐ design பண்ண பயன்படுத்துற examples-லிருந்து தனியா வைச்சிருங்க.
Deterministic, simulated lexical ranking மற்றும் toy vector ranking-ஐ build பண்ணவும் explain பண்ணவும் coding agent-கிட்ட கேளுங்க. ஒரு toy encoder ordering-ஐ illustrate பண்ணுது; அது நிஜமான embedding model-ஐ measure பண்ணாது.
Candidate threshold மற்றும் result limit இருக்குதும் இல்லாததுமான rankings-ஐ compare பண்ணுங்க. Exact identifier, synonym, negated condition, மற்றும் relevant result இல்லைனும் test பண்ணுங்க.
Authorized environment-ல checks-ஐ inspect பண்ணி run பண்ணுங்க; misses மற்றும் false matches-ஐயும் successes-மாதிரியே record பண்ணுங்க. நிஜமான documents-ஐ external service-க்கு அனுப்பாதீங்க.

---

## Segment 09

**English (source):**
Why can a nearby vector still be the wrong evidence? What does fusion combine? What can a stricter threshold trade away? What must be considered when an embedding model changes? Next, we examine how to turn retrieved material into a grounded, cited answer.

**Tamil (spoken):**
அருகில் இருக்கிற vector இன்னும் wrong-ஆ இருக்குற evidence-ஆனா ஏன் முடியும்? Fusion என்ன combine பண்ணுது? Stricter threshold எதை trade away பண்ண முடியும்? Embedding model மாறும்போது என்ன consider பண்ணணும்? அடுத்து, retrieved material-ஐ grounded, cited answer-ஆ எப்படி மாத்துறதுனு examine பண்ணுவோம்.

---

## Branch 01 — Alternative explanation

**English (source):**
Dense and lexical searches find candidates differently. Neither a high similarity score nor an exact match establishes truth or permission.

A lexical search may find the exact identifier while a dense search may find related wording. Compare what each retrieves against the task, and check source access and currentness before using a result.

**Tamil (spoken):**
Dense மற்றும் lexical searches candidates-ஐ வித்தியாசமான வழிகள்ல கண்டுபிடிக்குது. High similarity score-ம் exact match-ம் truth-ஐயும் permission-ஐயும் establish பண்ணாது.

ஒரு lexical search exact identifier-ஐக் கண்டுபிடிக்கலாம், dense search related wording-ஐக் கண்டுபிடிக்கலாம். ஒவ்வொண்ணும் என்ன retrieve பண்ணுதுனு task-ோட compare பண்ணி, result-ஐ யூஸ் பண்ணிறதுக்கு முன்னாடி source access மற்றும் currentness-ஐ check பண்ணுங்க.

---

## Branch 02 — Different analogy

**English (source):**
A library catalogue can help locate likely shelves; finding a book near the right topic does not prove every sentence answers your question.

The catalogue points to a candidate; you still need to open it, check the relevant passage and confirm you are allowed to use it. A numerical similarity score is not a probability that the answer is correct.

**Tamil (spoken):**
ஒரு library catalogue, சாத்தியமான shelves-ஐ locate பண்ண உதவலாம்; சரியான topic-க்கு அருகே ஒரு book கிடைச்சா, ஒவ்வொரு sentence-உம் உங்க கேள்விக்குப் பதில் சொல்லுதுனு அது நிரூபிக்காது.

Catalogue ஒரு candidate-க்குக் குறிகாட்டுது; அதைத் திறக்கணும், relevant passage-ஐ check பண்ணணும், அதை யூஸ் பண்ண allowed-ஆ இருக்கோம்னு confirm பண்ணணும். ஒரு numerical similarity score, answer correct-ா இருக்குனு ஒரு probability இல்ல.

---

## Branch 03 — Additional example

**English (source):**
An exact case identifier may be important even when a semantically similar passage discusses another case.

A passage about another case may share many words with the query but describe the wrong identifier. Inspect the returned text and test exact identifiers alongside synonyms and no-answer cases.

**Tamil (spoken):**
ஒரு exact case identifier, semantically similar-ஆ இருக்கிற passage வேற case-ஐ discuss பண்ணாலும் முக்கியமா இருக்கலாம்.

வேற case-பத்திய ஒரு passage, query-உடன் அதிக words share பண்ணலாம், ஆனா தப்பான identifier-ஐ describe பண்ணலாம். Return ஆன text-ஐ inspect பண்ணி, exact identifiers-ஐ synonyms மற்றும் no-answer cases-உடன் சேர்த்து test பண்ணுங்க.

---

## CHANGELOG

- v0.1 — Tamil (spoken) block added in parallel-bilingual format per locked academy register (Conversational Tanglish, professional tone; no நண்பர்களே/டேய்; Tamil numerals as words; "fictional" → உதாரணத்துக்கான). Mirrors EN FDE M02 U02 L02 v0.1. Technical identifiers (embedding, dense, lexical, reciprocal rank fusion, reranker, threshold, encoder, etc.) kept in Latin.
