---
title: "Academy Decision Case — Privacy, retention and provider evidence"
version: "0.1"
status: draft
---

# Privacy, retention and provider evidence

**Decision-preparation draft, not a decision or implementation authority.** The stated recommendation is for review, not an approved default. Controlled sources and later amendments prevail. Examples are synthetic and unexecuted; dates, amounts and actors are illustrative. Business choices need the authorised decision-maker, and privacy/legal matters require appropriate qualified input. No package, provider, development, product test or release is authorised.

## Decision boundary
[[academy-data-lifecycle-batch-v0.1|Data lifecycle designs]] and [[academy-retrieval-design-batch-v0.1|retrieval design]] define distinct source, derived, file, memory and audit records, but no universal retention period, legal basis, provider or legal conclusion. The India learner-data storage and AI-processing direction applies; the limited US/EU exception for fictional educational project processing is not blanket approval for learner data.

**Recommended preparation:** build a purpose-specific processing inventory before setting periods or using providers. Each row should have record owner; subjects; classification and fields; purpose; collection/use notice and applicable consent or other legal basis; storage and actual processing locations; recipients/subprocessors; access rules; retention trigger and proposed duration; holds, deletion/restore propagation; and evidence owner. Obtain appropriately qualified advice for the relevant facts and jurisdictions rather than assuming compliance from hosting location.

| Family | Particular question to resolve | Boundary |
|---|---|---|
| Identity and organisation | Verification evidence, withdrawn addresses and retention after sponsorship changes. | Do not disclose account existence or let organisation access unrelated personal data. |
| Payment and credit | Financial records, disputes, permitted recipients, statutory record obligations. | No arbitrary purge that defeats applicable lawful obligations. |
| Assessment submissions and recordings | Review access, exercise environment, challenge and retention. | Human independent assessment; answer keys and private notes remain protected. |
| Support and persona conversations | Case-purpose sharing, memory controls, sensitive material and review. | No blanket transfer to support, sponsor or model provider. |
| Source corpus and derived indexes | Rights, approval, withdrawal, provider copies, backups and restore quarantine. | Search result is not permission; deleted primary copy does not prove remote erasure. |
| Security and audit | Minimum event evidence, access and retention, required holds and incident review. | Avoid secrets/raw sensitive content; audit is not unrestricted staff search. |

**Owner/dependencies:** privacy/legal and data owners, Founder for business trade-offs, security/operations for implementation evidence. Unknown lawful basis or provider conditions cannot become permission by default; no durations or provider approval are set here.
