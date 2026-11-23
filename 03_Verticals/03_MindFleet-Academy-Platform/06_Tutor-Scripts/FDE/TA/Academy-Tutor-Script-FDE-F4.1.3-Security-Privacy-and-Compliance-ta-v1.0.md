---
title: FDE-F4.1.3 — Security, Privacy and Compliance — ஆசிரியர் ஸ்கிரிப்ட் (தமிழ்)
lesson_id: FDE-F4.1.3
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 3
language: ta
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 8, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.1.3_Security-Privacy-and-Compliance.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: ta-IN-ValluvarNeural (Male) / ta-IN-PallaviNeural (Female)
---


# ஆசிரியர் ஸ்கிரிப்ட் — F D E-F4.1.3: Security, Privacy மற்றும் Compliance

> **இந்த ஸ்கிரிப்ட் என்ன செய்கிறது:** F D E Programme, Strand F4, Unit 8, Lesson 3 — Security, Privacy மற்றும் Compliance கற்பிக்கிறது. ஒரு மாணவருடன் உரையாடும் ஆசிரியர் நடையில். விளக்கம், தொடர்பு, கோட் உதாரணங்கள் மூலம் இந்த பொருளை உண்மையில் உணர வைக்கிறது.
>
> **பயன்பாடு:** முக்கிய ஸ்கிரிப்ட்தான் முதல் கற்பித்தல். விருப்ப ஸ்கிரிப்ட்கள் branching points-இல் மாணவருக்கு வேறு கோணம் தேவைப்படும்போது செயல்படுத்தப்படும். கோட் உதாரணங்கள் அனைத்து மொழி பதிப்புகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## முக்கிய ஸ்கிரிப்ட்

### தொடக்கம் — வேலை செய்த deletion

ஒரு learner erasure உரிமையை exercise செய்கிறார். platform அதை properly செய்கிறது: `users`-ல் row delete, profile gone, enrolment anonymised, request timestamp-உடன் complete marked.

ஆறு வாரங்களுக்குப் பிறகு, unrelated payment issue investigate செய்யும் support engineer transaction reference என்று logs-ல் search செய்கிறார். search learner-இன் **full email address மற்றும் employer-இன் salary structure பற்றிய paraphrased கேள்வி** திரும்புகிறது — debug log line-ல் captured, tutor call fail செய்த தருணத்தில், error handler request body diagnosis-க்கு useful என நினைத்ததால்.

மேலும் மூன்று searches, மூன்று இடங்கள்:

| எங்கு | என்ன மிஞ்சியது | யாரும் ஏன் expected செய்யவில்லை |
|---|---|---|
| A P I application log | Email, question text | Redaction success path-க்கு apply செய்யப்பட்டது; exception path whole request serialised |
| Vector index | Embedded question text | Embeddings derived data, deletion scope-ல் ஒருபோதும் இல்லை |
| Analytics export | Daily CSV, 400 நாட்கள் retained | Export separate store, separate schedule யாரும் owned செய்யவில்லை |
| Test fixture | Real ticket-லிருந்து sanitised-looking உதாரணம் | Sanitisation names removed, identifying detail இல்லை |

deletion வேலை செய்தது. person மறையவில்லை, **record ஒரே இடத்தில் இருக்கவில்லை** — developer நினைத்த இடங்களிலும், platform put செய்த இடங்களிலும் இருந்தது.

அந்த நான்கு stores ஒவ்வொன்றும் real problem solve செய்த engineer உருவாக்கியவை: debug log failure reproduce கடினம் என்பதால், embedding tutor retrieval தேவைப்பட்டதால், export dashboard history தேவைப்பட்டதால், fixture bug reproduction தேவைப்பட்டதால். **அவை எதுவும் செய்யப்பட்ட தருணத்தில் mistake அல்ல.** personal data எங்கு போகிறது என்ற model இல்லாமல் ஒவ்வொன்றும் செய்யப்பட்டது, model இந்த chapter வழங்குகிறது.

[BRANCH: "D P D P Act இங்கே உண்மையில் என்ன தேவைப்படுகிறது? Act பற்றி கேள்விப்பட்டேன் — engineering form என்ன?"]
→ விருப்பம் 1: analogy

### Redaction நீங்கள் மறந்த layer-ல் fail ஆகிறது

D P D P Act §8(4) மற்றும் §8(5), Data Fiduciary appropriate technical organisational measures, reasonable security safeguards implement செய்ய தேவைப்படுகின்றன. அந்த சொற்கள் statute; engineering form narrower, more useful:

> **Personal data collection point-ல் minimised, தேவைப்படும் ஒன்றைத் தவிர ஒவ்வொரு persistence point-லும் masked செய்யப்பட வேண்டும்.**

இரண்டு clauses, இரண்டும் testable. Minimisation schema decision. Masking pipeline decision. policy-ஆல் எதுவும் satisfied ஆகாது.

A I system CRUD application-ஐ விட personal data-ஐ அதிக இடங்களில் கையாளுகிறது, escape routes அதற்கேற்ப less obvious:

| Route | எப்படி நடக்கிறது | ஏன் missed ஆகிறது |
|---|---|---|
| **Prompt and context** | Retrieved documents personal data கொண்டுள்ளன, model provider-க்கு அனுப்பப்படுகின்றன | Provider system-இன் பகுதி என rather than recipient என கருதப்படுகிறது |
| **Model output** | Answer context-லிருந்து personal data paraphrases செய்கிறது | Output user-இன் சொந்த data, disclosure அல்ல என assumed செய்யப்படுகிறது |
| **Application logs** | Exception handlers request bodies serialise செய்கின்றன | Success paths redaction பெறுகின்றன; failure paths இல்லை |
| **Traces and spans** | Observability tooling request response payloads default-ஆக records செய்கிறது | Tool setup-ல் ஒருமுறை configured, setup செய்தவரால் |
| **Test fixtures eval items** | Real cases examples பயன்படுத்தப்படுகின்றன | "Already anonymised" என்பது belief, check அல்ல |

முதல் row இந்த domain-க்கு specific, architecture மாற்றும் ஒன்று. F3.2.2 model egress boundary என நிலைநாட்டியது; privacy consequence **provider Data Processor, personal data அனுப்புவது legal terms attached disclosure.**

hook-இன் failure பொது pattern: developer நினைத்த இடத்தில் redaction apply, data written இடத்தில் அல்ல. reliable placement **ஒவ்வொரு sink boundary-ல்**, call site-ல் அல்ல. control sink-ல் scrubbing stage, plus known-personal string sink-ஐ அடைய முடியாது என்ற test. **Test என்பது artefact** — "redaction எல்லா இடங்களிலும் apply செய்யப்பட்டதா?" review-ல் பதிலளிக்க முடியாது, "canary string log-ஐ அடைகிறதா?" என்பது இரண்டு வரி assertion.

மூன்று honest statements, privacy பற்றி completeness கூறும் chapter lying ஆகும்:

- **Pattern-based detectors pattern இல்லாததை miss செய்கின்றன.** Regex Aadhaar-format string, card number கண்டறிகிறது; "Chennai plant operations manager, wife unwell" கண்டறியாது.
- **Pseudonymisation anonymisation அல்ல.** Identifier token-ஆக replace செய்வது, retained field join மூலம் re-linkage allow செய்கிறது.
- **Minimisation masking-ஐ விட beat செய்கிறது.** Protect செய்ய மலிவான data, நீங்கள் ஒருபோதும் collected செய்யாத field.

மூன்றாவது sentence designs மாற்றும் ஒன்று. Stored question-and-answer history UX benefit உள்ள liability; benefit liability விட worth என்பது business decision, "நமக்கு தேவைப்படலாம்" என defaulting செய்வதை விட explicit ஆக செய்யப்பட வேண்டும்.

### Retention: record வாழும் ஏழு இடங்கள்

D P D P Act §8(7) purpose served அல்லது consent withdrawn ஆன பிறகு erasure தேவைப்படுகிறது, §12 Data Principal erasure உரிமை. Engineering consequence **erasure operation அல்ல, inventory.** நீங்கள் enumerate செய்யாததை delete முடியாது, enumeration data map — diagram அல்ல, owner per entry உள்ள register.

Modern system record primary table-ஐ விட அதிக இடங்களில் store செய்கிறது:

| # | இடம் | சாதாரண retention | deletion ஏன் miss செய்கிறது |
|---|---|---|---|
| 1 | Primary database row | Purpose முடியும் வரை | எல்லோரும் delete செய்வது |
| 2 | Application access logs | 30–400 நாட்கள் | Framework-ஆல் written, feature-ஆல் அல்ல |
| 3 | Traces telemetry | 7–90 நாட்கள் | Setup-ல் ஒருமுறை configured |
| 4 | Backups | 30–365 நாட்கள் | Backup restore deleted data re-creates செய்கிறது |
| 5 | Caches derived stores | Minutes indefinite | Ephemeral, assumption |
| 6 | Vector index embeddings | Rebuild வரை | Derived, "personal data அல்ல", forgotten |
| 7 | Analytics warehouse exports | 1–7 ஆண்டுகள் | Different team, different schedule |

**Backups:** backup point-in-time copy, restore lawfully erased data resurrect செய்கிறது. resolution erasure restore-ஐ மீண்டும் apply — F3.2.3 restore drill தேவைப்படும் documented, tested step. **Embeddings:** vector personal data இல்லை என்பது instinct, readable இல்லை என்பதால். instinct twice wrong — embedding invert அல்லது known text எதிராக matched, *chunk* அருகில் இருக்கிறது. Derived exempt அல்ல.

> **Erasure data map-இன் பண்பு. record வாழும் ஒவ்வொரு இடத்தையும் enumerate செய்ய முடியாவிட்டால், erasure முடியாது — நீங்கள் நினைத்த இடத்தை மட்டும் erase முடியும்.**

### Act impose செய்யும் இரண்டு schema requirements

Two sections prose obligations ஆக படிக்கின்றன, columns-ஆக நேரடியாக translate:

**§11 — information உரிமை.** Data Principal processing செய்யப்படும் personal data summary, processing activities, *data shared ஆன all other Data Fiduciaries Data Processors identities.* Engineering form **data subject-ஐ விட per queryable processor register**: which processors this person data பெற்றன, which instrument, which purpose.

**§8(6) — breach notification.** Data Fiduciary Board மற்றும் affected Data Principals personal data breach பற்றி notify செய்ய வேண்டும். notification window-க்குள் பதிலளிக்க தேவைப்படுகிறது, **which data subjects affected, what categories data** — telemetry-லிருந்து.

> **D P D P Act-இன் இரண்டு obligations, engineering terms-ல், index requirements: processors data subject-ஐ விட look up, data subjects incident-ஐ விட look up.**

### Engineering task அல்லாத launch gate

D P D P Act cross-border regime F3.1.1-இன் subject — open list notified negative list, destinations configuration. Engineering addition **instrument traffic-க்கு முன் முன்வருகிறது.**

Processor relationship personal data flows முன் executed data processing instrument தேவைப்படுகிறது, gate peculiar property உருவாக்குகிறது: launch blocker engineering clear முடியாது. platform-இன் own record: launch inference provider-க்கு compliant processing agreement executed முன் gated, gateway enforced — route synthetic data tested முடியும், real data instrument confirmed வரை blocked.

| Element | Engineering form |
|---|---|
| Instrument உள்ளது | Release checklist gate, counsel-ஆல் owned, engineering அல்ல |
| Data அதற்கு முன் flow ஆகாது | Gateway-level block, documentation note அல்ல |
| Testing தொடர்கிறது | Same route synthetic data, legal பின் serialised readiness அல்ல |
| Processing region | Declared, per data class asserted value |

மூன்றாவது row programme moving வைக்கும் ஒன்று: "legal signs வரை test முடியாது" என்பதற்கான மாற்று "synthetic data test, real data gateway-ல் block", இரண்டும் faster, safer.

[BRANCH: "consent boolean-ஆக stored ஆனதால் பிரச்சனை ஏற்பட்ட உண்மையான உதாரணம் காட்ட முடியுமா?"]
→ விருப்பம் 2: examples

### Consent as Code

D P D P Act §6 consent தேவைப்படுகிறது — free, specific, informed, unconditional, unambiguous, clear affirmative action, purpose தேவையான data-க்கு limited, withdrawable same ease ஆக. Boolean column எதையும் satisfied செய்யாது:

| Requirement | Boolean record செய்ய முடியாதது |
|---|---|
| **Specific** | எந்த purpose consent covers — one flag purpose-ஐ bind முடியாது |
| **Informed** | person உண்மையில் பார்த்த notice எந்த version |
| **Affirmative** | grant-ஐ constituted என்ன action, pre-ticked ஆனதா |
| **Equal ease உடன் withdrawable** | withdrawal எப்போது எப்படி நடந்தது |
| **Necessary data-க்கு limited** | ஒன்றும் இல்லை — nothing என்பது finding |

Engineering form **append-only consent event log**, current state events-லிருந்து derived, அவற்றுக்கு அருகில் stored அல்ல: subject purpose, notice version, timestamp mechanism, action (grant withdraw, both first-class events), evidence affirmative act.

இரண்டு consequences. **Notice version first-class field.** notice materially changes, previously given consent different disclosure. **Purpose binding withdrawal computable ஆக்கும் ஒன்று.** "Consent withdraw" unactionable; "purpose X-க்கு consent withdraw" query. ஒவ்வொரு derived store rule: X-க்கு consent withdrawn records delete, tombstone அல்லது rebuild.

> **Consent user-இல் இருக்கும் state அல்ல. Specific processing authorise செய்யும் events series, purpose இது names அளவிற்கு useful.**

§4 consent அல்லது §7-இன் specified legitimate use மீது processing அனுமதிக்கிறது. distinction withdrawal processing stop செய்கிறதா தீர்மானிக்கிறது: consent, processing நிறுத்த வேண்டும்; legitimate use, withdrawal apply ஆகாது, basis record செய்யப்பட வேண்டும். failure mode, consent inconvenient ஆகும் போது consent-based processing-க்கு legitimate use escape hatch பயன்படுத்துவது — legal judgement counsel உடையது, cheaper schema தேர்ந்தெடுக்கும் engineer அல்ல.

### Compliance surface, ஒரு அட்டவணை

| Obligation | Section | Engineering artefact |
|---|---|---|
| Lawful basis recorded | §4 | §7 ground, processing activity basis field |
| Notice given, versioned | §5, §6 | Notice version consent event உடன் stored |
| Consent events, purpose-bound | §6 | Mechanism evidence append-only log |
| Purpose-end withdrawal erasure | §6, §8(7), §12 | ஏழு-இடம் deletion, post-restore step, derived-store rule |
| Security safeguards | §8(4), §8(5) | Sinks redaction canary test; access control; encryption |
| Breach notification | §8(6) | Subject-by-incident index; timing measured |
| Children's data | §9 | Age assurance, no behavioural tracking targeted advertising |
| Processor disclosure | §11 | Processor register per subject queryable |
| Correction | §12 | Audit mutable; correction itself recorded |
| Grievance | §13 | Clock route, email address அல்ல |
| Cross-border destinations | §16 | Configuration routing, per data class asserted |

இரண்டு rows cautions. **Children's data (§9)** child age eighteen, children-க்கு directed tracking, behavioural monitoring, targeted advertising prohibits — learning product edge case அல்ல, engineering கேள்வி age assurance real, analytics pipeline "tracked ஆகக்கூடாது" category உள்ளதா. **SDF designation (§10)** government-ஆல் imposed, chosen அல்ல, DPIA, India-based DPO, independent annual audit. Design consequence anticipatory: DPIA மலிவானது, data map, processor register, retention schedule artefacts ஆக ஏற்கனவே exist.

### முக்கியமான ஒன்று

> **Enumerate செய்யாததை delete முடியாது, கண்டறிய முடியாதவர்-ஐ notify முடியாது.**

hook deletion competent, person remain, record row அல்ல — row plus system good reasons செய்த ஒவ்வொரு copy. professional habit jurisdiction மாற்றம் survive: **duty என கூறப்படும் obligation, discharge செய்தது என்பதை prove செய்யும் artefact என்ன என்று கேளுங்கள், artefact கட்டவும்.** retention policy deleting job இல்லை, redaction function canary test இல்லை, contract folder processor list — ஒவ்வொன்றும் test இல்லாத கூற்று. privacy work, untested claim உரக்க படிக்கப்படும் ஒன்று.

### Closing — F4.2.1 க்கு முன் என்ன சிந்திக்க வேண்டும்

மூன்று கேள்விகள்:

1. D P D P Act §8(4) §8(5) இரண்டு engineering rules ஆகின்றன. அவை என்ன, schema decision pipeline decision எது?
2. Backup restore lawfully erased data resurrect ஏன், restore drill safe என்ன step?
3. Boolean column §6 consent hold முடியாது ஏன், withdrawal computable என்ன ஆக்குகிறது?

F4.2.1 — Logs, Metrics and Traces — க்கு முன்: இந்த chapter constrain செய்த observability — record என்ன, must என்ன — evaluation, release gates, incidents சார்ந்த evidence ஆகிறது.

---

## விருப்பம் 1: analogy

> **trigger:** "D P D P Act இங்கே உண்மையில் என்ன தேவைப்படுகிறது? Act பற்றி கேள்விப்பட்டேன் — engineering form என்ன?"
> **purpose:** landlord-tenant analogy பயன்படுத்தி D P D P Act engineering consequences விளக்கவும்.
> **duration:** ~2 min

இதை இப்படி சிந்தியுங்கள். Privacy obligation landlord duty tenant போல. Law landlord tenant personal information safe, lease end deposit return, tenant-ஐ விட key வைத்திருப்பவர் யார் என்று கூற வேண்டும்.

ஆனால் — law duties terms-ல் எழுதப்பட்டுள்ளது, landlord உண்மையில் என்ன செய்கிறார் என்பதில் அல்ல. Engineering form உண்மையில் என்ன நடக்கிறது. "Personal information safe" ஆகிறது: tenant phone number public noticeboard-ல் எழுத வேண்டாம், mail table-ல் யாரும் read செய்யும் இடத்தில் வைக்க வேண்டாம். "Lease end deposit return" ஆகிறது: tenant வெளியேறும் போது flat empty செய்யவும் — posters மட்டும் எடுக்க வேண்டாம், drawer, cupboard, basement storage unit, attic backup box-ல் உள்ள சாமான்களை நிஜமாக அகற்றவும்.

Deletion story அதே. Learner platform-ஐ data erase கேட்டார் — lease முடிக்க. Platform database row delete, posters எடுத்தது போல. data log-லும் (landlord எழுதிய note), embedding store-லும் (maintenance team key copy), analytics export-லும் (accounts office spreadsheet), test fixture-லும் (problem demonstrate model flat). Person மறையவில்லை, record ஒரே இடத்தில் இருக்கவில்லை.

Landlord analogy consent part விளக்குகிறது. Boolean consent flag lease-ல் single checkbox "tenant agrees" போல. D P D P Act §6 specific consent தேவை — tenant *எதற்கு* agree செய்கிறார்? informed — lease terms *எந்த version*? affirmative — tenant உண்மையில் sign செய்தாரா, pre-ticked ஆனதா? equal ease உடன் withdrawable — tenant entered அதே door மூலம் வெளியேற முடியுமா? Checkbox எதையும் record செய்ய முடியாது. Engineering form event log: tenant ஒவ்வொரு முறை consent give withdraw, எந்த purpose, notice எந்த version, எந்த action. Consent tenant-இல் இருக்கும் state அல்ல — specific things authorise செய்யும் events series.

எனவே கேள்வி "நாம் compliant ஆக இருக்கிறோமா?" document இருப்பது என்ற அர்த்தத்தில் அல்ல. கேள்வி "duty discharge செய்தது என்பதை prove செய்யும் artefact என்ன?" — artefact கட்டவும்.

---

## விருப்பம் 2: examples

> **trigger:** "consent boolean-ஆக stored ஆனதால் பிரச்சனை ஏற்பட்ட உண்மையான உதாரணம் காட்ட முடியுமா?"
> **purpose:** production-ல் privacy consent failures concrete உதாரணங்கள்.
> **duration:** ~2 min

Privacy consent failures மூன்று உதாரணங்கள், ஒவ்வொன்றும் என்ன கற்பிக்கிறது.

**உதாரணம் 1: boolean withdraw முடியவில்லை.** Learning platform user record-ல் single `consent = true` boolean column stored. Learner marketing emails-க்கு consent withdraw கேட்டார். Support engineer boolean false ஆக flip — learner emails நிறுத்தினார். system-க்கு consent *covered*, learner பார்த்த notice version, withdrawal எப்போது நடந்தது என்ற record இல்லை. மாதங்கள் கழித்து, learner §11 கீழ் வைத்திருந்த data என்ன கேட்டார். Platform user row உற்பத்தி செய்ய முடிந்தது, but consent covers purposes, processors data பெற்றன, withdrawal analytics export-ஐ அடைந்ததா என்று கூற முடியவில்லை. Boolean decision இருந்தது என record செய்தது, decision எதற்காக என்பது அல்ல. lesson: consent event log purpose binding, state அல்ல.

**உதாரணம் 2: deletion vector index missed.** Knowledge-base assistant user queries embeddings vector index-ல் stored, retrieval. User erasure உரிமை exercise செய்தார். Platform user row, profile, enrolment delete. ஆறு வாரங்களுக்குப் பிறகு, support engineer user query found — embedded, raw text readable இல்லை, context-ஆல் identifiable — vector index-ல் இருந்தது. "Derived data personal data அல்ல" deletion scope வெளியே விட அனுமதித்த belief. lesson: derived exempt அல்ல; embedding reconstructable, built chunk அருகில் இருக்கிறது.

**உதாரணம் 3: erased data மீண்டும் வந்த backup.** SaaS platform nightly backups run. User account delete, row erased. மூன்று வாரங்களுக்குப் பிறகு, database failure restore-ஐ கட்டாயப்படுத்தியது — user row reappeared, backup snapshot erasure முன் taken. Platform post-restore erasure step இல்லை, disaster recovery exercise privacy incident, data மீண்டும் வந்த person-ஆல் கண்டறியப்பட்டது. lesson: backup point-in-time copy, restore lawfully erased data resurrect செய்கிறது; erasure restore-ஐ மீண்டும் apply, documented tested step.

மூன்றிலும் pattern: தோல்வி document இல்லை, bad actor அல்ல. decision scope record செய்யாத system, primary store delete derived அல்ல, backup restore erasure மீண்டும் apply செய்யாமல் — obligation intention rather than artefact ஆக reduced செய்யப்பட்டது, need செய்யும் தருணத்தில் ஒவ்வொன்றும் கண்டறியப்பட்டது.

---

## branching points இன் சுருக்கம்

| # | trigger text | main script-இல் இடம் | விருப்பம் |
|---|---|---|---|
| 1 | "D P D P Act இங்கே உண்மையில் என்ன தேவைப்படுகிறது? Act பற்றி கேள்விப்பட்டேன் — engineering form என்ன?" | Opening-க்குப் பிறகு — "Redaction நீங்கள் மறந்த layer-ல் fail ஆகிறது" க்கு முன் | விருப்பம் 1: analogy |
| 2 | "consent boolean-ஆக stored ஆனதால் பிரச்சனை ஏற்பட்ட உண்மையான உதாரணம் காட்ட முடியுமா?" | "Engineering task அல்லாத launch gate" க்குப் பிறகு — "Consent as Code" க்கு முன் | விருப்பம் 2: examples |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | முதல் draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
