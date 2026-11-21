---
title: FDE-F5.2.2 — Scope, Objections and Change Control — ஆசிரியர் ஸ்கிரிப்ட் (தமிழ்) (Kannada)
lesson_id: FDE-F5.2.2
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 2
language: kn
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F5, Unit 11, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.2.2_Scope-Objections-and-Change-Control.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)
---


# ஆசிரியர் ஸ்கிரிப்ட் — F D E-F5.2.2: scope, objections and change control (Kannada)

> **ಈ ஸ்கிரிப்ட் ಏನು செய்கிறது:** F D E Programme, Strand F5, Unit 11, Lesson 2 — scope management, objections, change control கற்பிக்கிறது. ஒரு மாணவருடன் உரையாடும் ஆசிரியர் நடையில். விளக்கம், தொடர்பு, கோட் உதாரணங்கள் மூலம் ಈ பொருளை உண்மையில் உணர வைக்கிறது.
>
> **பயன்பாடு:** ಪ್ರಮುಖ ஸ்கிரிப்ட்தான் முதல் கற்பித்தல். விருப்ப ஸ்கிரிப்ட்கள் branching points-இல் மாணவருக்கு வேறு கோணம் தேவைப்படும்போது செயல்படுத்தப்படும். கோட் உதாரணங்கள் அனைத்து மொழி பதிப்புகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## ಪ್ರಮುಖ ஸ்கிரிப்ட்

### ಆರಂಭ — யாரும் recorded ಮಾಡಲುாத change

Customer-இன் operations lead, weekly call-இல், ஒரு சிறிய விஷயம் கேட்கிறார்: export customer-இன் சொந்த reference number மற்றும் system's ஆக உள்ளடக்க வேண்டும்.

அது reasonable request. சிறியது. Call-இல் engineer yes ನನ್ನறு சொல்கிறார், ஏனெனில் one-field change ನನ್ನறு சொல்ல முடியாது absurd, மற்றும் alternative process பற்றிய conversation, change ಅನ್ನು விட நீளமானது.

ಯಾವುದುவும் எழுதப்படவில்லை. Field சேர்க்கப்படுகிறது. Half a day எடுக்கிறது, அது பிரச்சினை இல்லை.

பிரச்சினை ஆறு வாரங்களுக்குப் பிறகு வருகிறது, மூன்று instalments-இல். Field legacy records-இல் inconsistently populated ஆகிறது, அதனால் backfill தேவை, data decision தேவை, customer's finance team தேவை. Export format changes, downstream reconciliation break ஆகிறது, customer mention செய்யவில்லை, export எது consume செய்கிறது ನನ್ನறு யாரும் கேட்கவில்லை. Original schedule slack ಯಾವುದುவும் இல்லை, இப்போது ಆ வாரத்தில் half-day unplanned work உள்ளது.

Close-இல், customer's project manager delivery late ನನ್ನறு சொல்கிறார். Delivery team change made ನನ್ನறு சொல்கிறது. Change request இல்லை, அதனால் discussion memory பற்றியது, memory work செய்யச் சொல்லப்படாத நபருக்கு சாதகமாக உள்ளது.

> **Change-இன் size field-இன் size ಅಲ್ಲ. அது field touches எல்லாவற்றின் size, nobody moment-இல் nod அப்போது தெரியாது.**

[BRANCH: "position மற்றும் interest-இன் வித்தியாசம் ಏನು? ஒரே மாதிரி இருக்கிறது."]
→ விருப்பம் 1: analogy

### Objection ನನ್ನபது interest over position

Almost every objection **position**-ஆக வருகிறது — objector விரும்புவது ಏನು ನನ್ನபது statement — almost every position **interest**-ஆக மாற்று — அவர்கள் பாதுகாக்கும் ஒன்று. Position உடன் respond செய்வது argument தருகிறது; interest உடன் respond செய்வது solution தருகிறது.

| Position, stated | Interest, unstated |
|---|---|
| "Our data quality-உடன் இது ஒருபோதும் வேலை ಮಾಡಲುாது." | "It fails போது நான் blame செய்யப்படுவேன், அது live ஆன பிறகு அதை stop ಮಾಡಲು வழி இல்லை." |
| "New ಅಲ್ಲ existing system-இல் இது வேண்டும்." | "My team another tool absorb ಮಾಡಲು முடியாது, headcount justify ಮಾಡಲು முடியாது." |
| "Pilot whole organisation ஆக இருக்க வேண்டும், one team ಅಲ್ಲ." | "Small pilot ignore செய்யப்படும், ಈ mattering மீது credibility stake செய்துள்ளேன்." |
| "We already have a report that does this." | "This work மீது judgement போல் தெரிகிறது." |
| "It has to be auditable down to the individual action." | "Current design-இன் கீழ் discharge ಮಾಡಲು முடியாத obligation உள்ளது, accountable ஆக இருக்கிறேன்." |

ஐந்தாவது row அங்கீகரிக்க வேண்டியது, ஏனெனில் objection **correct** ஆகும், frequently obstruction ನನ್ನறு heard ஆகிறது. Obligation name ಮಾಡಲುும் position பொதுவாக instrument-உடன் grounded — statute, regulator's direction, internal policy — மற்றும் F5.1.1 discipline apply செய்கிறது: accommodate ಮಾಡಲು முடியுமா ನನ್ನறு முடிவு செய்வதற்கு முன் instrument ಅನ್ನು trace ಮಾಡಲುுங்கள். Frequently sound விட குறைவான செலவு, occasionally whole point.

### மூன்று kinds of objection, மூன்று வெவ்வேறு moves

Not all objections same kind, ஒன்றை மற்றொன்றாக treat செய்வது conversation waste செய்கிறது:

| Kind | அது ಏನು | Move |
|---|---|---|
| **Factual** | World பற்றிய claim, wrong அல்லது right | Test ಮಾಡಲುுங்கள் — right ನನ್ನறால் immediately concede, wrong ನನ್ನறால் evidence produce ಮಾಡಲುுங்கள் |
| **Interest** | Objector protecting ஒன்று பற்றிய concern | Interest protect ಮಾಡಲುும் smallest accommodation find ಮಾಡಲುுங்கள் |
| **Authority** | Elsewhere-இலிருந்து objector மீது imposed constraint | Instrument trace ಮಾಡಲುுங்கள்; requirement, opinion ಅಲ್ಲ ನನ್ನறு treat ಮಾಡಲುுங்கள் |

Diagnostic follow-up question: **"இது உங்களுக்கு acceptable ஆக ಏನು true ஆக வேண்டும்?"** Factual objection test உடன் answer செய்கிறது. Interest objection condition உடன் answer செய்கிறது — usually original position suggested விட smaller. Authority objection who imposed ನನ್ನறு name செய்து answer செய்கிறது.

ನಾನುகாவது category objection ಅಲ್ಲ, ஒன்றுடன் confusing expensive:

| Not an objection | அது உண்மையில் ಏನು |
|---|---|
| Meeting-இல் silence, private-இல் resistance | Unstated interest, objector பற்றிய consequences பற்றியது |
| Repeatedly asked question | Concern answered ஆகவில்லை, addressed எத்தனை முறை |
| Conversation இல்லாமல் sponsor-க்கு escalation | Delivery recognise ಮಾಡಲುாத stake, heard ஆகும் இடத்தில் raised |

Repeated questions most common, most misinterpreted. Objector listen செய்யவில்லை ನನ್ನபது ಅಲ್ಲ; nothing said so far worried ನನ್ನறு thing addressed ஆகவில்லை. **Answer the worry, not the question.**

### Tone content ಅಲ್ಲ

Objections heat உடன் வருகின்றன, heat objector's exposure பற்றியது, delivery பற்றியது ಅಲ್ಲ. Professional response two தனியாக பிரிக்கிறது, speech முன் thought-இல்:

| Delivered as | Containing | Response |
|---|---|---|
| Group-இல் sharp question | Legitimate factual challenge | Group-இல் முழுமையாக answer ಮಾಡಲುுங்கள்; sharpness address ಮಾಡಲು வேண்டியது இல்லை |
| Long list of concerns | இரண்டு real ones, eight rehearsed | இரண்டை name ಮಾಡಲುுங்கள், அதை சொல்லுங்கள்: "two here load-bearing ನನ್ನறு நினைக்கிறேன்" |
| Absolute refusal | Specific condition | "If we did X, objection remove ஆகுமா?" |
| Delivery team மீது personal criticism | Usually accountability பற்றிய fear | Interest-க்கு கொண்டு செல்லுங்கள்: "இது fails ನನ್ನறால் உங்களுக்கு ಏನು நடக்கிறது?" |

கடைசி question uncomfortable, works. Competence dispute exposure conversation ಆಗಿ convert செய்கிறது, objector விரும்பும் conversation, start ಮಾಡಲು முடியாது.

### Facts-இல் fast concede, structure உடன் refuse

Objection factually correct ನನ್ನறால், immediately completely அதை சொல்லுங்கள், பின்னர் அது ಏನು மாற்றுகிறது ನನ್ನறு சொல்லுங்கள். Delay helps ನನ್ನறு வெர்ஷன் இல்லை.

Early concession credibility deposit. Defence பிறகு extracted concession defeat, objector மற்றும் watching அனைவராலும் remembered. Early concession possible F5.2.1 unverified list: not verified itemised team concession அனுமதிக்கிறது, delivery concede ಮಾಡಲುாமல்.

Boundary மட்டும் name ಮಾಡಲುும் refusal unwillingness ನನ್ನறு heard ஆகிறது. Professional refusal ನಾನುகு பகுதிகள் உள்ளது:

| Part | Content | Example |
|---|---|---|
| **Acknowledgement** | Request-இன் terms-இல் request for ಏನು | "You need the reference number because finance matches on it." |
| **Boundary** | ಏನು ಮಾಡಲು முடியாது, willingness பற்றிய fact system ಆಗಿ stated | "Export format reconciliation consumed, அதனால் changing ಅದನ್ನುயும் changes." |
| **Alternative** | Interest serve ಮಾಡಲುும் smallest thing boundary-இல் | "We can add field screen-இல் now, export change next window format agreed முன்." |
| **Condition** | Full request possible ஆகும் ಏನು | "Backfill legacy records-இல் ಮಾಡಲು முடிந்தால், export change next week fits." |

ನಾನುகு பகுதிகள் உடன் refusal பொதுவாக accepted, reason rhetorical ಅಲ್ಲ. Requester's interest alternative serve செய்கிறது, condition asked ಏನು ಮಾಡಲು வேண்டும் ನನ್ನறு சொல்கிறது. Path உடன் leave ஆகிறார்கள், wall ಅಲ್ಲ.

### Concede செய்யக்ಸಹாத concession

Request category ஒன்று correct answer no, alternative available இல்லை: **change engagement evidence produce ability removes.** Baseline measurement skip, real team உடன் pilot இல்லாமல், synthetic data உடன் demonstrate validated ನನ್ನறு call. Small accommodations போல் தோன்றுகின்றன, pilot purpose empty ಮಾಡುತ್ತವೆ.

| Request | Why refused |
|---|---|
| "Baseline skip, தோராயமாக ಏನು தெரியும்" | Outcome criterion unfalsifiable ஆகிறது, close assertion ஆகிறது |
| "Demo data pilot-க்கு, faster" | Pilot demo measure, adoption untested |
| "Go live everyone, phased rollout skip" | Counterfactual இல்லை, rollback இல்லை, failure unrecoverable |
| "Success criteria end-இல் decide செய்யலாம்" | Every criterion happened fit written |

Language matters. Effort grounds இல்லை refusal, effort negotiation invite. Evidentiary grounds இல்லை refusal: change engagement worked ನನ್ನறு தெரிந்துகொள்ள முடியாது, customer உட்பட. Framework almost always accepted, sponsor pilot prove ஒன்றும் இல்லை விரும்புவதில்லை.

### Every change buys something அல்லது owes something

Fixed engagement-இல் capacity finite. Accepted change consume செய்கிறது, ನಾನುகு விஷயங்கள் consume ಮಾಡಲು முடியும்:

| Change consume ಮಾಡಲು முடியும் | Unknowingly consume ಮಾಡಲುும் அறிகுறி |
|---|---|
| **Time** | Date slips, காரணம் late discovered |
| **Committed feature** | Delta-இல் ஏதாவது silently வராது |
| **Test coverage or validation** | Path unverified ships, user found |
| **A dependency** | Engagement வெளியே உள்ள team critical path-இல் |

Discipline decision record-இல் ஒரு sentence: **"Accepting this displaces X."** எதையும் name ಮಾಡಲು முடியாது ನನ್ನறால், change genuinely free — occasionally true, configuration அல்லது copy change — அல்லது cost found இல்லை.

> **Named trade இல்லாமல் accepted change cost யாரோ வேறு யாரால் discovered, பின்னர், context இல்லாமல்.**

### Decision-இன் ನಾನುகு fields

| Field | Why required |
|---|---|
| **What is being decided** | One sentence, behavior terms-இல், implementation ಅಲ್ಲ |
| **Why now** | Interest மற்றும் urgency — ಇಲ್ಲயெனில் decision revisited intelligently ஆக முடியாது |
| **What it displaces** | Trade, named |
| **Who decides, and by when** | Person, date, date pass ಏನು நடக்கிறது |

ನಾನುகாவது field informal accommodation end செய்கிறது, default explicit ஆக்குகிறது. Decider இல்லாத decision most available-க்கு default ஆகிறது, பொதுவாக call-இல் engineer, yes சொல்வார்.

### Informal accommodation, அது worst failure ஏன்

Hook-இல் change தோல்வி reason precisely name ಮಾಡಲು வேண்டியது: **change wrong ಅಲ್ಲ.** Reference number well right thing build ஆகலாம். தோல்வி plan no record channel உடன் entered, அதனால் sequence, resource, defend முடியவில்லை.

மூன்று properties informal accommodation uniquely destructive. Planning invisible — வேலை schedule எதிரும் appears, cost slippage வேறு இடத்தில் appears, ಆ வாரத்தில் இருந்த வேறு எதற்கும் attributed. Boundary unfalsifiable ஆக்குகிறது — once one request process வெளியே granted, every subsequent refusal preference rather than rule. Close-இல் defend முடியாது — record original scope மற்றும் missed date shows, miss caused change யாருடைய document-இலும் இல்லை.

Remedy rigidity ಅಲ್ಲ. Single, cheap convention: **change request answer moment-இல் "yes" ಅಲ್ಲ — "yes, and here is the record".** Change log-இல் one-line entry, requester முன் எழுதப்பட்டது, accommodation decision ஆக convert செய்கிறது, decision ninety seconds எடுக்கும்.

[BRANCH: "named trade இல்லாமல் accepted change ನೈಜ உதாரணம் காட்ட முடியுமா?"]
→ விருப்பம் 2: examples

### Relationship spend ಮಾಡಲುாமல் no சொல்வது

Commercial reality — everything refuse ಮಾಡಲುும் delivery team மீண்டும் invited ஆகவில்லை, everything accept ಮಾಡಲುும் ஒன்று வெவ்வேறு வழியில் மீண்டும் invited ஆகவில்லை. Sustainable position reputation **hold ಮಾಡಲುும் boundary மற்றும் exists ஆகும் path:**

| Practice | Effect |
|---|---|
| Request refuse, interest ಅಲ್ಲ | Requester path உடன் leave ஆகிறார், wall ಅಲ್ಲ |
| Always trade out loud name ಮಾಡಲುுங்கள் | Requester decision receive ಅಲ್ಲ participate |
| Deferred register visible status note-இல் ஒவ்வொன்றிலும் keep ಮಾಡಲುுங்கள் | Deferrals sequencing ನನ್ನறு seen, refusal ಅಲ್ಲ |
| Each cycle possible ನನ್ನறால் one small request deliver ಮಾಡಲುுங்கள் | Relationship flexibility evidence, process ಅಲ್ಲ |

### Boundary customer-க்கு service

Scope control self-protection ನನ್ನறு taught — team customer-இலிருந்து பாதுகாக்குதல். Framework predicts behavior produce செய்கிறது: rigid, adversarial, eventually circumvented.

Better framework boundary protects **customer evidence.** Every request absorb pilot late, too many things testing, change produced which result ನನ್ನறு சொல்ல முடியாது. Customer interest bounded engagement measurement produce செய்கிறது, activity produce ಮಾಡಲುும் unbounded ಅಲ್ಲ.

> **Customer-இலிருந்து உங்கள் capacity பாதுகாக்கவில்லை. Customer worked ನನ್ನறு தெரிந்துகொள்ளும் ability பாதுகாக்கிறீர்கள்.**

### முக்கியமான ஒன்று

> **Change request answer moment-இல் "yes" ಅಲ್ಲ. "Yes, and here is the record".**

Convention ninety seconds, delivery most destructive failure ordinary decision ஆக convert செய்கிறது. Hook change right thing build ஆகலாம்; தோல்வி sequence, defend, remember முடியவில்லை — engineering தோல்வி ಅಲ್ಲ.

### ಮುಕ್ತಾಯ — F5.2.3-க்கு முன் சிந்திக்க

மூன்று ಪ್ರಶ್ನೆகள்:

1. Objection position interest over. Position respond செய்வது argument, interest respond செய்வது solution ஏன்?
2. Professional refusal ನಾನುகு பகுதிகள். அவை ಏನು, ನಾನುகு உடன் refusal accepted ஏன்?
3. Every change buys something owes something. Change consume ಮಾಡಲು முடியும் ನಾನುகு விஷயங்கள் name ಮಾಡಲುுங்கள், "Accepting this displaces X" discipline ஏன்?

**ಮುಂದಿನு: F5.2.3 — Value Realization,** F5.1.3 outcome criterion finally measure செய்யப்படுகிறது, measurement inconvenient இருந்தாலும் honestly reported.

---

## விருப்பம் 1: ANALOGY

> **Trigger:** "position மற்றும் interest-இன் வித்தியாசம் ಏನು? ஒரே மாதிரி இருக்கிறது."
> **Purpose:** negotiation analogy ಅನ್ನು பயன்படுத்தி position vs interest விளக்குகிறது.
> **duration:** ~2 min

இப்படி சிந்தியுங்கள். Customer meeting ಗೆள் வருகிறீர்கள், export-க்கு new field சேர்க்க விரும்புகிறார். அது **position** — "reference number சேர்க்கவும்." ஆனால் அதற்கு கீழே interest, discover ಮಾಡಲು வேண்டும்.

இப்போது customer சொல்கிறார்: "Reference number finance matches ಮಾಡಲು வேண்டும் ನನ್ನபதால் தேவை." அது position. Interest: "Finance data reconcile ಮಾಡಲು வேண்டும், இப்போது own numbers ಅನ್ನು match ಮಾಡಲು முடியாததால் manually ಮಾಡಲು வேண்டும்." Position respond செய்வது — "field சேர்க்க மாட்டேன்" — argument கிடைக்கிறது. Interest respond செய்வது — "finance reconcile ಮಾಡಲು எப்படி உதவுவது?" — export வெளியே solution find செய்யலாம். Maybe mapping table, maybe one-time backfill. Position interest stand-in.

மூன்று kinds of objections, மூன்று வெவ்வேறு moves:

**Factual** — "Our data quality-உடன் இது ஒருபோதும் வேலை ಮಾಡಲುாது." World claim. Move test ಮಾಡಲುுங்கள். Right ನನ್ನறால் immediately concede — delay helps version இல்லை. Wrong ನನ್ನறால் evidence produce ಮಾಡಲುுங்கள். Catch: objection fear stand-in. "It fails blame செய்யப்படுவேன், live ஆன பிறகு stop ಮಾಡಲು வழி இல்லை." Interest.

**Interest** — "My team another tool absorb ಮಾಡಲು முடியாது." Move interest protect ಮಾಡಲುும் smallest accommodation find ಮಾಡಲುுங்கள் — phased rollout, training session. Position ಅಲ್ಲ — "existing system-இல் இது வேண்டும்" — interest underneath.

**Authority** — "Individual action-க்கு down auditable இருக்க வேண்டும்." Obligation elsewhere-இலிருந்து imposed — statute, regulator, policy. Move instrument trace ಮಾಡಲುுங்கள்: ಯಾವ specific regulation? Statute configuration satisfied ஆக முடியுமா, law required விட stricter internal policy? Requirement opinion ಅಲ್ಲ ನನ್ನறு treat ಮಾಡಲುுங்கள் — objection correct, frequently obstruction heard.

ನಾನುகாவது category — objection ಅಲ್ಲ — **repeated questions.** Customer same question மூன்று முறை asks. Listen செய்யவில்லை ಅಲ್ಲ. Nothing said worried thing addressed. Answer the worry, not the question.

Diagnostic question surfaces அனைத்தும்: **"இது acceptable உங்களுக்கு ಏನು true ஆக வேண்டும்?"** Factual objection test உடன் answer. Interest objection condition உடன் — usually position suggested விட smaller. Authority objection who imposed ನನ್ನறு name செய்து answer.

So: position respond ಮಾಡಲುுங்கள், argument கிடைக்கும். Interest respond ಮಾಡಲುுங்கள், solution கிடைக்கும். ஐந்தாவது row — obligation name ಮಾಡಲುும் objection — correct ஆகும், frequently obstruction heard. Accommodate ಮಾಡಲು முடியுமா ನನ್ನறு முடிவு செய்வதற்கு முன் instrument trace ಮಾಡಲುுங்கள்.

---

## விருப்பம் 2: EXAMPLES

> **trigger:** "named trade இல்லாமல் accepted change ನೈಜ உதாரணம் காட்ட முடியுமா?
> **purpose:** change control disciplines practice-இல் concrete உதாரணங்கள்.
> **duration:** ~2 min

Change control மூன்று உதாரணங்கள், ஒவ்வொன்றும் கற்பிப்பது.

**Example 1: three weeks cost செய்த one-field change.** Customer operations lead export-இல் ஒரு field கேட்டார் — reference number. Engineer weekly call-இல் yes ನನ್ನறு சொன்னார். ಯಾವುದುவும் எழுதப்படவில்லை. ஆறு வாரங்களுக்குப் பிறகு, field legacy records-இல் inconsistently populated (backfill தேவை), export format change downstream reconciliation nobody mentioned break (finance team தேவை), schedule half-day unplanned work ಆ வாரத்தில். Close: customer delivery late ನನ್ನறு சொல்கிறார்; delivery team change made ನನ್ನறு சொல்கிறது; change request exists இல்லை. Lesson: **change size field size ಅಲ್ಲ. Field touches எல்லாவற்றின் size.** Remedy rigidity ಅಲ್ಲ — change log-இல் one-line entry, requester முன்: "yes, and here is the record."

**Example 2: concession made ஆகாது.** Sponsor "Baseline skip — roughly ಏನು தெரியும்" ನನ್ನறு கேட்டார். Delivery team customer happy keep yes ನನ್ನறு சொன்னது. Pilot ran. Outcome criterion — "reconciliation two days-இலிருந்து one ಆಗಿ falls" — unfalsifiable ஆகிறது, baseline இல்லை. Customer பின்னர் "முன்பு faster, ஆனால் our change அல்லது new temp?" யாரும் answer முடியாது. Lesson: **evidence produce ability removes change evidentiary grounds refused.** Baseline skip, demo data, everyone go live — small accommodations போல், pilot purpose empty. Effort grounds ಅಲ್ಲ evidentiary grounds refusal. "Change engagement worked ನನ್ನறு தெரிந்துகொள்ள முடியாது, உங்களுக்கு உட்பட." Framework almost always accepted.

**Example 3: four பகுதிகள் உடன் refusal.** Finance team export format change கேட்டது. Delivery team refuse — bare "no" ಅಲ್ಲ. (acknowledgement) "You need the reference number because finance matches on it." (boundary) "Export format reconciliation consumed, changing ಅದನ್ನುயும் changes." (alternative) "We can add field screen-இல் now, export change next window format agreed முன்." (condition) "Backfill legacy records-இல் ಮಾಡಲು முடிந்தால், export change next week fits." Finance lead accepted, interest alternative serve, full request பாதை இருந்தது. Lesson: **four பகுதிகள் உடன் refusal பொதுவாக accepted,** interest serve, condition ಏನು ಮಾಡಲು வேண்டும் ನನ್ನறு சொல்கிறது. Path உடன் leave, wall ಅಲ್ಲ.

மூன்றிலும் pattern: change request answer moment-இல் "yes" ಅಲ್ಲ. "Yes, and here is the record." Every accepted change buys — time, committed feature, validation, dependency. Trade name ಮಾಡಲುுங்கள், cost someone else வேறு யாரால் discovered, பின்னர், context இல்லாமல்.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script-இல் இடம் | Alternative |
|---|---|---|---|
| 1 | "position மற்றும் interest-இன் வித்தியாசம் ಏನು? ஒரே மாதிரி இருக்கிறது." | Opening ಗೆப் பிறகு — "Objection interest over position" முன் | Alt 1: Analogy |
| 2 | "named trade இல்லாமல் accepted change ನೈಜ உதாரணம் காட்ட முடியுமா?" | "Informal accommodation"-க்குப் பிறகு — "Relationship spend ಮಾಡಲುாமல் no" முன் | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
