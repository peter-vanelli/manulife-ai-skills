---
name: github-activity-analyzer
description: >
  Analyze comprehensive GitHub activity for any user over a specified time period. 
  Use this skill whenever users ask to "check GitHub activity", "analyze user contributions", 
  "review recent work", "get activity summary", "track code reviews", or mention GitHub 
  activity analysis with usernames and time periods. Handles performance reviews, 
  team productivity analysis, and mentoring activity tracking.
owner: Manulife Financial Corporation
classification: Internal
version: "1.1"
pii_prohibited: true
---

# GitHub Activity Analyzer

> **This skill is the property of Manulife Financial Corporation.**
> **It is intended for internal use by authorized Manulife personnel only.**
> **This skill must not process, store, or transmit personally identifiable information (PII).**

Analyze comprehensive GitHub activity for any user over a configurable time period, generating detailed reports with metrics, timeline views, and insights for performance reviews and team collaboration analysis. Uses efficient GitHub Search API for fast cross-repository discovery and includes corporate network SSL handling.

## Key Features

- **Efficient Search API**: Uses GitHub's Search API instead of organization iteration for faster performance
- **Corporate Network Support**: Handles SSL certificates and corporate proxy environments
- **Cross-Repository Discovery**: Automatically discovers user activity across all accessible repositories
- **Progress Reporting**: Real-time feedback during analysis with clear progress indicators
- **Comprehensive Metrics**: Pull requests, commits, issues, reviews, and collaboration patterns

## When to Use

This skill should be triggered when users want to:
- **Analyze user contributions**: "Check GitHub activity for peter-vanelli over the past 2 weeks"
- **Performance reviews**: "Get activity summary for username for the last 30 days"
- **Team productivity tracking**: "Analyze recent work by developer-name"
- **Code review participation**: "Show review activity for username in the past week"
- **Mentoring assessment**: "Track mentoring activity for senior-developer over 90 days"
- **Cross-team collaboration**: "Analyze collaboration patterns for username"
- **General activity queries**: Any mention of GitHub activity, user contributions, or work tracking with time periods

## Core Functionality

### Input Parameters
- **Username**: GitHub username (format: just the username, e.g., "peter-vanelli")
- **Time Period**: Number of days to analyze (default: 14 days if not specified)
- **Optional**: Specific repositories or additional filters

### Output Format
Generate a comprehensive activity report including:

1. **Executive Summary** with key metrics
2. **Timeline View** showing chronological activity
3. **Repository Breakdown** grouped by project
4. **Collaboration Insights** and mentoring patterns
5. **Quality & Impact Metrics**

## Prerequisites

**Required API Access:**
- GitHub API token with appropriate repository access permissions
- Access to target organization repositories (manulife-ca, manulife-innersource)

**Environment Setup:**
```bash
export GITHUB_TOKEN="your-github-token"
export GITHUB_ORG="manulife-ca,manulife-innersource"  # Default organizations
```

If tokens are not configured, the skill will prompt the user for them.

## Implementation Workflow

### Step 1: Parse and Validate Input

Parse the user request to extract GitHub username and time period:

```python
import re
from datetime import datetime, timedelta

def parse_user_request(user_input):
    """
    Extract username and time period from user request.
    """
    # Extract GitHub username (validate format)
    username_pattern = r'\b([a-zA-Z0-9][a-zA-Z0-9_-]{0,38})\b'
    username_matches = re.findall(username_pattern, user_input)
    
    # Extract time period (days, weeks, months)
    time_patterns = [
        r'(\d+)\s*days?',
        r'(\d+)\s*weeks?',  # Convert to days
        r'(\d+)\s*months?', # Convert to days
        r'past\s+(\d+)\s*days?',
        r'last\s+(\d+)\s*weeks?',
    ]
    
    days = 14  # Default
    for pattern in time_patterns:
        match = re.search(pattern, user_input.lower())
        if match:
            num = int(match.group(1))
            if 'week' in pattern:
                days = num * 7
            elif 'month' in pattern:
                days = num * 30
            else:
                days = num
            break
    
    # Validate inputs
    if not username_matches:
        raise ValueError("Please provide a valid GitHub username")
    
    return {
        'username': username_matches[0],
        'days': days,
        'since_date': (datetime.now() - timedelta(days=days)).isoformat()
    }
```

### Step 2: Execute Analysis Using Bundled Script

Use the bundled `github_activity_analysis.py` script to perform the analysis:

```python
# Import the bundled analysis script
from .github_activity_analysis import run_analysis

def execute_github_analysis(username, days=14):
    """
    Execute GitHub activity analysis using the bundled implementation.
    """
    # Run analysis and generate outputs
    report, analysis = run_analysis(username, days, output_dir="./outputs")
    
    if not report:
        return "❌ Failed to analyze GitHub activity. Please check credentials and username."
    
    # Return formatted results
    return f"""
## GitHub Activity Analysis Complete ✅

I've successfully analyzed GitHub activity for **{username}** over the past {days} days.

### 📊 Key Insights for Discussion

**🎯 Activity Summary:**
- **Pull Requests**: {analysis['period_summary']['total_prs']} created
- **Code Reviews**: {analysis['period_summary']['total_reviews']} completed  
- **Commits**: {analysis['period_summary']['total_commits']} authored
- **Active Repositories**: {analysis['period_summary']['active_repositories']}

**📈 Collaboration Patterns:**
- **Review Frequency**: {analysis['activity_frequency']['reviews_per_week']} reviews/week
- **Development Velocity**: {analysis['activity_frequency']['prs_per_week']} PRs/week
- **Cross-Team Work**: {analysis['period_summary']['collaboration_repositories']} repositories

**💡 Discussion Topics:**
- Code review participation and quality feedback
- Cross-repository collaboration patterns  
- Development velocity and contribution balance
- Mentoring activity through code reviews

### 📁 Generated Files

The complete analysis has been saved to:
- **Detailed Report**: `{username}_github_activity_report_[date].md`
- **Raw Data**: `{username}_github_activity_[date].json`

This data provides an excellent foundation for performance reviews, 1-on-1 discussions, and team collaboration analysis.
    """
```

### Step 3: Handle Credential Management

Ensure proper GitHub API token management:

```python
import os

def validate_github_credentials():
    """
    Validate GitHub API access and prompt for credentials if needed.
    """
    github_token = os.environ.get('GITHUB_TOKEN')
    
    if not github_token:
        # Use vscode_askQuestions to securely collect token
        questions = [{
            "header": "github_token",
            "question": "Please provide your GitHub personal access token",
            "message": "Token should have 'repo' and 'read:user' permissions for analyzing activity"
        }]
        
        # Set token in environment for this session
        answers = ask_questions(questions)
        os.environ['GITHUB_TOKEN'] = answers['github_token']['freeText']
    
    return True
```

## Security Considerations

**Input Validation:**
- Always validate GitHub usernames against allowed patterns
- Never pass user input directly to shell commands
- Use parameterized GitHub API calls only

**Credential Management:**
- Store GitHub tokens in environment variables only
- Never log or output credential information
- Use read-only access tokens where possible
- Clear tokens from memory after analysis completion

**Data Handling:**
- Process only GitHub usernames and public repository data
- Never collect or process personal information
- Cache only non-sensitive project data temporarily
- Clear any cached data after report generation

## Examples

### Example 1: Basic activity analysis

**User Input:** "Analyze GitHub activity for peter-vanelli over the past 2 weeks"

**Expected Processing:**
1. Extract username: "peter-vanelli"
2. Extract time period: 14 days
3. Execute analysis using bundled script
4. Generate comprehensive report and raw data
5. Return summary with discussion insights

**Sample Output:**
```markdown
## GitHub Activity Analysis Complete ✅

I've successfully analyzed GitHub activity for **peter-vanelli** over the past 14 days.

### 📊 Key Insights for Discussion

**🎯 Activity Summary:**
- **Pull Requests**: 1 created
- **Code Reviews**: 7 completed  
- **Commits**: 3 authored
- **Active Repositories**: 3

**📈 Collaboration Patterns:**
- **Review Frequency**: 3.5 reviews/week
- **Development Velocity**: 0.5 PRs/week
- **Cross-Team Work**: 3 repositories

**💡 Discussion Topics:**
- Strong code review participation across multiple teams
- Opportunity to increase development velocity
- Excellence in cross-team collaboration
- Consider providing more detailed review feedback

### 📁 Generated Files

The complete analysis has been saved to:
- **Detailed Report**: `peter-vanelli_github_activity_report_20260428.md`
- **Raw Data**: `peter-vanelli_github_activity_20260428.json`
```

### Example 2: Extended time period analysis

**User Input:** "Get 30-day activity summary for john-smith"

**Expected Processing:**
1. Extract username: "john-smith"
2. Extract time period: 30 days
3. Execute comprehensive analysis
4. Focus on trends and patterns over longer period

This skill provides data-driven insights essential for engineering management, performance reviews, and team collaboration optimization.