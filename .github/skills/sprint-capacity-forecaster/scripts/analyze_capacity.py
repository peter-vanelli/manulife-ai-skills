#!/usr/bin/env python3
"""
Sprint Capacity Forecaster — Analysis Script
Manulife Financial Corporation — Internal Use Only

Reads a sprint data JSON file, calculates committed vs completed story points per sprint,
applies multi-sprint deduplication, forecasts future capacity using weighted moving average,
and prints a formatted markdown report to stdout.

Usage:
    python analyze_capacity.py <data_file.json> [--forecast N]

Input JSON schema:
    {
      "project": "PROJECT_KEY",
      "forecast_count": 3,          # optional, overridden by --forecast flag
      "sprints": [
        {
          "name": "Sprint Name",
          "start_date": "YYYY-MM-DD",
          "end_date": "YYYY-MM-DD",
          "completed_issues": [...], # Jira issue objects: transitioned to Done in sprint window
          "all_issues": [...]        # Jira issue objects: all issues ever in the sprint
        }
      ]
    }

Each Jira issue object uses:
    fields.customfield_10022  — story points (float or null)
    fields.customfield_10020  — sprint membership (list of sprint objects with id, name)
"""

import argparse
import json
import math
import sys
from typing import Any


# ---------------------------------------------------------------------------
# Issue helpers
# ---------------------------------------------------------------------------

def get_story_points(issue: dict) -> float:
    """Extract story points from a Jira issue object. Returns 0.0 if absent."""
    sp = issue.get("fields", {}).get("customfield_10022")
    if sp is None:
        return 0.0
    try:
        return float(sp)
    except (TypeError, ValueError):
        return 0.0


def get_latest_sprint_name(issue: dict) -> str | None:
    """
    Return the name of the latest sprint the issue belongs to.
    'Latest' is determined by the highest sprint ID in the issue's sprint list.
    Returns None if the issue has no sprint membership data.
    """
    sprints = issue.get("fields", {}).get("customfield_10020")
    if not sprints or not isinstance(sprints, list):
        return None
    valid = [s for s in sprints if isinstance(s, dict) and "id" in s]
    if not valid:
        return None
    latest = max(valid, key=lambda s: s.get("id", 0))
    return latest.get("name")


# ---------------------------------------------------------------------------
# Per-sprint statistics
# ---------------------------------------------------------------------------

def calc_sprint_stats(sprint_data: dict) -> dict:
    """
    Calculate committed SP, completed SP, and predictability % for a single sprint.

    Multi-sprint deduplication: an issue is only counted toward this sprint if the
    latest sprint in the issue's sprint membership matches the current sprint name.
    Issues with no sprint membership data are included (treated as belonging here).
    """
    sprint_name = sprint_data["name"]

    committed = 0.0
    for issue in sprint_data.get("all_issues", []):
        latest = get_latest_sprint_name(issue)
        if latest is None or latest == sprint_name:
            committed += get_story_points(issue)

    completed = 0.0
    for issue in sprint_data.get("completed_issues", []):
        latest = get_latest_sprint_name(issue)
        if latest is None or latest == sprint_name:
            completed += get_story_points(issue)

    predictability = (completed / committed * 100.0) if committed > 0 else 0.0

    return {
        "name": sprint_name,
        "committed": committed,
        "completed": completed,
        "predictability": predictability,
    }


# ---------------------------------------------------------------------------
# Forecasting
# ---------------------------------------------------------------------------

def weighted_moving_average(values: list) -> float:
    """
    Weighted moving average where more recent values receive higher weight.
    Weight for the i-th value (0-indexed from oldest) = i + 1.
    """
    if not values:
        return 0.0
    weights = list(range(1, len(values) + 1))
    total_weight = sum(weights)
    return sum(v * w for v, w in zip(values, weights)) / total_weight


def population_stddev(values: list) -> float:
    """Population standard deviation. Returns 0.0 for fewer than 2 values."""
    if len(values) < 2:
        return 0.0
    mean = sum(values) / len(values)
    variance = sum((v - mean) ** 2 for v in values) / len(values)
    return math.sqrt(variance)


# ---------------------------------------------------------------------------
# Recommendations engine
# ---------------------------------------------------------------------------

def generate_recommendations(stats: list) -> list:
    """
    Generate actionable recommendations based on sprint statistics.
    Rules are applied in priority order; each recommendation targets a specific
    pattern in the data (low predictability, high variance, declining trend, etc.).
    """
    recommendations = []
    predictabilities = [s["predictability"] for s in stats]
    completions = [s["completed"] for s in stats]
    avg_pred = sum(predictabilities) / len(predictabilities)
    vel_mean = sum(completions) / len(completions) if completions else 0.0
    vel_sd = population_stddev(completions)

    # 1. Consistently low predictability
    if avg_pred < 70:
        reduction_pct = round(100 - avg_pred)
        recommendations.append(
            f"**Reduce sprint commitment by ~{reduction_pct}%**: Average predictability is "
            f"{avg_pred:.0f}%, well below the healthy 70% threshold. Right-sizing commitment "
            "to match actual delivery capacity will make sprint goals achievable and reduce "
            "end-of-sprint scramble."
        )
    elif avg_pred < 85:
        recommendations.append(
            "**Tighten estimation practices**: Average predictability is between 70–85%. "
            "Run a brief retrospective on stories that weren't completed to identify whether "
            "estimates were off, scope was added mid-sprint, or dependencies caused delays."
        )

    # 2. High velocity variance (coefficient of variation > 30%)
    if vel_mean > 0 and (vel_sd / vel_mean) > 0.30:
        recommendations.append(
            f"**Investigate causes of velocity variance**: Completed story points vary "
            f"significantly (±{vel_sd:.0f} SP around a mean of {vel_mean:.0f} SP). Common "
            "causes include unplanned team absences, mid-sprint scope changes, underestimated "
            "stories, and external blockers. Tracking these patterns in retrospectives will "
            "help stabilize velocity over time."
        )

    # 3. Declining velocity trend (recent half average < 85% of older half average)
    if len(completions) >= 3:
        split = len(completions) // 2
        older_avg = sum(completions[:split]) / split
        recent_avg = sum(completions[split:]) / len(completions[split:])
        if older_avg > 0 and recent_avg < older_avg * 0.85:
            recommendations.append(
                "**Address declining velocity**: Completed story points have decreased in "
                "recent sprints. This can signal growing technical debt, increasing complexity, "
                "team capacity reduction, or scope creep. Consider a dedicated retrospective "
                "focused on identifying and removing impediments."
            )

    # 4. Any sprint with very low predictability (< 50%)
    bad_sprints = [s for s in stats if s["predictability"] < 50]
    if bad_sprints:
        names = ", ".join(f'"{s["name"]}"' for s in bad_sprints)
        recommendations.append(
            f"**Review low-predictability sprint(s) ({names})**: These sprints completed "
            "less than 50% of committed work. Determine whether the cause was scope added "
            "mid-sprint, over-ambitious commitment, team disruptions, or unresolved blockers — "
            "and apply those learnings to future sprint planning."
        )

    # 5. Strong performance — positive reinforcement
    if avg_pred >= 85 and (vel_mean == 0 or (vel_sd / vel_mean) <= 0.20):
        recommendations.append(
            "**Maintain current practices**: Sprint predictability and velocity consistency "
            "are strong. Continue regular backlog refinement, clear definition of done, and "
            "sprint planning discipline. Consider gradually increasing commitment to find the "
            "team's upper capacity boundary."
        )

    # 6. Backlog refinement reminder (applies when predictability has any room to improve)
    if avg_pred < 90:
        recommendations.append(
            "**Strengthen backlog refinement**: Ensure all sprint candidates are fully refined "
            "(acceptance criteria defined, dependencies identified, estimates agreed by the team) "
            "before sprint planning. Unrefined stories are a leading cause of mid-sprint scope "
            "changes and missed sprint commitments."
        )

    return recommendations


# ---------------------------------------------------------------------------
# Report formatter
# ---------------------------------------------------------------------------

def format_report(project: str, stats: list, forecast_count: int, thin_history: bool) -> str:
    """Generate a formatted markdown report from the analyzed sprint statistics."""
    lines = []

    lines.append(f"## Sprint Capacity Analysis — {project}")
    lines.append("")

    if thin_history:
        lines.append(
            f"> ⚠ **Thin history caveat**: This forecast is based on only {len(stats)} "
            f"sprint(s) of data. Confidence intervals will be wide and the forecast less "
            "reliable. For a stronger forecast, provide at least 4 sprints of historical data."
        )
        lines.append("")

    # --- Historical performance table ---
    lines.append("### Historical Sprint Performance")
    lines.append("")
    lines.append("| Sprint | Committed SP | Completed SP | Predictability |")
    lines.append("|--------|-------------|--------------|----------------|")

    total_committed = 0.0
    total_completed = 0.0
    for s in stats:
        lines.append(
            f"| {s['name']} "
            f"| {s['committed']:.0f} "
            f"| {s['completed']:.0f} "
            f"| {s['predictability']:.0f}% |"
        )
        total_committed += s["committed"]
        total_completed += s["completed"]

    n = len(stats)
    avg_committed = total_committed / n
    avg_completed = total_completed / n
    avg_pred = (total_completed / total_committed * 100.0) if total_committed > 0 else 0.0
    lines.append(
        f"| **Average** | **{avg_committed:.0f}** | **{avg_completed:.0f}** | **{avg_pred:.0f}%** |"
    )
    lines.append("")
    lines.append(
        "> ℹ Committed story points reflect the final sprint scope and may include issues "
        "added mid-sprint, since historical pre-sprint snapshots are not accessible via "
        "the Jira API."
    )
    lines.append("")

    # --- Forecast table ---
    completions = [s["completed"] for s in stats]
    forecast_sp = weighted_moving_average(completions)
    sd = population_stddev(completions)
    low = max(0.0, forecast_sp - sd)
    high = forecast_sp + sd

    sprint_label = "Sprint" if forecast_count == 1 else "Sprints"
    lines.append(f"### Forecasted Sprint Capacity (Next {forecast_count} {sprint_label})")
    lines.append("")
    lines.append("| Sprint | Forecast (SP) | Confidence Range |")
    lines.append("|--------|---------------|-----------------|")
    for i in range(1, forecast_count + 1):
        lines.append(f"| Forecast Sprint {i} | {forecast_sp:.0f} | {low:.0f}–{high:.0f} |")
    lines.append("")
    lines.append(
        "*Forecast method: weighted moving average (more recent sprints weighted higher). "
        "Confidence range: forecast ± 1 standard deviation of historical completed story points.*"
    )
    lines.append("")

    # --- Recommendations ---
    recommendations = generate_recommendations(stats)
    lines.append("### Recommendations")
    lines.append("")
    for i, rec in enumerate(recommendations, 1):
        lines.append(f"{i}. {rec}")
    lines.append("")

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Analyze Jira sprint capacity and generate a forecast report."
    )
    parser.add_argument(
        "data_file",
        help="Path to the sprint data JSON file assembled by the skill workflow.",
    )
    parser.add_argument(
        "--forecast",
        type=int,
        default=None,
        help="Number of future sprints to forecast (1–10, default: value in data file or 3).",
    )
    args = parser.parse_args()

    # Load and validate input file
    try:
        with open(args.data_file, "r", encoding="utf-8-sig") as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"Error: Data file not found: {args.data_file}", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as exc:
        print(f"Error: Invalid JSON in data file: {exc}", file=sys.stderr)
        sys.exit(1)

    project = data.get("project", "UNKNOWN")
    sprints = data.get("sprints", [])

    # Validate sprint count
    if len(sprints) < 2:
        print(
            "Error: At least 2 sprints of data are required for analysis.",
            file=sys.stderr,
        )
        sys.exit(1)
    if len(sprints) > 6:
        print(
            f"Error: A maximum of 6 sprints can be analyzed at once. Got {len(sprints)}.",
            file=sys.stderr,
        )
        sys.exit(1)

    # Resolve forecast count: CLI flag > data file value > default 3
    if args.forecast is not None:
        forecast_count = args.forecast
    else:
        forecast_count = int(data.get("forecast_count", 3))

    if not (1 <= forecast_count <= 10):
        print("Error: Forecast count must be between 1 and 10.", file=sys.stderr)
        sys.exit(1)

    # Analyze and report
    stats = [calc_sprint_stats(s) for s in sprints]
    thin_history = len(stats) < 4
    report = format_report(project, stats, forecast_count, thin_history)
    print(report)


if __name__ == "__main__":
    main()
