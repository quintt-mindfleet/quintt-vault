---
title: FDE-F2.2.1 — Ingestion and Chunking — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F2.2.1
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 4
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 4, Lesson 1
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.2.1_Ingestion-and-Chunking.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F2.2.1: ingestion aur chunking

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F2, Unit 4, Lesson 1 — ingestion aur chunking ko padhati hai. Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्คริप्ट branching points पर चलायी जाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्คริप्ट

### शुरुवात — jawab corpus mein tha

ek student Tutor se poochta hai: "platform kya karta hai jab model provider unreachable ho?"

sahi jawab curriculum mein hai. yeh ek table row mein aata hai, ek heading ke niche failure behaviour ke baare mein, ek section mein jo retry policy bhi discuss karta hai: "Model provider unreachable — Return unavailable with a retryable marker; never fabricate."

retrieval system documents fixed size se chunk karta hai — 512 tokens, har 512 tokens se upper se cut. heading ek chunk ke aakhir mein baitha hai; table doosre chunk ke shuru mein hai. student ka sawal chunk A mein heading text se match karta hai, jo heading aur uske aage ki prose retry policy ke baare mein contains karta hai. chunk A retrieve hota hai. woh row contain nahi karta.

jawab missing nahi hai. woh dislocated hai — ek boundary par split hai jo document ko koi matlab nahi rakhta aur retrieval system ko har matlab rakhta hai. system accurate aur unhelpful dono tarike se jawab deti hai: woh retry policy describe karti hai aur kabhi nahi kehti ki provider down ho toh kya hota hai. kuch bhi error nahi hua. koi metric nahi hilaa. chunker ne galat jagah par ek cut kiya, chhah weeks pehle jab koi sawal nahi pucha tha.

[BRANCH: "chunking kya hai? yeh itna kyo important hai?"]
→ वैकल्पिक 1: analogy

### ingestion ek decision hai, step nahi

"yeh sirf documents ko vector database mein load karna hai" ek aisa sentence hai jo kafi bada retrieval ship kar chuka hai. ingestion chhah decisions karta hai, har ek saath consequences hai jo baad mein quality problems ke roop mein surface hoti hain jisper koi bhi trace nahi kar sakta.

**admission** — corpus mein kya aa sakta hai. default banaya gaya: jo folder mein hai. consequence: confused answers, scope creep, material ka leakage jo readable nahi hona chahiye.

**granularity** — text kaise chunks mein cut kiya jaata hai. default banaya gaya: ek fixed character ya token count. consequence: citation lineage break hoti hai, answers apne evidence kho deti hain.

**metadata** — har piece ke saath kya travel karta hai. default banaya gaya: usually kuch bhi nahi. consequence: koi citation, koi filtering, koi audit, koi tarika nahi delete karne ka ek tenant ka data.

**refresh** — yeh kaise current rehta hai. default banaya gaya: phir se sab run karo, kabhi-kabhi. consequence: stale answers, ya ek re-index jo aapni value se zyada cost karta hai.

pehla sabse consequential hai aur sabse kam technical.

### admission ek governance boundary hai

ek retrieval system woh sabse jawab dega jo woh dekh sakta hai. toh sawal "kya ingest kiya ja sakta hai" uske barabar hai "yeh system kya bol sakta hai," aur ise policy se pehle jawab dena chahiye script se pehle.

tiin admission rules. declared scope ke saath admit karo, directory ke saath nahi — ek document ka frontmatter batana chahiye ki kon padh sakta hai, aur ingestion us declared value par filter karta hai. fail closed karo — agar scope absent ya unrecognised hai, toh document excluded hai. Aur admission ek build-time gate hai, per-query filter nahi — agar excluded material index mein aa jata hai, toh baad mein query filter mein koi bug use expose karta hai.

MindFleet Academy Platform isse architecturally treat karti hai: corpus index-build time par bounded hai taaki retrieval layer physically material tak nahi pahunch sake declared scope ke bahar. ek per-query filter ek promise hai; ek index boundary ek fact hai.

### scaffolding ko exclude karna

ek kaam ka document aksar content nahi hai. frontmatter, section rules, changelogs, maintenance notes, status blockquotes, tables of contents — sabhi ek insaan ke navigation ke liye design kiya gaya hai aur koi bhi sawal ka jawab nahi deta.

badh kar, scaffolding subject ki vocabulary mein likha jata hai isliye yeh galat reasons par zyada achhe se retrieve hota hai. ek changelog row jismein "chunking: locked at 512 tokens" hai woh chunk sizes ke baare mein sawal se match karega aur surface hoga jaise woh explanation hai. yeh ek record hai ki ek faisla kiya gaya tha, faisle ki reasoning nahi, aur ise jawab ke roop mein quote karna bilkul wahi plausible-but-thin output hai jo pichhla chapter aap ko detect karna sikhaya.

### chunk har chiz ka unit hai

jab ingestion ho jata hai, toh chunk ek saath retrieval unit, citation unit, cost unit, aur evaluation unit hai.

retrieval unit ke roop mein: zyada bada ka matlab hai yeh broadly match karta hai aur vaguely jawab deta hai. zyada chhota ka matlab hai yeh terms match karta hai aur meaning kho deta hai. citation unit ke roop mein: ek chunk jo do sections ko span karta hai woh kisi ek ka bhi honest citation nahi kar sakta. cost unit ke roop mein: har retrieved chunk har call par pay kiya jata hai jo use retrieve karta hai. evaluation unit ke roop mein: retrieval metrics chunks par compute kiye jaate hain, isliye ek bada boundary unme invisible rehta hai.

woh last point chunking defects ko itna durable banata hai. evaluation measure karta hai ki sahi chunk retrieve hua tha. yeh aap se nahi bata sakta ki sahi chunk exist nahi karta tha kyoki document ek line pehle cut hua tha.

[BRANCH: "kya aap ek asli example dikha sakte hain bad chunking ka?"]
→ वैकल्पिक 2: examples

### tiino strategies, aur har ek kya optimize karti hai

fixed-size chunking simple aur predictable hai — har 512 tokens se cut. yeh simplicity optimize karti hai lekin document structure ko ignore karti hai, isliye heading aur table alag-alag chunks mein end hui.

structure-aware chunking headings, paragraphs, aur tables ko respect karti hai — yeh natural boundaries par cut karta hai. yeh semantic coherence optimize karti hai lekin document structure ko parsing ki zaroorat hai, jo sabhi formats support nahi karte.

semantic chunking embedding model khud ko use kar ke topic boundaries detect karta hai — yeh meaning mein close text ko group karta hai. yeh retrieval quality optimize karti hai lekin compute expensive hai aur reproduce consistent karna hard hai.

sahi choice aap ke document format, aap ke retrieval quality requirements, aur aap ke compute budget par depend karta hai. galat choice koi bhi choice hai jo bina soche ki ek chunk mein kya aana chahiye sawal ka jawab dene ke liye.

### woh ek jo important hai

> **jawab corpus mein tha. Woh chunk mein nahi tha. retrieval system jo kuch bhi kar sakti hai uski bounds ek insaan ke text kaise cut kiya is par hai — aur woh cut months pehle hua tha, ek script se, bina kisi ceremony ke.**

ingestion ek technical step nahi hai jo interesting kaam se pehle hota hai. yeh poore retrieval pipeline mein sabse consequential design decision hai, aur yeh ek baar, early, aur rarely revisit kiya jaata hai. chunking strategy aap aaj chun rahe ho woh har ek jawab ki quality ceiling determine karti hai jo system kabhi degi.

### closing — lesson 5 se pehle kya sochna hai

teeno sawal:

1. ingestion ki chhah decisions ka naam batao. kon sa ek governance boundary hai technical nahi?
2. kyo scaffolding ek retrieval corpus mein dangerous hai? ek record jo ki ek faisla kiya gaya tha uske beech kya farak hai aur us faisle ki reasoning?
3. chunk ek saath retrieval unit, citation unit, cost unit, aur evaluation unit hai yeh kya matlab hai?

lesson 5 se pehle — embeddings aur retrieval — yeh sochna hai: chunking decide karta hai ki retrieval system kya dekh sakti hai. lekin yeh asal mein search kaise karti hai? agla lesson embeddings, similarity, aur ek text jo space mein close hai aur ek text jo jawab hai uske beech farak ke baare mein hai.

---

## वैकल्पिक 1: analogy

> **trigger:** विद्यार्थी poochta hai "chunking kya hai? yeh itna kyo important hai?"
> **purpose:** ek book indexing ki analogy se chunking samjhao.
> **duration:** ~2 min

aise socho. imagine karo ki aap ke paas ek reference library hai — sai kare books — aur ek student koi sawal poochta hai. aap ko jaldi jawab dhundna hai.

ek approach: aap har book ka har page photocopy karte ho aur har photocopy ek alag folder mein daalte ho. jab student sawal poochta hai, toh aap folders mein search karte ho us page ko jo jawab contain karta hai. yeh fixed-size chunking hai — har 512 tokens, cut. simple, predictable, lekin page do folders mein split ho sakta hai, ya heading ek page par ho aur jawab doosre par.

ek better approach: aap ek card catalog banate ho. har card ek book section describe karta hai — uski topic, headings, key points. jab student sawal poochta hai, toh aap pehle card catalog search karte ho, relevant section dhundte ho, aur phir specific page retrieve karte ho. yeh structure-aware chunking hai — yeh document ki natural boundaries ko respect karta hai.

sabse achha approach: aap har book carefully padhte ho aur ek detailed index banate ho jo topics ko specific pages se map karta hai. jab student sawal poochta hai, toh index aap ko exact batata hai ki kon sa page jawab contain karta hai. yeh semantic chunking hai — yeh content khud ko use karta hai boundaries decide karne ke liye.

woh key insight: aap ke search ki quality aap ke indexing ki quality se bounded hai. agar aap ka index galat hai — agar heading aur uska jawab alag cards par hai — toh search ki koi bhi amount jawab nahi dhund sakegi. indexing ka faisla ek baar, early kiya jaata hai, aur har baad ki search us par depend karti hai.

---

## वैकल्पिक 2: examples

> **trigger:** विद्यार्थी poochta hai "kya aap ek asli example dikha sakte hain bad chunking ka?"
> **purpose:** production retrieval systems mein chunking failures ke concrete examples.
> **duration:** ~2 min

yeh hain teeno chunking failures production retrieval systems se.

**example 1: split table.** ek policy management platform ne apne policy documents par retrieval system deploy kiya. documents 512 tokens par chunk kiye gaye. data retention par ek policy ke aakhir mein ek table tha jo different data types ke retention periods list karta tha. table do chunks mein split ho gaya — pehla half ek chunk mein, doosra half agle mein. jab ek user poochta hai "financial records ka retention period kya hai?", toh retrieval system woh chunk dhundta hai jo table ke pehle half ko contain karta hai, jo email aur document retention list karta hai financial records nahi. jawab accurate tha lekin incomplete — financial records row agle chunk mein tha, jo retrieve kabhi nahi hua. fix structure-aware chunking tha jo tables ko ek hi chunk mein intact rakhta hai.

**example 2: orphaned heading.** ek compliance platform ne regulatory documents par retrieval deploy kiya. ek regulation mein ek section tha titled "Requirements for Data Processors" jismein detailed requirements bullet points mein list kiye gaye the. heading ek chunk ke aakhir mein aa gaya, aur bullet points agle chunk mein. jab user ne processor requirements ke baare mein pucha, toh retrieval system woh chunk dhundta hai jo heading contain karta hai lekin koi requirement nahi. yeh heading text return karta hai — "Requirements for Data Processors" — jawab ke roop mein, bina kisi content ke. user ko ek title mila bina information ke. fix tha ensure karna ki headings aur unka content ek hi chunk mein rahen.

**example 3: changelog contamination.** ek product documentation platform ne apne documentation par retrieval deploy kiya. documentation mein ek changelog section tha jo product ki har change ko record karta tha. changelog entries product ki vocabulary mein likha gaya — "Fixed: chunking strategy now respects document structure." jab user poochta hai "chunking strategy kya hai?", toh retrieval system ek changelog entry dhundta hai chunking strategy change describe karta hai. yeh changelog entry ko jawab ke roop mein surface karta hai — lekin ek changelog entry ek record hai ki ek change kiya gaya tha, strategy ki documentation nahi. user ko ek historical note mila asli documentation ke bajaye. fix tha changelog sections ko ingestion corpus se exclude karna.

har teeno mein pattern hai: **chunking decision yeh determine karta hai ki retrieval system kya dhund sakti hai, aur galat chunking decision ne sahi jawab ko invisible bana diya.** koi metric nahi hilaa — retrieval precision theek dikh rahi thi — kyoki evaluation measure karta hai ki sahi chunk retrieve hua tha ya nahi, yeh nahi ki sahi jawab retrieve kiye gaye chunk mein exist karta tha ya nahi.

---

## branching points summary

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "chunking kya hai? yeh itna kyo important hai?" | शुरुवात ke baad — "ingestion ek decision hai, step nahi" se pehle | alt 1: analogy |
| 2 | "kya aap ek asli example dikha sakte hain bad chunking ka?" | "tiino strategies, aur har ek kya optimize karti hai" ke baad — "woh ek jo important hai" se pehle | alt 2: examples |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | initial draft — adapted format: MAIN + analogy + examples | Arena Agent |
