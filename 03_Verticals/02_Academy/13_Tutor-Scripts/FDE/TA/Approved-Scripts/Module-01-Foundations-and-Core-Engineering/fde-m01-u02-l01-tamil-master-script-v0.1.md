# FDE M01 U02 L01 — Tamil Master Script (Parallel Bilingual)

> Internal identifier only — not spoken. Each segment below gives the verbatim English source
> followed by the Tamil (spoken) block voiced by Pallavi (ta-IN-PallaviNeural).
> Audio uses the Tamil block only. Mirrors EN FDE M01 U02 L01 v0.1.

---

## Segment 01

**English (source):**
Suppose a fictional case-summary screen asks another component for a record. The request and response must be understood by both sides. A plausible answer is not enough if the wrong person can access it or if a failure is disguised as success.

**Tamil (spoken):**
உதாரணத்துக்கான ஒரு case-summary screen, ஒரு record-க்காக வேற ஒரு component-கிட்ட கேக்குதுனு வச்சுக்கோங்க. Request மற்றும் response-ஐ ரெண்டு பக்கமும் புரிஞ்சுக்கணும். தப்பான ஆளுக்கு access இருந்தா இல்ல ஒரு failure success-ஆ disguise ஆனா, plausible-ஆ இருக்கிற பதில் போதாது.

---

## Segment 02

**English (source):**
An A P I is an agreed way for software components to interact. With H T T P, a client sends a request to a server and receives a response. A request has a method, a path, headers and sometimes a body. The response has a status, headers and possibly a body. H T T P S protects communication in transit through T L S when properly configured. It does not itself prove that a caller is authorised or that data is safe everywhere.

A contract describes the operation, inputs, outputs, errors and authorisation. A case identifier may identify a record, but it does not grant permission to see it.

**Tamil (spoken):**
A P I-னு சொன்னா, software components interact பண்ணிறதுக்கான ஒரு agreed வழி. H T T P-ல, ஒரு client, ஒரு server-க்கு request அனுப்பி response receive பண்ணுது. ஒரு request-க்கு method, path, headers, சிலநேரத்துல body இருக்கும். Response-க்கு status, headers, மேலும் body இருக்கலாம். H T T P S, properly configured ஆ இருந்தா, T L S-மூலமா transit-ல இருக்கிற communication-ஐ protect பண்ணுது. ஒரு caller authorized-ஆ இருக்கானு இல்ல data எல்லா இடத்துலயும் safe-ஆ இருக்கானு அது தன்னாலேயே நிரூபிக்காது.

ஒரு contract, operation, inputs, outputs, errors, மற்றும் authorisation-ஐ describe பண்ணுது. ஒரு case identifier ஒரு record-ஐ identify பண்ணலாம், ஆனா அதைப் பார்க்க permission-ஐ அது கொடுக்காது.

---

## Segment 03

**English (source):**
Status codes communicate the result under the application's contract. Two hundred generally indicates success; four hundred can indicate a malformed request; four hundred and four indicates a resource is not found. Four hundred and twenty-two is commonly used for well-formed input that cannot be processed. Five hundred indicates an unexpected server error, and five hundred and three a temporarily unavailable service. Frameworks and contracts differ, so check the actual design.

A safe response can provide a useful error code and request identifier without exposing credentials, stack traces, private records or internal addresses. Logs also need appropriate privacy and access controls.

**Tamil (spoken):**
Status codes, application-இன் contract-க்கீழ result-ஐ communicate பண்ணுது. இருநூறு பொதுவா success-ஐ indicate பண்ணுது; நானூறு ஒரு malformed request-ஐ indicate பண்ணலாம்; நானூறு நான்கு ஒரு resource find ஆகலனு indicate பண்ணுது. நானூறு இருபத்து இரண்டு, process பண்ண முடியாத well-formed input-க்கு commonly used. ஐநூறு ஒரு unexpected server error-ஐ indicate பண்ணுது, ஐநூறு மூணு ஒரு temporarily unavailable service-ஐ. Frameworks மற்றும் contracts வித்தியாசப்படும், அதனால நிஜமான design-ஐ check பண்ணுங்க.

ஒரு safe response, credentials, stack traces, private records, இல்ல internal addresses-ஐ expose பண்ணாம, useful error code மற்றும் request identifier-ஐ provide பண்ண முடியும். Logs-க்கும் appropriate privacy மற்றும் access controls வேண்டும்.

---

## Segment 04

**English (source):**
For our fictional endpoint, require a non-empty case identifier, obtain a record through a separate component and return a defined response. Check missing and wrong-type identifiers, an unknown case and a simulated dependency outage. An unknown identifier must not accidentally return someone else's case.

Separate the handler that receives and maps requests, the service logic that performs the application task, and the adapter that talks to another system. This can make testing and replacement easier, but a diagram alone does not prove controls work.

**Tamil (spoken):**
நம்ம உதாரண endpoint-க்கு, non-empty case identifier-ஐ require பண்ணி, separate component-மூலமா record-ஐ obtain பண்ணி, defined response return பண்ணுங்க. Missing மற்றும் wrong-type identifiers, unknown case, மற்றும் simulated dependency outage-ஐ check பண்ணுங்க. Unknown identifier, accidental-ஆ வேற ஒருத்தரோட case-ஐ return பண்ணக்கூடாது.

Request receive பண்ணி map பண்ணிற handler, application task-ஐ perform பண்ணிற service logic, மற்றும் வேற system-க்குப் பேசிற adapter-ஐ separate பண்ணுங்க. இது testing மற்றும் replacement-ஐ எளிதாக்கலாம், ஆனா ஒரு diagram மட்டும் controls வேலை செய்யுதுனு நிரூபிக்காது.

---

## Segment 05

**English (source):**
Ask an agent to explain the fictional request and propose a small mock service and tests. Inspect the boundaries and permissions. In an authorised environment, compare actual results with the expected success and failure responses. Do not assume a live server, a real customer record or production security from a mock.

**Tamil (spoken):**
உதாரணத்துக்கான request-ஐ explain பண்ணவும் ஒரு சின்ன mock service மற்றும் tests propose பண்ணவும் agent-கிட்ட கேளுங்க. Boundaries மற்றும் permissions-ஐ inspect பண்ணுங்க. Authorized environment-ல, actual results-ஐ expected success மற்றும் failure responses-ோட compare பண்ணுங்க. Mock-லிருந்து live server, நிஜமான customer record, இல்ல production security-ஐ assume பண்ணாதீங்க.

---

## Branch 01 — Alternative explanation

**English (source):**
A request says what one component asks for. A contract also defines who can ask, what comes back and what happens when the request cannot be fulfilled.

The contract should describe the expected response for an allowed request, an invalid input and an unavailable dependency. An identifier helps locate the requested case, but the application still needs to check the caller’s permission.

**Tamil (spoken):**
ஒரு request, ஒரு component என்ன கேக்குதுனு சொல்லுது. ஒரு contract, யார் கேட்க முடியும், என்ன back வருது, request fulfill பண்ண முடியலைனா என்ன ஆகும்னும் define பண்ணுது.

Contract, allowed request, invalid input, மற்றும் unavailable dependency-க்கு expected response-ஐ describe பண்ணணும். ஒரு identifier, request பண்ணப்படிற case-ஐ locate பண்ண உதவுது, ஆனா application caller-இன் permission-ஐ check பண்ணிறதை இன்னும் செய்யணும்.

---

## Branch 02 — Different analogy

**English (source):**
A delivery receipt can say a package arrived, but it cannot prove that the recipient was authorised to open it. Likewise, a successful transport response does not establish permission.

Even a properly delivered package may have been sent to someone without authority to inspect its contents. A service therefore needs separate access checks and safe data handling, not merely protected transport.

**Tamil (spoken):**
ஒரு delivery receipt, ஒரு package வந்துச்சுனு சொல்லலாம், ஆனா recipient-க்கு அதைத் திறக்க authorized-ஆ இருந்தாங்கனு நிரூபிக்க முடியாது. அதே மாதிரி, ஒரு successful transport response permission-ஐ establish பண்ணாது.

சரியா deliver ஆன package கூட, அதோட contents-ஐ inspect பண்ணிற authority இல்லாத ஒருவருக்கு அனுப்பப்பட்டிருக்கலாம். அதனால ஒரு service-க்கு, protected transport மட்டும் இல்லாம, separate access checks மற்றும் safe data handling வேண்டும்.

---

## Branch 03 — Additional example

**English (source):**
A fictional service returns a temporary-unavailability status when its mock dependency fails. That is a reported mock behaviour, not proof of live service resilience.

Ask what the caller actually sees when the mock dependency is unavailable and whether private diagnostic details are withheld. A test in a fictional environment can examine that behaviour, not establish a live system’s controls.

**Tamil (spoken):**
உதாரணத்துக்கான ஒரு service, அதோட mock dependency fail ஆனா temporary-unavailability status return பண்ணுது. அது reported mock behavior — live service resilience-க்கான proof இல்ல.

Mock dependency unavailable ஆனா caller நிஜமா என்ன பார்க்கிறார், private diagnostic details withhold ஆகுதானு கேளுங்க. உதாரணத்துக்கான environment-ல இருக்கிற ஒரு test, அந்த behavior-ஐ examine பண்ண முடியும், live system-இன் controls-ஐ establish பண்ண முடியாது.

---

## CHANGELOG

- v0.1 — Tamil (spoken) block added in parallel-bilingual format per locked academy register (Conversational Tanglish, professional tone; no நண்பர்களே/டேய்; Tamil numerals as words; "fictional" → உதாரணத்துக்கான). Mirrors EN FDE M01 U02 L01 v0.1. Technical identifiers (A P I, H T T P, H T T P S, T L S, status codes, mock, adapter, etc.) kept in Latin.
