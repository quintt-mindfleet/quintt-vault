---
title: WS-T1-S07 — India's AI Regulatory Landscape — Tutor Script (Hindi)
lesson_id: WS-T1-S07
tier: 1
sequence: 7
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: Supabase lessons table (module_id: be67feac-8b76-48ce-8488-41bd40e2b5b2, sequence: 7)
source_vault: 03_Verticals/02_MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-S07_India-AI-Regulatory-Landscape.md
translation_of: Academy-Tutor-Script-WS-T1-S07-India-AI-Regulatory-Landscape-en-v1.0.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
---

# Tutor Script — WS-T1-S07: India's AI Regulatory Landscape (Hindi)

> **यह स्क्रिपट क्या करता है:** Session 7 के concepts को संवादात्मक शैली में पढ़ाने वाला विคอस ट्यूटर स्क्रिपट — DPDPA 2023 core obligations, India के sector regulators (RBI, IRDAI, SEBI, Companies Act), और national AI policy trajectory.
>
> **उपयोग विधि:** मुख्य स्क्रिपट प्रमुख शिक्षण है. विकल्प实验室 points पर triggered होते हैं.

---

## MAIN SCRIPT

### शुरुआत —Everything बदल दिया law

11 August 2023 mein, India ke Parliament ne Digital Personal Data Protection Act — DPDPA — pass kiya. India mein personal data process karne waali har company, startup, hospital, school, aur government department ke liye, is law ne overnight legally enforceable obligations bana diye।

Personal data processing broadly define kiya gaya hai. Customers ki purchase history use karke recommendations banane waali AI model personal data process karti hai. Job applications screen karne waali AI system personal data process karti hai. Patient health records analyse karne waali AI diagnostic tool personal data process karti hai. DPDPA un sabhi par apply hoti hai.

Serious non-compliance ki penalty: per instance takreeban ₹250 crore — multiple violations ke liye aggregate penalties mein upper cap nahi hai.

Yeh future risk nahi hai. Yeh India mein AI ka current legal environment hai. Aur India mein abhi deployed AI systems zyada tar DPDPA compliance ke baare mein sochkar design nahi kiye gaye the. AI governance aur DPDPA compliance ke beech bridge banana wale professionals, is waqt, rare aur valuable hain. Aap unme se ek banne seekh rahe hain.

### AI Ki Nirdharit Ke Liye Kyun Hai

Markets harmful outcomes produce karte hain jab market forces khud hi unhe correct nahi karte. AI ke liye, tin market failures regulation justify karte hain:

**Information asymmetry:** AI systems ke users aksar assess nahi kar sakte ki AI kaam kaise karta hai, woh kaunsa data use karta hai, ya woh kaunse risks create karta hai. AI diagnostic tool use karne wala ek patient ko koi rasta nahi hai woh tool biased hai ya nahi evaluate karne ka.

**Externalities:** AI systems un logon ko harm kar sakte hain jo transaction ka party nahi hain. Ek bank ka credit AI loan applicants ko harm kar sakta hai jo uske assess karne ke liye kabhi agree nahi kiye the.

**Accountability gaps:** Regulation ke bina, AI systems harm cause karte hain toh kisi ko bhi accountable hold karna aksar impossible hota hai. Algorithm ko legal standing nahi hai. Vendor customer ko blame karta hai. Customer algorithm ko blame karta hai.

India hybrid approach chuna hai: ek cross-sectoral data protection law (DPDPA) jo har personal data processing par apply hoti hai, aur financial, insurance, aur securities regulators se sector-specific AI governance requirements ke saath milakar.

[BRANCH: "Data Fiduciary kya hai? Yeh mere liye kya matlab hai?"]
→ Alternative 1: Analogy

### DPDPA 2023 — Core Obligations

DPDPA tin roles establish karta hai:

**Data Fiduciary:** personal data processing ka purpose aur means decide karne wala entity. Primary legal accountability bear karta hai. Almost all AI deployments mein: AI deploy karne ka decision lene wali organisation.

**Data Processor:** Data Fiduciary ke naam mein, aur uske instructions ke under, personal data process karne wala entity. Example: ek bank ke naam mein customer data process karne wala AI vendor. Bank Fiduciary hai; vendor Processor hai.

Yeh hain Fiduciary ke saat core obligations:

**1. Lawful Processing** — personal data valid legal basis ke saath hi process kiya ja sakta hai — primarily consent most commercial processing ke liye. Legal basis ke bina personal data process karne wala AI system unlawfully process kar raha hai chahe uski technical quality kisi bhi tarah ki ho.

**2. Purpose Limitation** — ek purpose ke liye collect kiya gaya data doosre purpose ke liye use nahi kiya ja sakta bina ek separate legal basis ke. Customer transaction data (payment processing ke liye collect kiya gaya) credit risk scoring ke liye use karne wala AI system potentially apne stated purpose se aage ka data use kar raha hai.

**3. Data Minimisation** — stated purpose ke liye necessary personal data hi collect kiya jaana chahiye. AI system ko 50 data fields use nahi karne chahiye agar 15 sufficient hain.

**4. Accuracy** — Data Fiduciaries ensure karna chahiye ki AI systems mein use kiya gaya personal data accurate hai aur up to date rakha jaata hai. Yeh Pillar 3 (Data Quality Checks) se sidha connect hota hai.

**5. Data Principal Rights** — jinki data process kiya ja raha hai un logon ko rights hain: access, correction, erasure, aur objection. Personal data process karne wala AI system in rights ka jawab dene ki kshamta rakhna chahiye.

**6. Security Safeguards** — Data Fiduciaries "reasonable security safeguards" implement karna chahiye personal data ko breach se protect karne ke liye. Yeh Pillar 4 (Data Security) se sidha connect hota hai.

**7. Breach Notification** — jab personal data breach hota hai, Data Fiduciary Data Protection Board aur affected Data Principals ko notify karna chahiye. Yeh Pillar 8 (Audit Logs) se connect hota hai.

### Consent Architecture

DPDPA 2023 ke under Consent: free, specific, informed, unconditional, aur unambiguous hona chahiye. Pre-ticked box consent nahi hai. Terms and conditions mein buried hona informed nahi hai. "We may use your data for various purposes" specific nahi hai.

Consent par aadharit personal data process karne waali AI systems ke liye — jo most commercial AI hai — consent specific AI processing purpose ke liye obtain kiya jaana chahiye. AI recommendation engine AI-based profiling ke liye consent chahiye. AI HR tool AI-assisted assessment ke liye consent chahiye. Basic account registration ke liye obtain kiya gaya consent AI profiling ke liye separate consent ke bina extend nahi hota.

[BRANCH: "Consent valid banati hai kya? Consent asli hai yeh main kab jaanu?"]
→ Alternative 2: ELI5

### India Ke Sector Regulators

DPDPA ke upar, India mein sector-specific AI governance requirements chaar key regulators se hain:

**RBI (Banks, NBFCs, payments):** Board-level AI governance, audit trail, explainability, model validation. RBI ka Master Direction on IT Governance 2021 sabhi scheduled commercial banks aur select NBFCs par apply hota hai. India ka banking sector India mein technology professionals ka sabse bada employer hai — RBI ke AI governance requirements samajhna ek sidha career asset hai.

**IRDAI (Insurance):** Board level par Information Security Committee, AI systems ko cover karne waali comprehensive information security framework, third-party AI providers ke liye mandatory vendor assessment. Insurance AI sabse tezi se deployed sector hai — underwriting, claims, fraud detection, customer service.

**SEBI (Capital markets):** AI/ML governance framework, kill switch, periodic model validation, disclosure. SEBI ne algorithmic trading systems ke liye kill switches man maaga hai 2012 mein — India ka sabse experienced AI regulator banaya. Agar aap fintech ya capital markets ke baare mein soch rahe hain, SEBI ka framework essential knowledge hai.

**Companies Act + MCA (All registered companies):** AI shamil material risks ke liye Director accountability. Section 166 (duty of care and diligence) aur Section 134 (board report on internal controls) AI ko material business risk ke roop mein apply hote hain. Woh director jo AI deployment approve karta hai bina uske governance architecture samajhne ke — woh apna duty of diligence discharge kar raha hai ya nahi yeh sawal hai.

### India Ki National AI Policy — Trajectory

India mein abhi tak comprehensive AI-specific law nahi hai — EU jaise jo EU AI Act enact kiya hai. India ka current AI governance framework enacted DPDPA, sector-specific regulations, aur NITI Aayog aur MeitY se aane waale advisory principles ko jodta hai.

NITI Aayog ka "Responsible AI" document tin principles identify karta hai: safety and reliability, equality and non-discrimination, privacy and security, transparency, accountability, aur protection of positive human values. Yeh advisory hain — law nahi — lekin yeh batate hain ki India ka regulatory trajectory kahan ja raha hai.

Proposed Digital India Act batata hai ki India risk-based classification approach ke taraf ja raha hai — EU AI Act ki tarah. Is trajectory ko samajhne ka professional advantage: aap jo governance architectures aaj banate hain woh bhavishya ke requirements ko absorb karne ke liye design kiye ja sakte hain, poori rebuild ke bina.

[BRANCH: "Kaunsa regulator mere liye apply karta hai? Main kaunse rules follow karoon yeh main kaise jaanu?"]
→ Alternative 3: Examples

### Mukhtasar — Session 8 Se Pehle Sochne Ke Liye

India ka AI ke liye regulatory environment active hai, accelerating hai, aur consequential hai. DPDPA law hai. RBI, IRDAI, aur SEBI requirements in force hain. Is landscape ko samajhne wale professionals aaj rare hain aur agle das saal tak valuable rahenge.

Tin questions aapke samajh ke liye:

1. Data Fiduciary aur Data Processor mein fark kya hai? Agar ek company AI vendor use karke apne customer data ko analyse karti hai, toh Fiduciary kaun hai aur Processor kaun hai?
2. Tin core DPDPA obligations ka naam batayen jo sidha AI system ko kaise design kiya jaana chahiye is par affect karti hain.
3. Ek student kehta hai: "DPDPA sirf badi companies par apply hoti hai jo customer data ka zyada hone. " Yeh accurate hai?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "Data Fiduciary kya hai? Yeh mere liye kya matlab hai?"
> **Purpose:** restaurant analogy use karke Fiduciary/Processor distinction samjhao
> **Duration:** ~2 min

Ise restaurant ki tarah socho.

**Data Fiduciary** restaurant ka malik hai. Malik decide karta hai ki kaunsa food serve karna hai, kaune ingredients use karna hai, aur menu kaisa hoga. Malik food ki quality aur safety ke liye responsible hai. Agar koi sick ho jata hai, toh malik accountable hai — kisi farmer se nahi, delivery driver se nahi, chef se nahi. Malik primary responsibility bear karta hai.

**Data Processor** chef hai. Chef malik ke instructions ke under ingredients ko process karta hai. Chef decide nahi karta ki kya cook karna hai — woh malik jo bhi batata hai woh cook karta hai. Food bad hai toh malik responsible hai, chef nahi.

Ab isse AI par apply karo. Ek bank decide karta hai ki woh AI system deploy karega customer data analyse karne ke liye. Bank Data Fiduciary hai — woh decide karta hai ki kaunsa data process karna hai aur kyun. Jo AI vendor system built karta hai aur operate karta hai, woh Data Processor hai — woh bank ke instructions ke under data process karta hai.

Agar AI system DPDPA violate karta hai — keh lo, woh customer data use karta hai bina proper consent ke — toh bank hi Data Protection Board fine karega. Vendor nahi. Kyunki bank decide kiya tha ki data us tarah use ho.

Lekin vendor ko bhi obligations hain. Vendor data ko sirf bank ke instructions ke under process karna chahiye, security safeguards implement karna chahiye, aur bank ko data principal rights requests ka jawab dene mein help karni chahiye. Dono ke obligations hain, lekin Fiduciary ke zyada extensive hain.

Aapke liye professional ke roop mein: agar aap AI deploy karne waali company mein kaam karte hain, toh aapki company almost always Data Fiduciary hai. Aap primary legal accountability bear karte hain. Is liye AI governance literacy mahatvapurn hai — aap wahi hai jo AI ko compliant ensure karna hai, sirf technically working nahi.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "Consent valid banati hai kya? Consent asli hai yeh main kab jaanu?"
> **Purpose:** DPDPA ke under valid consent ko simplest tarike se samjhao
> **Duration:** ~2 min

Valid consent ke baare mein sochne ka sabse aasan tarika. Yeh paanch cheezon mein sab honi chahiye:

**Free** — aap forced ya tricked nahi the. Agar company kehti hai "agree to our terms or we'll delete your account," toh yeh free consent nahi hai.

**Specific** — aap exactly jaante hain ki aap kya agree kar rahe hain. "We may use your data for various purposes" specific nahi hai. "We use your purchase history to recommend products you might like" specific hai.

**Informed** — aap actually samajh rahe hain ki aap kya consent kar rahe hain. Agar consent request 40 pages of terms and conditions mein fine print mein buried hai, toh yeh informed nahi hai. Agar yeh clear, plain-language explanation hai, toh yeh informed hai.

**Unconditional** — ek cheez ke liye consent doosri cheez ke liye bundled nahi aati. Account create karne ke liye consent AI profiling ke liye automatically include nahi hoti. Har purpose ke liye apni khud ki consent ki zaroorat hai.

**Unambiguous** — aap clearly agree kiye hain. Pre-ticked box ambiguous nahi hai — yeh consent ke opposite hai. Aap actively kuch karna hoga — "I agree" click karna, box check karna, sign karna — yeh batane ke liye ki aapne consent diya hai.

AI ke liye key insight: agar ek company aapka data collect karti hai jab aap account ke liye sign up karte hain, aur phir us data ko AI ko train karne ke liye use karti hai — credit scoring, job screening, medical risk assessment — toh yeh ek alag purpose hai. Account-signup consent iske liye cover nahi karta. Company ko AI processing ke liye separate, specific consent ki zaroorat hai.

India ki zyada tar companies abhi tak is taraf resolve nahi hui hain. AI already running hai. Consent architecture basic data collection ke liye design kiya gaya tha, AI processing ke liye nahi. Woh gap closing India mein DPDPA compliance teams ke liye right now ek active kaam hai.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "Kaunsa regulator mere liye apply karta hai? Main kaunse rules follow karoon yeh main kaise jaanu?"
> **Purpose:** alag alag organisations ke liye regulatory mapping ke worked examples
> **Duration:** ~2 min

Yahan chaar organisations hain, aur aap unki applicable regulatory frameworks ka map karenge:

**1. AI-powered personal loan processing provide karne wali ek private sector bank.**
Applicable regulators: **RBI + DPDPA + Companies Act.** RBI ka Master Direction on IT Governance board-level AI governance, audit trails, aur explainability ki zaroorat karta hai. DPDPA apply hoti hai kyunki AI personal data process karta hai. Companies Act apply hota hai kyunki AI directors account for karne wala ek material operational risk hai.

**2. AI diagnostics ko B2B service ke roop mein hospitals ko provide karne wali ek Series B health-tech startup.**
Applicable regulators: **DPDPA + Companies Act.** Health data DPDPA ke under sensitive personal data hai — tin obligations apply hoti hain. India mein healthcare-specific AI framework abhi nahi hai — yeh ek regulatory gap hai. Startup ko DPDPA ka comply karna hoga aur ensure karna hoga ki uski governance architecture future healthcare AI regulations ko absorb karne ke liye robust enough hai.

**3. AI ko motor vehicle claims assessment ke liye use karne wali ek general insurance company.**
Applicable regulators: **IRDAI + DPDPA + Companies Act.** IRDAI ka Information and Cyber Security Guidelines 2023 Information Security Committee, comprehensive security framework, aur vendor assessment ki zaroorat karta hai. DPDPA customer claim data ke liye apply hoti hai. Companies Act director accountability ke liye apply hota hai.

**4. AI ko production quality control ke liye deploy karne wali ek listed manufacturing company.**
Applicable regulators: **Companies Act + SEBI LODR + DPDPA.** Listed company ke roop mein, SEBI ke Listing Obligations and Disclosure Requirements apply hote hain. Companies Act director accountability ke liye apply hota hai. DPDPA apply hoti hai agar employee ya customer data AI mein process hota hai.

Key insight: **DPDPA aur Companies Act near-universal hain.** India mein almost har AI deployment par woh apply karte hain. Sector-specific frameworks — RBI, IRDAI, SEBI — industry ke aadhar par layers add karte hain. Jo AI governance architecture sector framework ko satisfy karta hai woh almost always DPDPA baseline ko bhi satisfy karta hai — lekin vice versa nahi.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "Data Fiduciary kya hai? Yeh mere liye kya matlab hai?" | After "AI Ki Nirdharit Ke Liye Kyun Hai" — before DPDPA Obligations | Alt 1: Analogy |
| 2 | "Consent valid banati hai kya? Consent asli hai yeh main kab jaanu?" | After Consent Architecture — before Sector Regulators | Alt 2: ELI5 |
| 3 | "Kaunsa regulator mere liye apply karta hai? Main kaunse rules follow karoon yeh main kaise jaanu?" | After National AI Policy — before Closing | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Hindi translation of English v1.0 | Arena Agent |
