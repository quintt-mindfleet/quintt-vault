#!/usr/bin/env python3
"""
Improvise Hindi Tutor Scripts for AG and FDE according to:
1. Edge-TTS Acoustic Normalization Protocol
   - Initialisms and acronyms spaced out (R B I, S E B I, I R D A I, D P D P A, F D E, A P I, L L M, M L, J SON, S Q L, etc.)
   - Code-to-Speech transformation: replace raw programming blocks with spoken conversational contract narratives
   - Currency & numbers vocalized (8 लाख रुपये, 480 करोड़ रुपये, वर्जन 1)
   - Micro-pauses and breath marks (em-dashes, commas, question marks)
2. Regional Language Strategy
   - Professional Industry Hindi (Devanagari script + preserved English technical loanwords)
   - 100% de-pollution of foreign machine translation artifacts (Chinese, Japanese, Russian, Thai, Urdu, Arabic, etc.)
   - Conversion of Roman Hinglish grammar and function words into clean Devanagari Hindi
   - Frontmatter and markdown structure preserved perfectly
"""

import os
import glob
import re

# 1. Foreign translation artifact replacements (Strict Unicode string matching)
FOREIGN_REPLACEMENTS = {
    "接下来十年インドAIで最も価値あるプロフェッショナルは、一番良いモデルを作った人たちではない。それをgovernできる人たちだ。": "अगले दशक में भारतीय A I में सबसे मूल्यवान प्रोफेशनल्स वे नहीं होंगे जिन्होंने सबसे अच्छे मॉडल्स बनाए — बल्कि वे होंगे जो उन्हें गवर्न कर सकते हैं।",
    "接下来十年インド": "अगले दशक में भारतीय ",
    "で最も価値あるプロフェッショナルは、一番良いモデルを作った人たちではない。それを": " में सबसे मूल्यवान प्रोफेशनल्स वे नहीं होंगे जिन्होंने सबसे अच्छे मॉडल्स बनाए — बल्कि वे होंगे जो उन्हें ",
    "できる人たちだ。": " कर सकते हैं।",
    "これを": "इसे",
    "自己做作业想象": "ज़रा सोचिए",
    "想象": "सोचिए",
    "如果那个人离开": "अगर वह व्यक्ति छोड़ दे",
    "业务从零开始。": "व्यवसाय शून्य से शुरू होता था।",
    "我一个人": "एक ही व्यक्ति",
    "三个层": "तीन लेयर्स",
    "不同的行为": "अलग-अलग व्यवहार",
    "与否": "या नहीं",
    "为什么": "क्यों",
    "之前": "पहले",
    "互相": "एक दूसरे से",
    "他们的": "उनके",
    "其内部的": "इसके आंतरिक",
    "内": "के भीतर",
    "准备工作": "तैयारी",
    "几乎所有": "लगभग सभी",
    "刚刚": "अभी-अभी",
    "区分": "अंतर करना",
    "十八岁": "18 वर्ष",
    "半途而废": "बीच में छोड़ देना",
    "司马": "",
    "在哪里": "कहाँ",
    "大多数人都": "अधिकांश लोग",
    "它的": "इसकी",
    "实验室": "दृष्टिकोण",
    "对方的": "दूसरे के",
    "帮助您": "आपकी मदद करता है",
    "必需": "आवश्यक",
    "据": "अनुसार",
    "整修": "सुधार",
    "是什么。": "क्या है।",
    "本": "यह",
    "某个": "किसी",
    "模特兒": "मॉडल",
    "模特": "मॉडल",
    "每年": "हर साल",
    "测量": "मापना",
    "界ต่าง": "सीमा",
    "界": "सीमा",
    "突变": "बदलाव",
    "经常": "अक्सर",
    "获得": "प्राप्त करना",
    "葫": "",
    "规划师": "योजनाकार",
    "这三": "ये तीन",
    "这个": "यह",
    "这": "यह",
    "重要": "महत्वपूर्ण",
    "。课堂": "। क्लासरूम",
    "。เขา": "। उसके",
    "。براہ": "। लेकिन",
    "。": "। ",
    "котором": "जिसमें",
    "которого": "जिसका",
    "которая": "जो",
    "которую": "जिसे",
    "которые": "जो",
    "происходит": "होता है",
    "это": "यह",
    "вам": "आपको",
    "ваши": "आपके",
    "алғашқы": "पहले",
    "ешкім": "कोई नहीं",
    "қори": "अंक",
    "זה": "यह",
    "الحالي": "वर्तमान में",
    "الذي": "जो",
    "وليس": "न कि",
    "اپنے": "अपने",
    "تاپقان": "पाया",
    "حتى": "यहाँ तक कि",
    "حتی": "यहाँ तक कि",
    "ساختन": "दोनों से",
    "سایر": "अन्य",
    "شروع": "शुरू",
    "شما": "आप",
    "غد": "कल",
    "كەسپىي": "पेशेवर",
    "لى臾": "",
    "مجبور": "मजबूर",
    "مختلف": "अलग",
    "نہیں": "नहीं",
    "پەقەت": "केवल",
    "چهار": "चार",
    "ارت": "",
    "हम\u09a0": "हम",
    "ह\u09a0": "हम",
    "\u09a0": "",
    "अ\u049bори": "अंक",
    "इन\u0aaeध्ये": "इनमें",
    "\u0aae": "",
    "विคอ\u0e2a": "वॉयस",
    "तो\u1793्हीं": "उसी",
    "\u1793": "",
    "กำหนด": "निर्धारित",
    "ก่อน": "पहले",
    "คริ": "",
    "คอ": "",
    "คุณต้อง": "आपको चाहिए",
    "จนกว่า": "जब तक",
    "จริง": "वास्तविक",
    "จริงๆ": "सचमुच",
    "ช่วยเหลือ": "मदद",
    "ทำอะไร": "क्या करता है",
    "ที่": "जो",
    "ปฏิเสध": "अस्वीकार",
    "ปฏิเสธ": "अस्वीकार",
    "ว่า": "कि",
    "สุดท้าย": "अंततः",
    "เขา": "वह",
    "เจอ": "सामना करेंगे",
    "เชื่อว่า": "मानते हैं कि",
    "เพื่อ": "के लिए",
    "เมื่อ": "जब",
}

# 2. Acronyms & initialisms acoustic spacing
ACRONYM_MAP = {
    "IRDAI": "I R D A I",
    "DPDPA": "D P D P A",
    "DPDP": "D P D P",
    "RBI": "R B I",
    "SEBI": "S E B I",
    "FDE": "F D E",
    "APIs": "A P Is",
    "API": "A P I",
    "LLMs": "L L Ms",
    "LLM": "L L M",
    "ML": "M L",
    "CRM": "C R M",
    "JSON": "J SON",
    "SQL": "S Q L",
    "HTTPS": "H T T P S",
    "HTTP": "H T T P",
    "REST": "Rest",
    "CEO": "C E O",
    "COO": "C O O",
    "CTO": "C T O",
    "IT": "I T",
    "IP": "I P",
    "OS": "O S",
    "NBFC": "N B F C",
    "EU": "E U",
    "OWASP": "O W A S P",
    "NIST": "N I S T",
    "RMF": "R M F",
    "CI/CD": "C I / C D",
    "CICD": "C I C D",
    "RAG": "R A G",
    "MCP": "M C P",
    "IaC": "I a C",
    "IAC": "I A C",
    "UI": "U I",
    "PRs": "P Rs",
    "PR": "P R",
    "B2B": "B 2 B",
    "B2C": "B 2 C",
    "SLA": "S L A",
    "SLOs": "S L Os",
    "SLO": "S L O",
    "SDKs": "S D Ks",
    "SDK": "S D K",
    "CLI": "C L I",
    "YAML": "Y A M L",
    "CSV": "C S V",
    "JWT": "J W T",
    "IAM": "I A M",
    "RBAC": "R B A C",
    "ABAC": "A B A C",
    "KPIs": "K P Is",
    "KPI": "K P I",
    "ERP": "E R P",
    "BCA": "B C A",
    "BSc": "B S c",
    "B.Com": "B C o m",
    "GPT": "G P T",
    "GenAI": "Gen A I",
    "AI": "A I",
    "AIs": "A Is",
}

# 3. Currency and number regexes
def normalize_currency_and_numbers(text):
    text = re.sub(r'₹\s*(\d+)\s*lakhs?', r'\1 लाख रुपये', text, flags=re.IGNORECASE)
    text = re.sub(r'₹\s*(\d+)\s*crores?', r'\1 करोड़ रुपये', text, flags=re.IGNORECASE)
    text = re.sub(r'₹\s*(\d+)', r'\1 रुपये', text)
    text = re.sub(r'\bpharmasi\b', 'फार्मा', text, flags=re.IGNORECASE)
    text = re.sub(r'\bअ adhesive\b', 'एक डिजिटल ग्लू (Adhesive)', text)
    text = re.sub(r'\bmanuelle\b', 'मैन्युअल', text, flags=re.IGNORECASE)
    text = re.sub(r'\baksidentenal\b', 'गलती से', text, flags=re.IGNORECASE)
    return text

# 4. Spoken Code Transformations
CODE_SPOKEN_MAP = {
    "def normalise_case(raw):": (
        "> *(ऑडियो व्याख्या)*: उदाहरण के लिए, जब आप `normalise_case` नाम का फ़ंक्शन बनाते हैं, तो आप एक साफ़ वादा कर रहे हैं: "
        "अगर इनपुट डेटा एक डिक्शनरी है, तो वह केस आई डी, स्टेटस और अमाउंट को वैलिडेट करके एक क्लीन रिकॉर्ड लौटाएगा। "
        "लेकिन अगर इनपुट डिक्शनरी नहीं है या केस आई डी खाली है, तो फ़ंक्शन तुरंत एक Value Error रेज़ करके प्रोसेस रोक देगा।"
    ),
    "case = {": (
        "> *(ऑडियो व्याख्या)*: जैसे डिक्शनरी में: केस आई डी A-1001, स्टेटस ओपन, अमाउंट 1250 रुपये, और प्रायोरिटी हाई — "
        "यह सब की-वैल्यू पेयर्स में ऑर्गनाइज़्ड रहता है।"
    ),
    "pending_cases = [": (
        "> *(ऑडियो व्याख्या)*: जैसे लिस्ट में: केस A-1001, A-1002, और A-1003 — एक सीक्वेंशियल क्रम में प्रोसेस होते हैं।"
    ),
    "valid_statuses = {": (
        "> *(ऑडियो व्याख्या)*: जैसे सेट में: ओपन, पेंडिंग, और क्लोज्ड — केवल यूनिक वैल्यूज़ रहती हैं, जिससे स्टेटस चेक तुरंत O(1) टाइम में हो जाता है।"
    ),
    "api_endpoint = (": (
        "> *(ऑडियो व्याख्या)*: जैसे टुपल में: A P I एंडपॉइंट यू आर एल और पोर्ट नंबर 443 — एक इम्यूटेबल पेयर बनाते हैं जिसे रनटाइम पर बदला नहीं जा सकता।"
    ),
    "def parse_amount(raw_amount):": (
        "> *(ऑडियो व्याख्या)*: जैसे इस फ़ंक्शन में: हम इनपुट को फ़्लोट में बदलने की कोशिश करते हैं, और अगर कोई टाइप एरर या वैल्यू एरर आता है, "
        "तो तुरंत एक डिस्क्रिप्टिव एरर मैसेज रेज़ करते हैं।"
    ),
    "def normalise_case(raw: dict) -> dict:": (
        "> *(ऑडियो व्याख्या)*: टाइप हिंट्स के साथ, फ़ंक्शन सिग्नेचर साफ़ बताता है कि यह एक डिक्शनरी लेता है और आउटपुट में भी डिक्शनरी लौटाता है।"
    ),
    "customers = {": (
        "> *(ऑडियो व्याख्या)*: कस्टमर डिक्शनरी में: हर कस्टमर आई डी के साथ उसका नाम और बिलिंग ईमेल मैप होता है, जिससे लुकअप सीधा और तेज़ रहता है।"
    ),
    "case_batch = [": (
        "> *(ऑडियो व्याख्या)*: बैच प्रोसेसिंग में: हम केसेस की लिस्ट पर लूप चलाकर एक-एक करके हर केस को प्रोसेस करते हैं।"
    ),
    "seen_ids = set()": (
        "> *(ऑडियो व्याख्या)*: डुप्लीकेशन रोकने के लिए: हम देखे गए आई डीज़ को एक सेट में रखते हैं, जिससे लिस्ट में केवल यूनिक केसेस ही फिल्टर होते हैं।"
    ),
    "API_CONTRACT = (": (
        "> *(ऑडियो व्याख्या)*: A P I कॉन्ट्रैक्ट में: एच टी टी पी मेथड POST, एंडपॉइंट पाथ, और कंटेंट-टाइप JSON एक फिक्स्ड टुपल में डिफाइंड होते हैं।"
    ),
    "interface CaseRecord {": (
        "> *(ऑडियो व्याख्या)*: TypeScript इंटरफ़ेस `CaseRecord` में: केस आई डी एक स्ट्रिंग होनी चाहिए, स्टेटस केवल ओपन, पेंडिंग या क्लोज्ड हो सकता है, और अमाउंट एक ऑप्शनल नंबर है।"
    ),
    "function parseCaseRecord(input: unknown): CaseRecord {": (
        "> *(ऑडियो व्याख्या)*: पार्सिंग फ़ंक्शन में: हम अज्ञात इनपुट की टाइप चेक करते हैं, हर फ़ील्ड को वैलिडेट करते हैं, और किसी भी अमान्य डेटा पर वैलिडेशन एरर फेंकते हैं।"
    ),
    "Subject: Fix zero-amount case rejection": (
        "> *(ऑडियो व्याख्या)*: कमिट मैसेज में: सब्जेक्ट साफ़ बताता है कि ज़ीरो अमाउंट वाले केस रिजेक्शन को फिक्स किया गया है, और बॉडी बताती है कि ऐसा क्यों हुआ।"
    ),
    "# Behaviour — survives a refactor": (
        "> *(ऑडियो व्याख्या)*: यूनिट टेस्ट में: हम यह टेस्ट करते हैं कि नॉन-न्यूमेरिक अमाउंट पर फ़ंक्शन वैल्यू एरर फेंकता है, जो कोड रिफ़ैक्टरिंग के बाद भी सिस्टम के सही व्यवहार को बनाए रखता है।"
    ),
    "Caller → endpoint → model provider": (
        "> *(ऑडियो व्याख्या)*: सर्विस फ़्लो में: कॉलर पहले एंडपॉइंट को रिक्वेस्ट भेजता है, एंडपॉइंट उसे मॉडल प्रोवाइडर तक राउट करता है, और टाइमआउट होने पर 503 सर्विस अनअवेलेबल एरर के साथ रिट्राय फ़्लैग लौटाता है।"
    ),
    "handler (routing)  →  service (logic)  →  provider (external": (
        "> *(ऑडियो व्याख्या)*: थ्री-लेयर आर्किटेक्चर: सबसे बाहर रूटिंग के लिए हैंडलर, बीच में बिज़नेस लॉजिक के लिए सर्विस, और आखिर में एक्सटर्नल वर्ल्ड से जुड़ने के लिए प्रोवाइडर लेयर होती है।"
    ),
    "# WRONG: blocking call inside async": (
        "> *(ऑडियो व्याख्या)*: एसिंक कोड में ब्लॉकिंग कॉल जैसे `time.sleep` पूरे इवेंट लूप को रोक देती है; सही तरीका है `asyncio.sleep` का उपयोग करना जो कंट्रोल को वापस इवेंट लूप को सौंपता है।"
    ),
    "# RIGHT: non-blocking — yields control": (
        "> *(ऑडियो व्याख्या)*: नॉन-ब्लॉकिंग एसिंक कॉल कंट्रोल वापस सौंपती है, जिससे दूसरे टास्क बैकग्राउंड में बिना रुकावट चल सकते हैं।"
    ),
    "sem = asyncio.Semaphore(10)": (
        "> *(ऑडियो व्याख्या)*: सेमाफ़ोर का उपयोग करके: हम कॉन्करेंट कॉल्स की संख्या को अधिकतम दस तक सीमित करते हैं, ताकि डाउनस्ट्रीम सर्विस ओवरलोड न हो।"
    ),
    "def create_case(payload, idempotency_key: str):": (
        "> *(ऑडियो व्याख्या)*: आइडमपोटेंसी फ़ंक्शन में: अगर रिक्वेस्ट की की पहले से स्टोर में मौजूद है, तो पुराना रिस्पॉन्स दोबारा लौटा दिया जाता है ताकि डुप्लीकेट केस न बने।"
    ),
    "# Wrong: everyone retries at the same instant": (
        "> *(ऑडियो व्याख्या)*: रिट्राय में सभी का एक ही समय पर रिक्वेस्ट भेजना गलत है; सही तरीका है फुल जिटर के साथ एक्सपोनेंशियल बैकऑफ़ अपनाना।"
    ),
    "application  →  gateway (routing table)  →  provider A": (
        "> *(ऑडियो व्याख्या)*: गेटवे राउटिंग में: एप्लिकेशन रिक्वेस्ट पहले गेटवे को जाती है, जो राउटिंग टेबल के आधार पर प्रोवाइडर A, B या सेल्फ़-होस्टेड मॉडल को कॉल करता है।"
    ),
    "Wish:      \"is case ko accurate": (
        "> *(ऑडियो व्याख्या)*: अनस्ट्रक्चर्ड विश की तुलना में स्पष्ट टास्क स्पेसिफिकेशन यह तय करता है कि इनपुट क्या है, आउटपुट फ़ॉर्मैट क्या है, और किन कंस्ट्रेंट्स का पालन करना है।"
    ),
    "Positive: \"Button does nothing on click\"": (
        "> *(ऑडियो व्याख्या)*: इन-कॉन्टेक्स्ट एग्ज़ांपल्स में: हम मॉडल को पॉज़िटिव और नेगेटिव उदाहरण देकर सिखाते हैं कि कौन सा इनपुट बग है और कौन सा फ़ीचर रिक्वेस्ट।"
    ),
    "@tool": (
        "> *(ऑडियो व्याख्या)*: टूल डेकोरेटर के साथ: फ़ंक्शन मॉडल को एक स्पष्ट डॉकस्ट्रिंग और टाइप हिंट्स के साथ टूल के रूप में उपलब्ध कराया जाता है।"
    ),
    "Thought: Customer ka refund eligible hai": (
        "> *(ऑडियो व्याख्या)*: रीएक्ट (ReAct) लूप में: एजेंट पहले थॉट बनाता है, फिर टूल एक्शन लेता है, ऑब्ज़र्वेशन देखता है, और अंत में फ़ाइनल उत्तर देता है।"
    ),
    "Indian ERP ──→ integration service ──→ hosted analytics": (
        "> *(ऑडियो व्याख्या)*: डेटा पाइपलाइन में: ऑन-प्रेमाइज़ ई आर पी से डेटा इंटीग्रेशन सर्विस के ज़रिए होस्टेड एनालिटिक्स A P I तक सुरक्षित रूप से पहुँचता है।"
    ),
    "POST /dispatches/D-4471/confirm": (
        "> *(ऑडियो व्याख्या)*: वर्ज़निंग और कॉन्करेंसी में: अपडेट रिक्वेस्ट में एक्सपेक्टेड वर्ज़न भेजा जाता है ताकि दो प्रोसेस एक साथ एक ही रिकॉर्ड को ओवरराइट न करें।"
    ),
    "def get_invoice(request):": (
        "> *(ऑडियो व्याख्या)*: मल्टी-टेनेंट सुरक्षा में: टेनेंट आई डी कभी भी क्लाइंट इनपुट से नहीं मानी जाती, बल्कि सत्यापित टोकन से निकाल कर डेटाबेस क्वेरी में बाइंड की जाती है।"
    ),
    "CREATE POLICY tenant_isolation ON invoices": (
        "> *(ऑडियो व्याख्या)*: डेटाबेस स्तर पर रो-लेवल सिक्योरिटी: टेनेंट आइसोलेशन पॉलिसी यह सुनिश्चित करती है कि केवल करंट टेनेंट का ही डेटा लोड हो सके।"
    ),
    "def assert_seam_shape(auth_response, expected_shape):": (
        "> *(ऑडियो व्याख्या)*: सीम वैलिडेशन में: हम ऑथेंटिकेशन रिस्पॉन्स की हर की और टाइप की अपेक्षित आकार से तुलना करते हैं और किसी भी विचलन पर स्पष्ट असर्शन एरर उठाते हैं।"
    ),
    "More work → More people → More management": (
        "> *(ऑडियो व्याख्या)*: पारंपरिक एंटरप्राइज में: अधिक काम का मतलब अधिक लोग, अधिक मैनेजमेंट, और अधिक लागत है। ज्ञान व्यक्तियों में सीमित रहता है। "
        "जबकि ऑटोनॉमस एंटरप्राइज में: अधिक काम से गहरा संदर्भ बनता है, बेहतर A I निर्णय होते हैं, और ज्ञान सिस्टम के साथ कंपाउंड होता है।"
    )
}

# 5. Roman Hinglish to Devanagari Lexicon (Excludes English colliding words like is, in, to, main, the, do, etc.)
HINGLISH_TO_DEV = {
    "yeh": "यह", "woh": "वह", "hai": "है", "hain": "हैं", "tha": "था", "thi": "थी", "thii": "थी",
    "aur": "और", "lekin": "लेकिन", "magar": "मगर", "balki": "बल्कि", "kyunki": "क्योंकि", "isliye": "इसलिए",
    "agar": "अगर", "toh": "तो", "karta": "करता", "karti": "करती", "karte": "करते", "karna": "करना",
    "karne": "करने", "karo": "करें", "kiya": "किया", "kiye": "किए", "hota": "होता", "hoti": "होती",
    "hote": "होते", "hona": "होना", "hone": "होने", "hoga": "होगा", "hogi": "होगी", "honge": "होंगे",
    "honi": "होनी", "hua": "हुआ", "hue": "हुए", "hui": "हुई", "sakta": "सकता", "sakti": "सकती",
    "sakte": "सकते", "chahiye": "चाहिए", "raha": "रहा", "rahe": "रहे", "rahi": "रही", "jaata": "जाता",
    "jaati": "जाती", "jaate": "जाते", "jaana": "जाना", "gaya": "गया", "gaye": "गए", "gayi": "गई",
    "aata": "आता", "aati": "आती", "aate": "आते", "aana": "आना", "aaya": "आया", "aaye": "आए",
    "aayi": "आई", "deta": "देता", "deti": "देती", "dete": "देते", "dena": "देना", "diya": "दिया",
    "diye": "दिए", "dega": "देगा", "degi": "देगी", "denge": "देंगे", "leta": "लेता", "leti": "लेती",
    "lete": "लेते", "lena": "लेना", "liya": "लिया", "liye": "लिए", "lega": "लेगा", "legi": "लेगी",
    "lenge": "लेंगे", "rakhta": "रखता", "rakhti": "रखती", "rakhte": "रखते", "rakhna": "रखना",
    "rakha": "रखा", "banta": "बनता", "banti": "बनती", "bante": "बनते", "banna": "बनना",
    "banane": "बनाने", "banaya": "बनाया", "chalta": "चलता", "chalti": "चलती", "chalte": "चलते",
    "chalna": "चलना", "chala": "चला", "seekhta": "सीखता", "seekhti": "सीखती", "seekhte": "सीखते",
    "seekhna": "सीखना", "seekha": "सीखा", "samajhta": "समझता", "samajhti": "समझती", "samajhte": "समझते",
    "samajhna": "समझना", "samjha": "समझा", "jaanta": "जानता", "jaanti": "जानती", "jaante": "जानते",
    "jaanna": "जानना", "batata": "बताता", "batati": "बताती", "batate": "बताते", "batana": "बताना",
    "bataya": "बताया", "dekhta": "देखता", "dekhti": "देखती", "dekhte": "देखते", "dekhna": "देखना",
    "dekha": "देखा", "puchta": "पूछता", "puchte": "पूछते", "puchne": "पूछने", "pucha": "पूछा",
    "sochta": "सोचता", "sochte": "सोचते", "sochna": "सोचना", "sochne": "सोचने", "socha": "सोचा",
    "milta": "मिलता", "milti": "मिलती", "milte": "मिलते", "milna": "मिलना", "mila": "मिला",
    "ka": "का", "ki": "की", "ke": "के", "ko": "को", "se": "से", "par": "पर", "pe": "पर", "mein": "में",
    "kya": "क्या", "kyun": "क्यों", "kaise": "कैसे", "kab": "कब", "kahan": "कहाँ", "kaun": "कौन",
    "kaunsa": "कौन सा", "kaunsi": "कौन सी", "kaunse": "कौन से", "kiska": "किसका", "kiske": "किसके",
    "kiski": "किसकी", "kisi": "किसी", "kuch": "कुछ", "koi": "कोई", "sabse": "सबसे", "zyada": "ज़्यादा",
    "ziyada": "ज़्यादा", "kam": "कम", "bahut": "बहुत", "bohot": "बहुत", "thoda": "थोड़ा", "thodi": "थोड़ी",
    "thode": "थोड़े", "sirf": "सिर्फ़", "kewal": "केवल", "bhi": "भी", "hi": "ही", "tak": "तक",
    "saath": "साथ", "bina": "बिना", "pehle": "पहले", "baad": "बाद", "aage": "आगे", "peeche": "पीछे",
    "upar": "ऊपर", "neeche": "नीचे", "andar": "अंदर", "bahar": "बाहर", "paas": "पास", "door": "दूर",
    "beech": "बीच", "tarah": "तरह", "jaise": "जैसे", "matlab": "मतलब", "kaaran": "कारण", "fark": "फ़र्क",
    "asli": "असली", "sahi": "सही", "galat": "गलत", "bada": "बड़ा", "bade": "बड़े", "badi": "बड़ी",
    "chhota": "छोटा", "chhoti": "छोटी", "chhote": "छोटे", "naya": "नया", "naye": "नए", "nayi": "नई",
    "purana": "पुराना", "purane": "पुराने", "purani": "पुरानी", "zaroori": "ज़रूरी", "zaroorat": "ज़रूरत",
    "shuruat": "शुरुआत", "khatam": "खत्म", "poora": "पूरा", "poore": "पूरे", "poori": "पूरी",
    "fayda": "फ़ायदा", "nuksan": "नुकसान", "khatra": "ख़तरा", "aapko": "आपको", "aapka": "आपका",
    "aapke": "आपके", "aapki": "आपकी", "aapse": "आपसे", "mujhe": "मुझे", "mera": "मेरा", "mere": "मेरे",
    "meri": "मेरी", "mujhse": "मुझसे", "humein": "हमें", "hamara": "हमारा", "hamare": "हमारे",
    "hamari": "हमारी", "humse": "हमसे", "iska": "इसका", "iske": "इसके", "iski": "इसकी", "uska": "उसका",
    "uske": "उसके", "uski": "उसकी", "inka": "इनका", "inke": "इनके", "inki": "इनकी", "unka": "उनका",
    "unke": "उनके", "unki": "उनकी", "ismein": "इसमें", "usmein": "उसमें", "inmein": "इनमें",
    "unmein": "उनमें", "isse": "इससे", "usse": "उससे", "inse": "इनसे", "unse": "उनसे", "apna": "अपना",
    "apne": "अपने", "apni": "अपनी", "khud": "खुद", "jismein": "जिसमें", "jiska": "जिसका", "jiske": "जिसके",
    "jiski": "जिसकी", "jisse": "जिससे", "jinhe": "जिन्हें", "unhe": "उन्हें", "ek": "एक", "dono": "दोनों",
    "teeno": "तीनों", "charo": "चारों", "tin": "तीन", "teen": "तीन", "chaar": "चार", "paanch": "पाँच",
    "chheh": "छह", "saat": "सात", "aath": "आठ", "nau": "नौ", "dus": "दस", "das": "दस", "lakh": "लाख",
    "crore": "करोड़", "nahi": "नहीं", "nahin": "नहीं", "ja": "जा", "kar": "कर", "wala": "वाला",
    "wale": "वाले", "wali": "वाली", "ab": "अब", "gehre": "गहरे", "jahan": "जहाँ", "wahan": "वहाँ",
    "yahan": "यहाँ", "jisne": "जिसने", "jispar": "जिस पर", "ispar": "इस पर", "uspar": "उस पर",
    "karenge": "करेंगे", "dekhange": "देखेंगे", "samjhenge": "समझेंगे", "batayenge": "बताएंगे",
    "seekhenge": "सीखेंगे", "aayega": "आएगा", "aayegi": "आएगी", "aayenge": "आएंगे", "jaayega": "जाएगा",
    "jaayegi": "जाएगी", "jaayenge": "जाएंगे", "rahega": "रहेगा", "rahegi": "रहेगी", "rahenge": "रहेंगे",
    "sakega": "सकेगा", "sakegi": "सकेगी", "sakenge": "सकेंगे", "chahta": "चाहता", "chahti": "चाहती",
    "chahte": "चाहते", "sawal": "सवाल", "jagah": "जगह", "tareeqa": "तरीक़ा", "faisla": "फ़ैसला",
    "shamil": "शामिल", "maujood": "मौजूद", "sambhav": "संभव", "aasan": "आसान", "mushkil": "मुश्किल",
    "khatarnak": "ख़तरनाक", "mahsoos": "महसूस", "lagta": "लगता", "lagti": "लगती", "lagte": "लगते",
    "laga": "लगा", "rakhein": "रखें", "dekhein": "देखें", "samjhein": "समझें", "karein": "करें",
}

def convert_token(token):
    # Regex without \. inside word group so periods fall into suffix
    match = re.match(r'^([\W_]*?)([a-zA-Z0-9_\-]+)([\W_]*)$', token)
    if not match:
        return token
    prefix, word, suffix = match.groups()
    lower_w = word.lower()
    
    # Acronym check (case-sensitive)
    if word in ACRONYM_MAP:
        return f"{prefix}{ACRONYM_MAP[word]}{suffix}"
    
    # Roman Hinglish check
    if lower_w in HINGLISH_TO_DEV:
        dev = HINGLISH_TO_DEV[lower_w]
        if suffix == '.':
            suffix = '।'
        elif suffix == '..':
            suffix = '। '
        elif suffix == '...':
            suffix = '... '
        return f"{prefix}{dev}{suffix}"
    
    return token

def process_prose_line(line):
    # Skip headers, branch cues, and markdown blockquotes that are instructions
    if line.startswith("#") or line.startswith("[BRANCH:") or line.startswith("→"):
        return line
    
    tokens = re.split(r'(\s+)', line)
    out = []
    for t in tokens:
        if t.isspace() or not t:
            out.append(t)
        else:
            out.append(convert_token(t))
    return "".join(out)

def process_file(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        full_text = f.read()

    # Split into YAML frontmatter and markdown body
    parts = full_text.split("---", 2)
    if len(parts) >= 3:
        frontmatter = parts[1]
        body = parts[2]
    else:
        frontmatter = ""
        body = full_text

    # Step 1: Replace foreign artifacts in body
    for k in sorted(FOREIGN_REPLACEMENTS.keys(), key=len, reverse=True):
        body = body.replace(k, FOREIGN_REPLACEMENTS[k])

    # Step 2: Code-to-Speech Transformation in body
    def replace_code_block(match):
        code_text = match.group(1).strip()
        for key_sig, spoken_text in CODE_SPOKEN_MAP.items():
            if key_sig in code_text:
                return spoken_text + "\n"
        lines = [l.strip() for l in code_text.splitlines() if l.strip() and not l.strip().startswith("#")]
        first_line = lines[0] if lines else "कोड ब्लॉक"
        return f"> *(ऑडियो व्याख्या)*: कोड ब्लॉक में परिभाषित लॉजिक (`{first_line}`) सिस्टम के लिए एक सख्त नियम और डेटा कॉन्ट्रैक्ट स्थापित करता है।\n"

    body = re.sub(r'```[a-zA-Z]*\n(.*?)```', replace_code_block, body, flags=re.DOTALL)

    # Step 3: Normalize currency and special numbers in body
    body = normalize_currency_and_numbers(body)

    # Step 4: Expand acronyms in body
    for acr, spaced in ACRONYM_MAP.items():
        body = re.sub(r'\b' + re.escape(acr) + r'\b', spaced, body)

    # Step 5: Convert Roman Hinglish line by line in body
    processed_lines = []
    for line in body.splitlines(keepends=True):
        processed_lines.append(process_prose_line(line))

    final_body = "".join(processed_lines)

    # Step 6: Fix common sentence endings and punctuation
    final_body = re.sub(r'([\u0900-\u097f])\s*\.\s*(?=\n|[A-Z\u0900-\u097f])', r'\1। ', final_body)
    final_body = re.sub(r'।\s*।', '।', final_body)

    # Final cleanup of any stray foreign script characters
    # Non-ASCII, non-Devanagari, non-standard punctuation regex
    leftover_foreign = re.compile(r"[\u4e00-\u9fff\u3040-\u30ff\uac00-\ud7af\u0400-\u04ff\u0590-\u05ff\u0600-\u06ff\u0e00-\u0e7f\u0f00-\u0fff\u1780-\u17ff\u1800-\u18af\u0b80-\u0bff\u0980-\u09ff\u0a80-\u0aff\u3000-\u303f\uff00-\uffef]")
    final_body = leftover_foreign.sub("", final_body)

    # Recombine frontmatter and body
    if frontmatter:
        final_content = f"---{frontmatter}---{final_body}"
    else:
        final_content = final_body

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(final_content)

def main():
    hi_scripts = sorted(glob.glob("03_Verticals/03_MindFleet-Academy-Platform/06_Tutor-Scripts/**/HI/*.md", recursive=True))
    print(f"Starting improvisation on {len(hi_scripts)} Hindi scripts...")
    for idx, path in enumerate(hi_scripts):
        if "COMMON" in path:
            continue
        process_file(path)
        print(f"[{idx+1}/{len(hi_scripts)}] Improvised: {os.path.basename(path)}")
    print("All Hindi tutor scripts successfully improvised!")

if __name__ == "__main__":
    main()
