---
title: FDE-F5.3.1 — Validating the Integrated System — टीचर स्क्रिप्ट (हिंदी)
lesson_id: FDE-F5.3.1
strand: F5
strand_title: "Consulting and Customer Delivery"
sequence: 1
language: hi
version: v1.0
status: draft
tutor_style: conversational
includes_code_walkthrough: true
source_content: FDE Programme Canon, Strand F5, Unit 12, Lesson 1
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F5-Consulting-and-Customer-Delivery/F5.3.1_Validating-the-Integrated-System.md
estimated_audio_duration: 14 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# टीचर स्क्रिप्ट — FDE-F5.3.1: validating the integrated system

> **यह स्क्रिप्ट क्या करता है:** Voice tutor teaching FDE Strand F5, Unit 12, Lesson 1 — validating the integrated system सिखाता है। बातचीत के one-on-one teaching style। explanation, connection, code se material real lagne lagta hai।
>
> **कैसे उपयोग:** Main script pehle teaching hai. Alternatives branching points par trigger hote hain, jab student ko alag angle chahiye. Code examples sabhi bhasha versions mein angrezi mein hain.

---

## MAIN SCRIPT

### शुरुआत — paanch trishtay tested hue, aur kisi ko login nahi ho paaya

Release covered tha. Paanch trishtay ke paanch trisht tests pass hue. Deployment gaya, aur minute bhar mein har administrator aur har student ne server error paya.

Cause exotic nahi tha. Ek upstream dependency ne authentication payload ek **wrapped** shape mein return kiya, **bare** shape ke bajaye jo code expect karta tha. Application ke andar kuch bhi galat nahi tha. Boundary galat tha — ek response ka shape jo system ke bahar se andar aata hai — aur boundary, by construction, wahi jagah thi jahan test suite dekh nahi sakta tha, kyunki tests ne woh shape supply kiya jo code expect karta tha.

Incident ke teen cheez hain jo rakhne worthy hain. **Tests galat likhe hue nahi the.** Woh unit test what test kar sakta hai woh test kiya, aur thorough kiya. Defect ek seam pe rehta hai, aur seam woh hai jo unit test replace kar deta hai ek stand-in se.

**Ek hypothesis generate hua phir measurement se reject kiya gaya.** Pehla doubt tha ek migration jo release ke saath gaya tha. Production read-only reading ne dikha ki migration cause nahi tha. Woh reject ek aisi repair se roka jo galat theory ke response mein achhe system ko change kar dega — aur yeh possible hai jab koi look kare phir act kare.

**Fix ek ghanta kam leta tha; release versioned tha.** Corrected API build ek successor ke roop mein deployed kiya gaya, prior deployment rollback target ke roop mein recorded kiya gaya. Rollback available tha kyunki yeh decide kiya gaya tha pehle se, kisi ne under pressure improvise nahi kiya tha.

Aur ek chiz nahi hui, jo sabse useful hissa hai: **access-granting path unverified reh gaya.** Yeh work karta tha. Kisi ne use do baar test nahi kiya tha. Record mein yeh ek line validation ke liye paanch trishtay passing tests se bhi achha indicator hai, kyunki yeh hai validation ka honest residue jo apne boundary janta tha.

> **Validation system work karta hai yeh prove karne ka kaam nahi hai. Yeh kaam hai ki kya test kiya gaya, kis environment mein, kis version ke against — aur woh kya bacha unverified hai woh same document mein bataya jaye.**

[BRANCH: "seam aur bug mein difference kya hai? Ek jaise lagte hain."]
→ Alternative 1: Analogy

### teenon levels, aur unke beech seams

Validation teenon levels pe hota hai, aur har ek alag question ke answer deta hai. Ek delivery jo sirf pehla karta hai woh hook hai:

| Level | Woh question | Kaun run karta hai | Woh kya dekh nahi sakta |
|---|---|---|---|
| **Unit aur component** | Yeh piece isolation mein specified roop mein behave karta hai? | Engineers, har change pe | Doosre piece tak jane wali kisi bhi cheez |
| **Integration aur system** | Pieces saath work karte hain, real data pe, poore path ke through? | Delivery, deployed environment pe | Kya ek real vyakti use karega |
| **Acceptance** | Yeh criteria satisfied karta hai jo customer agree kiya? | Delivery aur customer saath | Kya outcome move hua — yeh F5.2.3 hai |

Middle level yeh chapter ka topic hai, aur yeh level hai jo jada tar assumption se replace kiya jata hai. Assumption ka roop hamesha same hota hai: *component tested hai, isliye system tested hai.* Hook yeh hai ki woh assumption kaisi cost karta hai jab seam ek third-party payload shape ho.

### defects seams pe concentrate kyun hote hain

Seam ek aisi jagah hai jahan ek system ka output doosre ka input ban jata hai. Seams kaafi reasons se fail hote hain, aur har ek ek specific check suggest karta hai:

| Seam property | Yeh kyun fail karta hai | Woh check |
|---|---|---|
| **Shape assume kiya gaya** | Payload structure woh hai jo consumer expect karta hai, producer send karta hai woh nahi | Real payload pe assert karo, real dependency se capture kiya hua |
| **Ownership split hai** | Kisi bhi taraf ke tests boundary cover nahi karte, kyunki yeh kisi ki unit nahi hai | Har seam ke liye ek named owner, contract test ke saath |
| **Configuration alag hai** | Yeh environment mein work karta hai jahan configuration hand se supply kiya gaya tha | Environments ke beech configuration compare karo, explicitly |
| **Failure silent hai** | Seam gracefully wrong answer mein degrade ho jata hai error nahi | Failure path test karo: consumer kya karta hai jab producer misbehave karta hai |

Chauta woh hai jo sabse dangerous hai aur kam se kam tested hai. Error signal hai. EK seam jo empty list return karta hai raise karne ke bajaye, ya default value return karta hai fail karne ke bajaye, ek aise system produce karta hai jo work karta hai — galat data pe — aur discovery ek user se aata hai jo number pe trust karta hai.

> **Producer actually sends woh shape pe seam test karo, aur test karo ki consumer kya karta hai jab producer kuch aur send karta hai.**

### real data, real configuration, real volume

Teen substitutions integration pass ko integration assumption mein convert karte hain:

| Substitution | Yeh kya chhupata hai | Woh version jo reveal karta hai |
|---|---|---|
| Real data ke liye representative sample | Null, malformed, duplicate ya legacy format mein ek value | Production-shaped data ka ek full slice, worst records including |
| Deployed configuration ke liye local configuration | Environment variables, secrets, hosts, feature flags | Do environments ke beech configuration ka comparison, item by item |
| Expected volume ke liye small volume | Queues, batch windows, rate limits, timeouts | Expected peak pe ek run, criterion defined run se pehle |

Teesra ek specific trap hai: ek load test jinki failure counter galat field se read kiya gaya tha usne ek failure rate produce kiya jo catastrophic lag raha tha aur tha nahi, aur uska apparent ceiling ek **request-rate setting** tha capacity limit ke bajaye. Dono errors measurement ki **reading** mein the, system mein nahi. **Performance test ka pass criterion ek deliverable hai uski result ke jaisa hi,** aur yeh run se pehle likha jaana chahiye.

### evidence rule

Har validation ek artefact produce karta hai ya yeh nahi hua. Artefact ke chaar fields hain, aur chauta woh hai jo use baad mein usable banata hai:

| Field | Content |
|---|---|
| **Kya run kiya gaya** | Check, ek sentence mein, expected result ke saath |
| **Kahaan** | Environment, aur deployed version ya digest |
| **Result** | Pass, fail, ya nahi run — "nahi run" ek permitted aur valuable outcome hai |
| **Kaun aur kab** | Ek vyakti ka naam aur date |

Deployed version ke bina result evidence nahi hai, kyunki yeh reproduce nahi ho sakta aur ship kiye hue cheez se attributed nahi ho sakta. Yeh F4 rule ka same discipline hai ki runtime-reported version verified identity hai: **digest se bound artefact evidence hai; "verified" kehne wala message bhule hue vyakti ka claim hai ki woh kaunsa build dekh raha tha.**

### Saat-Point Integration Pass

Saat checks, is order mein, deployed environment pe real configuration ke saath:

| # | Check | Woh specific question |
|---|---|---|
| 1 | **Poora path, ek user ke roop mein** | Pehle contact se aakhri state change tak, real account ke saath, ek sitting mein, kisi ka help nahi lete |
| 2 | **Seam inventory** | Har external boundary name kiya, uska owner name kiya, uska real payload shape capture kiya |
| 3 | **Configuration parity** | Har setting environments ke beech compare kiya; har difference explain kiya ya eliminate kiya |
| 4 | **Pehla-run aur empty state** | Woh jo brand-new account no data dekhta hai, aur yeh correct empty state hai ya broken |
| 5 | **Failure paths** | Har dependency slow, unavailable, ya malformed return karta hai to kya hota hai |
| 6 | **Repeat aur idempotency** | Same action do baar perform kiya gaya: same result, ya duplicate? |
| 7 | **Rollback rehearsal** | Wapas jane ki tarah, perform kiya, time kiya, aur recorded kiya — plan nahi |

Woh order kyun matter karta hai. Pehla check pehle aata hai kyunki yeh wahi hai jo customer experience se resemble karta hai, aur kyunki yeh surprising effective hai: ek vyakti jo author nahi hai, system bina madad ke use karta hai, woh bees minute mein wahi paya deta hai jo component testing ka hafta nahi le saka. Rule yeh hai ki **path chalane wala vyakti builtne wala nahi ho sakta** — author unconsciously missing step supply karta hai.

Chhata check exist karta hai kyunki hook ka ek unverified item yahi tha: ek access-granting path jo work karta tha, uski doosri invocation kabhi try nahi hui thi. Idempotency ek optimisation nahi hai; yeh ek property hai jo decide karta hai ki retry, double-click ya network timeout duplicate record, double credit, ya customer ko doosri email create karta hai.

Saatwa exist karta hai kyunki perform nahi kiya gaya rollback ek plan hai. Rehearsal ke outputs teenon hain: **kitna time leta hai,** **release ke baad likha gaya data compatible hai ya nahi pehle version ke saath** (frequently nahi hota hai), aur **kiske paas authority hai calling ka.**

### code walkthrough: assumed shape ke bajaye real payload pe assert karo

Check 2 se seam check ek chhota code piece hai. Hook ka failure ek payload shape tha — wrapped versus bare. Yeh hai ki tum woh assumption real producer ke output pe assertion mein turn karte ho:

```python
def assert_seam_shape(auth_response, expected_shape):
 """
 Seam check: real payload assert karo jo producer send karta hai,
 consumer assume karta hai woh shape nahi.
 Bare ke bajaye wrapped payload hook hai.
 """
 # Pehle normalise karo, phir assert karo — shape contract hai.
 user = auth_response.get("user", auth_response.get("data", {}).get("user"))
 if user is None:
 raise AssertionError(
 f"Seam violated: payload shape {list(auth_response)} "
 f"has no user; expected {expected_shape}"
 )
 # Ek silent seam yahan {} return karega aur pass karega. Empty
 # list error nahi hai — yeh galat answer hai jo consumer trust karta hai.
 if not user.get("token"):
 raise AssertionError("Seam violated: missing token in real payload")
 return user["token"]

# REAL dependency se capture kiya hua payload pass karo:
assert_seam_shape({"user": {"token": "t_123"}}, "bare")
# Wrapped, bare nahi — hook ka defect:
assert_seam_shape({"data": {"user": {"token": "t_123"}}}, "bare") # assert pass? Nahi.
```

Exercise ka point last line hai. Above normalisation wrapped shape ko *tolerate* karega — jo hook mein assertion useless banaya. EK seam check mismatch pe loudly fail hona chahiye, silently accommodate nahi, kyunki phir consumer wrong shape pe work karta hai aur discovery user se aata hai, test se nahi.

```python
# Robust roop: unknown shape explicitly reject karo.
def strict_seam(auth_response, expected):
 if list(auth_response) != [expected]:
 raise AssertionError(
 f"Seam shape changed: got {list(auth_response)}, "
 f"expected [{expected}]. Kisi ne producer change kiya."
 )
 return auth_response["user"]["token"]
```

Yeh seam pe contract test ka shape hai: ek named owner, ek explicit expected shape, aur ek failure jo producer name karta hai. Yeh ek aise check hai jo unit test nahi kar sakta, kyunki unit test stand-in supply karta hai.

### unverified list, rakhi hui

Pass do documents produce karta hai, ek nahi: results, aur **unverified list.** List validation ka failure nahi hai; yeh uska output hai. Items uspe teeno directions se aate hain: ek check jo available environment mein run nahi ho saka; ek path jo work karta hai lekin uske edges exercise nahi hue; ek property jipe belief reasoning pe hai measurement pe nahi. Har entry carry karta hai woh kya close karega, aur kab.

> **Empty unverified list ke saath validation report thorough report nahi hai. Yeh ek aise vyakti ka report hai jo dekhne mein zyada nahi laga, ya jo decide kiya ki list confession ke roop me read hogi.**

### validation kya establish nahi kar sakta

Validation report apne boundary batane par zyada credible hota hai exhaustive hone par nahi, aur chhota questions isse bahar hain:

| Woh question | Kyun pass answer nahi kar sakta | Woh kahan answer kiya jata hai |
|---|---|---|
| Log use karege? | Adoption ek behaviour hai, property nahi | Adoption criterion, weeks over measured (F5.1.3) |
| Outcome move hua? | Baseline aur counterfactual require karta hai | Realization review (F5.2.3) |
| Yeh tees guna volume pe hold rahega? | Peak testing ek condition ka sample hai | Instrumented measurement real load ke under, time bhar |
| Yeh adversary se secure hai? | Pass behaviour test karta hai, resistance nahi | Alag assessment alag discipline ke saath |

Woh distinction jo report honest rakhta hai woh hai **"humne try kiya to yeh work kiya"** aur **"yeh work karta hai"** ke beech. Pehla ek occasion ka fact hai; doosra ek occasion population ka claim hai. Kewal doosra responsibly banaya ja sakta hai, aur kewal aise paths ke liye jinko conditions pe exercise kiya gaya tha jo actually occur hoga.

### assurance trap

Ek specific failure mode hai jo hone ke samay invisible rehta hai worth naming: **green ka accumulation.** Hazare passing checks ek feeling produce karte hain confidence ka jo coverage ke proportion mein nahi hai. Yeh feeling evidence nahi hai, aur uska characteristic symptom hai — jab pucha jata hai ki kya koi specific path verified hai, answer general feeling se draw kiya jata hai record se nahi: "ha, humne uske sab test kiya."

Remedy mechanical hai aur yeh hai reason unverified list exist karta hai. **List report ka woh ek hissa hai jo work improve hone ke saath accurate banti jati hai.** Ek team jinki unverified list chhoti ho rahi hai aur more specific ho rahi hai vo validating hai. Ek team no list ke saath nahi hai.

### demonstration mein ek sentence le jaana

Chapter ke sabse baat ek sentence mein compress ho jati hai jo har delivery complete kar sake bina kisi cheez up Look Kiya, kisi bhi path ke baare mein:

> **"Woh path verified hai, build X pe, is date pe, is check se — ya woh unverified list pe hai."**

EK delivery jo yeh sentence complete kar sakta hai woh demonstrate hone ke liye ready hai, kyunki woh apne system se surprise nahi ho sakta. EK delivery jo nahi kar sakta woh sponsor ke samne kuch discover karne wala hai, jo sabse expensive possible moment hai aur agle chapter ka topic hai.

### The one that matters

> **Empty unverified list ke saath report thorough report nahi hai. Yeh ek vyakti ka report hai jo nahi dekha, ya jo decide kiya ki list confession ke roop me read hogi.**

Hook ka incident ek ghanta kam mein repair hua aur release recoverable tha, kyunki wapas jane ki tarah decide kiya gaya tha jab kisi ko usse jarurat padi. Jo ispaad reh gaya tha woh ek line tha ek untested repeat ke baare mein — aur woh line ek aise delivery ka mark hai jo apne boundary samajhta tha.

### Closing — F5.3.2 ke pehle socho

Teen questions:

1. Defects seams pe concentrate kyun hote hain, aur unit test by construction unhe miss karta hai kyun?
2. Saatwa check "rollback rehearsal" hai. Perform nahi kiya gaya rollback sirf plan hai kyun?
3. Assurance trap kya hai, aur empty unverified list sign hai poori validation ka ya ghata validation ka?

**Next: F5.3.2 — Demonstration and Executive Narrative,** jahan validated system dikha gaya hai woh logon ko jo decide karenge ki usme kya hoga, aur narrative question survive karega jo kisi ne prepare nahi kiya tha.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "seam aur bug mein difference kya hai? Ek jaise lagte hain.**"
> **Purpose:** plumbing analogy उपयोग seam vs bug explain karta hai.
> **duration:** ~2 min

Ek plumbing system imagine karo. Har pipe isolation mein tested kiya jata hai — paani flow karta hai, joint tight hai, valve open karta hai. Yeh unit test hai.

**Bug ek pipe ke andar ek problem hai.** Pipe crack hai, ya valve open nahi hota. Unit test use paya deta hai.

**Seam woh joint hai jahan ek pipe doosre se milta hai.** Ek taraf ka pipe paani ek shape mein deliver karta hai, aur doosri taraf ka pipe use ek shape mein expect karta hai. Agar joint misshapen hai, paani across flow nahi karta — aur har pipe ka unit test yeh nahi dekha, kyunki har pipe apne expectation se match karne wala stand-in se tested kiya gaya tha. Joint kisi ki unit nahi hai. Dono taraf assume karte hain ki doosri taraf sahi hai, aur kisi bhi taraf boundary test nahi karta.

ab hook. Platform par paanch trishtay tests passing the. Har pipe tested. Lekin ek upstream dependency — building ke bahar ek pipe — authentication payload return karta hai ek **wrapped** shape mein **bare** shape ke bajaye jo application expect karta tha. Application ke andar kuch bhi galat nahi tha. Joint galat tha. Aur joint, by construction, wahi jagah thi jahan test suite dekh nahi sakta tha, kyunki tests ne woh shape supply kiya jo code expect karta tha.

Analogy chaar seam failure modes explain karta hai:

**Shape assume kiya gaya** — payload structure woh hai jo consumer expect karta hai, producer send karta hai woh nahi. EK joint jaise jo do-inch pipe expect karta hai aur three-inch milta hai.

**Ownership split hai** — kisi bhi taraf ke tests boundary cover nahi karte, kyunki yeh kisi ki unit nahi hai. Chhota pipe left tested karta hai, chhota pipe right tested karta hai, aur joint khud unowned hai.

**Configuration alag hai** — yeh environment mein work karta hai jahan configuration hand se supply kiya gaya tha, lekin deployed environment mein nahi jahan configuration differently set kiya gaya hai.

**Failure silent hai** — joint gracefully wrong answer mein degrade ho jata hai error nahi. Paani through flow karta hai, lekin contaminated hai. System work karta hai — galat data pe — aur discovery ek user se aata hai jo paani pe trust karta hai.

Aur chauta woh hai jo sabse dangerous hai aur kam se kam tested hai. Error signal hai. Ek silent seam ek wrong answer hai jo success lagta hai.

To: bug ek pipe ke andar problem hai, aur unit test use paya deta hai. Seam pipe joint hai, aur unit test use stand-in se replace kar deta hai — jo yeh hai ki seam pe defect rehta hai. Integration pass woh level hai jo boundary test karta hai component ke bajaye.

---

## ALTERNATIVE 2: EXAMPLES

> **trigger:** "unit tests nahi catch kar sakte woh seam failure ka real example dikha sakte hain?
> **purpose:** seam validation practice mein concrete examples.
> **duration:** ~2 min

Seam failures ke teenon examples hain, aur har ek kya sikhata hai.

**Example 1: wrapped payload.** Platform release paanch trishtay tests passing the. Har component tested. Deployment gaya, aur minute bhar mein har administrator aur student ne server error paya. Cause: ek upstream dependency ne authentication payload wrapped shape mein return kiya — `{"data": {"user": ...}}` — bare shape `{"user": ...}` ke bajaye jo code expect karta tha. Application ke andar kuch bhi galat nahi tha. Boundary galat tha. Aur boundary woh jagah thi jahan test suite dekh nahi sakta tha, kyunki tests ne woh shape supply kiya jo code expect karta tha. Lesson: **seam woh hai jo unit test stand-in se replace kar deta hai, aur defect seam pe rehta hai.** Fix ek-line normalisation tha, lekin discipline check hai: real dependency se capture kiya hua real payload pe assert karo, assume kiya hua shape pe nahi.

**Example 2: silent failure.** Ek reconciliation process empty list return karta tha jab dependency unavailable hota tha, raise karna chahiye tha. System "work" karta tha — woh empty list process karta tha aur success report karta tha. Numbers galat the, lekin kisi ne notice nahi kiya jab tak koi user total pe trust nahi kiya. Lesson: **seam jo gracefully wrong answer mein degrade ho jata hai error nahi woh sabse dangerous hai aur kam se kam tested hai.** Error signal hai. Ek silent seam ek aise system produce karta hai jo work karta hai — galat data pe — aur discovery ek user se aata hai jo number pe trust karta hai. Check: failure path test karo — consumer kya karta hai jab producer slow, unavailable, ya malformed return karta hai? Wrong answer finding hai.

**Example 3: galat se read load test.** EK load test ne ek failure rate produce kiya jo catastrophic lag raha tha. Yeh nahi tha. Failure counter galat field se read kiya gaya tha. Aur apparent capacity ceiling — "system 100 requests per minute pe top out karta hai" — ek request-rate setting tha, capacity limit nahi. Dono errors measurement ki **reading** mein the, system mein nahi. Lesson: **performance test ka pass criterion deliverable hai uski result ke jaisa hi, aur yeh run se pehle likha jaana chahiye.** Criterion (kya pass mana jayega) aur reading (kaunsa field dekhte ho) dono measurement ka hissa hain — aur dono galat ho sakte hain system theek hone par bhi.

Teenon mein pattern: validation system work karta hai yeh prove karne ka kaam nahi hai. Yeh kaam hai ki kya test kiya gaya, kis environment mein, kis version ke against — aur woh kya bacha unverified hai woh same document mein bataya jaya. Aur demonstration mein le jaane wala sentence: **"woh path verified hai, build X pe, is date pe, is check se — ya woh unverified list pe hai."**

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script mein sthan | Alternative |
|---|---|---|---|
| 1 | "seam aur bug mein difference kya hai? Ek jaise lagte hain.**" | Opening ke baad — "teenon levels, aur unke beech seams" se pehle | Alt 1: Analogy |
| 2 | "unit tests nahi catch kar sakte woh seam failure ka real example dikha sakte hain?" | "evidence rule" ke baad — "Saat-Point Integration Pass" se pehle | Alt 2: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-10-29 | Initial draft — adapted format: MAIN + Analogy + Examples + code walkthrough | Arena Agent |
