---
title: FDE-F5.1.3 — Success Criteria and Scope — ஆசிரியர் ஸ்கிரிப்ட் (தமிழ்) (Malayalam)
lesson_id: FDE-F5.1.3
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 3
language: ml
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 10, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.1.3_Success-Criteria-and-Scope.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)
---


# ஆசிரியர் ஸ்கிரிப்ட் — F D E-F5.1.3: success criteria மற்றும் scope (Malayalam)

> **ഈ ஸ்கிரிப்ட் എന്ത് செய்கிறது:** F D E Programme, Strand F5, Unit 10, Lesson 3 — success criteria மற்றும் scope கற்பிக்கிறது. ஒரு மாணவருடன் உரையாடும் ஆசிரியர் நடையில். விளக்கம், தொடர்பு, கோட் உதாரணங்கள் மூலம் ഈ பொருளை உண்மையில் உணர வைக்கிறது.
>
> **பயன்பாடு:** പ്രധാന ஸ்கிரிப்ட்தான் முதல் கற்பித்தல். விருப்ப ஸ்கிரிப்ட்கள் branching points-இல் மாணவருக்கு வேறு கோணம் தேவைப்படும்போது செயல்படுத்தப்படும். கோட் உதாரணங்கள் அனைத்து மொழி பதிப்புகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## പ്രധാന ஸ்கிரிப்ட்

### തുടക്കം — எல்லாம் அளவிடப்பட்டது, ஒன்றும் நகரவில்லை

ஒரு pilot முடிகிறது. ஒவ்வொரு acceptance test-ம் pass ஆகிறது: screens ആണ്, data load ஆகிறது, reports generate ஆகின்றன, smoke tests green, defect count tolerance-ലേക്ക്ள், customer-இன் project manager sign செய்கிறார். Delivery இரண்டு organisations-இலும் successful എൻ്റെறு recorded ஆகிறது.

ஆறு மாதங்களுக்குப் பிறகு யாரும் பயன்படுத்துவதில்லை.

Post-mortem — வேறு காரணத்திற்காக நடத்தப்படுகிறது — அது மேம்படுத்த வேண்டிய process மாறாமல் இருப்பதைக் கண்டறிகிறது. Reconciliation இன்னும் இரண்டு நாட்கள் எடுக்கிறது, ஏனெனில் புதிய system முதல் export-നെ ஒத்த இரண்டாவது export-നെ സൃഷ്ടിക്കാൻுகிறது, அதை முதல் export-உடன் கைமுறையாக matching ചെയ്യാൻ வேண்டும். அது நீக்க வேண்டிய workaround ஒரு புதிய உறுப்பினரைப் பெற்றுள்ளது: old spreadsheet இன்னும் maintained, இப்போது புதிய system-இலிருந்து fed.

Acceptance record-இல் ഏത്வும் தவறாக இல்லை. System, acceptance tests சொன்னதைச் செய்தது. Missing എൻ്റെனவென்றால் வேறு வகை criterion — **discovery-இல் கண்டறியப்பட்ட செலவு** நகர்ந்ததா എൻ്റെறு கேட்கும் — அதை யாரும் எழுதவில்லை, acceptance tests specification-ஐப் பொறுத்து அமைந்ததால், specification features-നെ listing செய்ததால்.

மூன்று காரணங்கள், அவை compound ஆகின்றன:

| காரணம் | Mechanism |
|---|---|
| Criteria build-ஐப் பொறுத்து அமைந்தது, problem-നെ അല്ല | Acceptance tests specification-നെ mirror ചെയ്യുന്നു, specification capabilities listing செய்கிறது |
| Problem measurable ആയി கூறப்படவில்லை | F5.1.1-இன் ஒழுக்கம் skip செய்யப்பட்டது, success criterion எழுத ഏത്வும் இல்லை |
| Sign-off terminal event ആയി treatment செய்யப்பட்டது | Engagement evidence moment-இல் close ஆகிறது, அது தவறான தருணம் |

> **Delivery team fail ചെയ്യാൻ முடியாத criterion criterion അല്ല. எல்லா reasonable implementation-ம் pass ചെയ്യാൻும் എൻ്റെறால், அது completion measure செய்கிறது, value അല്ല.**

[BRANCH: "acceptance-ലേക്ക്ம் success-ലേക്ക്ம் வித்தியாசம் എന്ത്? ஒன்றுதான் போலத் தெரிகிறது."]
→ விருப்பம் 1: analogy

### மூன்று வகை criteria, success ஒன்று மட்டுமே

Professional engagement மூன்று tiers-இல் criteria எழுதுகிறது, hook-இல் முதல் மட்டுமே எழுதப்பட்டது:

| Tier | கேள்வி | யார் எழுதுகிறார்கள் | உதாரணம் form |
|---|---|---|---|
| **Acceptance** | capability specified ആയി வேலை செய்கிறதா? | Delivery, customer-உடன் agree செய்து | "phone-ல் capture செய்யப்பட்ட count manager-இன் view-இல் அதே session-இல் appears" |
| **Adoption** | intended people, intended way-இல் பயன்படுத்தப்படுகிறதா? | Delivery plus operations | "பதினைந்து consecutive working days, 80% visits system-ல் recorded, after the fact അല്ല" |
| **Outcome** | discovery-இல் கண்டறியப்பட்ட செலவு நகர்ந்ததா? | Customer, delivery-இன் உதவியுடன் | "month-end reconciliation two person-days-இலிருந்து half a day-க்கு கீழே falls" |

மூன்றாவது tier customer participation தேவைப்படும் ஒன்று, குழுக்கள் avoid ചെയ്യാൻும் ஒன்று, ஏனெனில் அது முழுமையாக அவர்கள் control-ലേക്ക്ள் இல்லை. ആ avoidance defect. **Outcome criterion share, attribute, conditions-உக்கு subject ஆகலாம் — ஆனால் அது இருக்க வேண்டும், ഇല്ലயென்றால் engagement-இல் யாரும் பின்னர் கேட்கும் ஒரே ചോദ്യംக்கு பதில் சொல்ல வழி இல்லை.**

இரண்டாவது tier மிக அடிக்கடி முழுவதும் omitted, அது diagnostic: acceptance pass மற்றும் adoption fail ചെയ്യാൻும் system-இல் acceptance tests பார்க்க முடியாத problem உள்ளது — fit ചെയ്യാൻாத workflow, training gap, edge case block ചെയ്യാൻும் permission.

### criterion பயன்படுத்தத்தக்கதாக்குவது

ഞാൻகு properties, criterion அவற்றில் ஏதேனும் ஒன்று இல்லாவிட்டால் close-இல் argue செய்யப்படும்:

| Property | Test | Failing உதாரணம் |
|---|---|---|
| **Observable** | யாரோ பார்த்து decide ചെയ്യാൻ முடியும் | "process more efficient" |
| **Attributed** | data source பெயரிடப்பட்டு | "Users happier" |
| **Thresholded** | எண் மற்றும் comparison | "Reconciliation improves" |
| **Dated** | measure செய்யப்படும் window | "Eventually, reconciliation faster" |

வலது column-இல் உள்ள weak forms ஒரு அம்சத்தை share ചെയ്യുന്നു: அவை எல்லாம் dispute ചെയ്യാൻ முடியாத, verify ചെയ്യാൻ முடியாத statements. ആ கலவை வாக்கியத்தின் தவறு അല്ല; speaker உறுதிப்பாடு achievable എൻ്റെறு உறுதியாக இல்லாதபோது language എന്ത് செய்கிறது എൻ്റെபது இது. **Fail செய்யக்പോലുംிய criterion எழுதுவது courage-ஆன செயல், அது முழு வேலை.**

### outcome-க்கு தேவையான இரண்டு comparisons

Baseline இல்லாத outcome criterion measurable അല്ല, counterfactual இல்லாதது uninterpretable:

| Element | ஏன் | குறைந்த செலவு version |
|---|---|---|
| **Baseline** | முன் உள்ள எண் | change-க்கு முன் இரண்டு வாரங்கள் measure ചെയ്യാൻுங்கள், தோராயமாகவே |
| **Counterfactual** | இல்லாமலேயே എന്ത് நடந்திருக்கும் | trend, comparable site, அல்லது மற்றொரு குழுவில் அதே process |

Counterfactual, close-இல் மிக சாதாரண challenge-നെ protect செய்கிறது: "அது இப்படியே மேம்பட்டிருக்கும்." Process worsening trend இருந்தால், அதை flatten ചെയ്യാൻும் improvement യഥാർത്ഥ result — trend recorded ஆகியிருந்தால் மட்டுமே visible. மற்றொரு குழு அதே process unchanged ആയി வைத்திருந்தால், ആ குழு comparison.

இரண்டும் இல்லாத இடத்தில், honest statement claim-இல் limitation, முன்പോലും்டியே ആ limitation எழுதுவது எதையும் செலவிடாது, பின்னர் credibility protect செய்கிறது.

### முடிந்த நிலை definition, customer-இன் மொழியில்

Engagement தொடக்கத்தில் பயன்படுத்தத்தக்க ஒழுக்கம் customer-നെ finished state-നെ அவரது மொழியில் விவரிக்கச் சொல்வது, பின்னர் numbers-உடன் ஒரு paragraph ആയി எழுதி அவருக்குத் திருப்பி அனுப்புவது.

| Vague | Rewritten |
|---|---|
| "A working system that staff can use" | "ഏത് working day-இலும், field staff member phone-ல் visit record ചെയ്യാൻ முடியும், manager hour-ലേക്ക്ள் count பார்க்க முடியும், month-end reconciliation manual matching தேவையில்லை, ஒரு territory, eight weeks" |
| "Pilot-ready" | "Sponsor-க்கு demonstrable, real team-നെ அவர்கள் சொந்த data-உடன் onboard ചെയ്യാൻ முடியும், operators ordinary day unassisted ആയി நடத்த முடியும், hosted deployment-இல்" |

வலது column-இல் left-இல் இல்லாத ஒரு பண்பு உள்ளது: meeting-இல் இல்லாத ஒருவர் check ചെയ്യാൻ முடியும். Customer-இன் own staff-உடன் contact-നെ survive ചെയ്യാൻ "done" എൻ്റെபது അതിനെக் குறிக்க வேண்டும், அவர்கள் அதை ശരിயாக வாசிப்பார்கள்.

### Scope மூன்று zones

Scope வழக்கமாக included എന്ത് എൻ്റെற list ആയി எழுதப்படுகிறது, அது half document. மற்ற half boundary, boundary மூன்று zones கொண்டுள்ளது:

| Zone | அர்த்தம் | Artefact |
|---|---|---|
| **In** | ഈ engagement-க்கு commit செய்யப்பட்டது | acceptance criteria-உடன் delta table |
| **Deferred** | necessary-என agree செய்யப்பட்டது, இப்போது இல்லை, revisiting trigger-உடன் | deferral register |
| **Dropped** | செய்யப்படவில்லை, அதன் காரணம் | ஒவ்வொன்றும் ஒரு line, அதே document-இல் |

நடு zone scope negotiable ആയി ஆக்குகிறது, adversarial இல்லாமல், refusal-നെ sequence ആയി மாற்றுவதன் மூலம். "We are not doing that" competence அல்லது commitment பற்றிய வாதத்தை அழைக்கிறது. "That is deferred until reconciliation stable, trigger இங்கே" trigger பற்றிய வாதத்தை அழைக்கிறது, அது நல்ல வாதம்.

மூன்றாவது zone harder, தோன்றுவதை விட முக்கியமானது. காரணத்துடன் recorded dropped item, month two-இல் அதே உரையாடல் recurring செய்வதை நிறுத்துகிறது. Forgotten ആയി dropped item omission ஆகிறது, neglect-உடன் indistinguishable, மோசமான நேரத்தில் discovered ஆகிறது.

### deferral register

Register ഞാൻகு columns-இன் table, ഞാൻகாவதுதான் honest ആയി வைக்கிறது:

| Item | Why not now | Trigger revisit | Start-க்கு முன் എന്ത് உண்மை |
|---|---|---|---|
| Governance depth, e.g. fine-grained audit views | day run தேவையில்லை; need evidence இன்னும் இல்லை | முதல் sponsor per-learner activity evidence கேட்கிறார் | sponsor request, defined audit question |
| Bulk onboarding மற்றும் exports | Pilot size தேவையில்லை; operator single enrolments செய்யலாம் | ஐம்பது learners அல்லது இரண்டாவது cohort | operator workflow-இல் measured capacity constraint |
| Erasure மற்றும் consent-withdrawal paths | Pilot evidence critical path-இல் இல்லை | യഥാർത്ഥ learner data accept செய்யப்படுவதற்கு முன் | retention schedule மற்றும் data map |

இரண்டு properties இதை professional instrument ആയി ஆக்குகின்றன, parking lot അല്ല. **ஒவ்வொரு deferral-ம் owner-facing காரணம்,** work விதமாக phrase செய்யப்பட்டு, effort அல்லது budget അല്ല. "Not needed to run a day" constraint பற்றிய professional statement. "We ran out of time" கடந்த காலத்தைப் பற்றிய statement, customer வேறு എന്ത് குறைக்கப்பட்டது എൻ്റെறு wonder ചെയ്യാൻ அழைக்கிறது.

**ஒவ்வொரு deferral-ம் risk ஆக முடியும், risk ஆக stated செய்யப்படுகிறது.** Pilot nonetheless சார்ந்திருக்கும் deferred item deferred അല്ല; hidden prerequisite, deferral clothes அணிந்தது. Test F5.1.2-இன் reversibility column: delta deferral covers எதையும் தொட்டால், deferral dependency, in-zone escalate ചെയ്യാൻ வேண்டும் அல்லது delta மாற வேண்டும்.

> **Deferred എൻ്റെபது trigger உடன் முடிவு. Forgotten എൻ്റെபது victim உடன் முடிவு.**

### pilot-க்கு "ready" എൻ്റെறால் എന്ത്

Pilot-இன் scope ஒரு distinct job கொண்டுள்ளது: **sufficient to produce evidence,** business run ചെയ്യാൻ sufficient അല്ല. அது ready-இன் workable definition தருகிறது, four capabilities ആയി feature list അല്ല:

| Capability | Test |
|---|---|
| **Demonstrable** | ஒருவர் core loop-നെ பத்து நிமிடங்களில் காட்ட முடியும், அவர் சொந்த data-உடன் |
| **Onboardable** | ஒரு real team sign up ചെയ്യാൻ முடியும், real data-உடன், delivery team இல்லாமல் |
| **Operable** | வேலை செய்பவர்கள் ordinary day unassisted ആയി complete ചെയ്യാൻ முடியும், one exception-உட்பட |
| **Hosted** | அது durable இடத்தில் runs, rollback மற்றும் backup-உடன், laptop-இல் അല്ല |

மூன்றாவது capability skip செய்யப்படும் ஒன்று, omission evidence-നെ கொல்கிறது: operators ഏത്வும் தவறானால் யாரையும் call ചെയ്യാൻ வேண்டிய pilot product-നെ measurement செய்கிறது, delivery team അല്ല.

### Scope creep வழக்கமாக scope ambiguity costume அணிந்தது

கடைசி structural point. பெரும்பாலான scope disputes customer mind change காரணமாக അല്ല; original scope பின்னர் வரும் request-നെ admit ചെയ്യാൻும் language-இல் எழுதப்பட்டதால்.

| Ambiguous | அது creep-നെ ஏன் அழைக்கிறது | Written instead |
|---|---|---|
| "Reporting" | ஒரு view-இலிருந்து analytics suite வரை ranges | "Two named views, listed, fields specified-உடன்" |
| "Integration with the accounting system" | export அல்லது bidirectional sync இருக்கலாம் | "06:00 daily one-way export, ഈ schema-இல்" |
| "Support for the pilot team" | undefined availability | "Named channel, ஒரு working day-ലേക്ക്ள் answered, pilot duration" |

Remedy தனக்காக அதிக detail അല്ല — **customer expectation மற்றும் உங்கள் expectation reasonably differ செய்யக்പോലുംிய items-இன் list, explicitly named.** Ambiguity drafting failure അല്ല, eliminate ചെയ്യാൻ வேண்டியது; locate மற்றும் price ചെയ്യാൻ வேண்டிய risk.

### முக்கியமான ஒன்று

> **Success evidence ആയി എന്ത് கணக்கிடும் എൻ്റെபதை result-നെ fond ആയി வைத்திருப்பதற்கு முன்பே எழுதுங்கள்.**

Hook-இல் pilot அது measured எதிலும் fail ஆகவில்லை, wrong things measure செய்வதின் definition. ஒவ்வொரு criterion-ம் specification-ஐப் பொறுத்து derived ஆனது, specification features-ஐப் பொறுத்து, ആ chain-இல் எங்கும் "reconciliation takes two days today" എൻ്റെற வாக்கியம் இல்லை.

ആ வாக்கியம் முழு apparatus. அதனுடன், criteria checkable ஆகின்றன, deferrals sequenced, sign-off delivery team compliance பற்றிய അല്ല, customer world பற்றிய claim ஆகிறது. அது இல்லாமல், கீழே உள்ள எல்லாம் well-formed, verifiable, எதையும் நோக்கமாகக் கொண்டிருக்கவில்லை.

### ഉപസംഹാരം — Unit U10 ഉപസംഹാരം

மூன்று ചോദ്യംகள்:

1. Acceptance success അല്ല. மூன்று tiers criteria உள்ளனவா, outcome tier customer participation ஏன் தேவை?
2. Criterion usable ஆக்கும் ഞാൻகு properties എന്ത്, fail ചെയ്യാൻ முடியாத criterion criterion അല്ല ஏன்?
3. Scope மூன்று zones. எது scope negotiable ஆக்குகிறது, adversarial இல்லாமல், எப்படி?

**Unit U10 முடிவு.** Interview, map, commit — evidence, cost, promise. **അടുത്തு: F5.2.1 — Audience-Specific Communication**, அதே commitment sponsor, operator, engineer-നെ explain ചെയ്യാൻ வேண்டும், வேறு எவரும் dispute ചെയ്യാൻும் ஒன்றை ஒருவருக்குச் சொல்லாமல்.

---

## விருப்பம் 1: ANALOGY

> **Trigger:** "acceptance-ലേക്ക്ம் success-ലേക്ക്ம் வித்தியாசம் എന്ത്? ஒன்றுதான் போலத் தெரிகிறது."
> **Purpose:** acceptance மற்றும் success-നെ car-purchase analogy-மூலம் விளக்குகிறது.
> **duration:** ~2 min

இப்படி சிந்தியுங்கள். நீங்கள் ஒரு காரை வாங்குகிறீர்கள். இரண்டு வெவ்வேறு ചോദ്യംகள்.

**Acceptance** கேள்வி: கார் வேலை செய்கிறதா? ஓட்ட முடியுமா? brakes wheels-നെ நிறுத்துகின்றனவா, engine start ஆகிறதா, lights வருகின்றனவா? இவை acceptance tests — verifiable, checkable, delivery team ஒவ்வொன்றையும் confirm செய்யலாம். "Brakes wheels-നെ நிறுத்துகின்றன" — யாரோ காருக்குச் சென்று pedal push செய்யலாம். அது acceptance criterion.

**Success** கேள்வி: கார் உங்கள் வாழ்க்கையை மாற்றியதா? commute குறைந்ததா? bus எடுப்பதை நிறுத்தினீர்களா? நேரத்தில் வந்தீர்களா? இவை outcome criteria — அவை *உங்கள்* participation measure ചെയ്യാൻ தேவைப்படுகின்றன. Factory floor-இலிருந்து அவற்றை check ചെയ്യാൻ முடியாது. உங்களைக் கேட்க வேண்டும்.

இப்போது ஒரு pilot கற்பனை ചെയ്യാൻுங்கள் — ஒவ்வொரு acceptance test-ம் pass ஆகிறது — கார் ஓடுகிறது, brakes வேலை ചെയ്യുന്നു, lights வருகின்றன — customer sign off செய்கிறார், six months பிறகு யாரும் பயன்படுத்துவதில்லை. ஏன்? யாரும் outcome criterion எழுதவில்லை: "commute time falls 90 minutes-இலிருந்து 30." Acceptance tests specification-ஐப் பொறுத்து derived ஆனது — "a car with four wheels and an engine" — specification features-ஐப் பொறுத்து derived ஆனது. ആ chain-இல் எங்கும் "commute takes 90 minutes today" എൻ്റെற வாக்கியம் இல்லை.

மூன்று tiers: acceptance (does it work), adoption (people intended way-இல் பயன்படுத்துகிறார்களா — நீங்கள் உண்மையில் கார் ஓட்டுகிறீர்களா, garage-இல் விடுவதில்லையா), outcome (commute time falls ஆனதா). இரண்டாவது tier மிக அடிக்கடி omitted, அது diagnostic: acceptance pass ஆன ஆனால் garage-இல் உள்ள கார் acceptance tests பார்க்க முடியாத problem கொண்டுள்ளது — seat uncomfortable, parking impossible, licence கிடைக்கவில்லை. அவை acceptance failures അല്ല. Adoption failures.

மேலும் criterion usable ஆக்கும் ഞാൻகு properties — observable, attributed, thresholded, dated — "process more efficient" (dispute ചെയ്യാൻ முடியாது, verify ചെയ്യാൻ முடியாது, hold ചെയ്യാൻ முடியாது) மற்றும் "reconciliation falls two person-days-இலிருந்து half a day-க்கு கீழே" (எல்லோரும் எண்ணைப் பார்க்க முடியும், source agree ചെയ്യാൻ முடியும், threshold அமைக்க முடியும், window date ചെയ്യാൻ முடியும்) இடையிலான வித்தியாசம்.

Fail செய்யக்പോലുംிய criterion எழுதுவது courage-ஆன செயல். அது முழு வேலை.

---

## விருப்பம் 2: EXAMPLES

> **trigger:** "weakly எழுதப்பட்டு rewrite ചെയ്യാൻ வேண்டிய criterion-இன் യഥാർത്ഥ உதாரணம் காட்ட முடியுமா?
> **purpose:** success-criteria disciplines-இன் concrete உதாரணங்கள்.
> **duration:** ~2 min

Success criteria-இன் மூன்று உதாரணங்கள், ஒவ்வொன்றும் கற்பிப்பது.

**Example 1: completion measure செய்த criterion.** ஒரு delivery team acceptance criterion எழுதியது: "report successfully generates." இது observable (யாரோ பார்க்க முடியும்), ஆனால் thresholded അല്ല (எண், comparison இல்லை) மற்றும் dated അല്ല (window இல்லை). அது delivery team fail ചെയ്യാൻ முடியாத criterion — எல்லா reasonable implementation-ம் pass ചെയ്യാൻும். Customer பின்னர் சொன்னார், "report generates, ஆனால் இன்னும் இரண்டு exports matching ചെയ്യാൻ இரண்டு நாட்கள் செலவிடுகிறேன்." Criterion completion measure செய்தது, value അല്ല. Rewrite: "month-end reconciliation two person-days-இலிருந்து half a day-க்கு கீழே falls, eight consecutive weeks முழுவதும் ஒவ்வொரு மாதத்தின் கடைசி இரண்டு working days measured, reconciliation log-இன் exception count-இலிருந்து." இப்போது observable, attributed (log), thresholded (half a day), dated (eight weeks). Delivery team fail ചെയ്യാൻ முடியும். பாடம்: fail ചെയ്യാൻ முடியாத criterion criterion അല്ല.

**Example 2: dependency ஆன deferral.** ஒரு குழு "bulk onboarding" defer செய்தது, trigger "more than fifty learners." Pilot ten learners-உடன் நடந்தது. ஆனால் delta — செய்யப்படும் மாற்றங்கள் — deferred bulk onboarding தேவைப்படும் enrolment interface-നെ தொட்டது. Deferral உண்மையில் deferred അല്ല; hidden prerequisite, deferral clothes அணிந்தது. Pilot-இன் operator workflow slow down தொடங்கியபோது குழு இதை உணர்ந்தது, deferred item in-zone escalate ചെയ്യാൻ வேண்டியதாயிற்று. பாடம்: ஒவ்வொரு deferral-ம் risk ஆக முடியும், risk ஆக stated செய்யப்படுகிறது. Delta deferral covers எதையும் தொட்டால், deferral dependency, escalate ചെയ്യാൻ வேண்டும்.

**Example 3: counterfactual தேவைப்பட்ட outcome criterion.** ஒரு குழு outcome criterion எழுதியது: "Reconciliation time falls two days-இலிருந்து one." Six months பிறகு customer சொன்னார், "அது இப்படியே மேம்பட்டிருக்கும் — நாங்கள் temp hire செய்தோம், அவர் வேகப்படுத்தினார்." குழுவில் counterfactual இல்லை — recorded trend இல்லை, comparable team இல்லை. Improvement உண்மையானது, ஆனால் attribute ചെയ്യാൻ முடியவில்லை. பாடம்: ஒவ்வொரு outcome-ലേക്ക്ம் baseline மற்றும் counterfactual தேவை, ഇല്ലயென்றால் "அது இப்படியே மேம்பட்டிருக்கும்" എൻ്റെபதை survive ചെയ്യാൻ முடியாது. இரண்டும் இல்லாத இடத்தில், honest move stated limitation, முன்പോലും்டியே recorded.

மூன்றிலும் உள்ள pattern: pilot அது measured எதிலும் fail ஆகவில்லை. யாரும் measure ചെയ്യാൻாத விஷயத்தில் fail ஆனது — மேலும் build-க்கு முன்பே criterion எழுதியிருக்கும் instrument, baseline, counterfactual, threshold delivery team உண்மையில் fail ചെയ്യാൻ முடியும்.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script-இல் இடம் | Alternative |
|---|---|---|---|
| 1 | "acceptance-ലേക്ക്ம் success-ലേക്ക്ம் வித்தியாசம் എന്ത്? ஒன்றுதான் போலத் தெரிகிறது." | Opening-ലേക്ക്ப் பிறகு — "மூன்று வகை criteria, success ஒன்று மட்டுமே" முன் | Alt 1: Analogy |
| 2 | "weakly எழுதப்பட்டு rewrite ചെയ്യാൻ வேண்டிய criterion-இன் യഥാർത്ഥ உதாரணம் காட்ட முடியுமா?" | "criterion பயன்படுத்தத்தக்கதாக்குவது"-க்குப் பிறகு — "outcome-க்கு தேவையான இரண்டு comparisons" முன் | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
