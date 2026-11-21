---
title: FDE-F3.1.3 — Identity and Authorization — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F3.1.3
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 3
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 6, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.1.3_Identity-and-Authorization.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F3.1.3: identity aur authorization

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F3, Unit 6, Lesson 3 — identity aur authorization padhati hai. Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है।
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है। वैकल्पिक स्คริप्ट branching points परचालित होती हैं जब विद्यार्थी को कोई अलग angle चाहिए। कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं।

---

## मुख्य स्คริप्ट

### शुरुवात — woh check jo jaldi chal gaya

invoice fetch karne ke liye ek endpoint yeh karta hai:

```python
def get_invoice(request):
    user = authenticate(request)          # yeh kaun hai?
    if not user: raise Unauthorized

    invoice = db.query(f"SELECT * FROM invoices WHERE id = {request.id}")
    if invoice.tenant_id != user.tenant_id:
        raise Forbidden

    return invoice
```

yeh duniya mein sabse common authorization code shape hai, aur yeh capable logon ne likha hai. ismein chaar alag defects hain, jinmein se koi bhi review mein bug nahi lagta.

pehle, permission decide hone se pehle record read hota hai. comparison chalne tak, record process ki memory mein hota hai. pehle established rule: validate, phir authorise, phir act. pehle read karne ka matlab yeh hai ki aisi code path exist karti hai jismein doosre tenant ka data load hua, aur us path mein baad ke har defect ek leak hai.

doosra, error do alag situations distinguish karta hai. "hai, lekin aapka nahi hai" ke liye `403 Forbidden` aur "hai nahi" ke liye `404 Not Found` milkar ek existence oracle banate hain. jo attacker unhe alag kar sakta hai woh invoice IDs mein enumerating kar sakta hai.

teesra, check ek function mein ek statement hai. jo bhi invoices query karta hai aur yeh line bhulta hai woh breach hai. har call site par yaad rakhne wali authorization woh authorization hai jo ek jagah bhula jayegi.

chautha, aur sabse kam dikhne wala — query mein tenant predicate nahi hai. sahi fix fetch ke baad ek better `if` nahi hai. yeh ek aisi query hai jo doosre tenant ki row kabhi return nahi kar sakti, kyoki database inkar karta hai.

woh chautha point hi chapter hai.

[BRANCH: "authentication aur authorization mein kya farak hai? main in dono ko ek saath istemal sun raha hoon."]
→ वैकल्पिक 1: analogy

### authentication ek claim hai, authorization ek decision hai

do sawaal, alag rakhe gaye hain:

| pucha gaya sawaal | iska jawab kya hai | fail ka matlab |
|---|---|---|
| yeh kaun hai? | authentication — credentials, token, certificate | aap ek unknown entity se baat kar rahe ho |
| yeh kya kar sakta hai? | authorization — subject, action, resource par policy | ek known entity ne woh kiya jo woh nahi karna chahiye tha |

yeh routine taur par conflate kiye jate hain kyoki token dono carry karta hai. ek JWT aapko *who* ka signed assertion deta hai aur permissions *dikhne wali* claims jo milakar hain. un claims ko authorization decision ke roop mein treat karna ek category error hai ek specific consequence ke saath: **token mein claim token minted karne par kiya gaya statement hai; decision aapke aage khade request ke baare mein ek judgement hai.**

ek ghanta pehle minted token `role: admin` kehta hai ki subject ek ghanta pehle admin tha. kya woh *is* record delete karna chahiye — jo doosre tenant ke liye hai aur legal hold ke under hai — woh token mein nahi hai.

> **Token bhoole-kaal ka sabut hai. Authorization aaj ka decision hai.**

teen models hain, aur har ek alag kaam ke liye hai:

| model | kya par decide karta hai | strength | weakness |
|---|---|---|---|
| **rbac** — role-based | subject ka role | simple, auditable, samajh mein aataa hai | coarse; exceptions jamne par role explosion |
| **abac** — attribute-based | subject, resource, action, context ki attributes | fine-grained; real policy express karta hai | reason karna hard; policy code ban jata hai |
| **rebac** — relationship-based | resource se subject ka relationship | hierarchies aur sharing ke liye natural | consistent rehne ke liye relationship store chahiye |

practical position: coarse gate ke liye rbac, fine ke liye abac ya relationship checks. role "yeh insaan invoices read kar sakta hai" kehta hai; attribute comparison "aur sirf apne distributor ke, open period mein, approved network se invoices" kehta hai. yeh farak tenancy mein sabse zyada matter karta hai, jahan coarse jawab hamesha yes hota hai aur fine jawab sab kuch decide karta hai.

### decision kahan hona chahiye

teen placements, reliability ke badhte hue tawarikh mein:

| placement | kya is par enforce hota hai | kya is se defeat hota hai |
|---|---|---|
| har call site par application code | discipline | ek bhula check, ek naya endpoint |
| shared middleware ya policy layer | ek single implementation | layer ko bypass karne wala koi bhi path — job, script, replica |
| data store | database engine | store ke through jaane wala kuch bhi nahi |

teesra kabhi bhi available nahi hai; yeh use hone se zyada baar available hota hai. jahan store enforce kar sakta hai, store ko karna chahiye, kyoki store har read aur write ke through jaane wala saaf chiz hai.

teen layers of check paranoia nahi hai; yeh acknowledgement hai ki har layer alag tarike se fail hota hai:

| layer | yeh kya pakadta hai | yeh kab fail hota hai |
|---|---|---|
| edge — token validation, gateway | unauthenticated aur malformed requests | galat tenant ka valid token |
| application — policy check | aise subject ki requests jiska role nahi hai | check bypass karne wala naya path |
| data — row-level predicate | tenant context ke bina koi bhi query | context kabhi set nahi hua |

layers redundant nahi hain. har ek woh class pakadta hai jo doosre nahi pakadte, aur teesra woh pakadta hai jo code review nahi pakad sakta: koi aisa endpoint jo agle quarter mein koi add karta hai.

### tenancy: woh boundary jo yaad rakhi nahi jani chahiye

single-tenant system mein, authorization bug ek customer ke data ko unke apne users ke saamne expose karta hai. multi-tenant system mein, yeh har customer ko doosre customer ke saamne expose karta hai. blast radius aapke paas exist karte tenants ki ginti ka function hai, isliye **risk aapke product ke safal hone par kadi bhi badhti hai** — aur yeh chupke se badhti hai, kyoki code nahi badla.

wahi asimiyat hai jis wajah se tenancy ko apni entry chahiye, na ki authorization ke neeche ek paragraph.

### context establish hona chahiye, pass nahi

common design `tenant_id` payload ya query string mein leti hai, aur client ko apni asliyat par sach maineya jagah hai:

```python
# fragile: client apni khud ki tenancy ko assert karta hai
tenant = request.json["tenant_id"]
```

yeh ek client-controlled authorization boundary hai, aur isko doosre tareeqe se kehna hai ki koi boundary hi nahi hai. sahi shape tenant ko verified token se server par establish karta hai, aur client se set kiya gaya kuch bhi nahi:

```text
request → verify token → resolve tenant from token → bind tenant context → query
```

platform ka is rule ka version blunt hai aur yaad rakhne layak hai: **tenant assignment server-side hai, aur client-supplied tenant identifiers ko ignore kiya jata hai.** ignore, validate nahi — kyoki client ke apne tenancy ke claim ko validate karna abhi bhi claim ko input chhod deta hai.

row-level security tenancy predicate ko query par nahi, table par attach karta hai:

```sql
CREATE POLICY tenant_isolation ON invoices
  USING (tenant_id = current_setting('app.tenant_id')::uuid);
```

`invoices` ke against har query — application se, report se, connection role share karne wala ad-hoc script se — database se filter hota hai. bhulne wala koi bhi code path nahi hai, kyoki engine ko bypass ka koi path nahi hai.

setup ke liye yeh worth hai isliye teenon properties hain. yeh **fail-closed** hai — missing tenant context ko no rows dena chahiye, sabhi rows nahi. yeh aise paths cover karta hai jo aap nahi likhe the — migration scripts, analytics jobs, future services boundary ko iske baare mein jaane bina inherit karte hain. aur yeh schema artefact ke roop mein auditable hai — "mujhe tenancy policy dikhao" ek sawaal hai ek file ka jawab, na ki handlers ke across grep.

do limits batani hain. row-level security database ke liye apply hoti hai, isliye database se bahar jaane wala kuch bhi — export, cache, log, message — boundary ko uske saath chhod deta hai, aur uske liye apna control chahiye. aur yeh connection ke role par bhi depend karta hai jo administrative bypass nahi hai, kyoki superuser role policies ko pura ignore karta hai.

### audit control ka ek hissa hai

authorization decisions recorded honi chahiye, aur required record narrow hai: subject, action aur resource, decision, evaluate kiya gaya policy ya rule, tenant context. record ke bina denial ek aisa event hai jise koi investigate nahi kar sakta. record ke bina allowance ek aisa action hai jise koi attribute nahi kar sakta. dono likhne me kam hain, aur baad mein dobara banane me mahenga hain.

### application code mein authorization suggestion hai kyun

application-level authorization ek convention hai, aur conventions yaad rakhne tak hold karti hain — har call site par har author ne yaad rakha, hamesha, deadline ke under, pichhle mahine join karne wale kisi ke likha hua code mein bhi. yeh developers ki kritika nahi hai. yeh mechanism ki properties ke baare mein ek observation hai: ek control jiska sahi hona uniformly apply hone se dependent hai, woh control probabilistically fail hota hai, aur probability codebase ke size ke saath compound hoti hai.

remedy zyada discipline nahi hai. yeh control ko aisi layer mein move karna hai jahan bhulna impossible ho:

| control | is par depend karta hai | fail hota hai |
|---|---|---|
| "filter karna yaad rakhna" wala ek comment | read hona | foran |
| har kisi ko call karna padne wala shared helper | har jagah call hona | jab koi path use nahi karta |
| har route par middleware | route iske through register hona | jobs, scripts, replicas ke liye |
| database policy | kuch nahi — yeh engine hai | sirf privilege se bypass ho toh |

progression "remembered" se "structural" tak hai, aur har kadam possible defects ke class mein real reduction hai.

teen honest limits, kyoki ek security chapter jo pura hona claim karti hai woh aisi nahi hai. yeh store se bahar jaane wala data protect nahi karti — exports, caches, logs, message payloads, backups sab boundary cross karte hain, aur har ek ke liye apna control chahiye. yeh policy decide nahi karti — perfectly enforced aur galat likha hua policy, perfectly enforced galat jawab hai. aur yeh human path cover nahi karti — support tooling, administrative consoles, direct database access, real-world cross-tenant exposure ke sabse common sources, aur unmein se koi bhi application code path nahi hai.

woh teesra limit sabse jaada security conversations honest taur par khatam karta hai. aapke banaye hue system, uske least-audited human access ke jaise hi private hai.

[BRANCH: "cross-tenant data leak ka koi real example dikha sakte ho?"]
→ वैकल्पिक 2: examples

### woh jo important hai

> **tenancy boundary ek check nahi hai jo aap karte ho. yeh ek jagah hai jahan data read nahi kiya ja sakta.**

is chapter mein baki sab us sentence ke around ka structure hai. `if` statement, middleware, audit record — har ek useful hai, aur har ek engine apply karta hai woh predicate se kamjor hai jo table ke against abhi bhi chalne wali har query par apply hota hai.

aur kisi bhi audit mein carry karne layak corollary hai: boundary structural hone par, suhana sawaal "code sahi hai" nahi rehta, aur "boundary ke aas paas jaane wala credential kaun pakadta hai" ban jata hai.

### closing — unit 7 se pehle kya sochna hai

teen sawaal:

1. fetch-then-compare pattern mein chaar defects ka naam batao. kaun si code review mein invisible hai?
2. cross-tenant resource ke liye `403` ke bajaye `404` return karne ki kya zaroorat hai?
3. validate hua tenant identifier aur ignore hua tenant identifier mein kya farak hai?

unit 7 — boundaries aur deployment shape — se pehle: aapke paas ab pata hai kaun integration invoke kar sakta hai, aur boundary kahan hai. agla yeh hai ki yeh decisions code ki properties ke roop mein rehna band kar deti hain aur woh topology ki properties ban jati hain jo kisi ko operate karna padega — kya alag hona chahiye, aur har hissa kis region mein ruk jata hai.

---

## वैकल्पिक 1: analogy

> **trigger:** "authentication aur authorization mein kya farak hai? main in dono ko ek saath istemal sun raha hoon."
> **purpose:** building-access analogy se authentication aur authorization ka difference samjhana.
> **duration:** ~2 min

ise is tarah sochiye. aap ek secure office building mein aate ho. front desk par, aap ek government-issued ID dikhao. guard check karta hai, dekhta hai ki valid hai, aur aapko lobby mein letting in karta hai. woh authentication hai — aapka pehchaan establish karna.

ab aap "Finance Records" naam ke darwaje tak jaate ho. aapke paas valid ID hai, toh aap authentication pass kar chuke ho. lekin darwaje par ek keycard reader hai, aur aapka badge sirf Engineering floor tak access grant karta hai. reader laal bajta hai. aap authenticated hain — building ko pata hai ki aap kaun hain — lekin aap is room mein enter karne ke liye authorised nahi hain. woh authorization hai — ek known vyakti kya kar sakta hai yeh decide karna.

yahan confusion aane wala part hai. kai systems aapko ek single card dete hain jo aapki pehchaan prove karna aur aapke permitted floors encode karna dono karta hai. kyoki ek artefact dono kaam karta hai, log do sawaal ek saath collapse kar dete hain. lekin woh asliyat mein do alag sawaal hain, alag waqt par jawab diye jaate hain, alag failure modes ke saath.

card pehchaan ko *issue kiye jaane par* prove karta hai. authorization *abhi, is darwaje* ke baare mein ek decision hai. aapke card mein "Engineering" likha aur pichhle saal issue kiya gaya hai, toh socho. woh aapke pichhle saal Engineering employee hone ka valid sabut hai. kya aapko aaj Finance darwaje mein enter karna chahiye — jo merger ke baad ab kisi doosri company ke paas hai — woh card mein nahi hai. card bhoole-kaal ka sabut hai. darwaje ka reader aaj ka decision leta hai.

isliye `role: admin` wala token, authorization decision nahi hai. token subject admin hone par minted kiya gaya tha. kya woh *is* record delete kar sakta hai — jo ab doosre tenant ke paas hai aur legal hold ke under hai — woh alag mtishna hai, abhi, system ke aage khade resource ke against kiya ja raha hai. authentication "kaun sawaal puch raha hai" ka jawab deta hai. authorization "kya yeh khaas vyakti yeh khaas kaam, is khaas cheez par, abhi kar sakta hai" ka jawab deta hai.

---

## वैकल्पिक 2: examples

> **trigger:** "cross-tenant data leak ka koi real example dikha sakte ho?"
> **purpose:** production systems mein cross-tenant authorization failures ke concrete examples.
> **duration:** ~2 min

yahan cross-tenant failures ke teen real examples hain, aur har ek kya sikhata hai.

**example 1: enumerable invoice IDs.** ek billing platform ne customer se doosre tenant ka invoice request karne par `403 Forbidden` return kiya, aur invoice nahi hone par `404 Not Found`. ek attacker ne invoice IDs 10000, 10001, 10002 aur aage par ek script likha. `403` ka matlab "hai, aapka nahi hai"; `404` ka matlab "hai nahi". ek ghante mein, attacker ne thousands of valid invoice IDs enumerating kar liye. platform ka fix yeh tha ki dono cases ke liye `404` return karna — attacker ko "aapke liye available nahi hai" ke bahar kuch nahi mila. lesson: cross-tenant fetch aur asliyat mein missing resource ek hi roop mein dikhayi dena chahiye, nahi toh farak ek enumeration oracle hai.

**example 2: bhula hua filter.** ek SaaS analytics platform ne tenants ko har query handler mein ek filter se alag kiya. har handler mein wahi line thi: `WHERE tenant_id = current_tenant`. ek handler — pichhle hafta join kiye huye kisi developer ne jodi hui ek nayi report — filter bhul gaya. paanch mahine tak, koi bhi tenant report ID ko guess karke doosre tenant ke report data dekh sakta tha. platform ka fix phir se har handler ko review karna nahi tha. usne tenant predicate ko database mein row-level security policy tak move kiya, isliye table ke against har query engine se filter hoti hai — uski bina dekhi hui ek bhi naya path bhi boundary ko inherit kar lega. lesson: ek jagah yaad rakhne wali authorization, ek jagah bhula jayegi; skip kar sakne wala control skip kiya jayega.

**example 3: client-supplied tenant.** ek multi-tenant tool ne tenant identifier request payload se liya: `tenant = request.json["tenant_id"]`. ek customer ne apne tenant ID ko doosre customer ke ID mein set kiya, aur system doosre customer ke data return kiya — kyoki woh client ke claim par trust karta tha. platform ka fix yeh tha ki verified token se server par tenant resolve karna, aur client-supplied tenant identifier ko pura ignore karna. lesson: client se validate kiya hua tenant identifier abhi bhi client-controlled boundary hai; sahi shape tenancy server-side establish karna hai, client set kar sakne wala ek source se.

teenon mein pattern: failure missing check nahi tha. woh galat layer mein rehne wali ek control tha — code mein yaad rakhne ke liye, client se trust karne ke liye, ya response mein distinguish karne ke liye. fix hamesha control ko aisi layer mein move karna hai jahan bhulna ya forge karna ek option nahi hai.

---

## branching points का सारांश

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "authentication aur authorization mein kya farak hai? main in dono ko ek saath istemal sun raha hoon." | शुरुवात ke baad — "authentication ek claim hai, authorization ek decision hai" se pehle | alt 1: analogy |
| 2 | "cross-tenant data leak ka koi real example dikha sakte ho?" | "application code mein authorization suggestion hai kyun" ke baad — "woh jo important hai" se pehle | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
