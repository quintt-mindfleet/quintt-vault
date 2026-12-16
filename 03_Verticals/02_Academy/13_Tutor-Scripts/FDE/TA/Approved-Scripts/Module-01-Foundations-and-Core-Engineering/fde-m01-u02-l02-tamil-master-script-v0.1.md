# FDE M01 U02 L02 — Tamil Master Script (Parallel Bilingual)

> Internal identifier only — not spoken. Each segment below gives the verbatim English source
> followed by the Tamil (spoken) block voiced by Pallavi (ta-IN-PallaviNeural).
> Audio uses the Tamil block only. Mirrors EN FDE M01 U02 L02 v0.1.

---

## Segment 01

**English (source):**
A fictional application must look up several records. Waiting for each slow response in turn can delay the work. But allowing several tasks to progress introduces decisions about limits, timeouts and failure.

**Tamil (spoken):**
உதாரணத்துக்கான ஒரு application, பல records-ஐ lookup பண்ணணும். ஒவ்வொரு slow response-க்கும் ஒவ்வொண்ணாக வெயிட் பண்ணிறது, வேலையை delay பண்ணலாம். ஆனா பல tasks-ஐ progress பண்ண விடிறது, limits, timeouts, மற்றும் failure-பத்தி decisions-ஐக் கொண்டு வருது.

---

## Segment 02

**English (source):**
Synchronous work can wait for one step before proceeding. Asynchronous work can let other suitable tasks make progress while waiting. Concurrency means managing tasks over overlapping time; parallelism means tasks actually run at the same time on separate execution resources. They are not interchangeable.

Asynchronous techniques are especially useful for waiting on input and output, such as a network response. Putting a processor-heavy calculation inside an asynchronous function does not automatically make it parallel or prevent it from blocking other work.

**Tamil (spoken):**
Synchronous work, proceed பண்ணிறதுக்கு முன்னாடி ஒரு step-க்கு வெயிட் பண்ண முடியும். Asynchronous work, waiting பண்ணும்போது வேற suitable tasks-க்கு progress ஆக விடலாம். Concurrency-னு சொன்னா, overlapping time-ல tasks-ஐ manage பண்ணிறது; parallelism-னு சொன்னா, tasks separate execution resources-ல நிஜமாவே same time-ல run ஆகிறது. இரண்டும் interchangeable இல்ல.

Asynchronous techniques, network response-மாதிரி input மற்றும் output-க்கான waiting-க்கு especially useful. Processor-heavy calculation-ஐ asynchronous function-க்குள வைச்சா, அது automatic-ஆ parallel ஆகிடும்னு இல்ல, இல்ல மத்த வேலையை block பண்ணிறதை prevent பண்ணிடும்னும் இல்ல.

---

## Segment 03

**English (source):**
A timeout limits how long a caller waits. Retrying may help with a temporary failure, but an invalid input usually needs correction rather than repeated attempts. Choose retryable errors, maximum attempts and delays. Unbounded concurrency or immediate repeated retries can overload a dependency.

A timeout does not necessarily mean the other service performed no action. Retrying a request that creates a record could create a duplicate. An idempotency key can help only when the receiving service actually recognises repeated keys and applies the intended rule.

**Tamil (spoken):**
ஒரு timeout, caller எவ்வளவு நேரம் வெயிட் பண்ணுதுனு limit பண்ணுது. Retry பண்ணிறது temporary failure-க்கு உதவலாம், ஆனா invalid input-க்கு பொதுவா repeated attempts-க்குப் பதிலா correction தேவை. Retryable errors, maximum attempts, மற்றும் delays-ஐ choose பண்ணுங்க. Unbounded concurrency இல்ல immediate repeated retries, ஒரு dependency-ஐ overload பண்ண முடியும்.

ஒரு timeout, வேற service எந்த action-உம் perform பண்ணலைனு அர்த்தம் இல்ல. ஒரு record-ஐ உருவாக்குற request-ஐ retry பண்ணிறது, duplicate-ஐ உருவாக்கலாம். ஒரு idempotency key, receiving service நிஜமாவே repeated keys-ஐ recognize பண்ணி intended rule-ஐ apply பண்ணும்போது மட்டும்தான் உதவும்.

---

## Segment 04

**English (source):**
Imagine five simulated lookups, each with an artificial delay. One design starts the next after the previous finishes. Another allows at most two waiting operations at once. Two is only an illustration: the appropriate limit depends on the workload and dependency.

A useful check confirms that active operations do not exceed the chosen bound. Another checks that a timeout is reported. For a retried write, examine whether the receiving service recognises the repeated idempotency key. A loop added by an agent does not establish safe retry behaviour.

**Tamil (spoken):**
ஐஞ்சு simulated lookups-ஐ imagine பண்ணுங்க, ஒவ்வொண்ணுக்கும் artificial delay இருக்கட்டும். ஒரு design, முந்தையது முடியும்போது அடுத்ததை start பண்ணுது. இன்னொண்ணு, ஒரே நேரத்துல அதிகபட்சம் ரெண்டு waiting operations-ஐ allow பண்ணுது. ரெண்டு ஒரு illustration மட்டும்தான்: சரியான limit workload மற்றும் dependency-ஐ வச்சு இருக்கு.

ஒரு useful check, active operations தேர்ந்தெடுத்த bound-ஐ exceed பண்ணலைனு confirm பண்ணுது. இன்னொண்ணு, timeout report ஆகுதுனு check பண்ணுது. ஒரு retried write-க்கு, receiving service repeated idempotency key-ஐ recognize பண்ணுதானு examine பண்ணுங்க. Agent add பண்ணிற ஒரு loop, safe retry behavior-ஐ establish பண்ணாது.

---

## Segment 05

**English (source):**
Ask an agent to explain a small simulated design and its checks. Inspect the files and commands, use fictional data and no live service, and compare observed outcomes with predictions in an authorised environment. Measure rather than assume a performance improvement.

Production hygiene also includes safe logs, monitoring, shutdown behaviour, access controls and clear errors. A successful simulated test does not establish enterprise readiness.

**Tamil (spoken):**
ஒரு சின்ன simulated design மற்றும் அதோட checks-ஐ explain பண்ண சொல்லி agent-கிட்ட கேளுங்க. Files மற்றும் commands-ஐ inspect பண்ணுங்க, உதாரணத்துக்கான data யூஸ் பண்ணுங்க, live service வேண்டாம், மேலும் authorized environment-ல observed outcomes-ஐ predictions-ோட compare பண்ணுங்க. Performance improvement-ஐ assume பண்ணிறதுக்குப் பதிலா measure பண்ணுங்க.

Production hygiene-ல safe logs, monitoring, shutdown behavior, access controls, மற்றும் clear errors-ம் அடக்கம். ஒரு successful simulated test, enterprise readiness-ஐ establish பண்ணாது.

---

## Branch 01 — Alternative explanation

**English (source):**
Concurrency lets suitable work make progress while another task waits. It is about coordinating overlapping tasks, not a promise that every task runs in parallel.

A task waiting for a response may allow another suitable task to proceed. The work still needs a limit so too many requests do not overwhelm a dependency, and a processor-heavy operation may continue to block progress.

**Tamil (spoken):**
Concurrency, வேற ஒரு task வெயிட் பண்ணும்போது suitable work-க்கு progress ஆக விடுது. இது overlapping tasks-ஐ coordinate பண்ணிறது பத்தி — ஒவ்வொரு task-உம் parallel-ஆ run ஆகும்னு ஒரு promise இல்ல.

Response-க்காக வெயிட் பண்ணிற ஒரு task, வேற suitable task-க்கு proceed பண்ண விடலாம். அதிக requests dependency-ஐ overwhelm பண்ணாம இருக்க, வேலைக்கு இன்னும் ஒரு limit வேண்டும், மேலும் processor-heavy operation progress-ஐ block பண்ணிக்கொண்டே இருக்கலாம்.

---

## Branch 02 — Different analogy

**English (source):**
A cook may prepare vegetables while water heats. That is overlapping work; it does not mean two cooks are chopping at the same instant. A computer has different constraints, so the comparison is only a guide.

One person may move between tasks while waiting, but the comparison does not tell us how a particular computer schedules work. Measure the real design instead of assuming a faster result.

**Tamil (spoken):**
ஒரு cook, water heat ஆகும்போது vegetables prepare பண்ணலாம். அது overlapping work; ரெண்டு cooks same instant-ல வெட்டுறாங்கனு அர்த்தம் இல்ல. ஒரு computer-க்கு வித்தியாசமான constraints இருக்கு, அதனால இந்த ஒப்பீடு ஒரு guide மட்டும்தான்.

ஒரு ஆள், வெயிட் பண்ணும்போது tasks-க்குள் நகரலாம், ஆனா குறிப்பிட்ட ஒரு computer எப்படி work-ஐ schedule பண்ணுதுனு இந்த ஒப்பீடு சொல்லாது. வேகமான result-ஐ assume பண்ணிறதுக்குப் பதிலா நிஜமான design-ஐ measure பண்ணுங்க.

---

## Branch 03 — Additional example

**English (source):**
A simulated request times out after a create operation was accepted. Retrying without a recognised idempotency key could create a second record.

The application must find out whether the first operation happened and whether the receiving service recognises the repeated key. A retry limit and clear error handling are part of the design, not evidence that duplicates are impossible.

**Tamil (spoken):**
ஒரு create operation accept ஆனதுக்கு அப்புறம் simulated request timeout ஆகுது. Recognised idempotency key இல்லாம retry பண்ணிறது, இரண்டாவது record-ஐ உருவாக்கலாம்.

Application, முதல் operation நடந்துச்சானு, receiving service repeated key-ஐ recognize பண்ணுதானு தெரிஞ்சுக்கணும். Retry limit மற்றும் clear error handling, design-இன் பாகம் — duplicates possible இல்லனு evidence இல்ல.

---

## CHANGELOG

- v0.1 — Tamil (spoken) block added in parallel-bilingual format per locked academy register (Conversational Tanglish, professional tone; no நண்பர்களே/டேய்; Tamil numerals as words; "fictional" → உதாரணத்துக்கான). Mirrors EN FDE M01 U02 L02 v0.1. Technical identifiers (synchronous, asynchronous, concurrency, parallelism, timeout, idempotency key, etc.) kept in Latin.
