---
title: FDE-F3.2.2 — கிளவுட் தரையிறங்கு பகுதிகள் மற்றும் கொள்கலன்கள் — விரிவுரை உரை (தமிழ்)
lesson_id: FDE-F3.2.2
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 5
language: ta
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 7, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.2.2_Cloud-Landing-Zones-and-Containers.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
target_tool: Edge-TTS
recommended_voice: ta-IN-ValluvarNeural (Male) / ta-IN-PallaviNeural (Female)
---


# விரிவுரை உரை — F D E-F3.2.2: கிளவுட் தரையிறங்கு பகுதிகள் மற்றும் கொள்கலன்கள்

> **இந்த உரை என்ன செய்கிறது:** F D E பாடத்திட்டம், Strand F3, Unit 7, Lesson 2 — கிளவுட் தரையிறங்கு பகுதிகள் மற்றும் கொள்கலன்கள் என்பதை கற்பிக்கும் குரல் ஆசிரியர். ஒருவருக்கு ஒருவர் உரையாடும் பாணி. விளக்கம், தொடர்பு, குறியீட்டு உதாரணங்கள் மூலம் இந்த உள்ளடக்கத்தை உண்மையாக உணர வைக்கிறது.
>
> **பயன்படுத்தும் முறை:** முதன்மை உரையே பிரதான கற்பித்தல். மாற்று உரைகள், ஒரு மாணவர் வேறு கோணம் தேவைப்படும்போது தூண்டுதல் புள்ளிகளில் செயல்படுத்தப்படும். குறியீட்டு உதாரணங்கள் அனைத்து மொழிகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## முதன்மை உரை

### துவக்கம் — எல்லாவற்றையும் reach செய்ய முடிந்த environment

ஒரு குழு தனது முதல் A I service-ஐ நிறுவுகிறது. cloud account, ஒரு hackathon முதல் திறந்திருந்தது, அதில் அனைத்தும் உள்ளன: demo environment, staging environment, production, proof of concept-இலிருந்து ஒரு database, யாரோ scripts இயக்க பயன்படுத்தும் ஒரு virtual machine.

அது வேலை செய்கிறது. deploys எளிது, ஏனெனில் எதுவும் பிரிக்கப்படவில்லை. staging service production database-ஐ நேரடியாக reach செய்கிறது, debugging செய்ய வசதியானது, மேலும் அதனால்தான் ஒரு test fixture ஒன்பது மாதங்களுக்குப் பிறகு உண்மையான customer table-இல் முடிகிறது. batch job, environment-இல் stored ஒரு long-lived credential பயன்படுத்துகிறது, laptop தொலைந்தால் மோசமாகிறது. model calls default route வழியாக வெளியேறுகின்றன, அதாவது அவை resolve செய்யப்படும் address cloud provider-இன் networking-இன் property, யாரும் எடுத்த முடிவின் property அல்ல.

இது எதுவும் engineering skill-இன் தோல்வி அல்ல. environments ஒவ்வொன்றாக சேர்க்கப்பட்ட சாதாரண விளைவு, ஏனெனில் ஒவ்வொரு தருணத்திலும் fastest path flat ஆனது. செலவு பின்னர் lump-இல் வருகிறது.

முதலில், environment rebuild செய்ய முடியாது அல்லது reason செய்ய முடியாது. எந்த workloads customer database-ஐ reach செய்ய முடியும் என்பதை யாரும் கூற முடியாது, பதில் "network allows எதுவும்", network accretion-ஆல் built என்பதால். இரண்டாவது, residency obligation-இல் enforcement point இல்லை — flat account-இல், outbound traffic-இல் choke point இல்லை, எனவே model calls approved regions-இல் approved destinations-க்கு மட்டும் செல்கின்றன என்பதை assert செய்ய இடம் இல்லை. மூன்றாவது, ஒவ்வொரு credential-உம் permanent — environment variable-இல் ஒரு key, யாரோ rotate செய்ய நினைக்கும் வரை valid.

remedy re-architecture அல்ல. அது ஒரு **landing zone**: environment hierarchy, network shape, identity model மற்றும் egress policy, முதல் workload lands செய்வதற்கு முன்பே அனைத்தும் வரையறுக்கப்பட்டவை, மேலும் அனைத்தும் reviewed செய்யக்கூடிய configuration ஆக வெளிப்படுத்தப்பட்டவை.

[BRANCH: "landing zone என்றால் உண்மையில் என்ன? இந்த சொல் marketing போல் தெரிகிறது."]
→ மாற்று 1: உவமை

### தரையிறங்கு பகுதி: provisioning ஆக பிரிவினை

landing zone என்பது pre-provisioned, policy-bound substrate, workloads deploy செய்யப்படுவது. நான்கு முடிவுகள், ஒவ்வொன்றும் long shadow உடன்:

| Decision | Expressed as | Reversal cost |
|---|---|---|
| **Hierarchy** — accounts, subscriptions அல்லது projects எப்படி partition செய்யப்படுகின்றன | Org structure, policy inheritance | Very high; accounts இடையே workload நகர்த்துவது identities மற்றும் data paths ஐ முறிக்கிறது |
| **Network** — segmentation, ingress, egress | VPCs, subnets, firewalls, NAT, private endpoints | High; live system re-IP-ing ஒரு project |
| **Identity** — workloads மற்றும் humans என்னவாக இயங்குகின்றன | Roles, service identities, federation | Medium; drifting identities audited ஆகும் வரை invisible |
| **Guardrails** — quotas, allowed regions, allowed services | Policy documents, organisation policies | Low to change, high to ignore |

இது operations curriculum-க்கு அல்ல, architecture curriculum-க்கு சொந்தமானதற்கான காரணம் நான்காவது column. **guardrail என்பது forgetting சாத்தியமற்றதாக வெளிப்படுத்தப்பட்ட architectural decision.** F3.1.3 data tenancy பற்றி இதைக் கூறியது; F3.2.1 region பற்றி; இங்கு அது environment-இன் சொந்த structure ஆகிறது.

### Hierarchy என்பது முதன்மை isolation primitive

instinct, networks-ஐக் கொண்டு isolate செய்வது. அளவிடும் practice accounts-ஐக் கொண்டு isolate செய்வது, networks-ஐ அவற்றில் பயன்படுத்துவது. account boundary provider-ஆல் enforced, அதன் சொந்த quota மற்றும் billing ஐ சுமக்கிறது, workload உள்ளே misconfiguration ஆல் கடக்க முடியாது. network boundary, account-இல் sufficient privilege உள்ள ஒருவர் மாற்றக்கூடிய rules-ஆல் enforced.

| Boundary | Enforced by | Defeated by |
|---|---|---|
| Account / project | Provider's control plane | இரண்டுக்கும் credentials உள்ள ஒருவர் |
| Network segment | Firewall rules | அதே account-இல் ஒரு rule change |
| Container / process | Kernel namespaces | privileged container, அல்லது host |
| Application | Code | மறந்த check |

progression, tenancy பற்றி வரைந்த அதே: configure செய்யும் rules-இலிருந்து inside-இலிருந்து reconfigure செய்ய முடியாத boundaries-க்கு. almost any system-க்கு minimum viable partition:

| Account | Contains | ஏன் separate |
|---|---|---|
| **Production** | Customer-facing workloads மற்றும் அவற்றின் data | Blast radius நீங்கள் அதிகம் கவனிப்பது |
| **Non-production** | Staging, development, review environments | Mistakes expected, production-க்குள் err செய்ய முடியாது |
| **Shared services** | Registry, logging, identity, network hub | மற்றவற்றால் reached; sensitive எதையும் reach செய்யாது |
| **Data / analytics** | Warehouse, exports, read replicas | Read-heavy, credential-rich, frequently weakest link |

நான்கு accounts bureaucracy அல்ல. "a bug in staging corrupted customer data" headline ஆக இருப்பதற்கும் footnote ஆக இருப்பதற்கும் இடையிலான வேறுபாடு.

### Egress என்பது residency தேவைப்படும் enforcement point

Default-deny egress, destinations-இன் explicit allowlist உடன் மூன்று விஷயங்களை ஒரே நேரத்தில் செய்கிறது. residency enforce செய்கிறது — approved regions-இல் providers மட்டுமே reachable. exfiltration resistance — compromised workload விரும்பும் எங்கும் தரவை அனுப்ப முடியாது. cost மற்றும் dependency visibility — அமைப்பு பேசும் அனைத்தும் enumerated, listed ஆக வேண்டியதால்.

மூன்றாவது surprise ஆனது. egress allowlist, practice-இல் அமைப்பின் வெளிப்புற dependencies முழுமையான ஒரே பட்டியல் — most teams first enforce செய்ய முயலும் போது மறந்த இரண்டு அல்லது மூன்றைக் கண்டறிகின்றன.

> **Allowlist, known design-இல் impose செய்யும் restriction அல்ல. அது design உண்மையில் என்னவென்று கண்டறியும் mechanism.**

அதனால்தான் இது firewall task அல்ல, architecture review artefact. requested egress list-ஐ review செய்வது அமைப்பின் உண்மையான dependency graph-ஐ review செய்வது.

Quotas, blast radius மூன்றாம் பரிமாணத்தில் உள்ளன. runaway loop, retry storm, அல்லது hot loop-இல் model call, ஒரு afternoon-இல் ஒரு மாத budget செலவிடக்கூடும். controls boring மற்றும் effective: per-account budget alerts, automatic brake உடன், notification அல்ல; per tenant மற்றும் per credential request-rate limits; environment ஒவ்வொன்றிற்கும் quotas, development spike production capacity ஐ consume செய்ய முடியாது. spending ceiling இல்லாத அமைப்பு unbounded failure mode உடன் உள்ளது.

### Identity என்பது perimeter

flat-account hook-இல் four workloads environment variables-இல் long-lived keys பகிர்ந்தன. அந்த arrangement-இன் ஒவ்வொரு பண்பும் தோன்றுவதை விட மோசமானது. key expire ஆகாது. key attribute செய்ய முடியாது — logs key-ஐ காட்டுகின்றன, workload அல்ல, "who did this" பதில் இல்லை. key copyable. key boundaries கடக்கிறது — low-value workload-இலிருந்து leaked key high-value resources ஐ reach செய்யலாம். offboarding-இல் natural expiry இல்லை — deleted service-இன் credential valid ஆக நீடிக்கிறது.

Workload identity, shared secret-ஐ platform-ஆல் workload-க்கு issued credential ஆக மாற்றுகிறது, scoped, automatically expiring, workload-ஆக verifiable. mechanism provider வாரியாக வேறுபடுகிறது; principle இல்லை:

> **A workload, அது என்ன அறியும் என்பதை விட அது என்ன என்பதை prove செய்ய வேண்டும்.**

Enterprise A I அமைப்புகளில் இரண்டு short-lived exchanges recurring ஆகும், இரண்டும் static secret-ஐ negotiation ஆக மாற்றுகின்றன. Federated deploy identity: CI system எந்த cloud credential-ஐயும் வைத்திருக்காது; அது அதன் சொந்த அடையாளத்தை assert செய்யும் signed token-ஐ வழங்குகிறது, cloud specific repository மற்றும் branch-க்கு issuer-ஐ நம்புகிறது, short-lived session issue செய்கிறது. Credential brokering: workload provider-ஐ அழைக்க வேண்டும்; provider key வைத்திருப்பதற்கு பதிலாக, அது தன்னை ஒரு broker-க்கு authenticate செய்கிறது, broker scoped, short-lived credential mint செய்ய வேண்டுமா என முடிவு செய்கிறது. இரண்டிலும் architectural benefit, security மட்டும் அல்ல: **short-lived credential permission graph observable ஆக்குகிறது**, long-lived keys ஒரே key many purposes-க்கு பயன்படுத்தி graph-ஐ hide செய்து, எதையும் recorded செய்யாமல்.

design review-இல் most problems ஐ catch செய்யும் short checklist:

| Check | ஏன் |
|---|---|
| Code, image, environment அல்லது state file-இல் long-lived credential இல்லை | ஒவ்வொரு static secret-உம் attribution இல்லாத permanent grant |
| ஒவ்வொரு workload-க்கும் சொந்த identity, சொந்த permissions உடன் | Shared identity attribution ஐ destroy செய்து blast radius widen செய்கிறது |
| Permissions resource-க்கு scoped, wildcards அல்ல | resource-இல் `*` analysis skip செய்யும் முடிவு |
| Human break-glass path உள்ளது மற்றும் audited | இல்லையெனில், மக்கள் மோசமான workarounds கட்டுகிறார்கள் |
| Withdrawal, key rotate செய்வது அல்ல, workload delete செய்வது | offboarding checklist தேவைப்பட்டால், அது தவறவிடப்படும் |

### கொள்கலன்கள்: அவை என்ன வாங்குகின்றன, என்ன வாங்கவில்லை

Containerisation packaging story ஆக கற்பிக்கப்படுகிறது. architecture மாற்றும் இரண்டு பண்புகள் narrower மற்றும் மிகவும் பயனுள்ளவை. **Immutability of the artefact.** staging-இல் இயங்கிய விஷயம் production-இல் இயங்கும் விஷயத்துடன் byte-identical, ஏனெனில் அது ஒரே image digest, same commit-இலிருந்து rebuild அல்ல. **Replaceability of the process.** container preserve செய்ய மதிப்புள்ள state எதையும் வைத்திருக்காததால், process எந்த தருணத்திலும் கொல்லப்படலாம், புதியது ஒன்று start செய்யப்படலாம்.

list-இல் இல்லாததை கவனியுங்கள்: isolation. deliberate, அது அடுத்த section. Container security boundary அல்ல — containers host kernel பகிர்கின்றன. privileged container, mounted host path, kernel vulnerability separation collapse செய்கிறது. reproducibility மற்றும் density-க்கு containers பயன்படுத்தவும், isolation-க்கு accounts மற்றும் networks பயன்படுத்தவும். compromised workload-ஐ contain செய்ய containers-ஐ நம்பும் design இரண்டையும் confused செய்துள்ளது.

Supply chain, workload-இன் ஒரு பகுதி. image, base image, language runtime, dependency tree-ஐ ஒன்றாக assembled. மூன்று controls assembly trustworthy ஆக்குகின்றன, அனைத்தும் intentions அல்ல, checks: **digest-ஆல் pin, tag அல்ல** — tag repointed ஆகலாம்; digest முடியாது; **scan மற்றும் gate** known vulnerabilities-இல் — fail செய்யும் scan build block செய்தால் மட்டுமே scan பயனுள்ளது; **provenance attestation** — எந்த pipeline எந்த commit-இலிருந்து இந்த image built செய்தது என assert செய்யவும்.

review-இல் recurring ஆகும் நான்கு defects: layer-இல் baked secret, layers extractable என்பதால், later layer-இல் file delete செய்வது bytes ஐ remove செய்யாது; default-ஆக root-ஆக இயங்குதல்; floating base tag, environment commit இல்லாமல் மாறுகிறது; per environment rebuild, staging production different artefacts, staging எதையும் prove செய்யாது. நான்காவது release process-ஐ silently ruins — same source, same pipeline, green tests — tested விஷயமும் shipped விஷயமும் யாரும் enumerate செய்யாத வழிகளில் differ. Build once, promote by digest.

Request-serving workload மற்றும் background workload different shapes, deploy differently வேண்டும். Requests many identical processes-ஆல் பதிலளிக்கப்படுகின்றன; work few resumable ones-ஆல் செய்யப்படுகிறது. இரண்டையும் ஒரே shape-ஆக deploy செய்வது ஒன்றை wrong ஆக இருக்க வற்புறுத்துகிறது.

[BRANCH: "container security failure-இன் ஒரு உண்மையான உதாரணத்தைக் காட்ட முடியுமா?"]
→ மாற்று 2: உதாரணங்கள்

### முக்கியமானது

> **Environment architecture-இன் ஒரு பகுதி, guardrail forgetting சாத்தியமற்ற architectural decision.**

F3.1.3 tenancy பற்றி இதைக் கூறியது; F3.2.1 region பற்றி. இந்த chapter, இரண்டும் நம்பும் substrate பற்றி: allowlist, role, quota மற்றும் account boundary operational hygiene அல்ல. அவை *design*, document ஐ வாசிக்கும் எவரும் வைத்திருக்கும் போது வடிவத்தைப் பிடித்துக்கொள்ளும் வடிவத்தில் வெளிப்படுத்தப்படுகின்றன.

corollary நேர்மையானது, enterprise security reviewer உங்களை test செய்யும்: **configuration-ஆல் enforce செய்யப்படாத எதுவும் memory-ஆல் enforce செய்யப்படுகிறது.** Memory, team size, deadline மற்றும் turnover உடன் degrades செய்யும் control — review-இல் உள்ள கேள்விகள் நீங்கள் இன்னும் அதை நம்பும் இடத்தைக் கண்டறிய வடிவமைக்கப்பட்டுள்ளன.

### முடிவு — Lesson 3-க்கு முன் யோசிக்க

மூன்று கேள்விகள்:

1. landing zone எடுக்கும் நான்கு முடிவுகளைப் பெயரிடுங்கள். எது மிக உயர்ந்த reversal cost?
2. account network segment விட வலுவான isolation primitive ஏன்?
3. containers வாங்கும் இரண்டு பண்புகள் என்ன, அவை isolation அல்ல ஏன்?

Lesson 3 — Infrastructure as Code and Resilience — முன்: workload lands செய்யும் substrate உங்களிடம் உள்ளது. அடுத்தது இந்த chapter திறந்து விடும் இரண்டு கேள்விகள் — environment அதன் definition-இலிருந்து reconstruct செய்ய முடியுமா, environment-இன் ஒரு பகுதி இருப்பதை நிறுத்தும்போது அமைப்பு என்ன செய்கிறது.

---

## மாற்று 1: உவமை

> **தூண்டுதல்:** "landing zone என்றால் உண்மையில் என்ன? இந்த சொல் marketing போல் தெரிகிறது."
> **நோக்கம்:** housing-development உவமை மூலம் landing zone விளக்குதல்.
> **காலம்:** ~2 நிமிடம்

இதை இப்படி யோசித்துப் பாருங்கள். landing zone என்பது எந்த வீடும் built ஆகாத முன் தயாரிக்கப்பட்ட site — roads, zoning rules, water மற்றும் power lines, permit process, மேலும் ஒவ்வொரு plot என்ன contain செய்யலாம் என்பதற்கான rules.

raw land-இல், தயாரிக்கப்பட்ட site-ஐ skip செய்து, விரும்பும் இடத்தில் வீடுகள் கட்ட ஒரு developer என்று கற்பனை செய்து பாருங்கள். முதல் வீடு சரி. இரண்டாவது சரி. ஆனால் ஒரு சில வீடுகளுக்குப் பிறகு, எந்த plot-க்கு water access உள்ளது, fire truck எந்த road-ஐ எடுக்கலாம், எந்த வீடு sewer-ஐ connect செய்ய அனுமதிக்கப்பட்டுள்ளது என்று யாரும் கூற முடியாது. problem தோன்றும் போது — burst pipe, zoning change, new building code — fix, ஒவ்வொரு வீட்டையும் தொடும் project, மேல் ஏதும் முன்பே முடிவு செய்யப்படவில்லை.

அது flat cloud account. environments ஒவ்வொன்றாக accrete, ஒவ்வொரு தருணத்திலும் fastest path, யாரும் எந்த workload customer database-ஐ reach செய்ய முடியும் என்று கூற முடியாத வரை — பதில் "network allows எதுவும்", network accretion-ஆல் built.

இப்போது தயாரிக்கப்பட்ட site. roads network. zoning rules guardrails — ஒவ்வொரு account என்ன செய்யலாம், அது எதை reach செய்யலாம். utility hookup identity model — எந்த workload எந்த credentials பெறுகிறது, அவை scoped எப்படி. permit process review gate — எதுவும் checked rules-க்கு எதிராக checked ஆகாமல் lands ஆகாது.

இது architectural decision, operations chore அல்ல என்பதை விளக்கும் பகுதி. தயாரிக்கப்பட்ட site-இல், rules **land-இல் written**. approved water line-ஐ connect செய்யாமல் வீடு கட்ட முடியாது, infrastructure ஒரே ஒன்றை மட்டும் provide செய்கிறது. rule நினைவில் கொள்ள வேண்டியதில்லை, builder rule follow செய்வார் என்று நம்ப வேண்டியதில்லை — site தானே enforce செய்கிறது. அது guardrail: forgetting சாத்தியமற்றதாக வெளிப்படுத்தப்பட்ட architectural decision.

எனவே "landing zone என்றால் என்ன?" என்பதற்கான பதில் crisp: எந்த workload-உம் இல்லாத முன்பே எடுக்கப்படும் முடிவுகளின் set — அது எந்த account-இல் lands ஆகிறது, அது எந்த network-ஐ reach செய்யலாம், அது என்னவாக இயங்குகிறது, அது எதை பேசலாம். தாமதமாக செய்யப்பட்டால், ஒவ்வொன்றும் migration. சீக்கிரம் செய்யப்பட்டால், ஒவ்வொன்றும் reviewed செய்யக்கூடிய configuration வரி.

---

## மாற்று 2: உதாரணங்கள்

> **தூண்டுதல்:** "container security failure-இன் ஒரு உண்மையான உதாரணத்தைக் காட்ட முடியுமா?"
> **நோக்கம்:** production-இல் container மற்றும் supply-chain failures-க்கான உறுதியான உதாரணங்கள்.
> **காலம்:** ~2 நிமிடம்

இங்கு மூன்று container மற்றும் environment failures, மற்றும் ஒவ்வொன்றும் என்ன கற்பிக்கிறது.

**உதாரணம் 1: layer-இல் உள்ள secret.** ஒரு payments நிறுவனம் reconciliation service-க்கு container image built செய்தது. Dockerfile service account key-ஐ image-க்கு கொண்டு சென்றது, பின்னர் ஒரு later layer-இல் file delete செய்தது. image-ஐ pull செய்த ஒரு attacker deleted layer-இலிருந்து key extract செய்ய முடிந்தது — layers extractable, file delete செய்வது bytes ஐ remove செய்யாது. attacker environment-க்கு வெளியே payments A P I-ஐ reach செய்ய key பயன்படுத்தினார். சரிசெய்வது images-இல் secrets வைப்பதை நிறுத்துவது: runtime-இல் inject செய்யவும், `ENV` அல்லது `COPY` secret ஒருபோதும் அல்ல. பாடம்: layer-இல் baked secret, attribution இல்லாத permanent grant.

**உதாரணம் 2: floating tag.** ஒரு content platform service image-ஐ base image `latest` tag-க்கு pin செய்தது. ஒரு காலை base image updated ஆனது, platform-இன் rebuilt image new base ஐ pick up செய்தது — vulnerable library உள்ளது. vulnerability இரண்டு வாரங்களுக்குப் பிறகு கண்டறியப்பட்டது, platform-க்கு எந்த base image உண்மையில் இயங்கியது என்பதற்கான record இல்லை, tag commit இல்லாமல் moved என்பதால். சரிசெய்வது base image-ஐ digest-ஆல் pin செய்வது, environment commit இல்லாமல் மாற முடியாது. பாடம்: floating tag, environment commit இல்லாமல் மாறுகிறது; `latest` version அல்ல, wish.

**உதாரணம் 3: எதையும் prove செய்யாத rebuild.** ஒரு SaaS நிறுவனத்தின் staging environment எல்லா test-ஐயும் passed செய்தது, production same commit-இலிருந்து rebuilt ஆனது — ஆனால் வேறு pipeline stage-ஆல், slightly different artefact தயாரித்தது. வித்தியாசம் இரண்டு environments-இல் வெவ்வேறாக set செய்யப்பட்ட ஒரு configuration flag, version வெவ்வேறாக resolved ஆன ஒரு dependency. staging ஒரு artefact tested செய்தது; production another run செய்தது. staging tests கண்டறியும் bug production-இல் தோன்றியது, tested விஷயமும் shipped விஷயமும் யாரும் enumerate செய்யாத வழிகளில் differed. சரிசெய்வது build once, same image promote by digest, staging customer-களுக்கு சேவை செய்யும் exact artefact tests செய்யும். பாடம்: same source, same pipeline, green tests — tested விஷயமும் shipped விஷயமும் silently differ.

மூன்றிலும் உள்ள pattern: failure tool அல்லது bad framework இல்லை. assumed ஆகும் பதிலும் enforced ஆகாத property — delete செய்யப்பட்ட ஆனால் remove செய்யப்படாத secret, commit இல்லாமல் moved tag, rebuild செய்யப்பட்ட ஆனால் promoted ஆகாத artefact. ஒவ்வொன்றும் environment வைத்திராத guardrail.

---

## பிரிவுப் புள்ளிகளின் சுருக்கம்

| # | தூண்டுதல் உரை | முதன்மை உரையில் இருப்பிடம் | மாற்று |
|---|---|---|---|
| 1 | "landing zone என்றால் உண்மையில் என்ன? இந்த சொல் marketing போல் தெரிகிறது." | துவக்கத்திற்குப் பிறகு — "தரையிறங்கு பகுதி: provisioning ஆக பிரிவினை" க்கு முன் | மாற்று 1: உவமை |
| 2 | "container security failure-இன் ஒரு உண்மையான உதாரணத்தைக் காட்ட முடியுமா?" | "கொள்கலன்கள்: அவை என்ன வாங்குகின்றன, என்ன வாங்கவில்லை" க்குப் பிறகு — "முக்கியமானது" க்கு முன் | மாற்று 2: உதாரணங்கள் |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | ஆரம்ப வரைவு — adapted format: MAIN + Analogy + Examples | Arena Agent |
