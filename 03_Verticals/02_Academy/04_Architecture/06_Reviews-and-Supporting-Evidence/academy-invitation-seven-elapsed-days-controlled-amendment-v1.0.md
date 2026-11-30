---
title: "Academy — Invitation seven elapsed days controlled amendment"
version: "1.0"
status: locked
---

# Founder-approved invitation duration calculation

## Decision and scope

D-009 retains the seven-day invitation duration and D-541 anchors the period to Academy issuing/queuing the invitation, not provider acceptance, delivery or opening. The Founder has now selected **exactly seven elapsed 24-hour periods** from that Academy issue/queue instant (D-547). For example, an invitation issued Monday at 3 pm reaches its expiry instant the following Monday at 3 pm, expressed in the same timezone. This is 168 elapsed hours; it is not a calendar-day cutoff.

Before-acceptance cancellation or expiry releases the reservation under the existing rules. A resend after expiry is a new invitation with fresh eligibility and availability checks and its own issue/queue instant. Queueing is not proof of provider acceptance or delivery; failed or delayed delivery does not automatically reset the clock. Current organisation authority, verification, payment, eligible recipient, selected entitlement and seat checks remain independent. Sponsored AG starts at that learner's valid acceptance, while FDE bundle validity starts at the eligible learner's deliberate FDE start under D-546; this decision does not change either programme clock.

## Details still requiring design and review

Trustworthy and durable issue-event evidence, representation and display timezone, exact acceptance at the expiry instant (inclusivity), ordering of concurrent acceptance/expiry/cancellation, delivery failure/recovery, exception/extension policy, notices, migration and any lawful terms remain open. Seven elapsed 24-hour periods do not select a one-year anniversary convention. No queue technology, provider guarantee, automatic extension, endpoint, code, test or release is authorised. Legal, privacy, security, accessibility and operational review remain independent.

## Candidate checks — not executed

1. An invitation issued at 15:00 on Monday reaches its expiry instant at 15:00 the following Monday in the same timezone.
2. A queued invitation is delayed or not delivered: the interval still runs from its issue/queue instant; do not claim delivery or silently restart it.
3. A cancelled or expired unaccepted invitation releases its reservation under existing conditions; resend after expiry is a new invitation with fresh checks and its own issue instant.
4. An acceptance coincides with expiry or cancellation: produce one consistent authorised result, but do not invent an inclusive/exclusive boundary before it is decided.
5. A retry or repeated delivery must not create a fresh issue instant for the same invitation unless an independently authorised new invitation is actually created.

These are design cases, not test results. Prior unselected calendar-versus-elapsed alternatives and conflicting timing wording in older documents are historical at this scope; this amendment governs. Controlled successors preserve earlier versions.
