---
name: resource_adequacy_extreme_heat_banc
description: Grid failure pattern — resource adequacy extreme heat in Balancing Authority of Northern California (BANC)
version: 1.0.0
generated: 2026-03-15 18:12 UTC
metadata:
  hermes:
    tags: [grid, banc, resource_adequacy_extreme_heat, critical-infrastructure]
    category: grid
---

# Resource Adequacy Extreme Heat — Balancing Authority of Northern California

## When to apply

Use this skill when a new incident arrives for balancing authority **BANC**
with root cause matching **resource adequacy extreme heat**.

Severity thresholds seen historically: 9 CRITICAL
MW deviation range: 459 – 782 MW (median 680 MW)
Duration range: 6.0 – 11.0 hours

## Historical record

**9 incidents** on record for this pattern in Balancing Authority of Northern California.
Date range: 2020-08-10 to 2020-08-18

Severity breakdown: 9 CRITICAL
Inference method: 9 nerc_verified

NERC-verified anchor events:
- **2020 California Rolling Blackouts** — 2020-08-18 — 582 MW deviation

### Recent events (last 5)

| Incident ID | Date | Severity | MW Deviation | Duration |
|-------------|------|----------|--------------|----------|
| EBA-BANC-20200818-001 | 2020-08-18 | CRITICAL | 582 MW | 6.0h |
| EBA-BANC-20200817-001 | 2020-08-17 | CRITICAL | 570 MW | 6.0h |
| EBA-BANC-20200816-001 | 2020-08-16 | CRITICAL | 722 MW | 8.0h |
| EBA-BANC-20200815-001 | 2020-08-15 | CRITICAL | 782 MW | 7.0h |
| EBA-BANC-20200814-001 | 2020-08-14 | CRITICAL | 680 MW | 8.0h |

## Unimplemented fixes

- **Battery storage procurement timeline**
  Recommended after 9 occurrence(s). Latest: 2020-08-18. **No implementation record in dataset.**

## Watch signals

No risk notes recorded.

## Customers affected

Total reported across all events: 7,200,000
Maximum single event: 800,000

## Recovery steps

*This section is populated as remediation logs are fed into GridTrace.*
*After each resolved incident, patch this skill with the steps that restored service.*

## Reasoning shortcuts

*Written by GridTrace during live sessions. Empty on first ingestion — grows with use.*
*Each entry documents a non-obvious reasoning path discovered during a real query.*
*Update using skill_manage patch action after each session that reveals a faster path.*

Example format:
- [YYYY-MM-DD] Broadening across BAs added context when local count was < 3.
- [YYYY-MM-DD] mw_deviation > 15000 MW always correlates with a nerc_label — check that first.

## Notes

- Do not fabricate recovery steps. Only document what has been confirmed in incident reports.
- When a new incident matches this pattern, lead with the unimplemented fix(es) above.
- Cross-reference with other BA skills for the same root cause to detect systemic patterns.
- The "## Reasoning shortcuts" section is owned by the agent — do not edit manually.
