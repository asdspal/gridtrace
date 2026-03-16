---
name: fuel_supply_cold_weather_repeat_pjm
description: Grid failure pattern — fuel supply cold weather repeat in PJM Interconnection (PJM)
version: 1.0.0
generated: 2026-03-15 18:12 UTC
metadata:
  hermes:
    tags: [grid, pjm, fuel_supply_cold_weather_repeat, critical-infrastructure]
    category: grid
---

# Fuel Supply Cold Weather Repeat — PJM Interconnection

## When to apply

Use this skill when a new incident arrives for balancing authority **PJM**
with root cause matching **fuel supply cold weather repeat**.

Severity thresholds seen historically: 2 HIGH
MW deviation range: 14968 – 17989 MW (median 16478 MW)
Duration range: 3.0 – 6.0 hours

## Historical record

**2 incidents** on record for this pattern in PJM Interconnection.
Date range: 2022-12-22 to 2022-12-23

Severity breakdown: 2 HIGH
Inference method: 2 nerc_verified

NERC-verified anchor events:
- **2022 Winter Storm Elliott** — 2022-12-23 — 17989 MW deviation

### Recent events (last 5)

| Incident ID | Date | Severity | MW Deviation | Duration |
|-------------|------|----------|--------------|----------|
| EBA-PJM-20221223-001 | 2022-12-23 | HIGH | 17989 MW | 6.0h |
| EBA-PJM-20221222-001 | 2022-12-22 | HIGH | 14968 MW | 3.0h |

## Unimplemented fixes

- **Same winterization gap as Uri 2021 — repeated failure**
  Recommended after 2 occurrence(s). Latest: 2022-12-23. **No implementation record in dataset.**

## Watch signals

No risk notes recorded.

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
