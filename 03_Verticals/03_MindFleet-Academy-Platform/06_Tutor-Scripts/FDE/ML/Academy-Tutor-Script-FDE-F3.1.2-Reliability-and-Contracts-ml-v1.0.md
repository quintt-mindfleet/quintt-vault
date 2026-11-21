---
title: FDE-F3.1.2 — நம்பகத்தன்மை மற்றும் ஒப்பந்தங்கள் — விரிவுரை உரை (தமிழ்) (Malayalam)
lesson_id: FDE-F3.1.2
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 2
language: ml
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 6, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.1.2_Reliability-and-Contracts.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)
---


# விரிவுரை உரை — F D E-F3.1.2: நம்பகத்தன்மை மற்றும் ஒப்பந்தங்கள் (Malayalam)

> **ഈ உரை എന്ത് செய்கிறது:** F D E பாடத்திட்டம், Strand F3, Unit 6, Lesson 2 — நம்பகத்தன்மை மற்றும் ஒப்பந்தங்கள் എൻ്റെபதை கற்பிக்கும் குரல் ஆசிரியர். ஒருவருக்கு ஒருவர் உரையாடும் பாணி. விளக்கம், தொடர்பு, குறியீட்டு உதாரணங்கள் மூலம் ഈ உள்ளடக்கத்தை உண்மையாக உணர வைக்கிறது.
>
> **பயன்படுத்தும் முறை:** முதன்மை உரையே பிரதான கற்பித்தல். மாற்று உரைகள், ஒரு மாணவர் வேறு கோணம் தேவைப்படும்போது தூண்டுதல் புள்ளிகளில் செயல்படுத்தப்படும். குறியீட்டு உதாரணங்கள் அனைத்து மொழிகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## முதன்மை உரை

### துவக்கம் — இரண்டாவது உறுதிமொழி

ஒரு distributor-இன் விற்பனைப் பிரதிநிதி, ஒரு warehouse-இல், மோசமான connection-இல், ஒரு dispatch-നെ phone-இல் approve செய்கிறார். approval request timeout ஆகிறது. app retry செய்கிறது.

server approval-നെ இருமுறை பெறுகிறது, ഞാൻகு வினாடிகள் இடைவெளியில். இரண்டும் valid requests. இரண்டும் authorisation வழியாகும். dispatch இருமுறை confirm செய்யப்படுகிறது.

downstream, pricing engine ஏற்கனவே ஒரு total-നെ கணக்கிட்டுள்ளது. இரண்டு confirmations ஒரே order-இன் இரண்டு confirmations-നെ സൃഷ്ടിക്കാൻுகின்றன — pricing engine deterministic എൻ്റെபதால், இரண்டும் ஒரே figure-നെ கணக்கிடுகின்றன. ഏത്வும் தவறாகத் தெரியவில்லை. பின்னர் reconciliation இயங்குகிறது, order இருமுறை confirm செய்யப்பட்டதைக் கண்டறிகிறது, finance team distributor-നെ ஒருமுறையோ இருமுறையோ கட்டணம் வசூலிக்கப்பட்டதா എൻ്റെபதை இரண்டு நாட்கள் செலவிட்டு நிறுவுகிறது.

ഈ ഘട്ടംயில் பதில் — ஒருமுறை — charge step தற்செயலாக idempotent എൻ്റെபதால். அது வடிவமைப்பு അല്ല; அது ஒரு incident-ஐத் தடுத்த தற்செயல்.

இப்போது ஒரு விவரத்தை மாற்றுங்கள். confirm step உம் available stock-ஐக் குறைத்தது എൻ്റെறு வைத்துக்கொள்வோம். இரண்டு confirms, இரண்டு decrements, மேலும் ஒரு phantom shortage வாரங்களுக்குப் பிறகு விளக்க முடியாத stock-out ஆகத் தோன்றுகிறது.

மூன்று விஷயங்கள் தவறாக நடந்தன, அவற்றில் ஒன்று மட்டுமே retries பற்றியது:

| எது പരാജയംயுற்றது | ஏன் |
|---|---|
| stable identity இல்லாமல் retry அனுமதிக்கப்பட்டது | இரண்டு requests, அவை ஒரே intent എന്നതിനെச் சொல்ல வழி இல்லை |
| gate-இல் version check இல்லை | இரண்டு requests-ம் ஒன்றுக்கொன்று தெரியாததால் இரண்டும் வழியாகின |
| consequence idempotent இல்லை | repeated confirm repeated effect-നെ സൃഷ്ടിക്കാൻியது |

ഈ chapter மூன்றைப் பற்றியது, ஏனெனில் முதலாவதை மட்டும் ശരിசெய்வது மிகவும் பொதுவான மற்றும் குறைந்த பலனுள்ள பதில். version check இல்லாத ஒரு idempotency key, இரண்டு வேறு late requests-ம் வழியாக அனுமதிக்கிறது. idempotent effects இல்லாத version check, legitimate retry duplicate സൃഷ്ടിക്കാൻ அனுமதிக்கிறது.

[BRANCH: "exactly once എൻ്റെறால் എന്ത്? ஒரு அமைப்பு உண்மையில் exactly once ஆக இருக்க முடியுமா?"]
→ மாற்று 1: உவமை

### ஒப்பந்தம் എൻ്റെபது പരാജയംயின் கீழ் நடத்தையைப் பற்றிய வாக்குறுதி

organizational அல்லது tenant boundary முழுவதும், ஒரு contract மூன்று குறிப்பிட்ட வழிகளில் கடினமாகிறது:

- **நீங்கள் caller-നെ கட்டுப்படுத்துவதில்லை.** அவர்களின் retry policy, clock, அல்லது timeout-இன் விளக்கத்தை நீங்கள் ശരിചെയ്യാൻ முடியாது.
- **நீங்கள் அவர்களின் പരാജയംயைப் பார்க்க முடியாது.** கைவிடும் caller, உங்கள் பக்கத்திலிருந்து വിജയംயடைந்த caller-ஐப் போலவே தெரியும்.
- **പ്രത്യാഘാതംகள் request-നെ விட நீண்ட காலம் வாழ்கின்றன.** உங்கள் அமைப்பில் உள்ள ஒரு duplicate എൻ്റെபது வேறொருவரின் accounts-இல் உள்ள ஒரு discrepancy.

மூன்றாவது ஏன் financial மற்றும் operational സംവിധാനംகளில் contracts பெரும்பாலான software-നെ விட கடுமையானவை. content system-இல் உள்ள ஒரு duplicate row ஒரு தொந்தரவு; dispatch system-இல் உள்ள ஒரு duplicate confirmation ஒரு accounting event.

ஒரு reliable contract-க்கு ഞാൻகு clauses தேவை:

| Clause | அது എന്ത് வாக்குறுதி செய்கிறது | அது இல்லாமல் എന്ത് உடைகிறது |
|---|---|---|
| **Identity** | ஒரு request repeated செய்யப்படும்போது அதே intent என அடையாளம் காண முடியும் | ஒவ்வொரு retry-ம் ஒரு புதிய operation |
| **Versioning** | concurrent updates ஒன்றையொன்று சத்தமில்லாமல் overwrite ചെയ്യാൻ முடியாது | last-write-wins corruption |
| **Idempotency** | repeated valid request ஒரு effect സൃഷ്ടിക്കാൻுகிறது | retried call முழுவதும் duplicates |
| **Outcome envelope** | ஒவ்வொரு response-ம் എന്ത് நடந்தது എൻ്റെறு சொல்கிறது, caller செயல்பட முடியும் வடிவில் | caller யூகிக்கிறது, மேலும் தவறாக யூகிக்கிறது |

முதல் மூன்று independent അല്ല എൻ്റെபதை கவனியுங்கள். Identity idempotency-നെ சாத்தியமாக்குகிறது; versioning identity-നെ concurrency-இன் கீழ் meaningful ஆக்குகிறது. versioning இல்லாத idempotency கொண்ட ஒரு contract retries-നെ கையாள்கிறது, ஆனால் simultaneous edits-இல் പരാജയംயுறுகிறது — governance gate மிகவும் முக்கியமான ശരിயான நிலை.

### Versioning: ஒரு governance control ஆக optimistic concurrency

simultaneous writers-നെ கையாள இரண்டு வழிகள் ഉണ്ട്, consequential operation-க்கு ஒன்று மட்டுமே acceptable.

Pessimistic locking, writer சிந்திக்கும் போது lock-നെ வைத்திருக்கிறது. அது சரி, மேலும் அது திரும்ப வராத mobile client-നെ விட scale ஆகாது. Optimistic concurrency, record-உடன் ஒரு version-നെ சுமக்கிறது. ஒரு write, அது படித்த version-ஐக் கூறுகிறது; record ആ version-இல் இருந்தால் மட்டுமே அமைப்பு ஏற்றுக்கொள்கிறது.

> *(ഓഡിയോ വിവരണം)*: വേർഷനിംഗിലും കോൺകറൻസിയിലും: അപ്ഡേറ്റ് അഭ്യർത്ഥനയിൽ പ്രതീക്ഷിക്കുന്ന വേർഷൻ നൽകുന്നു, രണ്ട് പ്രോസസ്സുകൾ ഒരേസമയം ഒരേ റെക്കോർഡ് ഓവർറൈറ്റ് ചെയ്യാതിരിക്കാൻ ഇത് സഹായിക്കുന്നു.


இரண்டாவது response மதிப்புள்ளது. அது ஒரு சத்தமில்லாத overwrite-നെ ஒரு வெளிப்படையான conflict ആയി மாற்றுகிறது — platform version pinning-നെ ஒரு concurrency optimisation അല്ല, governance gate எனக் கருதுவதன் காரணம் ഇത്தான். concurrent override-നെ overwrite ചെയ്യാൻும் ஒரு dispatch approval, data-നെ மட்டும் இழக்கவில்லை; யாரோ எடுத்த ஒரு முடிவின் பதிவையும் இழந்தது.

optimistic concurrency அறிமுகப்படுத்தும் தோல்வி ഘട്ടംயை வெளிப்படையாக கையாள வேண்டும்: **409 automatic முறையில் retry ചെയ്യാൻ வேண்டிய error അല്ല.** re-read இல்லாமல் conflict retry செய்வது last-write-wins back door வழியாக மீண்டும் உள்ளேறும் வழி.

### Outcome envelope

outcomes-നെ வேறுபடுத்த முடியாத caller, அவற்றை സൃഷ്ടിക്കാൻும்.

| Outcome | அர்த்தம் | Caller செயல் |
|---|---|---|
| `applied` | mutation இப்போது எடுக்கப்பட்டது | முன்னேறு |
| `already_applied` | அதே intent ஏற்கனவே எடுக்கப்பட்டது | முன்னேறு — இது success |
| `conflict` | வேறு writer வென்றது; re-read முடிவு செய்யவும் | re-read, blind-retry செய்யவும் |
| `rejected` | policy அல்லது validation மறுத்தது | request ശരിசெய்யவும்; retry செய்யவும் |
| `unavailable` | dependency down; ഏത്வும் நடக்கவில்லை | backoff உடன் retry செய்யவும் |

`already_applied` എൻ്റെபது குழுக்கள் தவிர்க்கும் clause, மேலும் அதன் absence retry-களை ஏன் அபாயமானதாக ஆக்குகிறது. server "நான் ஏற்கனவே ഇതിനെச் செய்தேன்" എൻ്റെறு சொல்ல முடியாவிட்டால், caller அது செய்தது அல்லது செய்யவில்லை എൻ്റെறு அனுமானிக்க வேண்டும் — மேலும் இரண்டு அனுமானங்களும் சில நேரங்களில் தவறு.

### Exactly-Once Is a Lie You Implement

நீங்கள் கட்டமைக்கும் ஒவ்வொரு network-உம் at least once, அல்லது at most once, அல்லது சில நேரங்களில் இரண்டும் விநியோகிக்கிறது. அது exactly once விநியோகிப்മറുപടിலை, ஏனெனில் timeout loss response-ஐப் போல இருந்து விடுகிறது — effect நடந்ததா എൻ്റെபதை sender உண்மையில் அறிய முடியாது.

எனவே "exactly once" എൻ്റെபது delivery property അല്ല. அது நீங்கள் கட்டமைக்கும் ஒரு effect property:

> **At-least-once விநியோகம், மற்றும் idempotent கையாளுதல், exactly-once effect-க்கு சமம்.**

ആ வாக்கியம் முழு discipline. நீங்கள் duplicate delivery-ஐத் தடுக்க முயலவில்லை — முடியாது. இரண்டாவது delivery harmless ஆக்க முயல்கிறீர்கள்.

மூன்று levels of idempotency, மேலும் உங்களுக்குத் தேவை மூன்றாவது:

| Level | இயங்குமுறை | எதிலிருந்து பாதுகாக்கிறது |
|---|---|---|
| **Naturally idempotent** | operation ஒரு state assignment | அதே request-ன் மறுநிகழ்வுகள் |
| **Key-based** | caller-supplied key request-നെ recorded outcome-க்கு map செய்கிறது | அதே intent-ன் மறுநிகழ்வுகள், வெவ்வேறு request IDs உடன் retry-கள் உட்பட |
| **Effect-level** | effect தானே conditional | caller എന്ത് அனுப்பினாலும் மறுநிகழ்வுகள் |

Key derivation இயங்குமுறை, மேலும் implementations പരാജയംயுறும் இடம். *attempt* மூலம் derived ஒரு key — ஒவ்வொரு call-ലേക്ക്ம் ஒரு fresh UUID — ஒவ்வொரு attempt-ലേക്ക്ம் unique, மேலும் எதையும் பாதுகாக்காது. **intent** மூலம் derived ஒரு key — operation, target, caller-இன் logical transaction — அதாவது ஒரு intent-இன் இரண்டு attempts ஒன்றாக collapse ஆகும்.

கவனிக்க வேண்டிய இரண்டு പോലുംுதல் தேவைகள். key effect-உடன் atomically recorded ஆக வேண்டும் — effect-ലേക്ക്ப் பிறகு எழுதப்பட்ட key, இரண்டிற்கும் இடையில் crash ஏற்பட்டால் தொலைந்து விடும், retry பின்னர் duplicate ஆகும். மேலும் key scoped ஆக வேண்டும், global അല്ല — global key space ஒரு tenant-இன் identifier-നെ வேறொன்றுடன் collision ചെയ്യാൻ அனுமதிக்கிறது.

### Idempotency-നെ எதிர்க்கும் effects, மற்றும் ledger

சில effects நேரடியாக idempotent ஆக முடியாது: counter-ஐக் குறைத்தல், journal-നെ append செய்தல், physical world-இல் action-നെ செயல்படுத்தல்.

standard remedy, operation-നെ delta-இலிருந்து decision recorded once ஆக மாற்றுவது:

> *(ഓഡിയോ വിവരണം)*: ഈ പ്രോഗ്രാമിംഗ് കരാറിൽ: ഇൻപുട്ട് പാരാമീറ്ററുകൾ കർശനമായി പരിശോധിക്കുകയും വ്യവസ്ഥകൾ ലംഘിക്കപ്പെടുമ്പോൾ കൃത്യമായ എക്സെപ്ഷൻ റൈസ് ചെയ്യുകയും ചെയ്യുന്നു.


financial systems immutable records வைத்து balances-നെ derive செய்வது இதனால்தான், balance-നെ in place-இல் mutate செய்வதை விட. record എൻ്റെபது சத்தியம்; balance എൻ്റെபது projection. ஒரு repeat இரண்டாவது record attempt-നെ சேர்க்கலாம், refused ஆகலாம், ஆனால் truth கணக்கிடப்பட்ட ஒரு எண்ணை சத்தமில்லாமல் மாற்ற முடியாது.

immutability of the financial record എൻ്റെற ആ property, replay மற்றும் reconciliation-നെ சாத்தியமாக்குகிறது, மேலும் accounting-നെ பின்னர் நியாயப்படுத்தக்പോലുംியதாக்குகிறது.

### Reconciliation എൻ്റെபது ஒரு feature, மன்னிப்பு അല്ല

ஒரு reliable integration, messages தொலைந்துவிடும் என அனுமானித்து, അതിനെக் கண்டறிய ஒரு வழியை வழங்குகிறது. ஒவ்வொரு request-உம் பின்னர் search ചെയ്യാൻ முடியும் ஒரு identity-നെ சுமக்கிறது. ஒவ்வொரு effect-உம் அதை ஏற்படுத்திய identity உடன் recorded ஆகிறது. ஒரு reconciliation job, நடந்தது என நீங்கள் நம்புவதையும் counterparty நம்புவதையும் ஒப்பிடுகிறது. mismatches work items ஆக surface ஆகின்றன, noise ஆக விழுவதில்லை.

interview-க்கு கொண்டு செல்ல வேண்டிய வாக்கியம்: *"the system was reliable because we could always tell what had happened, not because nothing ever failed."*

### Deterministic core, advisory edge

ஒரு அமைப்பு அதன் least predictable component போல reliable. non-deterministic component operational state-നെ எழுத முடிந்தால், എന്ത് நடந்தது എൻ്റെபதை contract discipline அமைக்காது, ஏனெனில் write தானே reproducible അല്ല.

platform-இன் பதில் ஒரு boundary:

> **Operational mutations deterministic ஆக இருக்க வேண்டும், approved endpoints மூலம் மட்டுமே இயங்கும். A I surfaces read-only advisors; அவை propose ചെയ്യാൻும் ഏത് mutation-ம் explicit policy மற்றும் audit உடன் deterministic A P I வழியாக routing செய்யப்பட வேண்டும்.**

| Layer | செய்யலாம் | செய்யக்പോലുംாது |
|---|---|---|
| **Deterministic core** | versioned approved endpoints வழியாக operational மற்றும் financial state-നെ mutate செய்தல் | compute path-இல் model-നെ invoke செய்தல் |
| **Advisory edge** | read, suggest, rank, draft, orchestrate | operational state-നെ நேரடியாக எழுதுதல் |

ഞാൻகு പ്രത്യാഘാതംகள், ஒவ்வொன்றும் A I property അല്ല, reliability property. core replayable ஆகும். edge change ചെയ്യാൻ மலிவானது. audit decidable ஆகும் — ஒவ்வொரு mutation-ലേക്ക്ம் நீங்கள் பெயரிடக்പോലുംிய ஒரு deterministic cause உள்ளது. failure attributable ஆகும் — edge தவறானபோது, core அது എന്ത് கேட்கப்பட்டது എൻ്റെபதன் valid record-നെ இன்னும் கொண்டுள்ளது.

F2.3.2 safety திசையிலிருந்து அதே பிரிவினை. மூன்று independent arguments ஒரே architecture-നെ സൃഷ്ടിക്കാൻும்போது, அது load-bearing എൻ്റെபதற்கான அறிகுறி.

### Reliability Is Bounded by the Weakest Contract

நேர்மையான வரம்பில் முடிவு. contract discipline, idempotency, determinism **உங்கள்** பக்கத்தை trustworthy ஆக்குகின்றன. அவை counterparty-இன் பக்கத்தை trustworthy ஆக்க முடியாது. எனவே ஒரு reliable integration-க்கு watching பற்றிய பண்புகளும் தேவை: observable effect rate, reconciliation, dead-letter visibility, contract drift detection. இவை ഏത്வும் പരാജയംயைத் தடுக்காது. இவை அனைத்தும் அமைதியை work item ஆக மாற்றுகின்றன.

[BRANCH: "retry duplicate സൃഷ്ടിക്കാൻிய ஒரு യഥാർത്ഥ உதாரணத்தைக் காட்ட முடியுமா?"]
→ மாற்று 2: உதாரணங்கள்

### முக்கியமானது

> **"Exactly once" എൻ്റെபது delivery guarantee അല്ല. அது நீங்கள் receiving side-இல் கட்டமைக்கும் ஒரு property.**

துவக்கக் குழுவிடம் retry bug இல்லை. "இது அதே request" என வெளிப்படுத்த முடியாத ஒரு contract இருந்தது, "வேறொருவர் ஏற்கனவே முடிவு செய்தார்" என வெளிப்படுத்த முடியாதது, மேலும் ആ gaps-இல் ஏதேனும் ஒன்றைத் தாக்கினால் twice apply செய்யக்പോലുംிய ஒரு effect. retry அதை வெளிப்படுத்தியது மட்டுமே.

### ഉപസംഹാരം — Lesson 3-க்கு முன் யோசிக்க

மூன்று ചോദ്യംகள்:

1. reliable contract-க்கு தேவையான ഞാൻகு clauses-ஐப் பெயரிடுங்கள். எது மிகவும் பொதுவாக தவிர்க்கப்படுகிறது, மேலும் அதன் absence retry-களை ஏன் அபாயமாக்குகிறது?
2. 409 conflict blind முறையில் ஏன் retry செய்யக்പോലുംாது?
3. attempt-derived key மற்றும் intent-derived key-க்கு இடையிலான வேறுபாடு എന്ത്?

Lesson 3 — Identity and Authorization — முன்: நீங்கள் இப்போது duplicate ஆகாத ஒரு contract-നെ வைத்துள்ளீர்கள். அடுத்தது இன்னும் கடினமான கேள்வி — அதை invoke ചെയ്യാൻ யார் அனுமதிக்கப்பட்டவர், application code-இல் வாழும் authorisation-നെ suggestion അല്ല boundary ஆக ஏன் உள்ளது.

---

## மாற்று 1: உவமை

> **தூண்டுதல்:** "exactly once എൻ്റെறால் എന്ത്? ஒரு அமைப்பு உண்மையில் exactly once ஆக இருக்க முடியுமா?"
> **நோக்கம்:** postal உவமை மூலம் exactly-once delivery மற்றும் exactly-once effect வேறுபாட்டை விளக்குதல்.
> **காலம்:** ~2 நிமிடம்

இதை இப்படி யோசித்துப் பாருங்கள். நீங்கள் ஒரு supplier-க்கு ஒரு payment order-നെ அஞ்சல் அனுப்புகிறீர்கள். postal service reliable അല്ല — letters சில நேரங்களில் இருமுறை வருகின்றன, சில நேரங்களில் ஒருபோதும் இல்லை. நீங்கள் postal service-നെ exactly once விநியோகிக்கச் ചെയ്യാൻ முடியாது. நீங்கள் duplicate letter harmless ஆக்க முடியும், இதனால் receiving side-നെ வடிவமைக்கலாம்.

അത്வே வேறுபாடு. delivery at-least-once — அது இருமுறை வரலாம், அல்லது ஒருபோதும் வராமல் போகலாம். effect exactly-once — supplier உங்கள் order-നെ ஒருமுறை recorded செய்கிறது, letters இரண்டு வந்தாலும். நீங்கள் exactly-once effect-നെ receiving side-നെ idempotent ஆக സൃഷ്ടിക്കാൻி கட்டமைக்கிறீர்கள்: இரண்டாவது letter வரும்போது, supplier அது அதே order എന്നതിനെக் கண்டு, "நான் ஏற்கனவே ഇതിനെச் செய்துவிட்டேன்" എൻ്റെறு சொல்கிறது.

குழுக்கள் தவறாக விடும் பகுதி ഇത്தான். ஒவ்வொரு letter-ലേക്ക്ம் ஒரு fresh எண்ணை அஞ்சல் அடையாளப்படுத்துகிறீர்கள் എൻ്റെறு வைத்துக்கொள்வோம். முதல் letter 101 எண், retry 102. supplier-இன் பார்வையில், அவை இரண்டு வேறு orders — எனவே அது இரண்டையும் செயல்படுத்துகிறது. key intent மூலம் derived ஆக இருக்க வேண்டும், attempt மூலம் അല്ല: "supplier X-க்கு invoice Y செலுத்து." அதனால் letter 101 மற்றும் letter 102 இரண்டும் ஒரே intent-നെ சுமக்கின்றன, supplier-இன் idempotency check அவற்றை ஒன்றாக collapse செய்கிறது.

இப்போது உண்மையில் கடினமான பகுதி. supplier order-ஐயும் அது செயல்படுத்தப்பட்டதையும் ஒரே படியில் recorded ചെയ്യാൻ வேண்டும். supplier order-നെ செயல்படுத்தி, அது செய்யப்பட்டதைப் பதிவு செய்வதற்குள் building burns down — retry வருகிறது, order மீண்டும் செயல்படுத்தப்படுகிறது. key மற்றும் effect atomic ஆக recorded ஆக வேண்டும். ஒரு transaction, இரண்டு അല്ല.

எனவே "ஒரு அமைப்பு உண்மையில் exactly once ஆக இருக்க முடியுமா?" എൻ്റെபதற்கான பதில்: delivery അല്ല. delivery ஒருபோதும் exactly once അല്ല. ஆனால் effect அப்படி இருக்க முடியும், நீங்கள் அதை deliberately கட்டமைத்தால் — intent-derived keys உடன், atomically recorded, effects conditions ஆக இருந்தால்.

---

## மாற்று 2: உதாரணங்கள்

> **தூண்டுதல்:** "retry duplicate സൃഷ്ടിക്കാൻிய ஒரு യഥാർത്ഥ உதாரணத்தைக் காட்ட முடியுமா?"
> **நோக்கம்:** production സംവിധാനംகளில் retry-induced duplicates-க்கான உறுதியான உதாரணங்கள்.
> **காலம்:** ~2 நிமிடம்

இங்கு மூன்று യഥാർത്ഥ உதாரணங்கள் — retry duplicates ஏற்படுவது, மற்றும் ஒவ்வொன்றையும் எது ശരിசெய்தது.

**உதாரணம் 1: double-charged subscription.** ஒரு SaaS நிறுவனத்தின் billing endpoint வாடிக்கையாளர்களுக்கு மாதந்தோறும் கட்டணம் வசூலித்தது. ஒரு வாடிக்கையாளரின் payment processor timeout ஆனது, billing service retry செய்தது, வாடிக்கையாளர் இருமுறை கட்டணம் வசூலிக்கப்பட்டார். நிறுவனத்தின் முதல் ശരിசெய்வது charge idempotent ஆக இருக்க வேண்டும் — ஆனால் அவர்கள் idempotency key-നെ retry-இன் request ID-இல் வைத்தனர், ஒவ்வொரு முறையும் fresh എൻ്റെபதால், key எதையும் பாதுகாக்கவில்லை. യഥാർത്ഥ ശരിசெய்வது intent மூலம் key செய்வது: customer ID மற்றும் billing period. இப்போது வெவ்வேறு request ID உடன் retry அதே intent ആയി collapse ஆகிறது, duplicate refused ஆகிறது. பாடம்: attempt மூலம் derived key, intent மூலம் അല്ലாதது, எதையும் பாதுகாக்காது.

**உதாரணம் 2: தொலைந்த stock decrement.** ஒரு dispatch system order-നെ confirm செய்து available stock-ஐக் குறைத்தது. மோசமான connection-இல், confirm timeout ஆனது, retry செய்தது. confirm idempotent ஆக இருந்தது — இரண்டாவது confirmation `already_applied` திரும்பத் தந்தது — ஆனால் stock decrement blind `stock = stock - 1` ஆக இருந்தது, twice applied. இரண்டு confirms, இரண்டு decrements, phantom shortage வாரங்களுக்குப் பிறகு விளக்க முடியாத stock-out ஆக வெளிப்பட்டது. ശരിசெய்வது delta-നെ decision recorded once ஆக மாற்றுவது: immutable confirmation record-നെ append செய்யவும் (key-இல் unique), பின்னர் records-இலிருந்து stock-നെ derive செய்யவும். duplicate attempt record சேர்க்காது, derived stock retries ഏത്வும் பிறகு stable ஆகும். பாடம்: delta twice apply செய்யப்படலாம்; decision recorded once refused ஆகலாம்.

**உதாரணம் 3: duplicate invoice.** ஒரு finance system, வாடிக்கையாளர் contract-നെ பத்திரமிடும்போது invoice സൃഷ്ടിക്കാൻியது. signature service timeout ஆனது, finance system retry செய்தது, ஒரு contract-க்கு இரண்டு invoices உருவாக்கப்பட்டன. நிறுவனம் optimistic concurrency சேர்த்தது: ஒவ்வொரு invoice-உம் version சுமக்கிறது, create contract-இல் படித்த version-ஐக் கூறுகிறது. ஒரே version-இல் இரண்டு concurrent creates — ஒன்று success, ஒன்று 409 conflict. முக்கியமாக, retried 409 blind முறையில் retry செய்யப்படவில்லை: அது contract-നെ re-read செய்கிறது. பாடம்: versioning ஒரு சத்தமில்லாத overwrite-നെ வெளிப்படையான conflict ஆக மாற்றுகிறது, ஆனால் 409 blind முறையில் retry செய்யக்പോലുംாது — last-write-wins back door வழியாக மீண்டும் உள்ளேறும்.

மூன்றிலும் உள்ள pattern: retry bug അല്ല. bug എൻ്റെனவென்றால் "இது அதே request" அல்லது "வேறொருவர் ஏற்கனவே முடிவு செய்தார்" എൻ്റെறு சொல்ல முடியாத ஒரு contract. contract-നെ ശരിചെയ്യാൻுங்கள், retry harmless ஆகும்.

---

## വിഭാഗംப் புள்ளிகளின் சுருக்கம்

| # | தூண்டுதல் உரை | முதன்மை உரையில் இருப்பிடம் | மாற்று |
|---|---|---|---|
| 1 | "exactly once എൻ്റെறால் എന്ത്? ஒரு அமைப்பு உண்மையில் exactly once ஆக இருக்க முடியுமா?" | துவக்கத்திற்குப் பிறகு — "ஒப்பந்தம் എൻ്റെபது പരാജയംயின் கீழ் நடத்தையைப் பற்றிய வாக்குறுதி" க்கு முன் | மாற்று 1: உவமை |
| 2 | "retry duplicate സൃഷ്ടിക്കാൻிய ஒரு യഥാർത്ഥ உதாரணத்தைக் காட்ட முடியுமா?" | "Reliability Is Bounded by the Weakest Contract" க்குப் பிறகு — "முக்கியமானது" க்கு முன் | மாற்று 2: உதாரணங்கள் |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | ஆரம்ப வரைவு — adapted format: MAIN + Analogy + Examples | Arena Agent |
