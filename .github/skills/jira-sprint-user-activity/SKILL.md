---
name: jira-sprint-user-activity
description: >
  Generate comprehensive JIRA activity reports for a specific user with flexible scope options.
  Can analyze activity during specific sprints, projects, or across all user activity.
  Use when users ask to "check JIRA activity", "review sprint work", "analyze user contributions", 
  "prepare 1-on-1 meetings", "track productivity", or need detailed activity summaries.
  Also triggers for requests like "show me what John worked on in Sprint 24.1", "show all activity for user X",
  or "generate activity report for last sprint". Outputs both markdown reports and JSON data.
owner: Manulife Financial Corporation
classification: Internal
version: "3.0"
pii_prohibited: true
---

# JIRA User Activity Reporter (Flexible Scope)

> **This skill is the property of Manulife Financial Corporation.**
> **It is intended for internal use by authorized Manulife personnel only.**
> **This skill must not process, store, or transmit personally identifiable information (PII).**

Generate comprehensive activity reports showing JIRA work performed by a specific user with flexible scope options. Can analyze activity during specific sprints, within specific projects, or across all user activity regardless of sprint/project boundaries. Enhanced with dual output formats (markdown + JSON), detailed analytics, and modular integration with the jira-cli skill. Perfect for engineering managers, team leads, performance reviews, and 1-on-1 preparation.

## When to use this skill

Use this skill when you need to:
- **Prepare for 1-on-1 meetings** with team members or reports  
- **Conduct performance reviews** with detailed work evidence
- **Analyze individual productivity** across any time period or scope
- **Generate sprint retrospective** data for specific team members  
- **Track story point delivery** and velocity metrics
- **Review work completion rates** and cycle times across sprints/projects
- **Document achievements** for promotion or review cycles across user's full activity
- **Export activity data** for further analysis or reporting
- **Analyze cross-project contributions** for users working on multiple teams
- **Generate comprehensive user work history** regardless of sprint boundaries

**Flexible Scope Options:**
- **Sprint-specific:** "Show me John's work in Sprint 24.1" 
- **Project-specific:** "Analyze Jane's activity in project GBSLR"
- **User-wide:** "Generate complete activity report for user X"
- **Time-bound:** "Show user activity in the past 30 days"
- **Cross-project:** "Analyze user's work across all projects"

Triggers on phrases like: "check JIRA activity", "review sprint work", "what did [user] work on", "generate activity report", "show productivity data", "1-on-1 prep", "performance review data", "export sprint analytics", "show all user activity", "analyze user across projects", or "generate comprehensive user report".

## Prerequisites  

1. **JIRA CLI skill available** - This skill leverages the jira-cli skill for all JIRA operations
2. **Valid JIRA API token** set in environment: `JIRA_API_TOKEN` 
3. **Project access** - You must have permission to view the target user's JIRA activity
4. **User information** - Know the JIRA username/email you want to analyze
5. **Scope parameters (optional)** - Sprint name, project key, or date range for focused analysis

## Workflow

### Step 1 — Gather Input Parameters (Flexible)

Prompt the user for required and optional inputs with intelligent defaults:

**Required:**
```
Username: [JIRA username/email of the person to analyze]
```

**Optional (for scope refinement):**
```
Sprint Name: [Name of sprint to analyze, e.g., "Sprint 24.1" - leave blank for all sprints]
Project Key: [JIRA project key, e.g., "GBSLR" - leave blank for all projects]
Date Range: [Custom date range, e.g., "last 30 days" - leave blank for all time]
```

**Scope Resolution Logic:**
- **If Sprint Name provided:** Focus on specific sprint activity
- **If Project Key provided:** Focus on specific project activity
- **If Date Range provided:** Focus on time-bounded activity
- **If none provided:** Generate comprehensive user activity report across all projects and sprints
- **If multiple provided:** Use intersection (e.g., Sprint + Project = sprint activity within that project)

Validate inputs by using the jira-cli skill to:
- Confirm the username exists in JIRA
- Verify sprint name is valid (if provided)
- Verify project key is valid (if provided)
- Check user permissions to access the data

### Step 2 — Build Dynamic JQL Queries

Construct appropriate JQL queries based on provided scope parameters:

**Base Query Components:**
```jql
# User activity base
(assignee = 'username' OR reporter = 'username' OR comment ~ 'username')
```

**Scope Modifiers (added as needed):**
```jql
# Sprint-specific
AND sprint = "Sprint Name"

# Project-specific  
AND project = "PROJECT_KEY"

# Date range
AND (created >= 'YYYY-MM-DD' OR updated >= 'YYYY-MM-DD')

# Combined example: User + Project + Date Range
(assignee = 'user@company.com' OR reporter = 'user@company.com') 
AND project = "GBSLR" 
AND updated >= '2026-04-01'
```

**Query Scenarios:**
1. **Sprint-specific:** `sprint = "S2.2 2026 Ritchie" AND (assignee = 'user' OR reporter = 'user')`
2. **Project-specific:** `project = "GBSLR" AND (assignee = 'user' OR reporter = 'user')`  
3. **All activity:** `(assignee = 'user' OR reporter = 'user' OR comment ~ 'user')`
4. **Date-bounded:** `updated >= '2026-04-01' AND (assignee = 'user' OR reporter = 'user')`

### Step 3 — Collect Comprehensive Activity Data

### Step 3 — Collect Comprehensive Activity Data

Use the jira-cli skill to systematically gather all activity data based on determined scope. Execute these operations through the jira-cli skill:

**Core Issue Data (scope-adjusted):**
- Issues assigned to user during the specified period/scope
- Issues created by user during the specified period/scope
- Issues the user commented on or updated
- Issues the user reviewed or transitioned

**Enhanced Metrics:**
- Story point assignments and completions
- Issue status progression tracking (To Do → In Progress → Code Review → Done)
- Time tracking data (if available in JIRA)
- Priority distribution analysis
- Issue type breakdown (Story, Bug, Task, Epic)
- Cross-project collaboration indicators (when analyzing all projects)

**Context Data (scope-dependent):**
- **Sprint Context:** Sprint start/end dates, goals (if sprint-specific)
- **Project Context:** Project details, team information (if project-specific)
- **Time Context:** Activity distribution over specified period
- **Cross-System Context:** Multi-project patterns and collaboration

### Step 4 — Calculate Enhanced Analytics (Scope-Aware)

### Step 4 — Calculate Enhanced Analytics (Scope-Aware)

Process the collected data to generate insights appropriate for the analysis scope:

**Velocity & Delivery Metrics:**
- Story points completed vs. committed (sprint-specific or aggregated)
- Individual velocity trends across time periods
- Completion rate by issue type and priority
- Average cycle time per issue
- Cross-project velocity comparison (if applicable)

**Work Pattern Analysis:**  
- Daily/weekly/monthly activity distribution (based on scope)
- Sprint/project commitment vs. actual delivery patterns
- Cross-team collaboration indicators
- Quality metrics (bug creation vs. bug fixing)
- Work distribution across projects (if multi-project scope)

**Progress Tracking:**
- Status transition timestamps and patterns
- Issues started vs. completed across scope
- Work-in-progress trends
- Bottleneck identification across projects/sprints
- Cross-project coordination patterns

**Scope-Specific Analytics:**
- **Sprint Analysis:** Sprint velocity, commitment accuracy, team comparison
- **Project Analysis:** Project contribution patterns, team integration
- **All-Activity Analysis:** Overall productivity trends, skill development indicators
- **Time-Bounded Analysis:** Productivity patterns over custom time periods

### Step 5 — Generate Flexible Output Format

Create both human-readable and machine-processible outputs that adapt to the analysis scope:

## Output Format

The skill generates **two outputs** with scope-aware formatting:

### 1. Markdown Report (Human-Readable, Scope-Adaptive)

```markdown
# JIRA Activity Report

**User:** [USERNAME]  
**Analysis Scope:** [SCOPE_DESCRIPTION]  
**Report Date:** [CURRENT_DATE]  
**Analysis Period:** [PERIOD_DESCRIPTION]

## Executive Summary

[2-3 sentences summarizing key achievements, productivity patterns, and notable insights across the analysis scope]

**Key Metrics:**
- **Issues Analyzed:** [TOTAL_ISSUES] across [SCOPE_DETAILS]
- **Story Points Delivered:** [COMPLETED_POINTS] / [COMMITTED_POINTS] ([PERCENTAGE]%)  
- **Completion Rate:** [COMPLETED_COUNT] / [TOTAL_ASSIGNED] ([PERCENTAGE]%)
- **Average Cycle Time:** [DAYS] days
- **Activity Span:** [TIME_SPAN] ([START_DATE] to [END_DATE])

## Scope Breakdown

### [Dynamic section based on scope]
**Sprint Analysis** (if sprint-specific):
- Sprint: [SPRINT_NAME]
- Sprint Velocity: [POINTS] points
- Team Comparison: [COMPARISON_DATA]

**Project Analysis** (if project-specific):
- Project: [PROJECT_KEY] 
- Project Contribution: [PERCENTAGE]% of user's total activity
- Cross-Project Patterns: [PATTERNS]

**Comprehensive Analysis** (if all-activity):
- Total Projects: [COUNT]
- Total Sprints: [COUNT]  
- Activity Timeline: [TIMELINE_SUMMARY]

## Issues Overview

| Issue Key | Summary | Status | Type | Priority | Story Points | Project | Sprint | Cycle Time |
|-----------|---------|--------|------|----------|--------------|---------|---------|------------|
| [KEY] | [SUMMARY] | [STATUS] | [TYPE] | [PRIORITY] | [POINTS] | [PROJECT] | [SPRINT] | [DAYS] |

## Activity Analysis

### Completed Work ✅ 
- **Stories:** [COUNT] issues ([POINTS] points)
- **Bugs:** [COUNT] issues  
- **Tasks:** [COUNT] issues
- **Total Delivery:** [TOTAL_POINTS] story points
- **Cross-Project Contributions:** [PROJECT_LIST]

### Work In Progress 🔄
- **Active Issues:** [COUNT]
- **Blocked Issues:** [COUNT]  
- **Code Review:** [COUNT]

### Collaboration & Communication 💬
- **Issues Commented:** [COUNT]
- **Cross-team Work:** [COUNT] issues across [PROJECT_COUNT] projects
- **Review Participation:** [COUNT] reviews

## Performance Insights

### Productivity Patterns
- **Activity Distribution:** [BREAKDOWN_BY_TIMEPERIOD]
- **Peak Productivity:** [INSIGHTS]
- **Consistency:** [TREND_ANALYSIS]

### Work Distribution  
- **By Project:** [PROJECT_BREAKDOWN]
- **By Type:** Feature [%]% | Bugs [%]% | Tasks [%]%
- **By Priority:** High [%]% | Medium [%]% | Low [%]%

### Quality Indicators  
- **Bugs Created:** [COUNT]
- **Bugs Fixed:** [COUNT]
- **Rework Rate:** [PERCENTAGE]%

### Cross-Project Insights (if applicable)
- **Primary Projects:** [LIST_WITH_PERCENTAGES]
- **Collaboration Patterns:** [CROSS_TEAM_INSIGHTS]
- **Expertise Areas:** [DOMAIN_ANALYSIS]

## Achievements & Highlights

[Bullet points highlighting significant accomplishments, complex issues resolved, and notable contributions across the analysis scope]

## Areas for Discussion

[Scope-appropriate talking points: sprint retrospectives, project performance, overall productivity patterns, cross-team collaboration opportunities]

## Recommendations

[Data-driven suggestions based on scope: sprint improvements, project focus areas, cross-team opportunities, skill development]

---
*Report generated by Manulife JIRA User Activity Analyzer*  
*Scope: [SCOPE_SUMMARY]*
```

### 2. JSON Data Export (Machine-Readable, Scope-Flexible)

```json
{
  "report_metadata": {
    "username": "[USERNAME]", 
    "analysis_scope": {
      "type": "[sprint|project|all_activity|date_range|custom]",
      "sprint_name": "[SPRINT_NAME]", 
      "project_key": "[PROJECT_KEY]",
      "date_range": {
        "start": "[ISO_DATE]",
        "end": "[ISO_DATE]"
      },
      "scope_description": "[HUMAN_READABLE_SCOPE]"
    },
    "report_date": "[ISO_DATE]",
    "analysis_period": {
      "start": "[ISO_DATE]",
      "end": "[ISO_DATE]",
      "duration_days": "[NUMBER]"
    }
  },
  "summary_metrics": {
    "total_issues": "[NUMBER]",
    "completed_issues": "[NUMBER]",
    "completion_rate": "[PERCENTAGE]",
    "story_points_committed": "[NUMBER]",
    "story_points_completed": "[NUMBER]",
    "velocity": "[NUMBER]",
    "avg_cycle_time_days": "[NUMBER]",
    "projects_involved": "[ARRAY_OF_PROJECT_KEYS]",
    "sprints_involved": "[ARRAY_OF_SPRINT_NAMES]"
  },
  "issue_details": [
    {
      "key": "[ISSUE_KEY]",
      "summary": "[SUMMARY]",
      "status": "[STATUS]",
      "issue_type": "[TYPE]",
      "priority": "[PRIORITY]",
      "story_points": "[NUMBER]",
      "project": "[PROJECT_KEY]",
      "sprint": "[SPRINT_NAME]",
      "created_date": "[ISO_DATE]",
      "resolved_date": "[ISO_DATE]",
      "cycle_time_days": "[NUMBER]",
      "assignee": "[USERNAME]",
      "reporter": "[USERNAME]"
    }
  ],
  "activity_analysis": {
    "work_distribution": {
      "by_type": {
        "story": {"count": "[NUMBER]", "points": "[NUMBER]"},
        "bug": {"count": "[NUMBER]", "points": "[NUMBER]"},
        "task": {"count": "[NUMBER]", "points": "[NUMBER]"}
      },
      "by_priority": {
        "highest": "[NUMBER]",
        "high": "[NUMBER]", 
        "medium": "[NUMBER]",
        "low": "[NUMBER]"
      },
      "by_project": {
        "[PROJECT_KEY]": {
          "count": "[NUMBER]",
          "points": "[NUMBER]",
          "percentage": "[NUMBER]"
        }
      }
    },
    "collaboration_metrics": {
      "issues_commented": "[NUMBER]",
      "cross_team_issues": "[NUMBER]",
      "review_participation": "[NUMBER]"
    }
  },
  "performance_insights": {
    "productivity_trends": {
      "daily_activity": "[ARRAY_OF_DAILY_METRICS]",
      "weekly_patterns": "[PATTERN_ANALYSIS]",
      "peak_productivity_periods": "[ANALYSIS]"
    },
    "quality_indicators": {
      "bugs_created": "[NUMBER]",
      "bugs_fixed": "[NUMBER]",
      "rework_rate": "[PERCENTAGE]"
    },
    "cross_project_patterns": {
      "primary_projects": "[ARRAY_WITH_PERCENTAGES]",
      "collaboration_frequency": "[METRICS]",
      "expertise_areas": "[DOMAIN_ANALYSIS]"
    }
  },
  "recommendations": {
    "scope_specific": "[ARRAY_OF_RECOMMENDATIONS]",
    "development_opportunities": "[ARRAY]",
    "process_improvements": "[ARRAY]"
  },
  "scope_metadata": {
    "analysis_type": "[SPRINT|PROJECT|COMPREHENSIVE|CUSTOM]",
    "data_completeness": "[PERCENTAGE]",
    "limitations": "[ARRAY_OF_LIMITATIONS]",
    "confidence_level": "[HIGH|MEDIUM|LOW]"
  }
}
    "story_points_committed": [NUMBER],
    "story_points_delivered": [NUMBER], 
    "delivery_percentage": [PERCENTAGE],
    "issues_assigned": [NUMBER],
    "issues_completed": [NUMBER],
    "completion_percentage": [PERCENTAGE],
    "average_cycle_time_days": [NUMBER],
    "velocity_points_per_day": [NUMBER]
  },
  "issues": [
    {
      "key": "[ISSUE_KEY]",
      "summary": "[SUMMARY]", 
      "status": "[STATUS]",
      "issue_type": "[TYPE]",
      "priority": "[PRIORITY]",
      "story_points": [NUMBER],
      "created_date": "[ISO_DATE]",
      "updated_date": "[ISO_DATE]", 
      "resolved_date": "[ISO_DATE]",
      "cycle_time_days": [NUMBER],
      "status_transitions": [
        {
          "from_status": "[STATUS]",
          "to_status": "[STATUS]", 
          "transition_date": "[ISO_DATE]"
        }
      ],
      "comments_count": [NUMBER],
      "assignee_changes": [NUMBER]
    }
  ],
  "activity_breakdown": {
    "by_type": {
      "story": {"count": [NUMBER], "points": [NUMBER]},
      "bug": {"count": [NUMBER], "points": [NUMBER]},
      "task": {"count": [NUMBER], "points": [NUMBER]},
      "epic": {"count": [NUMBER], "points": [NUMBER]}
    },
    "by_status": {
      "completed": [NUMBER],
      "in_progress": [NUMBER], 
      "blocked": [NUMBER],
      "code_review": [NUMBER]
    },
    "by_priority": {
      "critical": [NUMBER],
      "high": [NUMBER],
      "medium": [NUMBER], 
      "low": [NUMBER]
    }
  },
  "collaboration_metrics": {
    "issues_commented": [NUMBER],
    "cross_team_issues": [NUMBER],
    "review_participation": [NUMBER],
    "knowledge_sharing_indicators": [NUMBER]
  },
  "performance_analysis": {
    "velocity_trend": "[IMPROVING|STABLE|DECLINING]",
    "work_distribution": {
      "feature_development": [PERCENTAGE],
      "bug_fixes": [PERCENTAGE],
      "technical_tasks": [PERCENTAGE]
    },
    "quality_metrics": {
      "bugs_created": [NUMBER],
      "bugs_fixed": [NUMBER],
      "rework_percentage": [PERCENTAGE]
    }
  }
}
```

## Usage Examples

### Example 1: Sprint-Specific Analysis (Original Behavior)
**Input:** 
- Username: `pandyru@mfcgd.com`
- Sprint Name: `S2.2 2026 Ritchie`
- Project Key: `GBSLR`

**Output:** Traditional sprint-focused report showing activity within the specific sprint and project.

### Example 2: All User Activity (New Capability)
**Input:**
- Username: `pandyru@mfcgd.com`
- Sprint Name: _(leave blank)_
- Project Key: _(leave blank)_

**Output:** Comprehensive report showing all JIRA activity for the user across all projects and sprints.

### Example 3: Project-Specific Analysis (New Capability)
**Input:**
- Username: `pandyru@mfcgd.com`
- Sprint Name: _(leave blank)_
- Project Key: `GBSLR`

**Output:** Report showing all user activity within the GBSLR project, across all sprints.

### Example 4: Time-Bounded Analysis (New Capability)
**Input:**
- Username: `pandyru@mfcgd.com`
- Sprint Name: _(leave blank)_
- Project Key: _(leave blank)_
- Date Range: `last 30 days`

**Output:** Report showing user activity in the past 30 days across all projects and sprints.

### Example 5: Combined Scope (New Capability)
**Input:**
- Username: `pandyru@mfcgd.com`
- Sprint Name: `S2.2 2026 Ritchie`
- Project Key: _(leave blank)_

**Output:** Report showing user activity in the specific sprint across all projects they worked on during that sprint.

## Backward Compatibility

This enhanced version maintains full backward compatibility with existing implementations:
- All existing manager-oneone-prep skill calls will continue to work unchanged
- Sprint + Project combinations produce identical outputs to v2.0
- Only new capabilities are additive - no breaking changes

## File Output Management

The skill automatically saves both outputs with scope-aware naming:

**Naming Convention:**
- **Sprint-specific:** `[username]_[sprint_name]_activity_report.md` and `[username]_[sprint_name]_activity_data.json`
- **Project-specific:** `[username]_[project_key]_activity_report.md` and `[username]_[project_key]_activity_data.json`
- **All activity:** `[username]_comprehensive_activity_report.md` and `[username]_comprehensive_activity_data.json`
- **Date-range:** `[username]_[start_date]_to_[end_date]_activity_report.md` and `[username]_[start_date]_to_[end_date]_activity_data.json`

**Examples:**
1. `pandyru_S2.2_2026_Ritchie_activity_report.md` (sprint-specific)
2. `pandyru_GBSLR_activity_report.md` (project-specific)
3. `pandyru_comprehensive_activity_report.md` (all activity)
4. `pandyru_2026-04-01_to_2026-04-28_activity_report.md` (date-range)

Files are saved to the current working directory and the user is notified of the file locations for easy access.

## Integration with jira-cli Skill

This skill is designed as a **composable enhancement** to the jira-cli skill. It:

- Uses jira-cli for all JIRA API interactions
- Leverages jira-cli's authentication and error handling  
- Builds upon jira-cli's data retrieval capabilities
- Adds analytical processing and enhanced reporting on top of jira-cli's core functionality

This modular approach ensures maintainability and reusability across the Manulife AI skills ecosystem.

## Security & Privacy Notes

- **No PII Processing:** This skill analyzes work patterns and productivity metrics without processing personal identifiable information
- **Access Control:** Respects existing JIRA permissions - users can only analyze activity they have permission to view
- **Data Retention:** Generated reports are saved locally; no data is transmitted to external systems
- **Audit Compliance:** All JIRA queries are performed through authenticated, logged API calls

## Troubleshooting

**Common Issues:**
- **"User not found":** Verify the username/email is correct and exists in JIRA
- **"Sprint not found":** Check sprint name spelling and ensure it exists in the project (if using sprint-specific analysis)
- **"Project not found":** Check project key spelling and ensure it exists (if using project-specific analysis)
- **"Permission denied":** Confirm you have access to view the user's issues and the specified project(s)
- **"No data returned":** Verify the user had activity during the specified scope (sprint/project/date range)
- **"Too much data returned":** For comprehensive analysis, consider narrowing scope with date ranges or specific projects

**Scope-Specific Troubleshooting:**
- **All-Activity Analysis:** May return large datasets; consider using date ranges for better performance
- **Cross-Project Analysis:** Ensure you have permissions across all projects the user has worked on
- **Date Range Analysis:** Verify date format and ensure the range includes periods of user activity

**Performance Notes:**
- **Large Scope Analysis:** All-activity and cross-project reports may take longer to generate
- **Rate Limiting:** JIRA API rate limits may affect comprehensive analysis; the skill will handle retries automatically

**Dependencies:**
- Requires jira-cli skill to be available and functional
- Requires valid JIRA_API_TOKEN environment variable
- Requires network access to Manulife JIRA instance