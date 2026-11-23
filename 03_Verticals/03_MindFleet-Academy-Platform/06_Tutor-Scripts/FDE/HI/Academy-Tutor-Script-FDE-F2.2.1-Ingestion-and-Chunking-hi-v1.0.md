---
title: FDE-F2.2.1 — Ingestion and Chunking — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F2.2.1
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 4
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 4, Lesson 1
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.2.1_Ingestion-and-Chunking.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F2.2.1: ingestion aur chunking

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F2, Unit 4, Lesson 1 — ingestion और chunking को padhati है। Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points पर चलायी जाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्प्ट

### शुरुवात — jawab corpus mein tha

एक student Tutor से poochta है: "platform क्या करता है jab model provider unreachable ho?"

सही jawab curriculum में है। यह एक table row में आता है, एक heading के niche failure behaviour के baare में, एक section में jo retry policy भी discuss करता है: "Model provider unreachable — Return unavailable with a retryable marker; never fabricate."

retrieval system documents fixed size से chunk करता है — 512 tokens, har 512 tokens से upper से cut. heading एक chunk के aakhir में baitha है; table doosre chunk के shuru में है। student का सवाल chunk A में heading text से match करता है, jo heading और उसके आगे की prose retry policy के baare में contains करता है। chunk A retrieve होता है। वह row contain नहीं करता।

jawab missing नहीं है। वह dislocated है — एक boundary पर split है jo document को कोई मतलब नहीं रखता और retrieval system को har मतलब रखता है। system accurate और unhelpful दोनों tarike से jawab देती है: वह retry policy describe करती है और kabhi नहीं kehti की provider down ho तो क्या होता है। कुछ भी error नहीं हुआ। कोई metric नहीं hilaa. chunker ne गलत जगह पर एक cut किया, chhah weeks पहले jab कोई सवाल नहीं पूछा था।

[BRANCH: "chunking kya hai? yeh itna kyo important hai?"]
→ वैकल्पिक 1: analogy

### ingestion ek decision hai, step nahi

"यह सिर्फ़ documents को vector database में load करना है" एक aisa sentence है jo kafi बड़ा retrieval ship कर chuka है। ingestion chhah decisions करता है, har एक साथ consequences है jo बाद में quality problems के roop में surface होती हैं jisper कोई भी trace नहीं कर सकता।

**admission** — corpus में क्या aa सकता है। default बनाया गया: jo folder में है। consequence: confused answers, scope creep, material का leakage jo readable नहीं होना चाहिए।

**granularity** — text कैसे chunks में cut किया जाता है। default बनाया गया: एक fixed character ya token count. consequence: citation lineage break होती है, answers अपने evidence kho देती हैं।

**metadata** — har piece के साथ क्या travel करता है। default बनाया गया: usually कुछ भी नहीं। consequence: कोई citation, कोई filtering, कोई audit, कोई tarika नहीं delete करने का एक tenant का data.

**refresh** — यह कैसे current rehta है। default बनाया गया: phir से sab run करें, kabhi-kabhi. consequence: stale answers, ya एक re-index jo aapni value से ज़्यादा cost करता है।

pehla सबसे consequential है और सबसे कम technical.

### admission ek governance boundary hai

एक retrieval system वह सबसे jawab देगा jo वह dekh सकता है। तो सवाल "क्या ingest किया जा सकता है" उसके barabar है "यह system क्या bol सकता है," और ise policy से पहले jawab देना चाहिए script से पहले।

tiin admission rules. declared scope के साथ admit करें, directory के साथ नहीं — एक document का frontmatter बताना चाहिए की kon padh सकता है, और ingestion us declared value पर filter करता है। fail closed करें — अगर scope absent ya unrecognised है, तो document excluded है। और admission एक build-time gate है, per-query filter नहीं — अगर excluded material index में aa jata है, तो बाद में query filter में कोई bug use expose करता है।

MindFleet Academy Platform इससे architecturally treat करती है: corpus index-build time पर bounded है taaki retrieval layer physically material तक नहीं pahunch sake declared scope के बाहर। एक per-query filter एक promise है; एक index boundary एक fact है।

### scaffolding ko exclude karna

एक kaam का document aksar content नहीं है। frontmatter, section rules, changelogs, maintenance notes, status blockquotes, tables of contents — sabhi एक insaan के navigation के लिए design किया गया है और कोई भी सवाल का jawab नहीं देता।

badh कर, scaffolding subject की vocabulary में likha jata है इसलिए यह गलत reasons पर ज़्यादा achhe से retrieve होता है। एक changelog row जिसमें "chunking: locked at 512 tokens" है वह chunk sizes के baare में सवाल से match karega और surface होगा जैसे वह explanation है। यह एक record है की एक फ़ैसला किया गया था, faisle की reasoning नहीं, और ise jawab के roop में quote करना bilkul wahi plausible-but-thin output है jo pichhla chapter aap को detect करना sikhaya.

### chunk har chiz ka unit hai

jab ingestion ho jata है, तो chunk एक साथ retrieval unit, citation unit, cost unit, और evaluation unit है।

retrieval unit के roop में: ज़्यादा बड़ा का मतलब है यह broadly match करता है और vaguely jawab देता है। ज़्यादा छोटा का मतलब है यह terms match करता है और meaning kho देता है। citation unit के roop में: एक chunk jo do sections को span करता है वह किसी एक का भी honest citation नहीं कर सकता। cost unit के roop में: har retrieved chunk har call पर pay किया jata है jo use retrieve करता है। evaluation unit के roop में: retrieval metrics chunks पर compute किए जाते हैं, इसलिए एक बड़ा boundary unme invisible rehta है।

वह last point chunking defects को itna durable banata है। evaluation measure करता है की सही chunk retrieve हुआ था। यह aap से नहीं bata सकता की सही chunk exist नहीं करता था kyoki document एक line पहले cut हुआ था।

[BRANCH: "kya aap ek asli example dikha sakte hain bad chunking ka?"]
→ वैकल्पिक 2: examples

### tiino strategies, aur har ek kya optimize karti hai

fixed-size chunking simple और predictable है — har 512 tokens से cut. यह simplicity optimize करती है लेकिन document structure को ignore करती है, इसलिए heading और table alag-alag chunks में end हुई।

structure-aware chunking headings, paragraphs, और tables को respect करती है — यह natural boundaries पर cut करता है। यह semantic coherence optimize करती है लेकिन document structure को parsing की ज़रूरत है, jo sabhi formats support नहीं करते।

semantic chunking embedding model खुद को use कर के topic boundaries detect करता है — यह meaning में close text को group करता है। यह retrieval quality optimize करती है लेकिन compute expensive है और reproduce consistent करना hard है।

सही choice aap के document format, aap के retrieval quality requirements, और aap के compute budget पर depend करता है। गलत choice कोई भी choice है jo बिना soche की एक chunk में क्या आना चाहिए सवाल का jawab dene के लिए।

### woh ek jo important hai

> **jawab corpus में था। वह chunk में नहीं था। retrieval system jo कुछ भी कर सकती है उसकी bounds एक insaan के text कैसे cut किया is पर है — और वह cut months पहले हुआ था, एक script से, बिना किसी ceremony के.**

ingestion एक technical step नहीं है jo interesting kaam से पहले होता है। यह पूरे retrieval pipeline में सबसे consequential design decision है, और यह एक baar, early, और rarely revisit किया जाता है। chunking strategy aap aaj chun रहे ho वह har एक jawab की quality ceiling determine करती है jo system kabhi देगी।

### closing — lesson 5 se pehle kya sochna hai

तीनों सवाल:

1. ingestion की chhah decisions का naam batao. kon sa एक governance boundary है technical नहीं?
2. kyo scaffolding एक retrieval corpus में dangerous है? एक record jo की एक फ़ैसला किया गया था उसके बीच क्या farak है और us faisle की reasoning?
3. chunk एक साथ retrieval unit, citation unit, cost unit, और evaluation unit है यह क्या मतलब है?

lesson 5 से पहले — embeddings और retrieval — यह सोचना है: chunking decide करता है की retrieval system क्या dekh सकती है। लेकिन यह asal में search कैसे करती है? agla lesson embeddings, similarity, और एक text jo space में close है और एक text jo jawab है उसके बीच farak के baare में है।

---

## वैकल्पिक 1: analogy

> **trigger:** विद्यार्थी poochta है "chunking क्या है? यह itna kyo important है?"
> **purpose:** एक book indexing की analogy से chunking samjhao.
> **duration:** ~2 min

aise socho. imagine करें की aap के पास एक reference library है — sai kare books — और एक student कोई सवाल poochta है। aap को jaldi jawab dhundna है।

एक approach: aap har book का har page photocopy करते ho और har photocopy एक alag folder में daalte ho. jab student सवाल poochta है, तो aap folders में search करते ho us page को jo jawab contain करता है। यह fixed-size chunking है — har 512 tokens, cut. simple, predictable, लेकिन page do folders में split ho सकता है, ya heading एक page पर ho और jawab doosre पर।

एक better approach: aap एक card catalog banate ho. har card एक book section describe करता है — उसकी topic, headings, key points. jab student सवाल poochta है, तो aap पहले card catalog search करते ho, relevant section dhundte ho, और phir specific page retrieve करते ho. यह structure-aware chunking है — यह document की natural boundaries को respect करता है।

सबसे achha approach: aap har book carefully padhte ho और एक detailed index banate ho jo topics को specific pages से map करता है। jab student सवाल poochta है, तो index aap को exact बताता है की kon sa page jawab contain करता है। यह semantic chunking है — यह content खुद को use करता है boundaries decide करने के लिए।

वह key insight: aap के search की quality aap के indexing की quality से bounded है। अगर aap का index गलत है — अगर heading और उसका jawab alag cards पर है — तो search की कोई भी amount jawab नहीं dhund सकेगी। indexing का फ़ैसला एक baar, early किया जाता है, और har बाद की search us पर depend करती है।

---

## वैकल्पिक 2: examples

> **trigger:** विद्यार्थी poochta है "क्या aap एक असली example dikha सकते हैं bad chunking का?"
> **purpose:** production retrieval systems में chunking failures के concrete examples.
> **duration:** ~2 min

यह हैं तीनों chunking failures production retrieval systems से।

**example 1: split table.** एक policy management platform ne अपने policy documents पर retrieval system deploy किया। documents 512 tokens पर chunk किए गए। data retention पर एक policy के aakhir में एक table था jo different data types के retention periods list करता था। table do chunks में split ho गया — pehla half एक chunk में, doosra half agle में। jab एक user poochta है "financial records का retention period क्या है?", तो retrieval system वह chunk dhundta है jo table के पहले half को contain करता है, jo email और document retention list करता है financial records नहीं। jawab accurate था लेकिन incomplete — financial records row agle chunk में था, jo retrieve kabhi नहीं हुआ। fix structure-aware chunking था jo tables को एक ही chunk में intact रखता है।

**example 2: orphaned heading.** एक compliance platform ne regulatory documents पर retrieval deploy किया। एक regulation में एक section था titled "Requirements for Data Processors" जिसमें detailed requirements bullet points में list किए गए the. heading एक chunk के aakhir में aa गया, और bullet points agle chunk में। jab user ne processor requirements के baare में पूछा, तो retrieval system वह chunk dhundta है jo heading contain करता है लेकिन कोई requirement नहीं। यह heading text return करता है — "Requirements for Data Processors" — jawab के roop में, बिना किसी content के। user को एक title मिला बिना information के। fix था ensure करना की headings और उनका content एक ही chunk में rahen.

**example 3: changelog contamination.** एक product documentation platform ne अपने documentation पर retrieval deploy किया। documentation में एक changelog section था jo product की har change को record करता था। changelog entries product की vocabulary में likha गया — "Fixed: chunking strategy now respects document structure." jab user poochta है "chunking strategy क्या है?", तो retrieval system एक changelog entry dhundta है chunking strategy change describe करता है। यह changelog entry को jawab के roop में surface करता है — लेकिन एक changelog entry एक record है की एक change किया गया था, strategy की documentation नहीं। user को एक historical note मिला असली documentation के bajaye. fix था changelog sections को ingestion corpus से exclude करना।

har तीनों में pattern है: **chunking decision यह determine करता है की retrieval system क्या dhund सकती है, और गलत chunking decision ne सही jawab को invisible bana दिया.** कोई metric नहीं hilaa — retrieval precision theek dikh रही थी — kyoki evaluation measure करता है की सही chunk retrieve हुआ था ya नहीं, यह नहीं की सही jawab retrieve किए गए chunk में exist करता था ya नहीं।

---

## branching points summary

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "chunking क्या है? यह itna kyo important है?" | शुरुवात के बाद — "ingestion एक decision है, step नहीं" से पहले | alt 1: analogy |
| 2 | "क्या aap एक असली example dikha सकते हैं bad chunking का?" | "tiino strategies, और har एक क्या optimize करती है" के बाद — "वह एक jo important है" से पहले | alt 2: examples |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | initial draft — adapted format: MAIN + analogy + examples | Arena Agent |
