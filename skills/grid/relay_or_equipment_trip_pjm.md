---
name: relay_or_equipment_trip_pjm
description: Grid failure pattern — relay or equipment trip in PJM Interconnection (PJM)
version: 1.0.0
generated: 2026-03-15 18:12 UTC
metadata:
  hermes:
    tags: [grid, pjm, relay_or_equipment_trip, critical-infrastructure]
    category: grid
---

# Relay Or Equipment Trip — PJM Interconnection

## When to apply

Use this skill when a new incident arrives for balancing authority **PJM**
with root cause matching **relay or equipment trip**.

Severity thresholds seen historically: 1 CRITICAL
MW deviation range: 30205 – 30205 MW (median 30205 MW)
Duration range: 1.0 – 1.0 hours

## Historical record

**1 incidents** on record for this pattern in PJM Interconnection.
Date range: 2024-11-21 to 2024-11-21

Severity breakdown: 1 CRITICAL
Inference method: 1 rule_inferred

No NERC-verified anchor events for this pattern.

### Recent events (last 5)

| Incident ID | Date | Severity | MW Deviation | Duration |
|-------------|------|----------|--------------|----------|
| EBA-PJM-20241121-001 | 2024-11-21 | CRITICAL | 30205 MW | 1.0h |

## Unimplemented fixes

- **Protection system coordination review and relay settings audit**
  Recommended after 1 occurrence(s). Latest: 2024-11-21. **No implementation record in dataset.**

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
