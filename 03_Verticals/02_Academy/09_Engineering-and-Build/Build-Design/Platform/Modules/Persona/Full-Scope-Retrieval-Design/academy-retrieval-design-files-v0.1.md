---
title: "Academy Full-Scope Retrieval — File, evidence and asset boundaries"
version: "0.1"
status: draft
---

# File, evidence and asset boundaries

**Working design, not implementation authority.** [[academy-corpus-and-persona-knowledge-boundary-v1.2|Locked corpus v1.2]], [[academy-l2-corpus-admission-and-scoped-retrieval-v1.0|L2 admission and retrieval]], [[academy-authorization-architecture-v1.6|authorisation architecture]] and later controlled amendments prevail. Source families below are candidates for individually approved purposes, not blanket ingestion or new permission. Unknown approval, classification, policy or access fails closed. No provider, embedding model, index, package, deployment or development is selected. Scenarios are unexecuted.

## Separate object lifecycle
An owning module authorises a specific upload intent for actor, purpose, subject, permitted type/size and bounded destination; exact formats, size and scanning policy remain open. On receiving bytes, keep untrusted files unavailable until required validation and scanning are completed under a selected policy. An upload or successful scan alone is not assessment submission, human review or approved publication. The domain separately finalises its evidence record and version against its own rules; incomplete or unknown outcomes remain pending/reconcilable.

For read or transformation, evaluate the owner record and independent file/storage boundary against current identity, task, subject, relationship, version and purpose. An object key, database row or index hit is not an access grant. Prevent unrestricted object listing and leaked filenames or metadata. Transform only source types, evidence and purposes explicitly approved; generated transcript, thumbnail, embedding or cache inherits appropriate classification and independent access controls.

Signed URLs are a possible mechanism, not a decision. A bearer URL can remain usable until expiry or explicit invalidation and may be copied; a design requiring immediate revocation cannot assume the signature rechecks policy. Evaluate short lifetime, bounded object/method, access proxy or other enforceable revocation and monitor actual provider capabilities. Do not issue a link if the applicable requirement cannot be met. Object content already downloaded or sent to a provider cannot be recalled.

Record integrity, source version, scan status, ownership and deletion/hold references without indiscriminate content logging. Isolate abandoned uploads and reconcile against legitimate domain records; cleanup requires a retention/hold check. Apply S3 direction only where suitable and selected later; location, encryption, credentials, scanning and file-access architecture remain open.

**Unexecuted probes:** revoked learner follows a previously issued URL; uploaded ZIP is quarantined; authorised assessor attempts another organisation's recording; restored file is linked to withdrawn evidence. Deny or hold wherever the required independent check is absent.

**Open:** file malware and content inspection, revocation guarantee, finalisation and orphan policy, provider/location, retention, encryption and operational ownership.
