#!/usr/bin/env python3
"""
gridtrace_server.py — GridTrace API server

Copy .env.example to .env and configure before running.

Usage:
    pip install fastapi uvicorn pandas python-dotenv
    cp .env.example .env && nano .env
    python3 gridtrace_server.py
"""

import asyncio
import os
from pathlib import Path
from datetime import datetime

# Load .env if present
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv optional — can use real env vars instead

import pandas as pd
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# Config from environment — all paths overridable via .env
GRIDTRACE_DIR = Path(os.environ.get("GRIDTRACE_DIR", Path.home() / "gridtrace"))
SKILLS_DIR    = Path(os.environ.get("SKILLS_DIR",    Path.home() / ".hermes" / "skills" / "grid"))
HERMES_BIN    = os.environ.get("HERMES_BIN",    "hermes")
HOST          = os.environ.get("HOST",           "0.0.0.0")
PORT          = int(os.environ.get("PORT",       "8000"))

# Extend PATH to include common hermes install locations
HERMES_PATH = ":".join(filter(None, [
    os.environ.get("PATH", ""),
    str(Path(HERMES_BIN).parent) if Path(HERMES_BIN).is_absolute() else None,
    str(Path.home() / ".hermes" / "hermes-agent" / "venv" / "bin"),
    str(Path.home() / ".local" / "bin"),
    "/usr/local/bin",
    "/usr/bin",
]))

# Load dataset once at startup
CSV_PATH = GRIDTRACE_DIR / "data" / "gridtrace_incidents.csv"
try:
    DF = pd.read_csv(CSV_PATH)
    DF["event_date"] = pd.to_datetime(DF["event_date"])
    print(f"Loaded {len(DF)} records from {CSV_PATH}")
except Exception as e:
    DF = None
    print(f"WARNING: Could not load dataset: {e}")
    print(f"Expected path: {CSV_PATH}")
    print(f"Set GRIDTRACE_DIR in .env to fix this.")



def safe_date(ts, default="—"):
    try:
        return ts.strftime("%Y-%m-%d") if pd.notna(ts) else default
    except Exception:
        return default


class Query(BaseModel):
    query: str


def query_dataset(user_query: str) -> dict:
    if DF is None:
        return {"error": f"Dataset not loaded. Expected at {CSV_PATH}. Set GRIDTRACE_DIR in .env"}

    q = user_query.lower()

    ba_map = {
        "erco": "ERCO", "ercot": "ERCO", "texas": "ERCO",
        "ciso": "CISO", "california": "CISO", "caiso": "CISO",
        "pjm": "PJM",
        "miso": "MISO",
        "nyis": "NYIS", "new york": "NYIS",
        "isne": "ISNE", "new england": "ISNE",
        "bpat": "BPAT", "bonneville": "BPAT",
        "tva": "TVA",
        "banc": "BANC",
        "swpp": "SWPP", "spp": "SWPP",
        "walc": "WALC", "wacm": "WACM",
    }
    detected_ba = next((val for key, val in ba_map.items() if key in q), None)

    cause_map = {
        "extreme heat":    "resource_adequacy_extreme_heat",
        "heat wave":       "resource_adequacy_extreme_heat",
        "heat stress":     "resource_adequacy_extreme_heat",
        "resource adequacy": "resource_adequacy_extreme_heat",
        "cold weather":    "fuel_supply_generation_failure_cold_weather",
        "winter storm":    "fuel_supply_generation_failure_cold_weather",
        "uri":             "fuel_supply_generation_failure_cold_weather",
        "fuel supply":     "fuel_supply_generation_failure_cold_weather",
        "cold snap":       "fuel_supply_generation_failure_cold_weather",
        "load shedding":   "load_shedding_near_miss",
        "near-miss":       "load_shedding_near_miss",
        "near miss":       "load_shedding_near_miss",
        "relay":           "relay_or_equipment_trip",
        "equipment trip":  "relay_or_equipment_trip",
        "equipment failure": "equipment_failure_protection_system",
        "protection system": "equipment_failure_protection_system",
        "forced outage":   "generation_forced_outage",
        "generation outage": "generation_forced_outage",
    }
    detected_cause = next((val for key, val in cause_map.items() if key in q), None)

    is_cross_ba = any(x in q for x in [
        "cross-ba", "cross ba", "multiple", "systemic",
        "elsewhere", "other ba", "nationwide", "all ba"
    ])

    import re
    mw_match = re.search(r'(\d[\d,]*)\s*(?:mw|megawatt)', q)
    detected_mw = float(mw_match.group(1).replace(",", "")) if mw_match else None

    if is_cross_ba and detected_cause:
        matches = DF[DF["root_cause"] == detected_cause].copy()
        ba_counts = matches.groupby("balancing_authority").size().reset_index(name="count")
        ba_counts = ba_counts.sort_values("count", ascending=False)
        fixes = matches[matches["unimplemented_fix"].notna() &
                       (matches["unimplemented_fix"].str.strip() != "")]
        nerc  = matches[matches["nerc_label"].notna() &
                       (matches["nerc_label"].str.strip() != "")]
        return {
            "type": "cross_ba",
            "root_cause": detected_cause,
            "total_matches": len(matches),
            "ba_breakdown": ba_counts.to_dict("records"),
            "unique_fixes": fixes["unimplemented_fix"].unique().tolist(),
            "nerc_labels":  nerc["nerc_label"].unique().tolist(),
            "date_range": {
                "start": safe_date(matches["event_date"].min()),
                "end":   safe_date(matches["event_date"].max()),
            }
        }

    elif detected_ba and detected_cause:
        matches = DF[
            (DF["balancing_authority"] == detected_ba) &
            (DF["root_cause"] == detected_cause)
        ].sort_values("event_date", ascending=False)
        broadened = False
        if len(matches) < 3:
            matches = DF[DF["root_cause"] == detected_cause].sort_values("event_date", ascending=False)
            broadened = True

        if len(matches) == 0:
            return {"type": "no_match", "ba": detected_ba, "root_cause": detected_cause}

        fixes = matches[matches["unimplemented_fix"].notna() &
                       (matches["unimplemented_fix"].str.strip() != "")]
        nerc  = matches[matches["nerc_label"].notna() &
                       (matches["nerc_label"].str.strip() != "")]
        top5  = matches.head(5)[
            ["incident_id","event_date","severity","mw_deviation","duration_hours"]
        ].copy()
        top5["event_date"] = top5["event_date"].dt.strftime("%Y-%m-%d")

        return {
            "type": "incident_match",
            "ba": detected_ba,
            "root_cause": detected_cause,
            "broadened": broadened,
            "total_matches": len(matches),
            "date_range": {
                "start": safe_date(matches["event_date"].min()),
                "end":   safe_date(matches["event_date"].max()),
            },
            "mw_stats": {
                "min":    float(matches["mw_deviation"].min()),
                "max":    float(matches["mw_deviation"].max()),
                "median": float(matches["mw_deviation"].median()),
            },
            "duration_stats": {
                "min": float(matches["duration_hours"].min()),
                "max": float(matches["duration_hours"].max()),
            },
            "detected_mw": detected_mw,
            "unique_fixes": fixes["unimplemented_fix"].unique().tolist(),
            "fix_count": len(fixes),
            "nerc_labels": nerc["nerc_label"].unique().tolist()[:3],
            "top_matches": top5.to_dict("records"),
            "severity_breakdown": matches["severity"].value_counts().to_dict(),
        }

    elif detected_ba:
        matches = DF[DF["balancing_authority"] == detected_ba]
        fixes   = matches[matches["unimplemented_fix"].notna()]
        return {
            "type": "ba_summary",
            "ba": detected_ba,
            "total_matches": len(matches),
            "unique_causes": matches["root_cause"].value_counts().to_dict(),
            "fix_count": len(fixes),
            "unique_fixes": fixes["unimplemented_fix"].unique().tolist()[:5],
        }

    else:
        ignored = DF[DF["unimplemented_fix"].notna() &
                    (DF["unimplemented_fix"].str.strip() != "")]
        accountability = (
            ignored.groupby(["balancing_authority", "root_cause"])
            .agg(count=("incident_id","size"),
                 latest=("event_date","max"),
                 fix=("unimplemented_fix","first"))
            .reset_index()
            .query("count > 1")
            .sort_values("count", ascending=False)
        )
        accountability["latest"] = accountability["latest"].dt.strftime("%Y-%m-%d")
        return {
            "type": "accountability",
            "total_with_fixes": len(ignored),
            "recurring_patterns": accountability.head(10).to_dict("records"),
        }


def format_match_report(data: dict) -> str:
    if "error" in data:
        return f"ERROR: {data['error']}"

    if data["type"] == "no_match":
        cause = data["root_cause"].replace("_", " ")
        return f"GRIDTRACE MATCH REPORT" + "─"*46 + f"No records found for {data['ba']} | {cause} Try broadening the query or check the root cause spelling."

    lines = []
    lines.append("GRIDTRACE MATCH REPORT")
    lines.append("─" * 46)

    if data["type"] == "incident_match":
        cause = data["root_cause"].replace("_", " ")
        lines.append(f"New event:     {data['ba']} | {cause}")
        if data.get("detected_mw"):
            lines.append(f"               {data['detected_mw']:,.0f} MW deviation (reported)")
        lines.append("")
        broadened = " (broadened — local count < 3)" if data.get("broadened") else ""
        lines.append(f"Prior matches: {data['total_matches']} records "
                    f"({data['date_range']['start']} – {data['date_range']['end']})"
                    f"{broadened}")
        if data["top_matches"]:
            t = data["top_matches"][0]
            lines.append(f"Closest match: {t['incident_id']} — "
                        f"{t['event_date']} — "
                        f"{t['mw_deviation']:,.0f} MW — "
                        f"{t['duration_hours']:.0f}h")
        lines.append("")
        lines.append("─" * 46)

        if data["unique_fixes"]:
            lines.append("UNIMPLEMENTED FIX ⚠")
            lines.append("")
            for fix in data["unique_fixes"]:
                lines.append(f"{fix}")
            lines.append("")
            lines.append(f"Recommended after: {data['fix_count']} of "
                        f"{data['total_matches']} prior events.")
            lines.append("Status: No implementation record found in dataset.")
        else:
            lines.append("No unimplemented fixes recorded for this pattern.")

        lines.append("")
        lines.append("─" * 46)
        if data["nerc_labels"]:
            lines.append("NERC ANCHOR")
            for label in data["nerc_labels"]:
                lines.append(f"{label}")
            lines.append("")

        mw  = data["mw_stats"]
        dur = data["duration_stats"]
        lines.append("Scale comparison:")
        mw_reported = f"{data['detected_mw']:,.0f} MW" if data.get("detected_mw") else "—"
        lines.append(f"  MW deviation   {mw_reported:>12}    "
                    f"(dataset: {mw['min']:,.0f}–{mw['max']:,.0f} MW, "
                    f"median {mw['median']:,.0f} MW)")
        lines.append(f"  Duration            —        "
                    f"(dataset: {dur['min']:.0f}–{dur['max']:.0f} hours)")
        if data.get("detected_mw"):
            pct = ((data["detected_mw"] - mw["median"]) / mw["median"]) * 100
            direction = "above" if pct > 0 else "below"
            lines.append(f"\n  This event is {abs(pct):.0f}% {direction} the pattern median.")

        sev = data.get("severity_breakdown", {})
        if sev:
            lines.append(f"\nSeverity breakdown: " +
                        ", ".join(f"{v} {k}" for k, v in sev.items()))
        lines.append("")
        lines.append("─" * 46)
        strength = "STRONG" if data["total_matches"] >= 5 else \
                   "MODERATE" if data["total_matches"] >= 2 else "WEAK"
        lines.append(f"Pattern match: {strength}")

    elif data["type"] == "cross_ba":
        cause = data["root_cause"].replace("_", " ")
        lines.append(f"Cross-BA pattern: {cause}")
        lines.append(f"Total records:    {data['total_matches']} across all BAs")
        lines.append(f"Date range:       {data['date_range']['start']} – "
                    f"{data['date_range']['end']}")
        lines.append("")
        lines.append("─" * 46)
        lines.append("BA BREAKDOWN")
        for row in data["ba_breakdown"][:8]:
            lines.append(f"  {row['balancing_authority']:<10} {row['count']:>4} events")
        lines.append("")
        if data["unique_fixes"]:
            lines.append("─" * 46)
            lines.append("UNIMPLEMENTED FIX ⚠")
            lines.append("")
            for fix in data["unique_fixes"]:
                lines.append(f"{fix}")
            lines.append("")
            lines.append("Status: Fix outstanding across ALL affected BAs.")
        if data["nerc_labels"]:
            lines.append("")
            lines.append("─" * 46)
            lines.append("NERC ANCHOR")
            for label in data["nerc_labels"]:
                lines.append(f"{label}")
        lines.append("")
        lines.append("─" * 46)
        ba_count = len(data["ba_breakdown"])
        lines.append(f"Pattern match: {'SYSTEMIC' if ba_count >= 3 else 'REGIONAL'}")
        lines.append(f"Affected BAs:  {ba_count}")

    elif data["type"] == "ba_summary":
        lines.append(f"BA Summary: {data['ba']}")
        lines.append(f"Total incidents: {data['total_matches']}")
        lines.append(f"With unimplemented fixes: {data['fix_count']}")
        lines.append("")
        lines.append("Root cause breakdown:")
        for cause, count in list(data["unique_causes"].items())[:6]:
            lines.append(f"  {cause.replace('_',' '):<45} {count:>4}")
        if data["unique_fixes"]:
            lines.append("")
            lines.append("─" * 46)
            lines.append("UNIMPLEMENTED FIXES ⚠")
            for fix in data["unique_fixes"]:
                lines.append(f"  {fix}")

    elif data["type"] == "accountability":
        lines.append("ACCOUNTABILITY REPORT")
        lines.append(f"Total records with unimplemented fixes: "
                    f"{data['total_with_fixes']}")
        lines.append("")
        lines.append("─" * 46)
        lines.append("RECURRING IGNORED PATTERNS")
        lines.append("")
        for row in data["recurring_patterns"]:
            lines.append(f"  {row['balancing_authority']:<6} | "
                        f"{row['root_cause'].replace('_',' ')}")
            lines.append(f"         {row['count']} occurrences | "
                        f"latest: {row['latest']}")
            lines.append(f"         Fix: {row['fix']}")
            lines.append("")

    lines.append("")
    lines.append("─" * 46)
    lines.append("QUERY COMPLETE")
    return "\n".join(lines)


async def stream_report(user_query: str):
    data   = query_dataset(user_query)
    report = format_match_report(data)
    for line in report.split("\n"):
        yield line + "\n"
        await asyncio.sleep(0.03)
    yield "\n"


@app.post("/query")
async def query(q: Query):
    return StreamingResponse(stream_report(q.query), media_type="text/plain")


@app.get("/skills")
async def list_skills():
    skills = []
    if not SKILLS_DIR.exists():
        return {"skills": [], "total": 0}
    for item in sorted(SKILLS_DIR.iterdir()):
        skill_file = (item / "SKILL.md") if item.is_dir() \
                     else item if item.suffix == ".md" else None
        if not skill_file or not skill_file.exists():
            continue
        content   = skill_file.read_text(errors="replace")
        shortcuts = []
        in_sc     = False
        for line in content.splitlines():
            if "## Reasoning shortcuts" in line:
                in_sc = True; continue
            if in_sc and line.startswith("## "):
                break
            if in_sc and line.startswith("- [20"):
                shortcuts.append(line.strip())
        skills.append({
            "name":           item.name if item.is_dir() else item.stem,
            "has_shortcuts":  len(shortcuts) > 0,
            "shortcut_count": len(shortcuts),
            "shortcuts":      shortcuts[-3:],
            "modified":       datetime.fromtimestamp(
                                  skill_file.stat().st_mtime).isoformat(),
        })
    return {"skills": skills, "total": len(skills)}


@app.get("/stats")
async def stats():
    if DF is None:
        return {"error": "Dataset not loaded"}
    return {
        "total":    len(DF),
        "fixes":    int(DF["unimplemented_fix"].notna().sum()),
        "nerc":     int(DF["nerc_label"].notna().sum()),
        "critical": int((DF["severity"] == "CRITICAL").sum()),
        "date_min": safe_date(DF["event_date"].min()),
        "date_max": safe_date(DF["event_date"].max()),
    }


@app.get("/health")
async def health():
    return {
        "status":         "ok",
        "dataset_loaded": DF is not None,
        "records":        len(DF) if DF is not None else 0,
        "gridtrace_dir":  str(GRIDTRACE_DIR),
        "skills_dir":     str(SKILLS_DIR),
        "time":           datetime.now().isoformat(),
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=HOST, port=PORT, log_level="info")
