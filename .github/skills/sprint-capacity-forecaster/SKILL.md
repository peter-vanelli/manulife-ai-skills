---
name: sprint-capacity-forecaster
description: >
  Analyzes historical Jira sprint data to calculate sprint velocity, commitment accuracy, and predictability,
  then forecasts future sprint capacity with actionable recommendations. Use this skill whenever a user wants
  to understand their team's sprint delivery patterns, forecast how many story points they can commit to in
  upcoming sprints, or improve sprint predictability. Invoke it when users mention sprint velocity, capacity
  planning, sprint forecasting, commitment vs completion ratios, or ask questions like "how many points can
  we commit next sprint?", "why does our team keep missing sprint goals?", or "analyze our sprint history" —
  even if they don't explicitly name this skill.
owner: Manulife Financial Corporation
classification: Internal
version: "1.0"
pii_prohibited: true
---

# Sprint Capacity Forecaster

> **This skill is the property of Manulife Financial Corporation.**
> **It is intended for internal use by authorized Manulife personnel only.**
> **This skill must not process, store, or transmit personally identifiable information (PII).**

Analyzes completed Jira sprints to surface velocity trends, commitment accuracy, and predictability metrics.
Uses that history to forecast capacity for upcoming sprints and generates actionable recommendations to help
the team improve delivery consistency.

## When to use this skill

- User provides a Jira project key and sprint names and wants a capacity or velocity analysis
- User asks how many story points their team can realistically commit to in upcoming sprints
- User wants to understand why their team keeps missing sprint commitments
- User requests sprint predictability metrics or delivery trend analysis
- User asks for sprint forecasting, velocity tracking, or commitment vs completion comparison

## Prerequisites

1. **jira-cli installed and configured**: Install from [https://github.com/ankitpokhrel/jira-cli](https://github.com/ankitpokhrel/jira-cli) and run `jira init`
2. **`JIRA_API_TOKEN` environment variable set**: `export JIRA_API_TOKEN="your-token"` — never hardcode the token value in any file or command
3. **Python 3.8+** available in the environment for running the bundled analysis script

## Inputs

| Input | Required | Default | Description |
|-------|----------|---------|-------------|
| `Project` | Yes | — | Jira project key (e.g. `GBSLF`) |
| `Sprints` | Yes | — | 2–6 sprint names separated by semicolons |
| `Forecasted sprints` | No | `3` | Number of future sprints to forecast (max: 10) |

**Example input:**
```
Project: GBSLF
Sprints: Fowler 2026 Q1 Sprint 1.1; Fowler 2026 Q1 Sprint 1.2; Fowler 2026 Q1 Sprint 1.3
Forecasted sprints: 3
```

**Input validation — check these before proceeding:**
- **Project key**: must match `[A-Z][A-Z0-9]+` (uppercase letters and digits only, starts with a letter). If it doesn't match, stop and ask the user to correct it.
- **Sprint names**: split on `;` and trim whitespace from each entry. If fewer than 2 or more than 6 sprint names result, stop and tell the user: *"Please provide between 2 and 6 sprint names. You provided N."*
- **Forecast count**: must be a positive integer between 1 and 10. Default to `3` if not provided.

---

## Workflow

### Step 1 — Find the Board ID

List all boards and find the first one whose project matches the provided key:

```bash
jira board list --plain --no-headers
```

Parse the output to find rows containing the project key. Use the **first matching board ID**. Inform the user which board was selected, e.g. *"Using board: GBSLF Board (ID: 42)"*.

If no board is found, stop and ask the user to verify the project key.

### Step 2 — Retrieve Sprint Metadata

Fetch all sprints for the board to extract start and end dates:

```bash
jira sprint list --board <BOARD_ID> --raw
```

From the JSON response, find each user-supplied sprint name (match on the `name` field, case-insensitive). Extract:
- `id` — numeric sprint ID
- `name` — exact sprint name as returned by Jira
- `startDate` — convert ISO 8601 to `YYYY-MM-DD`
- `endDate` — convert ISO 8601 to `YYYY-MM-DD`

If a sprint name is not found, stop and tell the user: *"Sprint '[name]' was not found on board [board name]. Please check the sprint name and try again."*

### Step 3 — Retrieve Completed Issues Per Sprint

For each sprint, retrieve all issues that transitioned to **Done** *during* the sprint's date window. Sprint names must be double-quoted in JQL to prevent query injection.

```bash
jira issue list \
  --jql 'project = "PROJECT_KEY" AND sprint = "SPRINT_NAME" AND status changed to "Done" during ("START_DATE", "END_DATE")' \
  --raw --paginate
```

Store the raw JSON issue array for each sprint.

### Step 4 — Retrieve All Sprint Issues (for Commitment)

For each sprint, retrieve all issues ever assigned to the sprint to determine the full committed scope:

```bash
jira issue list \
  --jql 'project = "PROJECT_KEY" AND sprint = "SPRINT_NAME"' \
  --raw --paginate
```

Store the raw JSON issue array for each sprint.

> **Commitment note**: This captures the final sprint scope — including any issues added mid-sprint — rather than the initial commitment at sprint start, since historical pre-sprint snapshots are not accessible via the API. This limitation is noted in the output report.

### Step 5 — Assemble the Data File

Construct a JSON file at a temporary path (e.g. `/tmp/sprint_data.json`) using the following structure. This file contains only issue keys, story point values, and sprint names — no PII.

```json
{
  "project": "PROJECT_KEY",
  "forecast_count": 3,
  "sprints": [
    {
      "name": "Sprint Name",
      "start_date": "YYYY-MM-DD",
      "end_date": "YYYY-MM-DD",
      "completed_issues": [],
      "all_issues": []
    }
  ]
}
```

`completed_issues` and `all_issues` contain the raw Jira issue objects from Steps 3 and 4 respectively. The analysis script reads `fields.customfield_10022` (story points) and `fields.customfield_10020` (sprint membership) from each issue.

### Step 6 — Run the Analysis Script

```bash
python .github/skills/sprint-capacity-forecaster/scripts/analyze_capacity.py \
  /tmp/sprint_data.json \
  --forecast <FORECAST_COUNT>
```

The script prints a full markdown report to stdout. Capture and display it.

### Step 7 — Present the Report

Display the markdown report to the user. The report contains:
- Sprint-by-sprint analysis table with committed SP, completed SP, and predictability %
- Forecasted capacity for the next N sprints with confidence range
- Actionable recommendations to improve sprint predictability
- Any caveats about thin history or data quality

---

## Output Format

```
## Sprint Capacity Analysis — PROJECT_KEY

> ⚠ **Thin history caveat**: ...  [only shown when fewer than 4 sprints provided]

### Historical Sprint Performance

| Sprint | Committed SP | Completed SP | Predictability |
|--------|-------------|--------------|----------------|
| Sprint 1.1 | 60 | 50 | 83% |
| Sprint 1.2 | 80 | 75 | 94% |
| Sprint 1.3 | 65 | 32 | 49% |
| **Average** | **68** | **52** | **76%** |

> ℹ Committed story points reflect the final sprint scope...

### Forecasted Sprint Capacity (Next 3 Sprints)

| Sprint | Forecast (SP) | Confidence Range |
|--------|---------------|-----------------|
| Forecast Sprint 1 | 53 | 32–74 |
| Forecast Sprint 2 | 53 | 32–74 |
| Forecast Sprint 3 | 53 | 32–74 |

### Recommendations

1. ...
2. ...
```

---

## Security

- Sprint names are always **double-quoted in JQL** to prevent query injection.
- The project key is validated against `[A-Z][A-Z0-9]+` before use in any command or query.
- `JIRA_API_TOKEN` must be set as an environment variable — never embed the token value inline.
- The temporary data file written to `/tmp/` contains only issue keys, story point counts, and sprint names — no PII.

## Reference files

| File | When to read |
|------|-------------|
| `.github/skills/jira-cli/SKILL.md` | If you need to troubleshoot jira-cli commands or available flags |
