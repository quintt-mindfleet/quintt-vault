---
title: "Academy — Denial routing, pause and restart"
version: "0.1"
status: draft
---

# Denial routing, pause and restart

**Existing PMO items advanced:** BD-M02, BD-M11. Sources: [[academy-persona-denial-review-lifecycle-v1.0]]; [[academy-persona-pause-restart-safety-lifecycle-v1.0]]. Controlled authorities and later amendments prevail. This is a working design, not final design approval or implementation authority.

**Denial record and routing:** for each actual persona denial record a unique event, actor/persona, requested action and scoped resource reference, policy outcome, time, minimal context and correlation. Keep each event even if retries are grouped. Block the action and route the review through Nex to Founder; an organisation administrator or another Super Admin is not substituted for Founder. A failed routing or trace path never changes denial to permission. A withdrawn user request stops underlying work as required but does not erase required review.

**Decision:** record Founder's decision tied to the particular request separately from execution. It does not bypass consent or privacy, and an executor rechecks current authority and applicable constraints before any newly allowed action. Actual denial, user refusal, missing context and technical indeterminate are distinct categories; escalation must not incorrectly classify a genuine denial away.

**Pause/restart:** authorised scoped pause stops safely stoppable work, reports already-completed or externally uncertain effects and prevents new work in that scope; it cannot promise rollback of a remote effect. Restart requires Founder approval after review and rechecks authority, consent and dependencies. Neither conceptual pause nor queue implies an implemented kill switch. Unexecuted: repeated denials, routing outage, user withdrawal, unauthorized restart and in-flight payment. Open: queue capacity, retention, exact scope mechanics and incident response.
