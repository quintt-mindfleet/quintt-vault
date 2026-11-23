---
title: FDE-F2.1.3 — Structured Outputs and Rationale — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F2.1.3
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 3
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 3, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.1.3_Structured-Outputs-and-Rationale.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F2.1.3: structured outputs aur rationale

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F2, Unit 3, Lesson 3 — structured outputs और rationale को padhati है। Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points पर चलायी जाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्प्ट

### शुरुवात — confident, fluent aur untraceable

यूज़ करें कि एक assistant एक compliance case summarise करता है और यह return करता है: "The case appears to involve a data-retention concern raised during Q3. Given the pattern, the matter likely requires escalation to the Data Protection Officer, and the vendor's processing agreement may need review."

har एक sentence well-formed है। इससे do baar padho और aap को एक chiz notice होगी: is में कोई भी fact नहीं है jo aap case के साथ check कर सकते ho. "Appears to involve," "given the pattern," "likely requires," "may need review." output unfalsifiable है, और यह wahi output है jo एक system produce करता है jab specification में कोई भी chiz require नहीं की गई की वह cite kare, और schema में कोई भी chiz require नहीं की गई की वह observation को inference से alag kare.

अब wahi case, structured:

> *(ऑडियो व्याख्या)*: कोड ब्लॉक में परिभाषित लॉजिक (`{`) सिस्टम के लिए एक सख्त नियम और डेटा कॉन्ट्रैक्ट स्थापित करता है।


doosra version ज़्यादा impressive prose नहीं है और bhavishya से ज़्यादा useful है। aap use schema से validate कर सकते ho. aap ginti सकते ho की confidence high कब साथ आती है thin evidence के साथ। aap requires_human_review true को एक queue में route कर सकते ho. aap एक test में assert कर सकते ho की evidence_field एक field का naam लेता है jo input में exist करता है।

वह transition — prose से structure तक jo engineer padhta है — यह chapter है।

[BRANCH: "structure kyo itna important hai? iska aap ko kya milega?"]
→ वैकल्पिक 1: analogy

### output ko machine-checkable banana

structure cosmetic नहीं है। यह है jo इसके साथ आता है:

एक prose output validate सिर्फ़ padhne से होता है। एक structured output validate schema से होता है, automatically. एक prose output test एक fragile string assertions से होता है। एक structured output test field-level assertions से होता है। एक prose output route सिर्फ़ parsing से होता है। एक structured output के पास requires_human_review एक branch है। एक prose output measure सिर्फ़ judgement per item से होता है। एक structured output measure agreement across items से होता है। और एक prose output change करने में safe नहीं है — कोई भी rewording एक breaking change है। एक structured output schema versioning support करता है।

एक system जिसका output validate नहीं ho सकता वह loudly fail करने का कोई tarika नहीं रखता। वह quietly fail करता है, एक downstream process में, बाद में।

### schema ek contract hai

output shape एक baar declare करें, code में, एक aise form में jo runtime enforce कर sake:

> *(ऑडियो व्याख्या)*: कोड ब्लॉक में परिभाषित लॉजिक (`{`) सिस्टम के लिए एक सख्त नियम और डेटा कॉन्ट्रैक्ट स्थापित करता है।


us schema में पाँच design decisions हैं, har एक एक फ़ैसला है jo aap consciously करना है।

**free string के साथ enum.** closed vocabularies यह है jo aggregation possible banati हैं। "finding: retention issue" और "finding: retention_period_exceeded" एक ही idea है और alag data है।

**additionalproperties false.** बिना iske,मॉडल एक field add कर सकता है, और वह fields aap के storage में बिना review के flow कर jati हैं। यह F1.1.2 से "extra field" failure class है generation time पर आती है।

**sab पर required.** optional fields वह fields हैं jinheमॉडल omit karega jab वह uncertain है, jo एक visible failure को downstream missing value में convert कर देती है।

**एक none_identified enum member.** F2.1.1 से explicit khaali case. अगर schema में कोई chiz नहीं है jo keh sake "कुछ नहीं मिला," tohमॉडल कुछ natak karega — कुछ नहीं return करने से ज़्यादा एक category invent karega.

**requires_human_review एक first-class boolean.** decision authority, data के roop में express की गई na की prose के roop में jo caller interpret kare.

### constrained decoding

कुछ providers strict schema adherence offer करते हैं — sampler constrained है taaki सिर्फ़ schema-valid tokens emit ho saken. यह genuinely instruction-following से strong है, और जहाँ available है aap को use करना चाहिए। लेकिन tiho cautions: यह providers के across universal नहीं है, यह syntax constrains करती है semantics नहीं, और यह validation का replacement नहीं है — har baar boundary पर validate करें बिना की parwaah.

[BRANCH: "kya aap dikha sakte hain jab structured outputs nahi use karte toh kya hota hai?"]
→ वैकल्पिक 2: examples

### rationale: reasoning par ek claim, transcript nahi

एक rationale fieldमॉडल reasoning का transcript नहीं है। यह reasoning पर एक claim है — एक statement है kiमॉडल kon से evidence use की और us evidence से kon sa conclusion draw किया। यह farak important है kyokiमॉडल coherent-sounding rationales produce करता है jab भी उसकी asal reasoning alag थी।

rationale useful है jab यह check ho sake: "evidence_field एक field का naam लेता है jo input में exist करता है" एक checkable claim है। "The model considered all relevant factors" नहीं है।

### woh ek jo important hai

> **एक output jo aap padhna चाहते ho वह एक output है jise aap test नहीं कर सकते। structure यह है jo एक generated response को एक checkable artefact में badalti है — और rationale reasoning पर एक claim है, उसकी transcript नहीं.**

prose से structure तक का transition wish से specification तक के transition jaisa ही discipline है। donoun में, aap वह chiz replace कर रहे हैं jo test नहीं ho सकती वह chiz से jo ho सकती है। structured output एक specification है executable form में।

### closing — lesson 4 se pehle kya sochna hai

तीनों सवाल:

1. structure के पाँच properties का naam batao jo यह prose से ज़्यादा aap को milataa है। kon sa production में ज़्यादा important है?
2. syntax constrains करने वाले schema और semantics constrains करने वाले schema में क्या farak है? एक example de सकते ho?
3. kyo rationale field reasoning का transcript नहीं reasoning पर एक claim है?

lesson 4 से पहले — ingestion और chunking — यह सोचना है: structured outputs model से बाहर aane वाले chiz को control करती हैं। लेकिन kon chiz अंदर jati है उसकी control क्या करता है? agla तीनों lessons corpus के baare में हैं — documents कैसे ingest किए जाते हैं, chunk किए जाते हैं, embed किए जाते हैं, और retrieve किए जाते हैं। har एक jawab की quality ingestion time पर किए गए decisions से bounded है, moonh से पहले jab कोई सवाल नहीं पूछा था।

---

## वैकल्पिक 1: analogy

> **trigger:** विद्यार्थी poochta है "structure kyo itna important है? इसका aap को क्या milega?"
> **purpose:** एक filing cabinet की analogy से structured outputs samjhao.
> **duration:** ~2 min

aise socho. imagine करें की aap एक shipping company chalate ho. Har din, aap के employees forms fill करते हैं बताते हैं की उन्हें क्या ship किया, kaha गया, और कब आया।

अगर forms free text हैं — "hamne kal कुछ boxes warehouse में bheje" — तो aap इससे कोई भी chiz नहीं कर सकते। aap ginti नहीं सकते की kitne boxes ship किए। aap track नहीं कर सकते की kon sa warehouse को mile. aap verify नहीं कर सकते की कोई chiz time पर आई। information wahi है, लेकिन यह prose के अंदर locked है jo सिर्फ़ एक insaan padh सकता है।

अगर forms structured हैं — "Shipment ID: S-4471, Destination: Warehouse B, Arrival: 2026-10-28, Items: 12" — अब aap कुछ कर सकते ho. aap daily shipments ginti सकते ho. aap track कर सकते ho की kon sa warehouse को ज़्यादा volume mil रहा है। aap overdue shipments flag कर सकते ho. aap issues automatically right team में route कर सकते ho.

structured form prose form से "less impressive" नहीं है। यह bhavishya से ज़्यादा useful है। यह information को data में badalti है — कुछ aisa jo एक program process, check, route, और measure कर sake.

wahi model outputs पर भी lagu होता है। एक prose summary एक aisa form है jo सिर्फ़ एक insaan padh सकता है। एक structured output एक aisa form है jo एक program schema के against validate कर sake, field-level assertions से test कर sake, boolean flags पर route कर sake, और items across measure कर sake.मॉडल donoun में wahi content produce करता है — farak है की बाद में aap उसके साथ क्या कर सकते ho.

---

## वैकल्पिक 2: examples

> **trigger:** विद्यार्थी poochta है "क्या aap dikha सकते हैं jab structured outputs नहीं use करते तो क्या होता है?"
> **purpose:** production में unstructured output failures के concrete examples.
> **duration:** ~2 min

यह हैं तीनों failures jo unstructured outputs से हुए।

**example 1: unroutable escalation.** एक compliance platform ne cases classify किया और actions recommend किया। output prose था: "This case may require escalation to the Data Protection Officer." compliance team ne यह padha और manually escalate किया। लेकिन platform के पास एक automated routing system भी था jo output में string "escalate to DPO" देखता था। prose में kabhi वह exact string नहीं था, तो automated routing kabhi fire नहीं हुआ। cases jo automatically route होनी चाहिए थी वह dino तक manual queue में रही। fix structured output था एक recommended_action enum जिसमें "escalate_to_dpo" था — अब routing system एक boolean ya enum value पर branch कर सकता है prose parsing के bajaye.

**example 2: unmeasurable drift.** एक support platform ne customer cases summarise किया। output prose था। team को measure करना था की summaries कब accurate होती हैं, लेकिन कोई automatic tarika नहीं था — उन्हें manually review करना padta था samples. एक model update के बाद, summaries subtler less accurate ban gai, लेकिन कोई नहीं notice किया chhah weeks तक kyoki कोई measure नहीं कर रहा था। fix structured output था एक confidence field के साथ — अब team ginti सकते हैं की confidence high कब thin evidence के साथ आती है, और alert set कर सकते हैं jab ratio degrade होता है।

**example 3: undetectable fabrication.** एक legal tech platform ne contracts summarise किया। output prose था। एक model update ne system को occasionally aise terms include करने लगा jo contract में नहीं the — plausible legal language joमॉडल ne अपने training data से generate किया। कोई नहीं notice किया kyoki output readable prose था और कोई भी har summary को source contract के साथ नहीं check कर रहा था। jab एक client ne complaint की की contract summary actual contract से match नहीं करता, तो team ne एक structured output joda एक basis field jo specific contract clause quote करना चाहिए था jo finding का aadhar है। अब har finding को source के साथ check किया जा सकता है — और fabricated findings check fail कर देती हैं।

har तीनों में pattern है: **prose outputs automatically validate, test, route, ya measure नहीं ho सकते.** वह quietly fail करते हैं, downstream processes में, model update के weeks बाद jo inhe cause किया था। structured outputs wahi content को data में badalti है jo एक program check कर sake — और jo check ho सकता है use maintain किया जा सकता है।

---

## branching points summary

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "structure kyo itna important है? इसका aap को क्या milega?" | शुरुवात के बाद — "output को machine-checkable banana" से पहले | alt 1: analogy |
| 2 | "क्या aap dikha सकते हैं jab structured outputs नहीं use करते तो क्या होता है?" | "constrained decoding" के बाद — "rationale" से पहले | alt 2: examples |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | initial draft — adapted format: MAIN + analogy + examples | Arena Agent |
