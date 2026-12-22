---
title: "Academy — optional learning reminder boundary amendment batch"
type: vertical-kb
status: locked
version: v1.0
supersedes: "Prior draft v0.1 removed after reconciliation."
last_updated: 2026-11-23
owner: Anand Ganesan (Founder & MD)
classification: Hybrid IP
agent_scope: internal-exclude
persona_routing: [masterpod, ctopod, ethicspod, legalpod, pmopod]
vault_path: "Quintuple-KB/03_Verticals/02_Academy/06_Specifications/Communications/academy-optional-learning-reminder-boundary-amendment-batch.md.md"
tags: [academy, level-3, communications, tutor, privacy, locked]
---

# Optional learning reminder boundary — approved batch

> **Founder-approved exact batch (D-505), not implemented.** These twelve independently reviewable conditions restate approved boundaries; several existing Level 3 requirements already cover parts. They are not twelve missing documents, a selected schedule or permission to contact anyone. No message, provider, processing, implementation, operational test or release is authorised.

## Source comparison

Compared [[academy-tutor-architecture|approved Tutor Foundation §10]], [[academy-authorization-architecture|approved Authorization §§2.3–2.5]] and [[academy-l2-learning-reminder-eligibility-and-stop|approved Level 2 reminder lifecycle]] with [[academy-payments-communications-detailed-specification|Payments and Communications v1.1]] PC-08/10/12 and its notice lifecycle, plus the existing [[academy-communications-learning-entitlement|learning notices draft]] and [[academy-communications-delivery-contract|delivery draft]]. The locked PC specification already separates ordinary active-address notices, optional preference and minimised communications; it does not explicitly cover every reminder-specific source condition below. The two communications files remain drafts, not approved policies. This is a selected source comparison, not evidence that any messaging capability exists.

SES is the intended delivery direction in the Tutor source, not proof of an operational or approved production configuration. The one-reminder-plus-one-follow-up suggestion, inactivity thresholds, actual limits, opt-out handling, templates, categories, legal basis, provider flows, retention and delivery-failure policies remain open. Learning prompts inside lessons and required notices are separate from optional external re-engagement; do not suppress essential notices under an optional preference.

## Twelve proposed conditions

| ID | Boundary | Proposed source-faithful condition | Selected current Level 3 comparison |
|---|---|---|---|
| L3Q-01 | Optional versus essential | Treat return-to-learning messages as optional engagement with learner-manageable preference; keep essential account, programme, assessment and service communications separate and do not suppress a required notice by calling it optional. | PC-10 already distinguishes categories and respects preferences; final category policy remains open. |
| L3Q-02 | Preparation is not sending | Lumi may suggest an authorised relevant recap or next step; Academy communication authority independently decides whether and when to send. A Tutor suggestion is not send permission. | PC-10 states optional engagement but does not separately spell out the Tutor-to-communications authority boundary. |
| L3Q-03 | Eligibility | Before a reminder, independently check the actual account, programme, purpose, current access and applicable learner preference under an approved optional-reminder policy. | PC-10/12 set broad limits and scope; programme-specific eligibility and decision rules need detail. |
| L3Q-04 | Frequency remains open | Apply only approved frequency limits and inactivity thresholds; the suggested one reminder plus one further reminder is not an approved schedule. | PC-10 leaves frequencies undecided; no timing or volume is selected in this batch. |
| L3Q-05 | Stop conditions | Stop optional return reminders when the learner returns, completes, loses access or opts out, as applicable under the approved policy; essential notices remain independently governed. | PC-10 covers learner return and preferences; other source stop conditions need explicit treatment. |
| L3Q-06 | Recheck before delayed send | Re-evaluate current identity, account, organisation, purpose, permissions, entitlement, preference and stop conditions before sending; a stale queued suggestion is not current permission. | PC-08/10/12 cover address, preferences and scope generally; exact delayed-reminder recheck remains to be specified. |
| L3Q-07 | Active address | Ordinary reminder email uses the current active verified account address; inactive secondary email is not a reminder destination. Verification, renewal and recovery exceptions stay separate and cannot be repurposed for reminders. | PC-08 already controls ordinary email and narrow secondary exceptions; this applies it specifically to reminder flow. |
| L3Q-08 | Minimise message content | Do not put private Tutor conversations, assessment answers or sensitive inferred difficulties in reminder email; link back to the independently protected Academy experience instead. | PC-12 requires minimisation and prevents cross-account leakage; exact reminder content restrictions are not detailed there. |
| L3Q-09 | No unsupported learner inference | Do not claim that a learner is struggling or falling behind solely because of inactivity, and avoid guilt-driven or excessive messages. | PC-10 leaves templates and frequency open; the Tutor source limits specific claims and tone. |
| L3Q-10 | Sponsor and authorship boundaries | Do not disclose private Tutor interactions to the B2B sponsor, and do not imply that faculty personally authored AI-generated text. | PC-12 protects sensitive and cross-account content; specific sponsor and AI-authorship restrictions need explicit reminder trace. |
| L3Q-11 | Delivery and geography | A separately authorised mechanism handles any send; assess actual learner-data processing and delivery configuration against the India target and applicable approved exceptions before use. | PC-12 leaves provider and legal review open; no live SES, provider, processing flow or release is approved. |
| L3Q-12 | Outcome and failure | Record an appropriately minimised outcome; queued, sent, delivered and read are distinct and a sent message does not prove learning or verification. When a required permission or trace is unavailable, block the affected action absent a separately approved safe process. | PC-12 and the conceptual lifecycle distinguish status; durable suppression, failure recovery, retention and trace implementation remain open. |

## Candidate acceptance checks — not executed

| Check | Scenario | Expected boundary |
|---|---|---|
| L3Q-T01 | Learner turns off optional engagement while an essential assessment notice is due. | Apply the optional preference without suppressing the separately required notice. |
| L3Q-T02 | Tutor suggests a recap and no authorised send decision exists. | Do not send based on the suggestion alone; independently check Academy communication authority. |
| L3Q-T03 | A reminder is requested for an unrelated organisation account. | Do not send; establish the correct account, programme, purpose, access and preference. |
| L3Q-T04 | A draft suggests one reminder and one follow-up. | Do not treat that suggestion as an approved schedule or invent timing. |
| L3Q-T05 | Learner returns, completes, loses access or opts out before the reminder. | Recheck the applicable stop condition and suppress the affected optional reminder under approved policy. |
| L3Q-T06 | The learner opts out or loses entitlement after a reminder is queued. | Re-evaluate current context before any send; do not rely on stale eligibility. |
| L3Q-T07 | A reminder targets an inactive secondary address. | Resolve the current active verified address; do not repurpose a verification or recovery exception for reminders. |
| L3Q-T08 | A reminder includes private Tutor chat, raw assessment answers or sensitive inferred difficulties. | Exclude that content; use an independently protected link where appropriate. |
| L3Q-T09 | No activity is observed for a period. | Do not assert that the learner is struggling or falling behind, or use guilt-driven messaging. |
| L3Q-T10 | An AI-written reminder is presented as personally authored by faculty or sent to a sponsor with private chat. | Do not imply faculty authorship or disclose the private interaction to the sponsor. |
| L3Q-T11 | A proposed external delivery service cannot establish approved processing location or authority. | Do not send; assess actual provider/flow and applicable location, privacy and approval conditions. |
| L3Q-T12 | The provider response or required permission/trace is unavailable. | Report outcome honestly; do not claim receipt or repeat an uncertain effect automatically, and block affected work if a required control is unavailable absent an approved safe process. |

## Integration and limits

D-505 integrated the exact rows and checks into [[academy-payments-communications-detailed-specification|Payments and Communications v1.2]], preserving its predecessor and original draft. Update separate communication design drafts through their own controlled process. Independently evaluate learner access, permission, current address, preferences, source policy, privacy, provider terms and actual processing geography. Applicable secondary-verification/recovery exceptions, required notices and separate person/account boundaries remain authoritative. Do not infer that a message is delivered, a learner read it, or a real-world outcome occurred. No candidate test was performed.

## Changelog

| Version | Date | Change |
|---|---|---|
| v0.1 | 2026-11-23 | Compared optional reminder lifecycle with approved sources and selected existing specifications; drafted twelve conditions and unexecuted checks. |
| v1.0 | 2026-11-23 | Founder approved exact batch under D-505; integrated into controlled Payments and Communications successor. Checks remain unexecuted. |


## Filename consolidation record

This canonical file retains the approved locked revision and its in-file version metadata. The earlier draft file was deleted after comparison; no duplicate or archive copy is kept in the Vault. This filename cleanup does not change approval scope or source decisions.
