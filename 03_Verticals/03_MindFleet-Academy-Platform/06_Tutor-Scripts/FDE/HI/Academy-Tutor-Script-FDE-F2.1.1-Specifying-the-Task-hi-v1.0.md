---
title: FDE-F2.1.1 — Specifying the Task — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F2.1.1
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 1
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 3, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.1.1_Specifying-the-Task.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F2.1.1: task ko specify karna

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F2, Unit 3, Lesson 1 — task को specify करना padhati है। Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points परचालित होती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्प्ट

### शुरुवात — मॉडल ने वही किया जो आप ने कहा

यूज़ करें कि एक team एक feature ship कर रही है jo customer complaints के लिए reply draft करती है। prompt kahati है: "is complaint पर एक helpful response लिखो। empathetic और concise raho।"

demo में यह काम करता है। phir production में:

एक customer kahti है "is mahine tiha delay ho gaya।"मॉडल warm apology और 10% discount का offer देता है। jo चाहिए था एक apology और एक escalation। एक customer kahti है "आपका driver rude tha।"मॉडल एक sympathetic note delivery times पर देता है। jo चाहिए था एक acknowledgement और एक callback। एक customer kahti है "3 weeks ho गए refund नहीं mila।"मॉडल एक gracious thank-you patience का देता है। jo चाहिए था एक refund status और एक date।

in sab outputs में कुछ भी wrong नहीं है, ठीक है।मॉडल ने वही किया jo prompt ne kaha था। prompt ne helpful, empathetic और concise manga, aurवह punya produced text दिया jo tino hai।उसने discount invent किया kyoki discount helpful होता hai।उसने kabhi refund का naam नहीं लिया kyoki कोई भी नहीं bola था की refunds kare हैं।

paardha यह है की "model reliable नहीं है" नहीं है। paardha यह है की **"be helpful" एक specification नहीं है** — एक aspiration है, aurमॉडल इसकी har khaali जगह को एक maqbool guess से bhar देता है। jo भी khaali जगह aap chhodte हैं वह एक फ़ैसला है jo aap ne us chiz को दिया है jise उसके लिए responsible नहीं था।

[BRANCH: "specification ka matlab kya hai? iska prompt se kya farak hai?"]
→ वैकल्पिक 1: analogy

### ek task ek specification hai, wish nahi

prakriya में, model-backed features chhah predictable जगह पर fail होती हैं, और har एक aise chiz से मिलता है jo aap ne likha नहीं था:

**input boundary** —मॉडल malformed, khaali ya out-of-domain input को बिना bataye handle कर लेता है। aap को likhana चाहिए की valid input क्या है, और jab वह नहीं है tab क्या करना है।

**output shape** —मॉडल अपना format, length और structure chun लेता है। aap को exact shape likhna चाहिए, और की khaali result kaisa dikhta है।

**decision authority** —मॉडल यह फ़ैसला करता है की वह क्या फ़ैसला कर सकता है। aap को likhna चाहिए की वह क्या फ़ैसला कर सकता है, क्या escalate करना चाहिए, क्या refuse करना चाहिए।

**failure behaviour** —मॉडल एक maqbool chiz invent करता है। aap को likhna चाहिए की jab वह comply नहीं कर सकता tab क्या करना है।

har एक ऊपर वाला एक specification का सवाल है, और har एक का jawab aap prompt likhne से पहले de सकते हैं।

### adjectives constraints nahi hain

jab एक prompt inconsisten output देता है, तो pehla reaction adjectives jodna है — be more precise, be accurate, do not hallucinate। यह कुछ नहीं करता, kyoki adjectives constraints नहीं hain।मॉडल "be accurate" को pura करने का कोई tarika नहीं है siwaye ज़्यादा confident बनाने के लिए।

> *(ऑडियो व्याख्या)*: अनस्ट्रक्चर्ड विश की तुलना में स्पष्ट टास्क स्पेसिफिकेशन यह तय करता है कि इनपुट क्या है, आउटपुट फ़ॉर्मैट क्या है, और किन कंस्ट्रेंट्स का पालन करना है।


doosra version checkable है। aap bullets ginti हैं, verbs check कर सकते हैं, confirm कर सकते हैं की citations asal fields का naam लेती हैं, और khaali case को detect कर सकते हैं। pehla version bilkul checkable नहीं है — मतलब वह testable नहीं है, मतलब maintainable नहीं है।

**एक specification वह है jo aap test कर सकते हैं। baaki sab एक hope है jo सही punctuation के साथ।**

### saat specification fields

सात fields। yaad करने की कोई framework नहीं — एक checklist है taaki कुछ भी chhodne को na chore —मॉडल से invent नहीं करना pade.

**1. task statement** — एक sentence, एक verb। "एक customer complaint और उसके case record de, उसके reply का एक skeleton banao जिसमें: एक acknowledgement, current status, और next action ho।" अगर aap को "और भी" चाहिए, तो aap के do tasks हैं और उन्हें alag alag specify करना चाहिए।

**2. input contract** — क्या आता है, और क्या aane नहीं है। required fields, optional fields, domain limits, size limits। last one है जहाँ systems chupke से toot jati हैं — truncation से overflow input अपने aap को jo भी half drop हुआ उसके jawabमॉडल confidently देता है।

**3. output contract** — shape, sentiment नहीं। format, length (एक ginti के roop में, adjective नहीं), required elements, khaali result, forbidden elements। tone tab एक enforceable constraint ban jati है एक hope नहीं।

**4. decision authority** — वह क्या फ़ैसला कर सकता है, क्या escalate करना चाहिए, क्या refuse करना चाहिए। बिना is field के, system वह फ़ैसला karega jo aap ne authorize नहीं किया — burai से नहीं, kyoki कोई भी नहीं bola था की वह faisle aap के the.

**5. grounding requirement** — किसी source से। "jab तक दिया गया case record से answer do। अगर record में information नहीं है, तो 'not recorded in the case' bolo और ruk jao।" वह single sentence एक system में difference है jo abstain करता है और एक system jo khaali जगह को एक maqbool invention से bhar देता है।

**6. failure behaviour** — naam दिया गया, implied नहीं। har failure class के लिए, required response likho: missing required input, input out of scope, context insufficient, conflicting constraints.

**7. success criteria** — एक achha output kaisa dikhta है, measure karke। "accurate और helpful" नहीं। कुछ aisa jise कोई anjaan भी score कर sake। यह aap के evaluation set banegi Strand F4 में।

### determinism ek specification ki property hai

एक useful mental model:मॉडल एक function है prompt से outputs की distribution तक। aap wish karke us function को deterministic नहीं bana सकते। aap constraints jodke distribution को narrow करते हैं, jab तक bacha हुआ variance acceptable ya detectable ho.

अगर aap नहीं bata सकते की क्या count होगा एक गलत jawab का, तो aap ne task specify नहीं किया — aap ne एक mood बताया है।

### specification prompt se pehle aati hai

specification एक document है की system क्या करना चाहिए, jo team का jo भी requirements का form है usme likha गया है। prompt इसके एक implementation है।

jab spec सिर्फ़ prompt string के अंदर rahti है, तो तीनों chiz होती हैं: इसके कोई बिना prompt syntax padhe review नहीं कर सकता, इसके model से alag test नहीं किया जा सकता, और यह chupke से badal jati है jab कोई "wording improve" करता है।

[BRANCH: "kya aap ek asli example dikha sakte hain ek specification failure ka?"]
→ वैकल्पिक 2: examples

### jab task specify nahi ho sakti

chapter के aakhir में honesty confidence से ज़्यादा value रखती है।

कुछ tasks genuinely open-ended हैं। "is onboarding flow को improve करने के तीनों tarike suggest करें" का कोई closed output contract नहीं है, और force करने से dull compliance मिलती है। open-ended kaam के लिए, specification output shape से process और constraints तक shift होती है।

uncertainty एक specification failure नहीं है — silence है। एक spec jo kehti है "hum नहीं जानते kiमॉडल multi-issue tickets kare handle karegi; record करें और escalate करें" एक valid specification है। इसमें एक input contract, एक output contract, और एक failure behaviour है। यह unknown होने में honest है और unknown को observable banati है।

failure mode uncertainty नहीं है। यह एक specification है jo pretend करती है की uncertainty exist नहीं करता, इसलिए कुछ measure नहीं करता और कोई नहीं sikhta asal behavior tab jabki कोई customer कर रहा है।

### woh ek jo important hai

> **एक specification वह है jo aap test कर सकते हैं। baaki sab एक hope है सही punctuation के साथ.**

aap का validator lab में extra credit item नहीं है — यह proof है की specification असली है। अगर aap एक function नहीं likh सकते jo एक bura output fail करता है, तो aap ne task specify नहीं किया; aap ne एक feeling batayi है aurमॉडल से उसके साथ share करने को kaha है।

### closing — lesson 2 se pehle kya sochna hai

तीनों सवाल:

1. un chhah gaps का naam batao jo model-backed features hamesha fail होती हैं। एक kon sa hardest है close करना?
2. wish और specification में क्या farak है? एक example do.
3. kyo khaali case सबसे commonly omitted field है एक output contract में?

lesson 2 से पहले — examples और context — यह सोचना है: एक specification बताती है की output पर क्या true होना चाहिए। examples वह dikhati हैं। agla chapter है वह examples deliberately chunne का baare में na की umeed करते raho की aap ne jo पहले तीनों soche वह representative हैं।

---

## वैकल्पिक 1: analogy

> **trigger:** विद्यार्थी poochta है "specification का मतलब क्या है? इसका prompt से क्या farak है?"
> **purpose:** एक building की analogy से specification और prompt के बीच farak samjhao.
> **duration:** ~2 min

aise socho. एक specification है architectural blueprint. एक prompt है contractor का instructions construction crew के लिए।

blueprint kahati है: "यह building में तीनों floors हैं, एक reinforced foundation है, fire-rated walls हैं, और har floor पर एक exit है।" यह एक specification है। checkable है। एक inspector walk karke har item verify कर सकता है।

contractor का instructions kahati है: "एक achha building banao. sturdy banao. wiring में careful raho।" यह एक prompt है। इसमें achhe intentions हैं, लेकिन कोई भी testable नहीं है। crew "nice" और "sturdy" को us din jo भी reasonable lagega us तरह interpret karegi.

अब यह critical difference है। अगर blueprint kahati है "तीनों floors" और building में चार हैं, तो inspector immediately flag करता है। अगर prompt kahati है "sturdy banao" और building का foundation crack है, तो कोई भी notice नहीं करता tab तक jab तक वह collapse नहीं ho jati — kyoki "sturdy" kabhi define नहीं हुआ था कोई check करने वाले के लिए।

एक specification को कोई भी review कर सकता है — aap को architectural notation padhe की ज़रूरत नहीं है building में तीनों floors है यह check करने के लिए। एक prompt को सिर्फ़ वह review कर सकता है jo prompt syntax padhta है, और यह chupke से badal jati है jab कोई "wording improve" करता है।

specification prompt से पहले आती है। aap पहले blueprint likhte हैं, approve होती है, phir contractor उससे build करता है। aap crew को blank page dediye और नहीं kehte "कोई achhi chiz banao".

---

## वैकल्पिक 2: examples

> **trigger:** विद्यार्थी poochta है "क्या aap एक असली example dikha सकते हैं एक specification failure का?"
> **purpose:** production A I systems में specification failures के concrete examples.
> **duration:** ~2 min

यह हैं तीनों असली specification failures production A I systems में।

**example 1: discount inventor.** एक fintech company ne एक chatbot बनाया customer complaints का reply करने के लिए। prompt kahati थी "एक helpful, empathetic response likhna।" jab एक customer ne delayed refund की complaint की, तो chatbot ne next transaction पर 15% discount दिया। kyo? kyoki "helpful" undefined tha।मॉडल khaali जगह bhar di एक सबसे common helpful action से jo usne training data में dekhi थी: discount offer करना। company ne specify नहीं किया था की chatbot kabhi discount offer नहीं करना चाहिए, ya की वह सिर्फ़ refund status discuss karegi. तीनों weeks तक, customers को refund complaints के लिए discount offers मिलते रहे, और finance team ne pattern notice किया jab उन्हें एक unusual spike discount redemptions में dikhi.

**example 2: medical advisor.** एक healthcare platform ne A I assistant deploy किया patients को अपने symptoms samjhaane के लिए। prompt kahati थी "patient के सवाल का accurate और compassionate jawab do।" एक patient poochta है "मेरा headache brain tumor की sign hai?"मॉडल helpful और accurate banne की koshish करता है, brain tumor symptoms की detail discuss करता है — kyoki कोई भी नहीं bola था की medical advice refuse karni है। platform ne specify नहीं किया था एक decision authority field jo kehti "medical diagnosis requests must refuse karni hai।"मॉडल एक फ़ैसला किया jo use kabhi authorize नहीं किया था, और platform को regulatory investigation का saamna करना pada.

**example 3: silent fabrication.** एक legal tech company ne एक tool बनाया court filings का summary बनाने वाला। prompt kahati थी "is filing को concise summarise करें।" jab filing incomplete थी ya missing sections the, tohमॉडल उसके jo था उसका summarise किया और missing parts के लिए plausible content bhar दिया। prompt में कोई grounding requirement नहीं थी — कोई instruction नहीं था jo kehti "सिर्फ़ filing में jo है उसका summarise करें; अगर section missing है तो batao." un lawyers ne jin पर summary के aadhar पर bharosa किया उन्हें fabricated content मिला jo authoritative dikhta था। failure का discovery हुआ jab एक lawyer ne summary को original filing के साथ compare किया और significant discrepancies paye.

har तीनों में pattern है: **मॉडल khaali जगह bhar di एक maqbool guess से, kyoki khaali जगह kabhi specification में close नहीं हुई थी।** fix hamesha wahi है — har case में likh do kiमॉडल क्या kare, एक aise form में jo test ho sake. "helpful bano" एक hope है। "kabhi discount offer नहीं करना; सिर्फ़ refund status discuss करना; अगर information missing है तो 'not recorded' bolna" एक specification है।

---

## branching points summary

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "specification का मतलब क्या है? इसका prompt से क्या farak है?" | शुरुवात के बाद — "एक task एक specification है, wish नहीं" से पहले | alt 1: analogy |
| 2 | "क्या aap एक असली example dikha सकते हैं एक specification failure का?" | "सात specification fields" के बाद — "jab task specify नहीं ho सकती" से पहले | alt 2: examples |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | initial draft — adapted format: MAIN + analogy + examples | Arena Agent |
