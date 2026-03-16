---
name: relay_or_equipment_trip_banc
description: Grid failure pattern — relay or equipment trip in Balancing Authority of Northern California (BANC)
version: 1.0.0
generated: 2026-03-15 18:12 UTC
metadata:
  hermes:
    tags: [grid, banc, relay_or_equipment_trip, critical-infrastructure]
    category: grid
---

# Relay Or Equipment Trip — Balancing Authority of Northern California

## When to apply

Use this skill when a new incident arrives for balancing authority **BANC**
with root cause matching **relay or equipment trip**.

Severity thresholds seen historically: 30 CRITICAL
MW deviation range: 526868 – 1627660 MW (median 1061340 MW)
Duration range: 1.0 – 1.0 hours

## Historical record

**30 incidents** on record for this pattern in Balancing Authority of Northern California.
Date range: 2019-04-08 to 2019-05-20

Severity breakdown: 30 CRITICAL
Inference method: 30 rule_inferred

No NERC-verified anchor events for this pattern.

### Recent events (last 5)

| Incident ID | Date | Severity | MW Deviation | Duration |
|-------------|------|----------|--------------|----------|
| EBA-BANC-20190520-001 | 2019-05-20 | CRITICAL | 1116632 MW | 1.0h |
| EBA-BANC-20190519-001 | 2019-05-19 | CRITICAL | 582924 MW | 1.0h |
| EBA-BANC-20190518-001 | 2019-05-18 | CRITICAL | 558399 MW | 1.0h |
| EBA-BANC-20190516-001 | 2019-05-16 | CRITICAL | 868640 MW | 1.0h |
| EBA-BANC-20190515-001 | 2019-05-15 | CRITICAL | 1395754 MW | 1.0h |

## Unimplemented fixes

- **Protection system coordination review and relay settings audit**
  Recommended after 30 occurrence(s). Latest: 2019-05-20. **No implementation record in dataset.**

## Watch signals

- Sharp short-duration drop consistent with automatic protection operation

## Customers affected

Customer impact not reported in dataset (field is 0.0 for unreported, not unaffected).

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
