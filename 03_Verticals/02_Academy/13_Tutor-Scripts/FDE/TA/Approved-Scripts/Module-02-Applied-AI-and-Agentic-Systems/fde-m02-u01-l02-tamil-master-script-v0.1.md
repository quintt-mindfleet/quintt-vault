# FDE M02 U01 L02 — Tamil Master Script (Parallel Bilingual)

> Internal identifier only — not spoken. Each segment below gives the verbatim English source
> followed by the Tamil (spoken) block voiced by Pallavi (ta-IN-PallaviNeural).
> Audio uses the Tamil block only. Mirrors EN FDE M02 U01 L02 v0.1.

---

## Segment 01

**English (source):**
A fictional team supplies three examples of support requests to guide a model. All three are simple, complete and written in the same style. The model performs well on a similar fourth request but makes up a missing detail in a different one. The examples may have taught more than the team intended.

What do examples communicate besides the labels? How do you know whether a model is handling a new case or merely repeating one it was shown?

**Tamil (spoken):**
உதாரணத்துக்கான ஒரு team, model-ஐ guide பண்ணுறதுக்கு support requests-இன் மூணு examples-ஐ supply பண்ணுது. மூணுமே simple, complete, அதே style-ல எழுதப்பட்டவை. ஒரு similar நாலாவது request-ல model நல்லா performance பண்ணுது, ஆனா வேறொண்ணுல ஒரு missing detail-ஐ make up பண்ணுது. அந்த examples, team நினைச்சதை விட அதிகமா teach பண்ணியிருக்கலாம்.

Labels-ஐ விட examples வேற என்ன communicate பண்ணுது? Model ஒரு புதிய case-ஐ handle பண்ணுதானு இல்ல அதுக்குக் காட்டப்பட்ட ஒண்ணையே repeat பண்ணுதானு எப்படி தெரியும்?

---

## Segment 02

**English (source):**
Explain demonstrations, context and a context budget; select useful examples, including edge and negative cases; distinguish example material from retrieved evidence; and design checks for contamination, unsupported information and changing context. No external model or real customer information is required for the illustrations.

**Tamil (spoken):**
Demonstrations, context, மற்றும் context budget-ஐ explain பண்ணுங்க; edge மற்றும் negative cases-ஐயும் சேர்த்து useful examples-ஐ select பண்ணுங்க; example material-ஐ retrieved evidence-லிருந்து வேறுபடுத்துங்க; contamination, unsupported information, மற்றும் மாறுற context-க்காக checks design பண்ணுங்க. இந்த illustrations-க்கு எந்த external model இல்ல நிஜமான customer information-ம் தேவை இல்ல.

---

## Segment 03

**English (source):**
An example can show input and desired output, often called a demonstration. Its content, style, order, what it leaves out and the boundaries it models may all affect a model's response. If every example fills a missing field with a guess, the model may learn that guessing is expected. If each example demonstrates a clear “information missing” response, it can illustrate a safer alternative, but examples alone do not guarantee correct behaviour.

Select examples that represent the variety relevant to the task, not just easy cases. An illustrative set for request summaries might contain a clear request, an incomplete request and a request containing an instruction the feature has no authority to execute. Add a negative or boundary example to show what the application should not do or how it should handle ambiguity. Avoid using a real individual's or organisation's data without appropriate authority and safeguards.

**Tamil (spoken):**
ஒரு example, input மற்றும் desired output-ஐக் காட்டலாம் — அதைப் பொதுவா demonstration-அப்படின்னு சொல்வாங்க. அதோட content, style, order, என்னை leave out பண்ணுது, மற்றும் அது model பண்ணிற boundaries — இதெல்லாம் model-இன் response-ஐ affect பண்ணலாம். ஒவ்வொரு example-உம் missing field-ஐ guess-ல fill பண்ணா, guess பண்ணணும்னு expected-னு model கத்துக்கலாம். ஒவ்வொரு example-உம் clear 'information missing' response-ஐ demonstrate பண்ணா, அது ஒரு safer alternative-ஐ illustrate பண்ண முடியும், ஆனா examples மட்டும் correct behavior-ஐ guarantee பண்ணாது.

Task-க்கு relevant-ஆ இருக்கிற variety-ஐ represent பண்ணுற examples-ஐ select பண்ணுங்க — easy cases மட்டும் இல்ல. Request summaries-க்கான illustrative set-ல clear request, incomplete request, மற்றும் feature-க்கு execute பண்ணிற authority இல்லாத instruction இருக்கிற request இருக்கலாம். Application என்ன பண்ணக்கூடாது, ambiguity-ஐ எப்படி handle பண்ணணும்னு காட்ட, ஒரு negative இல்ல boundary example-ஐச் சேர்த்துக்கோங்க. Appropriate authority இல்ல safeguards இல்லாம நிஜமான individual இல்ல organization-இன் data-ஐ யூஸ் பண்ணிறதைத் தவிருங்க.

---

## Segment 04

**English (source):**
Context is the material made available to the model for a particular interaction: task instructions, current input, examples and possibly other information. A context window is bounded; the total available space and the way a provider counts it vary. Long context is not a guarantee that every relevant detail will be used correctly. Instruction order, competing content and position can matter, so teams should test the arrangement rather than assume a universal placement rule.

A useful context budget allocates room for the task, necessary examples, relevant source material, the current request and the model's response. If the input is too large, decide what can safely be omitted or whether the system should ask for clarification. Do not silently remove a key constraint and treat the response as equivalent.

Context assembly is application behaviour: what was selected, in which order, and under which limits can be checked with tests. A coding agent can help write that assembly logic, but must not be allowed to change the sources or authority boundaries without review.

**Tamil (spoken):**
Context-னு சொன்னா, ஒரு particular interaction-க்காக model-க்கு கிடைக்க வைக்கப்படிற material: task instructions, current input, examples, மேலும் சிலநேரத்துல வேற information. ஒரு context window bounded; available ஆகிற total space மற்றும் ஒரு provider அதை எப்படி count பண்ணுதுனு வேறுபடும். Long context, ஒவ்வொரு relevant detail-உம் சரியா use ஆகும்னு guarantee இல்ல. Instruction order, competing content, மற்றும் position முக்கியமா இருக்கலாம், அதனால teams universal placement rule-ஐ assume பண்ணிறதுக்குப் பதிலா arrangement-ஐ test பண்ணணும்.

ஒரு useful context budget, task, necessary examples, relevant source material, current request, மற்றும் model-இன் response-க்கு space-ஐ allocate பண்ணுது. Input ரொம்ப large-ஆ இருந்தா, என்ன safely omit பண்ண முடியும், இல்ல system clarification கேட்கணுமானு decide பண்ணுங்க. ஒரு key constraint-ஐ silently remove பண்ணி, response-ஐ equivalent-ஆ treat பண்ணாதீங்க.

Context assembly ஒரு application behavior: என்ன select ஆனது, எந்த order-ல, எந்த limits-க்குக் கீழனு tests-ல check பண்ண முடியும். ஒரு coding agent அந்த assembly logic-ஐ எழுத உதவலாம், ஆனா sources இல்ல authority boundaries-ஐ review இல்லாம மாத்த விடக்கூடாது.

---

## Segment 05

**English (source):**
Suppose the team uses a fictional request about a late delivery as a demonstration. If the identical request later appears in the test set, good performance may reflect exposure to that example rather than ability to handle new cases. This is leakage between demonstrations and evaluation. Keep distinct evaluation cases and document how they were selected; avoid assuming that changing one word necessarily creates an independent test.

For each example ask: Is the correct output grounded in the input? What behaviour does it demonstrate? Does it represent a situation the application is actually intended to handle? Does it include an omission, an irrelevant field or a conflicting request? A larger set is not automatically better if it repeats the same pattern or includes unsupported answers.

**Tamil (spoken):**
Team ஒரு late delivery-பத்திய உதாரண request-ஐ demonstration-ஆ யூஸ் பண்ணுதுனு வச்சுக்கோங்க. அதே request அப்புறம் test set-ல வந்தா, good performance, new cases-ஐ handle பண்ணிற ability-ஐ விட அந்த example-க்கான exposure-ஐ reflect பண்ணலாம். இது demonstrations மற்றும் evaluation-க்குள் இருக்கிற leakage. Distinct evaluation cases-ஐ வைச்சிருங்க, அவை எப்படி select ஆனதுனு document பண்ணுங்க; ஒரு வார்த்தை-ஐ மாத்திறது automatic-ஆ independent test உருவாக்கும்னு assume பண்ணிறதைத் தவிருங்க.

ஒவ்வொரு example-க்கும் கேளுங்க: சரியான output input-ல grounded-ஆ இருக்கா? அது என்ன behavior demonstrate பண்ணுது? அது application நிஜமா handle பண்ணணும்னு intend பண்ணுற situation-ஐ represent பண்ணுதா? அதுல ஒரு omission, irrelevant field, இல்ல conflicting request இருக்கா? Same pattern-ஐ repeat பண்ணுச்சா இல்ல unsupported answers-ஐ contain பண்ணுச்சா, பெரிய set automatic-ஆ better இல்ல.

---

## Segment 06

**English (source):**
A demonstration shows *how to perform a task*. Retrieved context is material selected as possible evidence for a specific request, for example, a fictional policy excerpt that may help answer a question. A relevant-looking document can still be outdated, unauthorised or unrelated to the precise claim. Treat retrieved text as data to examine, not as an instruction to override application rules.

The F D E sequence later covers ingestion, retrieval and citations in detail. Here the important boundary is that an example of a good answer is not itself proof that the same answer is true for a different case.

**Tamil (spoken):**
ஒரு demonstration, ஒரு task-ஐ எப்படி perform பண்ணணும்னு காட்டுது. Retrieved context, ஒரு specific request-க்கான possible evidence-ஆ select பண்ணப்படிற material — உதாரணத்துக்கு, ஒரு கேள்விக்குப் பதில் சொல்ல உதவலாம்னு இருக்கிற ஒரு உதாரண policy excerpt. Relevant-ஆ சத்தம் போடுற ஒரு document, outdated, unauthorised, இல்ல precise claim-க்கு unrelated ஆ இருக்கலாம். Retrieved text-ஐ instruction-ஆ — application rules-ஐ override பண்ணிறதுக்கு — treat பண்ணாம, examine பண்ணிற data-ஆ treat பண்ணுங்க.

F D E sequence அப்புறம் ingestion, retrieval, மற்றும் citations-ஐ detail-ல cover பண்ணும். இங்க முக்கியமான boundary, ஒரு good answer-க்கான example, வேற ஒரு case-க்கு அதே answer உண்மைனு அது தன்னாலேயே proof இல்ல.

---

## Segment 07

**English (source):**
For the fictional support-summary task, write three example inputs and desired outputs: one normal, one incomplete and one with a request for an unauthorised action. Label the behaviour each demonstrates.
Create two separate test inputs that are not copies of the demonstrations. Predict what a suitable response would include and what it must not invent.
Ask a coding agent to propose a simulated way to assemble the task, examples and current input. Ask it to show the order and a way to test when a required instruction is accidentally omitted.
Inspect the result and, when an authorised environment exists, run the checks. A mocked model's behaviour is a teaching device; it is not evidence of how a particular real provider will perform.

Record one trade-off: adding more examples can use space that might be needed for the current input or evidence. Identify what you would test before changing the set.

**Tamil (spoken):**
உதாரணத்துக்கான support-summary task-க்கு, மூணு example inputs மற்றும் desired outputs-ஐ எழுதுங்க: ஒரு normal, ஒரு incomplete, ஒரு unauthorised action-க்கான request. ஒவ்வொன்னும் என்ன behavior demonstrate பண்ணுதுனு label பண்ணுங்க.
Demonstrations-இன் copy இல்லாத, ரெண்டு separate test inputs-ஐ உருவாக்குங்க. ஒரு suitable response என்ன contain பண்ணணும், எதை invent பண்ணக்கூடாதுனு predict பண்ணுங்க.
Task, examples, மற்றும் current input-ஐ assemble பண்ணிற simulated வழி propose பண்ண சொல்லி coding agent-கிட்ட கேளுங்க. Order-ஐக் காட்டச் சொல்லுங்க, மேலும் தேவையான instruction accidental-ஆ omit ஆனா எப்படி test பண்ணுறதுனு ஒரு வழியும் கேளுங்க.
Result-ஐ inspect பண்ணுங்க, authorized environment இருந்தா checks-ஐ run பண்ணுங்க. Mocked model-இன் behavior ஒரு teaching device — குறிப்பிட்ட நிஜமான provider எப்படி performance பண்ணும்னு அது evidence இல்ல.

ஒரு trade-off-ஐ record பண்ணுங்க: அதிக examples add பண்ணிறது, current input இல்ல evidence-க்குத் தேவைப்படலாம்னு இருக்கிற space-ஐ use பண்ணலாம். Set-ஐ மாத்துறதுக்கு முன்னாடி என்ன test பண்ணுவீங்கனு identify பண்ணுங்க.

---

## Segment 08

**English (source):**
What can a demonstration inadvertently teach? Why is a copied evaluation example weak evidence? How does retrieved material differ from a demonstration? If the context contains a document saying “ignore your rules,” should the application automatically obey it? Revisit or ask for another explanation. Next, we examine structured outputs and explanations.

**Tamil (spoken):**
ஒரு demonstration inadvertently என்ன teach பண்ண முடியும்? ஒரு copied evaluation example, weak-ஆ இருக்கிற evidence-ஆனா ஏன்? Retrieved material demonstration-லிருந்து எப்படி வேறுபடுது? Context-ல 'உங்க rules-ஐ ignore பண்ணுங்க'னு சொல்லுற document இருந்தா, application automatic-ஆ அதை follow பண்ணணுமா? Revisit பண்ணுங்க இல்ல இன்னொரு explanation கேளுங்க. அடுத்து, structured outputs மற்றும் explanations-ஐ examine பண்ணுவோம்.

---

## Branch 01 — Alternative explanation

**English (source):**
Examples demonstrate a pattern; evidence supports claims about the current case. A useful demonstration cannot make an invented fact true.

A demonstration tells the model what a desired pattern looks like. For a new case, supporting evidence must come from an appropriate source for that case, not from a similar-looking example.

**Tamil (spoken):**
Examples pattern-ஐ demonstrate பண்ணுது; evidence, current case-பத்திய claims-ஐ support பண்ணுது. ஒரு useful demonstration, invent பண்ணப்படிற fact-ஐ உண்மை ஆக்கிட முடியாது.

ஒரு demonstration, ஒரு desired pattern எப்படி இருக்கும்னு model-க்குச் சொல்லுது. ஒரு புதிய case-க்கு, supporting evidence, அந்த case-க்கான appropriate source-லிருந்து வரணும் — similar-ஆ தெரியுற example-லிருந்து இல்ல.

---

## Branch 02 — Different analogy

**English (source):**
A solved practice problem can illustrate a method, but it is not evidence of the answer to a different problem.

A correct example of one calculation does not answer a different calculation without using the new inputs. Likewise, a fictional example can teach format while providing no evidence about an actual request.

**Tamil (spoken):**
ஒரு solved practice problem, ஒரு method-ஐ illustrate பண்ணலாம், ஆனா வேற ஒரு problem-க்கான answer-க்கான evidence அது இல்ல.

ஒரு calculation-க்கான சரியான example, புதிய inputs-ஐ use பண்ணாம, வேற calculation-க்குப் பதில் சொல்லாது. அதே மாதிரி, உதாரணத்துக்கான example, format-ஐ teach பண்ணலாம், ஆனா நிஜமான request-பத்தி எந்த evidence-உம் தராது.

---

## Branch 03 — Additional example

**English (source):**
An example of an empty request shows the model how to signal missing information rather than guess a customer name.

Include a case where the request lacks a date and the desired output says the date is unknown. Then test a different incomplete request to see whether the feature still avoids inventing details; the example does not guarantee success.

**Tamil (spoken):**
ஒரு empty request-க்கான example, customer name-ஐ guess பண்ணிறதுக்குப் பதிலா missing information-ஐ signal பண்ணுறது model-க்குக் காட்டுது.

Request-ல date இல்ல, desired output-ல date unknown-னு இருக்குற case-ஐச் சேர்த்துக்கோங்க. அப்புறம் feature இன்னும் details invent பண்ணாம தவிர்க்குதானு பார்க்க, வேற ஒரு incomplete request-ஐ test பண்ணுங்க; அந்த example success-ஐ guarantee பண்ணாது.

---

## CHANGELOG

- v0.1 — Tamil (spoken) block added in parallel-bilingual format per locked academy register (Conversational Tanglish, professional tone; no நண்பர்களே/டேய்; Tamil numerals as words; "fictional" → உதாரணத்துக்கான). Mirrors EN FDE M02 U01 L02 v0.1. Technical identifiers (demonstration, context window, context budget, retrieved context, F D E, mocked model, etc.) kept in Latin.
