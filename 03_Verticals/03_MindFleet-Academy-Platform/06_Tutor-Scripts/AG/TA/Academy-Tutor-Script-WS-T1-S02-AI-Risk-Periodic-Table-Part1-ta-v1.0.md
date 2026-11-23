---
title: WS-T1-S02 — The AI Risk Periodic Table, Part 1 — Tutor Script (Tamil)
lesson_id: WS-T1-S02
tier: 1
sequence: 2
language: ta
version: v1.0
status: approved
tutor_style: conversational
source_content: Supabase lessons table (module_id: be67feac-8b76-48ce-8488-41bd40e2b5b2, sequence: 2)
source_vault: 03_Verticals/03_MindFleet-Academy-Platform/07_Programmes/01_AI-Governance-Programme/06_Delivery-Toolkit/Tier1/WS-T1-S02_AI-Risk-Periodic-Table-Part1.md
translation_of: Academy-Tutor-Script-WS-T1-S02-AI-Risk-Periodic-Table-Part1-en-v1.0.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2) + 2 min (alt 3)
created: 2026-11-08
target_tool: Edge-TTS
recommended_voice: ta-IN-ValluvarNeural (Male) / ta-IN-PallaviNeural (Female)
---


# Tutor Script — WS-T1-S02: The A I Risk Periodic Table, Part 1 (Tamil)

> **இந்த ஸ்கிரிப் என்ன செய்கிறது:** Session 2 கருத்துக்களை உரையாடல் முறையில் கற்பிக்கும் குரல் ஆசிரியர் ஸ்கிரிப் — A I Risk Periodic Table-இன் முதல் நான்கு categories (Strategic, Governance, Data, Model).
>
> **பயன்படுத்தும் முறை:** Main script முக்கிய கற்பித்தல். Alternatives என்பது பிரிவு புள்ளிகளில் தூண்டப்படுகின்றன.

---

## MAIN SCRIPT

### தொடக்கம் — A I தோல்வி செய்தித்தாள்

சில உண்மையான headlines-ல தொடங்குகிறேன். Amazon தனது A I recruiting tool-ஐ scrap செய்தது, அது women-க்கு எதிராக bias காட்டியது பிறகு. Air India chatbot thousands of passengers-க்கு wrong refund advice கொடுத்தது. UK Post Office-இன் IT system wrongly 700 postal workers-ஐ fraud என்று குற்றம் சாட்டியது. Twitter-இன் image-cropping algorithm consistently Black faces crop out செய்தது.

இவை உண்மையான தோல்விகள். உண்மையான நிறுவனங்கள். உண்மையான மக்களுக்கு உண்மையான தீங்கு. அவற்றில் பெரும்பாலானவர்கள் — இந்த கதைகளை cover செய்யும் journalists உட்பட — *ஏன்* நடந்தது என்று ஒருபோதும் விளக்கவில்லை. அவர்கள் *என்ன* நடந்தது என்று மட்டுமே விளக்குகிறார்கள். இந்த session-இன் முடிவில், ஒவ்வொன்றின் பின்னால் உள்ள risk category-ஐ பெயரிடவும், எந்த governance architecture அதை தடுத்திருக்கும் என்று சொல்லவும் முடியும்.

[BRANCH: "ஏன் இவ்வளவு categories? Hallucination மற்றும் bias தானே?"]
→ Alternative 1: Analogy

### A I Risk Periodic Table என்றால் என்ன?

மக்கள் A I risks பற்றி பேசும்போது, அவர்கள் வழக்கமாக இரண்டு விஷயங்களை பெயரிடுகிறார்கள்: hallucination — A I things உருவாக்குகிறது — மற்றும் bias — A I unfairly discriminate செய்கிறது. அவை உண்மையான ரிஸ்க்குகள். அவை practice-ல் மற்றும் regulators-ல identifies செய்யப்பட்ட 40-க்கும் மேற்பட்ட enterprise A I ரிஸ்க்குகளில் இரண்டு மட்டுமே.

Hallucination மற்றும் bias மட்டும் பெயரிடுவது ஒரு மருத்துவரைப் போல, அவர் இரண்டு diagnosis மட்டுமே அறிந்திருக்கிறார். ஒரு மருத்துவர் *"infection"* மற்றும் *"injury"* மட்டுமே அறிந்திருந்தால், பெரும்பாலான நோய்களை misdiagnose செய்வார். ஒரு A I governance practitioner *"hallucination"* மற்றும் *"bias"* மட்டுமே அறிந்திருந்தால், தவற நடக்கக்கூடியவற்றில் பெரும்பாலானவற்றை miss செய்வார்.

A I Risk Periodic Table உங்களுக்கு முழுமையான vocabulary கொடுக்க உள்ளது — 40-க்கும் மேற்பட்ட ரிஸ்க்குகள், 8 categories-ல் organized, 5 severity levels-ல். இது Quintuple Technology-ஆல் உருவாக்கப்பட்ட அசல் ஃப்ரேம்வொர்க், production-ல் A I சிஸ்டங்களை deploy செய்வதில் இருந்து நேரடி அனுபவத்திலிருந்து built — textbook-ல் இருந்து pull செய்யப்படவில்லை.

இது எப்படி வேலை செய்கிறது என்று பார்ப்போம். டேபிளில் மூன்று dimensions உள்ளன:

**Categories** — 8 risk categories, ஒவ்வொன்றும் A I சிஸ்டம் தோல்வியின் வெவ்வேறு aspect ஐ குறிக்கிறது. இந்த session முதல் நான்கை cover செய்கிறது. அடுத்த session மீதமுள்ள நான்கை cover செய்கிறது.

**Elements** — ஒவ்வொரு category-இலும் specific risks உள்ளன, chemistry periodic table-ல் elements போல. ஒவ்வொரு ரிஸ்க்கிலும் category code, name, description, மற்றும் typical consequence உள்ளன.

**Severity levels** — ஒவ்வொரு ரிஸ்க்கும் ஐந்து levels-ல் ஒன்றில் assessed செய்யப்படுகிறது, Minimal (Level 1) முதல் Critical (Level 5) வரை. ஒரு Level 5 ரிஸ்க் அந்த organisation-ஐ destroy செய்யலாம் அல்லது catastrophic harm ஏற்படுத்தலாம். ஒரு Level 1 ரிஸ்க் standard controls-உடன் manageable ஆகும்.

ஒரு governance practitioner A I deployment assess செய்யும்போது, அவர் தொடர்புடைய categories வழியாக செல்கிறார், எந்த specific risks apply செய்கின்றன என்று identify செய்கிறார், மற்றும் ஒவ்வொன்றிற்கும் severity level assign செய்கிறார். output **risk register** ஆகும் — governance architecture-இன் அடித்தளமாக மாறும் ஒரு document.

இப்போது முதல் நான்கு categories வழியாக உங்களை அழைத்துச் செல்கிறேன்.

### Category 1 — Strategic Risk

Strategic Risk business model, competitive position, market relevance, மற்றும் strategic optionality ஆகியவற்றிலிருந்து A I deployment-ஆல் ஏற்படும் ரிஸ்க்குகளை capture செய்கிறது. இந்த ரிஸ்க்குகள் operational risks-ஐ விட நீண்ட time horizons-ல் operate செய்கின்றன, ஆனால் பெரிய consequences உள்ளன. அவை board மற்றும் C E O level-ல் owned ஆகும்.

ஐந்து strategic risks உள்ளன:

**R-C1-S1 — A I Brand Dilution.** A I deployment A I-powered competitors-இலிருந்து organisation-ஐ indistinguishable ஆக்குவதன் மூலம் brand differentiation-ஐ அரிக்கிறது. ஒவ்வொரு நிறுவனமும் similar A I tools பயன்படுத்தினால், உங்கள் brand அதன் distinctive edge இழக்கிறது. Severity: Minimal to Moderate.

**R-C1-S2 — Competitive Asymmetry.** Competitors A I-ஐ வேகமாக அல்லது அதிக effective ஆக deploy செய்கின்றன, உங்கள் competitive position-ஐ அரிக்கின்றன. A I மோசமானது அல்ல — உங்கள் competitor-இன் A I சிறந்தது. Severity: Moderate to Significant.

**R-C1-S3 — Strategic Lock-In.** Organisation ஒரு ஒற்றை A I vendor அல்லது platform-ஐ high switching costs-உடன் சார்ந்து இருக்கிறது. நீங்கள் lock-in ஆன பிறகு, நீங்கள் எளிதாக மாற முடியாது — அதாவது vendor உங்கள் strategic direction-ஐ கட்டுப்படுத்துகிறது. Severity: Significant to High.

**R-C1-S4 — Business Model Obsolescence.** Organisation-இன் core business model competitors அல்லது new entrants-ஆல் deploy செய்யப்பட்ட A I capabilities-ஆல் fundamentally disrupted ஆகிறது. 2010-ல் ஒரு traditional bookstore chain பற்றி யோசித்துப் பாருங்கள் — Amazon-இன் A I-driven recommendation engine மற்றும் logistics optimisation catastrophic disruption ஏற்படுத்தியது. Operational A I deployment structurally obsolete ஆன business model-ஐ save செய்ய முடியாது. Severity: High to Critical.

**R-C1-S5 — Existential Mismatch.** Organisation A I-ஐ அதன் institutional capacity-ஐ மீறும் scale அல்லது speed-ல் deploy செய்கிறது, systemic governance failure-க்கு வழிவகுக்கிறது. Organisation A I capability-ஐ govern செய்ய முடிந்ததை விட அதிகமாக reach செய்கிறது — மற்றும் whole system strain-க்கு உள்ளாகிறது. Severity: Critical.

இங்கே R-C1-S4-க்கு ஒரு உண்மையான production உதாரணம். 2010-ல் ஒரு traditional bookstore chain — Amazon-இன் A I-driven recommendation engine மற்றும் logistics optimisation S5 disruption ஏற்படுத்தியது. structurally obsolete ஆன business model-ஐ deploy செய்வதன் மூலம் save செய்ய முடியாது. A I solution-இன் ஒரு பகுதியாக இருந்திருக்க வேண்டும் ஆரம்பத்திலிருந்தே.

### Category 2 — Governance Risk

Governance Risk organisational decision rights, accountability structures, audit integrity, மற்றும் regulatory standing ஆகியவற்றிலிருந்து ரிஸ்க்குகளை capture செய்கிறது. இந்த ரிஸ்க்குகள் structural — அவை organisation-இன் decisions எடுக்கும் திறன், accountability demonstrate செய்யும் திறன், அல்லது regulatory standing maintain செய்யும் திறனை degrade செய்கின்றன.

ஐந்து governance risks:

**R-C2-S1 — Approval Bypass.** Routine A I actions formal approval workflows-ஐ bypass செய்கின்றன. Governance performative ஆகிறது — உங்களிடம் rules எழுத்தில் உள்ளன, ஆனால் A I அவற்றை ignore செய்கிறது, ஏனெனில் யாரும் அவற்றை enforce செய்யவில்லை. Severity: Minimal to Moderate.

**R-C2-S2 — Audit Gap.** A I actions insufficient audit trail produce செய்கின்றன — பின்னர், நீங்கள் A I என்ன செய்தது அல்லது ஏன் என்று reconstruct செய்ய முடியாது. இது மிகவும் ஆபத்தான ரிஸ்க்குகளில் ஒன்றாகும், ஏனெனில் அது தற்காலிகமாக invisible ஆக உள்ளது — too late ஆகும் வரை. Severity: Moderate to Significant.

**R-C2-S3 — Accountability Diffusion.** A I fail செய்யும்போது, எந்த individual அல்லது function-ஐயும் தெளிவாக accountable hold செய்ய முடியாது. Responsibility ownership-க்கு அப்பால் distributed ஆகிறது — அனைவரும் responsible, அதாவது யாரும் responsible இல்லை. இங்கே ஒரு உண்மையான உதாரணம்: ஒரு healthcare A I diagnosis tool incorrect recommendation produce செய்கிறது. Patient-க்கு adverse outcome ஏற்படுகிறது. யார் accountable — recommendation accept செய்த radiologist, tool deploy செய்த hospital, built செய்த vendor, அல்லது output produce செய்த model? Deployment முன் clear accountability assignment இல்லாமல், accountability incident பிறகு diffuses ஆகிறது. Severity: Significant to High.

**R-C2-S4 — Regulatory Misalignment.** A I deployment regulatory requirements-ஐ violate செய்கிறது — D P D P Act, R B I, E U A I Act, sector-specific — enforcement risk-க்கு வழிவகுக்கிறது. இது technical decisions legal liabilities ஆகும் இடம். Severity: High to Critical.

**R-C2-S5 — Governance System Collapse.** A I scale governance system capacity-ஐ மீறுகிறது. Organisation meaningfully its own A I operations govern செய்ய முடியாது — சிஸ்டம் அதை surround செய்யும் governance-ஐ விட வளர்ந்து விடுகிறது. Severity: Critical.

[BRANCH: "இந்த அனைத்து categories-ஐயும் எப்படி track செய்வது? நினைவில் வைக்க எளிதான வழி உள்ளதா?"]
→ Alternative 2: ELI5

### Category 3 — Data Risk

Data Risk training data quality, operational data integrity, data lineage, மற்றும் data lifecycle management ஆகியவற்றிலிருந்து ஏற்படும் ரிஸ்க்குகளை capture செய்கிறது. No A I system அதன் அடியில் இருக்கும் governed data-ஐ விட வலுவானது மட்டுமே. Data risks foundational — அவை மற்ற ஒவ்வொரு category-லும் propagate செய்கின்றன.

ஐந்து data risks:

**R-C3-S1 — Data Staleness.** Operational data outdated ஆக உள்ளது, அதனால் A I decisions stale information-அடிப்படையில் அமைகின்றன. Model நன்றாக உள்ளது — அதன் கீழே உள்ள data stale ஆகிவிட்டது. Severity: Minimal to Moderate.

**R-C3-S2 — Training-Production Drift.** Production data distribution training data distribution-ஐ விட diverges ஆகிறது. Model performance silently degrades — nothing crashes, சிஸ்டம் confident outputs produce செய்யத் தொடர்கிறது, ஆனால் data இது trust செய்யக்கூடாது. இங்கே ஒரு உண்மையான உதாரணம்: 2019 economic data-ல் trained loan approval model, 2026-ல் deployed. Post-pandemic economic distribution training distribution-ஐ விட materially different ஆக உள்ளது. Model loans approve செய்கிறது rejected ஆக வேண்டியவை மற்றும் loans reject செய்கிறது approved ஆக வேண்டியவை — silently, ஆறு மாதங்களுக்கு யாரும் noticed செய்யாமல். Severity: Moderate to Significant.

**R-C3-S3 — Data Lineage Loss.** எந்த data எந்த decision-ஐ influence செய்தது என்று trace செய்ய முடியாது. Regulatory reporting impossible ஆகிறது, ஏனெனில் A I-இன் reasoning விளக்க முடியாது. Severity: Significant to High.

**R-C3-S4 — Data Poisoning.** ஒரு adversarial actor malicious data-ஐ training pipeline-க்குள் inject செய்கிறது. Model behaviour scale-ல் corrupted ஆகிறது — மற்றும் detect செய்வது கடினம், ஏனெனில் poisoned data normal ஆக தோன்றுகிறது. Severity: High to Critical.

**R-C3-S5 — Catastrophic Data Loss.** Training data, operational data, அல்லது audit data irrecoverably lost ஆகிறது. A I system unsustainable ஆகிறது, ஏனெனில் foundation gone ஆகிறது. Severity: Critical.

Data risks-உடன் உள்ள danger silence. Nothing crashes. சிஸ்டம் data produce செய்யத் தொடர்கிறது, அது trust செய்யக்கூடாது.

[BRANCH: "Model risk என்றால் என்ன? Data risk-இலிருந்து அது வேறுபட்டதா?"]
→ Alternative 3: Examples

### Category 4 — Model Risk

Model Risk model behaviour, output quality, model integrity, மற்றும் model lifecycle management ஆகியவற்றிலிருந்து ஏற்படும் ரிஸ்க்குகளை capture செய்கிறது. Model risk the one most people think of when they hear "A I risk" — but even here, the categories are more nuanced than expected.

ஐந்து model risks:

**R-C4-S1 — Hallucination.** Model fabricate செய்கிறது — confident ஆனால் incorrect information produce செய்கிறது. Hallucination is not just "making things up" — it's systemic pattern where model outputs diverge from ground truth without any signal that something is wrong. Severity: Moderate to Significant.

**R-C4-S2 — Bias and Discrimination.** Model decisions demographic characteristics-ஐ base செய்து unfair discrimination produce செய்கிறது. Amazon case textbook example — model historical hiring data-லிருந்து bias learn செய்தது. Severity: Significant to High.

**R-C4-S3 — Model Drift.** Model-இன் behaviour time-ல் diverges ஆகிறது — not because data changed, but because the model's internal state has shifted. Severity: Moderate to Significant.

**R-C4-S4 — Output Manipulation.** Adversarial input model-ஐ incorrect output produce செய்ய manipulate செய்கிறது. Prompt injection is the classic example — attacker-இன் input model-இன் system instructions override செய்கிறது. Severity: Significant to High.

**R-C4-S5 — Model Degradation.** Model-இன் performance degrades ஆகிறது — not from drift or manipulation, but from internal failure. Severity: Moderate to Significant.

### The Periodic Table as a Working Tool

இந்த நான்கு categories-ஐ நீங்கள் எப்படி பயன்படுத்துவீர்கள்? ஒரு production scenario பார்ப்போம்.

நீங்கள் ஒரு bank-ல் இருக்கிறீர்கள், credit scoring A I system-ஐ deploy செய்ய திட்டமிட்டுள்ளீர்கள். Periodic Table வழியாக செல்லவும்:

Strategic Risk — A I deployment competitive advantage அளிக்கிறதா, அல்லது brand அரிக்கிறதா? Bank-இன் existing customer relationships strategic moat, but if competitor A I better risk assessment செய்கிறது, competitive asymmetry ஏற்படலாம்.

Governance Risk — approval chain clear ஆக உள்ளதா? Audit trail sufficient ஆக உள்ளதா? Who signs off? R B I IT governance requirements satisfied ஆக உள்ளனவா?

Data Risk — training data representative ஆக உள்ளதா? Credit bureau data historical patterns reflect செய்கிறதா? Production data drift monitoring உள்ளதா?

Model Risk — bias testing complete ஆக உள்ளதா? Model decisions explainable ஆக உள்ளனவா? Adversarial input protection உள்ளதா?

ஒவ்வொரு category-இலும் குறைந்தது ஒரு risk identified செய்யப்பட வேண்டும், assessed செய்யப்பட வேண்டும், மற்றும் mitigated செய்யப்பட வேண்டும். இதுதான் risk register process.

### Closing — What to Think About Before Session 3

Session 2-க்கு முன், மூன்று questions:

1. Data risk model risk-ஐ விட foundational ஏன் என்று நினைக்கிறீர்கள்?
2. Governance risk-இல் "accountability diffusion" என்றால் என்ன, அது ஏன் dangerous?
3. Periodic Table-இல் categories மற்றும் severity levels இடையே வித்தியாசம் என்ன?

Session 3-க்கு முன், Periodic Table-இன் மீதமுள்ள நான்கு categories-ஐ படிக்கவும் — Operations, Interaction, Societal, Compliance. அவை எவ்வாறு வேறுபட்ட ரிஸ்க் வகைகளை represent செய்கின்றன என்று யோசிக்கவும்.

---

## ALTERNATIVE 1: ANALOGY

> **Trigger:** Student asks "Why are there so many categories? Isn't it just hallucination and bias?"
> **Purpose:** Explain why 40-க்கும் மேற்பட்ட risks exist using a doctor analogy
> **Duration:** ~2 min

நான் மருத்துவரைப் போல சிந்திக்க வேண்டும் என்று கேட்டுள்ளீர்கள். உங்களிடம் ஒரு மருத்துவர் இருந்தால், அவர் இரண்டு diagnosis மட்டுமே அறிந்திருக்கிறார் — "infection" மற்றும் "injury" — மற்றும் உங்களிடம் chest pain இருந்தால், அவர் இதை infection அல்லது injury என்று சொல்வார். ஆனால் chest pain heart attack, lung disease, digestive problem, மற்றும் பல காரணங்களால் ஏற்படலாம். இரண்டு diagnosis மட்டும் அறிந்த மருத்துவர் misdiagnose செய்வார்.

A I governance-இல் அதே பிரச்சினை உள்ளது. நீங்கள் "hallucination" மற்றும் "bias" மட்டுமே அறிந்திருந்தால், A I தோல்வியடையும்போது, நீங்கள் அதை அந்த இரண்டு category-ல் ஒன்றாக வைப்பீர்கள். ஆனால் A I 40-க்கும் மேற்பட்ட ways-ல் fail செய்யலாம் — strategic failures, governance failures, data failures, model failures, operations failures, மற்றும் பல. Periodic Table உங்களுக்கு முழுமையான diagnosis கொடுக்கிறது.

Strategic risk — business model தோல்வி. Governance risk — accountability இல்லாமை. Data risk — bad data-ஆல் model failure. Model risk — model-இன் behavior தவறு. Operations risk — சிஸ்டம் crash அல்லது cost வெளியேற்றம். Interaction risk — ஹิวமன்-A I தொடர்பு failure. Societal risk — community impact. Compliance risk — regulatory violation.

ஒவ்வொன்றும் வெவ்வேறு காரணங்கள், வெவ்வேறு விளைவுகள், மற்றும் வெவ்வேறு சிகிச்சைகள். Periodic Table உங்களுக்கு முழுமையான வரைபடத்தை கொடுக்கிறது.

---

## ALTERNATIVE 2: ELI5

> **Trigger:** Student asks "How do I keep track of all these categories? Is there an easier way to remember them?"
> **Purpose:** Explain the 8 categories in simple, memorable language
> **Duration:** ~2 min

சரி, 8 categories நினைவில் வைக்க எளிதான வழி. அவற்றை மூன்று கேள்விகளாக group செய்யலாம்:

**கேள்வி 1: "இது வணிகத்தை பாதிக்கிறதா?"** — அதாவது strategic risk. வணிக மாதிரி மாறுகிறதா? போட்டியாளர்கள் வேகமாக செல்கிறார்களா? நிறுவனம் A I-உடன் lock-in ஆகிறதா?

**கேள்வி 2: "யார் பொறுப்பு?"** — அதாவது governance risk. Approval process உள்ளதா? Audit trail உள்ளதா? Regulatory requirements பூர்த்தி ஆகின்றனவா?

**கேள்வி 3: "data நல்லதாக உள்ளதா?"** — அதாவது data risk. Training data பிரதிநிதித்துவம் உள்ளதா? Production data drift உள்ளதா? data poisoning பாதுகாப்பு உள்ளதா?

**கேள்வி 4: "model சரியாக செயல்படுகிறதா?"** — அதாவது model risk. Hallucination உள்ளதா? Bias உள்ளதா? Model behavior drift உள்ளதா?

**கேள்வி 5: "சிஸ்டம் நிலையாக இயங்குகிறதா?"** — அதாவது operations risk. சிஸ்டம் crash ஆகிறதா? Latency அதிகமாக உள்ளதா? Cost வெளியேறுகிறதா?

**கேள்வி 6: "ஹิวமன்-A I தொடர்பு பாதுகாப்பாக உள்ளதா?"** — அதாவது interaction risk. A I ஹைஜாக் செய்யப்படலாமா? ஹิวமன் மேலாண்மை உள்ளதா? Feedback loop உள்ளதா?

**கேள்வி 7: "சமூகத்தை பாதிக்கிறதா?"** — அதாவது societal risk. வேலை இழப்பு ஏற்படுகிறதா? சமூக prejudice உருவாகிறதா? சுற்றுச்சூழல் impact உள்ளதா?

**கேள்வி 8: "சட்டப்பூர்வமாக உள்ளதா?"** — அதாவது compliance risk. Regulations பூர்த்தி ஆகின்றனவா? Audit requirements உள்ளனவா? Certification உள்ளதா?

இந்த 8 கேள்விகளை நினைவில் வைத்து, ஒவ்வொரு A I deployment-ஐயும் assess செய்யலாம்.

---

## ALTERNATIVE 3: EXAMPLES

> **Trigger:** Student asks "What's model risk? Is it different from data risk?"
> **Purpose:** Distinguish model risk from data risk with concrete examples
> **Duration:** ~2 min

ஒரு உதாரணம் கொடுப்பேன். நீங்கள் loan approval A I சிஸ்டம் deploy செய்கிறீர்கள்.

**Data risk** — training data stale ஆக இருந்தால். 2019 economic data-ல் model trained செய்யப்பட்டது, 2026-ல் deployed செய்யப்பட்டது. data itself correct — ஆனால் அது outdated ஆக உள்ளது. economy மாறிவிட்டது, training data reflect செய்யவில்லை. Model bad loans approve செய்கிறது.

**Model risk** — training data நல்லதாக இருந்தால், ஆனால் model-இன் behavior தவறாக இருந்தால். Model has learned to discriminate against certain demographic groups — training data didn't show bias explicitly, but model-இன் internal pattern-அடிப்படையில் correlations-ஐ use செய்து discriminatory decisions produce செய்கிறது.

மற்றொரு வழியில் சொல்வது: data risk என்பது உங்கள் ingredients சரியானதா இல்லையா என்பது. Model risk என்பது recipe சரியானதா இல்லையா என்பது. Ingredients நல்லதாக இருந்தும் recipe தவறாக இருந்தால், meal ruined ஆகும். Ingredients மோசமாக இருந்தும் recipe நல்லதாக இருந்தால், meal ruined ஆகும்.

இரண்டும் different — data risk என்பது data pipeline failure. Model risk என்பது model behaviour failure. இரண்டும் separate risk categories, Periodic Table-இல் separate entries உள்ளன. இரண்டையும் assess செய்ய வேண்டும்.

---

## BRANCHING POINTS SUMMARY

| # | Trigger Text | Main Script Location | Alternative |
|---|---|---|---|
| 1 | "Why are there so many categories? Isn't it just hallucination and bias?" | After Opening — Before "What Is the A I Risk Periodic Table?" | Alt 1: Analogy |
| 2 | "How do I keep track of all these categories? Is there an easier way to remember them?" | After Category 2 — Before Category 3 | Alt 2: ELI5 |
| 3 | "What's model risk? Is it different from data risk?" | After Category 4 — Before "The Periodic Table as a Working Tool" | Alt 3: Examples |

---

## VERSION HISTORY

| Version | Date | Change | Author |
|---|---|---|---|
| v1.0 | 2026-11-08 | Tamil translation of English v1.0 | Arena Agent |
