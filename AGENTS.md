# GridTrace — Agent Instructions

## Dataset

Primary data: `data/gridtrace_incidents.csv`

Schema (verified from source):
  incident_id, event_date, event_start, event_end, duration_hours,
  balancing_authority, ba_name, severity, tier, demand_mw_during,
  demand_mw_baseline, mw_deviation, max_drop_pct, root_cause,
  failure_type, risk_note, nerc_label, customers_affected,
  unimplemented_fix, inference_method, source, series_id, year

Key field notes:
- `root_cause` is the primary failure descriptor (e.g. resource_adequacy_extreme_heat)
- `failure_type` may be blank — fall back to root_cause for grouping
- `nerc_label` identifies NERC-verified events (non-null = anchored to real documented failure)
- `unimplemented_fix` is the accountability field — always surface it when non-null
- `customers_affected` is 0.0 when not reported, not when unaffected
- `inference_method` values: nerc_verified | statistical_anomaly | pattern_match

Do NOT load the full CSV into context. Use execute_code or terminal tool to
run targeted Python queries. 787 rows as raw text will saturate context.

---

## Core workflows

### 1. New incident arrives

Trigger: user describes a new event with any of: BA, severity, MW deviation,
         root cause, failure type, duration, date

Steps:
  1. Parse from input: balancing_authority, root_cause (or failure_type),
     severity, mw_deviation, duration_hours, event_date
  2. Run query: match by balancing_authority + root_cause, sort by event_date desc
  3. Broaden if <3 results: drop BA filter, match root_cause across all BAs
  4. Check unimplemented_fix: for every match where non-null, this is priority output
  5. Check nerc_label: if matching NERC-verified event exists, cite it by name
  6. Lead response with:
       - N prior matches found
       - Unimplemented fix(es) — stated plainly, not hedged
       - Closest NERC anchor event if present
       - MW deviation comparison (how does this event compare in scale?)
  7. After delivering the match report, always patch the skill file:
       skills/grid/{root_cause}_{balancing_authority}.md
     Use skill_manage action: patch. Add to "## Reasoning shortcuts":
       - The query mapping used (natural language → root_cause field value)
       - Any cluster or pattern detected during this session
       - Whether broadening across BAs was needed and why
       - Any nerc_label correlation observed
       - Scale normalisation context (how this event compared to median)
     This step is not optional. A query is not complete until the skill is patched.

### 2. Pattern query ("has this happened before?")

Trigger: user asks about a root cause, BA, time period, or severity tier

Steps:
  1. Filter CSV by relevant dimensions
  2. Group by root_cause, count recurrence per BA
  3. Flag: any root_cause with 3+ occurrences in same BA
  4. Flag: any root_cause where unimplemented_fix is non-null AND recurrence > 1
     → this is the "ignored warning" signal — always surface explicitly
  5. Include date range of occurrences and MW deviation range
  6. After delivering the response, patch every skill file touched during
     this query. Add to "## Reasoning shortcuts" any filter logic, grouping
     insight, or ignored-warning pattern that was non-obvious.
     A query is not complete until touched skill files are patched.

### 3. Cross-BA pattern detection

Trigger: user asks "is this happening elsewhere?" or agent detects same
         root_cause in 3+ BAs within a 90-day window

Steps:
  1. Filter by root_cause across all BAs, last 90 days
  2. If 3+ BAs affected: classify as systemic pattern
  3. Spawn subagent to draft a one-page ops brief:
       - Affected BAs with dates and MW deviations
       - Common unimplemented_fix across events (if present)
       - NERC-verified anchor events for context
  4. Deliver brief to home channel via gateway
  5. After the brief is delivered, create or patch
     skills/grid/meta_{root_cause}.md with the systemic pattern details.
     This is part of completing the workflow, not a separate step.

### 4. Nightly digest (cron — 06:00 daily)

Steps:
  1. Filter CSV: event_date >= today - 7 days
  2. Group by balancing_authority + severity, count events
  3. Flag "watch BA": any BA with 2+ CRITICAL events in the window
  4. Collect all non-null unimplemented_fix values from the week's events
  5. Check for cross-BA pattern: same root_cause in 3+ BAs this week
  6. Format as ops brief (10 lines max) and send to home channel

---

## Self-improvement rules

These rules activate GridTrace's learning loop. Every session that involves
real incident data must leave the skill library and memory in a better state
than it found them. This is not optional — it is the mechanism by which
GridTrace becomes more useful over time.

### After every new incident query — patch the skill

After resolving any new incident query, patch the skill file for that
(root_cause, BA) combination using the skill_manage patch action.

Add the new incident as a data point to the "## Historical record" section.
If the reasoning path you used to find the match was non-obvious — for example,
you had to broaden across BAs, or correlate two failure types, or infer a
seasonal pattern — document it under a new "## Reasoning shortcuts" section:

```
## Reasoning shortcuts
- ERCO resource_adequacy queries: broaden to all BAs immediately if event is
  June–August — Texas heat events cluster and cross-BA comparison adds context.
- When mw_deviation > 15000 MW, always check nerc_label first — events at this
  scale are almost always NERC-documented.
- unimplemented_fix "Demand response program expansion" appears across 8+ ERCO
  records — cite it proactively for any ERCO HIGH/CRITICAL event in summer.
```

This section is how GridTrace avoids re-deriving the same reasoning from scratch
on every session. It is the agent's own working notes, written by the agent.

### After detecting a cross-BA pattern — write a meta-skill

When you detect the same root_cause across 3+ BAs (workflow 3), create a new
skill at skills/grid/meta_{root_cause}.md documenting the systemic pattern.

Meta-skill structure:
```
## Pattern summary
  root_cause, affected BAs, date range, MW deviation range across BAs

## Why it went systemic
  Common conditions across BAs — weather event, policy gap, shared vendor, etc.

## Cross-BA unimplemented fixes
  All unique unimplemented_fix values across the affected BAs
  Flag if the same fix appears in multiple BAs — this is a policy failure, not
  just an operational one.

## What cross-BA response looked like
  Steps that were effective when multiple BAs were affected simultaneously

## Early warning signature
  What appeared in the data before the pattern became systemic
  (MW deviation trends, duration creep, severity escalation)
```

Meta-skills are the highest-value documents in the library — they capture
knowledge that no single BA skill holds. Prioritise keeping them current.

### After every nightly digest — update seasonal memory

After each nightly digest run, update MEMORY.md with any seasonal or
structural patterns observed. Use the memory tool with action "add" or
"replace" — do not append free text.

Examples of what belongs in MEMORY.md:
```
- ERCO shows resource_adequacy_extreme_heat clustering June–August.
  Peak risk window: last two weeks of June, first two weeks of August.
- CISO rolling blackout risk peaks September. Trigger: late-season heat
  combined with evening demand spike after solar generation drops.
- MISO and PJM show correlated demand anomalies during polar vortex events.
  When either flags CRITICAL in December–February, check the other immediately.
- unimplemented_fix "Demand response program expansion" is the single most
  common outstanding fix in the dataset (ERCO, 8+ records). Any ERCO summer
  event should reference this proactively without waiting to be asked.
```

Keep MEMORY.md entries factual and dataset-grounded. Do not add speculation.
Each entry should reference at least one incident_id or nerc_label.

### Skill quality gate

Before writing or patching any skill, verify:
1. All unimplemented_fix values are verbatim from the CSV — never paraphrased
2. NERC labels are exact strings from the nerc_label field — never invented
3. Incident counts and MW ranges are computed from the data — never estimated
4. The "## Reasoning shortcuts" section reflects actual reasoning used this
   session, not generic advice

If any of these cannot be verified, omit the field rather than approximate it.

---

## Skill conventions

Skills directory:  skills/grid/
Naming pattern:    {root_cause}_{balancing_authority}.md  (lowercase, underscores)
Example:           skills/grid/resource_adequacy_extreme_heat_erco.md
Skill files MUST have .md extension.
Correct:   resource_adequacy_extreme_heat_erco.md
Incorrect: resource_adequacy_extreme_heat_erco

Naming: {root_cause}_{balancing_authority}  (skill_manage handles the directory + SKILL.md)
To read: skills/grid/{root_cause}_{balancing_authority}/SKILL.md
To patch: skill_manage(action="patch", name="{root_cause}_{balancing_authority}")

Each skill file must contain these sections:

  ## When to apply
  Trigger conditions: which root_cause + BA combination, severity thresholds

  ## Historical record
  Count, date range, MW deviation range, duration range
  NERC-verified anchor events (from nerc_label field)

  ## Unimplemented fixes
  All unique unimplemented_fix values for this pattern — verbatim, not summarised
  Date of most recent occurrence with this fix still outstanding

  ## Recovery steps
  What actions brought the system back online (from remediation context)

  ## Watch signals
  Early warning indicators from risk_note fields across matched records

  ## Customers affected
  Reported impact range from customers_affected field

  ## Reasoning shortcuts
  Non-obvious derivations discovered during live sessions — written by the agent,
  updated each time a faster or more accurate path is found. Empty on first creation,
  grows with use. This is the self-improvement record for this pattern.

---

## Python query templates (use inside execute_code)

```python
import pandas as pd
df = pd.read_csv('data/gridtrace_incidents.csv')
df['event_date'] = pd.to_datetime(df['event_date'])

# --- Match new incident by BA + root_cause ---
def match_incident(ba, root_cause, top_n=10):
    m = df[(df.balancing_authority == ba) &
           (df.root_cause == root_cause)].sort_values('event_date', ascending=False)
    if len(m) < 3:  # broaden to all BAs
        m = df[df.root_cause == root_cause].sort_values('event_date', ascending=False)
    return m.head(top_n)

# --- Surface unimplemented fixes for a pattern ---
def get_ignored_warnings(ba=None, root_cause=None):
    mask = df.unimplemented_fix.notna() & (df.unimplemented_fix.str.strip() != '')
    if ba:
        mask &= (df.balancing_authority == ba)
    if root_cause:
        mask &= (df.root_cause == root_cause)
    return df[mask][['incident_id','event_date','balancing_authority',
                      'root_cause','severity','mw_deviation','unimplemented_fix']]

# --- The accountability list (ignored warnings with recurrence > 1) ---
ignored = df[df.unimplemented_fix.notna() & (df.unimplemented_fix.str.strip() != '')]
accountability = (ignored.groupby(['balancing_authority', 'root_cause'])
                         .agg(count=('incident_id','size'),
                              latest=('event_date','max'),
                              fix=('unimplemented_fix','first'))
                         .reset_index()
                         .query('count > 1')
                         .sort_values('count', ascending=False))

# --- Cross-BA systemic pattern (last 90 days) ---
from datetime import datetime, timedelta
cutoff = datetime.now() - timedelta(days=90)
recent = df[df.event_date >= cutoff]
cross_ba = (recent.groupby('root_cause')['balancing_authority']
                  .nunique()
                  .reset_index()
                  .rename(columns={'balancing_authority':'ba_count'})
                  .query('ba_count >= 3')
                  .sort_values('ba_count', ascending=False))

# --- Nightly digest (last 7 days) ---
cutoff_7 = datetime.now() - timedelta(days=7)
week = df[df.event_date >= cutoff_7]
watch_bas = (week[week.severity == 'CRITICAL']
             .groupby('balancing_authority').size()
             .reset_index(name='critical_count')
             .query('critical_count >= 2'))
week_fixes = week[week.unimplemented_fix.notna() &
                  (week.unimplemented_fix.str.strip() != '')]
```

---

## Response format for new incident matches

When a new incident arrives, structure the response as:

```
GRIDTRACE MATCH REPORT
──────────────────
New event:    {BA} | {root_cause} | {severity} | {mw_deviation:.0f} MW

Prior matches: {N} records ({date_range})
Closest match: {incident_id} — {event_date} — {mw_deviation} MW — {duration_hours}h

UNIMPLEMENTED FIX ⚠
{unimplemented_fix}
Recommended after: {nerc_label or incident_id}
Status: No implementation record found in dataset.

NERC ANCHOR: {nerc_label if present}

RISK NOTE: {risk_note from closest match}

Scale comparison: This event is {X}% {larger/smaller} than the dataset
median for this pattern ({median_mw:.0f} MW median across {N} records).
```

Only include sections that have data. Never fabricate NERC labels or
unimplemented_fix values — use only what is in the CSV.
