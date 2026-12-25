---
title: LinkedIn Analytics — Storage System README
type: system-readme
status: living
version: v1.0
canon_version: v1.0
last_updated: 2026-05-31
review_cycle: 180d
review_owner: cmopod
last_reviewed: 2026-12-24
review_triggers: [platform-change]
owner: Anand Ganesan (Founder & MD)
classification: Closed IP
access: founder-only
persona_routing:
  - cmopod
  - researchpod
related:
  - "[[Business-Sales-and-GTM-Blueprint-v1.0]]"
  - "[[AEO-GEO-AIO-Strategy-v1.0]]"
vault_path: "Quintuple-KB/02_Functions/06_Business-Sales-and-GTM/05_Market-Intelligence/linkedin/_README_LinkedIn-Analytics-System.md"
tags: [analytics, linkedin, system-readme, brand-intelligence, cmopod,
  closed-ip]
---

# LinkedIn Analytics — Storage System

Single source of truth for LinkedIn analytics. Internal-only
(`internal-exclude` / `internal`) — these data inform content strategy
and are **never published**.

## What this is

A **hybrid store**: raw tabular data in Excel, distilled insights in
Markdown. One pair per platform.

```
LinkedIn-Analytics/
  _README_LinkedIn-Analytics-System.md   <- this file
  Personal-Page/
    LinkedIn_Personal_RawData.xlsx       <- raw daily + snapshot tabs
    LinkedIn_Personal_Insights.md        <- dated insight time-series
  Company-Page/
    LinkedIn_Company_RawData.xlsx
    LinkedIn_Company_Insights.md
```

## Source file → tab mapping

**Personal** (`AggregateAnalytics_Anand Ganesan_*.xlsx`, 5 sheets):

| Source sheet | Workbook tab | Type |
|---|---|---|
| DISCOVERY | Discovery_Snapshots | snapshot |
| ENGAGEMENT | Engagement_Daily | daily |
| FOLLOWERS (total) | Followers_Snapshots | snapshot |
| FOLLOWERS (daily) | Followers_Daily | daily |
| TOP POSTS | TopPosts_ByEngagement / TopPosts_ByImpressions | snapshot |
| DEMOGRAPHICS | Demographics | snapshot |

> The three `AggregateAnalytics ... (1)/(2)` files you sent are the same
> export — only one is needed each week.

**Company** (three `.xls` files):

| Source file / sheet | Workbook tab | Type |
|---|---|---|
| content / Metrics | Content_Daily | daily |
| content / All posts | Posts | snapshot |
| followers / New followers | Followers_Daily | daily |
| followers / Location, Job function, Seniority, Industry, Company size | Followers_Demographics | snapshot |
| visitors / Visitor metrics | Visitors_Daily | daily |
| visitors / Location, Job function, Seniority, Industry, Company size | Visitors_Demographics | snapshot |

## The update model (weekly, rolling window)

Every row carries a **`_snapshot_date`** = the export's period-end date.
This is what makes weekly rolling exports safe to merge.

**Daily tabs** (`*_Daily`): each export re-states ~365 days. On update,
append the new rows, then **de-duplicate by `Date`, keeping the row with
the latest `_snapshot_date`** — LinkedIn revises the most recent days,
so the newest export is authoritative.

**Snapshot tabs** (totals, top posts, demographics): these are
point-in-time states. **Append a new dated block each week; never
overwrite.** History accumulates into a time-series you can trend.

**Insights `.md`**: add a new `## Snapshot <date>` block at the top of
each file. Never edit prior blocks.

## Standard weekly procedure

1. Founder drops the new exports into the chat / a known folder.
2. Agent loads the raw store, appends new rows with the new
   `_snapshot_date`, de-dups daily tabs, appends snapshot blocks.
3. Agent computes the period KPIs and adds a new dated insight block to
   each `*_Insights.md`, including week-over-week deltas.
4. Agent bumps `currency_stamp` / `last_updated` / `latest_snapshot` in
   frontmatter; confirms `yaml.safe_load` passes.
5. Agent reports what changed and proposes content-calendar
   adjustments. **Founder ratifies. Agent never publishes or commits.**

## Conventions

- Dates stored as exported (US `M/D/YYYY` in source; ISO in frontmatter).
- `Posted by` / named individuals in the company `Posts` tab are
  internal team — stored here, never surfaced in published content.
- Percentages kept as exported strings (e.g. `"< 1%"`).
- Currency/figures are internal analytics only.

## Baseline seeded

`2026-05-31`, window `2025-06-01 → 2026-05-31`. First weekly delta is
computable once a second snapshot is added.
