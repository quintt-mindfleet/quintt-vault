# FDE M02 U03 L02 — Tamil Master Script (Parallel Bilingual)

> Internal identifier only — not spoken. Each segment below gives the verbatim English source
> followed by the Tamil (spoken) block voiced by Pallavi (ta-IN-PallaviNeural).
> Audio uses the Tamil block only. Mirrors EN FDE M02 U03 L02 v0.1.

---

## Segment 01

**English (source):**
A fictional agent is asked to investigate a support request. It has access to a tool that can issue a refund as well as read the request. The agent invokes the refund tool twice. The problem is not only what it wrote: the available tool could change the world.

**Tamil (spoken):**
உதாரணத்துக்கான ஒரு agent, ஒரு support request-ஐ investigate பண்ண சொல்லப்படுது. Request-ஐ read பண்ண மட்டுமில்லாம refund பண்ண முடியுற ஒரு tool-க்கு access இருக்கு. Agent, refund tool-ஐ ரெண்டு தடவை invoke பண்ணுது. அது என்ன எழுதுச்சுனு மட்டும் பிரச்னை இல்ல; available-ஆ இருக்குற tool, உலகத்தையே மாத்திடும்.

---

## Segment 02

**English (source):**
Distinguish a model response from a tool call, define a tool's inputs and authority, explain bounded loops, approvals and idempotency, and propose evidence a human can inspect. A coding agent can help build a simulated example; it must not be given real authority simply to complete this lesson.

**Tamil (spoken):**
Model response-ஐ tool call-லிருந்து வேறுபடுத்துங்க, ஒரு tool-இன் inputs மற்றும் authority-ஐ define பண்ணுங்க, bounded loops, approvals, மற்றும் idempotency-ஐ explain பண்ணுங்க, மேலும் human inspect பண்ண முடியிற evidence propose பண்ணுங்க. ஒரு coding agent simulated example build பண்ண உதவலாம்; இந்த lesson-ஐ complete பண்ணிறதுக்காக மட்டும் நிஜமான authority கொடுக்கக்கூடாது.

---

## Segment 03

**English (source):**
A tool is an operation an application makes available to a model or agent: for example, retrieve a fictional record, calculate a total or request a change. A tool definition typically describes its name, intended purpose and input shape; the application decides whether the action is permitted and executes or rejects it. A model's decision to call a tool is a request, not automatic proof of authority.

Distinguish read from write operations. Reading may disclose sensitive information; writing can alter a record, spend money or contact a person. Both need appropriate access. Give the smallest useful permission for the task and validate arguments at the execution boundary, not only in the model's text. A valid-looking call can still target an unauthorised user or contain inappropriate data.

**Tamil (spoken):**
ஒரு tool-னு சொன்னா, application model இல்ல agent-க்கு available ஆக்குற ஒரு operation: உதாரணத்துக்கு, உதாரணத்துக்கான record-ஐ retrieve பண்ணுறது, total calculate பண்ணுறது, இல்ல ஒரு change request பண்ணுறது. ஒரு tool definition, பொதுவா அதோட name, intended purpose, மற்றும் input shape-ஐ describe பண்ணுது; action permit பண்ணப்படுதானு application decide பண்ணி execute இல்ல reject பண்ணுது. ஒரு tool-ஐ call பண்ணுற model-இன் decision ஒரு request — automatic-ஆ authority-க்கான proof இல்ல.

Read operations-ஐ write operations-லிருந்து வேறுபடுத்துங்க. Reading sensitive information-ஐ disclose பண்ணலாம்; writing ஒரு record-ஐ change பண்ணலாம், money செலவுபண்ணலாம், இல்ல ஒருவரை contact பண்ணலாம். ரெண்டுக்கும் appropriate access வேண்டும். Task-க்குக் குறைஞ்ச பயனுள்ள permission கொடுத்து, arguments-ஐ execution boundary-ல validate பண்ணுங்க — model-இன் text-ல மட்டும் இல்ல. Valid-ஆ தெரியுற call கூட, unauthorised user-ஐ target பண்ணலாம் இல்ல inappropriate data contain பண்ணலாம்.

---

## Segment 04

**English (source):**
Imagine a support assistant with two mock tools: a mock read case tool and a mock request refund tool. A fictional task asks it to summarise a case for a human; it has no permission to issue a refund. The correct boundary is not “the prompt says don't refund” while still giving the agent unrestricted access to the write tool. The application should deny or avoid exposing the action under the approved design and record an appropriate result.

For a separately authorised refund workflow, define who may request the action, an allowed amount and currency, applicable approval, an idempotency strategy and a clear response for denial or failure. A repeated request with the same key is safe only if the receiving service implements deduplication correctly. Do not treat seeing a record before acting as equivalent to receiving approval for the action.

**Tamil (spoken):**
ரெண்டு mock tools-ோட ஒரு support assistant-ஐ imagine பண்ணுங்க: mock read case tool மற்றும் mock request refund tool. உதாரணத்துக்கான task, human-க்காக case-ஐ summarize பண்ண சொல்லுது; refund பண்ணிற permission அதுக்கு இல்ல. சரியான boundary, 'prompt-ல refund பண்ணாதீங்கனு இருக்கு' — agent-க்கு write tool-க்கு unrestricted access கொடுத்துக்கிட்டே. Approved design-க்கீழ action-ஐ deny பண்ணணும் இல்ல expose ஆகாம தவிர்க்கணும், மேலும் appropriate result record பண்ணணும்.

Separately authorize ஆன refund workflow-க்கு, யார் அந்த action request பண்ணலாம், allowed amount மற்றும் currency, applicable approval, idempotency strategy, denial இல்ல failure-க்கான clear response-ஐ define பண்ணுங்க. அதே key-ோட ஒரு repeated request, receiving service deduplication-ஐ சரியா implement பண்ணா மட்டும்தான் safe. Action எடுக்கிறதுக்கு முன்னாடி record-ஐ பார்க்கிறதை, அந்த action-க்கான approval receive பண்ணுறதுக்கு equivalent-ஆ treat பண்ணாதீங்க.

---

## Segment 05

**English (source):**
An agent loop can gather information, call a tool, inspect the result and choose a next step. It may be useful for tasks requiring multiple operations, but it can repeat work, consume resources or keep acting without making progress. Define a maximum number of steps, time or cost budget appropriate to the task, and a stop condition that can be observed and checked.

“Keep working until the answer feels good” is not a reliable stop rule. A clearer rule might be: stop after a specified number of failed attempts, return an error and refer the case to an authorised human. Also detect repeated calls with the same ineffective arguments and handle unavailable tools. A successful tool response does not prove the overall task is complete; compare it with the task's conditions.

**Tamil (spoken):**
ஒரு agent loop, information gather பண்ணலாம், tool call பண்ணலாம், result-ஐ inspect பண்ணலாம், அடுத்த step-ஐ choose பண்ணலாம். பல operations தேவைப்படிற tasks-க்கு useful ஆ இருக்கலாம், ஆனா work repeat பண்ணலாம், resources consume பண்ணலாம், இல்ல progress இல்லாம act பண்ணிக்கிட்டே இருக்கலாம். Task-க்கு appropriate ஆ இருக்கிற maximum number of steps, time, இல்ல cost budget-ஐயும், observe பண்ணி check பண்ண முடியுற stop condition-ஐயும் define பண்ணுங்க.

'Answer good-ஆ சத்தம்போடுற வரை வேலைபண்ணிக்கிட்டே இருங்க'னு சொன்னா அது ஒரு reliable stop rule இல்ல. கிளியர்-ஆ இருக்குற rule: specified ஆன number failed attempts-க்கு அப்புறம் stop, error return, மற்றும் case-ஐ authorized human-க்கு refer பண்ணுறது. அதே ineffective arguments-ோட repeated calls-ஐயும் detect பண்ணி, unavailable tools-ஐ handle பண்ணுங்க. ஒரு successful tool response, overall task complete-னு proof இல்ல; அதை task-இன் conditions-ோட compare பண்ணுங்க.

---

## Segment 06

**English (source):**
A human approval gate is relevant when an action needs authority or a consequence is difficult to reverse. Define what the person sees, what they are approving, how the approval relates to the actual action and what happens if approval is denied or unavailable. A button in a diagram is not proof the process works.

Tool output is untrusted input to the agent: a retrieved document or A P I response may contain errors or text that attempts to redirect the system. Treat it according to the task and authorised sources, not as a new instruction granting more power. A trace or audit record can show the tool requested, permitted decision, result, relevant version and uncertainty, subject to privacy and access controls. It does not automatically prove a model's internal reasoning or make a harmful action acceptable.

**Tamil (spoken):**
ஒரு action-க்கு authority தேவைப்பட்டா இல்ல consequence reverse பண்ண கஷ்டமா இருந்தா ஒரு human approval gate relevant. அந்த ஆள் என்ன பார்க்குறாங்க, எதை approve பண்ணுறாங்க, approval நிஜமான action-உடன் எப்படி relate ஆகுது, approval deny ஆனா இல்ல available இல்லைனா என்ன ஆகும்னு define பண்ணுங்க. ஒரு diagram-ல இருக்கிற button, process வேலை செய்யுதுனு proof இல்ல.

Tool output, agent-க்கு untrusted input: ஒரு retrieved document இல்ல A P I response, errors-ஐ இல்ல system-ஐ redirect பண்ண முயற்சிப்புற text-ஐ contain பண்ணலாம். Task மற்றும் authorized sources-க்கு ஏத்த மாதிரி treat பண்ணுங்க — அதிக power தருற புதிய instruction-ஆ இல்ல. ஒரு trace இல்ல audit record, tool request, permitted decision, result, relevant version, மற்றும் uncertainty-ஐக் காட்ணலாம் — privacy மற்றும் access controls-க்கு உட்பட்டு. அது automatic-ஆ model-இன் internal reasoning-ஐ நிரூபிக்காது, இல்ல harmful action-ஐ acceptable ஆக்கிடாது.

---

## Segment 07

**English (source):**
Ask the tutor to contrast “the agent may read a case” with “the agent may approve a refund.” Describe what each permission permits, one risk and one check. Why might a request identifier or approval reference be useful without becoming a substitute for authority?

**Tamil (spoken):**
'Agent ஒரு case read பண்ணலாம்'னுத்தை 'Agent ஒரு refund approve பண்ணலாம்'னுத்தோட contrast பண்ண tutor-கிட்ட கேளுங்க. ஒவ்வொரு permission-உம் எதை permit பண்ணுது, ஒரு risk, மற்றும் ஒரு check-ஐ describe பண்ணுங்க. Request identifier இல்ல approval reference, authority-க்கான substitute ஆகாம useful-ஆ இருக்கலாம்னு ஏன்?

---

## Segment 08

**English (source):**
Specify the fictional summary task, a read-only mock tool and a prohibited write action. List allowed inputs and expected failure behaviour.
Ask a coding agent to propose a simulated loop with a step limit and a test double for the tool. Inspect what operations it exposes before any authorised execution.
Test a valid read, an invalid input, a repeated unsuccessful call, an untrusted tool response asking for a refund and an unavailable tool. Predict expected results before running.
Record the mock actions, stop reason and any attempted unauthorised request. Explain which controls are merely proposed and which were actually tested. No payment, real case, live account or external system is involved.

**Tamil (spoken):**
உதாரணத்துக்கான summary task, read-only mock tool, மற்றும் prohibited write action-ஐ specify பண்ணுங்க. Allowed inputs மற்றும் expected failure behavior-ஐ list பண்ணுங்க.
Step limit இருக்கிற simulated loop மற்றும் tool-க்கான test double propose பண்ண சொல்லி coding agent-கிட்ட கேளுங்க. Authorized execution-க்கு முன்னாடி அது எந்த operations-ஐ expose பண்ணுதுனு inspect பண்ணுங்க.
Valid read, invalid input, repeated unsuccessful call, refund request பண்ணுற untrusted tool response, மற்றும் unavailable tool-ஐ test பண்ணுங்க. Run பண்ணிறதுக்கு முன்னாடி expected results-ஐ predict பண்ணுங்க.
Mock actions, stop reason, மற்றும் attempted ஆன unauthorized request-ஐ record பண்ணுங்க. எந்த controls வெறும் propose பண்ணப்பட்டிருக்கு, எவை நிஜமா test ஆகியிருக்குனு explain பண்ணுங்க. எந்த payment, நிஜமான case, live account, இல்ல external system-ம் involve பண்ணப்படல.

---

## Segment 09

**English (source):**
What is the difference between a tool request and permission to act? Why is reading not the same as approving? What makes a stopping condition observable? Next we compare agent patterns and the protocols that can connect tools.

**Tamil (spoken):**
Tool request-க்கும் act பண்ணிற permission-க்கும் என்ன வேறுபாடு? Reading approve பண்ணுறதுக்கு ஒரே இல்லைனு ஏன்? ஒரு stopping condition observe பண்ண முடியிறது எப்படி? அடுத்து, agent patterns-ஐயும் tools-ஐ connect பண்ண முடியுற protocols-ஐயும் compare பண்ணுவோம்.

---

## Branch 01 — Alternative explanation

**English (source):**
A model can suggest an action, but the surrounding application determines whether the tool is available, permitted and executed.

The agent’s suggestion and the actual execution are separate events. Validate the proposed arguments, check the caller’s authority and record the result; do not assume a model instruction enforces a permission.

**Tamil (spoken):**
ஒரு model action suggest பண்ண முடியும், ஆனா சுத்தியிருக்கிற application, tool available-ஆ, permitted-ஆ, execute ஆகுதானு determine பண்ணுது.

Agent-இன் suggestion மற்றும் நிஜமான execution தனித்தனி events. Proposed arguments-ஐ validate பண்ணி, caller-இன் authority-ஐ check பண்ணி, result-ஐ record பண்ணுங்க; ஒரு model instruction permission-ஐ enforce பண்ணும்னு assume பண்ணாதீங்க.

---

## Branch 02 — Different analogy

**English (source):**
A form asking for a key is not the same as giving the requester a key. The system must enforce who may use the real lock.

A request for a key is only a request. Someone must decide whether the key is issued and what it opens. In software, those decisions need technical enforcement and a clear authority boundary.

**Tamil (spoken):**
ஒரு key-ஐக் கேட்கிற form, requester-க்கு key கொடுக்கிறதோட ஒரே இல்ல. Real lock-ஐ யார் use பண்ணலாம்னு system enforce பண்ணணும்.

ஒரு key-க்கான request ஒரு request மட்டும்தான். Key issue ஆகுதா, அது எதைத் திறக்குதானு யாரோ decide பண்ணணும். Software-ல, அந்த decisions-க்கு technical enforcement மற்றும் clear authority boundary வேண்டும்.

---

## Branch 03 — Additional example

**English (source):**
A fictional assistant can read a mock case for a summary but has no authority to trigger a refund.

If the input says “issue a refund,” the application still applies the task’s read-only boundary. It can report that the action is not permitted rather than exposing an unrestricted write tool.

**Tamil (spoken):**
உதாரணத்துக்கான ஒரு assistant, summary-க்காக mock case-ஐ read பண்ண முடியும், ஆனா refund trigger பண்ணிற authority அதுக்கு இல்ல.

Input 'issue a refund'னு சொன்னா, application இன்னும் task-இன் read-only boundary-ஐ apply பண்ணுது. Unrestricted write tool-ஐ expose பண்ணிறதை விட, action permit பண்ணப்படலனு report பண்ண முடியும்.

---

## CHANGELOG

- v0.1 — Tamil (spoken) block added in parallel-bilingual format per locked academy register (Conversational Tanglish, professional tone; no நண்பர்களே/டேய்; Tamil numerals as words; "fictional" → உதாரணத்துக்கான). Mirrors EN FDE M02 U03 L02 v0.1. Technical identifiers (tool call, agent loop, idempotency, approval gate, A P I response, test double, etc.) kept in Latin.
