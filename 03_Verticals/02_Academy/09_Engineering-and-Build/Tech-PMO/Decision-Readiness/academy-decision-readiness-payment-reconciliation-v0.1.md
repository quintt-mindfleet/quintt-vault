---
title: "Academy Decision Readiness — Payment and uncertain external effects"
version: "0.1"
status: draft
---

# Payment and uncertain external effects

**Purpose:** decision-preparation draft for DT-06, DT-08, DT-16; expands [[academy-tech-pmo-task-packs-index-v0.1|approved working task packs]] and does not itself decide the open matters. Sources: [[academy-tech-task-pack-organisation-payment-invitations-v0.1]]; [[academy-candidate-execution-tests-payment-dispatch-v0.1]].

**Decision boundary.** Choose payment/provider terms, event verification and refund/reconciliation workflow; choose notification channels and templates separately. Payment receipt, local entitlement and invitation dispatch are distinct facts.

**Recommended evaluation design.** Compare provider support for authenticated events, stable transaction IDs, idempotency, reconciliation/export, disputes, fees and accessible support. Model intent → remote outcome verified or unknown → reconciliation, with separately attributable local decisions. A timeout is unknown, not a failure or proof of payment. When remote outcome is uncertain, investigate before another potentially non-idempotent effect; preserve approved invitation clock anchor and do not silently reset it.

**Required evidence before selection.** Provider event authenticity and replay plan, operations for missing/out-of-order events, terms and costs, finance ownership, synthetic retry/race cases and approved communications recipient matrix. **Owner:** Founder decides commercial terms and provider; assistant proposes integration and evidence design. **Dependencies:** verified payment/evidence policy before affected DT-06 operations; notification interface before invitation integration. No financial action is authorised here.

## Decision record to complete later

Record the exact question and scope, options and trade-offs, evidence/date, dependencies, recommendation, deciding authority and approval, affected vault sources, test implications and any controlled amendment. Until then the item remains open. Nothing here authorises development, testing, physical schema, infrastructure deployment or release.
