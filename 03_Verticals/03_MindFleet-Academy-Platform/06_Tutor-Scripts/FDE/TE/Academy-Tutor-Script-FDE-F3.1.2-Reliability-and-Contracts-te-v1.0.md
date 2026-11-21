---
title: FDE-F3.1.2 — நம்பகத்தன்மை மற்றும் ஒப்பந்தங்கள் — விரிவுரை உரை (தமிழ்) (Telugu)
lesson_id: FDE-F3.1.2
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 2
language: te
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 6, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.1.2_Reliability-and-Contracts.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)
---



# விரிவுரை உரை — F D E-F3.1.2: நம்பகத்தன்மை மற்றும் ஒப்பந்தங்கள் (Telugu)

> **ఈ உரை ఏమిటి செய்கிறது:** F D E பாடத்திட்டம், Strand F3, Unit 6, Lesson 2 — நம்பகத்தன்மை மற்றும் ஒப்பந்தங்கள் నాபதை கற்பிக்கும் குரல் ஆசிரியர். ஒருவருக்கு ஒருவர் உரையாடும் பாணி. விளக்கம், தொடர்பு, குறியீட்டு உதாரணங்கள் மூலம் ఈ உள்ளடக்கத்தை உண்மையாக உணர வைக்கிறது.
>
> **பயன்படுத்தும் முறை:** முதன்மை உரையே பிரதான கற்பித்தல். மாற்று உரைகள், ஒரு மாணவர் வேறு கோணம் தேவைப்படும்போது தூண்டுதல் புள்ளிகளில் செயல்படுத்தப்படும். குறியீட்டு உதாரணங்கள் அனைத்து மொழிகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## முதன்மை உரை

### துவக்கம் — இரண்டாவது உறுதிமொழி

ஒரு distributor-இன் விற்பனைப் பிரதிநிதி, ஒரு warehouse-இல், மோசமான connection-இல், ஒரு dispatch-ను phone-இல் approve செய்கிறார். approval request timeout ஆகிறது. app retry செய்கிறது.

server approval-ను இருமுறை பெறுகிறது, నేనుகு வினாடிகள் இடைவெளியில். இரண்டும் valid requests. இரண்டும் authorisation வழியாகும். dispatch இருமுறை confirm செய்யப்படுகிறது.

downstream, pricing engine ஏற்கனவே ஒரு total-ను கணக்கிட்டுள்ளது. இரண்டு confirmations ஒரே order-இன் இரண்டு confirmations-ను సృష్టించడానికిுகின்றன — pricing engine deterministic నాபதால், இரண்டும் ஒரே figure-ను கணக்கிடுகின்றன. ఏదిவும் தவறாகத் தெரியவில்லை. பின்னர் reconciliation இயங்குகிறது, order இருமுறை confirm செய்யப்பட்டதைக் கண்டறிகிறது, finance team distributor-ను ஒருமுறையோ இருமுறையோ கட்டணம் வசூலிக்கப்பட்டதா నాபதை இரண்டு நாட்கள் செலவிட்டு நிறுவுகிறது.

ఈ దశயில் பதில் — ஒருமுறை — charge step தற்செயலாக idempotent నాபதால். அது வடிவமைப்பு కాదు; அது ஒரு incident-ஐத் தடுத்த தற்செயல்.

இப்போது ஒரு விவரத்தை மாற்றுங்கள். confirm step உம் available stock-ஐக் குறைத்தது నాறு வைத்துக்கொள்வோம். இரண்டு confirms, இரண்டு decrements, மேலும் ஒரு phantom shortage வாரங்களுக்குப் பிறகு விளக்க முடியாத stock-out ஆகத் தோன்றுகிறது.

மூன்று விஷயங்கள் தவறாக நடந்தன, அவற்றில் ஒன்று மட்டுமே retries பற்றியது:

| எது వైఫల్యంயுற்றது | ஏன் |
|---|---|
| stable identity இல்லாமல் retry அனுமதிக்கப்பட்டது | இரண்டு requests, அவை ஒரே intent అనే విషయాన్నిச் சொல்ல வழி இல்லை |
| gate-இல் version check இல்லை | இரண்டு requests-ம் ஒன்றுக்கொன்று தெரியாததால் இரண்டும் வழியாகின |
| consequence idempotent இல்லை | repeated confirm repeated effect-ను సృష్టించడానికిியது |

ఈ chapter மூன்றைப் பற்றியது, ஏனெனில் முதலாவதை மட்டும் సరైనசெய்வது மிகவும் பொதுவான மற்றும் குறைந்த பலனுள்ள பதில். version check இல்லாத ஒரு idempotency key, இரண்டு வேறு late requests-ம் வழியாக அனுமதிக்கிறது. idempotent effects இல்லாத version check, legitimate retry duplicate సృష్టించడానికి அனுமதிக்கிறது.

[BRANCH: "exactly once నాறால் ఏమిటి? ஒரு அமைப்பு உண்மையில் exactly once ஆக இருக்க முடியுமா?"]
→ மாற்று 1: உவமை

### ஒப்பந்தம் నాபது వైఫల్యంயின் கீழ் நடத்தையைப் பற்றிய வாக்குறுதி

organizational அல்லது tenant boundary முழுவதும், ஒரு contract மூன்று குறிப்பிட்ட வழிகளில் கடினமாகிறது:

- **நீங்கள் caller-ను கட்டுப்படுத்துவதில்லை.** அவர்களின் retry policy, clock, அல்லது timeout-இன் விளக்கத்தை நீங்கள் సరైనచేయడానికి முடியாது.
- **நீங்கள் அவர்களின் వైఫల్యంயைப் பார்க்க முடியாது.** கைவிடும் caller, உங்கள் பக்கத்திலிருந்து విజయంயடைந்த caller-ஐப் போலவே தெரியும்.
- **ఫలితంகள் request-ను விட நீண்ட காலம் வாழ்கின்றன.** உங்கள் அமைப்பில் உள்ள ஒரு duplicate నాபது வேறொருவரின் accounts-இல் உள்ள ஒரு discrepancy.

மூன்றாவது ஏன் financial மற்றும் operational వ్యవస్థகளில் contracts பெரும்பாலான software-ను விட கடுமையானவை. content system-இல் உள்ள ஒரு duplicate row ஒரு தொந்தரவு; dispatch system-இல் உள்ள ஒரு duplicate confirmation ஒரு accounting event.

ஒரு reliable contract-க்கு నేనుகு clauses தேவை:

| Clause | அது ఏమిటి வாக்குறுதி செய்கிறது | அது இல்லாமல் ఏమిటి உடைகிறது |
|---|---|---|
| **Identity** | ஒரு request repeated செய்யப்படும்போது அதே intent என அடையாளம் காண முடியும் | ஒவ்வொரு retry-ம் ஒரு புதிய operation |
| **Versioning** | concurrent updates ஒன்றையொன்று சத்தமில்லாமல் overwrite చేయడానికి முடியாது | last-write-wins corruption |
| **Idempotency** | repeated valid request ஒரு effect సృష్టించడానికిுகிறது | retried call முழுவதும் duplicates |
| **Outcome envelope** | ஒவ்வொரு response-ம் ఏమిటి நடந்தது నాறு சொல்கிறது, caller செயல்பட முடியும் வடிவில் | caller யூகிக்கிறது, மேலும் தவறாக யூகிக்கிறது |

முதல் மூன்று independent కాదు నాபதை கவனியுங்கள். Identity idempotency-ను சாத்தியமாக்குகிறது; versioning identity-ను concurrency-இன் கீழ் meaningful ஆக்குகிறது. versioning இல்லாத idempotency கொண்ட ஒரு contract retries-ను கையாள்கிறது, ஆனால் simultaneous edits-இல் వైఫల్యంயுறுகிறது — governance gate மிகவும் முக்கியமான సరైనயான நிலை.

### Versioning: ஒரு governance control ஆக optimistic concurrency

simultaneous writers-ను கையாள இரண்டு வழிகள் ఉన్నాయి, consequential operation-க்கு ஒன்று மட்டுமே acceptable.

Pessimistic locking, writer சிந்திக்கும் போது lock-ను வைத்திருக்கிறது. அது சரி, மேலும் அது திரும்ப வராத mobile client-ను விட scale ஆகாது. Optimistic concurrency, record-உடன் ஒரு version-ను சுமக்கிறது. ஒரு write, அது படித்த version-ஐக் கூறுகிறது; record ఆ version-இல் இருந்தால் மட்டுமே அமைப்பு ஏற்றுக்கொள்கிறது.

> *(ஆடியோ விளக்கம்)*: பதிப்பு மற்றும் ஒரே நேரத்தில் அணுகலில்: புதுப்பிப்பு கோரிக்கையில் எதிர்பார்க்கப்படும் பதிப்பு அனுப்பப்படுகிறது, இரண்டு செயல்முறைகள் ஒரே நேரத்தில் ஒரே பதிவை மேலெழுதாமல் இது தடுக்கிறது.


இரண்டாவது response மதிப்புள்ளது. அது ஒரு சத்தமில்லாத overwrite-ను ஒரு வெளிப்படையான conflict-గా மாற்றுகிறது — platform version pinning-ను ஒரு concurrency optimisation కాదు, governance gate எனக் கருதுவதன் காரணம் ఇదిதான். concurrent override-ను overwrite చేయడానికిும் ஒரு dispatch approval, data-ను மட்டும் இழக்கவில்லை; யாரோ எடுத்த ஒரு முடிவின் பதிவையும் இழந்தது.

optimistic concurrency அறிமுகப்படுத்தும் தோல்வி దశயை வெளிப்படையாக கையாள வேண்டும்: **409 automatic முறையில் retry చేయడానికి வேண்டிய error కాదు.** re-read இல்லாமல் conflict retry செய்வது last-write-wins back door வழியாக மீண்டும் உள்ளேறும் வழி.

### Outcome envelope

outcomes-ను வேறுபடுத்த முடியாத caller, அவற்றை సృష్టించడానికిும்.

| Outcome | அர்த்தம் | Caller செயல் |
|---|---|---|
| `applied` | mutation இப்போது எடுக்கப்பட்டது | முன்னேறு |
| `already_applied` | அதே intent ஏற்கனவே எடுக்கப்பட்டது | முன்னேறு — இது success |
| `conflict` | வேறு writer வென்றது; re-read முடிவு செய்யவும் | re-read, blind-retry செய்யவும் |
| `rejected` | policy அல்லது validation மறுத்தது | request సరైనசெய்யவும்; retry செய்யவும் |
| `unavailable` | dependency down; ఏదిவும் நடக்கவில்லை | backoff உடன் retry செய்யவும் |

`already_applied` నాபது குழுக்கள் தவிர்க்கும் clause, மேலும் அதன் absence retry-களை ஏன் அபாயமானதாக ஆக்குகிறது. server "நான் ஏற்கனவே దీనినిச் செய்தேன்" నాறு சொல்ல முடியாவிட்டால், caller அது செய்தது அல்லது செய்யவில்லை నాறு அனுமானிக்க வேண்டும் — மேலும் இரண்டு அனுமானங்களும் சில நேரங்களில் தவறு.

### Exactly-Once Is a Lie You Implement

நீங்கள் கட்டமைக்கும் ஒவ்வொரு network-உம் at least once, அல்லது at most once, அல்லது சில நேரங்களில் இரண்டும் விநியோகிக்கிறது. அது exactly once விநியோகிப்సమాధానంலை, ஏனெனில் timeout loss response-ஐப் போல இருந்து விடுகிறது — effect நடந்ததா నాபதை sender உண்மையில் அறிய முடியாது.

எனவே "exactly once" నాபது delivery property కాదు. அது நீங்கள் கட்டமைக்கும் ஒரு effect property:

> **At-least-once விநியோகம், மற்றும் idempotent கையாளுதல், exactly-once effect-க்கு சமம்.**

ఆ வாக்கியம் முழு discipline. நீங்கள் duplicate delivery-ஐத் தடுக்க முயலவில்லை — முடியாது. இரண்டாவது delivery harmless ஆக்க முயல்கிறீர்கள்.

மூன்று levels of idempotency, மேலும் உங்களுக்குத் தேவை மூன்றாவது:

| Level | இயங்குமுறை | எதிலிருந்து பாதுகாக்கிறது |
|---|---|---|
| **Naturally idempotent** | operation ஒரு state assignment | அதே request-ன் மறுநிகழ்வுகள் |
| **Key-based** | caller-supplied key request-ను recorded outcome-க்கு map செய்கிறது | அதே intent-ன் மறுநிகழ்வுகள், வெவ்வேறு request IDs உடன் retry-கள் உட்பட |
| **Effect-level** | effect தானே conditional | caller ఏమిటి அனுப்பினாலும் மறுநிகழ்வுகள் |

Key derivation இயங்குமுறை, மேலும் implementations వైఫల్యంயுறும் இடம். *attempt* மூலம் derived ஒரு key — ஒவ்வொரு call-కిம் ஒரு fresh UUID — ஒவ்வொரு attempt-కిம் unique, மேலும் எதையும் பாதுகாக்காது. **intent** மூலம் derived ஒரு key — operation, target, caller-இன் logical transaction — அதாவது ஒரு intent-இன் இரண்டு attempts ஒன்றாக collapse ஆகும்.

கவனிக்க வேண்டிய இரண்டு కూడాுதல் தேவைகள். key effect-உடன் atomically recorded ஆக வேண்டும் — effect-కిப் பிறகு எழுதப்பட்ட key, இரண்டிற்கும் இடையில் crash ஏற்பட்டால் தொலைந்து விடும், retry பின்னர் duplicate ஆகும். மேலும் key scoped ஆக வேண்டும், global కాదు — global key space ஒரு tenant-இன் identifier-ను வேறொன்றுடன் collision చేయడానికి அனுமதிக்கிறது.

### Idempotency-ను எதிர்க்கும் effects, மற்றும் ledger

சில effects நேரடியாக idempotent ஆக முடியாது: counter-ஐக் குறைத்தல், journal-ను append செய்தல், physical world-இல் action-ను செயல்படுத்தல்.

standard remedy, operation-ను delta-இலிருந்து decision recorded once ஆக மாற்றுவது:

> *(ஆடியோ விளக்கம்)*: பலவீனமான செயல்பாட்டில்: 'stock = stock - 1' போன்ற செயல்பாடு மீண்டும் இயங்கினால் இருமுறை கழித்துவிடும்; அதேசமயம் உறுதியான செயல்பாட்டில் ஐடெம்போடென்சி விசை மூலம் நகல் கழித்தல் தடுக்கப்படுகிறது.


financial systems immutable records வைத்து balances-ను derive செய்வது இதனால்தான், balance-ను in place-இல் mutate செய்வதை விட. record నాபது சத்தியம்; balance నాபது projection. ஒரு repeat இரண்டாவது record attempt-ను சேர்க்கலாம், refused ஆகலாம், ஆனால் truth கணக்கிடப்பட்ட ஒரு எண்ணை சத்தமில்லாமல் மாற்ற முடியாது.

immutability of the financial record నాற ఆ property, replay மற்றும் reconciliation-ను சாத்தியமாக்குகிறது, மேலும் accounting-ను பின்னர் நியாயப்படுத்தக்కూడాியதாக்குகிறது.

### Reconciliation నాபது ஒரு feature, மன்னிப்பு కాదు

ஒரு reliable integration, messages தொலைந்துவிடும் என அனுமானித்து, దానినిக் கண்டறிய ஒரு வழியை வழங்குகிறது. ஒவ்வொரு request-உம் பின்னர் search చేయడానికి முடியும் ஒரு identity-ను சுமக்கிறது. ஒவ்வொரு effect-உம் அதை ஏற்படுத்திய identity உடன் recorded ஆகிறது. ஒரு reconciliation job, நடந்தது என நீங்கள் நம்புவதையும் counterparty நம்புவதையும் ஒப்பிடுகிறது. mismatches work items ஆக surface ஆகின்றன, noise ஆக விழுவதில்லை.

interview-க்கு கொண்டு செல்ல வேண்டிய வாக்கியம்: *"the system was reliable because we could always tell what had happened, not because nothing ever failed."*

### Deterministic core, advisory edge

ஒரு அமைப்பு அதன் least predictable component போல reliable. non-deterministic component operational state-ను எழுத முடிந்தால், ఏమిటి நடந்தது నాபதை contract discipline அமைக்காது, ஏனெனில் write தானே reproducible కాదు.

platform-இன் பதில் ஒரு boundary:

> **Operational mutations deterministic ஆக இருக்க வேண்டும், approved endpoints மூலம் மட்டுமே இயங்கும். A I surfaces read-only advisors; அவை propose చేయడానికిும் ఏ mutation-ம் explicit policy மற்றும் audit உடன் deterministic A P I வழியாக routing செய்யப்பட வேண்டும்.**

| Layer | செய்யலாம் | செய்யக்కూడాாது |
|---|---|---|
| **Deterministic core** | versioned approved endpoints வழியாக operational மற்றும் financial state-ను mutate செய்தல் | compute path-இல் model-ను invoke செய்தல் |
| **Advisory edge** | read, suggest, rank, draft, orchestrate | operational state-ను நேரடியாக எழுதுதல் |

నేనుகு ఫలితంகள், ஒவ்வொன்றும் A I property కాదు, reliability property. core replayable ஆகும். edge change చేయడానికి மலிவானது. audit decidable ஆகும் — ஒவ்வொரு mutation-కిம் நீங்கள் பெயரிடக்కూడాிய ஒரு deterministic cause உள்ளது. failure attributable ஆகும் — edge தவறானபோது, core அது ఏమిటి கேட்கப்பட்டது నాபதன் valid record-ను இன்னும் கொண்டுள்ளது.

F2.3.2 safety திசையிலிருந்து அதே பிரிவினை. மூன்று independent arguments ஒரே architecture-ను సృష్టించడానికిும்போது, அது load-bearing నాபதற்கான அறிகுறி.

### Reliability Is Bounded by the Weakest Contract

நேர்மையான வரம்பில் முடிவு. contract discipline, idempotency, determinism **உங்கள்** பக்கத்தை trustworthy ஆக்குகின்றன. அவை counterparty-இன் பக்கத்தை trustworthy ஆக்க முடியாது. எனவே ஒரு reliable integration-க்கு watching பற்றிய பண்புகளும் தேவை: observable effect rate, reconciliation, dead-letter visibility, contract drift detection. இவை ఏదిவும் వైఫల్యంயைத் தடுக்காது. இவை அனைத்தும் அமைதியை work item ஆக மாற்றுகின்றன.

[BRANCH: "retry duplicate సృష్టించడానికిிய ஒரு నిజమైన உதாரணத்தைக் காட்ட முடியுமா?"]
→ மாற்று 2: உதாரணங்கள்

### முக்கியமானது

> **"Exactly once" నాபது delivery guarantee కాదు. அது நீங்கள் receiving side-இல் கட்டமைக்கும் ஒரு property.**

துவக்கக் குழுவிடம் retry bug இல்லை. "இது அதே request" என வெளிப்படுத்த முடியாத ஒரு contract இருந்தது, "வேறொருவர் ஏற்கனவே முடிவு செய்தார்" என வெளிப்படுத்த முடியாதது, மேலும் ఆ gaps-இல் ஏதேனும் ஒன்றைத் தாக்கினால் twice apply செய்யக்కూడాிய ஒரு effect. retry அதை வெளிப்படுத்தியது மட்டுமே.

### ముగింపు — Lesson 3-க்கு முன் யோசிக்க

மூன்று ప్రశ్నகள்:

1. reliable contract-க்கு தேவையான నేనుகு clauses-ஐப் பெயரிடுங்கள். எது மிகவும் பொதுவாக தவிர்க்கப்படுகிறது, மேலும் அதன் absence retry-களை ஏன் அபாயமாக்குகிறது?
2. 409 conflict blind முறையில் ஏன் retry செய்யக்కూడాாது?
3. attempt-derived key மற்றும் intent-derived key-க்கு இடையிலான வேறுபாடு ఏమిటి?

Lesson 3 — Identity and Authorization — முன்: நீங்கள் இப்போது duplicate ஆகாத ஒரு contract-ను வைத்துள்ளீர்கள். அடுத்தது இன்னும் கடினமான கேள்வி — அதை invoke చేయడానికి யார் அனுமதிக்கப்பட்டவர், application code-இல் வாழும் authorisation-ను suggestion కాదు boundary ஆக ஏன் உள்ளது.

---

## மாற்று 1: உவமை

> **தூண்டுதல்:** "exactly once నాறால் ఏమిటి? ஒரு அமைப்பு உண்மையில் exactly once ஆக இருக்க முடியுமா?"
> **நோக்கம்:** postal உவமை மூலம் exactly-once delivery மற்றும் exactly-once effect வேறுபாட்டை விளக்குதல்.
> **காலம்:** ~2 நிமிடம்

இதை இப்படி யோசித்துப் பாருங்கள். நீங்கள் ஒரு supplier-க்கு ஒரு payment order-ను அஞ்சல் அனுப்புகிறீர்கள். postal service reliable కాదు — letters சில நேரங்களில் இருமுறை வருகின்றன, சில நேரங்களில் ஒருபோதும் இல்லை. நீங்கள் postal service-ను exactly once விநியோகிக்கச் చేయడానికి முடியாது. நீங்கள் duplicate letter harmless ஆக்க முடியும், இதனால் receiving side-ను வடிவமைக்கலாம்.

అదిவே வேறுபாடு. delivery at-least-once — அது இருமுறை வரலாம், அல்லது ஒருபோதும் வராமல் போகலாம். effect exactly-once — supplier உங்கள் order-ను ஒருமுறை recorded செய்கிறது, letters இரண்டு வந்தாலும். நீங்கள் exactly-once effect-ను receiving side-ను idempotent ஆக సృష్టించడానికిி கட்டமைக்கிறீர்கள்: இரண்டாவது letter வரும்போது, supplier அது அதே order అనే విషయాన్నిக் கண்டு, "நான் ஏற்கனவே దీనినిச் செய்துவிட்டேன்" నాறு சொல்கிறது.

குழுக்கள் தவறாக விடும் பகுதி ఇదిதான். ஒவ்வொரு letter-కిம் ஒரு fresh எண்ணை அஞ்சல் அடையாளப்படுத்துகிறீர்கள் నాறு வைத்துக்கொள்வோம். முதல் letter 101 எண், retry 102. supplier-இன் பார்வையில், அவை இரண்டு வேறு orders — எனவே அது இரண்டையும் செயல்படுத்துகிறது. key intent மூலம் derived ஆக இருக்க வேண்டும், attempt மூலம் కాదు: "supplier X-க்கு invoice Y செலுத்து." அதனால் letter 101 மற்றும் letter 102 இரண்டும் ஒரே intent-ను சுமக்கின்றன, supplier-இன் idempotency check அவற்றை ஒன்றாக collapse செய்கிறது.

இப்போது உண்மையில் கடினமான பகுதி. supplier order-ஐயும் அது செயல்படுத்தப்பட்டதையும் ஒரே படியில் recorded చేయడానికి வேண்டும். supplier order-ను செயல்படுத்தி, அது செய்யப்பட்டதைப் பதிவு செய்வதற்குள் building burns down — retry வருகிறது, order மீண்டும் செயல்படுத்தப்படுகிறது. key மற்றும் effect atomic ஆக recorded ஆக வேண்டும். ஒரு transaction, இரண்டு కాదు.

எனவே "ஒரு அமைப்பு உண்மையில் exactly once ஆக இருக்க முடியுமா?" నాபதற்கான பதில்: delivery కాదు. delivery ஒருபோதும் exactly once కాదు. ஆனால் effect அப்படி இருக்க முடியும், நீங்கள் அதை deliberately கட்டமைத்தால் — intent-derived keys உடன், atomically recorded, effects conditions ஆக இருந்தால்.

---

## மாற்று 2: உதாரணங்கள்

> **தூண்டுதல்:** "retry duplicate సృష్టించడానికిிய ஒரு నిజమైన உதாரணத்தைக் காட்ட முடியுமா?"
> **நோக்கம்:** production వ్యవస్థகளில் retry-induced duplicates-க்கான உறுதியான உதாரணங்கள்.
> **காலம்:** ~2 நிமிடம்

இங்கு மூன்று నిజమైన உதாரணங்கள் — retry duplicates ஏற்படுவது, மற்றும் ஒவ்வொன்றையும் எது సరైనசெய்தது.

**உதாரணம் 1: double-charged subscription.** ஒரு SaaS நிறுவனத்தின் billing endpoint வாடிக்கையாளர்களுக்கு மாதந்தோறும் கட்டணம் வசூலித்தது. ஒரு வாடிக்கையாளரின் payment processor timeout ஆனது, billing service retry செய்தது, வாடிக்கையாளர் இருமுறை கட்டணம் வசூலிக்கப்பட்டார். நிறுவனத்தின் முதல் సరైనசெய்வது charge idempotent ஆக இருக்க வேண்டும் — ஆனால் அவர்கள் idempotency key-ను retry-இன் request ID-இல் வைத்தனர், ஒவ்வொரு முறையும் fresh నాபதால், key எதையும் பாதுகாக்கவில்லை. నిజమైన సరైనசெய்வது intent மூலம் key செய்வது: customer ID மற்றும் billing period. இப்போது வெவ்வேறு request ID உடன் retry அதே intent-గా collapse ஆகிறது, duplicate refused ஆகிறது. பாடம்: attempt மூலம் derived key, intent மூலம் కాదుாதது, எதையும் பாதுகாக்காது.

**உதாரணம் 2: தொலைந்த stock decrement.** ஒரு dispatch system order-ను confirm செய்து available stock-ஐக் குறைத்தது. மோசமான connection-இல், confirm timeout ஆனது, retry செய்தது. confirm idempotent ஆக இருந்தது — இரண்டாவது confirmation `already_applied` திரும்பத் தந்தது — ஆனால் stock decrement blind `stock = stock - 1` ஆக இருந்தது, twice applied. இரண்டு confirms, இரண்டு decrements, phantom shortage வாரங்களுக்குப் பிறகு விளக்க முடியாத stock-out ஆக வெளிப்பட்டது. సరైనசெய்வது delta-ను decision recorded once ஆக மாற்றுவது: immutable confirmation record-ను append செய்யவும் (key-இல் unique), பின்னர் records-இலிருந்து stock-ను derive செய்யவும். duplicate attempt record சேர்க்காது, derived stock retries ఏదిவும் பிறகு stable ஆகும். பாடம்: delta twice apply செய்யப்படலாம்; decision recorded once refused ஆகலாம்.

**உதாரணம் 3: duplicate invoice.** ஒரு finance system, வாடிக்கையாளர் contract-ను பத்திரமிடும்போது invoice సృష్టించడానికిியது. signature service timeout ஆனது, finance system retry செய்தது, ஒரு contract-க்கு இரண்டு invoices உருவாக்கப்பட்டன. நிறுவனம் optimistic concurrency சேர்த்தது: ஒவ்வொரு invoice-உம் version சுமக்கிறது, create contract-இல் படித்த version-ஐக் கூறுகிறது. ஒரே version-இல் இரண்டு concurrent creates — ஒன்று success, ஒன்று 409 conflict. முக்கியமாக, retried 409 blind முறையில் retry செய்யப்படவில்லை: அது contract-ను re-read செய்கிறது. பாடம்: versioning ஒரு சத்தமில்லாத overwrite-ను வெளிப்படையான conflict ஆக மாற்றுகிறது, ஆனால் 409 blind முறையில் retry செய்யக்కూడాாது — last-write-wins back door வழியாக மீண்டும் உள்ளேறும்.

மூன்றிலும் உள்ள pattern: retry bug కాదు. bug నాனவென்றால் "இது அதே request" அல்லது "வேறொருவர் ஏற்கனவே முடிவு செய்தார்" నాறு சொல்ல முடியாத ஒரு contract. contract-ను సరైనచేయడానికిுங்கள், retry harmless ஆகும்.

---

## వర్గంப் புள்ளிகளின் சுருக்கம்

| # | தூண்டுதல் உரை | முதன்மை உரையில் இருப்பிடம் | மாற்று |
|---|---|---|---|
| 1 | "exactly once నాறால் ఏమిటి? ஒரு அமைப்பு உண்மையில் exactly once ஆக இருக்க முடியுமா?" | துவக்கத்திற்குப் பிறகு — "ஒப்பந்தம் నాபது వైఫల్యంயின் கீழ் நடத்தையைப் பற்றிய வாக்குறுதி" க்கு முன் | மாற்று 1: உவமை |
| 2 | "retry duplicate సృష్టించడానికిிய ஒரு నిజమైన உதாரணத்தைக் காட்ட முடியுமா?" | "Reliability Is Bounded by the Weakest Contract" க்குப் பிறகு — "முக்கியமானது" க்கு முன் | மாற்று 2: உதாரணங்கள் |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | ஆரம்ப வரைவு — adapted format: MAIN + Analogy + Examples | Arena Agent |
