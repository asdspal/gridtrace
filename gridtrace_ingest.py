#!/usr/bin/env python3
"""
gridtrace_ingest.py — Bulk skill generator for GridTrace Infrastructure Memory Dataset

Run once after placing gridtrace_incidents.csv in data/
Creates one skill file per (root_cause, balancing_authority) combination
under skills/grid/

Usage:
    python gridtrace_ingest.py
    python gridtrace_ingest.py --data data/gridtrace_incidents.csv --skills ~/.hermes/skills/grid
    python gridtrace_ingest.py --dry-run   # preview without writing
"""

import argparse
import os
import pandas as pd
from datetime import datetime
from pathlib import Path


def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df['event_date'] = pd.to_datetime(df['event_date'])
    # Normalise: use root_cause as primary grouping key;
    # fall back gracefully if failure_type is populated
    df['_key_cause'] = df['failure_type'].where(
        df['failure_type'].notna() & (df['failure_type'].str.strip() != ''),
        df['root_cause']
    )
    df['_key_cause'] = df['_key_cause'].str.strip().str.lower().str.replace(r'\s+', '_', regex=True)
    df['_key_ba'] = df['balancing_authority'].str.strip().str.lower()
    return df


def build_skill(group_df: pd.DataFrame, root_cause: str, ba: str) -> str:
    """Render one SKILL.md for a (root_cause, BA) combination."""
    g = group_df.sort_values('event_date', ascending=False)
    ba_name = g['ba_name'].iloc[0] if 'ba_name' in g.columns else ba.upper()

    count = len(g)
    date_min = g['event_date'].min().strftime('%Y-%m-%d')
    date_max = g['event_date'].max().strftime('%Y-%m-%d')
    mw_min = g['mw_deviation'].min()
    mw_max = g['mw_deviation'].max()
    mw_median = g['mw_deviation'].median()
    dur_min = g['duration_hours'].min()
    dur_max = g['duration_hours'].max()

    severity_counts = g['severity'].value_counts().to_dict()
    sev_str = ', '.join(f"{v} {k}" for k, v in sorted(severity_counts.items()))

    # NERC-verified events
    nerc_events = g[g['nerc_label'].notna() & (g['nerc_label'].str.strip() != '')]
    nerc_section = ""
    if len(nerc_events) > 0:
        nerc_lines = []
        for _, row in nerc_events.drop_duplicates('nerc_label').iterrows():
            nerc_lines.append(
                f"- **{row['nerc_label']}** — {row['event_date'].strftime('%Y-%m-%d')} "
                f"— {row['mw_deviation']:.0f} MW deviation"
            )
        nerc_section = "NERC-verified anchor events:\n" + "\n".join(nerc_lines)
    else:
        nerc_section = "No NERC-verified anchor events for this pattern."

    # Unimplemented fixes
    fixes = g[g['unimplemented_fix'].notna() & (g['unimplemented_fix'].str.strip() != '')]
    fix_section = ""
    if len(fixes) > 0:
        unique_fixes = fixes['unimplemented_fix'].unique()
        fix_lines = []
        for fix in unique_fixes:
            fix_rows = fixes[fixes['unimplemented_fix'] == fix]
            latest = fix_rows['event_date'].max().strftime('%Y-%m-%d')
            n_occurrences = len(fix_rows)
            fix_lines.append(
                f"- **{fix}**\n"
                f"  Recommended after {n_occurrences} occurrence(s). "
                f"Latest: {latest}. **No implementation record in dataset.**"
            )
        fix_section = "\n".join(fix_lines)
        if len(unique_fixes) > 1:
            fix_section = (
                f"> ⚠ {len(unique_fixes)} distinct unimplemented fixes on record "
                f"for this pattern.\n\n" + fix_section
            )
    else:
        fix_section = "No unimplemented fixes recorded for this pattern."

    # Risk notes
    risk_notes = g[g['risk_note'].notna() & (g['risk_note'].str.strip() != '')]
    risk_section = ""
    if len(risk_notes) > 0:
        unique_notes = risk_notes['risk_note'].unique()
        risk_section = "\n".join(f"- {n}" for n in unique_notes)
    else:
        risk_section = "No risk notes recorded."

    # Customers affected
    total_customers = g['customers_affected'].sum()
    max_customers = g['customers_affected'].max()
    cust_section = (
        f"Total reported across all events: {int(total_customers):,}\n"
        f"Maximum single event: {int(max_customers):,}"
        if total_customers > 0
        else "Customer impact not reported in dataset (field is 0.0 for unreported, not unaffected)."
    )

    # Inference method breakdown
    method_counts = g['inference_method'].value_counts().to_dict()
    method_str = ', '.join(f"{v} {k}" for k, v in sorted(method_counts.items()))

    # Recent events table (last 5)
    recent = g.head(5)
    recent_lines = []
    for _, row in recent.iterrows():
        recent_lines.append(
            f"| {row['incident_id']} | {row['event_date'].strftime('%Y-%m-%d')} "
            f"| {row['severity']} | {row['mw_deviation']:.0f} MW "
            f"| {row['duration_hours']:.1f}h |"
        )
    recent_table = (
        "| Incident ID | Date | Severity | MW Deviation | Duration |\n"
        "|-------------|------|----------|--------------|----------|\n"
        + "\n".join(recent_lines)
    )

    generated_at = datetime.now().strftime('%Y-%m-%d %H:%M UTC')

    return f"""---
name: {root_cause}_{ba}
description: Grid failure pattern — {root_cause.replace('_', ' ')} in {ba_name} ({ba.upper()})
version: 1.0.0
generated: {generated_at}
metadata:
  hermes:
    tags: [grid, {ba}, {root_cause}, critical-infrastructure]
    category: grid
---

# {root_cause.replace('_', ' ').title()} — {ba_name}

## When to apply

Use this skill when a new incident arrives for balancing authority **{ba.upper()}**
with root cause matching **{root_cause.replace('_', ' ')}**.

Severity thresholds seen historically: {sev_str}
MW deviation range: {mw_min:.0f} – {mw_max:.0f} MW (median {mw_median:.0f} MW)
Duration range: {dur_min:.1f} – {dur_max:.1f} hours

## Historical record

**{count} incidents** on record for this pattern in {ba_name}.
Date range: {date_min} to {date_max}

Severity breakdown: {sev_str}
Inference method: {method_str}

{nerc_section}

### Recent events (last 5)

{recent_table}

## Unimplemented fixes

{fix_section}

## Watch signals

{risk_section}

## Customers affected

{cust_section}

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
"""


def main():
    parser = argparse.ArgumentParser(description='GridTrace skill ingestion script')
    parser.add_argument('--data', default='data/gridtrace_incidents.csv',
                        help='Path to gridtrace_incidents.csv')
    parser.add_argument('--skills', default='skills/grid',
                        help='Output directory for skill files')
    parser.add_argument('--dry-run', action='store_true',
                        help='Print what would be written without writing files')
    parser.add_argument('--overwrite', action='store_true',
                        help='Overwrite existing skill files (default: skip existing)')
    args = parser.parse_args()

    print(f"Loading dataset from {args.data}...")
    df = load_data(args.data)
    print(f"Loaded {len(df)} records.")

    groups = df.groupby(['_key_cause', '_key_ba'])
    print(f"Found {len(groups)} unique (root_cause, BA) combinations.\n")

    if not args.dry_run:
        Path(args.skills).mkdir(parents=True, exist_ok=True)

    written = 0
    skipped = 0
    previewed = 0

    for (root_cause, ba), group_df in sorted(groups):
        filename = f"{root_cause}_{ba}.md"
        filepath = Path(args.skills) / filename

        if args.dry_run:
            count = len(group_df)
            fixes = group_df['unimplemented_fix'].notna().sum()
            nerc = group_df['nerc_label'].notna().sum()
            print(f"  WOULD WRITE: {filename}  ({count} records, {fixes} with fixes, {nerc} NERC-verified)")
            previewed += 1
            continue

        if filepath.exists() and not args.overwrite:
            print(f"  SKIP (exists): {filename}")
            skipped += 1
            continue

        content = build_skill(group_df, root_cause, ba)
        filepath.write_text(content, encoding='utf-8')
        count = len(group_df)
        fixes = group_df['unimplemented_fix'].notna().sum()
        print(f"  WROTE: {filename}  ({count} records, {fixes} with unimplemented fixes)")
        written += 1

    print(f"\nDone.")
    if args.dry_run:
        print(f"  Dry run: {previewed} skill files would be created.")
    else:
        print(f"  Written: {written}  |  Skipped (existing): {skipped}")
        if written > 0:
            print(f"\nSkills written to: {args.skills}/")
            print("Next step: copy skills/grid/ into ~/.hermes/skills/grid/")
            print("Then start Hermes: hermes --toolsets skills,terminal,file")


if __name__ == '__main__':
    main()
