---
title: FDE-F3.2.2 — கிளவுட் தரையிறங்கு பகுதிகள் மற்றும் கொள்கலன்கள் — விரிவுரை உரை (தமிழ்) (Malayalam)
lesson_id: FDE-F3.2.2
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 5
language: ml
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 7, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.2.2_Cloud-Landing-Zones-and-Containers.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: ml-IN-SobhanaNeural (Female) / ml-IN-MidhunNeural (Male)
---


# விரிவுரை உரை — F D E-F3.2.2: கிளவுட் தரையிறங்கு பகுதிகள் மற்றும் கொள்கலன்கள் (Malayalam)

> **ഈ உரை എന്ത് செய்கிறது:** F D E பாடத்திட்டம், Strand F3, Unit 7, Lesson 2 — கிளவுட் தரையிறங்கு பகுதிகள் மற்றும் கொள்கலன்கள் എൻ്റെபதை கற்பிக்கும் குரல் ஆசிரியர். ஒருவருக்கு ஒருவர் உரையாடும் பாணி. விளக்கம், தொடர்பு, குறியீட்டு உதாரணங்கள் மூலம் ഈ உள்ளடக்கத்தை உண்மையாக உணர வைக்கிறது.
>
> **பயன்படுத்தும் முறை:** முதன்மை உரையே பிரதான கற்பித்தல். மாற்று உரைகள், ஒரு மாணவர் வேறு கோணம் தேவைப்படும்போது தூண்டுதல் புள்ளிகளில் செயல்படுத்தப்படும். குறியீட்டு உதாரணங்கள் அனைத்து மொழிகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## முதன்மை உரை

### துவக்கம் — எல்லாவற்றையும் reach ചെയ്യാൻ முடிந்த environment

ஒரு குழு தனது முதல் A I service-നെ நிறுவுகிறது. cloud account, ஒரு hackathon முதல் திறந்திருந்தது, அதில் அனைத்தும் ഉണ്ട്: demo environment, staging environment, production, proof of concept-இலிருந்து ஒரு database, யாரோ scripts இயக்க பயன்படுத்தும் ஒரு virtual machine.

அது வேலை செய்கிறது. deploys எளிது, ஏனெனில் ഏത്வும் பிரிக்கப்படவில்லை. staging service production database-നെ நேரடியாக reach செய்கிறது, debugging ചെയ്യാൻ வசதியானது, மேலும் அதனால்தான் ஒரு test fixture ஒன்பது மாதங்களுக்குப் பிறகு യഥാർത്ഥ customer table-இல் முடிகிறது. batch job, environment-இல் stored ஒரு long-lived credential பயன்படுத்துகிறது, laptop தொலைந்தால் மோசமாகிறது. model calls default route வழியாக வெளியேறுகின்றன, அதாவது அவை resolve செய்யப்படும் address cloud provider-இன் networking-இன் property, யாரும் எடுத்த முடிவின் property അല്ല.

இது ഏത്வும் engineering skill-இன் தோல்வி അല്ല. environments ஒவ்வொன்றாக சேர்க்கப்பட்ட சாதாரண விளைவு, ஏனெனில் ஒவ்வொரு தருணத்திலும் fastest path flat ஆனது. செலவு பின்னர் lump-இல் வருகிறது.

முதலில், environment rebuild ചെയ്യാൻ முடியாது அல்லது reason ചെയ്യാൻ முடியாது. ഏത് workloads customer database-നെ reach ചെയ്യാൻ முடியும் എൻ്റെபதை யாரும் கூற முடியாது, பதில் "network allows ഏത്வும்", network accretion-ஆல் built എൻ്റെபதால். இரண்டாவது, residency obligation-இல் enforcement point இல்லை — flat account-இல், outbound traffic-இல் choke point இல்லை, எனவே model calls approved regions-இல் approved destinations-க்கு மட்டும் செல்கின்றன എൻ്റെபதை assert ചെയ്യാൻ இடம் இல்லை. மூன்றாவது, ஒவ்வொரு credential-உம் permanent — environment variable-இல் ஒரு key, யாரோ rotate ചെയ്യാൻ நினைக்கும் வரை valid.

remedy re-architecture അല്ല. அது ஒரு **landing zone**: environment hierarchy, network shape, identity model மற்றும் egress policy, முதல் workload lands செய்வதற்கு முன்பே அனைத்தும் வரையறுக்கப்பட்டவை, மேலும் அனைத்தும் reviewed செய்யக்പോലുംிய configuration ஆக வெளிப்படுத்தப்பட்டவை.

[BRANCH: "landing zone എൻ്റെறால் உண்மையில் എന്ത്? ഈ சொல் marketing போல் தெரிகிறது."]
→ மாற்று 1: உவமை

### தரையிறங்கு பகுதி: provisioning ஆக பிரிவினை

landing zone എൻ്റെபது pre-provisioned, policy-bound substrate, workloads deploy செய்யப்படுவது. ഞാൻகு ഉപസംഹാരംகள், ஒவ்வொன்றும் long shadow உடன்:

| Decision | Expressed as | Reversal cost |
|---|---|---|
| **Hierarchy** — accounts, subscriptions அல்லது projects எப்படி partition செய்யப்படுகின்றன | Org structure, policy inheritance | Very high; accounts இடையே workload நகர்த்துவது identities மற்றும் data paths ஐ முறிக்கிறது |
| **Network** — segmentation, ingress, egress | VPCs, subnets, firewalls, NAT, private endpoints | High; live system re-IP-ing ஒரு project |
| **Identity** — workloads மற்றும் humans എൻ്റെனவாக இயங்குகின்றன | Roles, service identities, federation | Medium; drifting identities audited ஆகும் வரை invisible |
| **Guardrails** — quotas, allowed regions, allowed services | Policy documents, organisation policies | Low to change, high to ignore |

இது operations curriculum-க்கு അല്ല, architecture curriculum-க்கு சொந்தமானதற்கான காரணம் ഞാൻகாவது column. **guardrail എൻ്റെபது forgetting சாத்தியமற்றதாக வெளிப்படுத்தப்பட்ட architectural decision.** F3.1.3 data tenancy பற்றி ഇതിനെக் கூறியது; F3.2.1 region பற்றி; இங்கு அது environment-இன் சொந்த structure ஆகிறது.

### Hierarchy എൻ്റെபது முதன்மை isolation primitive

instinct, networks-ஐக் கொண்டு isolate செய்வது. அளவிடும் practice accounts-ஐக் கொண்டு isolate செய்வது, networks-നെ அவற்றில் பயன்படுத்துவது. account boundary provider-ஆல் enforced, அதன் சொந்த quota மற்றும் billing ஐ சுமக்கிறது, workload உள்ளே misconfiguration ஆல் கடக்க முடியாது. network boundary, account-இல் sufficient privilege உள்ள ஒருவர் மாற்றக்പോലുംிய rules-ஆல் enforced.

| Boundary | Enforced by | Defeated by |
|---|---|---|
| Account / project | Provider's control plane | இரண்டுக்கும் credentials உள்ள ஒருவர் |
| Network segment | Firewall rules | அதே account-இல் ஒரு rule change |
| Container / process | Kernel namespaces | privileged container, அல்லது host |
| Application | Code | மறந்த check |

progression, tenancy பற்றி வரைந்த அதே: configure ചെയ്യാൻும் rules-இலிருந்து inside-இலிருந்து reconfigure ചെയ്യാൻ முடியாத boundaries-க்கு. almost any system-க்கு minimum viable partition:

| Account | Contains | ஏன் separate |
|---|---|---|
| **Production** | Customer-facing workloads மற்றும் அவற்றின் data | Blast radius நீங்கள் அதிகம் கவனிப்பது |
| **Non-production** | Staging, development, review environments | Mistakes expected, production-ലേക്ക്ள் err ചെയ്യാൻ முடியாது |
| **Shared services** | Registry, logging, identity, network hub | மற்றவற்றால் reached; sensitive எதையும் reach ചെയ്യാൻாது |
| **Data / analytics** | Warehouse, exports, read replicas | Read-heavy, credential-rich, frequently weakest link |

ഞാൻகு accounts bureaucracy അല്ല. "a bug in staging corrupted customer data" headline ஆக இருப்பதற்கும் footnote ஆக இருப்பதற்கும் இடையிலான வேறுபாடு.

### Egress എൻ്റെபது residency தேவைப்படும் enforcement point

Default-deny egress, destinations-இன் explicit allowlist உடன் மூன்று விஷயங்களை ஒரே நேரத்தில் செய்கிறது. residency enforce செய்கிறது — approved regions-இல் providers மட்டுமே reachable. exfiltration resistance — compromised workload விரும்பும் எங்கும் தரவை அனுப்ப முடியாது. cost மற்றும் dependency visibility — அமைப்பு பேசும் அனைத்தும் enumerated, listed ஆக வேண்டியதால்.

மூன்றாவது surprise ஆனது. egress allowlist, practice-இல் அமைப்பின் வெளிப்புற dependencies முழுமையான ஒரே பட்டியல் — most teams first enforce ചെയ്യാൻ முயலும் போது மறந்த இரண்டு அல்லது மூன்றைக் கண்டறிகின்றன.

> **Allowlist, known design-இல் impose ചെയ്യാൻும் restriction അല്ല. அது design உண்மையில் എൻ്റെனவென்று கண்டறியும் mechanism.**

அதனால்தான் இது firewall task അല്ല, architecture review artefact. requested egress list-നെ review செய்வது அமைப்பின் യഥാർത്ഥ dependency graph-നെ review செய்வது.

Quotas, blast radius மூன்றாம் பரிமாணத்தில் ഉണ്ട്. runaway loop, retry storm, அல்லது hot loop-இல் model call, ஒரு afternoon-இல் ஒரு மாத budget செலவிடக்പോലുംும். controls boring மற்றும் effective: per-account budget alerts, automatic brake உடன், notification അല്ല; per tenant மற்றும் per credential request-rate limits; environment ஒவ்வொன்றிற்கும் quotas, development spike production capacity ஐ consume ചെയ്യാൻ முடியாது. spending ceiling இல்லாத அமைப்பு unbounded failure mode உடன் உள்ளது.

### Identity എൻ്റെபது perimeter

flat-account hook-இல் four workloads environment variables-இல் long-lived keys பகிர்ந்தன. ആ arrangement-இன் ஒவ்வொரு பண்பும் தோன்றுவதை விட மோசமானது. key expire ஆகாது. key attribute ചെയ്യാൻ முடியாது — logs key-നെ காட்டுகின்றன, workload അല്ല, "who did this" பதில் இல்லை. key copyable. key boundaries கடக்கிறது — low-value workload-இலிருந்து leaked key high-value resources ஐ reach செய்யலாம். offboarding-இல் natural expiry இல்லை — deleted service-இன் credential valid ஆக நீடிக்கிறது.

Workload identity, shared secret-നെ platform-ஆல் workload-க்கு issued credential ஆக மாற்றுகிறது, scoped, automatically expiring, workload ആയി verifiable. mechanism provider வாரியாக வேறுபடுகிறது; principle இல்லை:

> **A workload, அது എന്ത് அறியும் എൻ്റെபதை விட அது എന്ത് എൻ്റെபதை prove ചെയ്യാൻ வேண்டும்.**

Enterprise A I സംവിധാനംகளில் இரண்டு short-lived exchanges recurring ஆகும், இரண்டும் static secret-നെ negotiation ஆக மாற்றுகின்றன. Federated deploy identity: CI system ഏത് cloud credential-ஐயும் வைத்திருக்காது; அது அதன் சொந்த அடையாளத்தை assert ചെയ്യാൻும் signed token-നെ வழங்குகிறது, cloud specific repository மற்றும் branch-க்கு issuer-നെ நம்புகிறது, short-lived session issue செய்கிறது. Credential brokering: workload provider-നെ அழைக்க வேண்டும்; provider key வைத்திருப்பதற்கு பதிலாக, அது தன்னை ஒரு broker-க்கு authenticate செய்கிறது, broker scoped, short-lived credential mint ചെയ്യാൻ வேண்டுமா என முடிவு செய்கிறது. இரண்டிலும் architectural benefit, security மட்டும் അല്ല: **short-lived credential permission graph observable ஆக்குகிறது**, long-lived keys ஒரே key many purposes-க்கு பயன்படுத்தி graph-നെ hide செய்து, எதையும் recorded ചെയ്യാൻாமல்.

design review-இல் most problems ஐ catch ചെയ്യാൻும் short checklist:

| Check | ஏன் |
|---|---|
| Code, image, environment அல்லது state file-இல் long-lived credential இல்லை | ஒவ்வொரு static secret-உம் attribution இல்லாத permanent grant |
| ஒவ்வொரு workload-ലേക്ക്ம் சொந்த identity, சொந்த permissions உடன் | Shared identity attribution ஐ destroy செய்து blast radius widen செய்கிறது |
| Permissions resource-க்கு scoped, wildcards അല്ല | resource-இல் `*` analysis skip ചെയ്യാൻும் முடிவு |
| Human break-glass path உள்ளது மற்றும் audited | ഇല്ലயெனில், மக்கள் மோசமான workarounds கட்டுகிறார்கள் |
| Withdrawal, key rotate செய்வது അല്ല, workload delete செய்வது | offboarding checklist தேவைப்பட்டால், அது தவறவிடப்படும் |

### கொள்கலன்கள்: அவை എന്ത് வாங்குகின்றன, എന്ത് வாங்கவில்லை

Containerisation packaging story ஆக கற்பிக்கப்படுகிறது. architecture மாற்றும் இரண்டு பண்புகள் narrower மற்றும் மிகவும் பயனுள்ளவை. **Immutability of the artefact.** staging-இல் இயங்கிய விஷயம் production-இல் இயங்கும் விஷயத்துடன் byte-identical, ஏனெனில் அது ஒரே image digest, same commit-இலிருந்து rebuild അല്ല. **Replaceability of the process.** container preserve ചെയ്യാൻ மதிப்புள்ள state எதையும் வைத்திருக்காததால், process ഏത് தருணத்திலும் கொல்லப்படலாம், புதியது ஒன்று start செய்யப்படலாம்.

list-இல் இல்லாததை கவனியுங்கள்: isolation. deliberate, அது അടുത്ത section. Container security boundary അല്ല — containers host kernel பகிர்கின்றன. privileged container, mounted host path, kernel vulnerability separation collapse செய்கிறது. reproducibility மற்றும் density-க்கு containers பயன்படுத்தவும், isolation-க்கு accounts மற்றும் networks பயன்படுத்தவும். compromised workload-നെ contain ചെയ്യാൻ containers-നെ நம்பும் design இரண்டையும் confused செய்துள்ளது.

Supply chain, workload-இன் ஒரு பகுதி. image, base image, language runtime, dependency tree-നെ ஒன்றாக assembled. மூன்று controls assembly trustworthy ஆக்குகின்றன, அனைத்தும் intentions അല്ല, checks: **digest-ஆல் pin, tag അല്ല** — tag repointed ஆகலாம்; digest முடியாது; **scan மற்றும் gate** known vulnerabilities-இல் — fail ചെയ്യാൻும் scan build block செய்தால் மட்டுமே scan பயனுள்ளது; **provenance attestation** — ഏത് pipeline ഏത് commit-இலிருந்து ഈ image built செய்தது என assert செய்யவும்.

review-இல் recurring ஆகும் ഞാൻகு defects: layer-இல் baked secret, layers extractable എൻ്റെபதால், later layer-இல் file delete செய்வது bytes ஐ remove ചെയ്യാൻாது; default ആയി root ആയി இயங்குதல்; floating base tag, environment commit இல்லாமல் மாறுகிறது; per environment rebuild, staging production different artefacts, staging எதையும் prove ചെയ്യാൻாது. ഞാൻகாவது release process-നെ silently ruins — same source, same pipeline, green tests — tested விஷயமும் shipped விஷயமும் யாரும் enumerate ചെയ്യാൻாத வழிகளில் differ. Build once, promote by digest.

Request-serving workload மற்றும் background workload different shapes, deploy differently வேண்டும். Requests many identical processes-ஆல் பதிலளிக்கப்படுகின்றன; work few resumable ones-ஆல் செய்யப்படுகிறது. இரண்டையும் ஒரே shape ആയി deploy செய்வது ஒன்றை wrong ஆக இருக்க வற்புறுத்துகிறது.

[BRANCH: "container security failure-இன் ஒரு യഥാർത്ഥ உதாரணத்தைக் காட்ட முடியுமா?"]
→ மாற்று 2: உதாரணங்கள்

### முக்கியமானது

> **Environment architecture-இன் ஒரு பகுதி, guardrail forgetting சாத்தியமற்ற architectural decision.**

F3.1.3 tenancy பற்றி ഇതിനെக் கூறியது; F3.2.1 region பற்றி. ഈ chapter, இரண்டும் நம்பும் substrate பற்றி: allowlist, role, quota மற்றும் account boundary operational hygiene അല്ല. அவை *design*, document ஐ வாசிக்கும் எவரும் வைத்திருக்கும் போது வடிவத்தைப் பிடித்துக்கொள்ளும் வடிவத்தில் வெளிப்படுத்தப்படுகின்றன.

corollary நேர்மையானது, enterprise security reviewer உங்களை test ചെയ്യാൻும்: **configuration-ஆல் enforce செய்யப்படாத ഏത്வும் memory-ஆல் enforce செய்யப்படுகிறது.** Memory, team size, deadline மற்றும் turnover உடன் degrades ചെയ്യാൻும் control — review-இல் உள்ள ചോദ്യംகள் நீங்கள் இன்னும் அதை நம்பும் இடத்தைக் கண்டறிய வடிவமைக்கப்பட்டுள்ளன.

### ഉപസംഹാരം — Lesson 3-க்கு முன் யோசிக்க

மூன்று ചോദ്യംகள்:

1. landing zone எடுக்கும் ഞാൻகு ഉപസംഹാരംகளைப் பெயரிடுங்கள். எது மிக உயர்ந்த reversal cost?
2. account network segment விட வலுவான isolation primitive ஏன்?
3. containers வாங்கும் இரண்டு பண்புகள் എന്ത്, அவை isolation അല്ല ஏன்?

Lesson 3 — Infrastructure as Code and Resilience — முன்: workload lands ചെയ്യാൻும் substrate உங்களிடம் உள்ளது. அடுத்தது ഈ chapter திறந்து விடும் இரண்டு ചോദ്യംகள் — environment அதன் definition-இலிருந்து reconstruct ചെയ്യാൻ முடியுமா, environment-இன் ஒரு பகுதி இருப்பதை நிறுத்தும்போது அமைப்பு എന്ത് செய்கிறது.

---

## மாற்று 1: உவமை

> **தூண்டுதல்:** "landing zone എൻ്റെறால் உண்மையில் എന്ത്? ഈ சொல் marketing போல் தெரிகிறது."
> **நோக்கம்:** housing-development உவமை மூலம் landing zone விளக்குதல்.
> **காலம்:** ~2 நிமிடம்

இதை இப்படி யோசித்துப் பாருங்கள். landing zone എൻ്റെபது ഏത് வீடும் built ஆகாத முன் தயாரிக்கப்பட்ட site — roads, zoning rules, water மற்றும் power lines, permit process, மேலும் ஒவ்வொரு plot എന്ത് contain செய்யலாம் എൻ്റെபதற்கான rules.

raw land-இல், தயாரிக்கப்பட்ட site-നെ skip செய்து, விரும்பும் இடத்தில் வீடுகள் கட்ட ஒரு developer എൻ്റെறு கற்பனை செய்து பாருங்கள். முதல் வீடு சரி. இரண்டாவது சரி. ஆனால் ஒரு சில வீடுகளுக்குப் பிறகு, ഏത് plot-க்கு water access உள்ளது, fire truck ഏത് road-നെ எடுக்கலாம், ഏത് வீடு sewer-നെ connect ചെയ്യാൻ அனுமதிக்கப்பட்டுள்ளது എൻ്റെறு யாரும் கூற முடியாது. problem தோன்றும் போது — burst pipe, zoning change, new building code — fix, ஒவ்வொரு வீட்டையும் தொடும் project, மேல் ஏதும் முன்பே முடிவு செய்யப்படவில்லை.

அது flat cloud account. environments ஒவ்வொன்றாக accrete, ஒவ்வொரு தருணத்திலும் fastest path, யாரும் ഏത് workload customer database-നെ reach ചെയ്യാൻ முடியும் എൻ്റെறு கூற முடியாத வரை — பதில் "network allows ഏത്வும்", network accretion-ஆல் built.

இப்போது தயாரிக்கப்பட்ட site. roads network. zoning rules guardrails — ஒவ்வொரு account എന്ത് செய்யலாம், அது எதை reach செய்யலாம். utility hookup identity model — ഏത് workload ഏത് credentials பெறுகிறது, அவை scoped எப்படி. permit process review gate — ഏത്வும் checked rules-க்கு எதிராக checked ஆகாமல் lands ஆகாது.

இது architectural decision, operations chore അല്ല എൻ്റെபதை விளக்கும் பகுதி. தயாரிக்கப்பட்ட site-இல், rules **land-இல் written**. approved water line-നെ connect ചെയ്യാൻாமல் வீடு கட்ட முடியாது, infrastructure ஒரே ஒன்றை மட்டும் provide செய்கிறது. rule நினைவில் கொள்ள வேண்டியதில்லை, builder rule follow செய்வார் എൻ്റെறு நம்ப வேண்டியதில்லை — site தானே enforce செய்கிறது. அது guardrail: forgetting சாத்தியமற்றதாக வெளிப்படுத்தப்பட்ட architectural decision.

எனவே "landing zone എൻ്റെறால் എന്ത്?" എൻ്റെபதற்கான பதில் crisp: ഏത് workload-உம் இல்லாத முன்பே எடுக்கப்படும் ഉപസംഹാരംகளின் set — அது ഏത് account-இல் lands ஆகிறது, அது ഏത് network-നെ reach செய்யலாம், அது എൻ്റെனவாக இயங்குகிறது, அது எதை பேசலாம். தாமதமாக செய்யப்பட்டால், ஒவ்வொன்றும் migration. சீக்கிரம் செய்யப்பட்டால், ஒவ்வொன்றும் reviewed செய்யக்പോലുംிய configuration வரி.

---

## மாற்று 2: உதாரணங்கள்

> **தூண்டுதல்:** "container security failure-இன் ஒரு യഥാർത്ഥ உதாரணத்தைக் காட்ட முடியுமா?"
> **நோக்கம்:** production-இல் container மற்றும் supply-chain failures-க்கான உறுதியான உதாரணங்கள்.
> **காலம்:** ~2 நிமிடம்

இங்கு மூன்று container மற்றும் environment failures, மற்றும் ஒவ்வொன்றும் എന്ത് கற்பிக்கிறது.

**உதாரணம் 1: layer-இல் உள்ள secret.** ஒரு payments நிறுவனம் reconciliation service-க்கு container image built செய்தது. Dockerfile service account key-നെ image-க்கு கொண்டு சென்றது, பின்னர் ஒரு later layer-இல் file delete செய்தது. image-നെ pull செய்த ஒரு attacker deleted layer-இலிருந்து key extract ചെയ്യാൻ முடிந்தது — layers extractable, file delete செய்வது bytes ஐ remove ചെയ്യാൻாது. attacker environment-க்கு வெளியே payments A P I-നെ reach ചെയ്യാൻ key பயன்படுத்தினார். ശരിசெய்வது images-இல் secrets வைப்பதை நிறுத்துவது: runtime-இல் inject செய்யவும், `ENV` அல்லது `COPY` secret ஒருபோதும் അല്ല. பாடம்: layer-இல் baked secret, attribution இல்லாத permanent grant.

**உதாரணம் 2: floating tag.** ஒரு content platform service image-നെ base image `latest` tag-க்கு pin செய்தது. ஒரு காலை base image updated ஆனது, platform-இன் rebuilt image new base ஐ pick up செய்தது — vulnerable library உள்ளது. vulnerability இரண்டு வாரங்களுக்குப் பிறகு கண்டறியப்பட்டது, platform-க்கு ഏത് base image உண்மையில் இயங்கியது എൻ്റെபதற்கான record இல்லை, tag commit இல்லாமல் moved എൻ്റെபதால். ശരിசெய்வது base image-നെ digest-ஆல் pin செய்வது, environment commit இல்லாமல் மாற முடியாது. பாடம்: floating tag, environment commit இல்லாமல் மாறுகிறது; `latest` version അല്ല, wish.

**உதாரணம் 3: எதையும் prove ചെയ്യാൻாத rebuild.** ஒரு SaaS நிறுவனத்தின் staging environment எல்லா test-ஐயும் passed செய்தது, production same commit-இலிருந்து rebuilt ஆனது — ஆனால் வேறு pipeline stage-ஆல், slightly different artefact தயாரித்தது. வித்தியாசம் இரண்டு environments-இல் வெவ்வேறாக set செய்யப்பட்ட ஒரு configuration flag, version வெவ்வேறாக resolved ஆன ஒரு dependency. staging ஒரு artefact tested செய்தது; production another run செய்தது. staging tests கண்டறியும் bug production-இல் தோன்றியது, tested விஷயமும் shipped விஷயமும் யாரும் enumerate ചെയ്യാൻாத வழிகளில் differed. ശരിசெய்வது build once, same image promote by digest, staging customer-களுக்கு சேவை ചെയ്യാൻும் exact artefact tests ചെയ്യാൻும். பாடம்: same source, same pipeline, green tests — tested விஷயமும் shipped விஷயமும் silently differ.

மூன்றிலும் உள்ள pattern: failure tool அல்லது bad framework இல்லை. assumed ஆகும் பதிலும் enforced ஆகாத property — delete செய்யப்பட்ட ஆனால் remove செய்யப்படாத secret, commit இல்லாமல் moved tag, rebuild செய்யப்பட்ட ஆனால் promoted ஆகாத artefact. ஒவ்வொன்றும் environment வைத்திராத guardrail.

---

## വിഭാഗംப் புள்ளிகளின் சுருக்கம்

| # | தூண்டுதல் உரை | முதன்மை உரையில் இருப்பிடம் | மாற்று |
|---|---|---|---|
| 1 | "landing zone എൻ്റെறால் உண்மையில் എന്ത്? ഈ சொல் marketing போல் தெரிகிறது." | துவக்கத்திற்குப் பிறகு — "தரையிறங்கு பகுதி: provisioning ஆக பிரிவினை" க்கு முன் | மாற்று 1: உவமை |
| 2 | "container security failure-இன் ஒரு യഥാർത്ഥ உதாரணத்தைக் காட்ட முடியுமா?" | "கொள்கலன்கள்: அவை എന്ത് வாங்குகின்றன, എന്ത് வாங்கவில்லை" க்குப் பிறகு — "முக்கியமானது" க்கு முன் | மாற்று 2: உதாரணங்கள் |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | ஆரம்ப வரைவு — adapted format: MAIN + Analogy + Examples | Arena Agent |
