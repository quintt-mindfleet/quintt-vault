---
title: FDE-F3.1.3 — அடையாளம் மற்றும் அனுமதி — விரிவுரை உரை (தமிழ்) (Malayalam)
lesson_id: FDE-F3.1.3
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 3
language: ml
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 6, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.1.3_Identity-and-Authorization.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)
---


# விரிவுரை உரை — F D E-F3.1.3: அடையாளம் மற்றும் அனுமதி (Malayalam)

> **ഈ உரை എന്ത് செய்கிறது:** F D E பாடத்திட்டம், Strand F3, Unit 6, Lesson 3 — அடையாளம் மற்றும் அனுமதி എൻ്റെபதை கற்பிக்கும் குரல் ஆசிரியர். ஒருவருக்கு ஒருவர் உரையாடும் பாணி. விளக்கம், தொடர்பு, குறியீட்டு உதாரணங்கள் மூலம் ഈ உள்ளடக்கத்தை உண்மையாக உணர வைக்கிறது.
>
> **பயன்படுத்தும் முறை:** முதன்மை உரையே பிரதான கற்பித்தல். மாற்று உரைகள், ஒரு மாணவர் வேறு கோணம் தேவைப்படும்போது தூண்டுதல் புள்ளிகளில் செயல்படுத்தப்படும். குறியீட்டு உதாரணங்கள் அனைத்து மொழிகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## முதன்மை உரை

### துவக்கம் — மிகவும் விரைவாக இயங்கிய சோதனை

ஒரு invoice-നെ fetch ചെയ്യാൻும் endpoint ഇതിനെச் செய்கிறது:

> *(ഓഡിയോ വിവരണം)*: മൾട്ടി-ടെനന്റ് സുരക്ഷയിൽ: ടെനന്റ് ഐ ഡി ക്ലയന്റ് ഇൻപുട്ടിൽ നിന്ന് വിശ്വസിക്കാതെ ടോക്കണിൽ നിന്ന് പരിശോധിച്ച് ഡാറ്റാബേസ് ക്വറിയിൽ ബൈൻഡ് ചെയ്യുന്നു.


இது உலகில் மிகவும் பொதுவான authorization code வடிவம், மேலும் திறமையானவர்களால் எழுதப்பட்டது. இதில் ഞാൻகு வெவ்வேறு குறைபாடுகளும் ഉണ്ട്, அவை ഏത്வும் review-இல் bug போல் தெரியாது.

முதலில், record permission தீர்மானிக்கப்படுவதற்கு முன்பே read செய்யப்படுகிறது. comparison இயங்கும் நேரத்தில், record process-இன் memory-இல் உள்ளது. முன்பு நிறுவப்பட்ட விதி: validate, பின்னர் authorise, பின்னர் act. முதலில் read செய்வது എൻ്റെபது, வேறு tenant-இன் தரவு loaded செய்யப்பட்ட ஒரு code path உள்ளது, மேலும் அந்தப் பாதையில் பின்னர் உள்ள ஒவ்வொரு குறைபாடும் ஒரு leak.

இரண்டாவது, error இரண்டு வெவ்வேறு ഘട്ടംமைகளை வேறுபடுத்துகிறது. "உள்ளது, ஆனால் உங்களுடையது അല്ല" എൻ്റെபதற்கு `403 Forbidden` மற்றும் "இல்லை" എൻ്റെபதற்கு `404 Not Found` ஒன்றாக ஒரு existence oracle உருவாகிறது. அவற்றை வேறுபடுத்த முடியும் ஒரு attacker, ഏത് invoice IDs உண்மையானவை എൻ്റെபதை enumerating செய்யலாம்.

மூன்றாவது, check ஒரு function-இல் உள்ள ஒரு அறிக்கை. invoices-നെ query ചെയ്യാൻும் ഏത്வும் ഈ வரியை மறந்தால் அது breach. ஒவ்வொரு call site-இலும் நினைவில் கொள்ள வேண்டிய authorization, ஒரு இடத்தில் இறுதியில் மறக்கப்படும் authorization ஆகும்.

ഞാൻகாவது, மிகவும் தெரியாதது — query-இல் tenant predicate இல்லை. ശരിயான ശരിசெய்வது fetch-ലേക്ക്ப் பிறகு ஒரு சிறந்த `if` അല്ല. வேறு tenant-இன் row-നെ ஒருபோதும் return ചെയ്യാൻாத ஒரு query, database மறுக்கிறது എൻ്റെபதால்.

ആ ഞാൻகாவது புள்ளிதான் chapter.

[BRANCH: "authentication மற்றும் authorization வித்தியாசம் എന്ത്? அவற்றை ஒன்றுக்கொன்று மாற்றாகப் பயன்படுத்துவதை நான் தொடர்ந்து கேட்கிறேன்."]
→ மாற்று 1: உவமை

### Authentication ஒரு கூற்று, Authorization ஒரு ഉപസംഹാരം

இரண்டு ചോദ്യംகள், தனித்தனியாக வைக்கப்படுகின்றன:

| கேட்கப்பட்ட கேள்வி | எதனால் பதிலளிக்கப்படுகிறது | தோல்வி அர்த்தம் |
|---|---|---|
| இவர் யார்? | Authentication — credentials, token, certificate | நீங்கள் unknown entity-உடன் பேசுகிறீர்கள் |
| இவர் എന്ത് செய்யலாம்? | Authorization — subject, action, resource மீதான policy | அறியப்பட்ட entity அது செய்யக்പോലുംாததைச் செய்தது |

token இரண்டையும் சுமப்பதால் அவை வழக்கமாக ஒன்றாக குழப்பப்படுகின்றன. ஒரு JWT, *who*-இன் signed assertion மற்றும் permissions போல் *தோன்றும்* claims ஆகியவற்றை உங்களுக்கு தருகிறது. ആ claims-നെ authorization decision என கருதுவது ஒரு specific consequence உடன் category error: **token-இல் உள்ள claim, token minted செய்யப்பட்ட போது செய்யப்பட்ட ஒரு அறிக்கை; decision എൻ്റെபது உங்கள் முன் உள்ள request பற்றிய ஒரு மதிப்பீடு.**

ஒரு மணி நேரத்திற்கு முன்பு minted செய்யப்பட்ட token `role: admin` എൻ്റെறு சொல்கிறது, subject ஒரு மணி நேரத்திற்கு முன்பு admin എൻ്റെறு சொல்கிறது. இப்போது ഈ record-നെ delete ചെയ്യാൻ வேண்டுமா — இது வேறு tenant-ஐச் சேர்ந்தது, legal hold-இன் கீழ் உள்ளது — அது token-இல் இல்லை.

> **Token എൻ്റെபது கடந்த காலத்தைப் பற்றிய சான்று. Authorization എൻ്റെபது நிகழ்காலத்தைப் பற்றிய முடிவு.**

மூன்று models ഉണ്ട്, ஒவ்வொன்றும் வெவ்வேறு வேலைக்கு:

| Model | எதன் மீது முடிவு செய்கிறது | வலிமை | பலவீனம் |
|---|---|---|---|
| **RBAC** — role-based | subject-இன் role | எளிமை, auditable, புரிந்துகொள்ள முடியும் | coarse; exceptions சேரும்போது role explosion |
| **ABAC** — attribute-based | subject, resource, action, context-இன் attributes | fine-grained; real policy வெளிப்படுத்துகிறது | விவாதிக்க கடினம்; policy code ஆகிறது |
| **ReBAC** — relationship-based | resource-க்கு subject-இன் relationship | hierarchies மற்றும் sharing-க்கு இயற்கையானது | consistent ஆக இருக்க relationship store தேவை |

நடைமுறை ഘട്ടംப்பாடு: coarse gate-க்கு RBAC, fine-க்கு ABAC அல்லது relationship checks. role "ഈ நபர் invoices படிக்கலாம்" എൻ്റെறு சொல்கிறது; attribute comparison "மேலும் தங்கள் சொந்த distributor-ஐச் சேர்ந்த, open period-இல், approved network-இலிருந்து invoices மட்டும்" എൻ്റെறு சொல்கிறது. ഈ வேறுபாடு tenancy-இல் மிகவும் முக்கியமானது, coarse பதில் എപ്പോൾம் yes, fine பதில் அனைத்தையும் முடிவு செய்கிறது.

### ഉപസംഹാരം எங்கு இருக்க வேண்டும்

மூன்று placements, reliability-இன் அதிகரிக்கும் வரிசையில்:

| Placement | எதனால் செயல்படுத்தப்படுகிறது | எதனால் வெல்லப்படுகிறது |
|---|---|---|
| ஒவ்வொரு call site-இலும் application code | Discipline | ஒரு மறந்த check, ஒரு புதிய endpoint |
| Shared middleware அல்லது policy layer | ஒரு ஒற்றை implementation | layer-ஐத் தவிர்க்கும் ഏത് பாதையும் — job, script, replica |
| Data store | Database engine | store வழியாகச் செல்லும் ഏത്வும் இல்லை |

மூன்றாவது എപ്പോൾம் கிடைக்காது; அது பயன்படுத்தப்படுவதை விட அதிக முறை கிடைக்கிறது. store செயல்படுத்த முடிந்தால், store ചെയ്യാൻ வேண்டும், ஏனெனில் store ஒவ்வொரு read மற்றும் write வழியாகச் செல்லும் கடைசி விஷயம்.

மூன்று layers of check എൻ്റെபது paranoia അല്ല; அது ஒவ்வொரு layer-உம் வித்தியாசமாக പരാജയംயுறும் എൻ്റെபதை அங்கீகரிப்பது:

| Layer | எதைப் பிடிக்கிறது | எப்போது പരാജയംயுறுகிறது |
|---|---|---|
| Edge — token validation, gateway | Unauthenticated மற்றும் malformed requests | wrong tenant-க்கான valid token |
| Application — policy check | role இல்லாத subject-இன் requests | check-ஐத் தவிர்க்கும் புதிய பாதை |
| Data — row-level predicate | tenant context இல்லாத ഏത് query | context ஒருபோதும் set செய்யப்படவில்லை |

layers redundant അല്ല. ஒவ்வொன்றும் மற்றவை பிடிக்காத ஒரு வகையைப் பிடிக்கிறது, மேலும் மூன்றாவது code review பிடிக்க முடியாததைப் பிடிக்கிறது: யாரோ അടുത്ത காலாண்டில் சேர்க்கும் endpoint.

### Tenancy: நினைவில் கொள்ளக்പോലുംாத எல்லை

single-tenant அமைப்பில், authorization bug ஒரு வாடிக்கையாளரின் தரவை அவர்களின் சொந்த users-க்கு வெளிப்படுத்துகிறது. multi-tenant அமைப்பில், அது ஒவ்வொரு வாடிக்கையாளரையும் வேறொருவருக்கு வெளிப்படுத்துகிறது. blast radius, உங்களிடம் உள்ள tenants எண்ணிக்கையின் செயல்பாடு, அதாவது **ஆபத்து உங்கள் தயாரிப்பு വിജയംபெறும் போது துல்லியமாக வளர்கிறது** — மேலும் அது சத்தமில்லாமல் வளர்கிறது, குறியீடு மாறவில்லை എൻ്റെபதால்.

ആ அசமச்சீர்தான் tenancy தனி சிகிச்சை பெற வேண்டும் എൻ്റെபதற்கான காரணம்.

### Context established ஆக வேண்டும், passed അല്ല

பொதுவான வடிவமைப்பு `tenant_id`-ஐ payload அல்லது query string-இல் வைக்கிறது, client അതിനെப் பற்றி உண்மையாக இருப்பார் എൻ്റെறு நம்புகிறது:

> *(ഓഡിയോ വിവരണം)*: ഈ പ്രോഗ്രാമിംഗ് കരാറിൽ: ഇൻപുട്ട് പാരാമീറ്ററുകൾ കർശനമായി പരിശോധിക്കുകയും വ്യവസ്ഥകൾ ലംഘിക്കപ്പെടുമ്പോൾ കൃത്യമായ എക്സെപ്ഷൻ റൈസ് ചെയ്യുകയും ചെയ്യുന്നു.


அது ஒரு client-controlled authorization boundary, அதற்கு வேறு அர்த்தம் എൻ്റെனவென்றால் எல்லை இல்லை. ശരിயான வடிவம், verified token-இலிருந்து tenant-നെ server-இல் establish செய்கிறது, மேலும் client எதையும் set ചെയ്യാൻ முடியாது:

> *(ഓഡിയോ വിവരണം)*: ഈ പ്രോഗ്രാമിംഗ് കരാറിൽ: ഇൻപുട്ട് പാരാമീറ്ററുകൾ കർശനമായി പരിശോധിക്കുകയും വ്യവസ്ഥകൾ ലംഘിക്കപ്പെടുമ്പോൾ കൃത്യമായ എക്സെപ്ഷൻ റൈസ് ചെയ്യുകയും ചെയ്യുന്നു.


platform-இன் ഈ விதியின் பதிப்பு blunt ആയി உள்ளது, மனப்பாடம் ചെയ്യാൻ வேண்டியது: **tenant assignment server-side, client-supplied tenant identifiers ignored.** Ignored, validated അല്ല — ஏனெனில் client-இன் சொந்த tenancy பற்றிய claim-നെ validate செய்வது, claim-നെ input ஆக விடுகிறது.

row-level security, tenancy predicate-നെ query க்கு முன்பாக table-க்கு இணைக்கிறது:

> *(ഓഡിയോ വിവരണം)*: ഡാറ്റാബേസ് തലത്തിൽ റോ-ലെവൽ സെക്യൂരിറ്റി: ടെനന്റ് ഐസൊലേഷൻ പോളിസി നിലവിലെ ടെനന്റിന്റെ ഡാറ്റ മാത്രം ലോഡ് ചെയ്യാൻ അനുവദിക്കുന്നു.


`invoices`-க்கு எதிரான ஒவ்வொரு query-உம் — application, report, connection role-നെ பகிரும் ad-hoc script ஆகியவற்றிலிருந்து — database-ஆல் filter செய்யப்படுகிறது. மறக்க ஒரு code path இல்லை, ஏனெனில் engine-ஐத் தவிர்க்கும் பாதை இல்லை.

setup செலவை இது மதிப்புடையதாக்கும் மூன்று பண்புகள். இது **fail-closed** — missing tenant context no rows தர வேண்டும், அனைத்து rows അല്ല. இது நீங்கள் எழுதாத பாதைகளை உள்ளடக்குகிறது — migration scripts, analytics jobs, future services boundary-നെ அறியாமலேயே inherit ചെയ്യുന്നു. மேலும் இது ஒரு schema artefact ஆக auditable — "tenancy policy-നെ எனக்குக் காட்டு" എൻ്റെபது handlers முழுவதும் grep செய்வதை விட ஒரு file-നെ பதிலாகக் கொண்ட கேள்வி.

இரண்டு வரம்புகளை கூற வேண்டும். row-level security database-க்கு applies ஆகிறது, எனவே database-നെ விட்டுச் செல்லும் ഏത്வும் — export, cache, log, message — boundary-നെ அதனுடன் விட்டுச் செல்கிறது, மேலும் அதற்கென சொந்த control தேவை. மேலும் இது connection role administrative bypass இல்லாமல் இருக்க நம்பியுள்ளது, ஏனெனில் superuser role policies-നെ முழுமையாக ignore செய்கிறது.

### Audit എൻ്റെபது control-இன் ஒரு பகுதி

Authorization decisions recorded ஆக வேண்டும், மேலும் தேவையான record narrow ஆகும்: subject, action மற்றும் resource, decision, evaluated policy அல்லது rule, tenant context. record இல்லாத denial, யாரும் investigate ചെയ്യാൻ முடியாத ஒரு event. record இல்லாத allowance, யாரும் attribution ചെയ്യാൻ முடியாத ஒரு action. இரண்டும் எழுத மலிவானவை, பின்னர் மீண்டும் സൃഷ്ടിക്കാൻ விலையுயர்ந்தவை.

### Application code-இல் Authorization എൻ്റെபது suggestion ஏன்

Application-level authorization ஒரு convention, மேலும் conventions நீடிக்கும், ஒவ்வொரு call site-இலும் ஒவ்வொரு author-உம் நினைவில் கொள்ளும் வரை — എൻ്റെறென்றும், deadline-இன் கீழ், கடந்த மாதம் சேர்ந்த ஒருவர் எழுதிய குறியீட்டில் உட்பட. அது developers-ஐப் பற்றிய விமர்சனம் അല്ല. mechanism-இன் பண்புகளைப் பற்றிய ஒரு கவனிப்பு: uniformly applied ஆகுவதைச் சார்ந்து ശരിயாக இருக்கும் ஒரு control, probabilistically പരാജയംயுறும் control, மேலும் probability codebase அளவுடன் compound ஆகிறது.

remedy அதிக discipline അല്ല. அது control-നെ forgetting சாத்தியமற்ற ஒரு layer-க்கு நகர்த்துவது:

| Control | எதைச் சார்ந்தது | പരാജയംயுறும் |
|---|---|---|
| "filter ചെയ്യാൻ நினைவில் கொள்" എൻ്റെற ஒரு comment | read செய்யப்படுவது | உடனடியாக |
| அனைவரும் அழைக்க வேண்டிய shared helper | எல்லா இடங்களிலும் அழைக்கப்படுவது | ஒரு பாதை அதை அழைக்காதபோது |
| ஒவ்வொரு route-இலும் middleware | route அதன் வழியாக registered ஆகுவது | jobs, scripts, replicas |
| Database policy | ഏത്வும் — அது engine | privilege-ஆல் bypass செய்யப்பட்டால் மட்டும் |

progression "remembered"-இலிருந்து "structural"-க்கு, மேலும் ஒவ்வொரு படியும் இருக்கக்പോലുംிய defects வகையில் യഥാർത്ഥ குறைப்பு.

மூன்று நேர்மையான வரம்புகள், completeness கோரும் security chapter അല്ല എൻ്റെபதால். store-നെ விட்டுச் செல்லும் தரவை இது பாதுகாக்காது — exports, caches, logs, message payloads, backups அனைத்தும் boundary-നെ கடக்கின்றன, ஒவ்வொன்றிற்கும் சொந்த control தேவை. இது policy முடிவு ചെയ്യാൻாது — perfectly enforced மற்றும் தவறாக எழுதப்பட்ட ஒரு policy, perfectly enforced தவறான பதில். மேலும் இது human path-നെ உள்ளடக்காது — support tooling, administrative consoles, direct database access, real-world cross-tenant exposure-இன் மிகவும் பொதுவான ஆதாரங்கள், அவற்றில் ഏത്வும் application code path അല്ല.

ആ மூன்றாவது வரம்பு பெரும்பாலான பாதுகாப்பு உரையாடல்களை நேர்மையாக முடிக்கிறது. நீங்கள் கட்டிய அமைப்பு, அதன் least-audited human access போல private ஆகும்.

[BRANCH: "cross-tenant data leak-இன் ஒரு യഥാർത്ഥ உதாரணத்தைக் காட்ட முடியுமா?"]
→ மாற்று 2: உதாரணங்கள்

### முக்கியமானது

> **Tenancy boundary நீங்கள் ചെയ്യാൻும் check അല്ല. அது தரவை read ചെയ്യാൻ முடியாத ஒரு இடம்.**

ഈ chapter-இல் உள்ள மற்ற அனைத்தும் ആ வாக்கியத்தின் சுற்றுச்சூழல். `if` statement, middleware, audit record — ஒவ்வொன்றும் பயனுள்ளது, மேலும் ஒவ்வொன்றும் table-க்கு எதிராக ஒவ்வொரு query-ஐயும் engine apply ചെയ്യാൻும் predicate விட பலவீனமானது.

மேலும் ഏത് audit-இலும் carry ചെയ്യാൻ வேண்டிய corollary: boundary structural ஆனவுடன், சுவாரஸ்யமான கேள்வி "குறியீடு ശരിயானதா" എൻ്റെபதல்ல, "boundary-നെ சுற்றி செல்லும் credential-നെ யார் வைத்திருக்கிறார்கள்" എൻ്റെபதாக மாறுகிறது.

### ഉപസംഹാരം — Unit 7-க்கு முன் யோசிக்க

மூன்று ചോദ്യംகள்:

1. fetch-then-compare pattern-இல் உள்ள ഞാൻகு defects-ஐப் பெயரிடுங்கள். எது code review-இல் தெரியாதது?
2. cross-tenant resource-க்கு `403` അല്ല `404` திரும்பத் தருவது ஏன் முக்கியம்?
3. validated tenant identifier மற்றும் ignored tenant identifier-க்கு இடையிலான வேறுபாடு എന്ത്?

Unit 7 — Boundaries and Deployment Shape — முன்: இப்போது யார் integration-നെ invoke செய்யலாம், boundary எங்குள்ளது എൻ്റെறு உங்களுக்குத் தெரியும். അടുത്തு, ഈ ഉപസംഹാരംகள் குறியீட்டின் பண்புகளாக இருப்பதை விட, யாரோ operate ചെയ്യാൻ வேண்டிய topology-இன் பண்புகளாக மாறுகின்றன — எது separate ஆக இருக்க வேண்டும், ഏത് region-இல் ஒவ்வொரு பகுதியும் தங்குகிறது.

---

## மாற்று 1: உவமை

> **தூண்டுதல்:** "authentication மற்றும் authorization வித்தியாசம் എന്ത്? அவற்றை ஒன்றுக்கொன்று மாற்றாகப் பயன்படுத்துவதை நான் தொடர்ந்து கேட்கிறேன்."
> **நோக்கம்:** building-access உவமை மூலம் authentication மற்றும் authorization வேறுபாட்டை விளக்குதல்.
> **காலம்:** ~2 நிமிடம்

இதை இப்படி யோசித்துப் பாருங்கள். நீங்கள் ஒரு secure office building-க்கு வருகிறீர்கள். front desk-இல், நீங்கள் ஒரு government-issued ID-നെ காட்டுகிறீர்கள். guard ശരിபார்க்கிறது, valid എൻ്റെறு பார்க்கிறது, lobby-നെ அனுமதிக்கிறது. அது authentication — நீங்கள் யார் എൻ്റെபதை நிறுவுதல்.

இப்போது நீங்கள் "Finance Records" എൻ്റെறு அடையாளம் காணப்பட்ட கதவிற்கு நடக்கிறீர்கள். உங்களிடம் valid ID உள்ளது, அதனால் authentication வழியாகிவிட்டீர்கள். ஆனால் கதவில் keycard reader உள்ளது, மேலும் உங்கள் badge Engineering floor-க்கு மட்டுமே access grant செய்கிறது. reader சிவப்பு ஒலி எழுப்புகிறது. நீங்கள் authenticated — building-க்கு நீங்கள் யார் എൻ്റെறு தெரியும் — ஆனால் ഈ அறைக்குள் நுழைய authorised இல்லை. அது authorization — அறியப்பட்ட நபர் എന്ത് செய்யலாம் എൻ്റെபதை முடிவு செய்தல்.

குழப்பம் வரும் இடம் ഇത്தான். பல സംവിധാനംகள் உங்களுக்கு ஒரு ஒற்றை card தருகின்றன, அது உங்கள் அடையாளத்தை நிரூபித்து உங்கள் permitted floors-നെ encode செய்கிறது. ஒரு artefact இரண்டு வேலைகளையும் செய்வதால், மக்கள் இரண்டு ചോദ്യംகளையும் ஒன்றாக collapse செய்கிறார்கள். ஆனால் அவை உண்மையில் வெவ்வேறு ചോദ്യംகள், வெவ்வேறு நேரங்களில் பதிலளிக்கப்படுகின்றன, வெவ்வேறு தோல்வி ഘട്ടംகளைக் கொண்டுள்ளன.

card அடையாளத்தை *issued செய்யப்பட்டபோது* நிரூபிக்கிறது. Authorization എൻ്റെபது *இப்போது, ഈ கதவு* பற்றிய முடிவு. உங்கள் card "Engineering" എൻ്റെறு கூறி கடந்த ஆண்டு issued செய்யப்பட்டது എൻ്റെறு வைத்துக்கொள்வோம். அது நீங்கள் கடந்த ஆண்டு Engineering ஊழியராக இருந்தீர்கள் എൻ്റെபதற்கான valid சான்று. இன்று Finance கதவுக்குள் நுழைய வேண்டுமா — merger பிறகு இப்போது வேறு நிறுவனத்தைச் சேர்ந்தது — அது card-இல் இல்லை. card கடந்த காலத்தைப் பற்றிய சான்று. கதவு reader நிகழ்காலத்தைப் பற்றிய முடிவை எடுக்கிறது.

அதனால் `role: admin` എൻ്റെறு கூறும் token, authorization decision അല്ല. token subject admin ஆக இருந்தபோது minted செய்யப்பட்டது. அவர்கள் *ഈ* record-നെ delete செய்யலாமா — இப்போது வேறு tenant-ஐச் சேர்ந்தது, legal hold-இன் கீழ் உள்ளது — அது தனி மதிப்பீடு, இப்போது, സംവിധാനംக்கு முன் உள்ள resource எதிராக செய்யப்படுகிறது. Authentication "யார் கேட்கிறார்கள்" എൻ്റെறு பதிலளிக்கிறது. Authorization "ഈ குறிப்பிட்ட நபர் ഈ குறிப்பிட்ட விஷயத்தை, ഈ குறிப்பிட்ட resource-க்கு, இப்போது செய்யலாமா" എൻ്റെறு பதிலளிக்கிறது.

---

## மாற்று 2: உதாரணங்கள்

> **தூண்டுதல்:** "cross-tenant data leak-இன் ஒரு യഥാർത്ഥ உதாரணத்தைக் காட்ட முடியுமா?"
> **நோக்கம்:** production സംവിധാനംகளில் cross-tenant authorization failures-க்கான உறுதியான உதாரணங்கள்.
> **காலம்:** ~2 நிமிடம்

இங்கு மூன்று യഥാർത്ഥ cross-tenant failures, மற்றும் ஒவ்வொன்றும் എന്ത് கற்பிக்கிறது.

**உதாரணம் 1: enumerable invoice IDs.** ஒரு billing platform, வாடிக்கையாளர் வேறு tenant-இன் invoice-നെ request செய்தால் `403 Forbidden` திரும்பத் தந்தது, invoice ഇല്ലயென்றால் `404 Not Found`. ஒரு attacker, invoice IDs 10000, 10001, 10002 மற்றும் பலவற்றை முயன்ற ஒரு script எழுதினார். `403` "உள்ளது, உங்களுடையது അല്ല" എൻ്റെறு அர்த்தம்; `404` "இல்லை" എൻ്റെறு அர்த்தம். ஒரு மணி நேரத்திற்குள், attacker thousands of valid invoice IDs ஐ enumerate செய்துவிட்டார். platform-இன் ശരിசெய்வது இரண்டு ഘട്ടംமைகளுக்கும் `404` திரும்பத் தருவது — attacker "உங்களுக்குக் கிடைக்காது" தவிர ഏത്வும் அறியவில்லை. பாடம்: cross-tenant fetch மற்றும் உண்மையில் missing resource ஒரே மாதிரி தோன்ற வேண்டும், ഇല്ലயெனில் வேறுபாடு ஒரு enumeration oracle.

**உதாரணம் 2: மறந்த filter.** ஒரு SaaS analytics platform tenants-നെ ஒவ்வொரு query handler-இலும் filter மூலம் பிரித்தது. ஒவ்வொரு handler-இலும் அதே வரி: `WHERE tenant_id = current_tenant`. ஒரு handler — கடந்த வாரம் சேர்ந்த ஒரு developer சேர்த்த புதிய report — filter மறந்தது. மூன்று மாதங்களுக்கு, ഏത് tenant-உம் report ID-നെ guess செய்து வேறு tenant-இன் report data-നെ பார்க்கலாம். platform-இன் ശരിசெய்வது ஒவ்வொரு handler-ஐயும் மீண்டும் review செய்வது അല്ല. அது tenant predicate-നെ database-இல் row-level security policy ஆக நகர்த்தியது, table-க்கு எதிரான ஒவ்வொரு query-உம் engine-ஆல் filter செய்யப்படும் — nobody reviewed ஒன்று உட்பட. பாடம்: ஒவ்வொரு call site-இலும் நினைவில் கொள்ள வேண்டிய authorization, ஒரு இடத்தில் இறுதியில் மறக்கப்படும்; skip ചെയ്യാൻ முடியும் ஒரு control skip செய்யப்படும்.

**உதாரணம் 3: client-supplied tenant.** ஒரு multi-tenant tool, tenant identifier-നെ request payload-இலிருந்து எடுத்தது: `tenant = request.json["tenant_id"]`. ஒரு வாடிக்கையாளர் தங்கள் tenant ID-നെ வேறு வாடிக்கையாளரின் ID ആയി set செய்தார், அமைப்பு மற்ற வாடிக்கையாளரின் தரவை return செய்தது — ஏனெனில் அது client-இன் claim-നെ நம்பியது. platform-இன் ശരിசெய்வது verified token-இலிருந்து server-இல் tenant-നെ resolve செய்வது, client-supplied tenant identifier எதையும் completely ignore செய்வது. பாடம்: client-இடமிருந்து validate செய்யப்பட்ட tenant identifier, இன்னும் client-controlled boundary; ശരിயான வடிவம் tenancy server-side establish செய்வது, client set ചെയ്യാൻ முடியாத ஒரு ஆதாரத்திலிருந்து.

மூன்றிலும் உள்ள pattern: failure missing check അല്ല. அது தவறான layer-இல் வாழ்ந்த ஒரு control — குறியீட்டில் நினைவில் கொள்ளப்பட்டது, client-இடமிருந்து நம்பத்தகுந்தது, அல்லது response-இல் வேறுபட்டது. ശരിசெய்வது എപ്പോൾம் control-നെ forgetting அல்லது forging ஒரு option അല്ലாத layer-க்கு நகர்த்துவது.

---

## വിഭാഗംப் புள்ளிகளின் சுருக்கம்

| # | தூண்டுதல் உரை | முதன்மை உரையில் இருப்பிடம் | மாற்று |
|---|---|---|---|
| 1 | "authentication மற்றும் authorization வித்தியாசம் എന്ത്? அவற்றை ஒன்றுக்கொன்று மாற்றாகப் பயன்படுத்துவதை நான் தொடர்ந்து கேட்கிறேன்." | துவக்கத்திற்குப் பிறகு — "Authentication ஒரு கூற்று, Authorization ஒரு முடிவு" க்கு முன் | மாற்று 1: உவமை |
| 2 | "cross-tenant data leak-இன் ஒரு യഥാർത്ഥ உதாரணத்தைக் காட்ட முடியுமா?" | "Application code-இல் Authorization എൻ്റെபது suggestion ஏன்" க்குப் பிறகு — "முக்கியமானது" க்கு முன் | மாற்று 2: உதாரணங்கள் |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | ஆரம்ப வரைவு — adapted format: MAIN + Analogy + Examples | Arena Agent |
