---
title: FDE-F4.2.3 — Incident Response — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F4.2.3
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 6
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 9, Lesson 3
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.2.3_Incident-Response.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F4.2.3: Incident Response

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F4, Unit 9, Lesson 3 — Incident Response सिखाती है। एक-एक विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है। 
>
> **उपयोग:** मुख्य स्प्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्प्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं। 
---

## मुख्य स्प्ट

### शुरुवात — woh theory jo fix ban jati thi

learning platform पर एक administrator route H T T P 500 return करने लगती है। administrator login कर सकता है, learner-facing product use कर सकता है, modules browse कर सकता है और lessons complete कर सकता है। सिर्फ़ student-provisioning page fail होता है।

एक ghante के अंदर team के पास एक theory है, और ye achha theory है। platform का user table में row-level security policies हैं jo helper functions को call करती हैं caller administrator है ya trainer है ye determine करने के लिए। ye helpers same table query करती हैं। एक specific mitigation के बिना — helpers को elevated rights और fixed search path के साथ run करने से — ye pattern recursive policy evaluation cause करता है, और एक multi-user tenant पर database stack-depth failure produce कर सकता है। mitigation एक known migration है, और symptom match करता है: एक route, tenant-wide query, baaki sab theek.

**वह पहले से apply ho chuki थी.** production के against read-only verification ne देखा की migration present है, migration range repository के साथ sync है, pending migrations zero है, और दोनों helper functions पहले से ही elevated-rights और fixed-search-path properties carry कर रही हैं theory की ज़रूरत thein. theory सिर्फ़ unproven नहीं थी; वह disproved थी, minutes में gather की गई evidence से।

near-miss ye है। plausible remediation — pending migration apply करना, ya functions hand-edit करना, ya **error jaane के लिए row-level security weak करना** — एक production database पर apply होगी वह cheez fix करने के लिए jo toot नहीं हुई थी। in tee में से do actions difficulty से reversible हैं। tee-sa number एक security regression है, incident के dauran deliberately introduced, achhe theory वाले capable logon से।

> **वह hypothesis jo symptom explain करता है वह उसके caused की evidence नहीं है। दोनों के बीच की doori, किसी भी cheez को change करने से पहले, एक query है, read-only run.**

evidence jo akhir में dikhi वह narrow थी: route ne upstream authentication service को call किया और response एक bare array है ye assume किया, jabki production wrapped object return कर सकता था। wrapper को list के roop में iterate करना, response assembled होने से पहले throw कर दिया, और route ne exception को 500 में convert कर दिया। database में कुछ भी गलत नहीं था।

ye chapter का arc है: **bai extended outages hard problem से caused नहीं होते हैं। वह confident wrong diagnosis को act किया jaane से, और उसके बाद undo का kaam किए jaane से होते हैं.**

[BRANCH: "incident aane pe pehla kaam kya hai? cause hunt shuru karte ho?"]
→ वैकल्पिक 1: analogy

### scope pehle cause se

09:40 पर team cause चाहती है। professional sequence scope पहले है, kyoki scope ye determine करता है की आपकी pressure कहाँ है, क्या बताना padega, और क्या cause hunt calmly chal सकता है।

| scoping sawaal | ye jawab देता है | ye गलत करने का cost |
|---|---|---|
| **क्या affect हुआ है?** | surface, concretely | customer jo experience नहीं कर रहा us symptom fix करना |
| **कौन affect हुआ है?** | एक population, ya "abhi तक नहीं bata सकते" | गलत logon को notification bhejna, ya कोई नहीं bhejna |
| **कब से?** | timestamp, minute तक | wrong window पर root-cause search |
| **ye और ज़्यादा kharab ho रहा है?** | trend | slow bleed को steady state treat करना |
| **क्या abhi भी kaam कर रहा है?** | verified remainder | एक aisi cheez disable कर देना jo theek थी |

aakhri row वह है jo पहले ghante का सबसे valuable artefact banati है: **what still works का एक surface-by-surface statement.** incident में, learner path assume नहीं किया गया था की वह unaffected है, वह *verified* हुई थी — authentication, dashboard, module और lesson access, और एक complete lesson sab independently check किए गए the jab administrator route fail ho रही थी।

> **"ye isolated है" एक claim है jab तक har एक surface check नहीं हुआ। fir वह एक finding ban jati है, और ye वह finding है jo aise incident को escalate rok देती है jo escalate की ज़रूरत नहीं है — और ज़्यादा important है, aise incident को miss rok देती है jise ज़रूरत है.**

severity aksar wrong signal से assign की jati है: status code, stack trace, channel का noise. सही input एक person का consequence है। incident moderate band में है, और उसका record wahi kehta है — *operator workflow impaired, learner path unaffected* — error के roop में describe किए bajaye affected surface को naam देते हुए। वह sentence tee cheezein एक साथ कर रही थी: response tempo set की, team को bata रही थी की क्या customer को interrupt करना है, और ye define कर रही थी की क्या regression kaisi escalate worth होगी।

do failure modes correct behaviour के aage-peeche हैं। **Under-scoping:** failing route को problem की extent maan लिया jata है kyoki ye report किया गया एक waqt थी। remedy verified surface की list है, और symptom से reasoning के bajaye usko check करने की discipline है। **Over-scoping by association:** recent wahi system jo same system touch किया वह sab suspect किया jata है, jo incident को deployment review में badal देता है। remedy timestamps के साथ evidence है: first failure से पहले क्या change हुआ, नहीं उसके aas-paas क्या change हुआ।

ye dusra है की release identity telemetry (F4.2.1) का worth है। "ye release के साथ shuru हुआ?" एक query में jawab वह do ghante argument को collapse कर देता है एक fact में।

### remediate se pehle hypothesis verify karo

incident के dauran remediation एक live system पर एक action है, और uncertainty के under actions एक specific cost asymmetry रखते हैं: **hypothesis को verify करना minutes लेता है और reversible है; गलत hypothesis पर act करना hours लेता है और वह नहीं ho सकता.**

| action | अगर hypothesis सही है | अगर वह गलत है |
|---|---|---|
| production पर read-only query | cause confirm करता है, minutes | कुछ confirm नहीं करता, minutes, कोई nuksaan नहीं |
| migration apply करना | fix कर सकता है | एक production schema बिना किसी reason के change करता है |
| function hand-edit | fix कर सकता है | production को उसकी definition से diverge कर देता है (F3.2.3 का drift) |
| access control weak करना | symptom unblock कर सकता है | security regression, deliberately introduced |
| error chhupane के लिए frontend patch | वह chhupat है | **failure unobserved continue करती है** |

aakhri row ye है jise rule के roop में memorise होना चाहिए कहाँ caution नहीं: **failure को suppress करना fix नहीं है, और वह एक visible incident को invisible में badal देती है.** client failure gracefully present कर सकती है — ye product decision है — लेकिन वह kabhi भी success report नहीं कर सकती jo वह नहीं mili थी।

### verification standard

hypothesis verify किया jata है jab **एक read-only observation jise alag taraf से आना possible था** ye support करता है। tee properties:

| Property | kyon |
|---|---|
| **Read-only** | incident का waqt आपके diagnostic ne state change किया ye discover करने का जगह नहीं है |
| **Falsifiable** | query के पास theory को disprove करने की kshamata होनी चाहिए; warna वह confirmation ritual है |
| **Recorded** | queries और उनका results record में rehna चाहिए, agla person उन्हें repeat नहीं karega |

> **verification का maqsad अपने explanation confirm करना नहीं है। ye आपके explanation को sasti में marne का एक chance देना है.**

### jab theory disproved ho jaaye, systematically widen karo search

disproved theory के बाद failure mode guesswork में drift है, जहाँ har नया candidate plausibility से choose किया jata है structure के bajaye. remedy एक checklist है jo request path को एक khaas order में walk करता है:

| Layer | sawaal | typical findings |
|---|---|---|
| Entry | authorization is route पर intended behave कर रहा है? | dusri routes से route का claim ya role check differ करता है |
| Data boundary | tenancy context bound है, और query उसके साथ carry करता है? | F3.1.3 का missing predicate |
| Query | query एक shape ya constraint assume करता है? | ordering, nulls ya cardinality का assumption |
| Dependencies | ye route क्या call करता है jo doosri नहीं? | upstream service, और उसकी response contract |
| Assembly | response कहाँ construct किया jata है, और क्या throw कर सकता है? | fetch और serialise के बीच एक unguarded assumption |
| Conversion | exception status code कहाँ हुआ? | एक catch-all jo category के बिना 500 report करता है |

तीनों और chhahte rows वह हैं jha incident actually rehti थी — route ne upstream authentication service call किया, और assembly step ne jo आया उसकी shape assume की। path को एक order में walk करना एक pass में us तक pahunchega, और plausibility-driven guessing के doosre round से sooner pahunchega.

**ye diagnostic worth carry करने है:** jab theory expire ho jaaye, to "और क्या ho सकता है" puchna नहीं है। puchna है "ye route क्या करता है jo working routes नहीं करते" — kyoki working routes एक control group हैं, और वह pura waqt wahi रही thin.

### upstream contract woh hypothesis hai jo aap kabhi nahi likhte

deeper lesson invisible assumptions के baare में है jo kabhi stating नहीं किए jaane की vajah से। route ne assume किया की उसकी dependency list return करता है। वह route के test किए गए environments में list return करना था, और production में object, और कोई भी test उसके catch नहीं सकता था kyoki tests भी wahi list supply करती thin.

**अपने control नहीं किए हुई cheez को किसी को call करने से एक unverified hypothesis contract के baare में.** tee practices exposure कम करती हैं, और un में से कोई भी exotic नहीं है: **boundary पर normalise करें** — documented shapes को accept करें, jo नहीं हैं वह reject करें; **response के bajaye field fail करें** — incident का fix optional email lookup को non-fatal banata है और placeholder return करता है। एक optional enrichment degrade होना चाहिए; एक required field fail होना चाहिए। ye decide करना design का kaam है, और उसके *बाद* incident में करना pressure के under करना है; **verify किया जा sakne वाला type के bajaye expected type पर trust नहीं करना चाहिए.**

> **एक optional dependency jo whole response fail कर सकता है वह एक bug के costume में aai हुई design defect है.**

[BRANCH: "ek aisa incident ka real example dikha sakte ho jisme obvious theory galat thi?"]
→ वैकल्पिक 2: examples

### incident honest mein closing karna

remediation को form के roop में study worth है, kyoki वह average incident fix से ज़्यादा disciplined है:

| Element | ye क्या किया | ye generalise kyon करता है |
|---|---|---|
| **boundary पर normalise** | anki हुई do response shapes को accept किया | aap अपने control नहीं kare हुई contracts drift करती हैं; drift को एक जगह absorb करें |
| **validate और filter** | malformed entries को trust करने के bajaye discard किया | partial data exception से better है |
| **optional field degrade** | email lookup failure के लिए placeholder, failure नहीं | optional enrichment response fail नहीं कर सकती |
| **सिर्फ़ implicated cheez change** | कोई भी database, schema, access-control ya client change नहीं | चार layers change करने वाला fix कुछ भी naam नहीं de सकता |
| **release path से ship करें** | built, gated, named version deployed, prior version retained | F4.2.2 का पूरा argument, pressure के under apply किया गया |
| **verification के बाद accept करें** | route success return किया, search kaam किया, unauthenticated case abhi भी refuse किया, regressions check किए | acceptance evidence है, deployment message नहीं |

chhahte row वह है jo incident के dauran hold करना hardest है, और वह वह है jo incident के बाद diagnosable banati है। **चार cheezein change करने वाला fix कुछ भी naam नहीं de सकता.**

incience system kaam करना से close नहीं होता। वह advance में likhi हुई criteria को satisfy karke close होता है, kyoki system kaam करता है वह waqt har किसी का attention evaporate होता है। closure list में environmental facts, failing operation approved account के लिए success return करना, secondary operation (search) error के बिना kaam करना, unauthenticated case abhi भी refuse करना, unaffected surfaces अपने smoke checks pass करना, log incident की signature record नहीं कर रहा, और — jo records सबसे jaada omit करती हैं — एक aisi deferred criterion को separately verify किए बिना chhoda जाना है।

> **एक incident jise एक naam दिया हुआ residual risk के साथ close किया jaaye वह वह cheez के साथ close किए jaane वाले incident से ज़्यादा trustworthy है, kyoki doosra aksar dekhne का decision नहीं है.**

record के तीनों audiences हैं और एक test है। test है: **कोई anjaan insaan ye reconstruct कर सकता है की ye कैसे हुआ, और क्या किया गया और क्या नहीं किया गया?** एक aisa record jo "v18 deploy karke fix किया" kehta है वह ispe fail करता है। एक aisa record jo kehta है की theory X थी, use खत्म करने वाली evidence Y थी, cause Z था, fix सिर्फ़ W change किया, और एक capability abhi भी verify नहीं हुई है, वह pass करता है।

### woh jo important hai

> **incident का सबसे expensive hissa aksar defect नहीं है। वह confident wrong diagnosis है, और उसके undo का kaam है.**

incident की theory plausible थी, known failure class से match करती थी, और एक aisi remediation को point करती थी jo production database change कर देगी और — उसके worst form में — error jaane के लिए access control weak कर देगी। property read-only query, touched होने से पहले run किए, एक single pass में उसके खत्म कर दिया।

ye है वह habit जिसके taraf ye strand chhah chapters से build ho रही थी। evaluation ne आपको system kabhi achha है ye jaanne की kshamata di. observability ne आपको puchna sikhaya की क्या ho रहा है। release discipline ne आपको बताना sikhaya की क्या chal रहा है और wapas जाना possible है। incident response वह जगह है जहाँ tee दोनों time pressure के under use किए जाते हैं, tired logon से — और उसके बाद jo भी survive करता है वह एक aise method है jo advance likha गया है और aisi evidence है jise check किया जा sake arguments के bajaye.

### closing — strand F4 ka end

तीन sawaal:

1. incident का pehla sawaal क्या है, और "why" नहीं "who" क्या vajah से है?
2. verification check को tee properties क्या होनी चाहिए, और suppressed failure kabhi भी fix नहीं क्या vajah से?
3. एक incident jise एक naam दिया हुआ residual risk के साथ close किया jaaye वह all-green close से trustworthy क्या vajah से है?

**Strand F4 का end — Evaluation, Safety and Observability.** Chhah lessons. **Next: Strand F5 — Consulting and Customer Delivery,** chhah lessons tee units, जहाँ programme का technical sab किसी kaam वाले engagement में convert ho jayega: workflow evidence interview, opportunity framing, scoping, audience communicating, objections handling, और value proving.

---

## वैकल्पिक 1: analogy

> **trigger:** "incident aane पर pehla kaam क्या है? cause hunt shuru करते ho?"
> **purpose:** medical triage analogy से scope-before-cause samjhana.
> **duration:** ~2 min

is तरह socho. एक patient emergency department आता है। doctor pehla kaam CT scan order करना और cause hunt नहीं करता। pehla kaam triage है: patient breathe कर रहा है? heart beating है? conscious है? pulse, blood pressure, pain level क्या है? वह scope है — ye kitni urgent है, क्या affect हुआ है, और क्या abhi भी kaam कर रहा है।

cause के बाद ही doctor सोचता है। engineering में भी wahi reason है: scope pressure determine करता है, क्या बताया जाना चाहिए, और क्या cause hunt calmly chal सकता है। अगर aap cause hunt shuru कर देते ho बिना pata lgaye की क्या affect हुआ है, to aap symptom fix कर सकते ho jo customer experience नहीं कर रहा था — ya, ज़्यादा bura, aap गलत logon को notification bhej सकते ho, ya कोई नहीं bhej सकते।

पाँच scoping sawaal triage का form हैं: क्या affect हुआ है, क्या affect हुआ है, कब से, ye और kharab ho रहा है, और क्या abhi भी kaam कर रहा है। aakhri — what still works — पहले ghante का सबसे valuable artefact banata है। incident में, learner path assume नहीं किया गया था की वह unaffected है। ye verified हुई: authentication, dashboard, modules, lessons — admin route fail ho रही थी उसके dauran har एक independently check किया गया। "ye isolated है" एक claim था jab तक har एक surface check नहीं हुआ; fir वह एक finding ban गई।

और severity consequence से assign की जाती है, error से नहीं। broken arm वाला patient emergency नहीं है अगर heart theek है; chest pain वाला patient emergency है, symptom minor lagne पर भी। incident moderate band में है kyoki एक operator workflow impaired था और learner path unaffected था — और वह sentence response tempo set की, team को batayi की customer को interrupt करना है ya नहीं, और regression kaisi escalate worth होगी ye define किया।

to sequence है: scope पहले, fir cause. kyoki scope गलत करने का cost — wrong fix, wrong notification, missed escalation — cause dhundhne से पहले ही देना padta है।

---

## वैकल्पिक 2: examples

> **trigger:** "एक aisa incident का real example dikha सकते ho jisme obvious theory गलत थी?"
> **purpose:** incident-response failures और disciplines के concrete examples.
> **duration:** ~2 min

incident-response situations के tee examples हैं, और har एक क्या sikhata है।

**example 1: वह theory jo already apply ho chuki थी.** administrator route H T T P 500 return करने lagi. team के पास strong theory था: recursive row-level security policy evaluation database stack-depth failure, known migration fix के साथ। act करने से पहले, unhone production पर read-only checks chale — और paya की migration पहले से ही apply ho chuki है, range sync है, pending नहीं है, और helper functions पहले से ही required properties के साथ हैं। theory minutes में disproved ho गई। plausible remediation — migration dobara apply करना, ya security policy weak करना — production database को toot नहीं हुई cheez fix करने के लिए change कर देगा। lesson: symptom explain करता हुआ hypothesis caused की evidence नहीं है; दोनों के बीच की doori एक read-only query है।

**example 2: suppressed failure.** model-gateway timeout tutor errors cause कर रहा था। एक developer ne frontend patch किया friendly message dikhane के लिए error के bajaye, taaki support queue chup ho jaaye. gateway timeout continue हुई, लेकिन कोई नहीं dekh रहा था — failure unobserved continue हुई। weeks बाद, एक learner को ungrounded answer mili kyoki system parametric memory में fallback ho गया था किसी indication के बिना। lesson: failure को suppress करना fix नहीं है; ye visible incident को invisible में badal देती है। client failure gracefully present कर सकती है, लेकिन success report कर सकती है jo वह receive नहीं की थी kabhi भी नहीं।

**example 3: unverified upstream contract.** route ne upstream authentication service को call किया और response bare array है ye assume किया। test environments में वह list return करता था; production में wrapped object. wrapper को list के roop में iterate करना, response assembled होने से पहले throw ho गया, और route ne exception को 500 में convert किया। कोई भी test इसके catch नहीं सकता था, kyoki tests भी wahi shape supply करती thin. fix ne boundary पर anki हुई do observed shapes normalise किया, optional email lookup को non-fatal बनाया taaki failure placeholder degrade de sake 500 के bajaye — और और कुछ नहीं change किया — कोई भी database, कोई भी schema, कोई भी access control, कोई भी client नहीं। lesson: आपके control नहीं करने वाली cheez को call करना contract के baare में एक unverified hypothesis है; boundary पर normalise करें, और har field के लिए decide करें की failure degrade karni है ya fail karni है।

teenon में pattern: incident का expensive hissa defect नहीं था। वह confident wrong diagnosis और उसके undo का kaam था — एक aisi theory jo पहले से disproved थी, एक failure jo fix के bajaye suppress हुई, एक contract jo assume किया गया verified के bajaye — और har एक aise waqt पर paya गया jab उसकी ज़रूरत थी।

---

## branching points का सारांश

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "incident aane पर pehla kaam क्या है? cause hunt shuru करते ho?" | Opening के बाद — "scope पहले cause से" से पहले | alt 1: analogy |
| 2 | "एक aisa incident का real example dikha सकते ho jisme obvious theory गलत थी?" | "upstream contract वह hypothesis है jo aap kabhi नहीं likhte" के बाद — "incident honest में closing करना" से पहले | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
