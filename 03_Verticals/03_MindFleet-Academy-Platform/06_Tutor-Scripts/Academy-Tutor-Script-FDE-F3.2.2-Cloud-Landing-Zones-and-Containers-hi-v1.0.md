---
title: FDE-F3.2.2 — Cloud Landing Zones and Containers — ट्यूटर स्คริप्ट (हिन्दी)
lesson_id: FDE-F3.2.2
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 5
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 7, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.2.2_Cloud-Landing-Zones-and-Containers.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्คริप्ट — FDE-F3.2.2: cloud landing zones aur containers

> **यह स्คริप्ट क्या करती है:** FDE Programme, Strand F3, Unit 7, Lesson 2 — cloud landing zones aur containers padhati hai. Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध aur code ke examples se yeh material ko real feel karati hai.
>
> **उपयोग:** main script hi primary teaching hai. Alternatives branching points pe chalati hain jab student ko koi alag angle chahiye. Code examples sabhi languages mein English mein hi rehte hain.

---

## मुख्य स्คริप्ट

### शुरुवात — woh environment jo sab tak pahuch sakta hai

ek team apna pehla AI service stand up karti hai. cloud account ek hackathon se hi open hai, aur usmein sab hai: demo environment, staging environment, production, ek proof of concept se aaya database, aur koi binary scripts chalane ke liye virtual machine.

woh kaam karta hai. deploys asaan hain, kyunki kuch bhi separated nahi hai. staging service directly production database tak pahuchti hai, jo debugging ke liye convenient hai — aur isiliye ek test fixture nau mahino baad real customer table mein ja girta hai. batch job uske environment mein stored ek long-lived credential use karti hai, jo laptop kho jaane tak theek hai. model calls default route se baahar jaati hain, matlab woh address cloud provider ke networking ka property hai, kisi decision ka nahi.

yeh engineering skill ki failure nahi hai. yeh environments ko ek-ek karke add karne ka aam result hai, kyunki har waqt fastest path flat hi raha. cost baad mein, aur lump mein aata hai.

pehla, environment ko rebuild ya reason nahi kiya ja sakta. koi bhi nahi bata sakta ki kaunse workloads customer database tak pahuch sakte hain, kyunki jawab hai "network jo bhi allow kare", aur network accretion se ban raha hai. doosra, residency obligation mein enforcement point nahi hai — flat account mein outbound traffic mein choke point nahi hai, toh model calls kabhi bhi approved regions mein approved destinations tak jaate hain yeh assert karne ke liye koi jagah nahi hai. teesra, har credential permanent hai — environment variable mein ek key, jise rotate yaad aane tak valid.

remedy re-architecture nahi hai. yeh ek **landing zone** hai: environment hierarchy, network shape, identity model aur egress policy — pehle workload lands se pehle sab define kiya hua, aur sab reviewed configuration ke roop mein.

[BRANCH: "landing zone kya hai asli mein? yeh term marketing lag rahi hai."]
→ वैकल्पिक 1: analogy

### landing zone: provisioning jaise isolation

landing zone woh pre-provisioned, policy-bound substrate hai jismein workloads deployed hote hain. chaar decisions, har ek ke paas long shadow:

| Decision | Expressed as | Reversal cost |
|---|---|---|
| **Hierarchy** — accounts, subscriptions ya projects ko kaise partition kiya jata hai | Org structure, policy inheritance | Very high; accounts mein workload move karte waqt identities aur data paths break hote |
| **Network** — segmentation, ingress, egress | VPCs, subnets, firewalls, NAT, private endpoints | High; live system re-IP-ing ek project hai |
| **Identity** — workloads aur humans kaun ban kar chalte hain | Roles, service identities, federation | Medium; drifting identities audited hone tak invisible rehti |
| **Guardrails** — quotas, allowed regions, allowed services | Policy documents, organisation policies | Badalne mein low, ignore karne mein high |

yeh operations curriculum mein nahi, architecture curriculum mein kyun hai, iski wajah fourth column hai. **guardrail ek architectural decision ko forgetting possible nahi hone wala roop mein express karna hai.** F3.1.3 mein data tenancy ke liye yeh bola tha; F3.2.1 mein region ke liye; yahan yeh environment ki apni structure ban gayi hai.

### hierarchy hi primary isolation primitive hai

instinct networks se isolate karne ki hai. practice jiska scale hota hai woh accounts se isolate karna hai, aur unmein networks ka istemal karna hai. account boundary provider ke control plane se enforced hoti hai, uski apni quota aur billing lekar aati hai, aur uske andar workload ka koi misconfiguration usse cross nahi kar sakta. network boundary rules se enforced hoti hai, jo us account mein sufficient privilege wale kisi vyakti kar sakte hain.

| Boundary | Enforced by | Defeated by |
|---|---|---|
| Account / project | Provider's control plane | Dono ke paas credentials wale koi vyakti |
| Network segment | Firewall rules | Wahi account mein koi rule change |
| Container / process | Kernel namespaces | privileged container, ya host |
| Application | Code | Bhool gaya check |

yeh progression tenancy ke liye dikha hua wahi hai: configure kare wale rules se inside se reconfigure nahi kara ja sakne wale boundaries tak. almost kisi bhi system ke liye minimum viable partition:

| Account | Contains | Kyun separate |
|---|---|---|
| **Production** | Customer-facing workloads aur unki data | woh blast radius jiske liye aap sabse jaada care karte ho |
| **Non-production** | Staging, development, review environments | Yahan mistakes expected hain, isliye iske production mein err nahi karna chahiye |
| **Shared services** | Registry, logging, identity, network hub | Doosron se reached; sensitive kuch bhi reach nahi karta |
| **Data / analytics** | Warehouse, exports, read replicas | Read-heavy, credential-rich, frequently weakest link |

chaar accounts bureaucracy nahi hai. "a bug in staging corrupted customer data" headline banne ya footnote banne ke beech ka farak hai.

### egress woh enforcement point hai jise residency chahiye

Default-deny egress, destinations ki explicit allowlist ke saath, teeno kaam ek saath karta hai. yeh residency enforce karta hai — approved regions mein hi providers reachable hote hain. yeh exfiltration resist karta hai — compromised workload kabhi bhi data apni marzi ki jagah nahi bhej sakta. aur yeh cost aur dependency visible banata hai — woh sab jo system baat-cheet karta hai enumerated hota hai, kyunki list kiya jaana padna.

teena surprise wala hai. egress allowlist, practice mein, ek system ke external dependencies ka ek complete list hai — aur jyadatar teams pehli baar iske liye koshish karte hain toh woh do-teen dependencies kho dete hain jo unko bhool chuke the.

> **Allowlist aap ek known design pe impose kare wali restriction nahi hai. yeh woh mechanism hai jisse aap pata karte hain ki design asli mein kya hai.**

isiliye yeh firewall task nahi, architecture review artefact hai. ek requested egress list ko review karna system ke true dependency graph ko review karna hai.

Quotas blast radius teesre dimension mein hai. ek runaway loop, ek retry storm, ya ek hot loop mein model call shaam tak mahine ka budget khatm kar sakta hai. controls boring aur effective hain: per-account budget alerts ke saath automatic brake, notification nahi; request-rate limits per tenant aur per credential; aur per environment quotas, taki development spike production capacity khatm na kar de. jo system ke paas spending ceiling nahi hai, uska failure mode unbounded hai.

### identity perimeter hai

flat-account hook mein chaar workloads environment variables mein long-lived keys share kar rahe the. us arrangement ki har property usse jaise dikh rahi hai use se badi hai. key expire nahi karta. key attributed nahi hota — logs mein key dikhta hai, workload nahi, toh "kaun kiya yeh" ka koi jawab nahi hai. key copyable hai. key boundaries cross karta hai — ek low-value workload se leak hua ek key high-value resources tak pahuch sakta hai. aur offboarding pe koi natural expiry nahi hai — deleted service ka credential valid rehta hai.

Workload identity shared secret ko replace karta hai, ek credential se, jo platform workload ko issues karta hai, usi par scoped, automatically expiring, aur usi workload ke roop mein verifiable. mechanism provider-se-provider differ karta hai; principle nahi:

> **Workload ko bhi bolna chahiye ki woh kya hai, na ki woh kya janta hai.**

enterprise AI systems mein do short-lived exchanges recur karte hain, aur dono static secret ko negotiation se replace karte hain. **Federated deploy identity:** CI system ke paas koi cloud credential nahi hai; woh apni hi identity ka assert karta hua signed token pesh karta hai, cloud specific repository aur branch ke liye us issuer ko trust karta hai, aur short-lived session issues karta hai. **Credential brokering:** ek workload ek provider ko call karna chahta hai; uske paas provider key rakhne se bach kar, woh apni hi identity se broker pe authenticate karta hai, jo decide karta hai ki scoped, short-lived credential mint karega ya nahi. dono mein architectural benefit sirf security nahi hai — short-lived credential permission graph ko observable banata hai, kyunki long-lived keys many purposes serve karke graph ko chhupate hain, aur kuch nahi record karte.

ek short checklist aapke design review mein jaada problem pakad lega:

| Check | Kyun |
|---|---|
| Code, image, environment ya state file mein koi long-lived credential nahi | Har static secret ek permanent grant hai with no attribution |
| Har workload ke apni identity hai, uski apni permissions hain | Shared identity attribution khatam karta hai aur blast radius badhata hai |
| Permissions resources pe scoped hain, wildcards nahi | resource pe `*` analysis skip ka decision hai |
| ek human break-glass path hai aur audited hai | Iske bina log aapse alag tarike se workarounds build karenge jo badi cheez hain |
| Withdrawal workload delete karna hai, key rotate nahi | Agar offboarding ke liye checklist chahiye, toh woh chot jayega |

### containers: woh kya lete hain aur woh kya nahi

containerisation ko aksar packaging story ke roop mein padhaya jata hai. do properties jisse architecture change hota hai, woh zyada narrow aur useful hain. **Immutability of the artefact** — woh cheez jo staging mein chali, wohi byte-identical production mein chali, kyunki woh same image digest hai, na ki same commit se rebuild. **Replaceability of the process** — kyunki container mein state ka koi anupmaan nahi hai jise preserve karna chahiye, process kabhi bhi kill kar ke ek new start kiya ja sakta hai.

Note karo list mein kya *nahi* hai: isolation. Yeh deliberate hai. ek container security boundary nahi hai — containers ek hi host kernel share karte hain. ek privileged container, mounted host path, ya ek kernel vulnerability separation collapse kar deta hai. containers se reproducibility aur density ke liye istemal karo, aur isolation ke liye accounts aur networks. ek design jo containers ko compromised workload contain karne ke liye rely karta hai, woh do no confused kar raha hai.

supply chain workload ka hissa hai. ek image assembled hota hai ek base image, ek language runtime, aur ek dependency tree se. teeno controls assembly trustworthy banate hain, aur sabhi checks hain intentions nahi: **pin by digest, not tag** — tag repointed ho sakta hai, digest nahi; **scan aur gate on known vulnerabilities** — scan useful tab tak hai jab failing scan build block kare; aur **provenance attestation** — assert karo ki yeh image kaunse pipeline ne kaunse commit se banaya.

review mein jo chaar defects recur hote hain: **a secret baked into a layer**, jahan later layer mein file delete karne se bytes khatam nahi hote; **running as root by default**; **a floating base tag**, jahan environment changes without a commit; aur **rebuilding per environment**, jahan staging aur production different artefacts hain, toh staging kisi cheez ko prove nahi karta. chautha wahi hai jo quietly release process ruin karta hai — build once, promote by digest.

ek decision architectural hai, operational nahi: ek request-serving workload aur ek background workload alag shapes hain aur differently deployed hona chahiye. requests ka jawab many identical processes dete hain; work few resumable ones karte hain. dono ko ek shape mein deploy karna unme se ek ko wrong bana deta hai.

[BRANCH: "containers ko isolation ke roop mein treat karta hoon."]
→ वैकल्पिक 1: analogy

### woh jo important hai

> **cloud — yahin woh jagah hai jahan aap apne chizein ko launch karte ho. landing zone unka planning karta hai.**

is chapter mein baki sab us sentence ke around ka structure hai. hierarchy — woh boundary jo account se alag identify karti hai — aur yeh aapke liye, bahut kaafi, doosre companies ke liye, kaafi, aapke liye. aur kisi bhi audit mein carry karne layak corollary hai: landing zone establish hone par, suhana sawaal "code sahi hai" nahi rehta, aur "landing zone ke aas paas jaane wala credential kaun pakadta hai" ban jata hai.

### closing — unit 8 se pehle kya sochna hai

chaar sawaal:

1. landing zone ke chaar decisions ka naam batao. kaun si sabse important thi?
2. hierarchy primary isolation primitive hai — kya matlab hai?
3. containers reproducibility aur replaceability lete hain, isolation nahi. kya matlab hai?

unit 8 — infrastructure-as-code aur resilience — se pehle: aapke paas ab pata hai landing zone kya hai, hierarchy ek isolation primitive hai, aur containers kya lete hain. agla yeh hai ki aap environment ko recoverable banate hain — restore aur reconstruction drills.

---

## वैकल्पिक 1: analogy

> **trigger:** "landing zone kya hai asli mein? yeh term marketing lag rahi hai."
> **purpose:** housing-development analogy se landing zone ka concept samjhana.
> **duration:** ~2 min

ise is tarah sochiye. ek housing development mein — buildings aur plots hote hain. plots boundaries hain, buildings unmein banti hain, aur roads connections hain. yahan aapke workloads buildings hain, accounts/subscriptions plots hain, aur network segments roads hain.

landing zone ek housing development ki tarah hai — yeh pehle se planned hai, roads already laid hain, zones already designated hain, aur aap bina planning ke kuch bhi alag nahi bana sakte. buildings aapke workloads hain — woh internal aur external kaam karti hain — aur buildings aapke workloads ko — environment mein launch karti hain.

ab sochtein hain ki landing zone ek housing development mein kya hai. aap ek plot mein sab rehte hain ya kai plots mein? plot boundary aapke plot ke andar misconfiguration se cross nahi ho sakta — woh bahar ke rules se enforced hai.

egress allowlist ek residential area ki tarah hai — sirf approved roads se baahar ja sakte ho. default route ek ghar ke darwaaje ki tarah hai jahan se koi bhi baahar ja sakta hai — jo ek kadam bada suraksha risk hai.

ek dusri analogy mein, sochtein hain: aap apne buildings ko neighbourhood mein deploy karte ho. yeh buildings aapke workloads hain — woh internal aur external kaam karti hain — aur buildings aapke workloads ko — environment mein launch karta hai.

containers ek building ki tarah hain — woh aapke liye reproducibility aur replaceability lete hain. containers ek isolation primitive nahi hain — woh aapke liye reproducibility aur replaceability lete hain. yeh aapke chizein ko — environment mein launch karta hai.

---

## वैकल्पिक 2: examples

> **trigger:** "containers ko isolation ke roop mein treat karta hoon."
> **purpose:** production systems mein containers ke concrete examples aur unke failure modes.
> **duration:** ~2 min

yahan containers ke teen real examples hain, aur har ek kya sikhata hai.

**example 1: secret-in-layer.** ek image ke ek layer mein secret bake hota hai. log mein file ek later layer se delete kar diya jaata hai — lekin bytes abhi bhi hain, kyunki image layers stacked hote hain. yeh leaked secret abhi bhi base image ke same deployment mein rehta hai.

**example 2: floating-tag.** base image pe `latest` tag hai. deploy ke time woh image ek month puraani hai, kyunki tag float karta raha. commit ek new image banati hai, lekin tag repoint nahi hua. aap apne staging ke tested build ko production mein nahi le ja rahe ho.

**example 3: rebuild-that-proved-nothing.** aap staging aur production alag alag images rebuild karte ho, kabhi same commit se. staging test karke production mein deploy karte ho — lekin woh same bytes nahi hain. staging kisi cheez ko prove nahi karta.

teenon mein pattern: containers ek isolation primitive nahi hain — woh aapke liye reproducibility aur replaceability lete hain. yeh aapke chizein ko — environment mein launch karta hai — aapke company ke bahut kaafi satisfied nawaabi quality ke saath.

---

## branching points का सारांश

| # | trigger text | main script mein location | alternative |
|---|---|---|---|
| 1 | "landing zone kya hai asli mein? yeh term marketing lag rahi hai." | "landing zone: provisioning jaise isolation" section ke baad | alt 1: analogy |
| 2 | "containers ko isolation ke roop mein treat karta hoon." | containers section ke baad — "woh jo important hai" se pehle | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
