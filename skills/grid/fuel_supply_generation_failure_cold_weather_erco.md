---
name: fuel_supply_generation_failure_cold_weather_erco
description: Grid failure pattern — fuel supply generation failure cold weather in ERCOT (Texas) (ERCO)
version: 1.0.0
generated: 2026-03-15 18:12 UTC
metadata:
  hermes:
    tags: [grid, erco, fuel_supply_generation_failure_cold_weather, critical-infrastructure]
    category: grid
---

# Fuel Supply Generation Failure Cold Weather — ERCOT (Texas)

## When to apply

Use this skill when a new incident arrives for balancing authority **ERCO**
with root cause matching **fuel supply generation failure cold weather**.

Severity thresholds seen historically: 3 CRITICAL
MW deviation range: 6007 – 6498 MW (median 6256 MW)
Duration range: 4.0 – 5.0 hours

## Historical record

**3 incidents** on record for this pattern in ERCOT (Texas).
Date range: 2021-02-08 to 2021-02-10

Severity breakdown: 3 CRITICAL
Inference method: 3 nerc_verified

NERC-verified anchor events:
- **2021 Texas Winter Storm Uri** — 2021-02-10 — 6256 MW deviation

### Recent events (last 5)

| Incident ID | Date | Severity | MW Deviation | Duration |
|-------------|------|----------|--------------|----------|
| EBA-ERCO-20210210-001 | 2021-02-10 | CRITICAL | 6256 MW | 4.0h |
| EBA-ERCO-20210209-001 | 2021-02-09 | CRITICAL | 6498 MW | 5.0h |
| EBA-ERCO-20210208-001 | 2021-02-08 | CRITICAL | 6007 MW | 4.0h |

## Unimplemented fixes

- **Mandatory winterization standards — still unresolved in 2022**
  Recommended after 3 occurrence(s). Latest: 2021-02-10. **No implementation record in dataset.**

## Watch signals

No risk notes recorded.

## Customers affected

Total reported across all events: 13,500,000
Maximum single event: 4,500,000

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
