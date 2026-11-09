---
title: FDE-F2.1.3 — Structured Outputs and Rationale — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F2.1.3
strand: F2
strand_title: "Applied AI and Agentic Systems"
sequence: 3
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F2, Unit 3, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F2-Applied-AI-and-Agentic-Systems/F2.1.3_Structured-Outputs-and-Rationale.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F2.1.3: structured outputs aur rationale

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F2, Unit 3, Lesson 3 — structured outputs aur rationale ko padhati hai. Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्คริप्ट branching points पर चलायी जाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्คริप्ट

### शुरुवात — confident, fluent aur untraceable

यूज़ करें कि ek assistant ek compliance case summarise karta hai aur yeh return karta hai: "The case appears to involve a data-retention concern raised during Q3. Given the pattern, the matter likely requires escalation to the Data Protection Officer, and the vendor's processing agreement may need review."

har ek sentence well-formed hai. isse do baar padho aur aap ko ek chiz notice hogi: is mein koi bhi fact nahi hai jo aap case ke saath check kar sakte ho. "Appears to involve," "given the pattern," "likely requires," "may need review." output unfalsifiable hai, aur yeh wahi output hai jo ek system produce karta hai jab specification mein koi bhi chiz require nahi ki gayi ki woh cite kare, aur schema mein koi bhi chiz require nahi ki gayi ki woh observation ko inference se alag kare.

ab wahi case, structured:

```json
{
  "finding": "retention_period_exceeded",
  "evidence_field": "records_retained_after_retention_date",
  "confidence": "high",
  "recommended_action": "escalate_to_dpo",
  "requires_human_review": true,
  "basis": "the case record states 18 months retained against a 12-month policy"
}
```

doosra version zyada impressive prose nahi hai aur bhavishya se zyada useful hai. aap use schema se validate kar sakte ho. aap ginti sakte ho ki confidence high kab saath aati hai thin evidence ke saath. aap requires_human_review true ko ek queue mein route kar sakte ho. aap ek test mein assert kar sakte ho ki evidence_field ek field ka naam leta hai jo input mein exist karta hai.

woh transition — prose se structure tak jo engineer padhta hai — yeh chapter hai.

[BRANCH: "structure kyo itna important hai? iska aap ko kya milega?"]
→ वैकल्पिक 1: analogy

### output ko machine-checkable banana

structure cosmetic nahi hai. yeh hai jo iske saath aata hai:

ek prose output validate sirf padhne se hota hai. ek structured output validate schema se hota hai, automatically. ek prose output test ek fragile string assertions se hota hai. ek structured output test field-level assertions se hota hai. ek prose output route sirf parsing se hota hai. ek structured output ke paas requires_human_review ek branch hai. ek prose output measure sirf judgement per item se hota hai. ek structured output measure agreement across items se hota hai. Aur ek prose output change karne mein safe nahi hai — koi bhi rewording ek breaking change hai. ek structured output schema versioning support karta hai.

ek system jiska output validate nahi ho sakta woh loudly fail karne ka koi tarika nahi rakhta. woh quietly fail karta hai, ek downstream process mein, baad mein.

### schema ek contract hai

output shape ek baar declare karo, code mein, ek aise form mein jo runtime enforce kar sake:

```json
{
  "type": "object",
  "required": ["finding", "evidence_field", "confidence", "recommended_action", "requires_human_review", "basis"],
  "additionalProperties": false,
  "properties": {
    "finding":            { "enum": ["retention_period_exceeded", "consent_missing", "transfer_unmapped", "none_identified"] },
    "evidence_field":     { "type": "string", "minLength": 1 },
    "confidence":         { "enum": ["high", "medium", "low"] },
    "recommended_action": { "enum": ["escalate_to_dpo", "request_evidence", "close_no_action"] },
    "requires_human_review": { "type": "boolean" },
    "basis":              { "type": "string", "minLength": 1, "maxLength": 400 }
  }
}
```

us schema mein paanch design decisions hain, har ek ek faisla hai jo aap consciously karna hai.

**free string ke saath enum.** closed vocabularies yeh hai jo aggregation possible banati hain. "finding: retention issue" aur "finding: retention_period_exceeded" ek hi idea hai aur alag data hai.

**additionalproperties false.** bina iske,模特兒 ek field add kar sakta hai, aur woh fields aap ke storage mein bina review ke flow kar jati hain. yeh F1.1.2 se "extra field" failure class hai generation time par aati hai.

**sab par required.** optional fields woh fields hain jinhe模特兒 omit karega jab woh uncertain hai, jo ek visible failure ko downstream missing value mein convert kar deti hai.

**ek none_identified enum member.** F2.1.1 se explicit khaali case. agar schema mein koi chiz nahi hai jo keh sake "kuch nahi mila," toh模特兒 kuch natak karega — kuch nahi return karne se zyada ek category invent karega.

**requires_human_review ek first-class boolean.** decision authority, data ke roop mein express ki gayi na ki prose ke roop mein jo caller interpret kare.

### constrained decoding

kuch providers strict schema adherence offer karte hain — sampler constrained hai taaki sirf schema-valid tokens emit ho saken. yeh genuinely instruction-following se strong hai, aur jahan available hai aap ko use karna chahiye. Lekin tiho cautions: yeh providers ke across universal nahi hai, yeh syntax constrains karti hai semantics nahi, aur yeh validation ka replacement nahi hai — har baar boundary par validate karo bina ki parwaah.

[BRANCH: "kya aap dikha sakte hain jab structured outputs nahi use karte toh kya hota hai?"]
→ वैकल्पिक 2: examples

### rationale: reasoning par ek claim, transcript nahi

ek rationale field模特兒 reasoning ka transcript nahi hai. yeh reasoning par ek claim hai — ek statement hai ki模特 kon se evidence use ki aur us evidence se kon sa conclusion draw kiya. yeh farak important hai kyoki模特兒 coherent-sounding rationales produce karta hai jab bhi uski asal reasoning alag thi.

rationale useful hai jab yeh check ho sake: "evidence_field ek field ka naam leta hai jo input mein exist karta hai" ek checkable claim hai. "The model considered all relevant factors" nahi hai.

### woh ek jo important hai

> **ek output jo aap padhna chahte ho woh ek output hai jise aap test nahi kar sakte. structure yeh hai jo ek generated response ko ek checkable artefact mein badalti hai — aur rationale reasoning par ek claim hai, uski transcript nahi.**

prose se structure tak ka transition wish se specification tak ke transition jaisa hi discipline hai. donoun mein, aap woh chiz replace kar rahe hain jo test nahi ho sakti woh chiz se jo ho sakti hai. structured output ek specification hai executable form mein.

### closing — lesson 4 se pehle kya sochna hai

teeno sawal:

1. structure ke paanch properties ka naam batao jo yeh prose se zyada aap ko milataa hai. kon sa production mein zyada important hai?
2. syntax constrains karne wale schema aur semantics constrains karne wale schema mein kya farak hai? ek example de sakte ho?
3. kyo rationale field reasoning ka transcript nahi reasoning par ek claim hai?

lesson 4 se pehle — ingestion aur chunking — yeh sochna hai: structured outputs model se bahar aane wale chiz ko control karti hain. lekin kon chiz andar jati hai uski control kya karta hai? agla teeno lessons corpus ke baare mein hain — documents kaise ingest kiye jaate hain, chunk kiye jaate hain, embed kiye jaate hain, aur retrieve kiye jaate hain. har ek jawab ki quality ingestion time par kiye gaye decisions se bounded hai, moonh se pehle jab koi sawal nahi pucha tha.

---

## वैकल्पिक 1: analogy

> **trigger:** विद्यार्थी poochta hai "structure kyo itna important hai? iska aap ko kya milega?"
> **purpose:** ek filing cabinet ki analogy se structured outputs samjhao.
> **duration:** ~2 min

aise socho. imagine karo ki aap ek shipping company chalate ho. Har din, aap ke employees forms fill karte hain batate hain ki unhe kya ship kiya, kaha gaya, aur kab aaya.

agar forms free text hain — "hamne kal kuch boxes warehouse mein bheje" — toh aap isse koi bhi chiz nahi kar sakte. aap ginti nahi sakte ki kitne boxes ship kiye. aap track nahi kar sakte ki kon sa warehouse ko mile. aap verify nahi kar sakte ki koi chiz time par aayi. information wahi hai, lekin yeh prose ke andar locked hai jo sirf ek insaan padh sakta hai.

agar forms structured hain — "Shipment ID: S-4471, Destination: Warehouse B, Arrival: 2026-10-28, Items: 12" — ab aap kuch kar sakte ho. aap daily shipments ginti sakte ho. aap track kar sakte ho ki kon sa warehouse ko zyada volume mil raha hai. aap overdue shipments flag kar sakte ho. aap issues automatically right team mein route kar sakte ho.

structured form prose form se "less impressive" nahi hai. yeh bhavishya se zyada useful hai. yeh information ko data mein badalti hai — kuch aisa jo ek program process, check, route, aur measure kar sake.

wahi model outputs par bhi lagu hota hai. ek prose summary ek aisa form hai jo sirf ek insaan padh sakta hai. ek structured output ek aisa form hai jo ek program schema ke against validate kar sake, field-level assertions se test kar sake, boolean flags par route kar sake, aur items across measure kar sake.模特兒 donoun mein wahi content produce karta hai — farak hai ki baad mein aap uske saath kya kar sakte ho.

---

## वैकल्पिक 2: examples

> **trigger:** विद्यार्थी poochta hai "kya aap dikha sakte hain jab structured outputs nahi use karte toh kya hota hai?"
> **purpose:** production mein unstructured output failures ke concrete examples.
> **duration:** ~2 min

yeh hain teeno failures jo unstructured outputs se hue.

**example 1: unroutable escalation.** ek compliance platform ne cases classify kiya aur actions recommend kiya. output prose tha: "This case may require escalation to the Data Protection Officer." compliance team ne yeh padha aur manually escalate kiya. Lekin platform ke paas ek automated routing system bhi tha jo output mein string "escalate to DPO" dekhta tha. prose mein kabhi woh exact string nahi tha, toh automated routing kabhi fire nahi hua. cases jo automatically route honi chahiye thi woh dino tak manual queue mein rahi. fix structured output tha ek recommended_action enum jismein "escalate_to_dpo" tha — ab routing system ek boolean ya enum value par branch kar sakta hai prose parsing ke bajaye.

**example 2: unmeasurable drift.** ek support platform ne customer cases summarise kiya. output prose tha. team ko measure karna tha ki summaries kab accurate hoti hain, lekin koi automatic tarika nahi tha — unhe manually review karna padta tha samples. ek model update ke baad, summaries subtler less accurate ban gai, lekin koi nahi notice kiya chhah weeks tak kyoki koi measure nahi kar raha tha. fix structured output tha ek confidence field ke saath — ab team ginti sakte hain ki confidence high kab thin evidence ke saath aati hai, aur alert set kar sakte hain jab ratio degrade hota hai.

**example 3: undetectable fabrication.** ek legal tech platform ne contracts summarise kiya. output prose tha. ek model update ne system ko occasionally aise terms include karne laga jo contract mein nahi the — plausible legal language jo模特兒 ne apne training data se generate kiya. koi nahi notice kiya kyoki output readable prose tha aur koi bhi har summary ko source contract ke saath nahi check kar raha tha. jab ek client ne complaint ki ki contract summary actual contract se match nahi karta, toh team ne ek structured output joda ek basis field jo specific contract clause quote karna chahiye tha jo finding ka aadhar hai. ab har finding ko source ke saath check kiya ja sakta hai — aur fabricated findings check fail kar deti hain.

har teeno mein pattern hai: **prose outputs automatically validate, test, route, ya measure nahi ho sakte.** woh quietly fail karte hain, downstream processes mein, model update ke weeks baad jo inhe cause kiya tha. structured outputs wahi content ko data mein badalti hai jo ek program check kar sake — aur jo check ho sakta hai use maintain kiya ja sakta hai.

---

## branching points summary

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "structure kyo itna important hai? iska aap ko kya milega?" | शुरुवात ke baad — "output ko machine-checkable banana" se pehle | alt 1: analogy |
| 2 | "kya aap dikha sakte hain jab structured outputs nahi use karte toh kya hota hai?" | "constrained decoding" ke baad — "rationale" se pehle | alt 2: examples |

---

## version history

| version | date | change | author |
|---|---|---|---|
| v1.0 | 2026-10-29 | initial draft — adapted format: MAIN + analogy + examples | Arena Agent |
