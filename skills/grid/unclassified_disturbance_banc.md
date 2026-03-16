---
name: unclassified_disturbance_banc
description: Grid failure pattern — unclassified disturbance in Balancing Authority of Northern California (BANC)
version: 1.0.0
generated: 2026-03-15 18:12 UTC
metadata:
  hermes:
    tags: [grid, banc, unclassified_disturbance, critical-infrastructure]
    category: grid
---

# Unclassified Disturbance — Balancing Authority of Northern California

## When to apply

Use this skill when a new incident arrives for balancing authority **BANC**
with root cause matching **unclassified disturbance**.

Severity thresholds seen historically: 7 CRITICAL
MW deviation range: 658462 – 1763023 MW (median 1271445 MW)
Duration range: 2.0 – 10.0 hours

## Historical record

**7 incidents** on record for this pattern in Balancing Authority of Northern California.
Date range: 2019-04-11 to 2019-05-17

Severity breakdown: 7 CRITICAL
Inference method: 7 rule_inferred

No NERC-verified anchor events for this pattern.

### Recent events (last 5)

| Incident ID | Date | Severity | MW Deviation | Duration |
|-------------|------|----------|--------------|----------|
| EBA-BANC-20190517-001 | 2019-05-17 | CRITICAL | 1271445 MW | 9.0h |
| EBA-BANC-20190504-001 | 2019-05-04 | CRITICAL | 1551192 MW | 10.0h |
| EBA-BANC-20190501-001 | 2019-05-01 | CRITICAL | 1763023 MW | 3.0h |
| EBA-BANC-20190426-001 | 2019-04-26 | CRITICAL | 903196 MW | 2.0h |
| EBA-BANC-20190422-001 | 2019-04-22 | CRITICAL | 668315 MW | 3.0h |

## Unimplemented fixes

- **Preventive maintenance program review**
  Recommended after 7 occurrence(s). Latest: 2019-05-17. **No implementation record in dataset.**

## Watch signals

- Anomaly pattern consistent with unplanned equipment outage or load shedding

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
