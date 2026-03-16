---
name: load_shedding_near_miss_miso
description: Grid failure pattern — load shedding near miss in Midcontinent ISO (MISO)
version: 1.0.0
generated: 2026-03-15 18:12 UTC
metadata:
  hermes:
    tags: [grid, miso, load_shedding_near_miss, critical-infrastructure]
    category: grid
---

# Load Shedding Near Miss — Midcontinent ISO

## When to apply

Use this skill when a new incident arrives for balancing authority **MISO**
with root cause matching **load shedding near miss**.

Severity thresholds seen historically: 1 CRITICAL
MW deviation range: 21512 – 21512 MW (median 21512 MW)
Duration range: 11.0 – 11.0 hours

## Historical record

**1 incidents** on record for this pattern in Midcontinent ISO.
Date range: 2022-06-19 to 2022-06-19

Severity breakdown: 1 CRITICAL
Inference method: 1 rule_inferred

No NERC-verified anchor events for this pattern.

### Recent events (last 5)

| Incident ID | Date | Severity | MW Deviation | Duration |
|-------------|------|----------|--------------|----------|
| EBA-MISO-20220619-001 | 2022-06-19 | CRITICAL | 21512 MW | 11.0h |

## Unimplemented fixes

- **Demand response program expansion and battery storage procurement**
  Recommended after 1 occurrence(s). Latest: 2022-06-19. **No implementation record in dataset.**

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
