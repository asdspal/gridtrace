---
name: generation_forced_outage_banc
description: Grid failure pattern — generation forced outage in Balancing Authority of Northern California (BANC)
version: 1.0.0
generated: 2026-03-15 18:12 UTC
metadata:
  hermes:
    tags: [grid, banc, generation_forced_outage, critical-infrastructure]
    category: grid
---

# Generation Forced Outage — Balancing Authority of Northern California

## When to apply

Use this skill when a new incident arrives for balancing authority **BANC**
with root cause matching **generation forced outage**.

Severity thresholds seen historically: 1 CRITICAL
MW deviation range: 23292 – 23292 MW (median 23292 MW)
Duration range: 1.0 – 1.0 hours

## Historical record

**1 incidents** on record for this pattern in Balancing Authority of Northern California.
Date range: 2019-12-06 to 2019-12-06

Severity breakdown: 1 CRITICAL
Inference method: 1 rule_inferred

No NERC-verified anchor events for this pattern.

### Recent events (last 5)

| Incident ID | Date | Severity | MW Deviation | Duration |
|-------------|------|----------|--------------|----------|
| EBA-BANC-20191206-001 | 2019-12-06 | CRITICAL | 23292 MW | 1.0h |

## Unimplemented fixes

- **Mandatory weatherization standards for gas-fired generation**
  Recommended after 1 occurrence(s). Latest: 2019-12-06. **No implementation record in dataset.**

## Watch signals

- Cold weather stress on fuel supply and generation equipment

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
