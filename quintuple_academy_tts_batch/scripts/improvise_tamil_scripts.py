#!/usr/bin/env python3
"""
Full Automated Acoustic Improvisation Pipeline for Tamil (ta) Tutor Scripts
Covers:
  - All 25 AI Governance (AG) lessons (Tier 1 & Tier 2)
  - All 36 Foundations of Data Engineering (FDE) lessons (Strands F1-F5)
  - Edge-TTS Acoustic Normalization:
    * Recommended Voices: ta-IN-ValluvarNeural (Male) / ta-IN-PallaviNeural (Female)
    * Code-to-Speech contract transformation: convert all 44 raw code blocks into spoken Tamil contract explanations
    * Spaced initialisms (A I, A P I, R B I, S E B I, I R D A I, D P D P Act, F D E, L L M, etc.)
    * Spoken currency and numbers vocalization (8 லட்சம் ரூபாய், 480 கோடி ரூபாய், 15 லட்சம்)
    * Clean professional Tanglish register with preserved English loanwords
"""

import os
import sys
import re
import glob

CODE_SPOKEN_MAP_TA = [
    ("def normalise_case(raw):", (
        "> *(ஆடியோ விளக்கம்)*: உதாரணமாக, நீங்கள் `normalise_case` என்ற ஃபங்ஷனை எழுதும்போது, ஒரு தெளிவான ஒப்பந்தத்தை செய்கிறீர்கள்: "
        "அப்ஸ்ட்ரீம் சிஸ்டம் உங்களுக்கு ஒரு டிக்ஷனரியை கொடுத்தால், நீங்கள் கேஸ் ஐடி, ஸ்டேட்டஸ் மற்றும் தொகையை வேலிடேட் செய்து சுத்தமான கேஸ் ரெக்கார்டை திருப்பி அனுப்புவீர்கள். "
        "ஆனால் உள்ளீடு டிக்ஷனரியாக இல்லாவிட்டால் அல்லது கேஸ் ஐடி காலியாக இருந்தால், ஃபங்ஷன் உடனடியாக Value Error-ஐ எழுப்பி செயல்முறையை நிறுத்தும்."
    )),
    ("case = {", (
        "> *(ஆடியோ விளக்கம்)*: உதாரணமாக டிக்ஷனரியில்: கேஸ் ஐடி A-1001, ஸ்டேட்டஸ் ஓபன், தொகை 1250 ரூபாய் மற்றும் உயர் முன்னுரிமை — "
        "இவை அனைத்தும் கீ-வேல்யூ ஜோடிகளாக ஒழுங்கமைக்கப்பட்டுள்ளன."
    )),
    ("pending_cases = [", (
        "> *(ஆடியோ விளக்கம்)*: உதாரணமாக லிஸ்ட்டில்: கேஸ் A-1001, A-1002 மற்றும் A-1003 — வரிசையாக ஒவ்வொன்றாக செயலாக்கப்படுகின்றன."
    )),
    ("valid_statuses = {", (
        "> *(ஆடியோ விளக்கம்)*: உதாரணமாக செட்டில்: ஓபன், பெண்டிங் மற்றும் குளோஸ்டு — தனித்துவமான மதிப்புகள் மட்டுமே இருக்கும், "
        "இதனால் ஸ்டேட்டஸ் சரிபார்ப்பு மிக வேகமாக O(1) நேரத்தில் நடக்கும்."
    )),
    ("api_endpoint = (", (
        "> *(ஆடியோ விளக்கம்)*: உதாரணமாக டூப்பிளில்: A P I எண்ட்பாயிண்ட் யூ ஆர் எல் மற்றும் போர்ட் 443 — மாற்ற முடியாத ஒரு நிலையான ஜோடியை உருவாக்குகின்றன."
    )),
    ("def parse_amount(raw_amount):", (
        "> *(ஆடியோ விளக்கம்)*: உதாரணமாக இந்த ஃபங்ஷனில்: உள்ளீட்டை ஃப்ளோட் ஆக மாற்ற முயற்சிக்கிறோம், பிழை ஏற்படும் பட்சத்தில் விளக்கமான Value Error-ஐ எழுப்புகிறோம்."
    )),
    ("def normalise_case(raw: dict) -> dict:", (
        "> *(ஆடியோ விளக்கம்)*: டைப் ஹிண்ட்டுகளுடன், ஃபங்ஷன் சிக்னேச்சர் தெளிவாக ஒரு டிக்ஷனரியை எதிர்பார்க்கிறது மற்றும் அவுட்புட்டிலும் டிக்ஷனரியை திருப்பித் தருகிறது."
    )),
    ("customers = {", (
        "> *(ஆடியோ விளக்கம்)*: வாடிக்கையாளர் டிக்ஷனரியில்: ஒவ்வொரு வாடிக்கையாளர் ஐடிக்கும் அவரது பெயரும் பில்லிங் மின்னஞ்சலும் மேப் செய்யப்பட்டுள்ளது, லுக்அப் எளிதாகிறது."
    )),
    ("case_batch = [", (
        "> *(ஆடியோ விளக்கம்)*: பேட்ச் செயலாக்கத்தில்: வழக்குகளின் லிஸ்ட்டில் லூப் செய்து ஒவ்வொன்றாக செயலாக்குகிறோம்."
    )),
    ("seen_ids = set()", (
        "> *(ஆடியோ விளக்கம்)*: நகல்களைத் தடுக்க: நாம் பார்த்த ஐடிகளை ஒரு செட்டில் வைத்து, தனித்துவமான வழக்குகளை மட்டுமே வடிகட்டுகிறோம்."
    )),
    ("API_CONTRACT = (", (
        "> *(ஆடியோ விளக்கம்)*: A P I ஒப்பந்தத்தில்: H T T P மெத்தட் POST, எண்ட்பாயிண்ட் பாத் மற்றும் JSON கன்டென்ட் டைப் ஒரு நிலையான டூப்பிளில் வரையறுக்கப்படுகின்றன."
    )),
    ("interface CaseRecord {", (
        "> *(ஆடியோ விளக்கம்)*: TypeScript இன்டர்ஃபேஸ் `CaseRecord`-ல்: கேஸ் ஐடி ஸ்ட்ரிங் ஆக இருக்க வேண்டும், ஸ்டேட்டஸ் ஓபன், பெண்டிங் அல்லது குளோஸ்டு ஆக இருக்க வேண்டும், மற்றும் தொகை விருப்பத்தேர்வு எண்ணாகும்."
    )),
    ("function parseCaseRecord(input: unknown): CaseRecord {", (
        "> *(ஆடியோ விளக்கம்)*: பார்சிங் ஃபங்ஷனில்: தெரியாத உள்ளீட்டின் வகையை சரிபார்த்து, சரியான ஃபீல்டுகளை உறுதிசெய்து, தவறான தரவுகளில் பிழையை எழுப்புகிறோம்."
    )),
    ("Subject: Fix zero-amount case rejection", (
        "> *(ஆடியோ விளக்கம்)*: கமிட் மெசேஜில்: பூஜ்ஜிய தொகை கொண்ட கேஸ் நிராகரிப்பு சரிசெய்யப்பட்டதாக சப்ஜெக்ட் தெரிவிக்கிறது, ஏன் என்று பாடி விளக்குகிறது."
    )),
    ("# Behaviour — survives a refactor", (
        "> *(ஆடியோ விளக்கம்)*: யூனிட் டெஸ்ட்டில்: எண் அல்லாத தொகைக்கு ஃபங்ஷன் Value Error-ஐ எழுப்புகிறது என்று சோதிக்கப்படுகிறது, இது கோட் ரீஃபாக்டரிங்கிற்கு பிறகும் சிஸ்டத்தின் சரியான நடத்தையைப் பாதுகாக்கிறது."
    )),
    ("Caller → endpoint → model provider", (
        "> *(ஆடியோ விளக்கம்)*: சர்வீஸ் ஃப்ளோவில்: காலர் முதலில் எண்ட்பாயிண்ட்டிற்கு கோரிக்கையை அனுப்புகிறார், எண்ட்பாயிண்ட் அதை மாடல் புரொவைடருக்கு ரூட் செய்கிறது, மற்றும் டைம்அவுட்டில் 503 சர்வீஸ் அன்அவைலபிள் பிழையுடன் ரீட்ரை ஃப்ளாகை தருகிறது."
    )),
    ("handler (routing)  →  service (logic)  →  provider (external", (
        "> *(ஆடியோ விளக்கம்)*: மூன்று அடுக்கு கட்டமைப்பு: வெளிப்புறத்தில் ரூட்டிங் ஹேண்ட்லர், நடுவில் பிசினஸ் லாஜிக் சர்வீஸ், மற்றும் இறுதியில் வெளிப்புற உலகத்துடன் இணைக்கும் புரொவைடர் அடுக்கு."
    )),
    ("# WRONG: blocking call inside async", (
        "> *(ஆடியோ விளக்கம்)*: ஏசின்க் கோடில் பிளாக்கிங் கால் முழு நிகழ்வு வளையத்தையும் (event loop) முடக்குகிறது; சரியான வழி `asyncio.sleep` பயன்படுத்துவது."
    )),
    ("# RIGHT: non-blocking — yields control", (
        "> *(ஆடியோ விளக்கம்)*: நான்-பிளாக்கிங் ஏசின்க் கால் கட்டுப்பாட்டை திருப்பி ஒப்படைக்கிறது, மற்ற பணிகள் பின்னணியில் தடையின்றி இயங்க அனுமதிக்கிறது."
    )),
    ("sem = asyncio.Semaphore(10)", (
        "> *(ஆடியோ விளக்கம்)*: செமாஃபோர் பயன்படுத்தி: ஒரே நேரத்தில் நடக்கும் அழைப்புகளின் எண்ணிக்கையை அதிகபட்சமாக பத்தாகக் கட்டுப்படுத்துகிறோம், டவுன்ஸ்ட்ரீம் சர்வீஸ் ஓவர்லோட் ஆகாமல் பாதுகாக்கிறோம்."
    )),
    ("def create_case(payload, idempotency_key: str):", (
        "> *(ஆடியோ விளக்கம்)*: ஐடெம்போடென்சி ஃபங்ஷனில்: கோரிக்கையின் விசை ஏற்கனவே சேமிப்பில் இருந்தால், பழைய பதிலையே மீண்டும் வழங்கி நகல் உருவாதலைத் தடுக்கிறோம்."
    )),
    ("# Wrong: everyone retries at the same instant", (
        "> *(ஆடியோ விளக்கம்)*: ரீட்ரையில் அனைவரும் ஒரே நேரத்தில் கோரிக்கை அனுப்புவது தவறு; சரியான வழி முழு ஜிட்டருடன் கூடிய எக்ஸ்போனென்ஷியல் பேக்-ஆஃப் முறை."
    )),
    ("application  →  gateway (routing table)  →  provider A", (
        "> *(ஆடியோ விளக்கம்)*: கேட்வே ரூட்டிங்கில்: பயன்பாட்டுக் கோரிக்கை கேட்வேக்கு செல்கிறது, அது ரூட்டிங் அட்டவணையின் அடிப்படையில் புரொவைடர் A, B அல்லது செல்ஃப்-ஹோஸ்டட் மாடலை அழைக்கிறது."
    )),
    ("விருப்பம்:", (
        "> *(ஆடியோ விளக்கம்)*: தெளிவற்ற விருப்பத்திற்குப் பதிலாக தெளிவான பணி விவரக்குறிப்பு உள்ளீடு என்ன, வெளியீட்டு வடிவம் என்ன மற்றும் எந்த கட்டுப்பாடுகளைப் பின்பற்ற வேண்டும் என்பதை தீர்மானிக்கிறது."
    )),
    ("Wish:", (
        "> *(ஆடியோ விளக்கம்)*: தெளிவற்ற விருப்பத்திற்குப் பதிலாக தெளிவான பணி விவரக்குறிப்பு உள்ளீடு என்ன, வெளியீட்டு வடிவம் என்ன மற்றும் எந்த கட்டுப்பாடுகளைப் பின்பற்ற வேண்டும் என்பதை தீர்மானிக்கிறது."
    )),
    ("Positive: \"Button does nothing on click\"", (
        "> *(ஆடியோ விளக்கம்)*: சூழல்சார் உதாரணங்களில்: மாடலுக்கு நேர்மறை மற்றும் எதிர்மறை உதாரணங்களை வழங்கி எது பிழை, எது அம்சக் கோரிக்கை என்று கற்பிக்கிறோம்."
    )),
    ("@tool", (
        "> *(ஆடியோ விளக்கம்)*: டூல் டெக்கரேட்டருடன்: ஃபங்ஷன் மாடலுக்கு ஒரு தெளிவான டாக்ஸ்ட்ரிங் மற்றும் டைப் ஹிண்ட்டுகளுடன் டூலாகக் கிடைக்கிறது."
    )),
    ("Thought:", (
        "> *(ஆடியோ விளக்கம்)*: ReAct லூப்பில்: ஏஜென்ட் முதலில் யோசிக்கிறது (Thought), பின்னர் டூல் ஆக்ஷன் எடுக்கிறது, முடிவுகளைக் கண்காணிக்கிறது (Observation), இறுதியில் இறுதிப் பதிலை அளிக்கிறது."
    )),
    ("Indian ERP ──→ integration service ──→ hosted analytics", (
        "> *(ஆடியோ விளக்கம்)*: தரவு பைப்லைனில்: ஆன்-பிரைமைஸ் ஈ ஆர் பியிலிருந்து தரவு ஒருங்கிணைப்பு சேவை வழியாக ஹோஸ்ட் செய்யப்பட்ட அனலிட்டிக்ஸ் A P I-க்கு பாதுகாப்பாக சென்றடைகிறது."
    )),
    ("POST /dispatches/D-4471/confirm", (
        "> *(ஆடியோ விளக்கம்)*: பதிப்பு மற்றும் ஒரே நேரத்தில் அணுகலில்: புதுப்பிப்பு கோரிக்கையில் எதிர்பார்க்கப்படும் பதிப்பு அனுப்பப்படுகிறது, இரண்டு செயல்முறைகள் ஒரே நேரத்தில் ஒரே பதிவை மேலெழுதாமல் இது தடுக்கிறது."
    )),
    ("def get_invoice(request):", (
        "> *(ஆடியோ விளக்கம்)*: மல்டி-டெனன்ட் பாதுகாப்பில்: வாடிக்கையாளர் உள்ளீட்டிலிருந்து டெனன்ட் ஐடியை நம்பாமல், சரிபார்க்கப்பட்ட டோக்கனிலிருந்து பிரித்தெடுத்து தரவுத்தள வினவலில் இணைக்கிறோம்."
    )),
    ("CREATE POLICY tenant_isolation ON invoices", (
        "> *(ஆடியோ விளக்கம்)*: தரவுத்தள மட்டத்தில் வரிசை-நிலை பாதுகாப்பு: டெனன்ட் தனிமைப்படுத்தல் கொள்கையானது தற்போதைய டெனன்ட்டின் தரவை மட்டுமே ஏற்ற அனுமதிக்கிறது."
    )),
    ("def assert_seam_shape(auth_response, expected_shape):", (
        "> *(ஆடியோ விளக்கம்)*: சீம் வேலிடேஷனில்: அங்கீகார பதிலின் ஒவ்வொரு விசை மற்றும் வகையையும் எதிர்பார்க்கப்படும் வடிவத்துடன் ஒப்பிட்டு, ஏதேனும் விலகல் இருந்தால் பிழையை எழுப்புகிறோம்."
    )),
    ("More work → More people", (
        "> *(ஆடியோ விளக்கம்)*: பாரம்பரிய எண்டர்பிரைஸில்: அதிக வேலை என்றால் அதிக மக்கள், அதிக மேலாண்மை மற்றும் அதிக செலவு. அறிவு நபர்களைச் சார்ந்துள்ளது, மக்கள் செல்லும்போது அறிவும் வெளியேறுகிறது."
    )),
    ("More work → Deeper context", (
        "> *(ஆடியோ விளக்கம்)*: அட்டானமஸ் எண்டர்பிரைஸில்: அதிக வேலை ஆழமான சூழலை உருவாக்குகிறது, சிறந்த A I முடிவுகளை செயல்படுத்துகிறது, மற்றும் கணினி கற்றுக்கொள்ளும்போது அறிவு கூட்டாக வளர்கிறது."
    )),
    ("validation_failed", (
        "> *(ஆடியோ விளக்கம்)*: பிழை மறுமொழியில்: வேலிடேஷன் தோல்வியுற்றால், சிஸ்டம் 400 Bad Request குறியீட்டுடன் 'error' மற்றும் 'message' அடங்கிய தெளிவான JSON தகவலைத் திருப்பித் தருகிறது."
    )),
    ("retention_period_exceeded", (
        "> *(ஆடியோ விளக்கம்)*: கட்டமைப்பு அவுட்புட்டில்: மாதிரி ஒரு தெளிவான JSON ஆப்ஜெக்ட்டை உருவாக்குகிறது, அதில் கண்டுபிடிப்பு 'finding' மற்றும் ஆதாரம் 'evidence_field' ஆகியவை துல்லியமாக வரையறுக்கப்பட்டுள்ளன."
    )),
    ("required\": [\"finding\", \"evidence_fi", (
        "> *(ஆடியோ விளக்கம்)*: JSON ஸ்கீமாவில்: 'finding' மற்றும் 'evidence_field' ஆகிய கட்டாய ஃபீல்டுகளைக் கொண்ட ஆப்ஜெக்ட் வடிவம் வரையறுக்கப்பட்டு மாதிரி இந்த ஸ்கீமாவிற்கு மட்டுமே பதிலளிக்குமாறு கட்டுப்படுத்தப்படுகிறது."
    )),
    ("client ──request──→ service ──response──→ client", (
        "> *(ஆடியோ விளக்கம்)*: சின்க்ரோனஸ் பேட்டர்னில்: கிளையண்ட் கோரிக்கையை அனுப்புகிறது, சேவை உடனடியாக செயலாற்றி பதிலை அனுப்புகிறது, ஆனால் சேவை செயலிழந்தால் கிளையண்ட் காத்திருக்க நேரிடும்."
    )),
    ("producer ──→ [queue/topic] ──→ consumer", (
        "> *(ஆடியோ விளக்கம்)*: அசின்க்ரோனஸ் வரிசை பேட்டர்னில்: தயாரிப்பாளர் செய்தியை க்யூவில் இடுகிறார், நுகர்வோர் தனது வேகத்தில் செயலாக்குகிறார், இரு சிஸ்டங்களும் ஒன்றுக்கொன்று தொடர்பின்றி இயங்குகின்றன."
    )),
    ("Fragile:   stock = stock - 1", (
        "> *(ஆடியோ விளக்கம்)*: பலவீனமான செயல்பாட்டில்: 'stock = stock - 1' போன்ற செயல்பாடு மீண்டும் இயங்கினால் இருமுறை கழித்துவிடும்; அதேசமயம் உறுதியான செயல்பாட்டில் ஐடெம்போடென்சி விசை மூலம் நகல் கழித்தல் தடுக்கப்படுகிறது."
    )),
    ("client தனது சொந்த tenancy-ஐ assert", (
        "> *(ஆடியோ விளக்கம்)*: பலவீனமான அணுகுமுறையில் கிளையண்ட் அனுப்பும் வாடகைதாரர் ஐடியை நேரடியாக நம்புவது ஆபத்தானது; எந்த ஒரு பயனரும் மற்றொரு பயனரின் ஐடியை அனுப்பி தரவை அணுகிவிடக்கூடும்."
    )),
    ("request → verify token → resolve tenant from token", (
        "> *(ஆடியோ விளக்கம்)*: வலுவான பாதுகாப்பில்: கோரிக்கை பெறப்பட்டதும் டோக்கன் சரிபார்க்கப்பட்டு, அதிலிருந்து வாடகைதாரர் ஐடி பெறப்பட்டு தரவுத்தள வினவலில் பாதுகாப்பாக இணைக்கப்படுகிறது."
    )),
    ("The robust form: reject the unknown shape", (
        "> *(ஆடியோ விளக்கம்)*: உறுதியான சீம் வேலிடேஷனில்: எதிர்பாராத அல்லது புதிய வடிவங்களை மௌனமாக ஏற்காமல் வெளிப்படையாக நிராகரித்து பிழையை எழுப்புகிறோம்."
    )),
]

ACRONYMS = [
    (r'\bRBI\b', 'R B I'),
    (r'\bSEBI\b', 'S E B I'),
    (r'\bIRDAI\b', 'I R D A I'),
    (r'\bDPDPA\b', 'D P D P Act'),
    (r'\bDPDP\b', 'D P D P'),
    (r'\bFDE\b', 'F D E'),
    (r'\bAPIs\b', 'A P Is'),
    (r'\bAPI\b', 'A P I'),
    (r'\bLLMs\b', 'L L Ms'),
    (r'\bLLM\b', 'L L M'),
    (r'\bML\b', 'M L'),
    (r'\bJSON\b', 'J SON'),
    (r'\bSQL\b', 'S Q L'),
    (r'\bHTTP\b', 'H T T P'),
    (r'\bCRM\b', 'C R M'),
    (r'\bERP\b', 'E R P'),
    (r'\bCOO\b', 'C O O'),
    (r'\bCEO\b', 'C E O'),
    (r'\bCIO\b', 'C I O'),
    (r'\bCTO\b', 'C T O'),
    (r'\bB2B\b', 'B 2 B'),
    (r'\bBCA\b', 'B C A'),
    (r'\bBSc\b', 'B S c'),
    (r'\bBCom\b', 'B C o m'),
    (r'\bGPT\b', 'G P T'),
    (r'\bNIST\b', 'N I S T'),
    (r'\bOWASP\b', 'O W A S P'),
    (r'\bEU AI Act\b', 'E U A I Act'),
    (r'\bAI\b', 'A I'),
]

def normalize_acronyms(text):
    for pattern, rep in ACRONYMS:
        text = re.sub(pattern, rep, text)
    return text

def normalize_currency_and_numbers_ta(text):
    text = re.sub(r'₹\s*8\s*லட்சத்திற்கு', '8 லட்சம் ரூபாய்க்கு', text)
    text = re.sub(r'₹\s*8\s*லட்சம்', '8 லட்சம் ரூபாய்', text)
    text = re.sub(r'₹\s*8\s*lakh[s]*', '8 லட்சம் ரூபாய்', text, flags=re.IGNORECASE)
    text = re.sub(r'8\s*lakh[s]*', '8 லட்சம்', text, flags=re.IGNORECASE)
    text = re.sub(r'₹\s*480\s*crore[s]*', '480 கோடி ரூபாய்', text, flags=re.IGNORECASE)
    text = re.sub(r'₹\s*480\s*கோடி', '480 கோடி ரூபாய்', text)
    text = re.sub(r'1\.5\s*million', '15 லட்சம்', text, flags=re.IGNORECASE)
    text = re.sub(r'40\+', '40-க்கும் மேற்பட்ட', text)
    return text

def replace_code_blocks_ta(text):
    def repl(m):
        code_body = m.group(1)
        for key, callout in CODE_SPOKEN_MAP_TA:
            if key in code_body:
                return callout + "\n"
        # Generic fallback
        return "> *(ஆடியோ விளக்கம்)*: இந்த புரோகிராமிங் ஒப்பந்தத்தில்: உள்ளீட்டு அளவுருக்கள் கண்டிப்பாக சரிபார்க்கப்பட்டு, விதிகள் மீறப்படும்போது தெளிவான விதிவிலக்கு (exception) எழுப்பப்படுகிறது.\n"
    return re.sub(r'```[a-zA-Z]*\n(.*?)```', repl, text, flags=re.DOTALL)

def improvise_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split frontmatter
    parts = content.split('---', 2)
    if len(parts) < 3:
        print(f"Warning: malformed frontmatter in {filepath}")
        return False

    frontmatter = parts[1]
    body = parts[2]

    # Process frontmatter
    fm_lines = frontmatter.strip().splitlines()
    new_fm = []
    has_target = False
    has_voice = False

    for line in fm_lines:
        if line.startswith("status:"):
            new_fm.append("status: approved")
        elif line.startswith("target_tool:"):
            new_fm.append("target_tool: Edge-TTS")
            has_target = True
        elif line.startswith("recommended_voice:"):
            new_fm.append("recommended_voice: ta-IN-ValluvarNeural (Male) / ta-IN-PallaviNeural (Female)")
            has_voice = True
        else:
            new_fm.append(line)

    if not has_target:
        new_fm.append("target_tool: Edge-TTS")
    if not has_voice:
        new_fm.append("recommended_voice: ta-IN-ValluvarNeural (Male) / ta-IN-PallaviNeural (Female)")

    # Replace code blocks in body
    body = replace_code_blocks_ta(body)

    # Line-by-line normalization for body
    body_lines = []
    for line in body.splitlines():
        line = normalize_currency_and_numbers_ta(line)
        line = normalize_acronyms(line)
        body_lines.append(line)

    final_content = "---\n" + "\n".join(new_fm) + "\n---\n" + "\n".join(body_lines) + "\n"

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(final_content)

    return True

def main():
    print("Starting Tamil acoustic improvisation...")
    ag_files = sorted(glob.glob("03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/AG/TA/*.md"))
    fde_files = sorted(glob.glob("03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/FDE/TA/*.md"))
    all_files = ag_files + fde_files

    print(f"Total Tamil scripts to improvise: {len(all_files)}")

    success_count = 0
    for f in all_files:
        if improvise_file(f):
            success_count += 1

    print(f"Successfully improvised {success_count} Tamil scripts!")

if __name__ == "__main__":
    main()
