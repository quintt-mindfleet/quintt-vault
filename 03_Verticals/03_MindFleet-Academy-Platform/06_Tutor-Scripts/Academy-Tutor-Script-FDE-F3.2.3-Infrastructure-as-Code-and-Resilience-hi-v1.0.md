---
title: FDE-F3.2.3 — Infrastructure as Code and Resilience — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F3.2.3
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 6
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 7, Lesson 3
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.2.3_Infrastructure-as-Code-and-Resilience.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F3.2.3: infrastructure as code aur resilience

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F3, Unit 7, Lesson 3 — infrastructure as code aur resilience padhati hai. Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में. व्याख्या, संबंध और कोड के उदाहरणों से यह सामग्री को वास्तव में महसूस कराती है.
>
> **उपयोग:** मुख्य स्คริप्ट ही प्राथमिक शिक्षण है. वैकल्पिक स्คริप्ट branching points पर चलाती हैं जब विद्यार्थी को कोई अलग angle चाहिए. कोड उदाहरण सभी भाषाओं में अंग्रेज़ी में ही रहते हैं.

---

## मुख्य स्คริप्ट

### शुरुवात — nau din rebuild kare ke

ek payment reconciliation service apna primary region kho deti hai. team ke paas runbook hai, warm standby hai, aur confidence hai. standby chaar ghante mein aa jata hai.

woh kuch bhi serve nahi karta, kyunki definition mein chaar cheeze kabhi nahi the. ek message broker topic, launch-week emergency mein haath se banaya gaya, jiske retention policy sirf console screenshot mein hai — standby ka producer ek topic mein publish karta hai jo exist nahi karta. ek TLS certificate, haath se issue kiya hua aur load balancer pe installed — standby ke paas koi certificate nahi hai, toh har client connection fail karta hai service tak pahunchne se pehle hi. ek scheduled job old region ke scheduler pe chal raha tha, jiski definition kabhi export nahi hui — koi nahi dekhta hai ki woh missing hai tab tak jab pehla settlement cycle ho, nau din baad, jab kuch bhi reconcile nahi hota.

chaar ghante infrastructure restore kare ke; nau din system restore kare ke. yeh gap chapter hai, aur uski shape general hai:

> **Aapka infrastructure woh hissa hai jo aapne declare kiya, plus woh sab jo kisi ne kabhi haath se kiya. Pehla hissa minutes mein rebuild hota hai. Doosra hissa uske liyediscover hota hai jab aapko uski jarurat padti hai.**

is team mein koi careless nahi tha. har hand-made resource ek specific pressure ka reasonable response tha — ek launch deadline, ek certificate jo somewhere issue hona hi tha, ek job jo aaj raat run hona hi tha. failure structural tha: koi mechanism nahi tha jisse hand-made resource visible ban sake, aur koi test nahi tha jo uski absence dekh sakta.

[BRANCH: "infrastructure as code kya hai asli mein? hum toh app ka code likhte hain — kya farak hai?"]
→ वैकल्पिक 1: analogy

### rebuild test, infrastructure pe apply karo

apne environment ki har part ke liye, poochho: agar yeh aaj delete ho jaye, toh kya yeh exactly reconstruct ho sakta hai, version control mein definition se, bina kisi human memory ke? Haan ka matlab hai ki yeh declared hai. Na ka matlab hai ki yeh accidental hai — aur accidental infrastructure practice mein authoritative hota hai jabki review mein invisible rehta hai, jo available main worst combination hai.

| Environment ka part | declared | accidental |
|---|---|---|
| Compute, networks, buckets, roles | plan mein; reproducible | ek baar click kiya; undocumented |
| DNS records | wahi pipeline manage karta | registrar console mein edit kiya |
| Certificates | automatically issue aur renew kiya | haath se install kiya; expire hota hai kisi ke paas date ka nahi |
| Scheduled jobs | plan mein define kiya | scheduler UI mein banaya |
| Secrets | managed store se naam se refer kiya | console mein paste kiya |
| Data | **kabhi reconstructable nahi** — niche dekhein | — |

last row important asymmetry hai, aur yeh jagah hai jahan infrastructure-as-code ruk jata hai.

### IaC environment reconstruct karta hai, data nahi

infrastructure as code aapko ek definition deta hai jisse compute, network, identity aur configuration rebuild ho sakta hai. woh data ke liye kuch nahi deta — code mein defined database mein koi rows nahi hote. yeh mistake produce karta hai jo teams unke pehle serious restore mein pakadti hai: woh plan chalate hain, sab green aa jata hai, aur system empty hota hai. **Green ka matlab restored nahi hai.** definition data hold karne ki ability restore karta hai, data ko nahi.

| Layer | jispe reconstruct kiya | guarantee isme measured |
|---|---|---|
| Infrastructure | definition apply karke | minutes; continuously testable |
| Configuration | definition apply karke | minutes; continuously testable |
| Derived data — indexes, caches, aggregates | source se rebuild | minutes se hours; test hona chahiye |
| Source data — records, documents, ledgers | backup se restore | **RPO** — aap khoya hua kya |

teesra row strand ke pehle hisse ka inheritance hai. ek derived store jo uske source se reconstruct nahi ho sakta, woh derived nahi hai. ek vector index, ek cache aur ek dashboard tab hi disposable hai jab unki reconstruction real ho.

### drift, aur kyun yeh asli enemy hai

plan ek cheez bolta hai; environment doosri. yeh difference drift hai, aur uske teeno sources hain, jispe ek hi mistake hai. incident ke dauran emergency fixes — restore service abhi — definition ke liye invisible hai aur next apply pe kho jayega. console convenience — ek setting jaldi change karna — definition ek lie bana deta hai, kyunki next apply silently revert karta hai. aur provider-side change — ek provider deprecate karta hai ya default differently karta hai — environment change karta hai bina kisi kaam kiye.

pehla sabse dangerous hai, kyunki yeh pressure ke under correct behaviour hai. ek engineer jo outage fix kar raha hai, use pipeline se block nahi hona chahiye; system ko fixed state capturable banana chahiye baad mein. yeh ek process property hai, aur uske liye ek naam bata hua step chahiye: pipeline ke baahar ki koi bhi change, incident close hone se pehle definition mein write back kiya jata hai.

> **Ek emergency change permanent debt ban jata hai agar iske write back karna incident close ka hissa na ho.**

### plan hi review artefact hai

infrastructure changes mein ek property hai jo application changes mein nahi: yeh state khatm kar sakta hai. ek `terraform apply` jo database replace karta hai, ek bad deploy nahi hai; yeh data loss event hai ek progress bar ke saath. control yeh hai ki change ko ek plan ke roop mein review kiya jata hai — source nahi, computed diff — apply karne se pehle. ek plan pe approval jo phir change hota hai, woh approval nahi hai.

har review mein teeno plan-level checks aate hain: koi bhi resource jispe destruction ya replacement ki mark ki gayi hai; identity, network ya egress mein koi bhi change; aur koi bhi resource jiska protection flag absent hai — database jo ek typo se delete ho sakta hai. chautha cultural hai aur batane layak hai: plan small hona chahiye. do sau changes wala plan ek aisa plan hai jo koi review nahi karta.

state ek source of truth hai, toh use ek aisa sambhalo. IaC ke pichhe mechanism — ek state file jo definition ko real resources se map karta hai — har resource aur uski attributes record karta hai, frequently plaintext mein secrets rakhta hai, aur jiska loss matlab environment orphan ho jata hai. yeh remote hai, locked hai, versioned hai, access-controlled hai, aur kabhi commit nahi hota. repository mein ek state file ek credential leak hai ek resource inventory attached ke saath.

### do numbers: RPO aur RTO

resilience conversations rukti hai kyunki "yeh kitna resilient hai" koi jawab nahi hai. do numbers ise ek requirement mein badal dete hain. **RPO** — recovery point objective — hum kitna recent data kho sakte hain? **RTO** — recovery time objective — hum kitne der tak unavailable rakh sakte hain? Dono business decisions hain, engineering nahi, aur dono usually kisi ek sentence mein determined hote hain jo koi bolta hai, document se nahi.

"confirmed settlement kho nahi sakta" confirm kiye gaye records ke liye RPO effectively zero bana deta hai, jo synchronous durability force karta hai, nightly backup nahi. "dashboard ek ghanta down rahe toh finance wait kare" reporting ke liye ek ghanta acceptable RTO bana deta hai, aur ledger ke liye kuch bhi nahi.

engineering value yeh hai ki yeh do numbers specific mechanisms mein decompose hote hain, aur mechanisms ka paisa differentiable roop mein kharch hota hai:

| RPO | mechanism | cost |
|---|---|---|
| ~24 hours | nightly backup | lowest; longest restore, largest loss window |
| ~1 hour | continuous archiving / WAL shipping | moderate |
| ~0 | doosre zone mein synchronous replica | high; har write pe latency penalty |

| RTO | mechanism | cost |
|---|---|---|
| Din | backup se restore, infrastructure rebuild | lowest |
| Ghante | warm standby, pre-built images, tested plans | moderate |
| Minutes | active-active, automatic failover | highest, aur often residency se conflict karta hai |

yeh last cell F3.2.1 ka woh conflict hai, aur yeh yahan nahi jata: data ke liye automatic cross-region failover jise ek jurisdiction mein rehna pade, ek resilience option nahi hai. honest jawab ek standby hai same jurisdiction ke andar, ek lamba RTO accept karte hue — aur requirement mein yeh kehna hai, disaster mein discover nahi karna hai.

### teeno words jo conflate kiye jaate hain

replication, backup aur rebuild teeno alag mechanisms hain teeno alag guarantees ke saath, aur unko conflate karna yeh hai ki teams discover karti hain ki unke paas teeno mein koi nahi hai.

| Mechanism | kya protect karta hai | kya protect nahi karta |
|---|---|---|
| **Replication** | node ya zone ka loss | deletion, corruption, ransomware — error milliseconds mein propagate hota hai |
| **Backup** | deletion, corruption, ransomware, bad migration | node failure, itself mein — restore slow hai |
| **Rebuild** | derive kiya hua sab kho jaane | kisi bhi authoritative cheez ka loss |

replication sabse misunderstood hai. ek replicated database backed up nahi hai: agar ek migration 10:04 pe column delete karta hai, toh replica woh 10:04 pe delete karta hai, faithfully, doosre zone mein. **Replication availability protect karta hai; backup correctness protect karta hai.** ek backup jo primary ke credentials share karta hai, backup nahi hai. aur ek backup jiske paas koi rebuild procedure nahi hai, woh correctness protect karta hai availability nahi, jo hook mein nau din ka gap hai.

### woh backup jo exist karta hai woh hai jispe aap restore kiya ho

backup ek file hai. yeh recovery capability nahi hai, aur do no ke beech ka distance measured hota hai pehle restore attempt mein — jo, agar incident ke dauran ho, worst possible time hai backup partial hai, credentials expire ho gaye hain, restore procedure kisi tool version ko refer karta hai jo koi install nahi kiya, ya restore nau ghante leta hai RTO do ke against. yeh sab se koi bhi exotic nahi hai. sab aapse milte hain ek drill se, aur kisi aur se nahi.

ek restore jo kabhi nahi chala, uska unknown RTO hai, aur ek unknown RTO koi plan nahi hai — yeh ek hope hai document attached ke saath.

do forms of exercise, alag purposes. ek restore drill ka jawab hai "kya hum recover kar sakte hain, aur kitne der leta hai?" — ek do ghante, scheduled, non-disruptive, aur uska poora value yeh hai ki woh boring ban jata hai. ek game day ya failure injection ka jawab hai "system kya karta hai jab yeh fail ho, practice mein?" — woh gateway kill karta hai, certificate expire karta hai, replica hatata hai, aur dekhta hai ki system honestly abstain karta hai ya confidently answers deta hai kisi cheez se nahi.

postmortem resilience system ka hissa hai. uski shape mein timeline mein kya hua, team kya believe karti thi aur kab, kya achha ya bura banaya, kya change hoga owners ke saath, aur — woh ek jo teams omit karti hain — kya nahi change hoga aur kyun. deliberate non-action record karna use omission se decision mein badal deta hai.

### strand ka closing

chhaahar lessons pehle yeh strand paiment-data jurisdiction pe procurement rejection se start hui. yeh yahan khatam hoti hai, aur arc ke poore dekhna worth hai:

| lesson | woh sawaal jo settle hua |
|---|---|
| F3.1.1 Integration patterns | yeh data kahan ja sakta hai, aur whose consent authorise karta hai? |
| F3.1.2 Reliability and contracts | yeh effect duplicate ho sakta hai, aur hum ise exactly once kaise banate hain? |
| F3.1.3 Identity and authorization | kaun invoke kar sakta hai, aur woh boundary kahan hai jo bhool nahi sakta? |
| F3.2.1 Boundaries and deployment shape | kaunsa separate hona chahiye, aur kaunse region mein har part rest karta hai? |
| F3.2.2 Landing zones and containers | woh kahan environment mein land karta hai, aur kya reach kar sakta hai? |
| F3.2.3 Infrastructure as code and resilience | kya hum rebuild kar sakte hain, aur jab uska hissa khatm ho jaye toh kya hota hai? |

har ek aisa sawaal hai jo aapse enterprise customer ke architect ya counsel se poochha jayega, aur har ek ka jawab yeh hai jo **checkable** hona chahiye, assert nahi.

[BRANCH: "kya aap ek real example dikha sakte hain backup ka jo restore nahi ho saka?"]
→ वैकल्पिक 2: examples

### woh jo important hai

> **Resilience aisi property nahi hai jo aap assert karte ho. yeh ek procedure hai jispe aap chala chuke ho, measured duration ke saath.**

hook ke team ke paas runbook tha, standby tha, confidence tha. jo unke paas nahi tha woh ek complete reconstruction tha, toh teeno hand-made resources invisible rahe jab tak system unki jarurat padi — aur nau din unse ek definition discover karte rahe jo kabhi true nahi tha.

yeh hi hai Strand F3 ka poora ek sentence mein. har chapter ek hi sawaal poochta hai ek alag register mein: yeh claim checkable hai? ek claim jiske peechhe artefact hai, enterprise review se survive karta hai; ek claim jiske peechhe koi nahi hai, woh promise hai, aur promises hain jo FDE role ko replace kare ke liye exist karta hai.

### closing — strand F4 se pehle kya sochna hai

teen sawaal:

1. drift ke teeno sources ka naam batao. Kaunsa pressure ke under correct behaviour hai?
2. replication, backup aur rebuild mein kya difference hai? Kaunsa correctness protect karta hai?
3. kyun "green" ka matlab "restored" nahi hai?

strand F4 — evaluation, safety aur observability — se pehle: is strand mein banaye gaye systems aaj woh discipline pura karte hai jo decide karta hai ki woh achha hai ya nahi — intended use se evaluation, RAG aur agent measurement, aur engineering pe apply kiye gaye security, privacy aur compliance, sirf policy mein stated nahi.

---

## वैकल्पिक 1: analogy

> **trigger:** "infrastructure as code kya hai asli mein? hum toh app ka code likhte hain — kya farak hai?"
> **purpose:** house-blueprint analogy se infrastructure as code samjhana.
> **duration:** ~2 min

ise is tarah sochiye. application code ek ghar ka instructions hai — darwaaje kahan hain, lights kaise chale, thermostat kaam kare. infrastructure as code ghar ki blueprint hai — foundation, wiring, plumbing, roof.

yahan woh crucial difference hai. application code behaviour describe karta hai. infrastructure code *existence* describe karta hai. agar aap application code change karte hain, toh ghar abhi bhi exist karta hai; woh behave karta hai differently. agar aap infrastructure definition change karte hain, toh aap kya exist karta hai change kar sakte hain — ek kamra add karna, wall move karna, water tank delete karna.

us difference ka ek consequence hai. application code ka change usually old version ship karke reversible hota hai. infrastructure ka change state khatm kar sakta hai. ek deployment jo database replace karta hai, ek bad deploy nahi hai; yeh data loss event hai progress bar ke saath. isliye control alag hai: aap *plan* review karte hain — woh computed diff jo change hoga — kisi bhi apply se pehle.

ab yahan woh hissa hai jo analogy crisp banati hai. socho aap blueprint se ghar banate hain. blueprint definition hai. lekin build ke dauran, koi phone pe ek extra window order karta hai kyunki woh jaldi tha, aur builder install karta hai lekin blueprint update nahi karta. blueprint ab ek ghar describe karta hai jo reality se match nahi karta. next time koi blueprint se banata hai, window missing hota hai. yeh *drift* hai: plan ek cheez bolta hai, environment doosri.

blueprint ko jo rule chahiye woh simple hai: agar aap blueprint ke baahar ghar change karte hain, toh aap blueprint update karte hain job sign off hone se pehle. ek emergency change permanent debt ban jata hai agar iske write back karna job close ka hissa na ho.

aur yahan woh hissa hai jo analogy close karta hai. blueprint ghar rebuild karta hai. woh uske andar *furniture* rebuild nahi karta. ek blueprint walls, wiring, plumbing restore karta hai — ghar ke liye ability. furniture, photos, documents andar data hai, aur unko ek alag recovery mechanism chahiye: ek backup, aur ek restore procedure jo aapne actually chala hua ho. green — ghar aa gaya — ka matlab restored — ghar wapas — nahi hai.

---

## वैकल्पिक 2: examples

> **trigger:** "kya aap ek real example dikha sakte hain backup ka jo restore nahi ho saka?"
> **purpose:** production mein backup aur reconstruction failures ke concrete examples.
> **duration:** ~2 min

yahan backup aur reconstruction failures ke teen examples hain, aur har ek kya sikhata hai.

**example 1: backup jo isolated nahi tha.** ek payments company ne apne database backups same cloud account mein rakha, same credentials ke under, jahan live database hai. jab attacker application compromise kiya, toh unke paas live database aur uske backups dono tak pahuncha — aur woh dono delete kar diye. company ke paas backup tha, lekin woh primary ke credentials se reachable tha, toh woh ek recovery mechanism nahi tha ek risk ka doosra copy tha. fix yeh tha ki backups alag account mein move karo, alag credentials ke under, policy ke according retained. lesson: ek backup jo primary ke credentials se accessible hai, backup nahi hai.

**example 2: restore jo nau ghante leta hai.** ek SaaS company ke paas nightly backups aur ek do ghante ka RTO tha. jab unka database fail hua, toh unhonne restore start kiya — aur pakda ki backup partial tha, kyunki ek table old filter ne exclude kar diya tha. restore jo unka kar sakte the missing table wala tha, aur complete backup nau ghante puraana tha. unhonne dekha ki restore procedure kisi tool version ko refer karta tha jo koi install nahi kiya tha. full restore nau ghante leta, RTO do ke against. fix fast backup nahi tha. yeh ek restore drill tha, scheduled aur non-disruptive, jo in donon problems ko incident se pehle discover kar deta. lesson: ek restore jo kabhi nahi chala, uska unknown RTO hai.

**example 3: hand-made topic.** ek payment reconciliation service apna primary region kho deti hai. standby chaar ghante mein aa jata hai — aur kuch bhi serve nahi karta, kyunki ek message broker topic launch-week emergency mein haath se banaya gaya tha, jiska retention policy sirf console screenshot mein exist karta tha. standby ka producer ek topic mein publish karta hai jo exist nahi karta. topic *accidental infrastructure* tha: woh exist karta tha, authoritative tha, aur definition ke liye invisible tha. fix topic ka re-document karna nahi tha. yeh ek reconstruction drill tha — definition se environment ko ek empty account mein rebuild karna, aur ek completeness check jo missing topic pakad deta. lesson: aapka infrastructure woh hai jo aapne declare kiya plus woh sab jo kisi ne kabhi haath se kiya, aur sirf pehla hissa minutes mein rebuild hota hai.

teeno mein pattern: failure missing backup ya missing topic nahi tha. woh ek recovery capability thi jo kabhi exercise nahi hui — toh koi nahi janta tha ki backup complete hai ya nahi, credentials kaam karte hain ya nahi, procedure current hai ya nahi, ya definition true hai ya nahi.

---

## branching points का सारांश

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "infrastructure as code kya hai asli mein? hum toh app ka code likhte hain — kya farak hai?" | Opening ke baad — "rebuild test, infrastructure pe apply karo" se pehle | alt 1: analogy |
| 2 | "kya aap ek real example dikha sakte hain backup ka jo restore nahi ho saka?" | "strand ka closing" ke baad — "woh jo important hai" se pehle | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
