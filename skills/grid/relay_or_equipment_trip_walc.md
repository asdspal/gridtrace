---
name: relay_or_equipment_trip_walc
description: Grid failure pattern — relay or equipment trip in Western Area Lower Colorado (WALC)
version: 1.0.0
generated: 2026-03-15 18:12 UTC
metadata:
  hermes:
    tags: [grid, walc, relay_or_equipment_trip, critical-infrastructure]
    category: grid
---

# Relay Or Equipment Trip — Western Area Lower Colorado

## When to apply

Use this skill when a new incident arrives for balancing authority **WALC**
with root cause matching **relay or equipment trip**.

Severity thresholds seen historically: 1 CRITICAL
MW deviation range: 99854 – 99854 MW (median 99854 MW)
Duration range: 1.0 – 1.0 hours

## Historical record

**1 incidents** on record for this pattern in Western Area Lower Colorado.
Date range: 2019-09-28 to 2019-09-28

Severity breakdown: 1 CRITICAL
Inference method: 1 rule_inferred

No NERC-verified anchor events for this pattern.

### Recent events (last 5)

| Incident ID | Date | Severity | MW Deviation | Duration |
|-------------|------|----------|--------------|----------|
| EBA-WALC-20190928-001 | 2019-09-28 | CRITICAL | 99854 MW | 1.0h |

## Unimplemented fixes

- **Protection system coordination review and relay settings audit**
  Recommended after 1 occurrence(s). Latest: 2019-09-28. **No implementation record in dataset.**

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
