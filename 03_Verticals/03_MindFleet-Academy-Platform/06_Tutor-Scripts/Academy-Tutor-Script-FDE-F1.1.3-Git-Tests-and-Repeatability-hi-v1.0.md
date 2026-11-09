---
title: FDE-F1.1.3 — Git, Tests and Repeatability — Tutor Script (Hindi)
lesson_id: FDE-F1.1.3
strand: F1
strand_title: "Foundations and Core Engineering"
sequence: 3
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F1, Unit 1, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F1-Foundations-and-Core-Engineering/F1.1.3_Git-Tests-and-Repeatability.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# Tutor Script — FDE-F1.1.3: Git, Tests and Repeatability (Hindi)

> **What this script does:** Voice tutor teaching FDE Strand F1, Unit 1, Lesson 3 — Git, Tests and Repeatability. Conversational one-on-one teaching style in Hindi. Code examples are in English.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle.

---

## MAIN SCRIPT

### Opening — The Repository as an Argument

पिछले दो पाठों में, हमने दो parsers बनाए — एक Python normaliser और एक TypeScript safe parser. वे काम करते हैं. आपने उन्हें local पर test किया. लेकिन वास्तविक दुनिया में महत्वपूर्ण सवाल यह है: क्या एक अजनबी, केवल आपके repository को देकर, आपकी work को reproduce कर सकता है? क्या वह clone कर सकता है, आपके README का पालन कर सकता है, आपके tests को run कर सकता है, और वही result प्राप्त कर सकता है जो आपने प्राप्त किया?

यही इस पाठ के बारे में है. code को save करने के लिए Git की tool के रूप में नहीं. changes को track करने के तरीके के रूप में नहीं. code को argument बनाते के तरीके के रूप में Git — एक रिकॉर्ड जो another engineer पढ़ सकता है, समझ सकता है, verify कर सकता है, और trust कर सकता है.

क्योंकि यहाँ कठिन सच्चाई है: एक engineer की work websites तक good है जितना another engineer verify कर सकता है. यह collaboration के बारे में कोई mild statement नहीं है. यह deliverable के बारे में एक कठोर statement है. अगर कोई आपका repository clone करता है और ваши tests fail होते हैं — या आपका README पूरा नहीं है, या आपके dependencies unpinned हैं — तो जो कुछ भी आप प्रस्तुत करते हैं उसमें charitably read नहीं होगा. क्योंकि उनकी first attempt worked नहीं की.

[BRANCH: "मुझे Git पहले से पता है. basic commits के अलावा क्या सीखना बाकी है?"]
→ Alternative 1: Analogy

### Commits Are Arguments, Not Savepoints

मैं उस चीज़ से शुरू करता हूँ जो大多数人都 Git के बारे में wrong समझते हैं. a commit savepoint नहीं है. यह " मैं་དོर्थ在哪里 हूं" का snapshot नहीं है. a commit एक argument है — एक reasoning unit जो कहता है "मैंने यह change किया, इस कारण से, और यहाँ क्या बदला है."

यहाँ अंतर है. जब आप "updates" या "fix bugs" जैसे message के साथ commit करते हैं, तो आपने code को save किया है लेकिन कोई argument नहीं लिखा है. diff आपको बताता है क्या हुआ — किन लाइनों ने बदला. लेकिन केवल commit message ही कहता है क्यों. छह महीने बाद, जब कोई आपका history review कर रहा है, diff अभी भी मौजूद है. लेकिन reasoning का स्पष्टीकरण बिना message, diff एक mystery है.

एक अच्छा commit message में दो भाग होते हैं. subject लाइन change को state करती है. body reason को state करती है.

```text
Subject: Fix zero-amount case rejection in normalise_case

The normaliser used `if amount:` to check whether an amount was
present. This is falsy for the value 0, which is a legitimate
amount. Cases with amount=0 were being treated as if no amount
was provided, causing downstream reports to undercount.

Changed the check to `if amount is not None:` to distinguish
between "no amount provided" and "amount is zero."
```

उस commit एक अजनबी को exactly बताता है क्या बदला और क्यों. वह subject पढ़ सकता है, change को समझ सकता है. वह body पढ़ सकता है, reasoning को समझ सकता है. वह आपसे पूछने की आवश्यकता नहीं — commit question का उत्तर देता है.

rule: एक coherent change प्रति commit. अगर एक commit में तीन changes हैं, तो उसमे तीन reasons हैं, और कोई एक message सभी तीनों को समझा सकता है. split करें.

### The Diff Is the Review Surface

जब another engineer आपकी code review कर रहा है, वह आपकी पूरी file नहीं पढ़ता. वह diff पढ़ता है — changed लाइनें. वही review surface है. और उस surface की quality आपके commit discipline पर निर्भर करती है.

छोटे commits reviewable हैं. बड़े commits नहीं. 400 लाइनों में 15 files को बदलने वाला commit वह commit है जिसका "LGTM" मिलता है बिना वास्तव में पढ़े. 2 files में 20 लाइनों को बदलने वाला commit वास्तविक review प्राप्त करता है, क्योंकि reviewer वास्तव में समझ सकता है क्या बदला.

और वह rule है जो किसी को सुनना नहीं चाहता: कभी reformat को behaviour change के साथ mix नहीं करें. अगर आप एक function के logic को बदल रहे हैं, तो उसी commit में variables rename नहीं करें, spacing reformat नहीं करें, और imports update नहीं करें. đó एक commit में तीन changes है, और diff को review करने में असंभव बना देता है. reviewer नहीं बता सकता कि किस change में behaviour change है.

तीन commits, तीन reasons. diff surface है. small, clean, reviewable.

### Tests That Survive Change

अब हम tests के बारे में बात करते हैं. "tests लिखें" नहीं — सब कहते हैं. हम बात करते हैं कि क्या एक test worth writing बनाता है.

a test code promises क्या करता है its assertment चाहिए, न कि यह आज कैसे लिखा गया है. यहाँ अंतर है:

```python
# Behaviour — survives a refactor
def test_rejects_non_numeric_amount():
    with pytest.raises(ValueError, match="amount"):
        normalise_case({"case_id": "A-1", "amount": "twelve"})

# Implementation — breaks when the code improves
def test_calls_parse_float():
    with patch("normalise.parse_float") as m:
        normalise_case({"case_id": "A-1", "amount": "12.50"})
        m.assert_called_once_with("12.50")
```

पहला test promise check करता है: "यह function non-numeric amounts reject करता है." अगर आप parser को पूरी तरह rewrite करते हैं — `parse_float` को एक पूरी तरह different validation strategy में बदलते हैं — वह test अभी भी passes, जब तक promise hold करता है.

दूसरा test implementation check करता है: "यह function `parse_float` को सही argument के साथ call करता है." वह test आज passes. लेकिन जब आप code improve करेंगे के तत्काल — `parse_float` को एक बेहतर method से बदलने के तत्काल — test break होगा. और test break होता है code improve करना बंद करने के लिए आपकी सिखाता है. यह tests को करना चाहिए उसके विपरीत है.

promise assertment, implementation नहीं.

### The Test Matrix

एक विशिष्ट set of test cases है जो हर boundary function कवर करना चाहिए. यह वही matrix है которую आप F1.1.1 और F1.1.2 में इस्तेमाल किया, और capstone में फिर से इस्तेमाल करेंगे. learned worth doing है, क्योंकि यह एक checklist है जिसे आप किसी भी language में किसी भी function में लागू कर सकते हैं.

| Category | Example | Why it earns its place |
|---|---|---|
| Happy path | A fully valid record | Proves the function works at all |
| Absent optional field | No `amount` | Proves the default is what you claimed |
| Present but invalid | `amount: "twelve"` | Proves rejection, not silent coercion |
| Wrong type | `case_id: 1007` | Proves you did not coerce |
| Empty / degenerate | `case_id: ""` | Proves "present" is not the same as "meaningful" |
| Boundary | `amount: 0` | Zero is legitimate and is falsy in most languages |
| Structural | `null`, `[]`, a bare string | Proves the guard runs before field access |
| Batch partial failure | Three bad records in ten | Proves one failure does not abort the run |

eight categories. हर boundary function. और उनमें दो हैं जिन्हें सब forget कर देते हैं.

**zero case.** `if amount:` 0 के लिए false है. zero एक legitimate amount है और absent के रूप में treating एक bug है जो हर happy-path test में survived करता है. अगर आप zero के लिए test नहीं करते, तो आपके test suite में एक दृष्टिबाधित बिंदु है जिसे production में पाया जाएगा.

**empty collection.** `for item in items:` silently एक empty list पर कुछ नहीं करता. अगर empty case को error चाहिए, test वही है जो आपको बताता है कि वर्तमान में यह नहीं है.

### Reproducibility from a Clean Checkout

यहाँ इस पाठ में सबसे high-value action है. five minutes, अधिकांश engineers इसे कभी नहीं करते, और यह work real है与否 की only honest measure है.

**clean-checkout test.** अपने repository को fresh clone करें. अपने README को exactly follow करें — कोई memory नहीं, कोई assumption नहीं, "oh main sirf yeh ek command run karta hoon" नहीं. tests run करें. अगर आपको किसी भी चरण में अपनी own memory का उपयोग करने की आवश्यकता होती है, तो README पूरा नहीं है.

आपका environment काम करता है क्योंकि आपने it को hours में gradually build किया है. आपने सही Python version install किया, आपने सही environment variable set किया, आपने database initialize करने के लिए सही command run किया. एक नया environment को ऐसा framework नहीं है. clean-checkout test वही gaps को expose करता है.

और README contract है. इसमें چهار sections हैं, इस क्रम में:

1. **यह क्या है** — दो वाक्य, marketing नहीं.
2. ** इसे कैसे run करें** — exact commands, क्रम में, environment setup सहित.
3. **इसको कैसे test करें** — एक command.
4. **यह क्या नहीं करता** — honest limits.

section 4 वह है которую engineers omit करते हैं और पाठकों को सर्वाधिक आवश्यकता है. एक README जो code से कम claim करती है ठीक है. जो अधिक claim करती है वही है जिससे भरोसा खोता है.

[BRANCH: "एक वास्तविक reproducibility failure कैसे दिखता है यह दिखा सकते हैं?"]
→ Alternative 2: Examples

### The One That Matters

यह वही वाक्य है: **reproducibility सहकर्मियों के लिए courtesity नहीं है. यह work real है का evidence है.**

एक engineer की work websites तक good है जितना another engineer verify कर सकता है. capstone में, एक assessor आपके repository को clone करेगा, आपके README का पालन करेगा, और आपके tests को run करेगा. अगर वह fail होता है, तो जो कुछ भी आप प्रस्तुत करते हैं उसमें charitably read नहीं होगा. क्योंकि उनकी first attempt worked नहीं की.

यह पाठ उस check में fail न होने का सबसे लंबा रास्ता है.

### Closing — What to Think About Before Lesson 4

तीन सवाल:

1. a commit savepoint नहीं, एक argument क्यों है? diff क्या बताता है которого message को भी बताना चाहिए?
2. behaviour test और implementation test के बीच क्या अंतर है? implementation test active रूप से आपको कैसे hurt करता है?
3. उन दो test cases का नाम दें जिन्हें सब forget करते हैं. प्रत्येक में bug क्या है?

Before Lesson 4 — HTTP Service Basics — इसे सोचें: यह सब तक किसी function है जिसे आपने call किया, आपके environment में. अगला यह एक endpoint बन जाता है जिसे आपने कभी नहीं मिले लोगों द्वारा call किया जाता है,据 choices की conditions में जिनमें आपने कोई choice नहीं की. calling a stranger होते ही rules बदल जाते हैं.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "मुझे Git पहले से पता है. basic commits के अलावा क्या सीखना बाकी है?"
> **Purpose:** Explain commit discipline as reasoning units using a legal analogy.
> **Duration:** ~2 min

एक commit को एक legal contract में एक paragraph के रूप में想象 करें.

एक legal contract वह है जो parties द्वारा discuss की गई सभी चीज़ों का dump नहीं है. यह rules का एक series है, प्रत्येक एक विशिष्ट issue को addressing करता है, प्रत्येक अपने reasoning के साथ. "section 3: payment terms — client agrees to pay within thirty days of invoice because the vendor's cash flow cycle requires predictable remittance." प्रत्येक rule में एक subject है — यह क्या कहता है — और एक body — यह क्यों कहता है.

a commit वही है. subject लाइन rule का heading है: "zero-amount case rejection fix." body reasoning है: "normaliser ne `if amount:` use kiya jo zero ke liye falsy hai." प्रत्येक commit एक rule है, एक issue को addressing करता है, अपने reasoning के साथ.

अब एक legal contract想象 करें जहाँ प्रत्येक rule केवल "payments के बारे में कुछ" या "miscellaneous updation" है. आप अदालत में मामला lose करेंगे. आप contract से argue नहीं सकते क्योंकि contract argue नहीं करता — यह केवल रिकॉर्ड करता है कि चीज़ें हुईं बिना बताए कि क्यों.

"updates" जैसे message के साथ commit करना वही है. यह एक rule है जो कहता है "कुछ बदला" बिना बताए कि क्या और क्यों. code — diff — आपको बताता है क्या बदला. लेकिन केवल message ही बताता है क्यों. और why बिना, repository changes का रिकॉर्ड है, reasoning का रिकॉर्ड नहीं. यह argue बिना history है.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "एक वास्तविक reproducibility failure कैसे दिखता है यह दिखा सकते हैं?"
> **Purpose:** Concrete examples of reproducibility failures and how to prevent them.
> **Duration:** ~2 min

यहाँ तीन वास्तविक reproducibility failures हैं, सभी 葫सلى臾 situations से whom आप FDE के रूप में meets करेंगे.

**Example 1: Unpinned dependency.** एक टीम ने Python service बनाया जो case records process करता है. उनकी `requirements.txt` में `pydantic>=2.0.0` लिखा था. यह developer के machine पर काम किया, जहाँ Pydantic 2.9.2 install था. लेकिन QA engineer ने repository fresh clone किया और `pip install -r requirements.txt` run किया, तो उन्हें Pydantic 2.10.1 प्राप्त हुआ, जिसमें optional fields को handle करने के तरीके में एक breaking change था. thارت hren test cases fail हुए. developer का environment ठीक था क्योंकि उनको सही version था. QA engineer का environment fail हुआ क्योंकि dependency unpinned था. समाधान: exactly pin करें — `pydantic==2.9.2` — ताकि एक fresh install tested version को reproduce करता है.

**Example 2: Missing environment variable.** एक टीम ने service deploy किया जो internal API call करता है. developer के local setup में `API_URL` उनके shell environment में set था. यह काम किया. QA engineer ने repository clone किया, tests run किया, और connection error प्राप्त किया. उन्होंने दो घंटे network issues को debug किया. समस्या: developer ने कभी भी बताया कि `API_URL` required है. README में लिखा था "pytest run करेंเพื่อ test" लेकिन यह नहीं बताया कि `API_URL` set करना必需 है. समाधान: README प्रत्येक required environment variable को list करता है, `.env.example` file प्रत्येक को एक comment के साथ list करता है, और code startup पर required variable missing होने पर loudly fail होता है — test के बीच confusing fail होने के बजाय.

**Example 3: Hidden manual step.** एक टीम का test suite एक विशिष्ट schema के साथ database initializing की आवश्यकता थी. developer के local setup में एक script था — `init_db.py` — जिसे उन्होंने tests के पहले manually run किया. लेकिन उन्होंने README में इसके बारे में कभी नहीं बताया. QA engineer ने repository clone किया, README को exactly follow किया, `pytest` run किया, और 40 test failures प्राप्त किए — सभी database-related. उनको नहीं पता था कि database initializing की आवश्यकता है. समाधान: README tests run करने से पहले database initializing के exact command को include करता है. clean-checkout test — clone, README follow, tests run — तुरंत यह gap expose करता है.

pattern: **developer का environment एक झूठ है.** यह framework के कारण काम करता है जो repository में नहीं है. clean-checkout test वही framework expose करता है. अपनी own memory का उपयोग करने की आवश्यकता की प्रत्येक जगह — "oh, sirf yeh extra command run karo" कहना — वह gap है waarvan अगला व्यक्ति falls।

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "मुझे Git पहले से पता है. basic commits के अलावा क्या सीखना बाकी है?" | After Opening — before "Commits Are Arguments, Not Savepoints" | Alt 1: Analogy |
| 2 | "एक वास्तविक reproducibility failure कैसे दिखता है यह दिखा सकते हैं?" | After "Reproducibility from a Clean Checkout" — before "The One That Matters" | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
