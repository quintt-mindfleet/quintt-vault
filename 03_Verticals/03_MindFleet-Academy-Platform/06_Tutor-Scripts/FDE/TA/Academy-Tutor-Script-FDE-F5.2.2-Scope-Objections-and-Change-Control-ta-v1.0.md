---
title: FDE-F5.2.2 — Scope, Objections and Change Control — ஆசிரியர் ஸ்கிரிப்ட் (தமிழ்)
lesson_id: FDE-F5.2.2
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 2
language: ta
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 11, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.2.2_Scope-Objections-and-Change-Control.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: ta-IN-ValluvarNeural (Male) / ta-IN-PallaviNeural (Female)
---


# ஆசிரியர் ஸ்கிரிப்ட் — F D E-F5.2.2: scope, objections and change control

> **இந்த ஸ்கிரிப்ட் என்ன செய்கிறது:** F D E Programme, Strand F5, Unit 11, Lesson 2 — scope management, objections, change control கற்பிக்கிறது. ஒரு மாணவருடன் உரையாடும் ஆசிரியர் நடையில். விளக்கம், தொடர்பு, கோட் உதாரணங்கள் மூலம் இந்த பொருளை உண்மையில் உணர வைக்கிறது.
>
> **பயன்பாடு:** முக்கிய ஸ்கிரிப்ட்தான் முதல் கற்பித்தல். விருப்ப ஸ்கிரிப்ட்கள் branching points-இல் மாணவருக்கு வேறு கோணம் தேவைப்படும்போது செயல்படுத்தப்படும். கோட் உதாரணங்கள் அனைத்து மொழி பதிப்புகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## முக்கிய ஸ்கிரிப்ட்

### தொடக்கம் — யாரும் recorded செய்யாத change

Customer-இன் operations lead, weekly call-இல், ஒரு சிறிய விஷயம் கேட்கிறார்: export customer-இன் சொந்த reference number மற்றும் system's ஆக உள்ளடக்க வேண்டும்.

அது reasonable request. சிறியது. Call-இல் engineer yes என்று சொல்கிறார், ஏனெனில் one-field change என்று சொல்ல முடியாது absurd, மற்றும் alternative process பற்றிய conversation, change-ஐ விட நீளமானது.

எதுவும் எழுதப்படவில்லை. Field சேர்க்கப்படுகிறது. Half a day எடுக்கிறது, அது பிரச்சினை இல்லை.

பிரச்சினை ஆறு வாரங்களுக்குப் பிறகு வருகிறது, மூன்று instalments-இல். Field legacy records-இல் inconsistently populated ஆகிறது, அதனால் backfill தேவை, data decision தேவை, customer's finance team தேவை. Export format changes, downstream reconciliation break ஆகிறது, customer mention செய்யவில்லை, export எது consume செய்கிறது என்று யாரும் கேட்கவில்லை. Original schedule slack எதுவும் இல்லை, இப்போது அந்த வாரத்தில் half-day unplanned work உள்ளது.

Close-இல், customer's project manager delivery late என்று சொல்கிறார். Delivery team change made என்று சொல்கிறது. Change request இல்லை, அதனால் discussion memory பற்றியது, memory work செய்யச் சொல்லப்படாத நபருக்கு சாதகமாக உள்ளது.

> **Change-இன் size field-இன் size அல்ல. அது field touches எல்லாவற்றின் size, nobody moment-இல் nod அப்போது தெரியாது.**

[BRANCH: "position மற்றும் interest-இன் வித்தியாசம் என்ன? ஒரே மாதிரி இருக்கிறது."]
→ விருப்பம் 1: analogy

### Objection என்பது interest over position

Almost every objection **position**-ஆக வருகிறது — objector விரும்புவது என்ன என்பது statement — almost every position **interest**-ஆக மாற்று — அவர்கள் பாதுகாக்கும் ஒன்று. Position உடன் respond செய்வது argument தருகிறது; interest உடன் respond செய்வது solution தருகிறது.

| Position, stated | Interest, unstated |
|---|---|
| "Our data quality-உடன் இது ஒருபோதும் வேலை செய்யாது." | "It fails போது நான் blame செய்யப்படுவேன், அது live ஆன பிறகு அதை stop செய்ய வழி இல்லை." |
| "New அல்ல existing system-இல் இது வேண்டும்." | "My team another tool absorb செய்ய முடியாது, headcount justify செய்ய முடியாது." |
| "Pilot whole organisation ஆக இருக்க வேண்டும், one team அல்ல." | "Small pilot ignore செய்யப்படும், இந்த mattering மீது credibility stake செய்துள்ளேன்." |
| "We already have a report that does this." | "This work மீது judgement போல் தெரிகிறது." |
| "It has to be auditable down to the individual action." | "Current design-இன் கீழ் discharge செய்ய முடியாத obligation உள்ளது, accountable ஆக இருக்கிறேன்." |

ஐந்தாவது row அங்கீகரிக்க வேண்டியது, ஏனெனில் objection **correct** ஆகும், frequently obstruction என்று heard ஆகிறது. Obligation name செய்யும் position பொதுவாக instrument-உடன் grounded — statute, regulator's direction, internal policy — மற்றும் F5.1.1 discipline apply செய்கிறது: accommodate செய்ய முடியுமா என்று முடிவு செய்வதற்கு முன் instrument-ஐ trace செய்யுங்கள். Frequently sound விட குறைவான செலவு, occasionally whole point.

### மூன்று kinds of objection, மூன்று வெவ்வேறு moves

Not all objections same kind, ஒன்றை மற்றொன்றாக treat செய்வது conversation waste செய்கிறது:

| Kind | அது என்ன | Move |
|---|---|---|
| **Factual** | World பற்றிய claim, wrong அல்லது right | Test செய்யுங்கள் — right என்றால் immediately concede, wrong என்றால் evidence produce செய்யுங்கள் |
| **Interest** | Objector protecting ஒன்று பற்றிய concern | Interest protect செய்யும் smallest accommodation find செய்யுங்கள் |
| **Authority** | Elsewhere-இலிருந்து objector மீது imposed constraint | Instrument trace செய்யுங்கள்; requirement, opinion அல்ல என்று treat செய்யுங்கள் |

Diagnostic follow-up question: **"இது உங்களுக்கு acceptable ஆக என்ன true ஆக வேண்டும்?"** Factual objection test உடன் answer செய்கிறது. Interest objection condition உடன் answer செய்கிறது — usually original position suggested விட smaller. Authority objection who imposed என்று name செய்து answer செய்கிறது.

நான்காவது category objection அல்ல, ஒன்றுடன் confusing expensive:

| Not an objection | அது உண்மையில் என்ன |
|---|---|
| Meeting-இல் silence, private-இல் resistance | Unstated interest, objector பற்றிய consequences பற்றியது |
| Repeatedly asked question | Concern answered ஆகவில்லை, addressed எத்தனை முறை |
| Conversation இல்லாமல் sponsor-க்கு escalation | Delivery recognise செய்யாத stake, heard ஆகும் இடத்தில் raised |

Repeated questions most common, most misinterpreted. Objector listen செய்யவில்லை என்பது அல்ல; nothing said so far worried என்று thing addressed ஆகவில்லை. **Answer the worry, not the question.**

### Tone content அல்ல

Objections heat உடன் வருகின்றன, heat objector's exposure பற்றியது, delivery பற்றியது அல்ல. Professional response two தனியாக பிரிக்கிறது, speech முன் thought-இல்:

| Delivered as | Containing | Response |
|---|---|---|
| Group-இல் sharp question | Legitimate factual challenge | Group-இல் முழுமையாக answer செய்யுங்கள்; sharpness address செய்ய வேண்டியது இல்லை |
| Long list of concerns | இரண்டு real ones, eight rehearsed | இரண்டை name செய்யுங்கள், அதை சொல்லுங்கள்: "two here load-bearing என்று நினைக்கிறேன்" |
| Absolute refusal | Specific condition | "If we did X, objection remove ஆகுமா?" |
| Delivery team மீது personal criticism | Usually accountability பற்றிய fear | Interest-க்கு கொண்டு செல்லுங்கள்: "இது fails என்றால் உங்களுக்கு என்ன நடக்கிறது?" |

கடைசி question uncomfortable, works. Competence dispute exposure conversation-ஆக convert செய்கிறது, objector விரும்பும் conversation, start செய்ய முடியாது.

### Facts-இல் fast concede, structure உடன் refuse

Objection factually correct என்றால், immediately completely அதை சொல்லுங்கள், பின்னர் அது என்ன மாற்றுகிறது என்று சொல்லுங்கள். Delay helps என்று வெர்ஷன் இல்லை.

Early concession credibility deposit. Defence பிறகு extracted concession defeat, objector மற்றும் watching அனைவராலும் remembered. Early concession possible F5.2.1 unverified list: not verified itemised team concession அனுமதிக்கிறது, delivery concede செய்யாமல்.

Boundary மட்டும் name செய்யும் refusal unwillingness என்று heard ஆகிறது. Professional refusal நான்கு பகுதிகள் உள்ளது:

| Part | Content | Example |
|---|---|---|
| **Acknowledgement** | Request-இன் terms-இல் request for என்ன | "You need the reference number because finance matches on it." |
| **Boundary** | என்ன செய்ய முடியாது, willingness பற்றிய fact system-ஆக stated | "Export format reconciliation consumed, அதனால் changing அதையும் changes." |
| **Alternative** | Interest serve செய்யும் smallest thing boundary-இல் | "We can add field screen-இல் now, export change next window format agreed முன்." |
| **Condition** | Full request possible ஆகும் என்ன | "Backfill legacy records-இல் செய்ய முடிந்தால், export change next week fits." |

நான்கு பகுதிகள் உடன் refusal பொதுவாக accepted, reason rhetorical அல்ல. Requester's interest alternative serve செய்கிறது, condition asked என்ன செய்ய வேண்டும் என்று சொல்கிறது. Path உடன் leave ஆகிறார்கள், wall அல்ல.

### Concede செய்யக்கூடாத concession

Request category ஒன்று correct answer no, alternative available இல்லை: **change engagement evidence produce ability removes.** Baseline measurement skip, real team உடன் pilot இல்லாமல், synthetic data உடன் demonstrate validated என்று call. Small accommodations போல் தோன்றுகின்றன, pilot purpose empty செய்கின்றன.

| Request | Why refused |
|---|---|
| "Baseline skip, தோராயமாக என்ன தெரியும்" | Outcome criterion unfalsifiable ஆகிறது, close assertion ஆகிறது |
| "Demo data pilot-க்கு, faster" | Pilot demo measure, adoption untested |
| "Go live everyone, phased rollout skip" | Counterfactual இல்லை, rollback இல்லை, failure unrecoverable |
| "Success criteria end-இல் decide செய்யலாம்" | Every criterion happened fit written |

Language matters. Effort grounds இல்லை refusal, effort negotiation invite. Evidentiary grounds இல்லை refusal: change engagement worked என்று தெரிந்துகொள்ள முடியாது, customer உட்பட. Framework almost always accepted, sponsor pilot prove ஒன்றும் இல்லை விரும்புவதில்லை.

### Every change buys something அல்லது owes something

Fixed engagement-இல் capacity finite. Accepted change consume செய்கிறது, நான்கு விஷயங்கள் consume செய்ய முடியும்:

| Change consume செய்ய முடியும் | Unknowingly consume செய்யும் அறிகுறி |
|---|---|
| **Time** | Date slips, காரணம் late discovered |
| **Committed feature** | Delta-இல் ஏதாவது silently வராது |
| **Test coverage or validation** | Path unverified ships, user found |
| **A dependency** | Engagement வெளியே உள்ள team critical path-இல் |

Discipline decision record-இல் ஒரு sentence: **"Accepting this displaces X."** எதையும் name செய்ய முடியாது என்றால், change genuinely free — occasionally true, configuration அல்லது copy change — அல்லது cost found இல்லை.

> **Named trade இல்லாமல் accepted change cost யாரோ வேறு யாரால் discovered, பின்னர், context இல்லாமல்.**

### Decision-இன் நான்கு fields

| Field | Why required |
|---|---|
| **What is being decided** | One sentence, behavior terms-இல், implementation அல்ல |
| **Why now** | Interest மற்றும் urgency — இல்லையெனில் decision revisited intelligently ஆக முடியாது |
| **What it displaces** | Trade, named |
| **Who decides, and by when** | Person, date, date pass என்ன நடக்கிறது |

நான்காவது field informal accommodation end செய்கிறது, default explicit ஆக்குகிறது. Decider இல்லாத decision most available-க்கு default ஆகிறது, பொதுவாக call-இல் engineer, yes சொல்வார்.

### Informal accommodation, அது worst failure ஏன்

Hook-இல் change தோல்வி reason precisely name செய்ய வேண்டியது: **change wrong அல்ல.** Reference number well right thing build ஆகலாம். தோல்வி plan no record channel உடன் entered, அதனால் sequence, resource, defend முடியவில்லை.

மூன்று properties informal accommodation uniquely destructive. Planning invisible — வேலை schedule எதிரும் appears, cost slippage வேறு இடத்தில் appears, அந்த வாரத்தில் இருந்த வேறு எதற்கும் attributed. Boundary unfalsifiable ஆக்குகிறது — once one request process வெளியே granted, every subsequent refusal preference rather than rule. Close-இல் defend முடியாது — record original scope மற்றும் missed date shows, miss caused change யாருடைய document-இலும் இல்லை.

Remedy rigidity அல்ல. Single, cheap convention: **change request answer moment-இல் "yes" அல்ல — "yes, and here is the record".** Change log-இல் one-line entry, requester முன் எழுதப்பட்டது, accommodation decision ஆக convert செய்கிறது, decision ninety seconds எடுக்கும்.

[BRANCH: "named trade இல்லாமல் accepted change உண்மையான உதாரணம் காட்ட முடியுமா?"]
→ விருப்பம் 2: examples

### Relationship spend செய்யாமல் no சொல்வது

Commercial reality — everything refuse செய்யும் delivery team மீண்டும் invited ஆகவில்லை, everything accept செய்யும் ஒன்று வெவ்வேறு வழியில் மீண்டும் invited ஆகவில்லை. Sustainable position reputation **hold செய்யும் boundary மற்றும் exists ஆகும் path:**

| Practice | Effect |
|---|---|
| Request refuse, interest அல்ல | Requester path உடன் leave ஆகிறார், wall அல்ல |
| Always trade out loud name செய்யுங்கள் | Requester decision receive அல்ல participate |
| Deferred register visible status note-இல் ஒவ்வொன்றிலும் keep செய்யுங்கள் | Deferrals sequencing என்று seen, refusal அல்ல |
| Each cycle possible என்றால் one small request deliver செய்யுங்கள் | Relationship flexibility evidence, process அல்ல |

### Boundary customer-க்கு service

Scope control self-protection என்று taught — team customer-இலிருந்து பாதுகாக்குதல். Framework predicts behavior produce செய்கிறது: rigid, adversarial, eventually circumvented.

Better framework boundary protects **customer evidence.** Every request absorb pilot late, too many things testing, change produced which result என்று சொல்ல முடியாது. Customer interest bounded engagement measurement produce செய்கிறது, activity produce செய்யும் unbounded அல்ல.

> **Customer-இலிருந்து உங்கள் capacity பாதுகாக்கவில்லை. Customer worked என்று தெரிந்துகொள்ளும் ability பாதுகாக்கிறீர்கள்.**

### முக்கியமான ஒன்று

> **Change request answer moment-இல் "yes" அல்ல. "Yes, and here is the record".**

Convention ninety seconds, delivery most destructive failure ordinary decision ஆக convert செய்கிறது. Hook change right thing build ஆகலாம்; தோல்வி sequence, defend, remember முடியவில்லை — engineering தோல்வி அல்ல.

### முடிவு — F5.2.3-க்கு முன் சிந்திக்க

மூன்று கேள்விகள்:

1. Objection position interest over. Position respond செய்வது argument, interest respond செய்வது solution ஏன்?
2. Professional refusal நான்கு பகுதிகள். அவை என்ன, நான்கு உடன் refusal accepted ஏன்?
3. Every change buys something owes something. Change consume செய்ய முடியும் நான்கு விஷயங்கள் name செய்யுங்கள், "Accepting this displaces X" discipline ஏன்?

**அடுத்து: F5.2.3 — Value Realization,** F5.1.3 outcome criterion finally measure செய்யப்படுகிறது, measurement inconvenient இருந்தாலும் honestly reported.

---

## விருப்பம் 1: ANALOGY

> **Trigger:** "position மற்றும் interest-இன் வித்தியாசம் என்ன? ஒரே மாதிரி இருக்கிறது."
> **Purpose:** negotiation analogy-ஐ பயன்படுத்தி position vs interest விளக்குகிறது.
> **duration:** ~2 min

இப்படி சிந்தியுங்கள். Customer meeting-க்குள் வருகிறீர்கள், export-க்கு new field சேர்க்க விரும்புகிறார். அது **position** — "reference number சேர்க்கவும்." ஆனால் அதற்கு கீழே interest, discover செய்ய வேண்டும்.

இப்போது customer சொல்கிறார்: "Reference number finance matches செய்ய வேண்டும் என்பதால் தேவை." அது position. Interest: "Finance data reconcile செய்ய வேண்டும், இப்போது own numbers-ஐ match செய்ய முடியாததால் manually செய்ய வேண்டும்." Position respond செய்வது — "field சேர்க்க மாட்டேன்" — argument கிடைக்கிறது. Interest respond செய்வது — "finance reconcile செய்ய எப்படி உதவுவது?" — export வெளியே solution find செய்யலாம். Maybe mapping table, maybe one-time backfill. Position interest stand-in.

மூன்று kinds of objections, மூன்று வெவ்வேறு moves:

**Factual** — "Our data quality-உடன் இது ஒருபோதும் வேலை செய்யாது." World claim. Move test செய்யுங்கள். Right என்றால் immediately concede — delay helps version இல்லை. Wrong என்றால் evidence produce செய்யுங்கள். Catch: objection fear stand-in. "It fails blame செய்யப்படுவேன், live ஆன பிறகு stop செய்ய வழி இல்லை." Interest.

**Interest** — "My team another tool absorb செய்ய முடியாது." Move interest protect செய்யும் smallest accommodation find செய்யுங்கள் — phased rollout, training session. Position அல்ல — "existing system-இல் இது வேண்டும்" — interest underneath.

**Authority** — "Individual action-க்கு down auditable இருக்க வேண்டும்." Obligation elsewhere-இலிருந்து imposed — statute, regulator, policy. Move instrument trace செய்யுங்கள்: எந்த specific regulation? Statute configuration satisfied ஆக முடியுமா, law required விட stricter internal policy? Requirement opinion அல்ல என்று treat செய்யுங்கள் — objection correct, frequently obstruction heard.

நான்காவது category — objection அல்ல — **repeated questions.** Customer same question மூன்று முறை asks. Listen செய்யவில்லை அல்ல. Nothing said worried thing addressed. Answer the worry, not the question.

Diagnostic question surfaces அனைத்தும்: **"இது acceptable உங்களுக்கு என்ன true ஆக வேண்டும்?"** Factual objection test உடன் answer. Interest objection condition உடன் — usually position suggested விட smaller. Authority objection who imposed என்று name செய்து answer.

So: position respond செய்யுங்கள், argument கிடைக்கும். Interest respond செய்யுங்கள், solution கிடைக்கும். ஐந்தாவது row — obligation name செய்யும் objection — correct ஆகும், frequently obstruction heard. Accommodate செய்ய முடியுமா என்று முடிவு செய்வதற்கு முன் instrument trace செய்யுங்கள்.

---

## விருப்பம் 2: EXAMPLES

> **trigger:** "named trade இல்லாமல் accepted change உண்மையான உதாரணம் காட்ட முடியுமா?
> **purpose:** change control disciplines practice-இல் concrete உதாரணங்கள்.
> **duration:** ~2 min

Change control மூன்று உதாரணங்கள், ஒவ்வொன்றும் கற்பிப்பது.

**Example 1: three weeks cost செய்த one-field change.** Customer operations lead export-இல் ஒரு field கேட்டார் — reference number. Engineer weekly call-இல் yes என்று சொன்னார். எதுவும் எழுதப்படவில்லை. ஆறு வாரங்களுக்குப் பிறகு, field legacy records-இல் inconsistently populated (backfill தேவை), export format change downstream reconciliation nobody mentioned break (finance team தேவை), schedule half-day unplanned work அந்த வாரத்தில். Close: customer delivery late என்று சொல்கிறார்; delivery team change made என்று சொல்கிறது; change request exists இல்லை. Lesson: **change size field size அல்ல. Field touches எல்லாவற்றின் size.** Remedy rigidity அல்ல — change log-இல் one-line entry, requester முன்: "yes, and here is the record."

**Example 2: concession made ஆகாது.** Sponsor "Baseline skip — roughly என்ன தெரியும்" என்று கேட்டார். Delivery team customer happy keep yes என்று சொன்னது. Pilot ran. Outcome criterion — "reconciliation two days-இலிருந்து one-ஆக falls" — unfalsifiable ஆகிறது, baseline இல்லை. Customer பின்னர் "முன்பு faster, ஆனால் our change அல்லது new temp?" யாரும் answer முடியாது. Lesson: **evidence produce ability removes change evidentiary grounds refused.** Baseline skip, demo data, everyone go live — small accommodations போல், pilot purpose empty. Effort grounds அல்ல evidentiary grounds refusal. "Change engagement worked என்று தெரிந்துகொள்ள முடியாது, உங்களுக்கு உட்பட." Framework almost always accepted.

**Example 3: four பகுதிகள் உடன் refusal.** Finance team export format change கேட்டது. Delivery team refuse — bare "no" அல்ல. (acknowledgement) "You need the reference number because finance matches on it." (boundary) "Export format reconciliation consumed, changing அதையும் changes." (alternative) "We can add field screen-இல் now, export change next window format agreed முன்." (condition) "Backfill legacy records-இல் செய்ய முடிந்தால், export change next week fits." Finance lead accepted, interest alternative serve, full request பாதை இருந்தது. Lesson: **four பகுதிகள் உடன் refusal பொதுவாக accepted,** interest serve, condition என்ன செய்ய வேண்டும் என்று சொல்கிறது. Path உடன் leave, wall அல்ல.

மூன்றிலும் pattern: change request answer moment-இல் "yes" அல்ல. "Yes, and here is the record." Every accepted change buys — time, committed feature, validation, dependency. Trade name செய்யுங்கள், cost someone else வேறு யாரால் discovered, பின்னர், context இல்லாமல்.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script-இல் இடம் | Alternative |
|---|---|---|---|
| 1 | "position மற்றும் interest-இன் வித்தியாசம் என்ன? ஒரே மாதிரி இருக்கிறது." | Opening-க்குப் பிறகு — "Objection interest over position" முன் | Alt 1: Analogy |
| 2 | "named trade இல்லாமல் accepted change உண்மையான உதாரணம் காட்ட முடியுமா?" | "Informal accommodation"-க்குப் பிறகு — "Relationship spend செய்யாமல் no" முன் | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
