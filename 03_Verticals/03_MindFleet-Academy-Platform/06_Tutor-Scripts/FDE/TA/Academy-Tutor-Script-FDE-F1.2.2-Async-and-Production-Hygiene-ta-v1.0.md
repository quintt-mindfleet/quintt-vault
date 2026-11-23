---
title: FDE-F1.2.2 — Async and Production Hygiene — Tutor Script (Tamil)
lesson_id: FDE-F1.2.2
strand: F1
strand_title: "Foundations and Core Engineering"
sequence: 5
language: ta
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F1, Unit 2, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F1-Foundations-and-Core-Engineering/F1.2.2_Async-and-Production-Hygiene.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: ta-IN-ValluvarNeural (Male) / ta-IN-PallaviNeural (Female)
---


# Tutor Script — F D E-F1.2.2: Async and Production Hygiene (Tamil)

> **What this script does:** Voice tutor teaching F D E Strand F1, Unit 2, Lesson 2 — Async and Production Hygiene. Conversational one-on-one teaching style in Tamil. Code examples are in English.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle.

---

## MAIN SCRIPT

### Opening — Throughput Is a Promise Under Load

கடந்த பாடத்தில், உங்கள் எண்ட்பொயிண்ட் சரியான விஷயங்களை வாக்குறுதி செய்தது — சரியான status codes, சரியான பிழை பாடிகள், சரியான fail-closed நடத்தை. ஆனால் நான்கு நூறு அழைப்பவர்கள் காத்திருக்கும்போது, மீண்டும் முயற்சிக்கும்போது, timeout ஆகும்போது அந்த வாக்குறுதியை காப்பாற்ற வேண்டும். இந்த பாடம் அந்த பிரச்சினையை தீர்க்கிறது.

Throughput. சரியான தன்மை அல்ல — சரியான தன்மை முடிந்தது. Load-ன் கீழ் throughput.

இதோ சூழ்நிலை: உங்கள் எண்ட்பொயிண்ட் ஒரு கீழ்நோக்கி சார்பை அழைக்கிறது — model provider, database, வேறு A P I. ஒவ்வொரு அழைப்பும் 100 மில்லி வினாடிகள் எடுக்கும். உங்களுக்கு 100 கோரிக்கைகள் வருகின்றன. நீங்கள் அவற்றை ஒவ்வொன்றாக செயலாக்கினால், மொத்தம் 10 வினாடிகள். ஆனால் நீங்கள் அவற்றை concurrently — overlapping the waiting — செயலாக்கினால், அது தோராயமாக 100 மில்லி வினாடிகள். விகிதம் 100x. அந்த விகிதம்தான் async இருப்பதன் முழு காரணம்.

ஆனால் async-லும் விஷயங்கள் கடுமையாக தவறுகின்றன. async handler-ல் ஒரு blocking call, ஒரு கோரிக்கையை மட்டும் மெதுவாக்குவதில்லை — அது செயலில் உள்ள ஒவ்வொரு கோரிக்கையையும் stall செய்கிறது. event loop ஒரு ஒற்றை வழித்தடம். அந்த வழித்தடத்தை அடைக்கும் ஒரு கார், அனைவரையும் நிறுத்துகிறது.

[BRANCH: "Concurrency மற்றும் parallelism வேறுபாடு என்ன? அவை ஒன்றா?"]
→ Alternative 1: Analogy

### Concurrency vs Parallelism

இவை ஒன்றல்ல, மேலும் அவற்றை குழப்புவது தவறான கட்டமைப்பு முடிவுகளுக்கு வழிவகுக்கும்.

**Concurrency** பல பணிகளின் காத்திருப்பு காலங்களை overlapping செய்வது. ஒரு பணி database பதிலுக்கு காத்திருக்கிறது, அதனால் அமைப்பு ஒரு A P I பதிலுக்கு காத்திருக்கும் மற்றொரு பணிக்கு மாறுகிறது. வேலை நிலுவையில் இருக்கும்போது கணினி வெற்று இல்லை. ஆனால் — முக்கியமாக — எந்த நேரத்திலும் ஒரே ஒரு பணி உண்மையில் இயங்குகிறது. பணிகள் interleaved, simultaneous execution அல்ல.

**Parallelism** தனி கோர்களில் ஒரே நேரத்தில் பல கணினிகளை இயக்குவது. இரண்டு பணிகள் உண்மையில் ஒரே நேரத்தில் இயங்குகின்றன, வேறுபட்ட CPU கோர்களில்.

இந்த வித்தியாசம் ஏன் முக்கியம் என்பதை சொல்கிறேன். Async — Python-ன் `asyncio`, JavaScript-ன் `async/await` — உங்களுக்கு concurrency தருகிறது, parallelism அல்ல. அது I/O பிரச்சினையை தீர்க்கிறது: ஒரு பணி நெட்வொர்க் பதிலுக்கு காத்திருக்கும்போது, மற்றொரு பணி இயங்குகிறது. ஆனால் ஒரு பணி CPU-intensive வேலை செய்தால் — ஒரு பெரிய ஆவணத்தை பார்ஸ் செய்வது, ஒரு M L மாதிரியை இயக்குவது — async உதவாது. event loop கணினியால் தடுக்கப்படுகிறது, மற்றும் அனைத்து மற்ற பணிகளும் stall ஆகின்றன.

விதி: async I/O-க்கு. CPU-bound வேலைக்கு threads அல்லது processes தேவை. கருவியை தேர்ந்தெடுப்பதற்கு முன் வேலையை வகைப்படுத்தவும்.

### The Event Loop Is a Single Lane

Async-ஐப் பற்றி நீங்கள் புரிந்து கொள்ள வேண்டிய மிக முக்கியமான விஷயம் இது. event loop cooperative — அது ஒரு நேரத்தில் ஒரு பணியை இயக்குகிறது, மேலும் தற்போதைய பணி yield செய்யும்போது மட்டுமே மற்றொரு பணிக்கு மாற முடியும். ஒரு பணி ஒருபோதும் yield செய்யாவிட்டால் — `time.sleep()` அல்லது synchronous file read போன்ற blocking operation செய்தால் — event loop மற்றொரு பணிக்கு மாற வாய்ப்பு பெறாது. அனைத்து மற்ற பணிகளும் stall ஆகின்றன.

> *(ஆடியோ விளக்கம்)*: ஏசின்க் கோடில் பிளாக்கிங் கால் முழு நிகழ்வு வளையத்தையும் (event loop) முடக்குகிறது; சரியான வழி `asyncio.sleep` பயன்படுத்துவது.


> *(ஆடியோ விளக்கம்)*: நான்-பிளாக்கிங் ஏசின்க் கால் கட்டுப்பாட்டை திருப்பி ஒப்படைக்கிறது, மற்ற பணிகள் பின்னணியில் தடையின்றி இயங்க அனுமதிக்கிறது.


வித்தியாசம் ஒரு வினாடிக்கு ஒரு கோரிக்கையில் காணாது. நூறு கோரிக்கைகளில் மரணம். async handler-ல் ஒரு ஒற்றை `time.sleep()` call, உங்கள் throughput-ஐ "concurrent"-லிருந்து "sequential"-க்கு கொண்டு செல்கிறது — மற்றும் மோசமாக, blocking call மற்ற அனைத்து கோரிக்கைகளையும் தொடங்குவதை தடுக்கிறது.

### Bounded Concurrency, Not Maximum Concurrency

இதுதான் counterintuitive பகுதி. ஒரு சார்பின் மீது நூறு simultaneous calls-ஐ தீப்பொறி போல் அனுப்புவது throughput மூலோபாயம் அல்ல. அது நீங்கள் ஒரு கூட்டாளியிடம் அனுப்பும் ஒரு செயலிழப்பு.

> *(ஆடியோ விளக்கம்)*: செமாஃபோர் பயன்படுத்தி: ஒரே நேரத்தில் நடக்கும் அழைப்புகளின் எண்ணிக்கையை அதிகபட்சமாக பத்தாகக் கட்டுப்படுத்துகிறோம், டவுன்ஸ்ட்ரீம் சர்வீஸ் ஓவர்லோட் ஆகாமல் பாதுகாக்கிறோம்.


பத்தின் semaphore: அதிகபட்சம் பத்து in flight, மீதமுள்ளவை queue. சார்பின் ஆவணப்படுத்தப்பட்ட திறன் மற்றும் உங்கள் சொந்த connection pool-ஐ அடிப்படையாகக் கொண்டு எண்ணிக்கையை நீங்கள் தேர்ந்தெடுக்கிறீர்கள் — நீங்கள் எவ்வளவு வேகமாக செல்ல விரும்புகிறீர்கள் என்பதை அடிப்படையாகக் கொள்ளாதீர்கள்.

Unbounded fan-out மூன்று குறிப்பிட்ட பிரச்சினைகளை உருவாக்குகிறது, இந்த வரிசையில்: சார்பு உங்களை rate-limits செய்கிறது, மேலும் நீங்கள் 429-ஐ retry செய்கிறீர்கள். உங்கள் connection pool திரும்பத் தொடங்குகிறது, மற்றும் தொடர்பில்லாத எண்ட்பொயிண்ட்கள் queueing தொடங்குகின்றன. Memory வரம்பின்றி வளர்கிறது, ஏனெனில் queued பணி அதன் கோரிக்கை மற்றும் பதில் ஆப்ஜெக்டுகளை தன்னகத்தே வைத்திருக்கிறது.

### Timeouts, Retries and the Idempotency Key

ஒவ்வொரு outbound call-உம் timeout தேவை. அநேக H T T P clients-ல் default timeout என்பது timeout இல்லை — பதிலளிக்க நின்றுவிட்ட ஆனால் connection-ஐ மூடாத சார்புக்கு ஒரு அழைப்பு, OS கைவிடும் வரை தொங்குகிறது, இது நிமிடங்கள் ஆகலாம்.

Timeouts ஒரு எண் அல்ல, மூன்று:

| Timeout | Bounds | Fails when |
|---|---|---|
| Connect | Establishing the TCP/TLS connection | DNS or network problem, host is down |
| Read | Waiting for the next byte after connecting | Server accepted and then stalled |
| Total | The entire call | Your real budget |

அனைத்தையும் அமைக்கவும். Read timeout இல்லாத connect timeout, dead host-ல் தோல்வியடைந்து sick one-ல் எப்போதும் தொங்கும் ஒரு சேவை.

**உங்கள் மொத்த timeout உங்கள் அழைப்பவரின் timeout-ஐ விட குறுகியதாக இருக்க வேண்டும்.** உங்கள் clients பத்து வினாடிகளில் கைவிட்டால் நீங்கள் முப்பது அனுமதித்தால், யாரும் கவனிக்காத கோரிக்கைகளில் வேலை செய்து கொண்டிருக்கிறீர்கள் — கைவிடப்படும் பதில்களை தயாரிக்க திறனை எரிக்கிறீர்கள்.

இப்போது, retries. A retry என்பது தோல்வி transient என்ற அறிக்கை. அந்த அறிக்கை பெரும்பாலும் தவறு.

| Condition | Retry? | Why |
|---|---|---|
| Connection reset, DNS failure | Yes | Transient by nature |
| `503`, `502`, `504` | Yes | Server said it's a capacity problem |
| `429` | Yes, after `Retry-After` | You were told to slow down |
| `400`, `422` | **No** | The request is wrong. It will be wrong again |
| `401`, `403` | **No** | Credentials or permission. Retrying is a lockout |
| `404` | **No** | Absence is an answer |
| Read timeout after request was sent | **Only if idempotent** | You may be retrying work that already succeeded |

அந்த கடைசி வரிதான் கடிக்கிறது. Read timeout என்றால் சேவையகம் எதுவும் செய்யவில்லை என்று அர்த்தமல்ல. சேவையகம் வேலையை செய்து, பதில் இழந்திருக்கலாம். `POST`-ஐ idempotency key இல்லாமல் retry செய்வது இரண்டு cases, இரண்டு invoices, இரண்டு மாணவர்களை உருவாக்கலாம்.

தீர்வு: ஒரு **idempotency key**. கிளையண்ட் ஒவ்வொரு logical operation-க்கும் ஒரு தனித்துவமான மதிப்பை உருவாக்குகிறது, header-ல் அனுப்புகிறது, மற்றும் சேவையகம் அதை பதிவு செய்கிறது. அதே key-உடன் ஒரு repeat, பணியை மீண்டும் செய்வதற்கு பதிலாக அசல் முடிவை திருப்பி தருகிறது.

> *(ஆடியோ விளக்கம்)*: ஐடெம்போடென்சி ஃபங்ஷனில்: கோரிக்கையின் விசை ஏற்கனவே சேமிப்பில் இருந்தால், பழைய பதிலையே மீண்டும் வழங்கி நகல் உருவாதலைத் தடுக்கிறோம்.


Key **atomically with the effect-உடன்** பதிவு செய்யப்பட வேண்டும் — create-க்கு பிறகு எழுதப்பட்ட key, create மற்றும் பதிவு இடையே crash-ல் இழக்கப்படலாம் — மேலும் key operation மற்றும் caller-க்கு scoping செய்யப்பட வேண்டும், global அல்ல.

### Backpressure: Honesty Under Load

Unbounded queue buffer அல்ல. அது இறுதியில் memory-ஐ காலி செய்வதாக ஒரு வாக்குறுதி, resilience என மறைந்து.

ஒரு அமைப்பு அது முடிக்க முடியாததை விட அதிக வேலையை வழங்கும்போது, அதில் மூன்று நேர்மையான விருப்பங்கள் உள்ளன: **shed** (429 அல்லது 503 உடன் நிராகரிக்கவும்), **least valuable-ஐ shed செய்யவும்** (priority), அல்லது **producer-ஐ மெதுவாக்கவும்** (blocking bounded queue). அனைத்தையும் memory-ல் ஏற்றுவது நான்காவது விருப்பம், மேலும் அது ஏற்கனவே ஏற்றப்பட்ட வேலையை இழக்கும் crash-ஆக ஒரு தற்காலிக overload-ஐ மாற்றுகிறது.

விரைவாக ஒரு கோரிக்கையை நிராகரிப்பது, அதை ஏற்று மணிநேரங்களுக்குப் பிறகு தோல்வியடைவதை விட சிறந்த சேவை. அழைப்பவர் விரைவான 503-ஐ கொண்டு பிரதிக்கிறார் — retry, queue, human-ஐ சொல். அழைப்பவர் நிமிடம் நாற்பதில் timeout-ஐ கொண்டு பிரதிக்க முடியாது.

### The Hygiene Checklist

ஒரு சேவை unattended ஆக ஆரோக்கியமாக இருக்கும் என்பதை தீர்மானிக்கும் defaults தொகுப்பு இது:

| Practice | Default failure if omitted |
|---|---|
| Timeout on every outbound call | Indefinite hangs under dependency stall |
| Bounded concurrency | Self-inflicted rate limiting, pool exhaustion |
| Retry only transient classes | Amplified load, retried validation errors |
| Idempotency keys on writes | Duplicate records after timeouts |
| Bounded queues | Memory exhaustion under sustained overload |
| Graceful shutdown | Partial writes during deploy |
| Structured logs with `request_id` | Untraceable incident reports |
| Tail latency measured | Blind to the users who suffer most |
| Secrets from environment | Credential committed to version control |

மற்றும் இன்னொன்று: tail என்பது அனுபவம். Average latency, மிக அதிகம் காத்திருந்த பயனர்களை மறைக்கிறது. p50 200ms மற்றும் p99 8 வினாடிகள் என்றால், அது அவ்வப்போது ஏற்படும் சிறிய இடையூறுடன் வேகமான அமைப்பு அல்ல — ஒரு பயனர் ஒரு அமர்வில் இருபது calls செய்கிறாரானால், tail-ஐ குறைந்தபட்சம் ஒருமுறை அடிப்பதற்கான வாய்ப்பு அதிகம். p50, p95, மற்றும் p99-ஐ report செய்யவும். Tail-ஐ optimise செய்யவும்.

[BRANCH: "Retry storm உண்மையில் எப்படி இருக்கும் என்று காட்ட முடியுமா?"]
→ Alternative 2: Examples

### The One That Matters

> **Throughput என்பது load-ன் கீழ் நீங்கள் காப்பாற்றும் ஒப்பந்தம்.**

இந்த பாடத்தின் ஒவ்வொரு வடிவமைப்பும் ஒரு மெதுவான சார்பு அனைவரின் செயலிழப்பாக மாறுவதை மறுப்பதாகும். Timeouts சேதத்தை வரையறுக்கின்றன. Bounded concurrency தன்னைத்தானே ஏற்படுத்தும் overload-ஐ தடுக்கிறது. Idempotency retries-ஐ பாதுகாப்பாக்குகிறது. Backpressure தோல்வியை விரைவாகவும் தெளிவாகவும் வைத்திருக்கிறது.

மற்றும் கடந்த பாடத்துடன் இதை இணைப்பது என்னவென்றால்: F1.2.1-ல் இருந்த நேர்மையான 503, timeout இருந்தால் மட்டுமே அடைய முடியும். Timeout இல்லாத அமைப்பு fail closed ஆகாது — அது தொங்குகிறது. இது கிடைக்கும் விருப்பங்களில் மோசமானது, ஏனெனில் அது கண்ணுக்கு தெரியாது மற்றும் capacity-ஐ பிணையாக வைத்திருக்கிறது.

### Closing — What to Think About Before Lesson 6

மூன்று கேள்விகள்:

1. Concurrency parallelism-ல் இருந்து எப்படி வேறுபட்டது? Async எப்போது உதவுகிறது, எப்போது உதவாது?
2. உங்கள் timeout உங்கள் அழைப்பவரின் timeout-ஐ விட குறுகியதாக இருக்க வேண்டும் ஏன்? இல்லாவிட்டால் என்ன நடக்கும்?
3. Idempotency key என்றால் என்ன, அது retries-ஐ எப்படி பாதுகாப்பாக்குகிறது? எந்த H T T P method specification-ல் idempotent இல்லை?

பாடம் 6 — Model Internals and Selection — க்கு முன் இதை சிந்தியுங்கள்: நீங்கள் இப்போது load-ன் கீழ் ஒரு வாக்குறுதியை காப்பாற்ற முடியும். Strand-ன் கடைசி பாடம், அந்த வாக்குறுதியை நீங்கள் காப்பாற்றும் கூறு — நீங்கள் தேர்ந்தெடுக்கும் மாதிரிகளுக்கு இடையே உண்மையில் என்ன வேறுபாடு, மற்றும் பில் வரும்போது அந்த தேர்வை எப்படி நியாயப்படுத்துவது.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "Concurrency மற்றும் parallelism வேறுபாடு என்ன? அவை ஒன்றா?"
> **Purpose:** Explain concurrency vs parallelism using a kitchen analogy.
> **Duration:** ~2 min

ஒரு உணவக சமையலறையை கற்பனை செய்யுங்கள்.

**Concurrency** ஒரு சமையல்காரர் பல உணவுகளை சமைக்கிறார். சமையல்காரர் A உணவுக்கு காய்கறிகளை நறுக்குகிறார், மேலும் காய்கறிகள் அடுப்பில் சமைக்கும்போது, அவர் B உணவுக்கு காய்கறிகளை நறுக்க ஆரம்பிக்கிறார். எந்த நேரத்திலும் ஒரே ஒரு கைப்பணி மட்டுமே வேலை செய்கிறது, ஆனால் பல உணவுகள் ஒரே நேரத்தில் முன்னேறுகின்றன. சமையல்காரர் காத்திருக்கும் போது உணவுகளுக்கு இடையே மாறுகிறார் — ஏதாவது கிசுகிசுக்கும்போது, அவர் வேறு ஏதாவது செய்கிறார். அதுதான் concurrency: overlapping the waiting periods. ஒரு சமையல்காரர், பல உணவுகள், interleaved progress.

**Parallelism** பல சமையல்காரர்கள் ஒரே நேரத்தில் சமைக்கிறார்கள். Chef A உணவு A, Chef B உணவு B, Chef C உணவு C. மூன்று கைப்பணி, மூன்று உணவுகள், உண்மையில் ஒரே நேரத்தில் முன்னேறுகின்றன. அதுதான் parallelism: true simultaneous execution.

இப்போது, Python-ல் async ஒரு சமையல்காரர் சமையலறை போன்றது. அது concurrency தருகிறது — சமையல்காரர் கிசுகிசுக்கும் போது உணவுகளுக்கு இடையே மாறுகிறார். ஆனால் சமையல்காரர் இரண்டு கைகளும் தேவைப்படும் ஏதாவது செய்ய முயற்சித்தால் — சமையலறை கடந்து ஒரு கனமான பானையை எடுத்து செல்வது — அவர் மாற முடியாது. அவர் அனைத்தையும் கீழே வைக்க வேண்டும். அதுதான் blocking call: சமையல்காரர் stuck, மற்றும் அனைத்து உணவுகளும் stall ஆகின்றன.

விதி: வேலை காத்திருப்பை உள்ளடக்கியிருந்தால் — தண்ணீர் கொதிக்க, customer ஆர்டர் அனுப்ப — concurrency உதவுகிறது. வேலை கனரக கணினியை உள்ளடக்கியிருந்தால் — இருபது நிமிடங்கள் ஒரு கெட்டியான ஸ்ட்யூவை stirring — உங்களுக்கு மற்றொரு சமையல்காரர் தேவை. அது parallelism. Async ஒரு சமையல்காரர் சமையலறை. இது I/O-க்கு சிறந்தது. CPU-bound வேலைக்கு இது பயனற்றது.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "Retry storm உண்மையில் எப்படி இருக்கும் என்று காட்ட முடியுமா?"
> **Purpose:** Concrete examples of retry storms and how to prevent them.
> **Duration:** ~2 min

இரண்டு உண்மையான retry storms, மற்றும் அவற்றை தடுக்க என்ன.

**உதாரணம் 1: Synchronized retry.** ஒரு fintech தளம் transaction categories-ஐ வகைப்படுத்த A I model-ஐ பயன்படுத்தியது. அவர்களின் எண்ட்பொயிண்டில் retry policy: தோல்வியில், ஒரு வினாடி காத்திருந்து retry செய்யவும். Model provider-ல் ஒரு சிறிய செயலிழப்பு — 42 வினாடிகள். அந்த window-ல், ஒவ்வொரு கோரிக்கையும் தோல்வியடைந்து சரியாக ஒரு வினாடிக்குப் பிறகு retry செய்தது. அனைத்து clients — நூற்றுக்கணக்கானவை — lockstep-ல் retry செய்து கொண்டிருந்தன. ஒரு வினாடியின் மார்க்கில், ஒவ்வொரு client-ம் ஒரே நேரத்தில் retry அனுப்பியது. Model provider, ஏற்கனவே degrade, normal traffic-ஐ விட பெரிய retry burst-ஐ பெற்றது. செயலிழப்பு 42 வினாடிகள் நீடித்தது, ஆனால் 8 நிமிடங்கள் recover செய்ய எடுத்தது, ஏனெனில் retries recovering provider-ஐ தொடர்ந்து hit செய்து மீண்டும் down செய்தன. தீர்வு: full jitter — fixed one-second delay-ஐ பயன்படுத்துவதற்கு பதிலாக, retry delay-ஐ ஒரு window-ல் randomize செய்யவும். அனைத்து clients-ம் ஒரே நேரத்தில் retry செய்வதற்கு பதிலாக, அவை spread-out window-ல் retry செய்கின்றன. Burst slope ஆகிறது.

> *(ஆடியோ விளக்கம்)*: ரீட்ரையில் அனைவரும் ஒரே நேரத்தில் கோரிக்கை அனுப்புவது தவறு; சரியான வழி முழு ஜிட்டருடன் கூடிய எக்ஸ்போனென்ஷியல் பேக்-ஆஃப் முறை.


**உதாரணம் 2: Retried validation error.** ஒரு சுகாதார தளத்தின் எண்ட்பொயிண்ட் patient ரெக்கார்டுகளை செயலாக்குவதற்கு முன் சரிபார்த்தது. Upstream அமைப்பில் ஒரு பிழை — `patient_id` இல்லாத — ஒரு `400` status-உடன் malformed ரெக்கார்டுகளை அனுப்பியது. Retry policy `400`-ஐ retry செய்தது. எனவே ஒவ்வொரு malformed ரெக்கார்டும் மூன்று முறை retry செய்யப்பட்டது, ஒவ்வொன்றும் அதே `400`-உடன் தோல்வியடைந்தது. Upstream அமைப்பு தொடர்ந்து malformed ரெக்கார்டுகளை அனுப்பியது, எண்ட்பொயிண்ட் தொடர்ந்து retry செய்து கொண்டிருந்தது, queue வளர்ந்தது எண்ட்பொயிண்ட் memory-ஐ காலி செய்யும் வரை. தீர்வு: ஒருபோதும் `400` அல்லது `422` retry செய்யாதீர்கள். கோரிக்கை தவறானது. மீண்டும் தவறாக இருக்கும். Validation error-ஐ retry செய்வது, நீங்கள் தோற்ற கணித தேர்வை மீண்டும் எடுப்பது போன்றது — உடனடியாக மீண்டும் எடுக்க வேண்டும் அல்ல, படிக்க வேண்டும்.

முறை: **retries என்பது தோல்வி transient என்ற அறிக்கை. அந்த அறிக்கை பெரும்பாலும் தவறு.** Transient தோல்விகளை retry செய்யவும் — connection resets, 503s, 429s. நிரந்தர தோல்விகளை ஒருபோதும் retry செய்யாதீர்கள் — 400s, 422s, 401s, 404s. நீங்கள் retry செய்யும்போது, delay-ஐ randomize செய்யவும். Synchronized retry என்பது recovering சார்பை recover செய்வதை தடுக்கும் ஒரு self-amplifying தோல்வி.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Concurrency மற்றும் parallelism வேறுபாடு என்ன? அவை ஒன்றா?" | After Opening — before "Concurrency vs Parallelism" | Alt 1: Analogy |
| 2 | "Retry storm உண்மையில் எப்படி இருக்கும் என்று காட்ட முடியுமா?" | After "The Hygiene Checklist" — before "The One That Matters" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
