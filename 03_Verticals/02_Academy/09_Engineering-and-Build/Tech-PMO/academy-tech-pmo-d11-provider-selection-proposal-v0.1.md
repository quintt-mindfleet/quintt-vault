# D11 provider selection: proposal for Founder decision (v0.1)

Status: **proposal only. Not approved. No provider is selected by this document.**
Date: 2026-12-03. Prepared by Arena 1 for the Founder. Related: T05 scope D2, D11; plan row T05 and T17/T21; decision D-315 (India as the target for learner-data processing); decision D-040.

## 1. What "provider" means here

T05 decided login as email plus a one-time code, with no password and no identity provider (D2). The provider question is therefore the **outbound message service** that delivers verification codes, recovery codes and essential notices. It is not an identity provider. Local development keeps the simulator, which delivers only to the local channel (D1, D3).

The vault also records an open item: the **verification-delivery conflict** (academy-pmo-master-index-v0.1, the 2026-11-23 entry). This proposal does not resolve that conflict. It needs the Founder's decision.

## 2. Constraint from the vault

- D-315 (master index): India is the target for learner-data processing. The US/EU exception covers only fictional project processing. It does not extend automatically to learner data. Any exception needs separate review and approval.
- D-040: provider identity, terms, rights, processing location and data handling must be verified before use.
- A verification code is personal data (it is tied to an email address).

## 3. Candidate facts (checked 2026-12-03 from public sources; to be confirmed by the Founder or a qualified reviewer before any use)

| Candidate | India location for stored data | Notes |
|---|---|---|
| Amazon SES, `ap-south-1` (Mumbai) | Region available (API and SMTP endpoints listed by AWS). | Sending reputation is scoped per region. Production access is granted per region. Local guard refuses `AWS_*` variables; any SES use needs a guard change, which is a Founder decision. Uses AWS, which the Founder has said is discussed only after local tests pass. |
| Resend | No. Stored data is in the United States. Send regions are us-east-1, eu-west-1, sa-east-1 and ap-northeast-1. | Region controls sending, not storage (Resend GDPR page). |
| Postmark | No. Data hosted in the United States; no EU or India servers planned. | Source: SMTP.com comparison, Oct 2026. |
| SendGrid | No India location. EU residency needs Pro or Premier, an EU subuser and an EU IP. | Source: Nodion and SMTP.com, Oct–Nov 2026. |
| Mailgun | No. Regions are US, EU and Australia. | Source: Mailgun regions page. |

Finding: **Amazon SES in Mumbai is the only candidate found that offers an India region.** The other four would need a D-315 exception review before any learner data is sent to them.

These facts are from vendor pages and third-party summaries. Verify against each vendor's current data processing terms before selection.

## 4. Arena 1 recommendation

1. Require D-315 for the outbound message service: learner-related message data stored in India, unless the Founder approves a specific exception.
2. Shortlist **Amazon SES, Mumbai** as the only candidate that meets this without an exception. Selecting it means using an AWS account. The Founder has said AWS is discussed only after local tests pass, so this proposal asks only for the **selection**, not any account creation, deployment or credential handling. Integration waits until the local gate and the AWS discussion.
3. Do not add provider variables now. T05 forbids them, and the guard stays in force. If SES is selected, the Founder decides how the guard treats the `AWS_*` variables for that path, and the change is recorded as a separate task.
4. Keep the verification-delivery conflict open until this selection is recorded.

## 5. Decisions requested from the Founder

- **A.** Confirm D-315 applies to the outbound message service (Arena 1 reads it as applying).
- **B.** Choose one:
  - select Amazon SES in Mumbai as the candidate, with AWS account use deferred until after the local gate;
  - request a D-315 exception review for one of the US providers, with reasons;
  - defer the selection to the Gate 1 review.
- **C.** State how the local guard should treat the `AWS_*` variables if SES is selected.
- **D.** Confirm that an independent legal or privacy review is needed before selection (the vault requires qualified review for India processing and provider terms).

No provider is selected until the Founder records a choice in the vault.
