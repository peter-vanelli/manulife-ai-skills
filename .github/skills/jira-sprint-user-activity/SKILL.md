---
name: jira-sprint-user-activity
description: >
  Generate comprehensive JIRA activity reports for a specific user during a specific sprint.
  Use when users ask to "check JIRA activity", "review sprint work", "analyze user contributions", 
  "prepare 1-on-1 meetings", "track productivity", or need detailed sprint activity summaries.
  Also triggers for requests like "show me what John worked on in Sprint 24.1" or 
  "generate activity report for last sprint". Outputs both markdown reports and JSON data.
owner: Manulife Financial Corporation
classification: Internal
version: "2.0"
pii_prohibited: true
---

# JIRA Sprint User Activity Reporter

> **This skill is the property of Manulife Financial Corporation.**
> **It is intended for internal use by authorized Manulife personnel only.**
> **This skill must not process, store, or transmit personally identifiable information (PII).**

Generate comprehensive activity reports showing all JIRA work performed by a specific user during a specific sprint. Enhanced with dual output formats (markdown + JSON), detailed analytics, and modular integration with the jira-cli skill. Perfect for engineering managers, team leads, performance reviews, and 1-on-1 preparation.

## When to use this skill

Use this skill when you need to:
- **Prepare for 1-on-1 meetings** with team members or reports  
- **Conduct performance reviews** with detailed work evidence
- **Analyze individual productivity** during sprint periods
- **Generate sprint retrospective** data for specific team members  
- **Track story point delivery** and velocity metrics
- **Review work completion rates** and cycle times
- **Document achievements** for promotion or review cycles
- **Export activity data** for further analysis or reporting

Triggers on phrases like: "check JIRA activity", "review sprint work", "what did [user] work on", "generate activity report", "show productivity data", "1-on-1 prep", "performance review data", or "export sprint analytics".

## Prerequisites  

1. **JIRA CLI skill available** - This skill leverages the jira-cli skill for all JIRA operations
2. **Valid JIRA API token** set in environment: `JIRA_API_TOKEN` 
3. **Project access** - You must have permission to view the target user's JIRA activity
4. **Sprint information** - Know the sprint name you want to analyze

## Workflow

### Step 1 — Gather Input Parameters

Prompt the user for two required inputs:

```
Username: [JIRA username/email of the person to analyze]
Sprint Name: [Name of the sprint to report on, e.g., "Sprint 24.1", "Q1 2024 Sprint 3"]
```

Validate the inputs by using the jira-cli skill to:
- Confirm the username exists in JIRA
- Verify the sprint name is valid  
- Check user permissions to access the data

### Step 2 — Collect Comprehensive Sprint Data

Use the jira-cli skill to systematically gather all activity data. Execute these operations through the jira-cli skill:

**Core Issue Data:**
- Issues assigned to user during the sprint period
- Issues created by user during the sprint 
- Issues the user commented on or updated
- Issues the user reviewed or transitioned

**Enhanced Metrics:**
- Story point assignments and completions
- Issue status progression tracking (To Do → In Progress → Code Review → Done)
- Time tracking data (if available in JIRA)
- Priority distribution analysis
- Issue type breakdown (Story, Bug, Task, Epic)

**Sprint Context:**
- Sprint start and end dates
- Sprint goals and objectives (if documented)
- Team velocity for comparison context

### Step 3 — Calculate Enhanced Analytics

Process the collected data to generate advanced insights:

**Velocity & Delivery Metrics:**
- Story points completed vs. committed
- Individual velocity trend
- Completion rate by issue type
- Average cycle time per issue

**Work Pattern Analysis:**  
- Daily/weekly activity distribution
- Sprint commitment vs. actual delivery
- Cross-team collaboration indicators
- Quality metrics (bug creation vs. bug fixing)

**Progress Tracking:**
- Status transition timestamps
- Issues started vs. completed
- Work-in-progress trends
- Bottleneck identification

### Step 4 — Generate Dual Output Format

Create both human-readable and machine-processable outputs:

## Output Format

The skill generates **two outputs** for maximum utility:

### 1. Markdown Report (Human-Readable)

```markdown
# JIRA Sprint Activity Report

**User:** [USERNAME]  
**Sprint:** [SPRINT_NAME]  
**Report Date:** [CURRENT_DATE]  
**Analysis Period:** [SPRINT_START] to [SPRINT_END]

## Executive Summary

[2-3 sentences summarizing key achievements, velocity, and notable patterns]

**Key Metrics:**
- **Story Points Delivered:** [COMPLETED_POINTS] / [COMMITTED_POINTS] ([PERCENTAGE]%)  
- **Issues Completed:** [COMPLETED_COUNT] / [TOTAL_ASSIGNED] ([PERCENTAGE]%)
- **Average Cycle Time:** [DAYS] days
- **Velocity:** [POINTS_PER_DAY] points/day

## Issues Overview

| Issue Key | Summary | Status | Type | Priority | Story Points | Cycle Time |
|-----------|---------|--------|------|----------|--------------|-------------|
| [KEY] | [SUMMARY] | [STATUS] | [TYPE] | [PRIORITY] | [POINTS] | [DAYS] |

## Activity Analysis

### Completed Work ✅ 
- **Stories:** [COUNT] issues ([POINTS] points)
- **Bugs:** [COUNT] issues  
- **Tasks:** [COUNT] issues
- **Total Delivery:** [TOTAL_POINTS] story points

### Work In Progress 🔄
- **Active Issues:** [COUNT]
- **Blocked Issues:** [COUNT]  
- **Code Review:** [COUNT]

### Collaboration & Communication 💬
- **Issues Commented:** [COUNT]
- **Cross-team Work:** [COUNT] issues
- **Review Participation:** [COUNT] reviews

## Performance Insights

### Velocity Trends
- **Sprint Velocity:** [CURRENT_POINTS] points
- **Historical Average:** [AVG_POINTS] points  
- **Trend:** [IMPROVING/STABLE/DECLINING]

### Work Distribution
- **Feature Development:** [PERCENTAGE]%
- **Bug Fixes:** [PERCENTAGE]%  
- **Technical Tasks:** [PERCENTAGE]%

### Quality Indicators  
- **Bugs Created:** [COUNT]
- **Bugs Fixed:** [COUNT]
- **Rework Rate:** [PERCENTAGE]%

## Achievements & Highlights

[Bullet points highlighting significant accomplishments, complex issues resolved, and notable contributions]

## Areas for Discussion

[Potential talking points for 1-on-1s: blockers encountered, process improvements, skill development opportunities]

## Recommendations

[Data-driven suggestions for next sprint: workload adjustment, focus areas, process improvements]

---
*Report generated by Manulife JIRA Sprint Activity Analyzer*
```

### 2. JSON Data Export (Machine-Readable)

```json
{
  "report_metadata": {
    "username": "[USERNAME]", 
    "sprint_name": "[SPRINT_NAME]",
    "report_date": "[ISO_DATE]",
    "sprint_start": "[ISO_DATE]",
    "sprint_end": "[ISO_DATE]"
  },
  "summary_metrics": {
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

## File Output Management

The skill automatically saves both outputs:

1. **Markdown Report:** `[username]_[sprint]_activity_report.md`
2. **JSON Data:** `[username]_[sprint]_activity_data.json`  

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
- **"Sprint not found":** Check sprint name spelling and ensure it exists in the project  
- **"Permission denied":** Confirm you have access to view the user's issues and the specified project
- **"No data returned":** Verify the user had activity during the specified sprint period

**Dependencies:**
- Requires jira-cli skill to be available and functional
- Requires valid JIRA_API_TOKEN environment variable
- Requires network access to Manulife JIRA instance