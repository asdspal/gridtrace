---
name: load_shedding_near_miss_pjm
description: Grid failure pattern — load shedding near miss in PJM Interconnection (PJM)
version: 1.0.0
generated: 2026-03-15 18:12 UTC
metadata:
  hermes:
    tags: [grid, pjm, load_shedding_near_miss, critical-infrastructure]
    category: grid
---

# Load Shedding Near Miss — PJM Interconnection

## When to apply

Use this skill when a new incident arrives for balancing authority **PJM**
with root cause matching **load shedding near miss**.

Severity thresholds seen historically: 101 CRITICAL
MW deviation range: 21432 – 27394 MW (median 23018 MW)
Duration range: 5.0 – 16.0 hours

## Historical record

**101 incidents** on record for this pattern in PJM Interconnection.
Date range: 2019-06-23 to 2025-08-10

Severity breakdown: 101 CRITICAL
Inference method: 101 rule_inferred

No NERC-verified anchor events for this pattern.

### Recent events (last 5)

| Incident ID | Date | Severity | MW Deviation | Duration |
|-------------|------|----------|--------------|----------|
| EBA-PJM-20250810-001 | 2025-08-10 | CRITICAL | 23139 MW | 9.0h |
| EBA-PJM-20250803-001 | 2025-08-03 | CRITICAL | 21958 MW | 12.0h |
| EBA-PJM-20250728-001 | 2025-07-28 | CRITICAL | 22590 MW | 6.0h |
| EBA-PJM-20250727-001 | 2025-07-27 | CRITICAL | 24332 MW | 9.0h |
| EBA-PJM-20250723-001 | 2025-07-23 | CRITICAL | 22624 MW | 7.0h |

## Unimplemented fixes

- **Demand response program expansion and battery storage procurement**
  Recommended after 101 occurrence(s). Latest: 2025-08-10. **No implementation record in dataset.**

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
