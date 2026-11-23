---
title: FDE-F3.2.2 — Cloud Landing Zones and Containers — ट्यूटर स्क्रिप्ट (हिन्दी)
lesson_id: FDE-F3.2.2
strand: F3
strand_title: "Enterprise Integration and Architecture"
sequence: 5
language: hi
version: v1.0
status: draft
tutor_style: conversational
source_content: FDE Programme Canon, Strand F3, Unit 7, Lesson 2
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/02_Forward-Deployed-Engineer-Programme/01_Canon/F3-Enterprise-Integration-and-Architecture/F3.2.2_Cloud-Landing-Zones-and-Containers.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-10-29
---

# ट्यूटर स्प्ट — F D E-F3.2.2: cloud landing zones aur containers

> **यह स्प्ट क्या करती है:** F D E Programme, Strand F3, Unit 7, Lesson 2 — cloud landing zones और containers padhati है। Ek-ek विद्यार्थी के साथ बातचीत वाले ट्यूटर के स्वर में। व्याख्या, संबंध और code के examples से यह material को real feel karati है।
>
> **उपयोग:** main script ही primary teaching है। Alternatives branching points पर chalati हैं jab student को कोई alag angle चाहिए। Code examples sabhi languages में English में ही rehte हैं।

---

## मुख्य स्प्ट

### शुरुवात — woh environment jo sab tak pahuch sakta hai

एक team अपना pehla A I service stand up करती है। cloud account एक hackathon से ही open है, और उसमें sab है: demo environment, staging environment, production, एक proof of concept से आया database, और कोई binary scripts chalane के लिए virtual machine.

वह kaam करता है। deploys asaan हैं, क्योंकि कुछ भी separated नहीं है। staging service directly production database तक pahuchti है, jo debugging के लिए convenient है — और isiliye एक test fixture नौ mahino बाद real customer table में जा girta है। batch job उसके environment में stored एक long-lived credential use करती है, jo laptop kho jaane तक theek है। model calls default route से baahar जाती हैं, मतलब वह address cloud provider के networking का property है, किसी decision का नहीं।

यह engineering skill की failure नहीं है। यह environments को ek-ek karke add करने का aam result है, क्योंकि har waqt fastest path flat ही रहा। cost बाद में, और lump में आता है।

pehla, environment को rebuild ya reason नहीं किया जा सकता। कोई भी नहीं bata सकता की कौन से workloads customer database तक pahuch सकते हैं, क्योंकि jawab है "network jo भी allow kare", और network accretion से ban रहा है। doosra, residency obligation में enforcement point नहीं है — flat account में outbound traffic में choke point नहीं है, तो model calls kabhi भी approved regions में approved destinations तक जाते हैं यह assert करने के लिए कोई जगह नहीं है। teesra, har credential permanent है — environment variable में एक key, jise rotate yaad aane तक valid.

remedy re-architecture नहीं है। यह एक **landing zone** है: environment hierarchy, network shape, identity model और egress policy — पहले workload lands से पहले sab define किया हुआ, और sab reviewed configuration के roop में।

[BRANCH: "landing zone kya hai asli mein? yeh term marketing lag rahi hai."]
→ वैकल्पिक 1: analogy

### landing zone: provisioning jaise isolation

landing zone वह pre-provisioned, policy-bound substrate है जिसमें workloads deployed होते हैं। चार decisions, har एक के पास long shadow:

| Decision | Expressed as | Reversal cost |
|---|---|---|
| **Hierarchy** — accounts, subscriptions ya projects को कैसे partition किया jata है | Org structure, policy inheritance | Very high; accounts में workload move करते waqt identities और data paths break होते |
| **Network** — segmentation, ingress, egress | VPCs, subnets, firewalls, NAT, private endpoints | High; live system re-I P-ing एक project है |
| **Identity** — workloads और humans कौन ban कर चलते हैं | Roles, service identities, federation | Medium; drifting identities audited होने तक invisible rehti |
| **Guardrails** — quotas, allowed regions, allowed services | Policy documents, organisation policies | Badalne में low, ignore करने में high |

यह operations curriculum में नहीं, architecture curriculum में क्यों है, इसकी wajah fourth column है। **guardrail एक architectural decision को forgetting possible नहीं होने वाला roop में express करना है.** F3.1.3 में data tenancy के लिए यह bola था; F3.2.1 में region के लिए; यहाँ यह environment की अपनी structure ban गई है।

### hierarchy hi primary isolation primitive hai

instinct networks से isolate करने की है। practice जिसका scale होता है वह accounts से isolate करना है, और उनमें networks का istemal करना है। account boundary provider के control plane से enforced होती है, उसकी अपनी quota और billing lekar आती है, और उसके अंदर workload का कोई misconfiguration उससे cross नहीं कर सकता। network boundary rules से enforced होती है, jo us account में sufficient privilege वाले किसी vyakti कर सकते हैं।

| Boundary | Enforced by | Defeated by |
|---|---|---|
| Account / project | Provider's control plane | दोनों के पास credentials वाले कोई vyakti |
| Network segment | Firewall rules | Wahi account में कोई rule change |
| Container / process | Kernel namespaces | privileged container, ya host |
| Application | Code | Bhool गया check |

यह progression tenancy के लिए dikha हुआ wahi है: configure kare वाले rules से inside से reconfigure नहीं kara जा sakne वाले boundaries तक। almost किसी भी system के लिए minimum viable partition:

| Account | Contains | क्यों separate |
|---|---|---|
| **Production** | Customer-facing workloads और उनकी data | वह blast radius जिसके लिए aap सबसे jaada care करते ho |
| **Non-production** | Staging, development, review environments | यहाँ mistakes expected हैं, इसलिए इसके production में err नहीं करना चाहिए |
| **Shared services** | Registry, logging, identity, network hub | Doosron से reached; sensitive कुछ भी reach नहीं करता |
| **Data / analytics** | Warehouse, exports, read replicas | Read-heavy, credential-rich, frequently weakest link |

चार accounts bureaucracy नहीं है। "a bug in staging corrupted customer data" headline banne ya footnote banne के बीच का farak है।

### egress woh enforcement point hai jise residency chahiye

Default-deny egress, destinations की explicit allowlist के साथ, तीनों kaam एक साथ करता है। यह residency enforce करता है — approved regions में ही providers reachable होते हैं। यह exfiltration resist करता है — compromised workload kabhi भी data अपनी marzi की जगह नहीं bhej सकता। और यह cost और dependency visible banata है — वह sab jo system baat-cheet करता है enumerated होता है, क्योंकि list किया जाना padna.

teena surprise वाला है। egress allowlist, practice में, एक system के external dependencies का एक complete list है — और jyadatar teams pehli baar इसके लिए koshish करते हैं तो वह do-teen dependencies kho देते हैं jo unko bhool chuke the.

> **Allowlist aap एक known design पर impose kare वाली restriction नहीं है। यह वह mechanism है जिससे aap pata करते हैं की design असली में क्या है.**

isiliye यह firewall task नहीं, architecture review artefact है। एक requested egress list को review करना system के true dependency graph को review करना है।

Quotas blast radius teesre dimension में है। एक runaway loop, एक retry storm, ya एक hot loop में model call shaam तक mahine का budget khatm कर सकता है। controls boring और effective हैं: per-account budget alerts के साथ automatic brake, notification नहीं; request-rate limits per tenant और per credential; और per environment quotas, taki development spike production capacity khatm na कर de. jo system के पास spending ceiling नहीं है, उसका failure mode unbounded है।

### identity perimeter hai

flat-account hook में चार workloads environment variables में long-lived keys share कर रहे the. us arrangement की har property उससे जैसे dikh रही है use से बड़ी है। key expire नहीं करता। key attributed नहीं होता — logs में key dikhta है, workload नहीं, तो "कौन किया यह" का कोई jawab नहीं है। key copyable है। key boundaries cross करता है — एक low-value workload से leak हुआ एक key high-value resources तक pahuch सकता है। और offboarding पर कोई natural expiry नहीं है — deleted service का credential valid rehta है।

Workload identity shared secret को replace करता है, एक credential से, jo platform workload को issues करता है, usi पर scoped, automatically expiring, और usi workload के roop में verifiable. mechanism provider-se-provider differ करता है; principle नहीं:

> **Workload को भी bolna चाहिए की वह क्या है, na की वह क्या janta है.**

enterprise A I systems में do short-lived exchanges recur करते हैं, और दोनों static secret को negotiation से replace करते हैं। **Federated deploy identity:** CI system के पास कोई cloud credential नहीं है; वह अपनी ही identity का assert करता हुआ signed token pesh करता है, cloud specific repository और branch के लिए us issuer को trust करता है, और short-lived session issues करता है। **Credential brokering:** एक workload एक provider को call करना चाहता है; उसके पास provider key rakhne से bach कर, वह अपनी ही identity से broker पर authenticate करता है, jo decide करता है की scoped, short-lived credential mint karega ya नहीं। दोनों में architectural benefit सिर्फ़ security नहीं है — short-lived credential permission graph को observable banata है, क्योंकि long-lived keys many purposes serve karke graph को chhupate हैं, और कुछ नहीं record करते।

एक short checklist आपके design review में jaada problem pakad लेगा:

| Check | क्यों |
|---|---|
| Code, image, environment ya state file में कोई long-lived credential नहीं | Har static secret एक permanent grant है with no attribution |
| Har workload के अपनी identity है, उसकी अपनी permissions हैं | Shared identity attribution खत्म करता है और blast radius badhata है |
| Permissions resources पर scoped हैं, wildcards नहीं | resource पर `*` analysis skip का decision है |
| एक human break-glass path है और audited है | इसके बिना log आपसे alag tarike से workarounds build करेंगे jo बड़ी cheez हैं |
| Withdrawal workload delete करना है, key rotate नहीं | अगर offboarding के लिए checklist चाहिए, तो वह chot jayega |

### containers: woh kya lete hain aur woh kya nahi

containerisation को aksar packaging story के roop में padhaya jata है। do properties जिससे architecture change होता है, वह ज़्यादा narrow और useful हैं। **Immutability of the artefact** — वह cheez jo staging में chali, wohi byte-identical production में chali, क्योंकि वह same image digest है, na की same commit से rebuild. **Replaceability of the process** — क्योंकि container में state का कोई anupmaan नहीं है jise preserve करना चाहिए, process kabhi भी kill कर के एक new start किया जा सकता है।

Note करें list में क्या *नहीं* है: isolation. यह deliberate है। एक container security boundary नहीं है — containers एक ही host kernel share करते हैं। एक privileged container, mounted host path, ya एक kernel vulnerability separation collapse कर देता है। containers से reproducibility और density के लिए istemal करें, और isolation के लिए accounts और networks. एक design jo containers को compromised workload contain करने के लिए rely करता है, वह do no confused कर रहा है।

supply chain workload का hissa है। एक image assembled होता है एक base image, एक language runtime, और एक dependency tree से। तीनों controls assembly trustworthy banate हैं, और sabhi checks हैं intentions नहीं: **pin by digest, not tag** — tag repointed ho सकता है, digest नहीं; **scan और gate on known vulnerabilities** — scan useful tab तक है jab failing scan build block kare; और **provenance attestation** — assert करें की यह image कौन से pipeline ne कौन से commit से बनाया।

review में jo चार defects recur होते हैं: **a secret baked into a layer**, जहाँ later layer में file delete करने से bytes खत्म नहीं होते; **running as root by default**; **a floating base tag**, जहाँ environment changes without a commit; और **rebuilding per environment**, जहाँ staging और production different artefacts हैं, तो staging किसी cheez को prove नहीं करता। chautha wahi है jo quietly release process ruin करता है — build once, promote by digest.

एक decision architectural है, operational नहीं: एक request-serving workload और एक background workload alag shapes हैं और differently deployed होना चाहिए। requests का jawab many identical processes देते हैं; work few resumable ones करते हैं। दोनों को एक shape में deploy करना unme से एक को wrong bana देता है।

[BRANCH: "containers ko isolation ke roop mein treat karta hoon."]
→ वैकल्पिक 1: analogy

### woh jo important hai

> **cloud — yahin वह जगह है जहाँ aap अपने chizein को launch करते ho. landing zone उनका planning करता है.**

is chapter में baki sab us sentence के around का structure है। hierarchy — वह boundary jo account से alag identify करती है — और यह आपके लिए, बहुत kaafi, doosre companies के लिए, kaafi, आपके लिए। और किसी भी audit में carry करने layak corollary है: landing zone establish होने पर, suhana sawaal "code सही है" नहीं rehta, और "landing zone के aas पास jaane वाला credential कौन pakadta है" ban jata है।

### closing — unit 8 se pehle kya sochna hai

चार sawaal:

1. landing zone के चार decisions का naam batao. कौन si सबसे important थी?
2. hierarchy primary isolation primitive है — क्या मतलब है?
3. containers reproducibility और replaceability लेते हैं, isolation नहीं। क्या मतलब है?

unit 8 — infrastructure-as-code और resilience — से पहले: आपके पास अब pata है landing zone क्या है, hierarchy एक isolation primitive है, और containers क्या लेते हैं। agla यह है की aap environment को recoverable banate हैं — restore और reconstruction drills.

---

## वैकल्पिक 1: analogy

> **trigger:** "landing zone क्या है असली में? यह term marketing lag रही है."
> **purpose:** housing-development analogy से landing zone का concept samjhana.
> **duration:** ~2 min

ise is तरह sochiye. एक housing development में — buildings और plots होते हैं। plots boundaries हैं, buildings उनमें बनती हैं, और roads connections हैं। यहाँ आपके workloads buildings हैं, accounts/subscriptions plots हैं, और network segments roads हैं।

landing zone एक housing development की तरह है — यह पहले से planned है, roads already laid हैं, zones already designated हैं, और aap बिना planning के कुछ भी alag नहीं bana सकते। buildings आपके workloads हैं — वह internal और external kaam करती हैं — और buildings आपके workloads को — environment में launch करती हैं।

अब sochtein हैं की landing zone एक housing development में क्या है। aap एक plot में sab rehte हैं ya kai plots में? plot boundary आपके plot के अंदर misconfiguration से cross नहीं ho सकता — वह बाहर के rules से enforced है।

egress allowlist एक residential area की तरह है — सिर्फ़ approved roads से baahar जा सकते ho. default route एक ghar के darwaaje की तरह है जहाँ से कोई भी baahar जा सकता है — jo एक kadam बड़ा suraksha risk है।

एक dusri analogy में, sochtein हैं: aap अपने buildings को neighbourhood में deploy करते ho. यह buildings आपके workloads हैं — वह internal और external kaam करती हैं — और buildings आपके workloads को — environment में launch करता है।

containers एक building की तरह हैं — वह आपके लिए reproducibility और replaceability लेते हैं। containers एक isolation primitive नहीं हैं — वह आपके लिए reproducibility और replaceability लेते हैं। यह आपके chizein को — environment में launch करता है।

---

## वैकल्पिक 2: examples

> **trigger:** "containers को isolation के roop में treat करता hoon."
> **purpose:** production systems में containers के concrete examples और उनके failure modes.
> **duration:** ~2 min

यहाँ containers के तीन real examples हैं, और har एक क्या sikhata है।

**example 1: secret-in-layer.** एक image के एक layer में secret bake होता है। log में file एक later layer से delete कर दिया जाता है — लेकिन bytes abhi भी हैं, क्योंकि image layers stacked होते हैं। यह leaked secret abhi भी base image के same deployment में rehta है।

**example 2: floating-tag.** base image पर `latest` tag है। deploy के time वह image एक month puraani है, क्योंकि tag float करता रहा। commit एक new image banati है, लेकिन tag repoint नहीं हुआ। aap अपने staging के tested build को production में नहीं le जा रहे ho.

**example 3: rebuild-that-proved-nothing.** aap staging और production alag alag images rebuild करते ho, kabhi same commit से। staging test karke production में deploy करते ho — लेकिन वह same bytes नहीं हैं। staging किसी cheez को prove नहीं करता।

teenon में pattern: containers एक isolation primitive नहीं हैं — वह आपके लिए reproducibility और replaceability लेते हैं। यह आपके chizein को — environment में launch करता है — आपके company के बहुत kaafi satisfied nawaabi quality के साथ।

---

## branching points का सारांश

| # | trigger text | main script में location | alternative |
|---|---|---|---|
| 1 | "landing zone क्या है असली में? यह term marketing lag रही है." | "landing zone: provisioning जैसे isolation" section के बाद | alt 1: analogy |
| 2 | "containers को isolation के roop में treat करता hoon." | containers section के बाद — "वह jo important है" से पहले | alt 2: examples |

---

## संस्करण इतिहास

| संस्करण | तारीख़ | परिवर्तन | लेखक |
|---|---|---|---|
| v1.0 | 2026-10-29 | पहली draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
