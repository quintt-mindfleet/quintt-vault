---
title: FDE-F3.2.1 — எல்லைகள் மற்றும் செயல்படுத்தல் வடிவம் — விரிவுரை உரை (தமிழ்) (Telugu)
lesson_id: FDE-F3.2.1
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 4
language: te
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 7, Lesson 1
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.2.1_Boundaries-and-Deployment-Shape.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)
---



# விரிவுரை உரை — F D E-F3.2.1: எல்லைகள் மற்றும் செயல்படுத்தல் வடிவம் (Telugu)

> **ఈ உரை ఏమిటి செய்கிறது:** F D E பாடத்திட்டம், Strand F3, Unit 7, Lesson 1 — எல்லைகள் மற்றும் செயல்படுத்தல் வடிவம் నాபதை கற்பிக்கும் குரல் ஆசிரியர். ஒருவருக்கு ஒருவர் உரையாடும் பாணி. விளக்கம், தொடர்பு, குறியீட்டு உதாரணங்கள் மூலம் ఈ உள்ளடக்கத்தை உண்மையாக உணர வைக்கிறது.
>
> **பயன்படுத்தும் முறை:** முதன்மை உரையே பிரதான கற்பித்தல். மாற்று உரைகள், ஒரு மாணவர் வேறு கோணம் தேவைப்படும்போது தூண்டுதல் புள்ளிகளில் செயல்படுத்தப்படும். குறியீட்டு உதாரணங்கள் அனைத்து மொழிகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## முதன்மை உரை

### துவக்கம் — Cloud என அடையாளம் காணப்பட்ட ஒரு box

ஒரு solutions architect ஒரு enterprise customer-க்கு ஒரு design-ను வழங்குகிறார். அது தூய்மையானது: A P I, model gateway, vector store, database, object store. அவற்றுக்கிடையேயான arrows, அனைத்தும் horizontal, அனைத்தும் symmetric. customer-இன் security lead சிறிது நேரம் దానినిப் பார்த்து ஒரு ప్రశ్నயைக் கேட்கிறார்.

*Vector store ఏ region-இல் உள்ளது?*

architect பதிலளிக்கிறார். பதில் — ஒரு வார்த்தை — design-ను consideration-இலிருந்து நீக்குகிறது, embedding store customer-இன் internal handbook-இன் chunked text-ను வைத்திருக்கிறது, மேலும் customer-இன் counsel handbook content-ను India-க்கு வெளியே செயல்படுத்த முடியாது నాறு தீர்ப்பளித்துள்ளார். diagram-இல் ఏదిவும் தவறாக இல்லை. அதில் ఏదిவும் false இல்லை. deal அதிகம் கவனித்த ஒரே விஷயத்தை அது சொல்லவில்லை.

architect, meeting-க்கு முன்பே தெரிந்திருந்த ஒரு கட்டுப்பாட்டைச் சுற்றி తదుపరి வாரம் முழுவதும் re-architecting செய்கிறார், அது drawing-இல் இருந்திருந்தால் ஒரு afternoon செலவாகி இருக்கும்.

ఆ வாரத்தில் இரண்டு பாடங்கள் மறைந்துள்ளன. முதலில்: deployment diagram components-இன் picture కాదు. அது jurisdiction, failure மற்றும் cost பற்றிய ஒரு அறிக்கை. Region, tenancy model, managed versus owned — இவை architecture-இன் operational footnotes కాదు. அவை architecture-இன் பண்புகள், மேலும் அவை பின்னர் மாற்ற மிகவும் விலையுயர்ந்த பண்புகள். இரண்டாவது: boundary ஒரு விலையில்லாதது కాదు. diagram-இல் உள்ள ஒவ்வொரு வரியும் ஒரு contract, deployment, credential, monitor மற்றும் runbook ஆக இருந்தது. architect ஐந்து boxes வரைந்தார், ஏனெனில் ஐந்து boxes ஒரு modern system போல இருந்தன. నేనుகாவது மற்றும் ஐந்தாவது ఏమిటి செலவு నాறு யாரும் கேட்கவில்லை.

[BRANCH: "ஏன் நான் ఎప్పుడుம் monolith தேர்வு చేయడానికి வேண்டும்? நான் படிக்கும் அனைத்தும் microservices modern பதில் నాறு கூறுகின்றன."]
→ மாற்று 1: உவமை

### Boundary எதற்காக

அமைப்பின் இரண்டு பகுதிகளுக்கு இடையே உள்ள boundary — module seam, process split, network hop — సరైనயாக నేనుகு விஷயங்களை வாங்குகிறது. வேறு ఏదిவும் இல்லை.

| Force | boundary உங்களுக்கு அனுமதிக்கிறது… | Visible as |
|---|---|---|
| **Independent change** | மற்ற பக்கத்தை redeploy చేయడానికిாமல் ஒரு பக்கத்தை ship செய்தல் | Release cadence |
| **Independent scaling** | தேவைப்படும் பகுதிக்கு capacity சேர்த்தல் | Cost curve shape |
| **Independent failure** | fault-ను contain செய்து மற்றவற்றை கீழே இழுக்காமல் இருத்தல் | Blast radius |
| **Independent ownership** | ஒரு team-க்கு end to end சொந்தமாக்க ஒரு விஷயத்தை தருதல் | Team structure |

నేనుகில் ఏదిவும் proposed boundary-க்கு apply ஆகவில்லை నాறால், boundary ఏ பலனும் இல்லாத cost. மேலும் cost சிறியதோ ஒருமுறை செலவோ కాదు: versioned contract forever maintained, sequence மற்றும் rollback చేయడానికి ஒரு deployment, credential மற்றும் trust decision, timeout அல்லது fail செய்யக்కూడాிய network hop, monitor, alert, runbook, மேலும் இரு தரப்பு தரவு முரண்படும் ஒரு இடம்.

2026-இல் సరైనயான default இன்னும் **enforced internal seams உடன் కూడాிய modular monolith** — மேலும் "இது service ஆக இருக்க வேண்டுமா?" నాபதற்கான సరైనயான பதில் "నేనుகு forces-இல் ஒன்று apply ஆகிறது నాபதை நிரூபிக்கவும், நீங்கள் accept చేయడానికిும் cost నాனவென்று எனக்குக் காட்டவும்".

### நீடிக்கும் சிதைவு கட்டுப்பாடு

1972 வாதம் இன்னும் దశத்திருக்கிறது: **எது மாற வாய்ப்புள்ளது** నాபதன் அடிப்படையில் சிதையுங்கள், அதை ஒரு interface பின்னால் hide చేయడానికిுங்கள். code ఏమిటి செய்கிறது, noun, layer ஆகியவற்றால் కాదు. அது fashion ஐ விட சிறந்த ஒரு service boundary test தருகிறது:

> **இரு பக்கத்திலும் change-இன் விகிதம் வேறுபடும் இடத்தில் boundary-ను வரையுங்கள்.**

மாதந்தோறும் மாறும் pricing engine மற்றும் காலாண்டுதோறும் மாறும் content pipeline தனித்தனியாக இருக்க வேண்டும் — அவை வெவ்வேறு nouns నాபதால் కాదు, அவற்றை coupling செய்வது ஒவ்வொரு pricing tweak-ஐயும் pipeline release வழியாக செல்ல விடுகிறது. ఎప్పుడుம் ஒன்றாக மாறும் இரண்டு விஷயங்கள், அவை எவ்வளவு வித்தியாசமாகத் தோன்றினாலும், ஒன்றாகவே இருக்க வேண்டும்.

| Shape | Enforced seams | Change-இன் செலவு | Failure domain | Right when |
|---|---|---|---|---|
| **Monolith** | None but discipline | Whole deploy | Whole system | One team, one rate of change, early |
| **Modular monolith** | Module boundaries, CI-இல் checked | Whole deploy, localised blast | Whole system | Multiple rates of change, one deployable |
| **Services** | Network + contract | Localised deploy | Per service | All four forces genuinely present |

நடுவரை வரிசை பெரும்பாலான குழுக்கள் ஆக்கிரமிக்க வேண்டியது மற்றும் பெரும்பாலான குழுக்கள் skip செய்வது, module boundaries-ను enforce చేయడానికిும் unglamorous வேலை தேவை నాபதால் — import linters, CI-இல் dependency rules, module A module B-இன் tables-ను reach செய்யக்కూడాாது నాற விதி. ఆ enforcement ஒரே மதிப்பு. modules ஒன்றையொன்று சுதந்திரமாக import చేయడానికిும் ஒரு "modular monolith" నాபது ఆ வார்த்தையை அணிந்த monolith.

### Distributed-data tax

ஒரு விளைவு தனி பத்தியைப் பெறுகிறது, அது surprise ஆக வருவதால்.

நீங்கள் ஒரு transaction-ను இரண்டு boundaries முழுவதும் split చేయడానికిும் தருணத்தில், database-இன் atomicity-ను இழக்கிறீர்கள், மேலும் அதை கைமுறையாக மாற்ற வேண்டும் — sagas, compensations, outboxes, reconciliation jobs. F3.1.2 இவை அனைத்தையும் ஒரு network call-க்கு built செய்தது; service boundary முழுவதும் நீங்கள் அவற்றை permanently inherit செய்கிறீர்கள், infrastructure ஆக incident response కాదు.

> **Distributed system నాபது, நீங்கள் ప్రశ్నப்படாத component వైఫల్యంயுறுவது நீங்கள் சொந்தமாக்கிய feature-ను முறிக்கக்కూడాிய ஒரு அமைப்பு.**

அதை accept செய்வதற்கு முன், boundary அதற்கு worth ஒன்றை வாங்குகிறதா నాறு பாருங்கள் — மேலும் நேர்மையான கணக்கீடு பெரும்பாலும் ஒன்று அல்லது இரண்டு well-placed boundaries பெரும்பாலான மதிப்பை carry చేస్తాయి అనే విషయాన్నిக் காட்டுகிறது, அதே நேரத்தில் నేనుகாவது மற்றும் ஐந்தாவது failure modes சேர்த்து ఏ capability-உம் இல்லை.

### Deployment Shape மற்றும் Region ముగింపు

"Deployment" ஒரு ஒற்றை செயல்பாடு போல் தெரிகிறது. அது choices-இன் ஒரு bundle, ஒவ்வொன்றும் architectural consequence உடன்:

| Decision | Options | Choice-இன் விளைவு |
|---|---|---|
| **எங்கு** | Region, on-premise, customer VPC, edge | Jurisdiction, latency, நீங்கள் control செய்யக்కూడాியது மற்றும் చేయడానికి முடியாதது |
| **Tenancy** | Shared schema, schema-per-tenant, database-per-tenant, instance-per-tenant | Isolation strength, cost per customer, migration complexity |
| **Statefulness** | Stateless processes, அல்லது machine-உடன் bound state | நீங்கள் horizontally scale చేయడానికి முடியுமா, restart வேலையை இழக்கிறதா |
| **Ownership** | Managed service, அல்லது self-hosted | யார் paged, யார் patches, நீங்கள் ఏమిటి inspect செய்யலாம் |
| **Environment** | Local, staging, production — மேலும் அவை எப்படி வேறுபடுகின்றன | staging production-ను predict செய்கிறதா |

ஒவ்வொரு வரிசையும் யாரோ பின்னர் reverse చేయడానికి விரும்பும் ஒரு முடிவு, மேலும் reversal-இன் செலவு மிகவும் வேறுபட்டது. Region, data அங்கு இருந்தவுடன் மாற்ற முடியாதது. Tenancy பின்னர் பலப்படுத்த மிகவும் விலையுயர்ந்தது.

Region ஒரு compliance decision, deploy நேரத்தில் frozen. Data classes routing obligations சுமக்கின்றன — payment system data India-இல் மட்டுமே stored, personal data negative-list regime உடன் transferred. ఆ obligations code-இல் தோன்றுவதில்லை. அவை **நீங்கள் எங்கு deploy செய்கிறீர்கள்** నాபதில் தோன்றுகின்றன, மேலும் resource provisioned செய்யப்பட்ட தருணத்தில் அவை satisfied அல்லது violated ஆகின்றன.

இரண்டு ఫలితంகள் தொடர்கின்றன, இரண்டும் engineering practices. Region, diagram-இல் footnote కాదు, ஒவ்வொரு data-holding component-இன் மீதும் ஒரு required field — data-holding component-இன் region-ను கூறாத design reviewable కాదు, reviewer அது lawful నాறு சொல்ல முடியாது నాபதால். மேலும் region flag, config file-இல் வாழும் ஒரு legal artefact — config file-இல் வாழும் ஒரு legal artefact — deploy rights உள்ள எவரும் செகண்டுகளில் மாற்றலாம், వైఫల్యంயுறும் test இல்லாமல், கவனிக்கும் reviewer இல்லாமல். ఆ కూడా்டு — அதிக consequence, குறைந்த friction — control convention కాదు, check தேவைப்படும் సరైనயான profile. check மலிவானது: declared region-ను per-data-class allowlist-க்கு CI-இல் assert செய்யவும், mismatch-ను fail the build செய்யவும்.

> **Design document-இல் மட்டுமே வாழும் residency requirement, one-line config change மீறக்కూడాிய requirement.**

### Gateway pattern மற்றும் statelessness

A I వ్యవస్థகள் பெரும்பாலும் model calls-ను application code-இலிருந்து providers-ను அழைப்பதை விட ஒரு ஒற்றை outbound gateway வழியாக route చేస్తాయి. இது egress-ను centralise செய்கிறது — ஒவ்வொரு model call-உம் ஒரு point வழியாக செல்கிறது, cost, latency, volume measurable. provider swappable ஆக்குகிறது — application capability பெயரிடுகிறது; gateway அதை provider மற்றும் region-க்கு resolve செய்கிறது. residency enforceable ஆக்குகிறது — gateway provider-இன் region முடிவு செய்யப்படும் இடம், obligation met அல்லது broken ஆகும் இடம். failure shared ஆக்குகிறது — ஒரு gateway ஒரு blast radius; அதன் outage model-dependent ஒவ்வொரு feature-இன் outage.

கடைசி வரிசை நேர்மையான செலவு. centralised gateway ஒரு **single point of compliance மற்றும் single point of failure**, இரண்டு பக்கங்களிலிருந்து பார்க்கப்படும் ஒரே design decision. gateway-க்கு சொந்த degradation plan தேவை — fallback provider, circuit breaker, no provider reachable போது ஒரு stated behaviour — அதன் unavailability partial degradation కాదు, model-dependent எதற்கும் total.

design-இல் மற்றும் retrofit-இல் மிகவும் விலையுயர்ந்த மிக மலிவான resilience property statelessness: process session, upload in progress, restart அழிக்கும் pending work queue எதையும் வைத்திருக்காது. அதனுடன், scaling replication, deploys safe, machine death inconvenience. அது இல்லாமல், அவை அனைத்தும் project ஆகின்றன. state இருக்க வேண்டிய இடத்தில், దానినిப் பெயரிட்டு இடம் கொடுங்கள் — database, object store, queue. கொண்டு செல்ல வேண்டிய விதி:

> **State, process ஐ விட நீண்ட காலம் வாழும் ஒரு இடத்தைச் சேர்ந்தது, மேலும் process ఏ தருணத்திலும் notice இல்லாமல் replaceable ஆக இருக்க வேண்டும்.**

### Blast radius மற்றும் Availability-இன் செலவு

இரண்டு designs ஒரே boxes கொண்டிருக்கலாம், ஆனால் very different failure behaviour, box కాదుாத ஒரு பண்பைப் பொறுத்து: **ఈ பகுதி వైఫల్యంயுறும்போது வேறு ఏమిటి வேலை செய்வதை நிறுத்துகிறது.** retrieval store unavailable ஆக இருந்தால், assistant "நான் source-ను సరైనபார்க்க முடியாது" నాறு வெளிப்படையாகப் பதிலளிக்க முடியும் — దానికిப் பதிலாக அது answers సృష్టించడానికిுகிறது, ungrounded. gateway unavailable ஆக இருந்தால், fallback provider அல்லது honest refusal. database primary lost ஆக இருந்தால், replica promoted, writes deliberately paused. ஒரு tenant-இன் தரவு வளர்ந்தால், per-tenant limits. ఏ వైఫల్యంயாக இருந்தாலும், design obligation ஒரே மாதிரி: **ஒவ்வொரு dependency-కిம் அதன் absence-இல் stated behaviour தேவை, மேலும் behaviour user-க்கு visible ஆக இருக்க வேண்டும், logs-க்கு மட்டும் కాదు.**

Availability, specific, purchasable units-இல் வாங்கப்படுகிறது:

| Claim | Requires | Costs |
|---|---|---|
| Survives one process death | Load balancer பின்னால் ஒன்றுக்கு மேற்பட்ட instance | Double compute; shared state; session handling |
| Survives one zone failure | Independent zones-இல் replicas | Cross-zone latency; more moving parts |
| Survives one region failure | Data regions முழுவதும் replicated | **Residency obligation மீறக்కూడాும்** — ఈ chapter தொடர்ந்து திரும்பும் conflict |
| Survives one bad deploy | Staged rollout, health checks, automatic rollback | Discipline, tooling, tested rollback |

மூன்றாவது வரிசை joke కాదు. India-only தரவை வைத்திருக்கும் వ్యవస్థக்கு multi-region replication ஒரு resilience feature కాదు; அது uptime justification உடன் కూడాிய compliance incident. resilience மற்றும் residency conflict అవుతుందిபோது, residency wins, மேலும் resilience பதில் அதே jurisdiction-இல் இருக்கும் standby.

> **Unavailable dependency confident answer సృష్టించడానికి அனுமதிக்காதீர்கள்.**

engineer against చేయడానికి வேண்டிய தோல்வி outage కాదు. அது system papers over నాறு outage — retrieval store timeout, generator parametric memory-இலிருந்து பதிலளிக்கிறது, fluently மற்றும் தவறாக, grounding ஒருபோதும் consulted இல்லை నాபதற்கு indication இல்லாமல்.

[BRANCH: "region காரணமாக deployment decision wrong ஆன ஒரு నిజమైన உதாரணத்தைக் காட்ட முடியுமா?"]
→ மாற்று 2: உதாரணங்கள்

### முக்கியமானது

> **Diagram, விஷயங்கள் எங்கு இயங்குகின்றன பற்றிய ஒரு promise, மேலும் விஷயங்கள் எங்கு இயங்குகின்றன నాபது operational-గా இருப்பதற்கு முன் legal கேள்வி.**

hook architect ఏ component-இலும் தவறாக இல்லை. design వైఫల్యంயுற்றது, ஏனெனில் ஒரே ஒரு unstated field customer அதிகம் கவனித்த முடிவை carry செய்தது — field கூற மலிவானது, சேர்க்க விலையுயர்ந்தது.

எனவே ஒவ்வொரு architecture review-ம் style-ను விவாதிப்பதற்கு முன் இரண்டு ప్రశ్నகளுக்குப் பதிலளிக்க வேண்டும்: **ఏ தரவு ஒவ்வொரு boundary-ను கடக்கிறது, அது ఏ region-இல் தங்குகிறது.** F3.1.1 integration-க்கு దానినిக் கேட்க கற்றுக்கொடுத்தது. ఈ chapter உங்கள் சொந்த వ్యవస్థக்கு దానినిக் கேட்க கற்றுக்கொடுக்கிறது — யாரிடமும் இல்லாத compliance posture-ను நீங்கள் appeal చేయడానికి முடியாது, அது உங்களுடையது నాபதால்.

### ముగింపు — Lesson 2-க்கு முன் யோசிக்க

மூன்று ప్రశ్నகள்:

1. boundary justify చేయడానికిும் నేనుகு forces-ஐப் பெயரிடுங்கள். default modular monolith ஏன்?
2. நீடிக்கும் சிதைவு கட்டுப்பாடு ఏమిటి, அது noun அல்லது layer மூலம் சிதைவதை விட சிறந்தது ஏன்?
3. India-only డేటాக்கு multi-region replication compliance incident ஏன், resilience feature కాదు?

Lesson 2 — Cloud Landing Zones and Containers — முன்: எது separate மற்றும் ఏ region-இல் ஒவ்வொரு பகுதியும் தங்குகிறது నాறு நீங்கள் முடிவு செய்துள்ளீர்கள். அடுத்தது ఆ topology-இன் கீழுள்ள provisioning substrate — workload ఏ environment-இல் lands ஆகிறது, அது எதை reach చేయడానికి முடியும்.

---

## மாற்று 1: உவமை

> **தூண்டுதல்:** "ஏன் நான் ఎప్పుడుம் monolith தேர்வு చేయడానికి வேண்டும்? நான் படிக்கும் அனைத்தும் microservices modern பதில் నాறு கூறுகின்றன."
> **நோக்கம்:** ஒரு monolith அல்லது modular monolith సరైనயான வடிவம் எப்போது నాபதை ஒரு city உவமை மூலம் விளக்குதல்.
> **காலம்:** ~2 நிமிடம்

இதை இப்படி யோசித்துப் பாருங்கள். monolith నాபது அனைவரும் வேலை చేయడానికిும் ஒரு பெரிய கட்டிடம் போன்றது — ஒரு சமையலறை, ஒரு heating system, fire-rated walls, ஒவ்வொரு தளத்திலும் ஒரு exit. microservices architecture నాபது தனித்தனி கட்டிடங்களின் ஒரு சிறிய நகரம் போன்றது, ஒவ்வொன்றிற்கும் சொந்த utilities ఉన్నాయి, roads மற்றும் delivery vans ஆகியவற்றால் இணைக்கப்பட்டுள்ளன.

நகரம் சிறப்பாகத் தெரிகிறது, లేదుயா? தனித்தனி கட்டிடங்கள், ஒன்றை மற்றொன்றை disturb చేయడానికిாமல் ஒன்றை renovate செய்யலாம். capacity தேவைப்படும் கட்டிடத்திற்கு சக்தி சேர்க்கலாம். ஒரு கட்டிடம் தீப்பிடித்தால், அது நகரம் முழுவதையும் burn down செய்வதில்லை. అవిதான் నేనుகு forces: independent change, independent scaling, independent failure, independent ownership.

ஆனால் brochure-இல் யாரும் வைக்காத செலவு ఇదిதான். நகரத்தில், ஒவ்வொரு delivery van-ம் road-ను கண்டுபிடிக்க வேண்டும், ஒவ்வொரு road-ம் traffic rule உள்ளது, ஒவ்வொரு rule-உம் దశயாக maintained చేయడానికి வேண்டிய ஒரு contract. power company rates மாறினால், இருபது கட்டிடங்களுக்குத் தெரிவிக்க வேண்டும். warehouse-க்கான road மூடப்பட்டால், shop stock பெற முடியாது. மேலும் இரண்டு கட்டிடங்கள் money ஒன்றிலிருந்து மற்றொன்றுக்கு மாற்ற வேண்டும் నాறால் — shared transaction — அவை இரண்டும் நம்பும் ஒரு ஒற்றை vault இல்லை; receipts, confirmations மற்றும் undo చేయడానికిும் திறன் உள்ள ஒரு courier system கட்ட வேண்டும். అదిவே distributed-data tax: நீங்கள் ஒரு எளிய அமைப்பை ஐந்து சிக்கலானவற்றுக்கும் ஒரு coordination problem-కిம் மாற்றினீர்கள், அது முன்பு இருக்கவில்லை.

எனவே monolith எப்போது சரி? ஒரு team ஒரு விஷயத்தை ஒரே விகிதத்தில் மாற்றும் போது. నేనుகு forces genuinely apply లేదుயெனில், நகரம் modern కాదు — அது skyline உடன் కూడాிய maintenance bill. அதனால்தான் பெரும்பாலான குழுக்களுக்கு நேர்மையான default modular monolith: ஒரு கட்டிடம், departments இடையே firewalls உடன், எனவே roads மற்றும் vans செலவில்லாமல் சில பிரிவினை பெறுகிறீர்கள். నేనుகு forces-இல் எது உண்மையில் உங்களை கடுக்கிறது అనే విషయాన్నిயும், புதிய coordination சிக்கல்கள் ఏమిటి செலவு అనే విషయాన్నిயும் நீங்கள் பெயரிட முடியும் போது மட்டுமே நகரத்திற்கு நகருங்கள்.

---

## மாற்று 2: உதாரணங்கள்

> **தூண்டுதல்:** "region காரணமாக deployment decision wrong ஆன ஒரு నిజమైన உதாரணத்தைக் காட்ட முடியுமா?"
> **நோக்கம்:** production-இல் region மற்றும் residency ముగింపుகள் தவறாக நடப்பதற்கான உறுதியான உதாரணங்கள்.
> **காலம்:** ~2 நிமிடம்

இங்கு மூன்று region ముగింపుகள் wrong ஆன உதாரணங்கள், மற்றும் ஒவ்வொன்றும் ఏమిటి கற்பிக்கிறது.

**உதாரணம் 1: நாட்டை விட்டு வெளியேறிய handbook.** ஒரு mining நிறுவனம் தனது safety handbook-க்கு ஒரு internal assistant கட்டியது. diagram-இல் vector store இருந்தது, region கூறப்படவில்லை. vector store India-க்கு வெளியே ஒரு region-இல் hosted ஆக இருந்தது. embedding store, நிறுவனத்தின் internal handbook-இன் chunked text-ను வைத்திருந்தது, மேலும் நிறுவனத்தின் counsel handbook content-ను India-க்கு வெளியே செயல்படுத்த முடியாது నాறு தீர்ப்பளித்துள்ளார். design procurement-இல் reject செய்யப்பட்டது — component தவறாக இருந்ததால் కాదు, customer அதிகம் கவனித்த முடிவை சுமந்த ஒரே ஒரு unstated field காரணமாக. సరైనசெய்வது rewrite కాదు; diagram-இல் ஒவ்வொரு data-holding component-இன் region-ஐக் கூறுவது, reviewer lawful నాறு சொல்ல முடியும். பாடம்: deployment diagram jurisdiction பற்றிய ஒரு அறிக்கை, unstated region ஒரு பதிலளிக்கப்படாத legal கேள்வி.

**உதாரணம் 2: border கடந்த backup.** ஒரு payment reconciliation service, resilience-க்காக database-ను இரண்டு regions முழுவதும் replicate చేయడానికి configured ஆனது. primary region fail ஆனபோது, standby promoted — standby India-க்கு வெளியே ஒரு region-இல் இருந்தது. service నేనుகு மணி நேரத்தில் recovered, பின்னர் compliance, பணப்பரிவர்த்தனை தரவு India-க்கு வெளியே சேமிக்கப்பட்டு செயல்படுத்தப்பட்டது అనే విషయాన్నిக் கண்டறிந்தது, R B I directive பணப்பரிவர்த்தனை தரவு India-இல் மட்டுமே சேமிக்கப்பட வேண்டும் నాறு கோருகிறது. India-only డేటాக்கு multi-region replication uptime justification உடன் compliance incident ஆக இருந்தது. సరైనசெய்வது அதே jurisdiction-இல் ஒரு standby, longer recovery time accept செய்வது. பாடம்: resilience மற்றும் residency conflict అవుతుందిபோது, residency wins, மேலும் resilience பதில் jurisdiction-இல் இருக்க வேண்டும்.

**உதாரணம் 3: check இல்லாத config.** ஒரு fintech நிறுவனத்தின் model gateway, approved region-இல் provider-க்கு calls route చేయడానికి configured ஆனது. region, config file-இல் ஒரு value, deploy rights உள்ள எவரும் மாற்றலாம். ஒரு developer, latency debugging செய்து, region-ను faster inference உள்ள ஒன்றுக்கு மாற்றினார் — approved set-க்கு வெளியே உள்ள ஒன்று. test fail ஆகவில்லை, reviewer கவனிக்கவில்லை, personal data restricted destination-க்கு flow చేయడానికి ஆரம்பித்தது. breach வாரங்களுக்குப் பிறகு audit-இல் கண்டறியப்பட்டது. సరైనசெய்வது "regions-ను கவனமாக" பற்றிய policy statement కాదు. அது CI-இல் check: declared region-ను per-data-class allowlist-க்கு assert செய்யவும், mismatch-ను fail the build செய்யவும். பாடம்: design document-இல் மட்டுமே வாழும் residency requirement, one-line config change மீறக்కూడాிய requirement.

மூன்றிலும் உள்ள pattern: failure component அல்லது bad technology choice இல்லை. அது unstated அல்லது unenforced property — region, replication, config value — design நின்ற legal கேள்வி.

---

## వర్గంப் புள்ளிகளின் சுருக்கம்

| # | தூண்டுதல் உரை | முதன்மை உரையில் இருப்பிடம் | மாற்று |
|---|---|---|---|
| 1 | "ஏன் நான் ఎప్పుడుம் monolith தேர்வு చేయడానికి வேண்டும்? நான் படிக்கும் அனைத்தும் microservices modern பதில் నాறு கூறுகின்றன." | துவக்கத்திற்குப் பிறகு — "Boundary எதற்காக" க்கு முன் | மாற்று 1: உவமை |
| 2 | "region காரணமாக deployment decision wrong ஆன ஒரு నిజమైన உதாரணத்தைக் காட்ட முடியுமா?" | "Blast radius மற்றும் Availability-இன் செலவு" க்குப் பிறகு — "முக்கியமானது" க்கு முன் | மாற்று 2: உதாரணங்கள் |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | ஆரம்ப வரைவு — adapted format: MAIN + Analogy + Examples | Arena Agent |
