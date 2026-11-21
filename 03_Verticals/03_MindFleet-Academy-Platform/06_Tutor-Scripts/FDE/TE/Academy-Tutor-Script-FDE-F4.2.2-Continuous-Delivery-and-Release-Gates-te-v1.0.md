---
title: FDE-F4.2.2 — Continuous Delivery and Release Gates — ஆசிரியர் ஸ்கிரிப்ட் (தமிழ்) (Telugu)
lesson_id: FDE-F4.2.2
strand: F4
strand_title: "Evaluation, Safety and Observability"
sequence: 5
language: te
version: v1.0
status: approved
tutor_style: conversational
source_content: FDE Programme Canon, Strand F4, Unit 9, Lesson 2
source_vault: 03_Verticals/09_FDE-Programme/01_Canon/F4-Evaluation-Safety-and-Observability/F4.2.2_Continuous-Delivery-and-Release-Gates.md
estimated_audio_duration: 12 min (main) + 2 min (alt 1) + 2 min (alt 2)
created: 2026-11-21
target_tool: Edge-TTS
recommended_voice: te-IN-ShrutiNeural (Female) / te-IN-MohanNeural (Male)
---



# ஆசிரியர் ஸ்கிரிப்ட் — F D E-F4.2.2: Continuous Delivery மற்றும் Release Gates (Telugu)

> **ఈ ஸ்கிரிப்ட் ఏమిటి செய்கிறது:** F D E Programme, Strand F4, Unit 9, Lesson 2 — Continuous Delivery மற்றும் Release Gates கற்பிக்கிறது. ஒரு மாணவருடன் உரையாடும் ஆசிரியர் நடையில். விளக்கம், தொடர்பு, கோட் உதாரணங்கள் மூலம் ఈ பொருளை உண்மையில் உணர வைக்கிறது.
>
> **பயன்பாடு:** ముఖ్యమైన ஸ்கிரிப்ட்தான் முதல் கற்பித்தல். விருப்ப ஸ்கிரிப்ட்கள் branching points-இல் மாணவருக்கு வேறு கோணம் தேவைப்படும்போது செயல்படுத்தப்படும். கோட் உதாரணங்கள் அனைத்து மொழி பதிப்புகளிலும் ஆங்கிலத்தில் இருக்கும்.

---

## ముఖ్యమైన ஸ்கிரிப்ட்

### ప్రారంభం — தானே மூடிய ticket

Support ticket learner-இன் completed lesson complete show ஆகவில்லை నాறு report செய்கிறது. cause ஒரு மணி நேரத்தில் கண்டறியப்பட்டு, இருபது நிமிடங்களில் fixed. Change merge, main-க்கு push, ticket commit link-உடன் resolved marked.

Learner இரண்டு நாட்களுக்குப் பிறகு reply, இன்னும் வேலை செய்யவில்லை నాறு.

Investigation மூன்று விஷயங்களை கண்டறிகிறது:

**Deployment ஒருபோதும் run ஆகவில்லை.** Pipeline triggered, lint step-ல் fail, notification unrelated incident போது muted channel சென்றதால் யாரும் கவனிக்கவில்லை, running release main-ను விட eleven commits பின்னால்.

**Commit release కాదు.** Production-ல் run image, commit twelve hours முன்பு build செய்யப்பட்டது, "merged" "serving customers" இடையே உள்ள உறவு assumption தவிர வேறில்லை.

**Rollback target drift ஆனது.** Last known-good release outage window-ல் இரண்டு முறை superseded, "previous one" నాறு யாரும் named version registry-ல் இப்போது இல்லை.

மூன்றில் ఏదిவும் exotic కాదు; ஒவ்வொன்றும் pipeline plus habit నాற delivery process சாதாரண consequence. Habit — "push, deploy ஆகிறது" — 95% accurate, 5% accuracy matters నాற தருணங்கள்: incidents, freezes, partial failures, long day முடிவு.

> **`git push` deployment evidence కాదు. Runtime artefact identity மட்டுமே evidence, நீங்கள் checked செய்தால் மட்டுமே.**

Two consequences chapter organise. **முதலில்**, release identity verify చేయడానికి முடியும் — commit digest, actually serving నాபதற்கு எதிராக confirmed. **இரண்டாவது**, way back way forward முன் exists, verified rollback target இல்லாத release release కాదు; progress bar உள்ள one-way door.

[BRANCH: "deployment release வித்தியாசம் ఏమిటి? ஒரே வார்த்தை போல பயன்படுத்துவதை ప్రశ్నப்படுகிறேன்."]
→ விருப்பம் 1: analogy

### Release Identity, Event కాదు

ஒவ்வொரு release-உம் నేనుகு ప్రశ్నகளுக்கு பதிலளிக்க வேண்டும், నేనుகு பதிலளிக்க முடியாத process delivery process కాదు — automation உள்ள hope.

| # | கேள்வி | Evidence required |
|---|---|---|
| 1 | **ఏమిటి shipping செய்கிறேன்?** | Exact commit, immutable artefact digest |
| 2 | **Pass ஆனதா?** | *That* artefact-க்கு bound gate results, similar కాదు |
| 3 | **இப்போது running ఏమిటి?** | Pipeline belief కాదు, runtime-இன் own version report |
| 4 | **Way back ఏమిటి?** | Named, verified, present prior release |

Question 3 skip ஆகும் ஒன்று, hook turns on. Pipeline success report, own execution report. Service health endpoint version report, reality report. **இரண்டையும் compare, comparison deployment verified release ஆக்கும் act.**

Question 4 precondition, contingency కాదు. Way back way forward முன் established, need చేయడానికిும் தருணங்கள் establish hardest தருணங்கள்.

### Identity, மூன்று layers

| Layer | Artefact | பண்பு |
|---|---|---|
| **Source** | Commit SHA | Immutable, build determine முடியாது |
| **Build** | Image digest | Content-addressed, exactly running నాபதை identify செய்கிறது |
| **Runtime** | Health surface reported version | Customer experience describe చేయడానికిும் ஒரே ஒன்று |

Layers இடையே உள்ள உறவு F3.2.2 దశநாட்டியது: build once, digest-ஆல் promote, environment per rebuild வேண்டாம். இங்கே addition மூன்றாவது layer — **runtime அதன் சொந்த identity கூற வேண்டும்**, verify చేయడానికి முடிந்த ஒரே claim trust కాదు. Own version report முடியாத system, ஒவ்வொரு incident archaeological ప్రశ్నயில் தொடங்க கட்டாயப்படுத்துகிறது.

### Coordinated releases: partial state பிரச்சனை

System-ல் ஒன்றை விட அதிக deployable, release versions set, set atomic-గా மாறாது. Consequence versions disagree window, components எண்ணிக்கை உடன் disagreement வெளிப்பாடு வளர்கிறது.

| Change touching | Requires | Independently released నాறால் |
|---|---|---|
| Request contract | Frontend A P I ஒன்றாக released | One side field அனுப்புகிறது other parse முடியாது |
| Schema | Code முன்பு migration | Code column query செய்கிறது exists இல்லை |
| Model prompt | Evaluation gate new pair re-run | Gate nobody running combination certified |
| Authentication claim | Issuer verifier இரண்டும் | Valid tokens rejected, invalid accepted |

Rule "ఎప్పుడుம் ஒன்றாக release" కాదు — **safely separate முடியாத changes identify, one release unit one identity treat செய்யவும்.** மற்ற அனைத்தும் independently proceed, should.

Migrations சொந்த sentence  deserve, common irreversible element. Code expects முன்பு migration apply, additive direction-ல் previous code compatible. Drop rename migration இல்லை, two releases expand-then-contract pair ஆக sequenced ஆக வேண்டும். **Column stop using చేయడానికిும் code அதே release-ல் destructive migration, rollback முடியாத release கொடுக்கிறது.**

### Gate set, ordering rule

Gates question 2 பதிலளிக்கின்றன, complete set నేనుகு தனி வெளிப்பாடு risks:

| Class | எது protect செய்கிறது | உதாரணங்கள் |
|---|---|---|
| **Correctness** | Code கூறுவதை செய்கிறது | Unit integration tests, type checking |
| **Contract** | Components still agree | Schema A P I conformance, drift build failure |
| **Quality** | System purpose செய்வது இன்னும் நன்றாக உள்ளது | Thresholds per-mode floors evaluation gate |
| **Constraint** | Legal safety obligations hold | Telemetry payloads இல்லை, residency assertion, dependency policy |

Ordering rule economic: **cheapest most likely-to-fail gate முதலில் run.** Lint failure twenty minutes evaluation compute consume కూడాாது, evaluation failure staging deploy பிறகு discovered కూడాாது.

Binding rule ordering விட முக்கியமானது: **gate shipped artefact-ను bind చేయడానికి வேண்டும்.** Same commit rebuild ran gate sibling measured, release కాదు. F3.2.2 build-once-promote rule different hat, prevent தோல்வி subtle — everything green, certified artefact deployed కాదు.

### Gates That Refuse

Gate report కాదు, refusal:

| Report | Gate |
|---|---|
| எண் surfaces | Build fail |
| Scroll past முடியும் | Pipeline block |
| Audience உள்ளது | Owner உள்ளது |
| Time over trend | Threshold hold |

Gate ఏమిటి నాற சோதனை, யாரோ ship விரும்பிய release அது ஒருபோதும் stop செய்ததா. Eleven months pass, ஒருபோதும் block చేయడానికిாத quality check very good அல்லது pipeline connected కాదు, இரண்டாவது சாத்தியம்.

Three ways gates decay:

| Decay | எப்படி நடக்கிறது | Tell |
|---|---|---|
| **Threshold drift** | Inconsvenient ஒவ்வொரு முறையும் எண் குறைக்கப்படுகிறது, "temporarily" | Threshold history exceptions record |
| **Scope narrowing** | Failing cases set-ல் இருந்து exclude, fixed కాదు | Evaluated item count recorded reason இல்லாமல் falls |
| **Silent detachment** | Check runs, failure block చేయడానికిாது | Green pipeline red result |

Gate result three outcomes, இரண்டு కాదు, collapse governance error:

| Outcome | பொருள் | Required action |
|---|---|---|
| **Pass** | Shipped artefact threshold cleared | None |
| **Fail** | Threshold missed | Fix, recorded exception invoke |
| **Invalid** | Gate evaluate முடியவில்லை — eval data இல்லை, dependency unreachable | Fail treat; pass ஒருபோதும் இல்லை |

மூன்றாவது outcome systems quietly break. Eval set fail load gate, judge timeout, fixture absent frequently pass report, failure absence failure பெரும்பாலான code-ல் இல்லை. **Evaluate செய்யப்படாத release passing release కాదు**, protect fail-closed rule.

### Exception path gate பகுதி

Real system அனைத்தும் gate fail ஆன எதையும் ship, responsible system decaying வித்தியாசம் recorded decision నాபது.

| Element | ஏன் |
|---|---|
| Named approver risk accept authority | లేదుயென்றால் exception on call யாரோ ஒருவர் taken |
| Risk accepted written statement | தவறாக நடந்தால் உரக்க படிக்கப்படும் sentence |
| Expiry | Expiry இல்லாத exceptions new threshold ஆகின்றன |
| Follow-up item owner | Debt tracked, absorbed కాదు |

மூன்றாவது row gate year survive నాபதை தீர்மானிக்கும் ஒன்று. Permanent exception exception కాదు; documented threshold change.

[BRANCH: "target இல்லாததால் rollback fail ஆன నిజమైన உதாரணம் காட்ட முடியுமா?"]
→ விருப்பம் 2: examples

### Deploy Release కాదు

Deploying artefact environment-ல் வைப்பது. Releasing users affected அனுமதிப்பது. Conflating ஒவ்வொரு மாற்றமும் ஒரே நேரத்தில் இரண்டும், ஒவ்வொரு rollback redeploy, ஒவ்வொரு experiment release.

| Mechanism | Deploy | Release | Rollback |
|---|---|---|---|
| Previous version redeploy | Needed | Automatic | Slow, coarse |
| Feature flag | Once | Flag-ను | Immediate, surgical |
| Traffic shift | Once | Router-ను | Immediate |

Flag row risk profile மாற்றும் ஒன்று, அதன் சொந்த obligations: **flag default, owner removal date decision.** Failure mode documented, boring — flags accumulate, defaults forgotten, system behaviour configuration nobody enumerate முடியாததன் function.

### Batch size ముఖ్యమైన variable

Gate அது பார்க்க முடியும் defects protect செய்கிறது. Batch size defects invisible எத்தனை, one கடந்தால் diagnosis hard నాபதை determine செய்கிறது.

| Batch | Defect கண்டறியப்படும் போது | செலவு |
|---|---|---|
| One change | Immediately, attributable | Pipeline overhead, change per |
| Twenty changes | முடிவில், bisection guesswork | Set debugging, change కాదు |
| Quarter's work | Production-ல், customer | Release forensic exercise ஆகிறது |

Release cadence question primarily velocity question కాదు నాபது ஏன். **Small releases safer, diagnosable,** gate value change small నాபதை சார்ந்தது failure cause names.

### Gates ఏమిటి చేయడానికి முடியாது

Three limits, automation முடிவடையும் chapter misleading నాபதால் stated. **Gate artefact eval set எதிராக அளவிடுகிறது, world కాదు.** **Gate requirement absence detect முடியாது.** Tenant isolation test யாரும் எழுதவில்லை నాறால், gate absence fail ஆகாது. **Gate person-க்கு உரிய முடிவு எடுக்க முடியாது.** Friday ship, known risk accept — judgement calls. Gate job judgement *explicit recorded* ஆக மாற்றுவது, remove కాదు.

> **Automation decisions remove చేయడానికిாது. முன்பு நகர்த்துகிறது, reverse cheap, who made record வைக்கிறது.**

### முக்கியமான ஒன்று

> **Delivery discipline இரண்டு sentences true ஆக்க: "customers பயன்படுத்தும் குறிப்பிட்ட artefact இது", "முந்தையதை திரும்ப வைக்க முடியும், இப்போது."**

Hook team இரண்டையும் கூற முடியவில்லை, release process மற்ற அனைத்தும் downstream. Gates, tests, observability కాదు — அனைத்தும் fine, verify செய்யப்படாத identity-க்கு indexed.

Strand-இன் recurring shape, இன்னும் ஒருமுறை stated: **artefact பின்னால் உள்ள கூற்று review survive செய்கிறது; ஒன்று இல்லாத கூற்று promise.** Chapter இரண்டு sentences promises కాదు, digest timestamp உடன் meeting demonstrate முடியும் things ஆகிறது.

### Closing — F4.2.3 க்கு முன் ఏమిటి சிந்திக்க வேண்டும்

மூன்று ప్రశ్నகள்:

1. Release నేనుகு ప్రశ్నகளுக்கு பதிலளிக்க வேண்டும். Hook failure எது, deployment evidence ஆக மாற்றும் எது?
2. Gate மூன்று outcomes return చేయడానికి முடியும், invalid gate ஒருபோதும் pass ஏன்?
3. Batch size உண்மையில் matters variable, cadence ஏன்?

F4.2.3 — Incident Response — க்கு முன்: strand final chapter, obvious hypothesis wrong ஆன real resolved incident மூலம் taught, impact surface surface ஆக scoped, honest record unverified నాறு முடிகிறது.

---

## விருப்பம் 1: analogy

> **trigger:** "deployment release வித்தியாசம் ఏమిటి? ஒரே வார்த்தை போல பயன்படுத்துவதை ప్రశ్నப்படுகிறேன்."
> **purpose:** restaurant analogy பயன்படுத்தி deploy release விளக்கவும்.
> **duration:** ~2 min

இதை இப்படி சிந்தியுங்கள். Deploy chef new dish kitchen prepare, pass வைப்பது போல — plate ready, exists, building-ல். Release waiter plate customer నాறு carry, அவர்கள் eat.

Distinction matters, first without second. Dish pass இருக்க முடியும் — prepared, plated, sous-chef verify — ஒருபோதும் customer serve ஆகாது. deployment release ஆகாது. Restaurant அவற்றை conflate, ஒவ்வொரு new dish immediate customer-facing treat, ஒவ்வொரு experiment customer experience, ஒவ்வொரு mistake diner அடைகிறது.

Hook team dish pass — commit merge, pipeline ran — plate customer அடையவில்லை, deployment step silently fail, யாரும் check செய்யவில்லை. Commit release కాదు. Runtime — waiter plate உண்மையில் carry — commit twelve hours முன்பு built dish serve செய்கிறது, just prepared కాదు.

Way back இரண்டு உலகிலும் அதே. Rollback plan இல்லாத restaurant kitchen previous recipe throw away போல — new dish inedible, திரும்ப முடியாது. Discipline previous recipe verified present *முன்* new serve. "way back before way forward establish" నాபதன் பொருள்: rollback target named, verified, registry present, need చేయడానికిும் தருணம் survive నాபதை கண்டறியும் தருணம்.

Deploy environment-ல் artefact வைப்பது. Release users affected அனுமதிப்பது. Feature flag mechanism அவற்றை பிரிக்கிறது — dish pass (deployed) waiter serve కూడాாது (not released). Flag default, owner removal date, లేదుயென்றால் half-served dishes nobody remembers kitchen முடிவடையும்.

---

## விருப்பம் 2: examples

> **trigger:** "target இல்லாததால் rollback fail ஆன నిజమైన உதாரணம் காட்ட முடியுமா?"
> **purpose:** production-ல் release rollback failures concrete உதாரணங்கள்.
> **duration:** ~2 min

Release rollback failures மூன்று உதாரணங்கள், ஒவ்வொன்றும் ఏమిటి கற்பிக்கிறது.

**உதாரணம் 1: drift ஆன rollback target.** Platform release regression introduced. On-call engineer runbook follow, rollback target "previous release" నాறு named. Registry pruned — release outage window-ல் இரண்டு முறை superseded, runbook named version இப்போது இல்லை. Engineer functionally equivalent still-present artefact கண்டறிய தொண்ணூறு நிமிடங்கள் spent, users broken release மீது இருந்தன. lesson: release no longer present rollback plan plan కాదు; check cheap — reference resolve, இன்று, release முன் மீண்டும்.

**உதாரணம் 2: missing data gate pass returned.** Quality gate evaluation set ran, eval data silently fail load — fixture path wrong. Gate pass report, failure absence failure code-ல் இல்லை. Release evaluate செய்யப்படாத system ship. மூன்று நாட்களுக்குப் பிறகு, real user gate catch ஆகும் defect hit. lesson: evaluate முடியாத gate invalid return, pass ஒருபோதும் இல்லை — evaluate செய்யப்படாத release passing release కాదు, fail-closed rule authorization spending దశநாட்டியது.

**உதாரணம் 3: அதே release-ல் destructive migration.** Team new column add, old rename, old drop — அனைத்தும் ஒரு release-ல். Old column use చేయడానికిும் code same release updated. Release regressed, team rollback try, rollback dropped column restore, new code break, அல்லது new column வைத்து old code nothing pointing. Release rollback முடியாது. lesson: code stop using column அதே release-ல் destructive migration, rollback முடியாத release கொடுக்கிறது — migrations two releases expand-then-contract ஆக sequenced ஆக வேண்டும்.

மூன்றிலும் pattern: தோல்வி missing tool bad threshold కాదు. Release process way back real ஆக்கவில்லை — drift target, nothing gate pass, migration door பின்னால் மூடியது — need చేయడానికిும் தருணத்தில் assumed existed నాறு ஒவ்வொன்றும் கண்டறியப்பட்டது.

---

## branching points இன் சுருக்கம்

| # | trigger text | main script-இல் இடம் | விருப்பம் |
|---|---|---|---|
| 1 | "deployment release வித்தியாசம் ఏమిటి? ஒரே வார்த்தை போல பயன்படுத்துவதை ప్రశ్నப்படுகிறேன்." | Opening-కిப் பிறகு — "Release Identity, Event కాదు" க்கு முன் | விருப்பம் 1: analogy |
| 2 | "target இல்லாததால் rollback fail ஆன నిజమైన உதாரணம் காட்ட முடியுமா?" | "Exception path gate பகுதி" க்குப் பிறகு — "Deploy Release కాదు" க்கு முன் | விருப்பம் 2: examples |

---

## பதிப்பு வரலாறு

| பதிப்பு | தேதி | மாற்றம் | ஆசிரியர் |
|---|---|---|---|
| v1.0 | 2026-10-29 | முதல் draft — adapted format: MAIN + Analogy + Examples | Arena Agent |
