---
title: FDE-F3.2.3 — குறியீட்டு அடிப்படையிலான உள்கட்டமைப்பு மற்றும் மீள்திறன் — விரிவுரை உரை (தமிழ்) (Telugu)
lesson_id: FDE-F3.2.3
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 6
language: te
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 7, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.2.3_Infrastructure-as-Code-and-Resilience.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)
---



# விரிவுரை உரை — F D E-F3.2.3: குறியீட்டு அடிப்படையிலான உள்கட்டமைப்பு மற்றும் மீள்திறன் (Telugu)

> **ఈ உரை ఏమిటి செய்கிறது:** F D E பாடத்திட்டம், Strand F3, Unit 7, Lesson 3 — குறியீட்டு அடிப்படையிலான உள்கட்டமைப்பு மற்றும் மீள்திறன் నాபதை கற்பிக்கும் குரல் ஆசிரியர். ஒருவருக்கு ஒருவர் உரையாடும் பாணி. விளக்கம், தொடர்பு, குறியீட்டு உதாரணங்கள் மூலம் ఈ உள்ளடக்கத்தை உண்மையாக உணர வைக்கிறது.
>
> **பயன்படுத்தும் முறை:** முதன்மை உரையே பிரதான கற்பித்தல். மாற்று உரைகள், ஒரு மாணவர் வேறு கோணம் தேவைப்படும்போது தூண்டுதல் புள்ளிகளில் செயல்படுத்தப்படும். குறியீட்டு உதாரணங்கள் அனைத்து மொழிகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## முதன்மை உரை

### துவக்கம் — மீளக்கட்ட ஒன்பது நாட்கள்

ஒரு payment reconciliation service அதன் primary region-ను இழக்கிறது. குழுவிடம் runbook, warm standby, confidence உள்ளது. standby నేనుகு மணி நேரத்தில் வருகிறது.

அது எதையும் செருகுவதில்லை, definition-இல் மூன்று விஷயங்கள் ஒருபோதும் இல்லாததால். launch-week emergency-இன் போது கைமுறையாக created ஆன ஒரு message broker topic, console screenshot-இல் மட்டுமே உள்ள retention policy உடன் — standby-இன் producer இல்லாத topic-க்கு publish செய்கிறது. கைமுறையாக issued செய்யப்பட்டு load balancer-இல் installed ஒரு TLS certificate — standby-இல் certificate இல்லை, service reached ஆகும் முன் ஒவ்வொரு client connection-ஐயும் fail செய்கிறது. old region-இன் scheduler-இல் இயங்கும் scheduled job, அதன் definition ஒருபோதும் exported செய்யப்படவில்லை — அது missing నాபதை யாரும் முதல் settlement cycle-இல், பதினோரு நாட்களுக்குப் பிறகு, ఏదిவும் reconcile చేయడానికిாதபோது கண்டறிகின்றனர்.

infrastructure மீட்புக்கு నేనుகு மணி நேரம்; system மீட்புக்கு ஒன்பது நாட்கள். gap chapter, அதன் வடிவம் பொதுவானது:

> **உங்கள் infrastructure నాபது நீங்கள் declared செய்த பகுதி, மேலும் யாரோ கைமுறையாகச் செய்த அனைத்தும். முதல் பகுதி minutes-இல் rebuilds ஆகிறது. இரண்டாவது பகுதி needing அதை மட்டுமே கண்டறியப்படுகிறது.**

ఆ குழுவில் யாரும் careless இல்லை. ஒவ்வொரு hand-made resource-உம் ஒரு குறிப்பிட்ட pressure-க்கு reasonable response — launch deadline, எங்கோ issued செய்யப்பட வேண்டிய certificate, இன்று இரவு இயங்க வேண்டிய job. தோல்வி structural ஆனது: **hand-made resource visible ஆகும் ఏ mechanism இல்லை**, மேலும் அதன் absence கவனிக்கும் test இல்லை.

இரண்டும் சரி செய்யக்కూడాியவை. ఏదిவும் discipline-ஆல் சரி செய்யப்படவில்லை.

[BRANCH: "infrastructure as code నాறால் உண்மையில் ఏమిటి? app-க்கு நாம் ஏற்கனவே code எழுதுகிறோம் — அதில் ఏమిటి வித்தியாசம்?"]
→ மாற்று 1: உவமை

### உள்கட்டமைப்பில் rebuild test

உங்கள் environment-இன் ஒவ்வொரு பகுதிக்கும் கேளுங்கள்: இது இப்போது delete செய்யப்பட்டால், version control-இல் உள்ள definition-இலிருந்து, human memory இல்லாமல், exactly reconstruct చేయడానికి முடியுமா? Yes, declared నాறு அர்த்தம். No, accidental — accidental infrastructure practice-இல் authoritative, review-இல் invisible, available விஷயங்களில் worst combination.

| Part of the environment | Declared | Accidental |
|---|---|---|
| Compute, networks, buckets, roles | Plan-இல்; reproducible | Clicked once; undocumented |
| DNS records | அதே pipeline-ஆல் managed | Registrar console-இல் edited |
| Certificates | Automatically issued மற்றும் renewed | Hand installed; expires யாரும் சொந்தமாக்காத தேதியில் |
| Scheduled jobs | Plan-இல் defined | Scheduler UI-இல் created |
| Secrets | Managed store-இலிருந்து name-ஆல் referenced | Console-இல் pasted |
| Data | **ஒருபோதும் reconstructable இல்லை** — கீழே பார்க்கவும் | — |

கடைசி வரிசை important asymmetry, infrastructure-as-code நிறுத்தும் இடம்.

### IaC, environment-ను reconstruct செய்கிறது, data ஐ కాదు

Infrastructure as code, compute, network, identity மற்றும் configuration rebuild చేయడానికి ஒரு definition-ను தருகிறது. data-க்கு அது எதையும் தரவில்லை — code-இல் defined database-இல் rows இல்லை. இது teams தங்கள் first serious restore-இன் போது catch చేయడానికిும் mistake ஐ సృష్టించడానికిுகிறது: plan run செய்கிறார்கள், அனைத்தும் green-గా வருகிறது, system empty ஆக உள்ளது. **Green, restored కాదు.** definition, data வைக்கும் திறனை restore செய்கிறது, data కాదు, மேலும் இரண்டும் completely different recovery mechanisms மற்றும் guarantees உடன் ఉన్నాయి.

| Layer | Reconstructed by | Guarantee measured in |
|---|---|---|
| Infrastructure | Definition apply செய்தல் | Minutes; continuously testable |
| Configuration | Definition apply செய்தல் | Minutes; continuously testable |
| Derived data — indexes, caches, aggregates | Source-இலிருந்து rebuild | Minutes to hours; tested చేయడానికి வேண்டும் |
| Source data — records, documents, ledgers | Backup-இலிருந்து restore | **RPO** — எவ்வளவு இழக்கிறீர்கள் |

மூன்றாவது வரிசை strand முழுவதும் உள்ள inheritance. F3.1.2 financial records immutable ஆக வைத்தது, decisions replay చేయడానికిும்; ఈ chapter-இன் பதிப்பு **rebuild test**: source-இலிருந்து reconstruct చేయడానికి முடியாத derived store derived కాదు. F3.2.1 மற்றும் F3.2.2 இரண்டும் இது உண்மை నాபதை நம்புகின்றன, vector index, cache, dashboard disposable ஆக இருந்தால் மட்டுமே அவற்றின் reconstruction real.

### Drift, மற்றும் அது ஏன் real enemy

Plan ஒரு விஷயத்தை சொல்கிறது; environment வேறு சொல்கிறது. வித்தியாசம் **drift**, மேலும் அதற்கு மூன்று sources, அவற்றில் ஒன்று மட்டுமே mistake. Emergency fix incident-இன் போது — இப்போது service restore செய்யவும் — definition-க்கு invisible, next apply-இல் lost ஆகும். Console convenience — ஒரு setting விரைவாக மாற்றவும் — definition இப்போது lie, next apply silently reverts செய்கிறது. Provider-side change — provider deprecates அல்லது differently defaults செய்கிறது — யாரும் acting இல்லாமல் environment மாறுகிறது.

முதலாவது மிகவும் ஆபத்தானது, ஏனெனில் pressure கீழ் அது **correct behaviour**. outage fix చేయడానికిும் engineer pipeline-ஆல் blocked செய்யக்కూడాாது; system fixed state capturable ஆக வேண்டும். அது process property, tool property కాదు, மேலும் named step தேவை: **pipeline வெளியே செய்யப்பட்ட ఏ மாற்றமும் incident closed ஆகுவதற்கு முன்பே definition-க்கு written back ஆக வேண்டும்.**

> **Emergency change, incident close செய்வதன் ஒரு பகுதியாக writing back இல்லாவிட்டால் permanent debt ஆகிறது.**

### Plan నాபது review artefact

Infrastructure மாற்றங்கள் application மாற்றங்களில் இல்லாத property உள்ளது: அவை state destroy செய்யலாம். database replace చేయడానికిும் `terraform apply` bad deploy కాదు; progress bar உடன் కూడాிய data loss event. control, change **plan-గా** reviewed ஆகுவது — source కాదు, computed diff — apply செய்வதற்கு முன்பே. ఏ serious IaC workflow-ம் diff produce செய்கிறது, அதற்கு approval தேவை, diff approved செய்யப்பட்டதல்ல எனில் build fail செய்கிறது. ఆ கடைசி clause, review formality కాదు என வேறுபடுத்துவது: **plan-ను மாற்றும் approval, approval కాదు.**

ஒவ்வொரு review-இலும் மூன்று plan-level checks சொந்தமாக இருக்க வேண்டும்: destruction அல்லது replacement-க்கு marked ఏ resource-உம்; identity, network அல்லது egress-இல் ஏதேனும் மாற்றம்; protection flag absent உள்ள ఏ resource-உம் — typo-ஆல் delete செய்யக்కూడాிய database. నేనుகாவது cultural, கூற மதிப்புள்ளது: plan small ஆக இருக்க வேண்டும். இருநூறு மாற்றங்கள் உள்ள plan, review చేయడానికిும் ஒருவரும் இல்லை.

State source of truth, எனவே ஒன்றாக treat செய்யவும். IaC பின்னாலுள்ள mechanism — definition to real resources map చేయడానికిும் state file — itself sensitive, itself source of truth:

| Property | Consequence |
|---|---|
| அது ஒவ்வொரு resource மற்றும் அதன் attributes ஐ recorded செய்கிறது | அது plaintext-இல் secrets ஐ frequent முறையில் கொண்டுள்ளது |
| அதன் loss, environment orphaned నాறு அர்த்தம் | Resources ఉన్నాయి, management இல்லை; rebuild, manual adoption தேவை |
| அதன் corruption silent ஆனது | Mismatched state, wrong things destroy చేయడానికిும் plan produce செய்கிறது |
| Concurrent application, அதை corrupt செய்கிறது | ஒரே நேரத்தில் two applies, lock தேவை |

எனவே: remote backend, locked, versioned, access-controlled, **never committed**. repository-இல் state file, resource inventory உடன் attached credential leak.

### இரண்டு எண்கள்: RPO மற்றும் RTO

Resilience conversations stall, ஏனெனில் "how resilient is it" பதில் இல்லை. இரண்டு எண்கள், requirement-గా மாற்றுகின்றன. **RPO** — recovery point objective — எவ்வளவு recent data நாம் இழக்கலாம்? **RTO** — recovery time objective — எவ்வளவு நேரம் unavailable ஆக இருக்கலாம்? இரண்டும் business decisions, engineering కాదు, இரண்டும் usually document కాదు, யாரோ சொல்லும் வாக்கியத்தால் determined:

"Confirmed செய்யப்பட்ட settlement ஐ இழக்க முடியாது" — confirmed records-க்கு RPO effectively zero, இது synchronous durability ஐ forces செய்கிறது, nightly backup కాదు. "Dashboard down ஆக இருந்தால், finance காத்திருக்கிறது" — reporting-க்கு ஒரு மணி நேர RTO acceptable, ledger-க்கு అదిபோல் இல்லை.

Engineering value, ఈ இரண்டு எண்கள் specific mechanisms-గా decompose చేస్తాయి, mechanisms money ஐ differentiable வழியில் cost చేస్తాయి:

| RPO | Mechanism | Cost |
|---|---|---|
| ~24 hours | Nightly backup | Lowest; longest restore, largest loss window |
| ~1 hour | Continuous archiving / WAL shipping | Moderate |
| ~0 | Second zone-இல் synchronous replica | High; every write மீது latency penalty |

| RTO | Mechanism | Cost |
|---|---|---|
| Days | Backup-இலிருந்து restore, infrastructure rebuild | Lowest |
| Hours | Warm standby, pre-built images, tested plans | Moderate |
| Minutes | Active-active, automatic failover | Highest, மற்றும் residency உடன் conflict ஆகும் |

ఆ கடைசி cell, F3.2.1 raised conflict, இங்கு போவதில்லை: **one jurisdiction-இல் stay చేయడానికి வேண்டிய డేటాக்கு automatic cross-region failover resilience option కాదు.** நேர்மையான பதில் அதே jurisdiction-இல் ஒரு standby, longer RTO accept செய்வது — requirement-இல் *கூறுவது*, disaster-இல் கண்டறிவது కాదు.

### குழப்பப்படும் மூன்று வார்த்தைகள்

Replication, backup, rebuild மூன்று different mechanisms, மூன்று different guarantees, அவற்றை குழப்புவது குழுக்கள் அவற்றில் எதையும் இல்லை என கண்டறியும் வழி.

| Mechanism | Protects against | **Not** protect against |
|---|---|---|
| **Replication** | Node அல்லது zone இழப்பு | Deletion, corruption, ransomware — error milliseconds-இல் propagates |
| **Backup** | Deletion, corruption, ransomware, bad migration | Node failure, itself — restore மெதுவானது |
| **Rebuild** | Derived அனைத்தும் இழப்பு | Authoritative எதன் இழப்பும் இல்லை |

Replication, most misunderstood. replicated database backed up కాదు: migration 10:04-இல் column delete செய்தால், replica 10:04-இல் delete செய்கிறது, faithfully, another zone-இல். **Replication availability பாதுகாக்கிறது; backup correctness பாதுகாக்கிறது.** replica ஐ backup ஆக treat చేయడానికిும் குழுக்கள், restore-இல் ఏదిவும் restore చేయడానికి முடியாத போது வேறுபாட்டைக் கண்டறிகின்றன. complement கூற மதிப்புள்ளது: rebuild procedure இல்லாத backup, correctness பாதுகாக்கிறது availability కాదు, hook-இல் உள்ள nine-day gap.

### இருப்பவை, நீங்கள் restore செய்த ஒன்றே

Backup నాபது ஒரு file. recovery capability కాదు, இரண்டிற்கும் இடையிலான தூரம் first restore attempt-இல் அளவிடப்படுகிறது — incident ஆகும் போது, worst possible time: backup partial, old filter-ஆல் ஒரு table excluded; credentials expired, key store failed region-இல் இருந்தது; restore procedure யாரும் installed చేయడానికిாத tool version ஐ reference செய்கிறது; backup correct region-இல் உள்ளது restore target இல்லை; restore nine hours எடுக்கும், RTO இரண்டுக்கு எதிராக. இவை ఏదిவும் exotic కాదు. அனைத்தும் drill மூலம் கண்டறியப்படுகின்றன, வேறு எதனாலும் இல்லை. **Never run செய்யப்பட்ட restore unknown RTO உடன் உள்ளது, unknown RTO plan కాదు — document attached hope.**

Exercises இரண்டு வடிவங்கள், different purposes. **Restore drill** "we recover முடியுமா, எவ்வளவு நேரம் எடுக்கும்?" — few hours, scheduled, non-disruptive, மேலும் அதன் முழு மதிப்பு boring ஆகுவது. **Game day / failure injection** "system, practice-இல் இது fail అవుతుందిபோது ఏమిటి செய்கிறது?" — Higher; controlled environment தேவை அல்லது real courage.

Game day, designed degradation tested ஆகும் இடம்: gateway kill செய்யவும், certificate expire செய்யவும், replica remove செய்யவும், system abstains honestly அல்லது nothing-இலிருந்து confidently பதிலளிக்கிறதா என கவனிக்கவும். F3.2.1, every dependency-இன் absence-க்கு user-visible behaviour தேவை. game day, ఆ behaviour specified నాபதை நீங்கள் அறியும் வழி. first run-இல் usually இல்லை.

### Postmortem, resilience system-இன் ஒரு பகுதி

Recovery exercises மற்றும் real incidents இரண்டும் விரைவில் decay చేయడానికిும் knowledge produce చేస్తాయి. mechanism, specific shape உடன் written record retains செய்கிறது:

| Element | ஏன் |
|---|---|
| ఏమిటి நடந்தது, timeline-இல் | Reconstructable facts, impressions కాదు |
| நாம் ఏమిటి நம்பினோம், மற்றும் எப்போது | Belief, design failed இடம், event కాదు |
| ఏమిటి சிறப்பாக அல்லது மோசமாக செய்தது | Detection மற்றும் mitigation path |
| நாம் ఏమిటి மாற்றுவோம் | Owners உடன் Actions |
| நாம் ఏమిటి மாற்ற மாட்டோம், ஏன் | Act చేయడానికిாத முடிவு, relitigated ஆகாமல் recorded |

கடைசி வரிசை குழுக்கள் omit செய்வது, அதன் absence ஒவ்வொரு காலாண்டும் ஒரே விவாதத்தை உண்டாக்குகிறது. deliberate non-action, omission ஆகிருந்து decision ஆக மாற்றுகிறது — late data, boundary justification, scope பற்றி ఈ strand செய்த அதே move: **choice visible ஆக்கவும், defend அல்லது revisit చేయడానికి, silently assumed కాదు.**

### Strand முடித்தல்

Six lessons ago, ఈ strand payment-data jurisdiction மீதான procurement rejection-உடன் தொடங்கியது. இங்கு முடிகிறது, arc whole பார்க்க மதிப்புள்ளது:

| Lesson | அது தீர்த்த கேள்வி |
|---|---|
| F3.1.1 Integration patterns | ఈ தரவு எங்கு போகலாம், யாருடைய consent authorise செய்கிறது? |
| F3.1.2 Reliability and contracts | ఈ effect duplicate ஆகுமா, நாம் அதை exactly once ஆக்க எப்படி? |
| F3.1.3 Identity and authorization | இதை யார் invoke செய்யலாம், forget சாத்தியமற்ற boundary எங்குள்ளது? |
| F3.2.1 Boundaries and deployment shape | எது separate ஆக இருக்க வேண்டும், ఏ region-இல் ஒவ்வொரு பகுதியும் தங்குகிறது? |
| F3.2.2 Landing zones and containers | இது ఏ environment-இல் lands ஆகிறது, அது எதை reach చేయడానికిும்? |
| F3.2.3 Infrastructure as code and resilience | நாம் அதை rebuild చేయడానికి முடியுமா, environment-இன் ஒரு பகுதி இருப்பதை நிறுத்தினால் ఏమిటి நடக்கிறது? |

அவை அனைத்தும், enterprise customer's architect அல்லது counsel-ஆல் கேட்கப்படும் ప్రశ్నகள், மேலும் ஒவ்வொன்றிற்கும் **asserted కాదు, checkable** பதில் இருக்க வேண்டும்.

[BRANCH: "restore చేయడానికి முடியாத backup-இன் ஒரு నిజమైన உதாரணத்தைக் காட்ட முடியுமா?"]
→ மாற்று 2: உதாரணங்கள்

### முக்கியமானது

> **Resilience, நீங்கள் assert చేయడానికిும் property కాదు. நீங்கள் executed செய்த ஒரு procedure, measured duration உடன்.**

Hook-இன் குழுவிடம் runbook, standby, confidence இருந்தது. completed reconstruction இல்லை, அதனால் three hand-made resources system அவற்றை needing முன் invisible ஆக இருந்தன — ஒன்பது நாட்கள் never true ஆன definition கண்டறிய செலவிடப்பட்டது.

அது Strand F3 முழுவதும் ஒரு வாக்கியத்தில். ஒவ்வொரு chapter, same ప్రశ్నயை different register-இல் கேட்டது: *ఈ claim checkable ஆகுமா?* தரவு எங்கு போகலாம். effect duplicate ஆகுமா. யார் invoke செய்யலாம். எது separate. அது எதை reach చేయడానికిும். அதை rebuild చేయడానికి முடியுமா. **Artefact பின்னால் உள்ள claim enterprise review survive செய்கிறது; ஒன்றுமில்லாத claim promise, F D E role அதை replace చేయడానికి உள்ளது.**

### ముగింపు — Strand F4-க்கு முன் யோசிக்க

மூன்று ప్రశ్నகள்:

1. drift-இன் மூன்று sources பெயரிடுங்கள். pressure கீழ் correct behaviour எது?
2. replication, backup, rebuild வேறுபாடு ఏమిటి? correctness எது பாதுகாக்கிறது?
3. "green" "restored" இல்லை ஏன்?

Strand F4 — Evaluation, Safety and Observability — முன்: ఈ strand-இல் கட்டப்பட்ட వ్యవస్థகள், அவை நல்லதா నాபதை முடிவு చేయడానికిும் discipline ஐ சந்திக்கின்றன — intended use இலிருந்து evaluation, RAG மற்றும் agent measurement, மேலும் policy இல் stated కాదు engineering-గా applied security, privacy மற்றும் compliance.

---

## மாற்று 1: உவமை

> **தூண்டுதல்:** "infrastructure as code నాறால் உண்மையில் ఏమిటి? app-க்கு நாம் ஏற்கனவே code எழுதுகிறோம் — அதில் ఏమిటి வித்தியாசம்?"
> **நோக்கம்:** house-blueprint உவமை மூலம் infrastructure as code விளக்குதல்.
> **காலம்:** ~2 நிமிடம்

இதை இப்படி யோசித்துப் பாருங்கள். application code, வீடு ఏమిటి செய்கிறது నాபதற்கான instructions — doors எங்கு, lights எப்படி on ஆகின்றன, thermostat எப்படி வேலை செய்கிறது. infrastructure as code, வீடு தானே నాபதற்கான blueprint — foundation, wiring, plumbing, roof.

crucial வேறுபாடு ఇదిதான். application code behaviour describe செய்கிறது. infrastructure code **existence** describe செய்கிறது. application code மாற்றினால், வீடு இன்னும் இருக்கிறது; behaviour differently ஆகிறது. infrastructure definition மாற்றினால், இருக்கும் விஷயத்தை மாற்றலாம் — ஒரு room சேர்க்கவும், wall நகர்த்தவும், water tank delete செய்யவும்.

ఆ வேறுபாட்டிற்கு ஒரு விளைவு உள்ளது. application code-இல் மாற்றம், usually old version shipping செய்வதன் மூலம் reversible. infrastructure மாற்றம், state destroy செய்யலாம். database replace చేయడానికిும் deployment bad deploy కాదు; progress bar உடன் కూడాிய data loss event. control வேறுபட்டது: apply செய்வதற்கு முன்பே **plan** — ఏమిటి மாறும் నాபதன் computed diff — review செய்யவும்.

blueprint உவமை அதை crisp ஆக்கும் பகுதி ఇదిதான். நீங்கள் blueprint-இலிருந்து வீடு கட்டுகிறீர்கள் నాறு வைத்துக்கொள்வோம். blueprint definition. build போது, ஒரு நபர் phone வழியாக extra window order செய்கிறார், விரைவானது నాபதால், builder install செய்கிறார், blueprint ஐ update செய்யவில்லை. blueprint இப்போது reality match చేయడానికిாத வீட்டை describe செய்கிறது. next time someone blueprint இலிருந்து build செய்தால், window missing. అదిதான் **drift**: plan ஒரு விஷயத்தை சொல்கிறது, environment வேறு சொல்கிறது.

blueprint தேவைப்படும் விதி simple: வீட்டை blueprint வெளியே மாற்றினால், job sign off ஆகுவதற்கு முன்பே blueprint update செய்யவும். incident close செய்வதன் ஒரு பகுதியாக writing back இல்லாமல் emergency change permanent debt ஆகிறது.

blueprint analogy முடிக்கும் பகுதி ఇదిதான். blueprint வீட்டை rebuild చేయడానికి முடியும். దానికిள்ள furniture ஐ முடியாது. blueprint walls, wiring, plumbing restore செய்கிறது — home hold చేయడానికిும் திறன். furniture, photos, documents inside data, completely different recovery mechanism தேவை: backup, restore procedure நீங்கள் உண்மையில் run செய்திருக்கிறீர்கள். green — house came up — restored కాదు — home back కాదు.

---

## மாற்று 2: உதாரணங்கள்

> **தூண்டுதல்:** "restore చేయడానికి முடியாத backup-இன் ஒரு నిజమైన உதாரணத்தைக் காட்ட முடியுமா?"
> **நோக்கம்:** production-இல் backup மற்றும் reconstruction failures-க்கான உறுதியான உதாரணங்கள்.
> **காலம்:** ~2 நிமிடம்

இங்கு மூன்று backup மற்றும் reconstruction failures, மற்றும் ஒவ்வொன்றும் ఏమిటి கற்பிக்கிறது.

**உதாரணம் 1: isolate செய்யப்படாத backup.** ஒரு payments நிறுவனம் database backups ஐ, live database உடன் ஒரே cloud account-இல், அதே credentials உடன் stored செய்தது. application compromised ஆனபோது, attacker live database மற்றும் backups இரண்டையும் reach చేయడానికి முடிந்தது — இரண்டையும் delete செய்தார். நிறுவனத்திடம் backup இருந்தது, primary-இன் credentials உடன் reachable ஆக இருந்தது, அதனால் அது second copy same risk, recovery mechanism కాదు. సరైనசெய்வது backups, separate account, separate credentials, policy உடன் retained செய்வது. பாடம்: primary-இன் credentials உடன் reachable backup backup కాదు.

**உதாரணம் 2: ஒன்பது மணி நேரம் எடுத்த restore.** ஒரு SaaS நிறுவனத்திடம் nightly backups, RTO இரண்டு மணி நேரம் இருந்தன. database failed ஆனபோது, restore தொடங்கினர் — backup partial నాறு கண்டறிந்தனர், old filter-ஆல் ஒரு table excluded. restore చేయడానికి முடிந்தது missing table, complete backup nine hours பழமையானது. restore procedure யாரும் installed చేయడానికిாத tool version ஐ reference செய்தது అనే విషయాన్నిயும் கண்டறிந்தனர். full restore nine hours எடுத்தது, RTO இரண்டுக்கு எதிராக. సరైనசெய்வது faster backup కాదు. scheduled, non-disruptive restore drill, incident முன்பே இரண்டு problems ஐ கண்டறியும். பாடம்: never run செய்யப்பட்ட restore unknown RTO.

**உதாரணம் 3: hand-made topic.** ஒரு payment reconciliation service primary region ஐ இழந்தது. standby నేనుகு மணி நேரத்தில் வந்தது — எதையும் செருகவில்லை, message broker topic launch-week emergency-இன் போது கைமுறையாக created ஆனது, retention policy console screenshot-இல் மட்டுமே இருந்தது. standby-இன் producer இல்லாத topic-க்கு publish செய்தது. topic **accidental infrastructure**: இருந்தது, authoritative ஆக இருந்தது, definition-க்கு invisible ஆக இருந்தது. సరైనசெய்வது topic ஐ re-document செய்வது కాదు. reconstruction drill — empty account-இல் environment-ను அதன் definition-இலிருந்து rebuild, missing topic கண்டறியும் completeness check. பாடம்: infrastructure நீங்கள் declared செய்த பகுதி மற்றும் யாரோ கைமுறையாகச் செய்த அனைத்தும், முதல் பகுதி minutes-இல் rebuilds ஆகிறது.

மூன்றிலும் உள்ள pattern: failure missing backup அல்லது missing topic కాదు. recovery capability exercised ஆகாதது — backup complete, credentials வேலை చేస్తాయి, procedure current, definition true నాபதை யாரும் அறியவில்லை.

---

## వర్గంப் புள்ளிகளின் சுருக்கம்

| # | தூண்டுதல் உரை | முதன்மை உரையில் இருப்பிடம் | மாற்று |
|---|---|---|---|
| 1 | "infrastructure as code నాறால் உண்மையில் ఏమిటి? app-க்கு நாம் ஏற்கனவே code எழுதுகிறோம் — அதில் ఏమిటి வித்தியாசம்?" | துவக்கத்திற்குப் பிறகு — "உள்கட்டமைப்பில் rebuild test" க்கு முன் | மாற்று 1: உவமை |
| 2 | "restore చేయడానికి முடியாத backup-இன் ஒரு నిజమైన உதாரணத்தைக் காட்ட முடியுமா?" | "Strand முடித்தல்" க்குப் பிறகு — "முக்கியமானது" க்கு முன் | மாற்று 2: உதாரணங்கள் |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | ஆரம்ப வரைவு — adapted format: MAIN + Analogy + Examples | Arena Agent |
