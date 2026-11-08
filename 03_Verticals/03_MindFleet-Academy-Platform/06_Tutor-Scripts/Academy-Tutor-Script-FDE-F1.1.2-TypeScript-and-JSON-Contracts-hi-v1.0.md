---
title: FDE-F1.1.2 — TypeScript and JSON Contracts — Tutor Script (Hindi)
lesson_id: FDE-F1.1.2
strand: F1
strand_title: "Foundations and Core Engineering"
sequence: 2
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F1, Unit 1, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F1-Foundations-and-Core-Engineering/F1.1.2_TypeScript-and-JSON-Contracts.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# Tutor Script — FDE-F1.1.2: TypeScript and JSON Contracts (Hindi)

> **What this script does:** Voice tutor teaching FDE Strand F1, Unit 1, Lesson 2 — TypeScript and JSON Contracts. Conversational one-on-one teaching style in Hindi. Code examples are in English.
>
> **How to use:** Main script is the primary teaching. Alternatives are triggered at branching points when a student needs a different angle.

---

## MAIN SCRIPT

### Opening — The Compiler That Leaves

पिछले पाठ में, हमने Python के बारे में बात की। Python ईमानदार है — जब कुछ गलत होता है तो वह ज़ोर से fail करता है. यह पाठ एक भाषा के बारे में है — Python से अधिक dangerous, सही तौर पर Python से अधिक convincing होने के कारण.

TypeScript.

TypeScript में एक चीज़ है। जब आप TypeScript लिखते हैं, compiler आपको लिखते समय your code check करता है. यह typos catch करता है, गलत types, missing fields. यह एक guarantee की तरह लगता है. green build light जलता है, autocomplete exactly वही fields suggest करता है जिन्हें आपकी आवश्यकता है, और सब कुछ solid लगता है.

फिर code run होता है. और उन जाँचों में से कोई भी मौजूद नहीं है.

TypeScript compilation से पहले ही अपनी types को erase कर देता है. आपने defined किया interface — celui जो कहा "इस object में `case_id` है, `status` है, और `amount` है" — gone है. यह केवल compilation के दौरान था. runtime में, TypeScript केवल JavaScript है, और JavaScript को नहीं पता कि `case_id` क्या है. यह कुछ भी check नहीं करता. यह कुछ भी enforce नहीं करता. यह केवल run करता है.

इसलिए अगर आप external system से JSON प्राप्त करते हैं — जिसे आप हमेशा करते हैं, एक FDE के रूप में — TypeScript आपको protect नहीं करेगा. compiler ने आपको check किया जब आप code लिख रहे थे, और फिर वह चला गया. आपका runtime unprotected है.

[BRANCH: "रुको, अगर TypeScript वास्तव में कुछ भी check नहीं करता तो उसका फायदा क्या है?"]
→ Alternative 1: Analogy

### Types Describe, Don't Enforce

मैं TypeScript types क्या करते हैं это स्पष्ट करता हूँ. वे describe करते हैं. वे कहते हैं "मैं यह shape expectation करता हूँ." लेकिन वे enforce नहीं करते — यह नहीं check करते कि data वास्तव में उस shape से मेल खाता है जब यह arrives.

```typescript
interface CaseRecord {
  case_id: string;
  status: "open" | "pending" | "closed";
  amount?: number;
}
```

यह interface TypeScript को कहता है: "इसमें `case_id` है जो string है, `status` है जो तीन values में से एक है, और optional `amount` है जो number है." TypeScript इसका उपयोग करते हुए help करता है जब आप code लिख रहे हैं — यह mistakes catch करता है, completions suggest करता है, और type mismatches के बारे में warning देता है.

लेकिन जब API से JSON आता है — JSON जो किसी अन्य भाषा में serialized किया गया था, किसी अन्य server पर — TypeScript कुछ नहीं करता. यह check नहीं करता कि `case_id` string है. यह check नहीं करता कि `status` तीन valid values में से एक है. यह check नहीं करता कि `amount` number है. यह केवल parsed object вам देता है और вам पर भरोसा करता है.

और यहाँ यह dangerous बन जाता है. a TypeScript cast — `json as CaseRecord` — conversion नहीं है. transformation नहीं है. यह एक statement of faith है: "मैं, developer, promise करता हूँ कि यह एक `CaseRecord` है, और TypeScript, तुम मुझे मानते हो." TypeScript मानता है. यही पूरी mechanism है. और अगर आप गलत हैं — अगर JSON में `case_id` number के रूप में है string के बजाय — कुछ भी catch नहीं करता. code run करता है, data flow करता है, और bug production में appear करता है, your tests में नहीं.

### JSON Is a Format, Not a Schema

मैं बताता हूँ कि JSON वास्तव में क्या है, क्योंकि यह अंतर बहुत ज़रूरी है.

JSON — JavaScript Object Notation — एक format है. यह syntax define करता है: objects, arrays, strings, numbers, booleans, और null को कैसे लिखें. यही RFC 8259 specifies है. यह कहता है "यहाँ एक JSON document कैसे लिखने का तरीका है."

लेकिन JSON schema define नहीं करता. यह नहीं कहता कि कौन से fields मौजूद होने चाहिए, वे किस प्रकार के हों, या क्या आपको अप्रत्याशित अतिरिक्त fields हैं. JSON केवल कहता है "यहाँ data को represent करने का syntax है."

इसलिए जब आप किसी अन्य system से JSON प्राप्त करते हैं, आप syntax के साथ लेकिन contract के बिना data प्राप्त कर रहे हैं. fields disappear होते हैं. types drift होते हैं — एक number string के रूप में आता है. अप्रत्याशित अतिरिक्त fields appear होते हैं. और TypeScript, क्योंकि यह अपनी types को erase कर देता है और runtime में check नहीं करता, इनमें से कोई भी catch नहीं करेगा.

यह central integration risk है. enterprise software में सबसे कीमती bugs crash नहीं हैं — वे silent degradations हैं. `undefined` पर डिफ़ॉल्ट किया गया एक field, lowercase में coerced एक status, `NaN` पर parsed एक amount — और एक रिपोर्ट जो छह सप्ताह तक चुपचाप गलत हैก่อน कि कोई notice करे.

### The Boundary Rule: unknown In, Validated Type Out

यह वही rule है जो आपको save करता है. यह सरल है: **हर boundary पर `unknown` का उपयोग करें, और explicitly validate करें.**

`unknown` TypeScript का वह प्रकार है "मुझे अभी तक नहीं पता कि यह क्या है." यह ईमानदार है. यह कहता है "इस value में कोई भी चीज़ हो सकती है, और मैंने इसकी जाँच नहीं की है." और `any` से界ต่าง — जो भी "कोई भी चीज़" है लेकिन सभी जाँचों को disable कर देता है — `unknown` आपको इस्तेमाल करने से पहले narrow करने के लिए force करता है.

```typescript
function parseCaseRecord(input: unknown): CaseRecord {
  if (typeof input !== "object" || input === null || Array.isArray(input)) {
    throw new ValidationError("payload must be an object");
  }
  
  const raw = input as Record<string, unknown>;
  
  if (typeof raw.case_id !== "string" || raw.case_id.trim() === "") {
    throw new ValidationError("case_id must be a non-empty string");
  }
  
  // ... validate every field ...
  
  return {
    case_id: raw.case_id.trim(),
    status: raw.status as CaseRecord["status"],
    amount: raw.amount !== undefined ? Number(raw.amount) : undefined,
  };
}
```

is function interface tidak dapat किया क्या करता है यह ध्यान दें. यह `unknown` प्राप्त करता है — यह整修 qiladi कि JSON.parse वास्तव में क्याreturn करता है. यह हर field की जाँच करता है. यह `unknown` को validated `CaseRecord` में convert करता है. return प्रकार एक claim है जिसे function earn किया है, وليس एक cast जिसे यह assert किया है.

`unknown` versus `any` matters. `any` checking disable करता है और downstream segala things में silently spread होता है. `unknown` आपको इस्तेमाल करने से पहले narrow करने के लिए force करता है. हर boundary पर `unknown` का उपयोग करें. boundary पर कभी `any` नहीं.

### The Three Ways JSON Breaks You

JSON boundary पर आपको surprising करने के केवल तीन तरीके हैं. इन तीन वर्गों को सीखें और आप कम समय debugging में देंगे.

**1. Missing field.** वह field जिसकी आपको आवश्यकता है वह नहीं है. `case_id` absent है. आपका code इसे access करने की कोशिश करता है और `undefined` प्राप्त करता है. अगर आप lucky हैं, आपको `TypeError` मिलता है. अगर आप unlucky हैं, `undefined` downstream flow करता है और कुछ चीजें corrupt करता है.

**2. Type drift.** field मौजूद है, लेकिन यह गलत प्रकार है. `case_id` string के बजाय number के रूप में आता है. `amount` number के बजाय string `"900"` के रूप में आता है. data plausible लगता है — यह सही प्रकार की value है, केवल गलत प्रकार.

**3. Extra field.** field अप्रत्याशित है. शायद upstream system ने एक नया field added किया है, या एक पुराने का rename किया है, या bạn को पता न होने वाली metadata भेजा है. अतिरिक्त fields अक्सर हानिकारक होते हैं अगर आप उन्हें ignore करें — लेकिन अगर आपका code सभी fields पर iterate करने या पूर्ण shape को validate करने की कोशिश करता है, अप्रत्याशित fields आपको break सकते हैं.

जब आपका parser unexpected कोई चीज़ reject करता है, इन के खिलाफ classify करें. fresh से debugging बेहतर है.

[BRANCH: "यह वास्तव में किसी को hurt करने का उदाहरण दिखा सकते हैं?"]
→ Alternative 2: Examples

### Contracts Across the Wire

यह broader principle है. जब दो टीमें अलग-अलग दिनो पर deploy करती हैं — जो हमेशा होता है, enterprise integration में — उन्हें एक contract की आवश्यकता है जो gap में जीवित रहे. चार rules इसे जीवित रखते हैं:

**Additive changes safe हैं; बाकी सब नहीं.** एक optional field जोड़ना backwards compatible है. rename करना, remove करना, retype करना, या field को required बनाना एक breaking change है. अधिकांश integration outages एक breaking change है जिसे किसी ने additive मान लिया था.

**Endpoint URL से contract को version करें.** एक `/v2/` prefix codebase को fragment करता है और दो half-maintained APIs बनाता है. payload में version field या header one endpoint को दोनों सेवा करने की अनुमति देता है.

**Downstream में liberal, send में strict.** input पर unknown fields को ignore करें. documented shape exactly emit करें. यह Postel's robustness principle है, ध्यान से लागू किया गया.

**Contract को केवल document में जीवित न छोड़ें.** wiki में मौजूद और test में नहीं वाला contract दो sprints के भीतर drift करेगा. executable validation, CI में checked — वही real contract है.

### The One That Matters

यह वह वाक्य है जो इस पाठ को जोड़ता है: **jo compiler आपको check करता हैདེ་ནི་ system नहीं जो अपने input को check करता है.**

TypeScript types compilation से पहले erase हो जाते हैं. compiler ने आपको check किया जब आप write कर रहे थे, और फिर वह चला गया. उसने आपको जो बताया वह runtime मेंจริง नहीं है. यह tool की विशेषता है — saza buatalmal نہیں. skill TypeScript type system सीखना नहीं है. यह notice करना सीखना है कि exact moment khi toolingช่วยเหลือ रोकता है और आपका own validation शुरू होना चाहिए.

वह moment boundary है. वही `unknown` goes in और validated type comes out. वही interface के description का function के enforcement से मिलना है.

### Closing — What to Think About Before Lesson 3

तीन सवाल:

1. boundary पर `unknown` `any` से界 safety क्यों है? mereka behave कैसे करते हैं这个 अंतर क्या है?
2. JSON आपको break करने के तीन तरीकेओं का नाम दें. कौन सा detect करना hardest है?
3. additive change safe है लेकिन field को required बनाना breaking change क्यों है?

Before Lesson 3 — Git, Tests and Repeatability — इसे सोचें: हमने अब दो parsers लिखे हैं — एक Python normaliser और एक TypeScript safe parser. लेकिन हमारे पास यह evidence नहीं है कि कोई भी उन्हें re-run कर सकता है. code मौजूद है, tests आपके दिमाग में मौजूद हैं, लेकिन अगर किसी ने غدः आपके repository को clone किया, तो क्या वह आपकी results को reproduce कर सकता है? यह वह सवाल है जिसका आने वाला पाठ उत्तर देगा.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "रुको, अगर TypeScript वास्तव में कुछ भी check नहीं करता तो उसका फायदा क्या है?"
> **Purpose:** Explain TypeScript's type erasure using a physical-world analogy.
> **Duration:** ~2 min

TypeScript को एक building inspector के रूप में imagine करें जो आपके घर को move-in के पहले check करता है, सब कुछ check करता है, sign करता है, और फिर कभी वापस नहीं आता.

inspector कुशल है. वह wiring, plumbing, structural beams check करता है. वह सुनिश्चित करता है कि घर blueprint से मेल खाता है. वह आपको एक certificate देता है: "इस building conform करता है plan से." यह certificate guarantee की तरह लगता है. यह लगता है कि घर हमेशा safe रहेगा.

लेकिन यहाँ चीज़ है. inspector चला जाता है. और वह चला जाने के बाद, घर बदल सकता है. pipe टूट सकता है और गलत materials से repair किया जा सकता है. electrical panel को unsafe एक से replace किया जा सकता है. समय के साथ घर shift कर सकता है. inspector का certificate इन बदलावों को नहीं रोकता — यह केवल यह confirm करता है कि एक बार, घर plan से मेल खाता था.

TypeScript वही inspector है. types वही blueprint हैं. compiler check वही inspection है. और type erasure inspector के चले जाने की तरह है — compilation के बाद, types मौजूद नहीं हैं, और runtime data masih规划师 inspector saw से मेल खाता है与否 check नहीं करता.

आपको پەقەت inspector का certificate नहीं चाहिए. आपको एक security system चाहिए जो हमेशा ON है. वही runtime validation है. inspector build time पर एक बार check करता है. validation function runtime पर हर बार check करता है, जब data वास्तव में आता है.

---

## ALTERNATIVE 2: EXAMPLES

> **Trigger:** Student asks "यह वास्तव में किसी को hurt करने का उदाहरण दिखा सकते हैं?"
> **Purpose:** Concrete examples of silent integration failures caused by unvalidated JSON.
> **Duration:** ~2 min

यहाँ तीन real failures हैं, सभी एक ही चीज़ के कारण: TypeScript types shape describe की, लेकिन runtime में कुछ भी enforce नहीं किया.

**Example 1: The lowercase status.** एक fintech कंपनी ने upstream case management system से case records प्राप्त की। Their TypeScript interface ने कहा `status: "open" | "pending" | "closed"`. code ने JSON को सीधे cast किया: `json as CaseRecord`. फिर upstream system ने `"OPEN"` — uppercase — भेजा. TypeScript ने इसे catch नहीं किया क्योंकि उसने अपनी types erase कर दी थी। code ने `"open"`, `"pending"`, `"closed"` पर switch statement किया — और `"OPEN"` default case में गिर गया, जिसने इसे "unknown status" मानकर चुपचाप "pending" में सेट किया। तीन सप्ताह तक, प्रत्येक `"OPEN"` case को pending के रूप में माइर्क किया गया। किसी ने noticed नहीं कियाจนกว่า एक manager ने शिकायत की कि "pending" cases को resolve किया जा रहा है बिना किसी ने देखे।

**Example 2: The missing amount.** एक healthcare platform ने partner से insurance claims प्राप्त की। interface ने कहा `amount?: number`. code ने `claim.amount` को सीधे access किया。 लेकिन partner का system एक bug था — यह certain claim types के लिए `amount` भेजने को रोक दिया। amount `undefined` था. code ने `if (claim.amount > 10000)` किया — और JavaScript में `undefined > 10000` `false` है. इसलिए high-value claims को चुपचाप low-value माना गया, और amounts above ₹10,000 के लिए trigger करने वाली routing rules कभी नहीं चलीं। claims process की गईं, लेकिन गलत rules के अंतर्गत। एक auditor ने discrepancy flag करने में छह सप्ताह लगे।

**Example 3: The extra field.** एक e-commerce platform ने supplier से product data प्राप्त की。 interface ने एक fixed set of fields définित किया. code ने search index बनाने के लिए सभी fields पर iterate किया. supplier ने किसी को बताए बिना एक नया field जोड़ा — `discontinued: true`. platform का code field को पकड़ लिया, index किया, और突变 discontinued products search results में दिखाई देने लगीं। ग्राहकों ने products को order किया которые fulfill नहीं किए जा सकते थे। platform ने cancel किए गए orders और shipping पर दो सप्ताह तक पैसा खोया, जब तक किसी ने issue को new field तक trace नहीं किया।

सभी में pattern: **interface ने guarantee की तरह दिखाया, code ने इसेमाझा, और वास्तविक data की कोई जाँच नहीं की.** समाधान हमेशा वही है — एक runtime validation function जो `unknown` लेती है, प्रत्येक field की जाँच करती है, और इसे validated type में convert करती है। interface describe करती है। validator enforce करता है। आपको दोनों की आवश्यकता है.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "रुको, अगर TypeScript वास्तव में कुछ भी check नहीं करता तो उसका फायदा क्या है?" | After Opening — before "Types Describe, Don't Enforce" | Alt 1: Analogy |
| 2 | "यह वास्तव में किसी को hurt करने का उदाहरण दिखा सकते हैं?" | After "The Three Ways JSON Breaks You" — before Contracts Across the Wire | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
