---
title: FDE-F1.1.1 — Python as an Integration Language — Tutor Script (Hindi)
lesson_id: FDE-F1.1.1
strand: F1
strand_title: "Foundations and Core Engineering"
sequence: 1
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F1, Unit 1, Lesson 1
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F1-Foundations-and-Core-Engineering/F1.1.1_Python-as-an-Integration-Language.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# Tutor Script — FDE-F1.1.1: Python as an Integration Language (Hindi)

> **What this script does:** Voice tutor teaching FDE Strand F1, Unit 1, Lesson 1 — Python as an Integration Language. Conversational one-on-one teaching style in Hindi. Code examples are in English.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle.

---

## MAIN SCRIPT

### Opening — The Glue That Connects Everything

मान लीजिए आप किसी कंपनी में काम करते हैं जहाँ पंद्रह अलग-अलग सॉफ्टवेयर सिस्टम उपयोग में हैं। एक 2014 का केस मैनेजमेंट सिस्टम है। दूसरा दिल्ली में बैठे सर्वर पर चलने वाला बिलिंग सिस्टम है। कोई व्यक्ति manuelle रूप से बनाए रखता है एक स्प्रेडशीट है। सेल्स टीम पूरी तरह से भरोसा रखती है एक CRM है। और फिर पिछले साल किसी ने जोड़ा एक AI सिस्टम है। इन System में से कोई भी दूसरे से बात करने के लिए डिज़ाइन नहीं किया गया था। लेकिन आपका काम — एक FDE, Forward-Deployed Engineer के रूप में — यह है कि आप इन System को साथ में काम करने लगें।

यहीं पर Python आता है। AI मोडल को ज़रा से बनाते के लिए भाषा के रूप में नहीं। अगले बड़े ऐप को बनाने के लिए भाषा के रूप में नहीं। Python वह अ adhesive है जो असंगत System को जोड़ता है। और इस पहली पाठ में, हमঠ तय करेंगे कि इसका मतलब exactly क्या है और यह为什么 ज़रूरी है।

[BRANCH: "अ adhesive का मतलब क्या है? Python true में क्या कर रहा है?"]
→ Alternative 1: Analogy

### Python as Honest About What It Promises

एक विरोधाभासी बात से شروع करता हूँ। Python ईमानदार है। और मैं इसे तकनीकी रूप से कह रहा हूँ।

जब आप Python लिखते हैं, भाषा आपको कुछ नहीं prometheus — वह आपको prometheus नहीं कर सकता它的 promise नहीं करता। जब आप एक फ़ंक्शन लिखते हैं जो एक number लेता है और aksidentenal रूप से एक string प्राप्त करता है, Python pretend नहीं करता कि यह काम कर गया। यह एक exception उठाता है। यह ज़ोर से कहता है कि कुछ गलत हुआ। इसे वह भाषाओं से compare करें जो silently आपके types को बदलती हैं — आपके फाइनांशल रिपोर्ट में numbers अқори Eastक ekatra हो सकते हैं, conversion के एक महीने बाद तक problem पता नहीं चलता।

यह ईमानदारी Python को integration के लिए useful बनाती है। जब आप System को जोड़ रहे हैं जो कुछ भी में agree नहीं करते — data formats में नहीं, error handling में नहीं, या "customer" का मतलब क्या हैइसमें भी — आपको एक भाषा चाहिए जो ज़ोर से fail करे न कि silently fail करे। Python यही करता है।

यह एक सा उदाहरण है। यह वह प्रकार का फ़ंक्शन है जिसे आप एक FDE के रूप में बार-बार लिखेंगे:

```python
def normalise_case(raw):
    """Take a messy case record from an upstream system and return a clean one."""
    if not isinstance(raw, dict):
        raise ValueError("Case record must be a dictionary")
    
    case_id = raw.get("case_id")
    if not case_id or not isinstance(case_id, str):
        raise ValueError("case_id must be a non-empty string")
    
    status = raw.get("status", "open")
    if status not in ("open", "pending", "closed"):
        raise ValueError(f"status must be one of: open, pending, closed; got: {status}")
    
    amount = raw.get("amount")
    if amount is not None:
        amount = float(amount)  # This might fail — and that's the point
    
    return {
        "case_id": case_id.strip(),
        "status": status,
        "amount": amount,
    }
```

is functionทำอะไร करता है זה ध्यान दें। यह एक system से input लेता है जो आपके साथ कुछ भी agree नहीं करता。 यह हर field की जाँच करता है। यह error उठाता है jika कुछ गलत है। और यह एक साफ़, predictable output देता है которого downstream code भरोसा कर सकता है।

यह है एक FDE के रूप में شما करेंगे एक एक integration problem का समाधान — एक बार जब एक system का data another system की expectations से मेल नहीं खाता — एक function like this writing के द्वारा solved किया जाता है।

### Functions Are Contracts

आपको एक तरीका बताता हूँ जो आपके द्वारा build किया जाने वाला हर system को shape करेगा: **a function is a contract**.

जब आप `def normalise_case(raw):` लिखते हैं, आप एक promise कर रहे हैं: "अगर आप मुझे एक dictionary देते हैं, मैं आपको एक साफ़ case record वापस दूँगा। अगर आप मुझे कोई और चीज़ देते हैं, मैं error उठूँगा।" वह promise — वह contract — आपके code में सबसे महत्वपूर्ण चीज़ है। function के भीतर implementation नहीं। वही contract है।

क्यों? क्योंकि implementation बदल सकता है। आप तीन महीने बाद एक नए field को handle करने के लिए function को rewrite कर सकते हैं। लेकिन अगर contract वही रहता है — अगर यह अभी भी dictionary लेता है और एक साफ़ record देता है — तो यह function को call करने वाला सब कुछ continue करता है। contract ही stable हिस्सा है। implementation वह हिस्सा है जिसे बदलने की अनुमति है।

यह वही principle F1.1.2 में कार्य करता है, जहाँ आप TypeScript interfaces के बारे में जानेंगे। वहाँ, types contract को describe करते हैं लेकिन enforce नहीं करते। यहाँ Python में, function का वास्तविक behavior — इसकी जाँचें और exceptions — वही enforcement है। भाषा आपको tools देती है contract को real बनाने के लिए।

### Data Structures: The Right Tool for the Right Job

Python आपको चार data structures देता है。 वे几乎所有 integration tasks को cover करेंगे जो आपเจอ करेंगे। मैं इन्हें जल्द से जल्द बताता हूँ, क्योंकि कौन सा उपयोग करें यह एक daily decision है।

**Dictionaries** — key-value pairs, एक filing cabinet की तरह जहाँ हर folder पर एक label है। यह वही इस्तेमाल है जब आप एक नाम से कुछ ढूँढना चाहते हैं: customer ID से key किया गया customer record, configuration file setting name से key किया गया।

```python
case = {
    "case_id": "A-1001",
    "status": "open",
    "amount": 1250.00,
    "priority": "high"
}
```

**Lists** — ordered sequences, एक queue की तरह जहाँ लोग restens sont。 यह वही इस्तेमाल है जब order ज़रूरी है और आपको items को एक एक करके process करने की आवश्यकता है।

```python
pending_cases = ["A-1001", "A-1002", "A-1003"]
```

**Sets** — unordered collections जहाँ duplicates impossible हैं, एक crowd की तरह जहाँ कोई दो बार नहीं दिखाई देता। यह वही इस्तेमाल है जब आपको membership quickly check करने या duplicates हटाने की आवश्यकता है।

```python
valid_statuses = {"open", "pending", "closed"}
if status in valid_statuses:  # This check is fast — O(1)
    ...
```

**Tuples** — immutable sequences, एक written contract की तरह जो बदला नहीं जा सकता। यह वही इस्तेमाल है fixed records के लिए जो नहीं बदलना चाहिए: coordinates, RGB values, a configuration that's been locked in.

```python
api_endpoint = ("https://api.example.com", 443)
```

मात्रा" key insight: हर structure का एक job है। Dictionaries lookups के लिए। Lists order के लिए। Sets uniqueness के लिए। Tuples immutability के लिए। जब आप integration design कर रहे हैं, पहला सवाल经常 है: "data की shape क्या है?" और उस सवाल का उत्तर अक्सर这 चार structures में से एक mapping करता है。

[BRANCH: "चौधा structures का उपयोग कब करेंगे इसका एक real example दिखा सकते हैं?"]
→ Alternative 2: Examples

### Exceptions: Control Flow You Actually Want

अधिकांश introductory programming courses में, exceptions को "errors" के रूप में सिखाया जाता है — चीज़ें जो गलत होती हैं। लेकिन production integration code में, exceptions आपके primary tools में से एक हैं। यह वही तरीका है जिससे आप flow को control करते हैं: "रुको, यह input गलत है, और मैं आगे बढ़ने से इनकार करता हूँ।"

यह वह pattern है जिसे आप लगातार इस्तेमाल करेंगे:

```python
def parse_amount(raw_amount):
    try:
        return float(raw_amount)
    except (TypeError, ValueError):
        raise ValueError(f"amount must be a number or numeric string; got: {raw_amount!r}")
```

वह `try/except` block महत्वपूर्ण चीज़ कर रहा है। यह input को convert करने की कोशिश कर रहा है, और अगर conversion fail हो — jika input एक number के लिए "twelve" है — तो यह failure को catch करता है और एक स्पष्ट error उठाता है。 caller को एक संदेश मिलता है जो exactly बताता है क्या गलत हुआ, raw type error के बजाय जो कहता है "string को float में बदल नहीं सके।"

यह वह validation pattern है जिसे आप हर integration boundary में इस्तेमाल करेंगे। आप risky operation को try block में wrap करते हैं, आप विशेष failures को catch करते हैं जिन्हें आप expect करते हैं, और आप एक स्पष्ट error उठाते हैं जो caller को बताता है क्या सुधारना है。 यह वह तरीका है चेहरा silent failures को रोकना है — वह प्रकार का जहाँ एक system bad input को accept करता है, garbage output बनाता है, और ешкім six months तक notice नहीं करताจนกว่า एक auditor löytää।

### Type Hints: Describe, Don't Enforce

Python में type hints हैं। वे इस तरह दिखते हैं:

```python
def normalise_case(raw: dict) -> dict:
    ...
```

Type hints बताते हैं कि आप किस types की expectation रखते हैं। IDE को você लिखते समय mistake catch करने में मदद करते हैं। अन्य developers को आपके code को समझने में मदद करते हैं। लेकिन यहां critical चीज़: **type hints runtime में enforce नहीं होते**। वे documentation हैं जिसका compiler आपको मदद करने के लिए उपयोग करता है, लेकिन Python khi code run करता है their check नहीं करता。

यह वही पाठ है जो आप F1.1.2 में TypeScript के साथ सीखेंगे। एक TypeScript interface एक shape को describe करता है लेकिन runtime में validate नहीं करता。 Python type hints वही करते हैं。 वे describe करते हैं, enforce नहीं करते।

तो enforced क्या होता है? function के भीतर वास्तविक code — `isinstance` checks, `try/except` blocks, `if not case_id` conditions。 वे ही enforcement हैं। type hints describe हैं。 आपको दोनों की आवश्यकता है: description帮助您 और आपके team के लिए, और enforcement bad input से protection के लिए।

### The Three Failure Modes

Integration code fail होने के तीन तरीके हैं, और वे सभी एक ही theme के variations हैं: कुछ गलत है, और किसी ने noticed नहीं किया。

**Failure mode 1: Silent reshaping.** System input को accept करता है और transform करता है बिना किसी को realize करने के कि shape बदल गया है。 "1250" नामक string number बन जाता है, और某个 steder downstream, एक रिपोर्ट которая expected थी string को अब number मिलता है और गलत format होती है। data flowed, लेकिन गलत है.

**Failure mode 2: Unvalidated input को Trusting.** System एक upstream system से input लेता है और सीधे उपयोग करता है, मानकर कि यह सही है. upstream system `case_id` एक integer के रूप में भेजता है string के बजाय. System इसे store करता है, queries करता है, और वापस देता है. अब system which expects a string तोड़ देता है, लेकिन breakage invisible है क्योंकि integer "works" लगता है.

**Failure mode 3: Unreadable code.** Code काम करता है — तकनीकी रूप से — लेकिन कोई भी नहीं समझ सकता कि यह क्या कर रहा है. `process()` नामक एक function, `data` लेता है, इसे twenty स्थानों पर modifies करता है, और एक result देता है. जब कुछ break होता है, कोई debug नहीं कर सकता क्योंकि उन्हें नहीं पता कि function को क्या करने की कोशिश कर रहा था.

इन तीनों failures को इस पाठ सिखाने वाला discipline रोकता है: boundary पर validate करें, स्पष्ट function names का उपयोग करें, और code लिखें जो अपने purpose को describe करता है. Python आपको tools देता है. discipline आपका है.

### What This Means for You as an FDE

यह बड़ा picture है. आपको organizations में drop किया जाएगा vilka खंड different लोगों ने, different समय पर, different assumptions के साथ system बनाए हैं. आपका काम है कि आप इन system को互相 बात करने लगें. और tool जिसे आप इसके लिए उपयोग करेंगे — इस programme में, और अधिकांश real FDE work में — Python है.

लेकिन bukan इसलिए क्योंकि Python AI build करने के लिए best language है. क्योंकि Python everything else में good enough है. यह JSON parse कर सकता है. यह HTTP APIs call कर सकता है. यह databases manipulate कर सकता है. यह files पढ़ सकता है. यह exceptions handle कर सकता है. और यह ये सब करते हुए fails loudly khi कुछ गलत है.

司马ற்ற पाठ में पैदा किए जा रहे skill "Python सीखना" नहीं है. यह सोचना सीखना है code को contracts के set के रूप में — functions yang promises करते हैं कि विशिष्ट inputs विशिष्ट outputs देंगे, और जब promises का उल्लंघन होता है तो loudly break करेंगे. वह mindset है जो एक FDE को effective बनाता है, और यह है coordinate F1 के हर पाठ का आधार.

### Closing — What to Think About Before Lesson 2

Before we close, तीन सवाल जो सोचने के लिए हैं:

1. Python का "fail loudly" philosophy integration work के लिए एक advantage क्यों है, silently types convert करने वाले भाषाओं के साथ compare करते समय?
2. type hint और वास्तविक validation के बीच क्या अंतर है? आपको दोनों की आवश्यकता क्यों है?
3. एक real system का नाम दें जहाँ bad input silently accept किया गया था और बाद में problems हो गए.

Before Lesson 2 — F1.1.2, TypeScript and JSON Contracts — इसे सोचें: हमने刚刚 बताया कि Python its promises के बारे में कितना ईमानदार है. लेकिन Python type hints runtime में कुछ भी enforce नहीं करते. TypeScript और भी convincing है — इसकी interfaces guarantees जैसे लगते हैं. तो एक TypeScript system external source से JSON प्राप्त करता है तो क्या होता है? यह वह सवाल है जो आने वाला पाठ का उत्तर देगा.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "अ adhesive का मतलब क्या है? Python true में क्या कर रहा है?"
> **Purpose:** Explain Python's role as an integration language using a physical-world analogy.
> **Duration:** ~2 min

Python को एक न ministre के रूप में imagine करें — एक diplomacy summit पर बैठा एक interpreter.

जापान से representative, Brazil से representative, और Germany से representative है। उनमें से कोई भी उ same language नहीं बोलता। वे उ same currency नहीं उपयोग करते। वे उ same customs नहीं रखते कि एक forma agreement कैसे दिखता है। लेकिन उन्हें एक deal reach करनी है.

interpreter क्या करना चाहिए decide नहीं करता। interpreter कोई नयी चीज़ create नहीं करता। interpreter का job है कि ensure किया जाए कि जब जापान का representative कुछ कहता है, Brazil का representative exactly समझता है क्या कहा गया — approximately नहीं, "close enough" नहीं, बल्कि exactly. और जब जापान का representative ambiguous कहता है, interpreter and ساختنबर ask करता है clarification के लिए बजाय guesing.

यह वही है जो Python enterprise में करता है। यह systems को replace नहीं करता whichो connect करता है. यह data को decide नहीं करता क्या होना चाहिए. यह disagreement systems के बीच interprete करता है — formats, types, error handling, field names के बारे में. और जब input गलत है, Python raising exception करता है बजाय silently guesing. interpreter pretend नहीं करता कि वह कुछ समझता है जो वह नहीं समझता. यह रुकता है और flag करता है.

मैंने जो function आपको दिखाया — `normalise_case` — एक interpreter है. यह एक system से message लेता है और ensure करता है कि यह दूसरे system द्वारा सही से understood है. और其内部的 जाँचें interpreter का "you meant this?" पूछना हैbefore proceeding.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "चौधा structures का उपयोग कब करेंगे इसका एक real example दिखा सकते हैं?"
> **Purpose:** Concrete examples of when to use dictionaries, lists, sets, and tuples in integration work.
> **Duration:** ~2 min

यहाँ real FDE work से चार scenarios हैं, और किस structure का उपयोग करेंगे:

**Scenario 1: Key से Lookup.** आपका billing system payment gateway से payment notification प्राप्त करता है. notification में `transaction_id`, `amount`, और `status` है.คุณต้อง look up करना है कि यह transaction किस customer का है, `customer_id` का उपयोग करते हुए जो transaction metadata में है. आप customer records को dictionary keyed by `customer_id` में store करते हैं:

```python
customers = {
    "C-001": {"name": "Acme Corp", "email": "billing@acme.com"},
    "C-002": {"name": "Beta LLC", "email": "ap@beta.com"},
}
customer = customers.get(customer_id)
```

**Scenario 2: Order ज़रूरी.** आप upstream system से case records के batch को process कर रहे हैं. order ज़रूरी है क्योंकि हर record previous को reference करता है — record 2 record 1 को modifies करता है, record 3 record 2 को confirm करता है. आपइन्हें list में store करते हैं और order में process करते हैं:

```python
case_batch = [case_001, case_002, case_003]
for case in case_batch:
    process(case)
```

**Scenario 3: Uniqueness ज़रूरी.** आप तीन अलग-अलग upstream systems से case records प्राप्त कर रहे हैं, और उन्हें एक single view में merge करना है. कुछ records multiple systems में appear करते हैं — आपको deduplicate की आवश्यकता है. आप प्रत्येक `case_id` को set में add करते हैं, और set automatically duplicates को eliminate करती है:

```python
seen_ids = set()
unique_cases = []
for case in all_cases:
    if case["case_id"] not in seen_ids:
        seen_ids.add(case["case_id"])
        unique_cases.append(case)
```

**Scenario 4: Immutability ज़रूरी.** आप अपने service के लिए API contractกำหนด कर रहे हैं. endpoint URL, HTTP method, और required headers fixed हैं — they runtime में नहीं बदल सकते. आप them को tuple के रूप में represent करते हैं:

```python
API_CONTRACT = ("POST", "/v1/cases/summary", {"Content-Type": "application/json"})
```

pattern: dictionaries lookups के लिए, lists order के लिए, sets uniqueness के लिए, tuples immutability के लिए. यदि आपको नहीं पता कि कौन सा उपयोग करें, पूछें: "क्या मुझे key से look up करना है? क्या मुझे order preserved रखना है? क्या मुझे duplicates हटानी है? क्या यह immutable होना चाहिए?" उत्तर structure बताता है。

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "अ adhesive का मतलब क्या है? Python true में क्या कर रहा है?" | After Opening — before "Python as Honest About What It Promises" | Alt 1: Analogy |
| 2 | "चौधा structures का उपयोग कब करेंगे इसका एक real example दिखा सकते हैं?" | After Data Structures section — before Exceptions | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
