---
name: resource_adequacy_extreme_heat_ciso
description: Grid failure pattern — resource adequacy extreme heat in CAISO (California) (CISO)
version: 1.0.0
generated: 2026-03-15 18:12 UTC
metadata:
  hermes:
    tags: [grid, ciso, resource_adequacy_extreme_heat, critical-infrastructure]
    category: grid
---

# Resource Adequacy Extreme Heat — CAISO (California)

## When to apply

Use this skill when a new incident arrives for balancing authority **CISO**
with root cause matching **resource adequacy extreme heat**.

Severity thresholds seen historically: 9 CRITICAL, 5 HIGH
MW deviation range: 4243 – 7137 MW (median 6124 MW)
Duration range: 4.0 – 10.0 hours

## Historical record

**14 incidents** on record for this pattern in CAISO (California).
Date range: 2020-08-10 to 2020-08-23

Severity breakdown: 9 CRITICAL, 5 HIGH
Inference method: 14 nerc_verified

NERC-verified anchor events:
- **2020 California Heat Wave** — 2020-08-23 — 7137 MW deviation
- **2020 California Rolling Blackouts** — 2020-08-18 — 6894 MW deviation

### Recent events (last 5)

| Incident ID | Date | Severity | MW Deviation | Duration |
|-------------|------|----------|--------------|----------|
| EBA-CISO-20200823-001 | 2020-08-23 | HIGH | 7137 MW | 10.0h |
| EBA-CISO-20200822-001 | 2020-08-22 | HIGH | 6708 MW | 7.0h |
| EBA-CISO-20200821-001 | 2020-08-21 | HIGH | 6117 MW | 7.0h |
| EBA-CISO-20200820-001 | 2020-08-20 | HIGH | 6130 MW | 7.0h |
| EBA-CISO-20200819-001 | 2020-08-19 | HIGH | 5722 MW | 5.0h |

## Unimplemented fixes

> ⚠ 2 distinct unimplemented fixes on record for this pattern.

- **Accelerated import capacity expansion**
  Recommended after 5 occurrence(s). Latest: 2020-08-23. **No implementation record in dataset.**
- **Battery storage procurement timeline**
  Recommended after 9 occurrence(s). Latest: 2020-08-18. **No implementation record in dataset.**

## Watch signals

No risk notes recorded.

## Customers affected

Total reported across all events: 8,450,000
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
