---
title: FDE-F3.2.1 — எல்லைகள் மற்றும் செயல்படுத்தல் வடிவம் — விரிவுரை உரை (தமிழ்)
lesson_id: FDE-F3.2.1
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 4
language: ta
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 7, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.2.1_Boundaries-and-Deployment-Shape.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: ta-IN-ValluvarNeural (Male) / ta-IN-PallaviNeural (Female)
---


# விரிவுரை உரை — F D E-F3.2.1: எல்லைகள் மற்றும் செயல்படுத்தல் வடிவம்

> **இந்த உரை என்ன செய்கிறது:** F D E பாடத்திட்டம், Strand F3, Unit 7, Lesson 1 — எல்லைகள் மற்றும் செயல்படுத்தல் வடிவம் என்பதை கற்பிக்கும் குரல் ஆசிரியர். ஒருவருக்கு ஒருவர் உரையாடும் பாணி. விளக்கம், தொடர்பு, குறியீட்டு உதாரணங்கள் மூலம் இந்த உள்ளடக்கத்தை உண்மையாக உணர வைக்கிறது.
>
> **பயன்படுத்தும் முறை:** முதன்மை உரையே பிரதான கற்பித்தல். மாற்று உரைகள், ஒரு மாணவர் வேறு கோணம் தேவைப்படும்போது தூண்டுதல் புள்ளிகளில் செயல்படுத்தப்படும். குறியீட்டு உதாரணங்கள் அனைத்து மொழிகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## முதன்மை உரை

### துவக்கம் — Cloud என அடையாளம் காணப்பட்ட ஒரு box

ஒரு solutions architect ஒரு enterprise customer-க்கு ஒரு design-ஐ வழங்குகிறார். அது தூய்மையானது: A P I, model gateway, vector store, database, object store. அவற்றுக்கிடையேயான arrows, அனைத்தும் horizontal, அனைத்தும் symmetric. customer-இன் security lead சிறிது நேரம் அதைப் பார்த்து ஒரு கேள்வியைக் கேட்கிறார்.

*Vector store எந்த region-இல் உள்ளது?*

architect பதிலளிக்கிறார். பதில் — ஒரு வார்த்தை — design-ஐ consideration-இலிருந்து நீக்குகிறது, embedding store customer-இன் internal handbook-இன் chunked text-ஐ வைத்திருக்கிறது, மேலும் customer-இன் counsel handbook content-ஐ India-க்கு வெளியே செயல்படுத்த முடியாது என்று தீர்ப்பளித்துள்ளார். diagram-இல் எதுவும் தவறாக இல்லை. அதில் எதுவும் false இல்லை. deal அதிகம் கவனித்த ஒரே விஷயத்தை அது சொல்லவில்லை.

architect, meeting-க்கு முன்பே தெரிந்திருந்த ஒரு கட்டுப்பாட்டைச் சுற்றி அடுத்த வாரம் முழுவதும் re-architecting செய்கிறார், அது drawing-இல் இருந்திருந்தால் ஒரு afternoon செலவாகி இருக்கும்.

அந்த வாரத்தில் இரண்டு பாடங்கள் மறைந்துள்ளன. முதலில்: deployment diagram components-இன் picture அல்ல. அது jurisdiction, failure மற்றும் cost பற்றிய ஒரு அறிக்கை. Region, tenancy model, managed versus owned — இவை architecture-இன் operational footnotes அல்ல. அவை architecture-இன் பண்புகள், மேலும் அவை பின்னர் மாற்ற மிகவும் விலையுயர்ந்த பண்புகள். இரண்டாவது: boundary ஒரு விலையில்லாதது அல்ல. diagram-இல் உள்ள ஒவ்வொரு வரியும் ஒரு contract, deployment, credential, monitor மற்றும் runbook ஆக இருந்தது. architect ஐந்து boxes வரைந்தார், ஏனெனில் ஐந்து boxes ஒரு modern system போல இருந்தன. நான்காவது மற்றும் ஐந்தாவது என்ன செலவு என்று யாரும் கேட்கவில்லை.

[BRANCH: "ஏன் நான் எப்போதும் monolith தேர்வு செய்ய வேண்டும்? நான் படிக்கும் அனைத்தும் microservices modern பதில் என்று கூறுகின்றன."]
→ மாற்று 1: உவமை

### Boundary எதற்காக

அமைப்பின் இரண்டு பகுதிகளுக்கு இடையே உள்ள boundary — module seam, process split, network hop — சரியாக நான்கு விஷயங்களை வாங்குகிறது. வேறு எதுவும் இல்லை.

| Force | boundary உங்களுக்கு அனுமதிக்கிறது… | Visible as |
|---|---|---|
| **Independent change** | மற்ற பக்கத்தை redeploy செய்யாமல் ஒரு பக்கத்தை ship செய்தல் | Release cadence |
| **Independent scaling** | தேவைப்படும் பகுதிக்கு capacity சேர்த்தல் | Cost curve shape |
| **Independent failure** | fault-ஐ contain செய்து மற்றவற்றை கீழே இழுக்காமல் இருத்தல் | Blast radius |
| **Independent ownership** | ஒரு team-க்கு end to end சொந்தமாக்க ஒரு விஷயத்தை தருதல் | Team structure |

நான்கில் எதுவும் proposed boundary-க்கு apply ஆகவில்லை என்றால், boundary எந்த பலனும் இல்லாத cost. மேலும் cost சிறியதோ ஒருமுறை செலவோ அல்ல: versioned contract forever maintained, sequence மற்றும் rollback செய்ய ஒரு deployment, credential மற்றும் trust decision, timeout அல்லது fail செய்யக்கூடிய network hop, monitor, alert, runbook, மேலும் இரு தரப்பு தரவு முரண்படும் ஒரு இடம்.

2026-இல் சரியான default இன்னும் **enforced internal seams உடன் கூடிய modular monolith** — மேலும் "இது service ஆக இருக்க வேண்டுமா?" என்பதற்கான சரியான பதில் "நான்கு forces-இல் ஒன்று apply ஆகிறது என்பதை நிரூபிக்கவும், நீங்கள் accept செய்யும் cost என்னவென்று எனக்குக் காட்டவும்".

### நீடிக்கும் சிதைவு கட்டுப்பாடு

1972 வாதம் இன்னும் நிலைத்திருக்கிறது: **எது மாற வாய்ப்புள்ளது** என்பதன் அடிப்படையில் சிதையுங்கள், அதை ஒரு interface பின்னால் hide செய்யுங்கள். code என்ன செய்கிறது, noun, layer ஆகியவற்றால் அல்ல. அது fashion ஐ விட சிறந்த ஒரு service boundary test தருகிறது:

> **இரு பக்கத்திலும் change-இன் விகிதம் வேறுபடும் இடத்தில் boundary-ஐ வரையுங்கள்.**

மாதந்தோறும் மாறும் pricing engine மற்றும் காலாண்டுதோறும் மாறும் content pipeline தனித்தனியாக இருக்க வேண்டும் — அவை வெவ்வேறு nouns என்பதால் அல்ல, அவற்றை coupling செய்வது ஒவ்வொரு pricing tweak-ஐயும் pipeline release வழியாக செல்ல விடுகிறது. எப்போதும் ஒன்றாக மாறும் இரண்டு விஷயங்கள், அவை எவ்வளவு வித்தியாசமாகத் தோன்றினாலும், ஒன்றாகவே இருக்க வேண்டும்.

| Shape | Enforced seams | Change-இன் செலவு | Failure domain | Right when |
|---|---|---|---|---|
| **Monolith** | None but discipline | Whole deploy | Whole system | One team, one rate of change, early |
| **Modular monolith** | Module boundaries, CI-இல் checked | Whole deploy, localised blast | Whole system | Multiple rates of change, one deployable |
| **Services** | Network + contract | Localised deploy | Per service | All four forces genuinely present |

நடுவரை வரிசை பெரும்பாலான குழுக்கள் ஆக்கிரமிக்க வேண்டியது மற்றும் பெரும்பாலான குழுக்கள் skip செய்வது, module boundaries-ஐ enforce செய்யும் unglamorous வேலை தேவை என்பதால் — import linters, CI-இல் dependency rules, module A module B-இன் tables-ஐ reach செய்யக்கூடாது என்ற விதி. அந்த enforcement ஒரே மதிப்பு. modules ஒன்றையொன்று சுதந்திரமாக import செய்யும் ஒரு "modular monolith" என்பது அந்த வார்த்தையை அணிந்த monolith.

### Distributed-data tax

ஒரு விளைவு தனி பத்தியைப் பெறுகிறது, அது surprise ஆக வருவதால்.

நீங்கள் ஒரு transaction-ஐ இரண்டு boundaries முழுவதும் split செய்யும் தருணத்தில், database-இன் atomicity-ஐ இழக்கிறீர்கள், மேலும் அதை கைமுறையாக மாற்ற வேண்டும் — sagas, compensations, outboxes, reconciliation jobs. F3.1.2 இவை அனைத்தையும் ஒரு network call-க்கு built செய்தது; service boundary முழுவதும் நீங்கள் அவற்றை permanently inherit செய்கிறீர்கள், infrastructure ஆக incident response அல்ல.

> **Distributed system என்பது, நீங்கள் கேள்விப்படாத component தோல்வியுறுவது நீங்கள் சொந்தமாக்கிய feature-ஐ முறிக்கக்கூடிய ஒரு அமைப்பு.**

அதை accept செய்வதற்கு முன், boundary அதற்கு worth ஒன்றை வாங்குகிறதா என்று பாருங்கள் — மேலும் நேர்மையான கணக்கீடு பெரும்பாலும் ஒன்று அல்லது இரண்டு well-placed boundaries பெரும்பாலான மதிப்பை carry செய்கின்றன என்பதைக் காட்டுகிறது, அதே நேரத்தில் நான்காவது மற்றும் ஐந்தாவது failure modes சேர்த்து எந்த capability-உம் இல்லை.

### Deployment Shape மற்றும் Region முடிவு

"Deployment" ஒரு ஒற்றை செயல்பாடு போல் தெரிகிறது. அது choices-இன் ஒரு bundle, ஒவ்வொன்றும் architectural consequence உடன்:

| Decision | Options | Choice-இன் விளைவு |
|---|---|---|
| **எங்கு** | Region, on-premise, customer VPC, edge | Jurisdiction, latency, நீங்கள் control செய்யக்கூடியது மற்றும் செய்ய முடியாதது |
| **Tenancy** | Shared schema, schema-per-tenant, database-per-tenant, instance-per-tenant | Isolation strength, cost per customer, migration complexity |
| **Statefulness** | Stateless processes, அல்லது machine-உடன் bound state | நீங்கள் horizontally scale செய்ய முடியுமா, restart வேலையை இழக்கிறதா |
| **Ownership** | Managed service, அல்லது self-hosted | யார் paged, யார் patches, நீங்கள் என்ன inspect செய்யலாம் |
| **Environment** | Local, staging, production — மேலும் அவை எப்படி வேறுபடுகின்றன | staging production-ஐ predict செய்கிறதா |

ஒவ்வொரு வரிசையும் யாரோ பின்னர் reverse செய்ய விரும்பும் ஒரு முடிவு, மேலும் reversal-இன் செலவு மிகவும் வேறுபட்டது. Region, data அங்கு இருந்தவுடன் மாற்ற முடியாதது. Tenancy பின்னர் பலப்படுத்த மிகவும் விலையுயர்ந்தது.

Region ஒரு compliance decision, deploy நேரத்தில் frozen. Data classes routing obligations சுமக்கின்றன — payment system data India-இல் மட்டுமே stored, personal data negative-list regime உடன் transferred. அந்த obligations code-இல் தோன்றுவதில்லை. அவை **நீங்கள் எங்கு deploy செய்கிறீர்கள்** என்பதில் தோன்றுகின்றன, மேலும் resource provisioned செய்யப்பட்ட தருணத்தில் அவை satisfied அல்லது violated ஆகின்றன.

இரண்டு விளைவுகள் தொடர்கின்றன, இரண்டும் engineering practices. Region, diagram-இல் footnote அல்ல, ஒவ்வொரு data-holding component-இன் மீதும் ஒரு required field — data-holding component-இன் region-ஐ கூறாத design reviewable அல்ல, reviewer அது lawful என்று சொல்ல முடியாது என்பதால். மேலும் region flag, config file-இல் வாழும் ஒரு legal artefact — config file-இல் வாழும் ஒரு legal artefact — deploy rights உள்ள எவரும் செகண்டுகளில் மாற்றலாம், தோல்வியுறும் test இல்லாமல், கவனிக்கும் reviewer இல்லாமல். அந்த கூட்டு — அதிக consequence, குறைந்த friction — control convention அல்ல, check தேவைப்படும் சரியான profile. check மலிவானது: declared region-ஐ per-data-class allowlist-க்கு CI-இல் assert செய்யவும், mismatch-ஐ fail the build செய்யவும்.

> **Design document-இல் மட்டுமே வாழும் residency requirement, one-line config change மீறக்கூடிய requirement.**

### Gateway pattern மற்றும் statelessness

A I அமைப்புகள் பெரும்பாலும் model calls-ஐ application code-இலிருந்து providers-ஐ அழைப்பதை விட ஒரு ஒற்றை outbound gateway வழியாக route செய்கின்றன. இது egress-ஐ centralise செய்கிறது — ஒவ்வொரு model call-உம் ஒரு point வழியாக செல்கிறது, cost, latency, volume measurable. provider swappable ஆக்குகிறது — application capability பெயரிடுகிறது; gateway அதை provider மற்றும் region-க்கு resolve செய்கிறது. residency enforceable ஆக்குகிறது — gateway provider-இன் region முடிவு செய்யப்படும் இடம், obligation met அல்லது broken ஆகும் இடம். failure shared ஆக்குகிறது — ஒரு gateway ஒரு blast radius; அதன் outage model-dependent ஒவ்வொரு feature-இன் outage.

கடைசி வரிசை நேர்மையான செலவு. centralised gateway ஒரு **single point of compliance மற்றும் single point of failure**, இரண்டு பக்கங்களிலிருந்து பார்க்கப்படும் ஒரே design decision. gateway-க்கு சொந்த degradation plan தேவை — fallback provider, circuit breaker, no provider reachable போது ஒரு stated behaviour — அதன் unavailability partial degradation அல்ல, model-dependent எதற்கும் total.

design-இல் மற்றும் retrofit-இல் மிகவும் விலையுயர்ந்த மிக மலிவான resilience property statelessness: process session, upload in progress, restart அழிக்கும் pending work queue எதையும் வைத்திருக்காது. அதனுடன், scaling replication, deploys safe, machine death inconvenience. அது இல்லாமல், அவை அனைத்தும் project ஆகின்றன. state இருக்க வேண்டிய இடத்தில், அதைப் பெயரிட்டு இடம் கொடுங்கள் — database, object store, queue. கொண்டு செல்ல வேண்டிய விதி:

> **State, process ஐ விட நீண்ட காலம் வாழும் ஒரு இடத்தைச் சேர்ந்தது, மேலும் process எந்த தருணத்திலும் notice இல்லாமல் replaceable ஆக இருக்க வேண்டும்.**

### Blast radius மற்றும் Availability-இன் செலவு

இரண்டு designs ஒரே boxes கொண்டிருக்கலாம், ஆனால் very different failure behaviour, box அல்லாத ஒரு பண்பைப் பொறுத்து: **இந்த பகுதி தோல்வியுறும்போது வேறு என்ன வேலை செய்வதை நிறுத்துகிறது.** retrieval store unavailable ஆக இருந்தால், assistant "நான் source-ஐ சரிபார்க்க முடியாது" என்று வெளிப்படையாகப் பதிலளிக்க முடியும் — அதற்குப் பதிலாக அது answers உருவாக்குகிறது, ungrounded. gateway unavailable ஆக இருந்தால், fallback provider அல்லது honest refusal. database primary lost ஆக இருந்தால், replica promoted, writes deliberately paused. ஒரு tenant-இன் தரவு வளர்ந்தால், per-tenant limits. எந்த தோல்வியாக இருந்தாலும், design obligation ஒரே மாதிரி: **ஒவ்வொரு dependency-க்கும் அதன் absence-இல் stated behaviour தேவை, மேலும் behaviour user-க்கு visible ஆக இருக்க வேண்டும், logs-க்கு மட்டும் அல்ல.**

Availability, specific, purchasable units-இல் வாங்கப்படுகிறது:

| Claim | Requires | Costs |
|---|---|---|
| Survives one process death | Load balancer பின்னால் ஒன்றுக்கு மேற்பட்ட instance | Double compute; shared state; session handling |
| Survives one zone failure | Independent zones-இல் replicas | Cross-zone latency; more moving parts |
| Survives one region failure | Data regions முழுவதும் replicated | **Residency obligation மீறக்கூடும்** — இந்த chapter தொடர்ந்து திரும்பும் conflict |
| Survives one bad deploy | Staged rollout, health checks, automatic rollback | Discipline, tooling, tested rollback |

மூன்றாவது வரிசை joke அல்ல. India-only தரவை வைத்திருக்கும் அமைப்புக்கு multi-region replication ஒரு resilience feature அல்ல; அது uptime justification உடன் கூடிய compliance incident. resilience மற்றும் residency conflict ஆகும்போது, residency wins, மேலும் resilience பதில் அதே jurisdiction-இல் இருக்கும் standby.

> **Unavailable dependency confident answer உருவாக்க அனுமதிக்காதீர்கள்.**

engineer against செய்ய வேண்டிய தோல்வி outage அல்ல. அது system papers over என்று outage — retrieval store timeout, generator parametric memory-இலிருந்து பதிலளிக்கிறது, fluently மற்றும் தவறாக, grounding ஒருபோதும் consulted இல்லை என்பதற்கு indication இல்லாமல்.

[BRANCH: "region காரணமாக deployment decision wrong ஆன ஒரு உண்மையான உதாரணத்தைக் காட்ட முடியுமா?"]
→ மாற்று 2: உதாரணங்கள்

### முக்கியமானது

> **Diagram, விஷயங்கள் எங்கு இயங்குகின்றன பற்றிய ஒரு promise, மேலும் விஷயங்கள் எங்கு இயங்குகின்றன என்பது operational-ஆக இருப்பதற்கு முன் legal கேள்வி.**

hook architect எந்த component-இலும் தவறாக இல்லை. design தோல்வியுற்றது, ஏனெனில் ஒரே ஒரு unstated field customer அதிகம் கவனித்த முடிவை carry செய்தது — field கூற மலிவானது, சேர்க்க விலையுயர்ந்தது.

எனவே ஒவ்வொரு architecture review-ம் style-ஐ விவாதிப்பதற்கு முன் இரண்டு கேள்விகளுக்குப் பதிலளிக்க வேண்டும்: **எந்த தரவு ஒவ்வொரு boundary-ஐ கடக்கிறது, அது எந்த region-இல் தங்குகிறது.** F3.1.1 integration-க்கு அதைக் கேட்க கற்றுக்கொடுத்தது. இந்த chapter உங்கள் சொந்த அமைப்புக்கு அதைக் கேட்க கற்றுக்கொடுக்கிறது — யாரிடமும் இல்லாத compliance posture-ஐ நீங்கள் appeal செய்ய முடியாது, அது உங்களுடையது என்பதால்.

### முடிவு — Lesson 2-க்கு முன் யோசிக்க

மூன்று கேள்விகள்:

1. boundary justify செய்யும் நான்கு forces-ஐப் பெயரிடுங்கள். default modular monolith ஏன்?
2. நீடிக்கும் சிதைவு கட்டுப்பாடு என்ன, அது noun அல்லது layer மூலம் சிதைவதை விட சிறந்தது ஏன்?
3. India-only தரவுக்கு multi-region replication compliance incident ஏன், resilience feature அல்ல?

Lesson 2 — Cloud Landing Zones and Containers — முன்: எது separate மற்றும் எந்த region-இல் ஒவ்வொரு பகுதியும் தங்குகிறது என்று நீங்கள் முடிவு செய்துள்ளீர்கள். அடுத்தது அந்த topology-இன் கீழுள்ள provisioning substrate — workload எந்த environment-இல் lands ஆகிறது, அது எதை reach செய்ய முடியும்.

---

## மாற்று 1: உவமை

> **தூண்டுதல்:** "ஏன் நான் எப்போதும் monolith தேர்வு செய்ய வேண்டும்? நான் படிக்கும் அனைத்தும் microservices modern பதில் என்று கூறுகின்றன."
> **நோக்கம்:** ஒரு monolith அல்லது modular monolith சரியான வடிவம் எப்போது என்பதை ஒரு city உவமை மூலம் விளக்குதல்.
> **காலம்:** ~2 நிமிடம்

இதை இப்படி யோசித்துப் பாருங்கள். monolith என்பது அனைவரும் வேலை செய்யும் ஒரு பெரிய கட்டிடம் போன்றது — ஒரு சமையலறை, ஒரு heating system, fire-rated walls, ஒவ்வொரு தளத்திலும் ஒரு exit. microservices architecture என்பது தனித்தனி கட்டிடங்களின் ஒரு சிறிய நகரம் போன்றது, ஒவ்வொன்றிற்கும் சொந்த utilities உள்ளன, roads மற்றும் delivery vans ஆகியவற்றால் இணைக்கப்பட்டுள்ளன.

நகரம் சிறப்பாகத் தெரிகிறது, இல்லையா? தனித்தனி கட்டிடங்கள், ஒன்றை மற்றொன்றை disturb செய்யாமல் ஒன்றை renovate செய்யலாம். capacity தேவைப்படும் கட்டிடத்திற்கு சக்தி சேர்க்கலாம். ஒரு கட்டிடம் தீப்பிடித்தால், அது நகரம் முழுவதையும் burn down செய்வதில்லை. அவைதான் நான்கு forces: independent change, independent scaling, independent failure, independent ownership.

ஆனால் brochure-இல் யாரும் வைக்காத செலவு இதுதான். நகரத்தில், ஒவ்வொரு delivery van-ம் road-ஐ கண்டுபிடிக்க வேண்டும், ஒவ்வொரு road-ம் traffic rule உள்ளது, ஒவ்வொரு rule-உம் நிலையாக maintained செய்ய வேண்டிய ஒரு contract. power company rates மாறினால், இருபது கட்டிடங்களுக்குத் தெரிவிக்க வேண்டும். warehouse-க்கான road மூடப்பட்டால், shop stock பெற முடியாது. மேலும் இரண்டு கட்டிடங்கள் money ஒன்றிலிருந்து மற்றொன்றுக்கு மாற்ற வேண்டும் என்றால் — shared transaction — அவை இரண்டும் நம்பும் ஒரு ஒற்றை vault இல்லை; receipts, confirmations மற்றும் undo செய்யும் திறன் உள்ள ஒரு courier system கட்ட வேண்டும். அதுவே distributed-data tax: நீங்கள் ஒரு எளிய அமைப்பை ஐந்து சிக்கலானவற்றுக்கும் ஒரு coordination problem-க்கும் மாற்றினீர்கள், அது முன்பு இருக்கவில்லை.

எனவே monolith எப்போது சரி? ஒரு team ஒரு விஷயத்தை ஒரே விகிதத்தில் மாற்றும் போது. நான்கு forces genuinely apply இல்லையெனில், நகரம் modern அல்ல — அது skyline உடன் கூடிய maintenance bill. அதனால்தான் பெரும்பாலான குழுக்களுக்கு நேர்மையான default modular monolith: ஒரு கட்டிடம், departments இடையே firewalls உடன், எனவே roads மற்றும் vans செலவில்லாமல் சில பிரிவினை பெறுகிறீர்கள். நான்கு forces-இல் எது உண்மையில் உங்களை கடுக்கிறது என்பதையும், புதிய coordination சிக்கல்கள் என்ன செலவு என்பதையும் நீங்கள் பெயரிட முடியும் போது மட்டுமே நகரத்திற்கு நகருங்கள்.

---

## மாற்று 2: உதாரணங்கள்

> **தூண்டுதல்:** "region காரணமாக deployment decision wrong ஆன ஒரு உண்மையான உதாரணத்தைக் காட்ட முடியுமா?"
> **நோக்கம்:** production-இல் region மற்றும் residency முடிவுகள் தவறாக நடப்பதற்கான உறுதியான உதாரணங்கள்.
> **காலம்:** ~2 நிமிடம்

இங்கு மூன்று region முடிவுகள் wrong ஆன உதாரணங்கள், மற்றும் ஒவ்வொன்றும் என்ன கற்பிக்கிறது.

**உதாரணம் 1: நாட்டை விட்டு வெளியேறிய handbook.** ஒரு mining நிறுவனம் தனது safety handbook-க்கு ஒரு internal assistant கட்டியது. diagram-இல் vector store இருந்தது, region கூறப்படவில்லை. vector store India-க்கு வெளியே ஒரு region-இல் hosted ஆக இருந்தது. embedding store, நிறுவனத்தின் internal handbook-இன் chunked text-ஐ வைத்திருந்தது, மேலும் நிறுவனத்தின் counsel handbook content-ஐ India-க்கு வெளியே செயல்படுத்த முடியாது என்று தீர்ப்பளித்துள்ளார். design procurement-இல் reject செய்யப்பட்டது — component தவறாக இருந்ததால் அல்ல, customer அதிகம் கவனித்த முடிவை சுமந்த ஒரே ஒரு unstated field காரணமாக. சரிசெய்வது rewrite அல்ல; diagram-இல் ஒவ்வொரு data-holding component-இன் region-ஐக் கூறுவது, reviewer lawful என்று சொல்ல முடியும். பாடம்: deployment diagram jurisdiction பற்றிய ஒரு அறிக்கை, unstated region ஒரு பதிலளிக்கப்படாத legal கேள்வி.

**உதாரணம் 2: border கடந்த backup.** ஒரு payment reconciliation service, resilience-க்காக database-ஐ இரண்டு regions முழுவதும் replicate செய்ய configured ஆனது. primary region fail ஆனபோது, standby promoted — standby India-க்கு வெளியே ஒரு region-இல் இருந்தது. service நான்கு மணி நேரத்தில் recovered, பின்னர் compliance, பணப்பரிவர்த்தனை தரவு India-க்கு வெளியே சேமிக்கப்பட்டு செயல்படுத்தப்பட்டது என்பதைக் கண்டறிந்தது, R B I directive பணப்பரிவர்த்தனை தரவு India-இல் மட்டுமே சேமிக்கப்பட வேண்டும் என்று கோருகிறது. India-only தரவுக்கு multi-region replication uptime justification உடன் compliance incident ஆக இருந்தது. சரிசெய்வது அதே jurisdiction-இல் ஒரு standby, longer recovery time accept செய்வது. பாடம்: resilience மற்றும் residency conflict ஆகும்போது, residency wins, மேலும் resilience பதில் jurisdiction-இல் இருக்க வேண்டும்.

**உதாரணம் 3: check இல்லாத config.** ஒரு fintech நிறுவனத்தின் model gateway, approved region-இல் provider-க்கு calls route செய்ய configured ஆனது. region, config file-இல் ஒரு value, deploy rights உள்ள எவரும் மாற்றலாம். ஒரு developer, latency debugging செய்து, region-ஐ faster inference உள்ள ஒன்றுக்கு மாற்றினார் — approved set-க்கு வெளியே உள்ள ஒன்று. test fail ஆகவில்லை, reviewer கவனிக்கவில்லை, personal data restricted destination-க்கு flow செய்ய ஆரம்பித்தது. breach வாரங்களுக்குப் பிறகு audit-இல் கண்டறியப்பட்டது. சரிசெய்வது "regions-ஐ கவனமாக" பற்றிய policy statement அல்ல. அது CI-இல் check: declared region-ஐ per-data-class allowlist-க்கு assert செய்யவும், mismatch-ஐ fail the build செய்யவும். பாடம்: design document-இல் மட்டுமே வாழும் residency requirement, one-line config change மீறக்கூடிய requirement.

மூன்றிலும் உள்ள pattern: failure component அல்லது bad technology choice இல்லை. அது unstated அல்லது unenforced property — region, replication, config value — design நின்ற legal கேள்வி.

---

## பிரிவுப் புள்ளிகளின் சுருக்கம்

| # | தூண்டுதல் உரை | முதன்மை உரையில் இருப்பிடம் | மாற்று |
|---|---|---|---|
| 1 | "ஏன் நான் எப்போதும் monolith தேர்வு செய்ய வேண்டும்? நான் படிக்கும் அனைத்தும் microservices modern பதில் என்று கூறுகின்றன." | துவக்கத்திற்குப் பிறகு — "Boundary எதற்காக" க்கு முன் | மாற்று 1: உவமை |
| 2 | "region காரணமாக deployment decision wrong ஆன ஒரு உண்மையான உதாரணத்தைக் காட்ட முடியுமா?" | "Blast radius மற்றும் Availability-இன் செலவு" க்குப் பிறகு — "முக்கியமானது" க்கு முன் | மாற்று 2: உதாரணங்கள் |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | ஆரம்ப வரைவு — adapted format: MAIN + Analogy + Examples | Arena Agent |
