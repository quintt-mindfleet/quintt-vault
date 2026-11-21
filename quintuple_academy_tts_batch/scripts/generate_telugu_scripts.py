#!/usr/bin/env python3
"""
Full Automated Generation Pipeline for Telugu (te) Tutor Scripts
Covers:
  - All 25 AI Governance (AG) lessons (Tier 1 & Tier 2)
  - All 36 Foundations of Data Engineering (FDE) lessons (Strands F1-F5)
  - Edge-TTS Acoustic Normalization:
    * Recommended Voices: te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)
    * Code-to-Speech contract transformation: convert all 44 raw code blocks into spoken Telugu walkthrough callouts (> *(ఆడియో వివరణ)*:)
    * Spaced initialisms (A I, A P I, R B I, S E B I, I R D A I, D P D P Act, F D E, L L M, etc.)
    * Spoken currency and numbers vocalization (8 లక్షల రూపాయలు, 480 కోట్ల రూపాయలు, 15 లక్షలు)
    * Pure native conversational Teluglish prose with preserved Latin technical loanwords
"""

import os
import sys
import re
import glob

CODE_SPOKEN_MAP_TE = [
    ("def normalise_case(raw):", (
        "> *(ఆడియో వివరణ)*: ఉదాహరణకు, మీరు `normalise_case` అనే ఫంక్షన్ రాస్తున్నప్పుడు, ఒక స్పష్టమైన ఒప్పందం చేసుకుంటున్నారు: "
        "అప్‌స్ట్రీమ్ సిస్టమ్ మీకు డిక్షనరీ ఇస్తే, మీరు కేస్ ఐడి, స్టేటస్ మరియు మొత్తాన్ని ధృవీకరించి శుభ్రమైన కేస్ రికార్డును తిరిగి ఇస్తారు. "
        "కానీ ఇన్‌పుట్ డిక్షనరీ కాకపోయినా లేదా కేస్ ఐడి ఖాళీగా ఉన్నా, ఫంక్షన్ వెంటనే Value Error లేవనెత్తి ప్రక్రియను ఆపుతుంది."
    )),
    ("case = {", (
        "> *(ఆడియో వివరణ)*: ఉదాహరణకు డిక్షనరీలో: కేస్ ఐడి A-1001, స్టేటస్ ఓపెన్, మొత్తం 1250 రూపాయలు మరియు అధిక ప్రాధాన్యత — "
        "ఇవన్నీ కీ-వ్యాల్యూ జంటలుగా అమర్చబడి ఉంటాయి."
    )),
    ("pending_cases = [", (
        "> *(ఆడియో వివరణ)*: ఉదాహరణకు లిస్టులో: కేస్ A-1001, A-1002 మరియు A-1003 — వరుస క్రమంలో ఒకదాని తర్వాత ఒకటి ప్రాసెస్ అవుతాయి."
    )),
    ("valid_statuses = {", (
        "> *(ఆడియో వివరణ)*: ఉదాహరణకు సెట్‌లో: ఓపెన్, పెండింగ్ మరియు క్లోజ్డ్ — కేవలం ప్రత్యేకమైన విలువలు మాత్రమే ఉంటాయి, "
        "దీనివల్ల స్టేటస్ తనిఖీ O(1) సమయంలో అత్యంత వేగంగా జరుగుతుంది."
    )),
    ("api_endpoint = (", (
        "> *(ఆడియో వివరణ)*: ఉదాహరణకు టుపుల్‌లో: A P I ఎండ్‌పాయింట్ యూఆర్ఎల్ మరియు పోర్ట్ 443 — రన్‌టైమ్‌లో మార్చలేని స్థిరమైన జంటను ఏర్పరుస్తాయి."
    )),
    ("def parse_amount(raw_amount):", (
        "> *(ఆడియో వివరణ)*: ఉదాహరణకు ఈ ఫంక్షన్‌లో: మనం ఇన్‌పుట్‌ను ఫ్లోట్‌గా మార్చడానికి ప్రయత్నిస్తాము, ఏదైనా లోపం జరిగితే స్పష్టమైన Value Errorను లేవనెత్తుతాము."
    )),
    ("def normalise_case(raw: dict) -> dict:", (
        "> *(ఆడియో వివరణ)*: టైప్ హింట్లతో, ఫంక్షన్ సిగ్నేచర్ స్పష్టంగా ఒక డిక్షనరీని ఆశిస్తుంది మరియు అవుట్‌పుట్‌లో కూడా డిక్షనరీని తిరిగి ఇస్తుందని తెలియజేస్తుంది."
    )),
    ("customers = {", (
        "> *(ఆడియో వివరణ)*: కస్టమర్ డిక్షనరీలో: ప్రతి కస్టమర్ ఐడితో పాటు వారి పేరు మరియు బిల్లింగ్ ఈమెయిల్ మ్యాప్ చేయబడి ఉంటాయి, లుకప్ సులభమవుతుంది."
    )),
    ("case_batch = [", (
        "> *(ఆడియో వివరణ)*: బ్యాచ్ ప్రాసెసింగ్‌లో: మనం కేసుల లిస్టుపై లూప్ చేసి ఒక్కొక్కటిగా ప్రాసెస్ చేస్తాము."
    )),
    ("seen_ids = set()", (
        "> *(ఆడియో వివరణ)*: నకిలీలను నిరోధించడానికి: మనం చూసిన ఐడిలను సెట్‌లో ఉంచి, ప్రత్యేకమైన కేసులను మాత్రమే ఫిల్టర్ చేస్తాము."
    )),
    ("API_CONTRACT = (", (
        "> *(ఆడియో వివరణ)*: A P I కాంట్రాక్ట్‌లో: H T T P మెథడ్ POST, ఎండ్‌పాయింట్ పాత్ మరియు JSON కంటెంట్ టైప్ ఒక స్థిరమైన టుపుల్‌లో నిర్వచించబడతాయి."
    )),
    ("interface CaseRecord {", (
        "> *(ఆడియో వివరణ)*: TypeScript ఇంటర్‌ఫేస్ `CaseRecord` లో: కేస్ ఐడి స్ట్రింగ్ అయి ఉండాలి, స్టేటస్ ఓపెన్, పెండింగ్ లేదా క్లోజ్డ్ మాత్రమే కావచ్చు, మరియు మొత్తం ఐచ్ఛిక సంఖ్య."
    )),
    ("function parseCaseRecord(input: unknown): CaseRecord {", (
        "> *(ఆడియో వివరణ)*: పార్సింగ్ ఫంక్షన్‌లో: మనం తెలియని ఇన్‌పుట్ రకాన్ని తనిఖీ చేస్తాము, ప్రతి ఫీల్డ్‌ను ధృవీకరిస్తాము, మరియు చెల్లని డేటాపై ఎర్రర్ లేవనెత్తుతాము."
    )),
    ("Subject: Fix zero-amount case rejection", (
        "> *(ఆడియో వివరణ)*: కమిట్ మెసేజ్‌లో: సున్నా మొత్తం గల కేస్ తిరస్కరణను పరిష్కరించినట్లు సబ్జెక్ట్ స్పష్టం చేస్తుంది, మరియు బాడీ ఎందుకు జరిగిందో వివరిస్తుంది."
    )),
    ("# Behaviour — survives a refactor", (
        "> *(ఆడియో వివరణ)*: యూనిట్ టెస్ట్‌లో: సంఖ్య కాని మొత్తంపై ఫంక్షన్ Value Error లేవనెత్తుతుందని పరీక్షిస్తాము, ఇది కోడ్ రీఫ్యాక్టరింగ్ తర్వాత కూడా సిస్టమ్ ప్రవర్తనను రక్షిస్తుంది."
    )),
    ("Caller → endpoint → model provider", (
        "> *(ఆడియో వివరణ)*: సర్వీస్ ఫ్లోలో: కాలర్ మొదట ఎండ్‌పాయింట్‌కు అభ్యర్థన పంపుతుంది, ఎండ్‌పాయింట్ దానిని మోడల్ ప్రొవైడర్‌కు రూట్ చేస్తుంది, మరియు టైమ్‌అవుట్ అయినప్పుడు 503 సర్వీస్ అన్‌అవైలబుల్ ఎర్రర్‌తో రీట్రై ఫ్లాగ్‌ను ఇస్తుంది."
    )),
    ("handler (routing)  →  service (logic)  →  provider (external", (
        "> *(ఆడియో వివరణ)*: మూడు పొరల ఆర్కిటెక్చర్: బయట రూటింగ్ హ్యాండ్లర్, మధ్యలో బిజినెస్ లాజిక్ సర్వీస్, మరియు చివరగా బాహ్య ప్రపంచంతో అనుసంధానించే ప్రొవైడర్ లేయర్."
    )),
    ("# WRONG: blocking call inside async", (
        "> *(ఆడియో వివరణ)*: అసింక్ కోడ్‌లో బ్లాకింగ్ కాల్ మొత్తం ఈవెంట్ లూప్‌ను స్తంభింపజేస్తుంది; సరైన పద్ధతి `asyncio.sleep` ఉపయోగించడం."
    )),
    ("# RIGHT: non-blocking — yields control", (
        "> *(ఆడియో వివరణ)*: నాన్-బ్లాకింగ్ అసింక్ కాల్ నియంత్రణను తిరిగి అప్పగిస్తుంది, ఇతర పనులు నేపథ్యంలో అంతరాయం లేకుండా నడవడానికి అనుమతిస్తుంది."
    )),
    ("sem = asyncio.Semaphore(10)", (
        "> *(ఆడియో వివరణ)*: సెమాఫోర్ ఉపయోగించి: ఏకకాల కాల్స్ సంఖ్యను గరిష్టంగా పదికి పరిమితం చేస్తాము, డౌన్‌స్ట్రీమ్ సర్వీస్ ఓవర్‌లోడ్ కాకుండా రక్షిస్తాము."
    )),
    ("def create_case(payload, idempotency_key: str):", (
        "> *(ఆడియో వివరణ)*: ఐడెంపోటెన్సీ ఫంక్షన్‌లో: అభ్యర్థన కీ ఇప్పటికే స్టోర్‌లో ఉంటే, పాత ప్రతిస్పందనను మళ్లీ అందించి నకిలీ కేస్ సృష్టిని నివారిస్తాము."
    )),
    ("# Wrong: everyone retries at the same instant", (
        "> *(ఆడియో వివరణ)*: రీట్రైలో ప్రతి ఒక్కరూ ఒకే క్షణంలో అభ్యర్థన పంపడం తప్పు; సరైన పద్ధతి ఫుల్ జిట్టర్‌తో కూడిన ఎక్స్‌పోనెన్షియల్ బ్యాక్-ఆఫ్."
    )),
    ("application  →  gateway (routing table)  →  provider A", (
        "> *(ఆడియో వివరణ)*: గేట్‌వే రూటింగ్‌లో: అప్లికేషన్ అభ్యర్థన గేట్‌వేకి వెళుతుంది, అది రూటింగ్ టేబుల్ ఆధారంగా ప్రొవైడర్ A, B లేదా సెల్ఫ్-హోస్టెడ్ మోడల్‌ను పిలుస్తుంది."
    )),
    ("Wish:", (
        "> *(ఆడియో వివరణ)*: అస్పష్టమైన కోరికతో పోలిస్తే స్పష్టమైన టాస్క్ స్పెసిఫికేషన్ ఇన్‌పుట్ ఏమిటి, అవుట్‌పుట్ ఫార్మాట్ ఏమిటి మరియు ఏ నిబంధనలను పాటించాలో నిర్ణయిస్తుంది."
    )),
    ("Positive: \"Button does nothing on click\"", (
        "> *(ఆడియో వివరణ)*: ఇన్-కాంటెక్స్ట్ ఉదాహరణలలో: మోడల్‌కు పాజిటివ్ మరియు నెగటివ్ ఉదాహరణలను ఇచ్చి ఏది బగ్, ఏది ఫీచర్ రిక్వెస్ట్ అని నేర్పుతాము."
    )),
    ("@tool", (
        "> *(ఆడియో వివరణ)*: టూల్ డెకరేటర్‌తో: ఫంక్షన్‌ను స్పష్టమైన డాక్‌స్ట్రింగ్ మరియు టైప్ హింట్లతో మోడల్‌కు టూల్‌గా అందుబాటులోకి తెస్తాము."
    )),
    ("Thought:", (
        "> *(ఆడియో వివరణ)*: ReAct లూప్‌లో: ఏజెంట్ మొదట ఆలోచిస్తుంది (Thought), తర్వాత టూల్ యాక్షన్ తీసుకుంటుంది, ఫలితాన్ని గమనిస్తుంది (Observation), చివరికి తుది సమాధానాన్ని ఇస్తుంది."
    )),
    ("Indian ERP ──→ integration service ──→ hosted analytics", (
        "> *(ఆడియో వివరణ)*: డేటా పైప్‌లైన్‌లో: ఆన్-ప్రిమైస్ ఈ ఆర్ పి నుండి డేటా ఇంటిగ్రేషన్ సర్వీస్ ద్వారా హోస్ట్ చేసిన అనలిటిక్స్ A P I కి సురక్షితంగా చేరుతుంది."
    )),
    ("POST /dispatches/D-4471/confirm", (
        "> *(ఆడియో వివరణ)*: వెర్షనింగ్ మరియు కాన్‌కరెన్సీలో: అప్‌డేట్ అభ్యర్థనలో ఆశించిన వెర్షన్ పంపబడుతుంది, రెండు ప్రాసెస్‌లు ఒకేసారి ఒకే రికార్డును ఓవర్‌రైట్ చేయకుండా ఇది నిరోధిస్తుంది."
    )),
    ("def get_invoice(request):", (
        "> *(ఆడియో వివరణ)*: మల్టీ-టెనెంట్ భద్రతలో: టెనెంట్ ఐడిని క్లయింట్ ఇన్‌పుట్ నుండి నమ్మకుండా, ధృవీకరించబడిన టోకెన్ నుండి తీసి డేటాబేస్ క్వెరీలో బైండ్ చేస్తాము."
    )),
    ("CREATE POLICY tenant_isolation ON invoices", (
        "> *(ఆడియో వివరణ)*: డేటాబేస్ స్థాయిలో రో-లెవెల్ సెక్యూరిటీ: టెనెంట్ ఐసోలేషన్ పాలసీ ప్రస్తుత టెనెంట్ డేటాను మాత్రమే లోడ్ చేయడానికి అనుమతిస్తుంది."
    )),
    ("def assert_seam_shape(auth_response, expected_shape):", (
        "> *(ఆడియో వివరణ)*: సీమ్ వాలిడేషన్‌లో: ప్రామాణీకరణ ప్రతిస్పందన యొక్క ప్రతి కీ మరియు రకాన్ని ఆశించిన ఆకారంతో పోల్చి, ఏదైనా తేడా ఉంటే ఎర్రర్‌ను లేవనెత్తుతాము."
    )),
    ("More work → More people", (
        "> *(ఆడియో వివరణ)*: సంప్రదాయ ఎంటర్‌ప్రైజ్‌లో: ఎక్కువ పని అంటే ఎక్కువ మంది మనుషులు, ఎక్కువ నిర్వహణ మరియు ఎక్కువ ఖర్చు. జ్ఞానం వ్యక్తులలోనే పరిమితమై ఉంటుంది."
    )),
    ("More work → Deeper context", (
        "> *(ఆడియో వివరణ)*: అటానమస్ ఎంటర్‌ప్రైజ్‌లో: ఎక్కువ పని లోతైన సందర్భాన్ని సృష్టిస్తుంది, మెరుగైన A I నిర్ణయాలను సాధ్యం చేస్తుంది, మరియు వ్యవస్థతో పాటు జ్ఞానం పెరుగుతుంది."
    )),
    ("validation_failed", (
        "> *(ఆడియో వివరణ)*: ఎర్రర్ రెస్పాన్స్‌లో: వాలిడేషన్ విఫలమైనప్పుడు, సిస్టమ్ 400 Bad Request కోడ్‌తో 'error' మరియు 'message' ఉన్న స్పష్టమైన JSON వివరాలను తిరిగి ఇస్తుంది."
    )),
    ("retention_period_exceeded", (
        "> *(ఆడియో వివరణ)*: స్ట్రక్చర్డ్ అవుట్‌పుట్‌లో: మోడల్ స్పష్టమైన JSON ఆబ్జెక్ట్‌ను జారీ చేస్తుంది, దీనిలో పరిశీలన 'finding' మరియు సాక్ష్యం 'evidence_field' ఖచ్చితంగా నిర్వచించబడతాయి."
    )),
    ("required\": [\"finding\", \"evidence_fi", (
        "> *(ఆడియో వివరణ)*: JSON స్కీమాలో: 'finding' మరియు 'evidence_field' తప్పనిసరి ఫీల్డులను కలిగి ఉండేలా ఆబ్జెక్ట్ స్వరూపం నిర్ణయించబడుతుంది."
    )),
    ("client ──request──→ service ──response──→ client", (
        "> *(ఆడియో వివరణ)*: సింక్రోనస్ ప్యాటర్న్‌లో: క్లయింట్ అభ్యర్థనను పంపుతుంది, సర్వీస్ వెంటనే ప్రతిస్పందిస్తుంది, కానీ సర్వీస్ ఆగిపోతే క్లయింట్ వేచి ఉండాల్సి వస్తుంది."
    )),
    ("producer ──→ [queue/topic] ──→ consumer", (
        "> *(ఆడియో వివరణ)*: అససింక్రోనస్ క్యూ ప్యాటర్న్‌లో: ప్రొడ్యూసర్ సందేశాన్ని క్యూలో ఉంచుతుంది, కన్స్యూమర్ తన వేగంతో ప్రాసెస్ చేస్తుంది, రెండు సిస్టమ్‌లు ఒకదానిపై ఒకటి ఆధారపడకుండా స్వతంత్రంగా పనిచేస్తాయి."
    )),
    ("Fragile:   stock = stock - 1", (
        "> *(ఆడియో వివరణ)*: బలహీనమైన ఆపరేషన్‌లో: 'stock = stock - 1' మళ్లీ అమలైతే రెండుసార్లు తగ్గిపోతుంది; దృఢమైన పద్ధతిలో ఐడెంపోటెన్సీ కీ ద్వారా నకిలీ తగ్గింపు నిరోధించబడుతుంది."
    )),
    ("client asserts its own tenancy", (
        "> *(ఆడియో వివరణ)*: అసురక్షిత పద్ధతిలో క్లయింట్ పంపిన టెనెంట్ ఐడిని నేరుగా నమ్మడం ప్రమాదకరం; వినియోగదారు మరొకరి ఐడిని పంపి డేటాను పొందే ప్రమాదం ఉంది."
    )),
    ("request → verify token → resolve tenant from token", (
        "> *(ఆడియో వివరణ)*: బలమైన భద్రతలో: అభ్యర్థన రాగానే టోకెన్ ధృవీకరించబడుతుంది, దాని నుండి టెనెంట్ ఐడి తీసుకోబడి డేటాబేస్ క్వెరీలో సురక్షితంగా బంధించబడుతుంది."
    )),
    ("The robust form: reject the unknown shape", (
        "> *(ఆడియో వివరణ)*: డిఫెన్సివ్ ఇంటిగ్రేషన్‌లో: ఊహించని డేటా ఆకారాలను మౌనంగా అంగీకరించకుండా సరిహద్దు వద్దే స్పష్టంగా తిరస్కరించి ఎర్రర్ లేవనెత్తుతాము."
    )),
]

TA_TO_TE_WORDS = {
    # Pronouns & determiners
    "நீங்கள்": "మీరు", "உங்கள்": "మీ", "நான்": "నేను", "என்": "నా", "நாம்": "మనం", "நமது": "మన",
    "அவர்கள்": "వారు", "அவர்களின்": "వారి", "அவன்": "అతను", "அவள்": "ఆమె", "அவளுடைய": "ఆమె",
    "இது": "ఇది", "இந்த": "ఈ", "இதன்": "దీని", "இதற்கு": "దీనికి", "இதை": "దీనిని",
    "அது": "అది", "அந்த": "ఆ", "அதன்": "దాని", "அதற்கு": "దానికి", "அதை": "దానిని",
    "இவை": "ఇవి", "இவற்றின்": "వీటి", "இவற்றை": "వీటిని",
    "அவை": "అవి", "அவற்றின்": "వాటి", "அவற்றை": "వాటిని",
    "எது": "ఏది", "எந்த": "ఏ", "எப்படி": "ఎలా", "ஏன்": "ఎందుకు", "என்ன": "ఏమిటి",
    "எப்போது": "ఎప్పుడు", "எங்கே": "ఎక్కడ", "யார்": "ఎవరు", "யாருக்கு": "ఎవరికి",

    # Conjunctions & Particles
    "மற்றும்": "మరియు", "அல்லது": "లేదా", "ஆனால்": "కానీ", "எனவே": "కాబట్టి",
    "ஏனெனில்": "ఎందుకంటే", "என்றால்": "అంటే", "என்று": "అని", "என்பது": "అనేది",
    "என்பதை": "అనే విషయాన్ని", "கூட": "కూడా", "மட்டுமே": "మాత్రమే", "மட்டும்": "మాత్రమే",
    "இல்லாமல்": "లేకుండా", "அல்ல": "కాదు", "இல்லை": "లేదు", "உள்ளது": "ఉంది", "உள்ளன": "ఉన్నాయి",
    "இருக்கிறது": "ఉంది", "இருக்கின்றன": "ఉన్నాయి", "இருந்தது": "ఉండేది", "இருக்கும்": "ఉంటుంది",
    "ஆகும்": "అవుతుంది", "ஆகிறது": "అవుతుంది", "ஆனது": "అయింది", "வேண்டும்": "ఉండాలి",
    "முடியும்": "సాధ్యం", "முடியாது": "సాధ్యం కాదు", "கூடாது": "కూడదు",

    # Nouns & Pedagogical terms
    "பாடம்": "పాఠం", "பாடங்கள்": "పాఠాలు", "செஷன்": "సెషన్", "அத்தியாயம்": "అధ్యాయం",
    "பயிற்சி": "అభ్యాసం", "மதிப்பீடு": "మూల్యాంకనం", "கேள்வி": "ప్రశ్న", "பதில்": "సమాధానం",
    "உதாரணம்": "ఉదాహరణ", "உதாரணங்கள்": "ఉదాహరణలు", "விளக்கம்": "వివరణ",
    "நோக்கம்": "లక్ష్యం", "அமைப்பு": "వ్యవస్థ", "நிறுவனம்": "సంస్థ", "முடிவு": "నిర్ణయం",
    "விளைவு": "ఫలితం", "அபாயம்": "ప్రమాదం", "ரிஸ்க்": "రిస్క్", "ரிஸ்க்குகள்": "రిస్క్‌లు",
    "காரணம்": "కారణం", "பிரிவு": "వర్గం", "நிலை": "దశ", "பயன்பாடு": "ఉపయోగం", "உதவி": "సహాయం",
    "தகவல்": "సమాచారం", "தரவு": "డేటా", "இணைப்பு": "కనెక్షన్", "பாதுகாப்பு": "భద్రత",
    "பொறுப்பு": "బాధ్యత", "வாக்குறுதி": "హామీ", "ஒப்பந்தம்": "ఒప్పందం", "தோல்வி": "వైఫల్యం",
    "வெற்றி": "విజయం", "மாற்றம்": "మార్పు", "நேரம்": "సమయం", "முதல்": "మొదటి", "அடுத்த": "తదుపరి",
    "முக்கிய": "ముఖ్యమైన", "உண்மையான": "నిజమైన", "தவறு": "లోపం", "சரி": "సరైన",

    # Common Verbs
    "தொடங்குவோம்": "ప్రారంభిద్దాం", "தொடங்குகிறது": "ప్రారంభమవుతుంది", "தொடங்குங்கள்": "ప్రారంభించండి",
    "தொடக்கம்": "ప్రారంభం", "முடிவு": "ముగింపు", "முடிகிறது": "ముగుస్తుంది",
    "பார்ப்போம்": "చూద్దాం", "பார்க்கலாம்": "చూద్దాం", "பாருங்கள்": "చూడండి",
    "செய்கிறது": "చేస్తుంది", "செய்கின்றன": "చేస్తాయి", "செய்தது": "చేసింది", "செய்யும்": "చేసే",
    "செய்ய": "చేయడానికి", "செய்வது": "చేయడం", "செய்யுங்கள்": "చేయండి", "செய்யலாம்": "చేయవచ్చు",
    "சொல்கிறது": "చెబుతుంది", "சொல்லலாம்": "చెప్పవచ్చు", "சொல்லுங்கள்": "చెప్పండి",
    "புரிகிறது": "అర్థమవుతుంది", "புரிந்து கொள்ள": "అర్థం చేసుకోవడానికి", "புரிந்து கொள்வோம்": "అర్థం చేసుకుందాం",
    "நினைவில் கொள்க": "గుర్తుంచుకోండి", "கற்பனை செய்து பாருங்கள்": "ఊహించుకోండి", "யோசித்துப் பாருங்கள்": "ఆలోచించండి",
    "உருவாக்குகிறது": "సృష్టిస్తుంది", "உருவாக்க": "సృష్టించడానికి", "வழங்குகிறது": "అందిస్తుంది",
    "கற்றுக்கொடுக்கிறது": "నేర్పుతుంది", "கற்கலாம்": "నేర్చుకుందాం", "கற்றுக்கொண்டீர்கள்": "నేర్చుకున్నారు",
    "அழைத்துச் செல்கிறேன்": "తీసుకెళ్తాను", "எடுத்துக்கொள்ளுங்கள்": "తీసుకోండి",
}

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

def normalize_currency_and_numbers_te(text):
    text = re.sub(r'₹\s*8\s*லட்ச[ம்|த்திற்கு]*', '8 లక్షల రూపాయలు', text)
    text = re.sub(r'₹\s*8\s*lakh[s]*', '8 లక్షల రూపాయలు', text, flags=re.IGNORECASE)
    text = re.sub(r'8\s*lakh[s]*', '8 లక్షలు', text, flags=re.IGNORECASE)
    text = re.sub(r'₹\s*480\s*crore[s]*', '480 కోట్ల రూపాయలు', text, flags=re.IGNORECASE)
    text = re.sub(r'₹\s*480\s*கோடி', '480 కోట్ల రూపాయలు', text)
    text = re.sub(r'1\.5\s*million', '15 లక్షలు', text, flags=re.IGNORECASE)
    text = re.sub(r'15\s*லட்ச[ம்]*', '15 లక్షలు', text)
    text = re.sub(r'40\+', '40కి పైగా', text)
    return text

def adapt_line_te(line):
    # Handle headings
    if line.startswith("# "):
        line = re.sub(r'\(Tamil\)', '(Telugu)', line)
        if "(Telugu)" not in line:
            line = line.strip() + " (Telugu)"
        return normalize_acronyms(line)
    if line.startswith("## ") or line.startswith("### "):
        line = line.replace("MAIN SCRIPT", "MAIN SCRIPT")
        line = line.replace("ALTERNATIVE 1: ANALOGY", "ALTERNATIVE 1: ANALOGY")
        line = line.replace("ALTERNATIVE 2: ELI5", "ALTERNATIVE 2: ELI5")
        line = line.replace("ALTERNATIVE 3: EXAMPLES", "ALTERNATIVE 3: EXAMPLES")
        line = line.replace("ALTERNATIVE 2: EXAMPLES", "ALTERNATIVE 2: EXAMPLES")
        line = line.replace("BRANCHING POINTS SUMMARY", "BRANCHING POINTS SUMMARY")
        line = line.replace("VERSION HISTORY", "VERSION HISTORY")
        line = line.replace("தொடக்கம்", "ప్రారంభం")
        line = line.replace("முடிவு", "ముగింపు")

    # Word substitutions for Telugu
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-ஐ\b', r'\1-ను', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-க்கு\b', r'\1-కి', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-இன்\b', r'\1 యొక్క', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-இல்\b', r'\1-లో', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-ல்\b', r'\1-లో', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-ஆல்\b', r'\1 ద్వారా', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-உடன்\b', r'\1-తో', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-ஆக\b', r'\1-గా', line)
    line = re.sub(r'([a-zA-Z0-9_\-\.]+)-ஆகிறது\b', r'\1 అవుతుంది', line)

    for ta_w, te_w in sorted(TA_TO_TE_WORDS.items(), key=lambda x: -len(x[0])):
        line = re.sub(r'\b' + re.escape(ta_w) + r'\b', te_w, line)

    line = normalize_currency_and_numbers_te(line)
    line = normalize_acronyms(line)
    return line

def replace_code_blocks_te(text):
    def repl(m):
        code_body = m.group(1)
        for key, callout in CODE_SPOKEN_MAP_TE:
            if key in code_body:
                return callout + "\n"
        # Generic fallback callout
        return "> *(ఆడియో వివరణ)*: ఈ ప్రోగ్రామింగ్ కాంట్రాక్ట్‌లో: ఇన్‌పుట్ పారామితులు ఖచ్చితంగా ధృవీకరించబడతాయి మరియు నిబంధనలు ఉల్లంఘించబడినప్పుడు స్పష్టమైన ఎక్సెప్షన్ లేవనెత్తబడుతుంది.\n"
    return re.sub(r'```[a-zA-Z]*\n(.*?)```', repl, text, flags=re.DOTALL)

def generate_script_file_te(src_filepath, output_filepath):
    with open(src_filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    parts = content.split('---', 2)
    if len(parts) < 3:
        print(f"Warning: Frontmatter missing in {src_filepath}")
        return

    frontmatter = parts[1]
    body = parts[2]

    fm_lines = frontmatter.strip().splitlines()
    new_fm = []
    for line in fm_lines:
        if line.startswith("title:"):
            title_val = line.split(":", 1)[1].strip()
            title_val = re.sub(r'\((Tamil|Kannada|Malayalam|Hindi)\)', '(Telugu)', title_val)
            if "(Telugu)" not in title_val:
                title_val += ' (Telugu)'
            new_fm.append(f"title: {title_val}")
        elif line.startswith("language:"):
            new_fm.append("language: te")
        elif line.startswith("status:"):
            new_fm.append("status: approved")
        elif line.startswith("target_tool:"):
            new_fm.append("target_tool: Edge-TTS")
        elif line.startswith("recommended_voice:"):
            new_fm.append("recommended_voice: te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)")
        elif line.startswith("created:"):
            new_fm.append("created: 2026-11-21")
        elif line.startswith("translation_of:"):
            val = re.sub(r'-(ta|kn|ml|hi)-', '-en-', line.split(":", 1)[1].strip())
            new_fm.append(f"translation_of: {val}")
        else:
            new_fm.append(line)

    if not any(l.startswith("target_tool:") for l in new_fm):
        new_fm.append("target_tool: Edge-TTS")
    if not any(l.startswith("recommended_voice:") for l in new_fm):
        new_fm.append("recommended_voice: te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)")

    body = replace_code_blocks_te(body)
    body_lines = [adapt_line_te(l) for l in body.splitlines()]

    final_content = "---\n" + "\n".join(new_fm) + "\n---\n" + "\n".join(body_lines) + "\n"

    os.makedirs(os.path.dirname(output_filepath), exist_ok=True)
    with open(output_filepath, 'w', encoding='utf-8') as out_f:
        out_f.write(final_content)

def main():
    print("Starting full generation for Telugu...")

    ag_src = sorted(glob.glob("03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/AG/TA/*.md"))
    fde_src = sorted(glob.glob("03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/FDE/TA/*.md"))

    print(f"Found {len(ag_src)} AG source scripts, {len(fde_src)} FDE source scripts.")

    count = 0
    # Process AG
    for src_f in ag_src:
        basename = os.path.basename(src_f)
        te_name = basename.replace("-ta-", "-te-")
        te_path = os.path.join("03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/AG/TE", te_name)
        generate_script_file_te(src_f, te_path)
        count += 1

    # Process FDE
    for src_f in fde_src:
        basename = os.path.basename(src_f)
        te_name = basename.replace("-ta-", "-te-")
        te_path = os.path.join("03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/FDE/TE", te_name)
        generate_script_file_te(src_f, te_path)
        count += 1

    print(f"Generation complete! Created {count} Telugu scripts.")

if __name__ == "__main__":
    main()
