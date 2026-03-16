---
name: resource_adequacy_extreme_heat_erco
description: Grid failure pattern — resource adequacy extreme heat in ERCOT (Texas) (ERCO)
version: 1.0.0
generated: 2026-03-15 18:12 UTC
metadata:
  hermes:
    tags: [grid, erco, resource_adequacy_extreme_heat, critical-infrastructure]
    category: grid
---

# Resource Adequacy Extreme Heat — ERCOT (Texas)

## When to apply

Use this skill when a new incident arrives for balancing authority **ERCO**
with root cause matching **resource adequacy extreme heat**.

Severity thresholds seen historically: 9 HIGH
MW deviation range: 8540 – 13509 MW (median 12255 MW)
Duration range: 3.0 – 9.0 hours

## Historical record

**9 incidents** on record for this pattern in ERCOT (Texas).
Date range: 2023-06-16 to 2023-06-24

Severity breakdown: 9 HIGH
Inference method: 9 nerc_verified

NERC-verified anchor events:
- **2023 Texas Heat Wave Near-Miss** — 2023-06-24 — 13233 MW deviation

### Recent events (last 5)

| Incident ID | Date | Severity | MW Deviation | Duration |
|-------------|------|----------|--------------|----------|
| EBA-ERCO-20230624-001 | 2023-06-24 | HIGH | 13233 MW | 8.0h |
| EBA-ERCO-20230623-001 | 2023-06-23 | HIGH | 12384 MW | 8.0h |
| EBA-ERCO-20230622-001 | 2023-06-22 | HIGH | 13509 MW | 9.0h |
| EBA-ERCO-20230621-001 | 2023-06-21 | HIGH | 8735 MW | 3.0h |
| EBA-ERCO-20230620-001 | 2023-06-20 | HIGH | 8540 MW | 3.0h |

## Unimplemented fixes

- **Demand response program expansion**
  Recommended after 9 occurrence(s). Latest: 2023-06-24. **No implementation record in dataset.**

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

---

## Actual reasoning from 2026-03-15 session

- [2026-03-15] Query "resource adequacy failure" maps to root_cause "resource_adequacy_extreme_heat" — use contains search to find the match.
- [2026-03-15] ERCO + resource_adequacy_extreme_heat returns 9 records, all clustered June 16-24, 2023 — this is a "consecutive-day failure cluster" pattern, not isolated incidents.
- [2026-03-15] When ALL 9 records share the same unimplemented_fix AND nerc_label, this indicates a "known-but-ignored" pattern — the fix has been recommended repeatedly without action.
- [2026-03-15] Cross-BA check: PJM has 101 records for this root_cause, CISO has 14, BANC has 9 — but across a wide date range (2019-2025). ERCO's cluster is temporally concentrated, suggesting a specific weather event trigger.
- [2026-03-15] For ERCO extreme heat events, mw_deviation 8,000-13,500 MW is the typical range. Events at ~13,000 MW are above median but within historical bounds — not exceptional, just typical for this pattern.

## Notes

- Do not fabricate recovery steps. Only document what has been confirmed in incident reports.
- When a new incident matches this pattern, lead with the unimplemented fix(es) above.
- Cross-reference with other BA skills for the same root cause to detect systemic patterns.
- The "## Reasoning shortcuts" section is owned by the agent — do not edit manually.
