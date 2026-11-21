---
title: WS-T1-S08 — Global AI Governance — Tutor Script (Hindi)
lesson_id: WS-T1-S08
tier: 1
sequence: 8
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: Supabase lessons table (module_id: be67feac-8b76-48ce-8488-41bd40e2b5b2, sequence: 8)
source_vault: 03_Verticals/02_MindFleet-Academy/06_Delivery-Toolkit/Tier1/WS-T1-S08_Global-AI-Governance.md
translation_of: Academy-Tutor-Script-WS-T1-S08-Global-AI-Governance-en-v1.0.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
---

# Tutor Script — WS-T1-S08: AI Governance Around the World (Hindi)

> **यह स्क्रिपट क्या करता है:** Session 8 के concepts को संवादात्मक शैली में पढ़ाने वाला voice tutor script — EU AI Act ka risk classification approach, LLM Applications ka OWASP Top 10, aur other global frameworks.
>
> **उपयोग विधि:** मुख्य स्क्रिपट प्रमुख शिक्षण है. विकल्प实验室 points पर triggered होते हैं.

---

## MAIN SCRIPT

### शुरुआत — समुद्र पार गया fine

May 2023 में, Italy ki data protection authority Italy mein ChatGPT temporarily ban kiya — GDPR compliance ki worries bithaya. OpenAI, ek US company, Italian regulator ki requirements ko pura karne aur service restore karne ke liye respond karne ke liye مجبور thi.

Yeh global AI governance ka naya reality hai: AI kahaan built hua tha nahi, balki kahaan deployed hua hai — yeh batata hai ki kaunse laws apply karte hain. EU citizens ko affect karne wali ek Indian AI company EU AI Act ki scope mein aati hai. Indian citizens ka data process karne wali ek US company DPDPA scope mein aati hai.

AI governance professional jo sirf apne desh ki regulations samajhta hai, woh sirf apne desh mein qualified hai. Jo global frameworks samajhta hai woh kahin bhi kaam kar sakta hai — aur internationally operate karne wali kisi bhi company ko advise kar sakta hai.

### Indian Professionals Ke Liye Global Frameworks Kyun Zaroori Hain

Teen reasons:

**Indian companies EU markets mein export karti hain.** Agar koi Indian company EU customers ko products ya services sell karti hai, ya EU residents ka data process karti hai, toh woh EU AI Act ki scope mein aa sakti hai. EU clients ke liye AI built karne wali Indian IT services companies EU compliance requirements face karti hain.

**Indian professionals global companies mein kaam karte hain.** India mein operate karne wali Multinational companies global AI governance frameworks use karti hain. NIST AI RMF aur EU AI Act requirements samajhne wala Indian professional global compliance programmes mein contribute kar sakta hai.

**India ki apni frameworks global precedents se influenced hain.** NITI Aayog ki Responsible AI principles GDPR ki principles ki aawaj deti hain. India ka proposed AI risk classification approach EU AI Act ki structure ko mirror karta hai. Global frameworks samajhna aapko batata hai ki India ki regulations kaunse direction mein ja rahi hain.

### EU AI Act — Risk Classification Approach

EU AI Act, 2024 mein enact hua aur 2025–2026 tak progressively force mein aa raha hai. Yeh duniya ka pehla comprehensive AI-specific law hai. India ka DPDPA (jo data protection ke baare mein hai) ya sector regulations ke jaisa nahi, EU AI Act specifically AI systems ke baare mein hai — woh kya hai, woh kaunse risks create karta hai, aur woh kaunse governance require karta hai.

Is risk classification approach — AI systems ko risk level se tier karke governance requirements ko us tier ke liye calibrate karna — duniya bhar mein sabse zyada discuss hua AI governance framework hai. India jaise multiple countries is approach se influenced frameworks develop kar rahi hain.

Chaar risk tiers:

**Tier 1 — Unacceptable Risk (Prohibited):** Woh AI systems jo fundamental rights ke khilaf risks create karte hain, directly ban kiye gaye hain. Examples: governments ka social scoring systems, public spaces mein real-time biometric surveillance, subliminal techniques se logon ko manipulate karne wali AI. Prohibited ka matlab hai ki governance architecture quality beesh hi kyun na ho, deployment allowed nahi hai.

**Tier 2 — High Risk:** Woh AI systems jo logo ki safety, health, fundamental rights, ya livelihoods ko significantly affect kar sakte hain. Key high-risk categories: critical infrastructure, education, employment, credit scoring aur insurance risk assessment jaise essential services, law enforcement, migration aur border control, administration of justice. Yeh require karte hain: technical documentation, quality management, human oversight, logging, transparency, accuracy standards, deployment se pehle conformity assessment.

**Tier 3 — Limited Risk:** Specific transparency obligations wala AI systems — primarily chatbots aur synthetic content generate karne wale systems. Users ko batana chahiye ki woh AI se interact kar rahe hain.

**Tier 4 — Minimal Risk:** Negligible risk wala AI systems — spam filters, video games mein AI, recommendation engines jahan failure ka limited consequence ho. Applicable data law ke alawa mandatory governance requirements nahi hain.

[BRANCH: "My AI system multiple tiers mein aa gaya? Kaunsa apply hoga?"]
→ Alternative 1: Analogy

### OWASP Top 10 for LLM Applications

OWASP — Open Web Application Security Project — free, open security standards publish karta hai. LLM Applications ke liye iski Top 10 duniya bhar mein security risk identification ka practitioner standard hai. Zyada tar enterprise security teams OWASP ko baseline use karti hain.

Ten vulnerabilities:

**LLM01 — Prompt Injection:** Woh malicious inputs jo AI ki intended behaviour ko override karte hain.

**LLM02 — Insecure Output Handling:** AI ki output ko validation ke bina downstream systems use kiya ja raha hai.

**LLM03 — Training Data Poisoning:** Malicious actors training dataset ko contaminate karte hain.

**LLM04 — Model Denial of Service:** Woh computationally expensive inputs jo AI ko degrade karte hain.

**LLM05 — Supply Chain Vulnerabilities:** Woh weaknesses jin par AI depend karta hai, third-party components mein.

**LLM06 — Sensitive Information Disclosure:** AI apne training data se sensitive information reveal karta hai.

**LLM07 — Insecure Plugin Design:** Woh plugins jo adequate security controls ke bina add kiye gaye hain.

**LLM08 — Excessive Agency:** AI agents ko necessary se zyada authority diya gaya hai.

**LLM09 — Overreliance:** Users appropriate verification ke bina AI outputs ko rely karte hain.

**LLM10 — Model Theft:** Crafted query patterns se AI models extracted kiye ja rahe hain.

Key connection: OWASP ka Top 10 ek separate risk framework nahi hai — yeh aapke Periodic Table jo aap ek baar cover kar chuke hain, us risks ka ek security-specialised view hai. LLM01 (Prompt Injection) aur LLM08 (Excessive Agency) Technology Risk elements hain. LLM03 (Training Data Poisoning) ek Data Risk element hai. LLM09 (Overreliance) ek Human Risk element hai.

[BRANCH: "OWASP mein kaunsa risk sabse dangerous hai? Main kis baare mein worry karo?"]
→ Alternative 2: ELI5

### Other Global Frameworks

Teen frameworks aapko naam se jaana chahiye:

**NIST AI RMF (US):** US National Institute of Standards and Technology ka voluntary framework for AI risk management — chaar functions: GOVERN, MAP, MEASURE, MANAGE. Duniya bhar mein baseline ke roop mein widely adopted.

**ISO/IEC 42001 (International):** AI management systems ka international standard — ISO 9001 (quality) jaisa. Verified AI governance posture chahne wali organizations ko yeh certifiable management system framework provide karta hai.

**UNESCO Recommendation on AI Ethics (Global):** 193 member states ne adopt kiya hua non-binding recommendation — available hone wala sabse globally representative AI ethics guidance.

Quintuple Governance Cycle aur Eight Pillars par built aapka governance architecture in sabse broadly consistent hai.

[BRANCH: "EU AI Act Indian companies par apply karta hai? Main India mein hoon, EU nahi."]
→ Alternative 3: Examples

### Mazmoon — Session 9 Se Pehle Sochna

Aap ab globally fluent hain. Aapne India ka regulatory landscape aur sabse zaroori international frameworks samajh liya hai. Session 9 mein — penultimate session — aap Autonomous Enterprise lens se sab kuch milayenge: AI governed duniya businesses, careers, economy ke liye kaisi hai?

Teen questions aapke samajhne ke liye:

1. Ek recruitment company AI use karke job applications ko screen karti hai. EU AI Act ke under, yeh kaunse tier mein aati hai, aur governance requirements ke liye iska kya matlab hai?
2. LLM01 (Prompt Injection) aur LLM08 (Excessive Agency) ke beech difference kya hai? Excessive Agency agentic AI deployments mein kyun particularly dangerous hai?
3. Ek Indian IT company European bank ke liye AI-powered credit assessment system built kar rahi hai. EU AI Act Indian company par apply karta hai?

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** "My AI system multiple tiers mein aa gaya? Kaunsa apply hoga?"
> **Purpose:** risk classification ke baare mein batao jab systems multiple tiers span karti hain.
> **Duration:** ~2 min

Ise construction ke liye building codes ki tarah socho.

Woh building jise school ke roop mein use kiya jata hai, warehouse se alag safety requirements rakhta hai. Building code nahi kahta "yeh building 50% school hai aur 50% warehouse." Woh kahta hai: agar is building ka koi bhi hissa school ke roop mein use ho raha hai, toh school safety requirements poori building par apply hote hain.

EU AI Act ek hi tarike se kaam karta hai. Agar aapka AI system kisi aisi cheez ko kare jo higher-risk tier mein aati hai — credit scoring (High Risk) jaise — toh High Risk requirements poore system par apply hoti hain, chahe doosre hisse apni alag se Minimal Risk hote hain.

Ek hospital AI system jo do cheezein karti hai socho: appointments schedule karti hai (apni alag se Minimal Risk) aur diagnostic recommendations provide karti hai (High Risk). EU AI Act nahi kahta "schedule part theek hai, diagnostic part ke liye hi governance chahiye." Woh kahta hai: yeh system High Risk hai kyunki yeh high-risk function perform karta hai. Poore system — schedule ke saath — High Risk governance requirements pura kare.

Yeh principle hai: **the highest applicable tier governs the entire system.** Yeh kyunki lower-risk hisse dangerous hain nahi — yeh kyunki aap kisi ek AI system ke vibhinn functions ke governance ko aasani se alag nahi kar sakte. Woh diagnostic AI jo scheduling AI ke saath data share karta hai, uske pure ko govern kiya jaana chahiye.

Yehi liye classification mein context mahatvapurn hai. Ek hi AI technology — natural language processing jaise — kya karna hai uske aadhar par alag alag tiers mein aa sakta hai. E-commerce site par customers ke liye products find karne wala chatbot Limited Risk hai. Medical advice provide karne wala chatbot High Risk hai. Technology ek hi hai. Function tier ko decide karta hai.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** "OWASP mein kaunsa risk sabse dangerous hai? Main kis baare mein worry karo?"
> **Purpose:** most consequential OWASP vulnerabilities highlight karo.
> **Duration:** ~2 min

Agar aap sirf ek cheez ke baare mein worry karoge, toh **LLM08 — Excessive Agency** ke baare mein karo.

Yeh kyun. Ise is tarike se socho: doosre OWASP risks ke baare mein AI galtiyan karne ke cheezein hain. Prompt injection kisi ke AI ko trick karna hai. Training data poisoning kisi ke AI ki knowledge ko contaminate karna hai. Model theft kisi ke AI ko steal karna hai. Yeh sab buri hain — lekin yeh mostly AI ko attack karne ke baare mein hain.

Excessive Agency alag hai. Yeh AI ke paas zyada power hone ke baare mein hai. Yeh attack nahi hai — yeh ek design choice hai jo risk create karta hai.

Socho aap apne assistant ko company ka credit card do aur kaho "jo bhi supplies aapko chahiye order karo." Yeh theek hai agar assistant pens aur paper order kar raha hai. Lekin agar assistant expensive equipment order karne lag jaye, ya woh orders place kare jo company ko long-term contracts mein commit kar de, toh problem hai ki assistant ko trick kiya gaya tha yeh nahi — problem hai ki assistant ke paas zyada authority tha.

Woh AI agent ke liye jo tool access rakhta hai — jo emails send kar sakte hain, purchases make kar sakta hai, records modify kar sakta hai — excessive agency ka matlab hai use zyada access dena jo use chahiye. Woh customer service AI jo refunds issue kar sakta hai, woh sirf itne refunds issue kar sakta hai jab tak ek nishchit amount tak ho. Agar uske paas unlimited refund authority hai, toh yeh excessive agency hai. AI malicious nahi hai — woh boundaries ke bina operate kar raha hai.

"Agentic" AI mein yeh zyada dangerous hai — woh AI jo khud actions le sakta hai. AI agent jo emails send kar sakta hai, transactions make kar sakta hai, ya data modify kar sakta hai, appropriate limits ke bina agar woh kar sakta hai, toh woh real-world harm scale par cause kar sakta hai. Intelligence ke liye nahi — accountability ke bina power rakhne ke liye.

Fix behtar AI nahi hai. Behtar governance: AI kya kar sakta hai use limit karna, woh har action take jo karta hai uske liye log karna, aur consequential decisions ke liye human approval require karna. Yeh woh governance architecture hai jo aap seekh rahe hain — aur yeh excessive agency ka direct response hai.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** "EU AI Act Indian companies par apply karta hai? Main India mein hoon, EU nahi."
> **Purpose:** EU AI Act ki Indian companies applicability ke liye worked examples.
> **Duration:** ~2 min

Ha, apply karta hai — aur yahan pehle teeno concrete examples hain:

**Example 1: EU bank ke liye AI built karne wali Indian IT company.**
Ek Indian IT company European bank ke liye AI-powered credit assessment system built kar rahi hai. AI EU mein operate karegi aur EU persons ko affect karegi. EU AI Act, EU market par AI place karne wale providers par apply karta hai regardless of where they are based. Indian company EU market par AI place kar rahi hai — woh provider ke roop mein scope mein aati hai. Company EU AI Act requirements comply karni chahiye, high-risk AI ke liye conformity assessment, technical documentation, human oversight requirements ke saath.

**Example 2: EU customers ko sell karne wali Indian e-commerce company.**
Ek Indian e-commerce company EU customers ko products ship karne wali website launch kar rahi hai. Company EU visitors ke liye product suggestions personalise karne wali AI recommendation engine deployed kar rahi hai. AI EU residents ka personal data process karti hai aur product recommendations ke baare mein decisions leti hai. Yeh company ko EU AI Act ki scope mein lati hai — AI "placed on the EU market," EU users ke liye available hone se, jabki company India mein based hai.

**Example 3: EU clinic customers ke liye Indian health-tech startup.**
Ek Indian health-tech startup Germany aur France mein clinics ke liye AI-assisted diagnostic reports provide karti hai. AI EU patients ka data process karta hai aur clinical recommendations generate karta hai. Yeh EU AI Act ke under high-risk AI hai (healthcare safety-critical AI). Indian startup EU AI Act high-risk requirements comply karni chahiye — technical documentation, human oversight, logging, accuracy standards, conformity assessment — company India se operate kar rahi hai.

Key principle: **EU AI Act apply karta hai AI kahaan deployed hai aur woh kaunse logon ko affect karta hai — company ka headquarters kahan hai nahi.** Agar aapka AI EU persons ko affect karta hai — customers, patients, employees, ya users ke roop mein — aap scope mein hai. Yehi liye global fluency mahatvapurn hai: jo Indian professional EU AI Act samajhta hai, woh apni company ko compliance failures se bachane mein help kar sakta hai jo market access block kar sakte hain, fines attract kar sakte hain, ya reputation damage kar sakte hain.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Location in Main Script | Alternative |
|---|---|---|---|
| 1 | "My AI system multiple tiers mein aa gaya? Kaunsa apply hoga?" | EU AI Act tiers ke baad — OWASP se pehle | Alt 1: Analogy |
| 2 | "OWASP mein kaunsa risk sabse dangerous hai? Main kis baare mein worry karo?" | OWASP Top 10 ke baad — Other Global Frameworks se pehle | Alt 2: ELI5 |
| 3 | "EU AI Act Indian companies par apply karta hai? Main India mein hoon, EU nahi." | Other Global Frameworks ke baad — Closing se pehle | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | English v1.0 ka Hindi translation | Arena Agent |
