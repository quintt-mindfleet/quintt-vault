---
title: FDE-F3.1.1 — ஒருங்கிணைப்பு வடிவங்கள் — விரிவுரை உரை (தமிழ்) (Kannada)
lesson_id: FDE-F3.1.1
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 1
language: kn
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 6, Lesson 1
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.1.1_Integration-Patterns.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: kn-IN-SapnaNeural (Female) / kn-IN-GaganNeural (Male)
---


# விரிவுரை உரை — F D E-F3.1.1: ஒருங்கிணைப்பு வடிவங்கள் (Kannada)

> **ಈ உரை ಏನು செய்கிறது:** F D E பாடத்திட்டம், Strand F3, Unit 6, Lesson 1 — ஒருங்கிணைப்பு வடிவங்கள் ನನ್ನபதை கற்பிக்கும் குரல் ஆசிரியர். ஒருவருக்கு ஒருவர் உரையாடும் பாணி. விளக்கம், தொடர்பு, குறியீட்டு உதாரணங்கள் மூலம் ಈ உள்ளடக்கத்தை உண்மையாக உணர வைக்கிறது.
>
> **பயன்படுத்தும் முறை:** முதன்மை உரையே பிரதான கற்பித்தல். மாற்று உரைகள், ஒரு மாணவர் வேறு கோணம் தேவைப்படும்போது தூண்டுதல் புள்ளிகளில் செயல்படுத்தப்படும். குறியீட்டு உதாரணங்கள் அனைத்து மொழிகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## முதன்மை உரை

### துவக்கம் — நாட்டை விட்டு வெளியேற முடியாத ஒருங்கிணைப்பு

ஒரு பொறியியல் குழு ஒரு பயனுள்ள விஷயத்தை ರಚಿಸಲುுகிறது ನನ್ನறு கற்பனை செய்து பாருங்கள். அவர்களின் தயாரிப்பு, ஒரு ಈிய மளிகை E R P-இலிருந்து வாடிக்கையாளர் ஆர்டர் பதிவுகளைப் படித்து, ஒரு hosted analytics service மூலம் அவற்றை மேம்படுத்தி, ஒரு சுருக்கத்தைத் திரும்பத் தருகிறது. ಈ கட்டமைப்பு யாரும் ஒப்புதலளிக்கும் ஒரு வரைபடம்:

> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಡೇಟಾ ಪೈಪ್‌ಲೈನ್‌ನಲ್ಲಿ: ಆನ್-ಪ್ರಿಮೈಸ್ ಇ ಆರ್ ಪಿ ಯಿಂದ ಡೇಟಾ ಇಂಟಿಗ್ರೇಷನ್ ಸರ್ವಿಸ್ ಮೂಲಕ ಹೋಸ್ಟೆಡ್ ಅನಾಲಿಟಿಕ್ಸ್ A P I ಗೆ ಸುರಕ್ಷಿತವಾಗಿ ತಲುಪುತ್ತದೆ.


அது வேலை செய்கிறது. நன்றாக சோதிக்கப்பட்டது. பின்னர் procurement ಅದನ್ನುத் திருப்பி அனுப்புகிறது, காரணம் ஒரே ஒரு வாக்கியம்: *" analytics service ಯಾವ நாட்டில் உள்ளது, அது ಏನು பணப்பரிவர்த்தனை தரவைக் காண்கிறது?"*

குழுவின் முதல் பதில் ನನ್ನனவென்றால், analytics service ஆர்டர் தரவை மட்டுமே பெறுகிறது — தொகைகள், SKUs, நேரக்குறிப்புகள் — அட்டை எண்களையோ வங்கி விவரங்களையோ ಅಲ್ಲ. ಆ பதில் ಪ್ರಶ್ನೆயை முடிக்கும் ನನ್ನறு அவர்கள் எதிர்பார்த்தனர். அது முடியவில்லை, அவர்கள் ಇದುவரை எதிர்கொள்ளாத இரண்டு காரணங்களால்.

முதலில், ಆ வகைப்பாடு அவர்களுடையது ಅಲ್ಲ. ಈிய R B I-இன் பணப்பரிவர்த்தனை தரவைச் சேமிப்பது குறித்த அறிவுறுத்தல், பணப்பரிவர்த்தனை தரவு ಈியாவில் மட்டுமே சேமிக்கப்பட வேண்டும் ನನ್ನறு கோருகிறது. ஒரு derived summary அல்லது aggregated total "பணப்பரிவர்த்தனை தரவு" என வகைப்படுத்தப்படுகிறதா ನನ್ನபது, பொறியாளரின் உள்ளுணர்வை விட ஒரு சட்ட விளக்கத்தைக் குறிக்கும் கேள்வி — ಅದಕ್ಕೆப் பதிலளிக்க முடியாத ஒரு கட்டமைப்பு மறுவடிவமைக்கப்பட வேண்டும், இதனால் அந்தப் பதில் தேவையற்றதாகிறது.

இரண்டாவது, அந்தத் தரவு வெறுமனே "வாடிக்கையாளருடையது" ಅಲ್ಲ. India-இன் Digital Personal Data Protection Act-இன் கீழ், personal data ஒரு சட்டமான அடிப்படையில் நகருகிறது, மற்றும் Central Government restricted ನನ್ನறு அறிவித்த நாடுகளைத் தவிர்த்து வெளிநாட்டு பரிமாற்றம் அனுமதிக்கப்படுகிறது. அது ஒரு negative list — ஒரு adequacy regime ಅನ್ನು விட செயல்பாட்டளவில் எளிமையானது, மேலும் தொடர்ச்சியான கண்காணிப்பு தேவைப்படுகிறது, ஏனெனில் உங்கள் கட்டமைப்பு ಹಂತத்த பிறகு அந்தப் பட்டியல் மாறக்ಸಹும்.

எந்தக் கட்டுப்பாடும் அசாதாரணமானது ಅಲ್ಲ. இரண்டும் ಈியாவில் கட்டமைப்பதன் பொதுவான உண்மைகள். ஆனால் அவை வடிவமைப்பை ಏನು செய்தன ನನ್ನறு கவனியுங்கள்: வடிவம் தேர்ந்தெடுக்கப்பட்ட பிறகு அவை வந்தன, மேலும் ಆ வடிவத்தில் அவற்றை வைக்க இடம் இல்லை.

ಈ உரை, அவற்றை வைக்க இடம் உள்ள வடிவங்களைத் தேர்ந்தெடுப்பதைப் பற்றியது.

[BRANCH: "pattern ನನ್ನறால் ಏನು? protocol உடன் அது எப்படி வேறுபடுகிறது? தொழில்நுட்பத்தைத் தேர்ந்தெடுப்பதிலிருந்து அது எப்படி வேறுபடுகிறது?"]
→ மாற்று 1: உவமை

### வடிவம் ನನ್ನபது protocol ಅಲ್ಲ

ஒரு pattern ನನ್ನபது ஒரு பிணைப்பின் வடிவம். ஒரு protocol அதை வெளிப்படுத்த இன்றைய வழி. REST, gRPC, message queues, webhooks மற்றும் file drops ஆகியவை protocols; request-response, publish-subscribe, மற்றும் choreography-versus-orchestration ஆகியவை patterns.

ಈ வேறுபாடு அதன் இடத்தைப் பெறுகிறது, ஏனெனில் **protocols churn ஆகும், patterns ஆகாது**. ಈ உரையின் vocabulary, நீங்கள் பயன்படுத்தப்போகும் ஒவ்வொரு framework-ஐயும் விட பழமையானது, மேலும் அவற்றை விட நீண்ட காலம் ಹಂತத்திருக்கும்.

ஒவ்வொரு ஒருங்கிணைப்பும் எடுக்கும் ನಾನುகு ಮುಕ್ತಾಯகள் ಇವೆ, மேலும் ನಾನುகாவதுதான் implicit ಆಗಿ விடப்படும்:

| முடிவு | விருப்பங்கள் | அது எதைத் தீர்மானிக்கிறது |
|---|---|---|
| **திசை** | Pull அல்லது push | யார் துவக்குகிறது, எனவே யார் reachable ஆக இருக்க வேண்டும் |
| **நேரம்** | Synchronous அல்லது asynchronous | மற்ற தரப்பு மெதுவாகவோ, down ஆகவோ, இல்லாமலோ ಇರುತ್ತದೆபோது ಏನು நடக்கிறது |
| **பிணைப்பு** | Shared contract அல்லது shared database | எந்தப் பக்கமும் மாறும்போது ಏನು உடைகிறது |
| **ವೈಫಲ್ಯயின் உரிமையாளர்** | Caller retry, queue retry, அல்லது ஒரு மனிதன் | வேலை ಮಾಡಲುாதபோது யார் பொறுப்பு |

ನಾನುகாவதுதான் incidents-களை ರಚಿಸಲುுவது, மேலும் அது கிட்டத்தட்ட ಯಾವಾಗம் எழுதப்படுவதில்லை.

### Synchronous request-response: பொதுவானது, மற்றும் அதன் நேர்மையான வரம்புகள்

> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಈ ಪ್ರೋಗ್ರಾಮಿಂಗ್ ಕರಾರಿನಲ್ಲಿ: ಇನ್‌ಪುಟ್ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಕಟ್ಟುನಿಟ್ಟಾಗಿ ವ್ಯಾಲಿಡೇಟ್ ಮಾಡಲಾಗುತ್ತದೆ ಮತ್ತು ನಿಯಮಗಳನ್ನು ಉಲ್ಲಂಘಿಸಿದಾಗ ಸ್ಪಷ್ಟವಾದ ಎಕ್ಸೆಪ್ಶನ್ ಎತ್ತಲಾಗುತ್ತದೆ.


Synchronous request-response ನನ್ನபது பொதுவானது, மேலும் caller உண்மையிலேயே பதில் இல்லாமல் முன்னேற முடியாதபோது அது ಸರಿயானது. ஆனால் அதன் செலவுகள் வெளிப்படையாகக் கூறப்படுகின்றன, மறைக்கப்படுவதில்லை:

- **Availability பெருக்கப்படுகிறது.** caller 99.9% ஆகவும் dependency 99.9% ஆகவும் இருந்தால், ಸಹ்டு பாதை தோராயமாக 99.8% ஆகும் — மேலும் ஒவ்வொரு synchronous hop-உடனும் பெருக்கலாக ಸರಿவுறுகிறது.
- **Latency ಸಹ்டப்படுகிறது.** ஒவ்வொரு hop முக்கியப் பாதையில் உள்ளது.
- **தோல்வி பரவுகிறது.** dependency-இன் மெதுவாக்கம் caller-இன் timeout ஆகிறது, அது caller-இன் caller-இன் outage ஆகிறது.
- **callee reachable ஆக இருக்க வேண்டும்.** ஒரு partner integration-இல், அதற்கான அர்த்தம் ಯಾವ குறியீடும் எழுதப்படுவதற்கு முன்பே network paths மற்றும் allowlists பற்றிய ஒரு உரையாடல்.

அது எப்போது ಸರಿயானது: caller உண்மையிலேயே பதில் இல்லாமல் முன்னேற முடியாது. இது பொதுவானது குறிப்பதை விட குறைவாக நிகழ்கிறது.

### Asynchronous messaging: sync பிணைக்கும் மூன்றையும் பிரித்தல்

> *(ಆಡಿಯೋ ವಿವರಣೆ)*: ಈ ಪ್ರೋಗ್ರಾಮಿಂಗ್ ಕರಾರಿನಲ್ಲಿ: ಇನ್‌ಪುಟ್ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳನ್ನು ಕಟ್ಟುನಿಟ್ಟಾಗಿ ವ್ಯಾಲಿಡೇಟ್ ಮಾಡಲಾಗುತ್ತದೆ ಮತ್ತು ನಿಯಮಗಳನ್ನು ಉಲ್ಲಂಘಿಸಿದಾಗ ಸ್ಪಷ್ಟವಾದ ಎಕ್ಸೆಪ್ಶನ್ ಎತ್ತಲಾಗುತ್ತದೆ.


Asynchrony, நேரத்தைப் பிரிக்கிறது — producer காத்திருக்காது — availability — message அனுப்பப்படும்போது consumer down ஆக இருக்கலாம் — மற்றும் identity — producer யார் consume செய்கிறார்கள் ನನ್ನறு அறிய வேண்டியதில்லை. செலவுகள் குறிப்பாக ಇವೆ, மேலும் குழுக்கள் அவற்றை குறைத்து மதிப்பிடுகின்றன:

| செலவு | விவரம் |
|---|---|
| **வரிசைப்படுத்தல்** | வெளிப்படையான வடிவமைப்பு இல்லாமல் உறுதியளிக்கப்படுவதில்லை; ஒரே record-ஐப் பற்றிய இரண்டு events தலைகீழ் வரிசையில் செயல்படுத்தப்படலாம் |
| **மறுநிகழ்வு** | at-least-once விநியோகம் consumer மறுநிகழ்வுகளைக் காணும் — எனவே idempotency |
| **debug ಮಾಡಲುும் திறன்** | ஒரு தோல்வி caller-இல் stack trace ಅಲ್ಲ; அது யாரோ பார்க்க வேண்டிய ஒரு dead-letter queue-இல் ஒரு message |
| **eventual consistency** | அமைப்பு வடிவமைப்பால் சிறிது நேரம் முரண்பாடாக உள்ளது, மேலும் ஒவ்வொரு consumer-உம் அதை சகித்துக்கொள்ள வேண்டும் |

கடைசி வரிசை ஒரு குறையல்ல. அது பரிமாற்றம்: நீங்கள் availability மற்றும் decoupling வாங்கினீர்கள், மேலும் instant consistency ಅನ್ನು விலையாக செலுத்தினீர்கள்.

### பெயரிடப்பட வேண்டிய வடிவங்கள்

| Pattern | வடிவம் | எப்போது பயன்படுத்துவது |
|---|---|---|
| **Request-response** | Caller பதிலுக்காக காத்திருக்கிறது | முன்னேற பதில் தேவை |
| **Publish-subscribe** | ஒரு event, பல independent consumers | பல downstream ವ್ಯವಸ್ಥೆகள் ஒரு fact ಅನ್ನು கவனிக்கின்றன |
| **Webhook / callback** | Callee ஒரு registered URL-க்கு உங்களைத் திரும்ப அழைக்கிறது | counterparty தான் ಯಾವುದುவும் நடந்தது ನನ್ನறு அறிந்தவர் |
| **Polling** | நீங்கள் திரும்பத் திரும்ப கேட்கிறீர்கள் | counterparty callback தரவில்லை — older Indian enterprise ವ್ಯವಸ್ಥೆகளில் பொதுவான நிலை |
| **Batch / file exchange** | காலமுறை drops | அளவுகள் பெரியவை, latency சகிக்கப்படுகிறது |
| **Saga / compensating transaction** | வெளிப்படையான undo steps உள்ள ஒரு வரிசை | ஒரு வணிக செயல்முறை distributed transaction இல்லாமல் பல ವ್ಯವಸ್ಥೆகளைக் கடக்கிறது |
| **Outbox** | state change-உடன் ஒரே transaction-இல் event ಅನ್ನು எழுதவும் | "event அனுப்பப்பட்டது" ನನ್ನபது "record சேமிக்கப்பட்டது" போல reliable ஆக இருக்க வேண்டும் |

**outbox** pattern பெயரிடப்பட வேண்டியது, ஏனெனில் அது மக்கள் வேறுவிதமாக மோசமாக தீர்க்கும் ஒரு சிக்கலைத் தீர்க்கிறது. database ಅನ್ನು எழுதுவதும் queue-க்கு publish ಮಾಡುವುದುம் இரண்டு செயல்பாடுகள்; outbox இல்லாமல் அவை முரண்படலாம், மேலும் ಯಾರಿಗೆம் தெரிவிக்கப்படாத ஒரு சேமிக்கப்பட்ட record அல்லது rollback செய்யப்பட்ட ஒரு record-ஐப் பற்றிய ஒரு event கிடைக்கும். state change-உடன் ஒரே transaction-இல் event ಅನ್ನು outbox table-க்கு எழுதி, பின்னர் அதை relay செய்வது, இரண்டையும் atomic ஆக்குகிறது.

[BRANCH: "asynchronous messaging தவறான தேர்வாக இருந்த ஒரு ನೈಜ உதாரணத்தைக் காட்ட முடியுமா?"]
→ மாற்று 2: உதாரணங்கள்

### Contract-first, மற்றும் அது ஒரு நிர்வாகத் தேர்வு ஏன்

ஒரு integration contract ನನ್ನபது ஒவ்வொரு தரப்பும் ಮಾಡಲುும் வாக்குறுதி. அது வெளிப்படையாகவும் versioned-ஆகவும் இருக்க வேண்டும், அதற்கு ஒரு காரணம் உள்ளது — ஒரு contract ನನ್ನபது ஒரு auditor, partner, அல்லது regulator-க்கு ಏನು தரவு ஒரு எல்லையைக் கடக்கிறது ನನ್ನறு காட்ட நீங்கள் காட்டக்ಸಹிய ஒரு artefact:

- machine-readable spec-இல் contract, எனவே clients generatable மற்றும் diffs காலப்போக்கில் checkable
- வெளிப்படையான version, additive changes மட்டும் — partner-இன் integration ಅನ್ನು முறிப்பது வெளிப்புற தரப்புடன் ஒரு incident
- எல்லையில் schema validation, இரு திசைகளிலும்
- CI-இல் contract tests, எனவே partner-இன் மாற்றம் production-க்கு வருவதற்கு முன்பே கண்டறியப்படுகிறது
- contract fields மற்றும் அவற்றின் உணர்திறனை பெயரிடுகிறது — இது ಈ chapter-இன் Indian-specific உள்ளடக்கத்திற்கான பாலம்

### ಈிய ஒருங்கிணைப்பு மேற்பரப்பு

ಈியாவின் enterprise integration landscape-இல் சர்வதேச அளவில் அசாதாரணமான பண்புகள் ಇವೆ, அவை trivial ಅಲ್ಲ — அவை ಯಾವ pattern ಸರಿயானது ನನ್ನபதை மாற்றுகின்றன. ஒரு F D E-க்கு ஐந்து மேற்பரப்புகள் முக்கியம்.

**GSTN — compliance ஒரு integration ஆக.** Goods and Services Tax Network ನನ್ನபது tax filing நடக்கும் இடம், மேலும் பெரும்பாலான ಈிய வணிகங்களுக்கு அது ವೈಫಲ್ಯயுறக்ಸಹாத integration. அறிவிக்கப்படாத ஒரு invoice ನನ್ನபது compliance event, data-quality event ಅಲ್ಲ. Pattern consequences: filing windows, not user actions ನನ್ನபதால் batch மற்றும் scheduled; internal records மற்றும் portal state இடையே reconciliation ஒரு first-class concern; தவறவிட்ட filing-க்கு ஒரு சட்ட விளைவு இருப்பதால் மனிதருக்கு escalate ಮಾಡಲುும் தோல்வி கையாளுதல். integration-இன் availability requirement ஒரு deadline-லிருந்து பெறப்படுகிறது, user-இன் patience-இலிருந்து ಅಲ್ಲ.

**UPI — வடிவமைப்பால் asynchronous, நீங்கள் மதிக்க வேண்டிய callback உடன்.** Unified Payments Interface ನನ್ನபது ஒரு real-time payment rail, மேலும் கட்டமைப்பு ரீதியாக callbacks ஏன் ಇವೆ ನನ್ನபதற்கான ஒரு பாடம். ஒரு payment துவக்கப்படுகிறது, முடிவு பின்னர் வருகிறது — payer-இன் வங்கி, payee-இன் வங்கி மற்றும் switch என மூன்று தரப்பினர், மேலும் final state request நேரத்தில் அறிய முடியாதது. ஒரு payment ಅನ್ನು success திரும்பத் தரும் synchronous function ஆக மாதிரியாக்க முடியாது. அதை intent, pending state, மற்றும் அதை resolve ಮಾಡಲುும் callback என மாதிரியாக்க வேண்டும். callback idempotent ஆக இருக்க வேண்டும் — அது retry செய்யப்படும் — authenticated — spoof செய்யப்படலாம் — மற்றும் reconcilable — callback வராமல் போவது ஒரு ನೈಜ மற்றும் பொதுவான நிலை, edge case ಅಲ್ಲ. இது ಈ chapter-இன் மிகப் பயனுள்ள pattern transfer: **multi-party settlement-உடன் ಸಹிய ಯಾವ integration-ம் callback integration, request-response ಅಲ್ಲ**, மேலே உள்ள protocol எப்படி இருந்தாலும்.

**ONDC — ஒரு protocol, platform ಅಲ್ಲ.** Open Network for Digital Commerce ನನ್ನபது buyers மற்றும் sellers ஒரு மைய அமைப்பு வழியாக இல்லாமல் independent networks முழுவதும் ஒருவரை ஒருவர் கண்டுபிடிப்பது எப்படி ನನ್ನபதை குறிப்பிடுகிறது. integration design-க்கான அதன் முக்கியத்துவம், protocol ನನ್ನபது product — participants ஒரு specification ಅನ್ನು implement செய்து ஒரு மைய அமைப்பு transaction ಅನ್ನು வைத்திருக்காமல் interoperate செய்கின்றனர். Pattern consequences: contract-first இங்கு optional ಅಲ್ಲ; specification ನನ್ನபது ಅದುவே integration. Discovery, catalogue மற்றும் order flows தனித்தனி asynchronous exchanges. மைய platform இல்லாததால், தவறை ಸರಿಮಾಡಲು மைய இடம் இல்லை — error handling reciprocal ஆக இருக்க வேண்டும்.

**Account Aggregator — consent ஒரு architectural primitive ஆக.** Account Aggregator framework, ஒரு machine-readable, revocable consent artefact-இன் அடிப்படையில் நிதி தரவை நிறுவனங்களுக்கு இடையே நகர்கிறது. ஒரு user purpose-bound, time-bound, recipient-bound consent வழங்குகிறார்; தரவு அதன் கீழ் நகர்கிறது; consent திரும்பப் பெறப்படலாம். இங்குதான் ಈ chapter-இன் மைய கூற்று: consent ನನ್ನபது ஒரு form-இல் உள்ள checkbox ಅಲ್ಲ, அது **ஒவ்வொரு data request-இன் structurally enforced parameter**. integration consent identifier ಅನ್ನು சுமக்க வேண்டும், request அதன் scope மற்றும் validity-க்கு ஏற்ப validate செய்யப்பட வேண்டும், மேலும் திரும்பப் பெறுதல் எதிர்கால ஓட்டத்தை நிறுத்த propagate ஆக முடிய வேண்டும். consent ಅನ್ನು அழைப்புக்கு முன் application logic மூலம் checked செய்யப்படும் ஒரு கட்டமைப்பு, ஒரு valid consent reference இல்லாமல் சேவை ಮಾಡಲು மறுக்கும் data provider ಅನ್ನು விட பலவீனமானது.

**DigiLocker, Aadhaar மற்றும் eSign — identity documents services ஆக.** Document-backed identity — ஒருமுறை வழங்கப்பட்டு, நகல் மூலம் இல்லாமல் reference மூலம் verified — ಅದುவே pattern. integration தாக்கம், documents சேமிப்பதிலிருந்து references மற்றும் verification results சேமிப்பதிற்கு மாற்றம், இது நீங்கள் வைத்திருக்கும் தரவு மற்றும் அதனுடன் இணைந்த கடமைகள் இரண்டையும் குறைக்கிறது. நீங்கள் சேமிக்காத ஒவ்வொரு personal data வகையும் நீங்கள் leak ಮಾಡಲು முடியாத, mis-retain ಮಾಡಲು முடியாத, மேலும் அது எங்கு வாழ்கிறது ನನ್ನறு யாராவது கேட்கும்போது கண்டுபிடிக்க வேண்டிய அவசியமில்லாத ஒரு வகை. Reference-instead-of-copy ನನ್ನபது ஒரு privacy control, அது தற்செயலாக நல்ல கட்டமைப்பும் ஆகும்.

ಈ ஐந்தும் பகிர்வது: default ಆಗಿ asynchronous, specification-governed, multi-party, consent- or purpose-bound, மற்றும் statutorily consequential. ಈ பண்புகளை கருத்தில் கொள்ளாமல் தேர்ந்தெடுக்கப்பட்ட ஒரு pattern ಸರಿயான software மற்றும் தவறான integration ஆக இருக்கும் — துவக்கத்தில் நடந்தது ಸರಿயே.

### மூன்று-அடுக்கு சட்ட அடுக்கு

ಈியாவின் integration கட்டுப்பாடுகள் மூன்று அடுக்குகளிலிருந்து வருகின்றன, மூன்று வெவ்வேறு சட்ட குணங்களுடன், மேலும் அவற்றை ஒன்றாக குழப்புவது இரு திசைகளிலும் தவறாக வழிநடத்துகிறது:

| அடுக்கு | கருவி | சட்ட குணம் | கட்டமைப்பு விளைவு |
|---|---|---|---|
| சட்டம் | D P D P Act §16 | Binding law | பரிமாற்றங்களுக்கான routing மற்றும் configuration; negative list |
| துறை ஒழுங்குமுறையாளர் | R B I payment data directive + Master Direction | regulated entities-க்கு binding | India-only சேமிப்பு; எல்லையில் classification; outsourcing நிர்வாகம் |
| நிர்வாக திட்டம் | IndiaAI Mission | **Binding இல்லை** | build-versus-buy பொருளாதாரம்; நிறுவ ಯಾವುದುவும் இல்லை |

D P D P Act ஒரு negative-list approach எடுக்கிறது: personal data ಅನ್ನು Central Government restricted ನನ್ನறு அறிவித்த நாடுகளைத் தவிர்த்து வெளிநாட்டு பரிமாற்றம் செய்யலாம். அது ஒரு routing property, storage prohibition ಅಲ್ಲ — transfer destinations configuration, hardcoded endpoints ಅಲ್ಲ, மேலும் உங்கள் கட்டமைப்பு ಹಂತத்த பிறகு அந்தப் பட்டியல் மாறக்ಸಹும் ನನ್ನபதால் monitored.

R B I-இன் directive, பணப்பரிவர்த்தனை தரவு ಈியாவில் மட்டுமே சேமிக்கப்பட வேண்டும் ನನ್ನறு கோருகிறது — ஒரு positive localisation requirement, stack-இல் கடுமையான வகை. Data residency ஒரு policy-இல் உள்ள promise ಅಲ್ಲ, topology-இன் property ஆக இருக்க வேண்டும். classification எல்லையில் நடக்க வேண்டும், எனவே field சேமிக்கப்படுவதற்கு அல்லது forward செய்யப்படுவதற்கு முன் வகைப்படுத்தப்படுகிறது. மேலும் third-party processors scope-இல் ಇವೆ: பணப்பரிவர்த்தனை தரவைச் செயல்படுத்தும் offshore analytics service ஒரு நிர்வாக சிக்கல், technical ஒன்று மட்டும் ಅಲ್ಲ.

IndiaAI Mission ஒரு executive scheme, சட்டம் ಅಲ್ಲ. அது private entities-க்கு ಯಾವ சட்ட கடமையும் ರಚಿಸಲುாது. அதை compliance obligation என கருதுவது பொதுவான பிழை. ஒரு dated operational figure ಅನ್ನು தற்போதையதாக காட்ட வேண்டாம் — தேதியைக் கூறுங்கள் அல்லது எண்ணைக் கூறாதீர்கள். மேலும் ஒவ்வொரு risk assessment-இலும் scheme ಅನ್ನು statute-இலிருந்து வேறுபடுத்துங்கள்.

மேலிருந்து கீழ் படிக்கும்போது, ಆ அட்டவணைதான் துவக்கத்தின் procurement ಪ್ರಶ್ನೆக்கான பதில், மேலும் அதனால் ஒரு integration designer-க்கு ಈியாவில் protocol போலவே classification scheme தேவை.

### முக்கியமானது

> **ஒவ்வொரு integration எல்லையையும் கேளுங்கள்: ಯಾವ தரவு ಅದನ್ನುக் கடக்கிறது, யாருடைய consent அதை அனுமதிக்கிறது, அது எங்கு தங்குகிறது?**

மூன்று ಪ್ರಶ್ನೆகள், ಆ மூன்றிற்கும் பதிலளிக்க முடியாத ಯಾವ integration-உம் ஒரு regulated environment-இல் ஒரு organisational boundary ಅನ್ನು கடக்க தயாராக இல்லை — அது சோதனையில் எவ்வளவு சிறப்பாக செயல்படுகிறது ಎನ್ನುವುದನ್ನುப் பொருட்படுத்தாமல்.

### ಮುಕ್ತಾಯ — Lesson 2-க்கு முன் யோசிக்க

மூன்று ಪ್ರಶ್ನೆகள்:

1. ஒவ்வொரு integration-ம் எடுக்கும் ನಾನುகு ಮುಕ್ತಾಯகளைப் பெயரிடுங்கள். எது கிட்டத்தட்ட ಯಾವಾಗம் எழுதப்படுவதில்லை?
2. asynchronous messaging-இன் ನಾನುகு செலவுகள் ಏನು, eventual consistency ಅನ್ನು ஏன் ஒரு பரிமாற்றம் ನನ್ನறு கூறுகிறோம், குறையல்ல?
3. ನಾನುகாவது முடிவு — ವೈಫಲ್ಯயின் உரிமையாளர் — ஏன் incidents-களை ರಚಿಸಲುுகிறது?

Lesson 2 — Reliability and Contracts — முன்: நீங்கள் ஒரு pattern ಅನ್ನು தேர்ந்தெடுத்து jurisdiction ಅನ್ನು வரைந்துள்ளீர்கள். அடுத்தது, counterparty unavailable, contract warning இல்லாமல் மாறும்போது, மேலும் organizational boundary முழுவதும் ஒரு retry obligation ஆக உருவாகும்போது ಏನು நடக்கிறது.

---

## மாற்று 1: உவமை

> **தூண்டுதல்:** "pattern ನನ್ನறால் ಏನು? protocol உடன் அது எப்படி வேறுபடுகிறது? தொழில்நுட்பத்தைத் தேர்ந்தெடுப்பதிலிருந்து அது எப்படி வேறுபடுகிறது?"
> **நோக்கம்:** ஒரு plumbing உவமை மூலம் integration pattern மற்றும் protocol வேறுபாட்டை விளக்குதல்.
> **காலம்:** ~2 நிமிடம்

இதை இப்படி யோசித்துப் பாருங்கள். pattern ನನ್ನபது plumbing-இன் வடிவம் — குழாய்கள் எங்கு செல்கின்றன, தண்ணீர் ಯಾವ திசையில் பாய்கிறது, அது ஒரு வழி குழாயா அல்லது shared tank ஆ. protocol ನನ್ನபது குழாய்கள் செய்யப்பட்ட பொருள் — செம்பு, PVC, எஃகு.

நீங்கள் பொருளை மாற்றி, வடிவத்தை மாற்றாமல் இருக்கலாம். செம்பு குழாய்களும் PVC குழாய்களும் ஒரே திசையில் ஒரே விகிதத்தில் தண்ணீரை சுமந்து செல்ல முடியும். ஆனால் நடுவில் ஒரு tank தேவை என முடிவு செய்தால் — supply ಅನ್ನು demand-இலிருந்து decouple ಮಾಡಲು — அது பொருளை மாற்றுவது பற்றியது ಅಲ್ಲ, வேறு ஒரு அமைப்பு பற்றியது. நீங்கள் ಯಾವ குழாய் வாங்க வேண்டும் ನನ್ನறு விவரிப்ಉತ್ತರலை; வேறு ஒரு கட்டமைப்பை விவரிக்கிறீர்கள்.

நடைமுறையில் ಈ வேறுபாடு ஏன் முக்கியம் ನನ್ನறு பாருங்கள். producer மற்றும் consumer இடையே ஒரு queue உள்ள ஒரு அமைப்பை நீங்கள் வடிவமைக்கிறீர்கள் ನನ್ನறு வைத்துக்கொள்வோம் — ஒரு asynchronous வடிவம். ஐந்து ஆண்டுகளுக்குப் பிறகு, உங்கள் messaging vendor வணிகத்தை நிறுத்துகிறது. நீங்கள் கட்டமைப்பை கிழிக்கவில்லை; பொருளை swap செய்கிறீர்கள். queue வேறு ஒரு தயாரிப்பாக, அல்லது ஒரு database table ಆಗಿ, அல்லது ஒரு webhook ಆಗಿ மாறுகிறது. வடிவம் — pattern — மாறவில்லை, ஏனெனில் அது ஒருபோதும் vendor-ஐப் பற்றியது ಅಲ್ಲ.

இப்போது, நீங்கள் ஒரு குறிப்பிட்ட protocol — REST over H T T P என வைத்துக்கொள்வோம் — ஐ அடிப்படையாகக் கொண்டு அமைப்பை வடிவமைத்து, அதை "the architecture" என நினைத்தால் ಏನು நடக்கும். protocol மாறும்போது, நீங்கள் architecture ಅನ್ನು மாற்றுவது போல் உணர்கிறீர்கள், ஏனெனில் இரண்டு யோசனைகளையும் பிரிக்கவில்லை. ಅದುவே சிக்கல்: இன்றைய syntax ಅನ್ನು ಹಂತயான முடிவாக கருதுதல்.

எனவே விதி: முதலில் வடிவத்தை முடிவு ಮಾಡಲುுங்கள், protocol ಅನ್ನು மாற்றக்ಸಹிய ஒரு விவரமாக விடுங்கள். pattern அதன் vendor ಅನ್ನು விட நீண்ட காலம் வாழும். protocol அப்படி ಅಲ್ಲ.

---

## மாற்று 2: உதாரணங்கள்

> **தூண்டுதல்:** "asynchronous messaging தவறான தேர்வாக இருந்த ஒரு ನೈಜ உதாரணத்தைக் காட்ட முடியுமா?"
> **நோக்கம்:** production ವ್ಯವಸ್ಥೆகளில் integration-pattern தேர்வு ಸರಿயாகவும் தவறாகவும் நடப்பதற்கான உறுதியான உதாரணங்கள்.
> **காலம்:** ~2 நிமிடம்

இங்கு மூன்று உதாரணங்கள் — இரண்டு ವೈಫಲ್ಯகள், ஒரு வெற்றி.

**உதாரணம் 1: function ಅಲ್ಲாத payment.** ஒரு fintech நிறுவனம் UPI payment ಅನ್ನು synchronous call ஆக மாதிரியாக்கியது: `pay()` success அல்லது failure திரும்பத் தருகிறது. சோதனையில் அது வேலை செய்தது, ஏனெனில் சோதனை ಯಾವಾಗம் உடனடியாக success திரும்பத் தந்தது. production-இல், payer-இன் வங்கி சில நேரங்களில் payment ಅನ್ನು authorise செய்தது, ஆனால் response தொலைந்தது, மேலும் நிறுவனத்தின் அமைப்பு "failure" எனப் பதிவு செய்தது, ஆனால் customer-இன் வங்கி "success" எனப் பதிவு செய்தது. முரண்பாடு மூன்று நாட்களுக்குப் பிறகு reconciliation-இல், ஒரு வாடிக்கையாளர் double charge-ஐப் பற்றிய புகாராக வெளிப்பட்டது. ಸರಿசெய்வது payment ಅನ್ನು பதில் தரும் function என மாதிரியாக்குவதை நிறுத்துவதாகும். payment ನನ್ನபது intent, pending state, மற்றும் அதை resolve ಮಾಡಲುும் callback. பாடம்: multi-party settlement ஒருபோதும் request-response ಅಲ್ಲ, மேலே உள்ள protocol எப்படி இருந்தாலும்.

**உதாரணம் 2: atomic ಅಲ್ಲாத outbox.** ஒரு retail நிறுவனம் ஒரு order ಅನ್ನು database-க்கு எழுதி queue-க்கு event publish செய்தது — இரண்டு தனி செயல்பாடுகள், outbox இல்லை. ஒரு weekend outage-இன் போது, write ಯಶಸ್ಸುயடைந்தது, ஆனால் publish ವೈಫಲ್ಯயுற்றது. அமைப்பு மீண்ட பிறகு, order இருந்தது, ஆனால் downstream அமைப்பு ಯಾವುದುவும் அறிந்துகொள்ளவில்லை. ஒரு வாடிக்கையாளர் ஒருபோதும் வந்திராத delivery-க்காக மூன்று வாரங்கள் காத்திருந்தார். நிறுவனத்தின் ಸರಿசெய்வது outbox pattern: state change-உடன் ஒரே transaction-இல் event ಅನ್ನು outbox table-க்கு எழுதவும், transaction commits செய்த பிறகு relay செய்யவும். இரண்டும் நடக்கும் அல்லது ಯಾವುದುவும் நடக்காது. பாடம்: "event அனுப்பப்பட்டது" ನನ್ನபது "record சேமிக்கப்பட்டது" போல reliable ஆக இருக்க வேண்டும், அதற்கு ஒரு transaction தேவை, இரண்டு ಅಲ್ಲ.

**உதாரணம் 3: checkbox ஆக இருந்த consent.** ஒரு lending platform, Account Aggregator framework வழியாக customer-இன் bank statements ಅನ್ನು எடுக்க வேண்டும். முதல் பதிப்பு, அழைப்புக்கு முன் அமைப்பில் customer-இன் consent ಅನ್ನು checked செய்தது — ஒரு caller-side `if`. platform-இன் security review அதை flag செய்தது: வேறு ಯಾವ code path-ம் ಆ `if`-ஐ மறந்தால், provider valid consent இல்லாமல் தரவை செருகும். ಸರಿசெய்வது enforcement ಅನ್ನು provider-க்கு மாற்றியது, இது valid, unexpired, unrevoked, scoped consent reference இணைக்கப்பட்டிருந்தால் மட்டுமே சேவை ಮಾಡಲುும். பாடம்: consent ஒரு form-இல் உள்ள checkbox ಅಲ್ಲ, request-இன் structurally enforced parameter — மேலும் provider, caller ಅಲ್ಲ, அதை செயல்படுத்த வேண்டும்.

மூன்றிலும் உள்ள pattern: ಹಂತயான முடிவு வடிவம், syntax ಅಲ್ಲ. நீங்கள் swap செய்யக்ಸಹிய ஒரு protocol; ஒருமுறை reason செய்து அது ಹಂತத்திருக்கும் ஒரு pattern.

---

## ವರ್ಗப் புள்ளிகளின் சுருக்கம்

| # | தூண்டுதல் உரை | முதன்மை உரையில் இருப்பிடம் | மாற்று |
|---|---|---|---|
| 1 | "pattern ನನ್ನறால் ಏನು? protocol உடன் அது எப்படி வேறுபடுகிறது? தொழில்நுட்பத்தைத் தேர்ந்தெடுப்பதிலிருந்து அது எப்படி வேறுபடுகிறது?" | துவக்கத்திற்குப் பிறகு — "வடிவம் ನನ್ನபது protocol ಅಲ್ಲ" க்கு முன் | மாற்று 1: உவமை |
| 2 | "asynchronous messaging தவறான தேர்வாக இருந்த ஒரு ನೈಜ உதாரணத்தைக் காட்ட முடியுமா?" | "பெயரிடப்பட வேண்டிய வடிவங்கள்" க்குப் பிறகு — "Contract-first" க்கு முன் | மாற்று 2: உதாரணங்கள் |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | ஆரம்ப வரைவு — adapted format: MAIN + Analogy + Examples | Arena Agent |
