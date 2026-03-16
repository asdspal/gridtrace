---
name: equipment_failure_protection_system_nyis
description: Grid failure pattern — equipment failure protection system in New York ISO (NYIS)
version: 1.0.0
generated: 2026-03-15 18:12 UTC
metadata:
  hermes:
    tags: [grid, nyis, equipment_failure_protection_system, critical-infrastructure]
    category: grid
---

# Equipment Failure Protection System — New York ISO

## When to apply

Use this skill when a new incident arrives for balancing authority **NYIS**
with root cause matching **equipment failure protection system**.

Severity thresholds seen historically: 9 HIGH
MW deviation range: 3321 – 5240 MW (median 5098 MW)
Duration range: 3.0 – 10.0 hours

## Historical record

**9 incidents** on record for this pattern in New York ISO.
Date range: 2019-07-09 to 2019-07-17

Severity breakdown: 9 HIGH
Inference method: 9 nerc_verified

NERC-verified anchor events:
- **2019 NYC ConEd Blackout** — 2019-07-17 — 3925 MW deviation

### Recent events (last 5)

| Incident ID | Date | Severity | MW Deviation | Duration |
|-------------|------|----------|--------------|----------|
| EBA-NYIS-20190717-001 | 2019-07-17 | HIGH | 3925 MW | 4.0h |
| EBA-NYIS-20190716-001 | 2019-07-16 | HIGH | 5132 MW | 6.0h |
| EBA-NYIS-20190715-001 | 2019-07-15 | HIGH | 5175 MW | 7.0h |
| EBA-NYIS-20190714-001 | 2019-07-14 | HIGH | 5179 MW | 8.0h |
| EBA-NYIS-20190713-001 | 2019-07-13 | HIGH | 5098 MW | 10.0h |

## Unimplemented fixes

- **Automatic load transfer switching**
  Recommended after 9 occurrence(s). Latest: 2019-07-17. **No implementation record in dataset.**

## Watch signals

No risk notes recorded.

## Customers affected

Total reported across all events: 648,000
Maximum single event: 72,000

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
