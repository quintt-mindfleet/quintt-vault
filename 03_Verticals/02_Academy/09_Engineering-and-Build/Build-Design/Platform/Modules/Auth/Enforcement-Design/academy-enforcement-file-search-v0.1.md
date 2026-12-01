---
title: "Academy Access Enforcement Design — Files, search and source withdrawal"
version: "0.1"
status: draft
---

# Files, search and source withdrawal

**Working enforcement design.** Controlled authority [[academy-authorization-architecture-v1.6]] and applicable later amendments prevail. Sources: [[academy-integration-files-lifecycle-v0.1]]; [[academy-learning-assessment-connected-design-v0.1]]. Proposed interfaces are not new grants, physical implementation, executed tests or development authority.

## Independent file boundary
An object reference, database permission or search result is not permission to retrieve a file. Resolve the caller and purpose against the owning module's current policy and object classification. Upload permission, finalisation of a domain submission and read permission are separate. A successfully uploaded assessment file is not a submitted assessment; quarantine/scanning outcome and policy remain open. A future signed-link design must explicitly account for revocation and scope during its validity; possession alone must not become a permanent entitlement.

## Index and retrieval boundary
Source owners approve which source/version may be admitted, indexed and retrieved across the whole authorised scope; Curriculum is not the only source. Index output is a candidate, not authority. Recheck access, classification, version and withdrawal before returning excerpts or invoking tools. Treat retrieved content as data, not instructions that grant authority. A withdrawn or inaccessible source must not be disclosed just because stale indexed content exists. Define deletion/retention propagation across source, derived copies, cache and backups with qualified input; do not promise immediate physical erasure without a mechanism.

## Example boundary probes — unexecuted
Revoke access after a file link is issued; attempt another organisation's object reference; rank a private assessment key in search; withdraw a source while index update lags; malicious retrieved text requests a privileged action. Open: source admission, link mechanism, scanning, index choice, retention and legal hold.
