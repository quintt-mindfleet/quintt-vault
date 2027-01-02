---
title: "Institutional Data Processing Addendum (DPDP)"
type: legal-instrument
status: living
ratified_by: Anand Ganesan (Founder & MD)
ratified_date: 2026-12-26
version: v1.1
last_updated: 2026-12-26
review_cycle: 180d
review_owner: legalpod
last_reviewed: 2026-12-25
review_triggers: [dpdp-rules, sub-processor-change, college-mou-change]
owner: Anand Ganesan (Founder & MD)
function: 08_Legal-and-Governance
classification: Closed IP
access: internal-and-counterparties
persona_routing:
  - legalpod
  - salespod
related:
  - "[[privacy-notice-v1.0]]"
  - "[[college-mou-v1.0]]"
  - "[[decision-record-v1.0]]"
instrument_state: 3
applies_to: [institutional]
cadence: "reviewed on any DPDP development, and annually"
measure: "every institutional instrument signed with this addendum attached"
vault_path: "Quintuple-KB/02_Functions/08_Legal-and-Governance/04_Data-Privacy/institutional-dpdp-addendum-v1.0.md"
tags: [legal, dpdp, dpdp-act, addendum, institutional, instrument]
---

# Institutional Data Processing Addendum

> **APPROVED — 26 December 2026.** State 3 of 4. Attaches to [[college-mou-v1.0]] and to the organisation agreement. Applies decision **D-01 option A**: the institution is the Data Fiduciary, Quintuple is the Data Processor.

**This addendum is the clause that institutional legal teams actually read.** It is written to be signed without redlines, and where we accept an obligation we can actually meet, it says so plainly.

---

## 1. Roles

1.1 The **Institution** is the Data Fiduciary for personal data of its students, faculty and staff processed under the Principal Agreement. It determines the purposes and means of processing.

1.2 **Quintuple** is the Data Processor. It processes that data only on the Institution's documented instructions, including as set out in this addendum, unless required otherwise by law — in which case it tells the Institution first, unless the law forbids it.

1.3 Each party complies with the Digital Personal Data Protection Act, 2023 and the rules made under it.

## 2. What is processed

| Item | Detail |
|---|---|
| **Data subjects** | Students enrolled in the Programme · faculty nominated by the Institution · Institution staff named as coordinators |
| **Categories** | Name, student or roll identifier, institutional email, cohort and attendance records, assessment submissions and scores, certificate records |
| **Purpose** | Delivery of the Programme, assessment, certification, and reporting to the Institution on its own cohort |
| **Duration** | The Term of the Principal Agreement, plus the deletion period in §8 |
| **Special categories** | None. Quintuple does not seek sensitive personal data and the Institution must not send it |

## 3. Quintuple's obligations

Quintuple will:

1. process only as instructed, and not for its own purposes — including not for product analytics that identify individuals;
2. keep the data confidential, and restrict access to personnel who need it to deliver the Programme;
3. implement the security measures in §5;
4. notify the Institution of a personal data breach without undue delay, and in any event **within 72 hours** of becoming aware, with the information in §6;
5. assist the Institution in responding to data principal requests under the Act, at the Institution's cost where the request is unusual or repetitive;
6. not engage a sub-processor except as permitted in §4;
7. return or delete the data at the end of the Term, per §8;
8. make available the information needed to demonstrate compliance, per §9.

## 4. Sub-processors

4.1 The Institution authorises the sub-processors listed in Schedule B, all of which process data in India.

4.2 Quintuple will give **30 days' notice** of a new sub-processor or a change to one, and the Institution may object on reasonable data-protection grounds. If the objection cannot be resolved, the Institution may terminate the affected part of the Principal Agreement without penalty.

4.3 Quintuple remains liable to the Institution for its sub-processors' performance of these obligations.

## 5. Security

5.1 Encryption in transit and at rest. 5.2 Role-based, least-privilege access, logged. 5.3 Separation of institutional data from other tenants and from website systems. 5.4 Backups with tested restore. 5.5 Personnel bound by confidentiality. 5.6 A written incident response procedure.

**What this addendum does not promise:** a certification we do not hold. There is no ISO 27001 certificate and no SOC 2 report. If the Institution requires one, that is a commercial conversation with a date, not a clause we sign today.

## 6. Breach notification

A notification under §3.4 states, to the extent then known: what happened and when · the categories and approximate number of data subjects affected · the likely consequences · what Quintuple has done and proposes to do · a point of contact. Where information is not yet available, it is provided in phases without further delay.

Quintuple does not notify the Institution's data subjects, or any regulator, on the Institution's behalf, except where the law requires Quintuple to notify directly.

## 7. Students under 18

7.1 Where the cohort includes students under 18, the **Institution** obtains verifiable parental consent as the Act requires, and warrants that it has done so before any such student's data reaches Quintuple.

7.2 Quintuple does not carry out **behavioural monitoring or targeted advertising** directed at any data subject under 18, and configures the Programme so that individual profiling features are not applied to them.

7.3 On notice from the Institution that consent has been refused or withdrawn for a student, Quintuple deletes that student's data within **7 days**.

## 8. Return and deletion

8.1 At the end of the Term, and on written request at any time, Quintuple returns the Institution's data in a structured export and deletes it from production systems within **30 days**.

8.2 Deletion does not extend to backups beyond their rotation cycle, which is **35 days**, or to records Quintuple must retain by law, which are limited to certificate issuance records and statutory tax records. Those are retained under §9.3.

## 9. Audit and reporting

9.1 Once per year, and on any breach, Quintuple provides a written compliance summary answering the questions in Schedule C.

9.2 On-site audit is available **once per year**, on 30 days' notice, during business hours, at the Institution's cost, subject to confidentiality and to not compromising other tenants' data.

9.3 Quintuple maintains records of processing sufficient to demonstrate compliance, for the Term plus three years.

## 9A. Publication of aggregate outcomes

**9A.1 Authorisation.** The Institution authorises Quintuple to publish, for each cohort delivered under the Principal Agreement, a **de-identified outcome dataset** comprising: the number of learners enrolled, completed, assessed and placed; the median and interquartile range of assessment scores; and the salary bands of placed learners, expressed as bands and never as exact figures.

**9A.2 What it may not contain.** No student-level record, no identifier of any kind, and **no combination of fields from which an individual could reasonably be re-identified.** Where a cohort is **25 learners or fewer**, no placement figure is published: a small cohort plus a placement count identifies people. *(25 is the design default, not a legal requirement — the Founder may move it.)*

**9A.3 Timing and review.** Publication within **60 days** of cohort completion, after the Institution has had **15 days** to review the draft. **The Institution may correct factual error and may not veto the result.** A publication right the customer can suppress on grounds of outcome is not a publication right, and the dataset is worthless without it.

**9A.4 Whole, or not at all.** A cohort that is measured is published whether the outcome is good or poor. **Selective publication would destroy the only asset this clause creates**, and the first institution to notice would be entitled to say so publicly.

**9A.5 Withdrawal.** The Institution may withdraw this authorisation for **future** cohorts on 90 days' written notice. Withdrawal does not recall or amend a dataset already published.

**9A.6 Why this clause exists at all.** Without it, Quintuple is a Processor that may not repurpose the Institution's data for its own purposes — and publishing a category-defining dataset is a purpose. **This clause converts a breach into a licensed act, and it makes the dataset verifiable**, because the Institution that taught the cohort stands behind the numbers. See `Category-and-Buyer-Definition-v1.0` §2A.3.

## 10. Liability

10.1 Liability under this addendum is subject to the limitation in the Principal Agreement's liability clause, save that the carve-out for a personal data breach applies at the multiple stated there.

10.2 Each party is responsible for its own breach of the Act. Quintuple is not liable for the Institution's failure to obtain consent, or for processing carried out on instructions the Institution was not entitled to give.

## 11. Term

This addendum runs with the Principal Agreement and survives termination for as long as Quintuple holds the Institution's data.

## 12. Governing law

Indian law. Courts at Chennai, Tamil Nadu, in accordance with the Principal Agreement.

---

## Schedule B — Sub-processors

| Sub-processor | Function | Location |
|---|---|---|
| Amazon Web Services | Hosting and storage | India — `ap-south-1` |
| Supabase | Platform database | India — `ap-south-1` |
| Razorpay | Fee collection | India |
| `[Email delivery — confirm]` | Transactional email | India |

## Schedule C — Annual compliance summary

1. Where institutional data is stored, and confirmation that it stays in India.
2. Access control: who can see student records, and how that is reviewed.
3. Breach register: incidents in the period, and their resolution.
4. Sub-processor list, with changes since the last summary.
5. Deletion log: requests received and closed, with dates.
6. Confirmation that no under-18 profiling was enabled.

## Clause map

| Clause | Carries | Depends on |
|---|---|---|
| §1 | Processor framing | **D-01 (decision A)** |
| §3.4 | 72-hour breach duty | Operable incident process |
| §5 | Security posture | Actual architecture; no certification claimed |
| §7 | Minors | **D-04 (decision A)** |
| §8 | Deletion | Backup rotation of 35 days |
| **§9A** | **Outcome publication** | **Category-and-Buyer-Definition §2A.3 — the whole category claim** |

## Open questions for the firm

1. Whether the 72-hour notification standard should follow the Act's phrasing or a fixed clock.
2. Whether §9.1's annual summary satisfies a fiduciary's oversight duty, or whether it must be more frequent.
3. Whether §10.2 is enough to keep consent failures on the Institution's side of the line.
4. **Whether §9A is valid as an instruction under s.8(3).** The Act permits a Processor to act on documented instructions; it does not say whether publishing derived aggregates is an instruction a Fiduciary may lawfully give. **The clause is drafted on the basis that it is, and the firm should say so in writing before the first platform contract is signed.** If it is not, the dataset must be published by the Institution, and Quintuple becomes a supplier of the numbers rather than the publisher — a materially weaker position.
