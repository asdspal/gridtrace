---
name: load_shedding_near_miss_walc
description: Grid failure pattern — load shedding near miss in Western Area Lower Colorado (WALC)
version: 1.0.0
generated: 2026-03-15 18:12 UTC
metadata:
  hermes:
    tags: [grid, walc, load_shedding_near_miss, critical-infrastructure]
    category: grid
---

# Load Shedding Near Miss — Western Area Lower Colorado

## When to apply

Use this skill when a new incident arrives for balancing authority **WALC**
with root cause matching **load shedding near miss**.

Severity thresholds seen historically: 2 CRITICAL
MW deviation range: 34640 – 51571 MW (median 43106 MW)
Duration range: 1.0 – 1.0 hours

## Historical record

**2 incidents** on record for this pattern in Western Area Lower Colorado.
Date range: 2023-08-12 to 2024-06-11

Severity breakdown: 2 CRITICAL
Inference method: 2 rule_inferred

No NERC-verified anchor events for this pattern.

### Recent events (last 5)

| Incident ID | Date | Severity | MW Deviation | Duration |
|-------------|------|----------|--------------|----------|
| EBA-WALC-20240611-001 | 2024-06-11 | CRITICAL | 34640 MW | 1.0h |
| EBA-WALC-20230812-001 | 2023-08-12 | CRITICAL | 51571 MW | 1.0h |

## Unimplemented fixes

- **Demand response program expansion and battery storage procurement**
  Recommended after 2 occurrence(s). Latest: 2024-06-11. **No implementation record in dataset.**

## Watch signals

- Summer peak demand exceeded available generation margin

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
