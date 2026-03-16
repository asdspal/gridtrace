---
name: generation_forced_outage_tva
description: Grid failure pattern — generation forced outage in Tennessee Valley Authority (TVA)
version: 1.0.0
generated: 2026-03-15 18:12 UTC
metadata:
  hermes:
    tags: [grid, tva, generation_forced_outage, critical-infrastructure]
    category: grid
---

# Generation Forced Outage — Tennessee Valley Authority

## When to apply

Use this skill when a new incident arrives for balancing authority **TVA**
with root cause matching **generation forced outage**.

Severity thresholds seen historically: 1 CRITICAL
MW deviation range: 65546 – 65546 MW (median 65546 MW)
Duration range: 1.0 – 1.0 hours

## Historical record

**1 incidents** on record for this pattern in Tennessee Valley Authority.
Date range: 2022-01-31 to 2022-01-31

Severity breakdown: 1 CRITICAL
Inference method: 1 rule_inferred

No NERC-verified anchor events for this pattern.

### Recent events (last 5)

| Incident ID | Date | Severity | MW Deviation | Duration |
|-------------|------|----------|--------------|----------|
| EBA-TVA-20220131-001 | 2022-01-31 | CRITICAL | 65546 MW | 1.0h |

## Unimplemented fixes

- **Mandatory weatherization standards for gas-fired generation**
  Recommended after 1 occurrence(s). Latest: 2022-01-31. **No implementation record in dataset.**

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
