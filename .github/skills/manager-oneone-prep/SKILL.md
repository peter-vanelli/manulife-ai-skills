---
name: manager-oneone-prep
description: >
  Prepare structured 1-on-1 agendas for engineering managers by analyzing recent 
  sprint activity, code contributions, documentation work, and project progress using sprint identifiers,
  ticket references, and work-based employee identifiers (Jira usernames, email addresses,
  display names, employee IDs). Use when managers need to prep for specific team member
  1-on-1s, generate discussion topics based on recent work, or create agendas that include
  recent wins, blockers, development areas, and knowledge sharing contributions. Supports both general sprint-based and
  employee-specific preparation. Also triggers for "prep meeting", "1-on-1 agenda",
  "team member check-in", or "prep 1-on-1 with [employee]".
owner: Manulife Financial Corporation
classification: Internal
version: "2.0"
pii_prohibited: true
---

# Manager 1-on-1 Preparation

> **This skill is the property of Manulife Financial Corporation.**
> **It is intended for internal use by authorized Manulife personnel only.**
> **This skill must not process, store, or transmit personally identifiable information (PII).**

Generate comprehensive 1-on-1 preparation materials for engineering managers by analyzing recent project activity, sprint progress, and code contributions using project identifiers, sprint numbers, ticket references, and work-based employee identifiers (Jira usernames, email addresses, display names, employee IDs, GitHub usernames)—never personal information.

## When to use this skill

Use this skill when you need to:
- Prepare for bi-weekly or regular 1-on-1 meetings with team members
- Generate structured agendas based on recent sprint activity for specific employees
- Review recent work and accomplishments for individual team members
- Identify blockers, wins, and areas for development for specific employees
- Create talking points from recent code reviews and project progress by employee
- Plan career development discussions based on individual technical contributions
- Analyze individual employee performance patterns and collaboration trends
- **Assess code review participation and collaboration quality**
- **Evaluate mentoring and knowledge sharing through PR review activity**

- **Assess content creation, collaboration, and subject matter expertise development**

**Trigger phrases:**
- "Prep 1-on-1 based on recent work in SPRINT-45"
- "Prep 1-on-1 with jsmith from current sprint"
- "Create 1-on-1 agenda for employee EMP123"
- "Generate 1-on-1 prep for jdoe working on EPIC-456"  
- "Prepare meeting agenda for developer assigned to PROJECT-789"
- "Prep 1-on-1 for team member with Jira username asmith"
- "Create agenda for 1-on-1 with employee on current sprint"
- "Prep 1-on-1 for jsmith (Jira) / john-s (GitHub)"
- "Create agenda for employee with Jira ID jdoe and GitHub ID johndoe"
- "Prep 1-on-1 for jsmith@company.com (Jira) / john-smith (GitHub)"
- "Create agenda for John Smith (Jira display name) / j-smith (GitHub)"

## Supported Employee Identifiers

**Jira Identifiers** (any of the following formats):
- **Username**: `jsmith`, `vanepet` - Jira login usernames  
- **Email address**: `jsmith@company.com`, `vanepet@mfcgd.com` - Jira login emails
- **Display name**: `John Smith`, `Peter Vanelli` - Full names as shown in Jira
- **Employee ID**: `EMP12345`, `E98765` - Company employee identifiers

**GitHub Identifiers**:
- **Username**: `john-smith`, `peter-vanelli` - GitHub usernames only

**Important**: All identifiers (Jira, GitHub) are work-based only - no personal information like home emails or personal usernames.

## Prerequisites

**Required Skills:**
This skill leverages two other specialized skills through sub-agent execution:
- **jira-sprint-user-activity** - Invoked via runSubagent for comprehensive Jira sprint activity analysis
- **github-activity-analyzer** - Invoked via runSubagent for detailed GitHub contribution analysis

**Required API Credentials (Managed by Sub-agent Skills):**
- **Jira API Token**: Required by the jira-sprint-user-activity skill when invoked through sub-agent
- **GitHub Token**: Required by the github-activity-analyzer skill when invoked through sub-agent

**Setup Instructions:**
1. **API tokens are handled automatically** by the invoked skills - they will prompt for credentials if needed
2. **No manual setup required** - skills manage their own credential collection and validation when invoked
3. **Persistent setup** - Follow the individual skills' documentation for persistent token configuration if desired

**Required Access:**
- Jira project access with read permissions (validated by jira-sprint-user-activity skill)
- GitHub repository access for relevant projects (validated by github-activity-analyzer skill)

## Workflow

### Step 1 — Validate and Extract Sprint/Project/Employee Information

First, validate the user's request and extract identifiers safely. **Important**: When preparing for a specific employee, collect both their Jira and GitHub identifiers as they may be different.

```python
import re

def validate_sprint_identifier(sprint_input):
    # Only allow alphanumeric sprint identifiers with specific patterns
    allowed_pattern = r'^[A-Z]+-\d+$|^SPRINT-\d+$|^[A-Z]{2,5}-[0-9]{1,4}$|^S\d+\.\d+\s+\d{4}\s+\w+'
    if not re.match(allowed_pattern, sprint_input):
        raise ValueError("Invalid sprint identifier format")
    return sprint_input

def validate_project_identifier(project_input):
    # Only allow standard Jira project key format
    allowed_pattern = r'^[A-Z]{2,10}-\d+$'
    if not re.match(allowed_pattern, project_input):
        raise ValueError("Invalid project identifier format")
    return project_input

def validate_jira_identifier(jira_input):
    # Allow work-based identifiers: Jira usernames, employee IDs, email addresses, display names
    jira_username_pattern = r'^[a-z][a-z0-9._-]{1,38}$'  # Jira username format
    employee_id_pattern = r'^(EMP|E)?[0-9]{3,10}$'       # Employee ID format
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'  # Email format
    display_name_pattern = r'^[A-Za-z]+(\s[A-Za-z]+)*$'  # Display name format (First Last)
    
    if (re.match(jira_username_pattern, jira_input.lower()) or 
        re.match(employee_id_pattern, jira_input.upper()) or
        re.match(email_pattern, jira_input) or
        re.match(display_name_pattern, jira_input)):
        return jira_input  # Keep original format for email/display name, lowercase for username
    else:
        raise ValueError("Invalid Jira identifier format. Use Jira username, employee ID, email address, or display name.")

def validate_github_identifier(github_input):
    # Only allow GitHub username format
    github_username_pattern = r'^[a-zA-Z0-9][a-zA-Z0-9_-]{0,38}$'  # GitHub username format
    
    if re.match(github_username_pattern, github_input):
        return github_input  # Keep original case for GitHub
    else:
        raise ValueError("Invalid GitHub identifier format. Use GitHub username only.")

def collect_employee_identifiers(user_input):
    """
    Collect Jira and GitHub identifiers for employee-specific preparation.
    If only one identifier is provided, ask for the other.
    """
    # Parse input for Jira and GitHub identifiers
    # Format examples: "jsmith (Jira) / john-s (GitHub)" or "jsmith"
    
    # Extract identifiers from various input formats
    jira_id = None
    github_id = None
    
    # Check if both Jira and GitHub are provided in format "jira_id (Jira) / github_id (GitHub)"
    both_pattern = r'([^\s/]+)\s*\([Jj]ira\)\s*/\s*([^\s/]+)\s*\([Gg]it[Hh]ub\)'
    match = re.search(both_pattern, user_input)
    if match:
        jira_id = validate_jira_identifier(match.group(1))
        github_id = validate_github_identifier(match.group(2))
        return jira_id, github_id
    both_pattern = r'([^\s/]+)\s*\([Jj]ira\)\s*/\s*([^\s/]+)\s*\([Gg]it[Hh]ub\)'
    match = re.search(both_pattern, user_input)
    if match:
        jira_id = validate_jira_identifier(match.group(1))
        github_id = validate_github_identifier(match.group(2))
        return jira_id, github_id
    
    # If only one identifier provided, determine if it's valid for multiple systems
    single_id_pattern = r'\b([a-zA-Z0-9][a-zA-Z0-9._-]{0,38})\b'
    match = re.search(single_id_pattern, user_input)
    if match:
        provided_id = match.group(1)
        
        # Check if it could be a valid Jira ID (username, email, or display name)
        try:
            jira_id = validate_jira_identifier(provided_id)
            print(f"Using '{jira_id}' as Jira identifier. Please provide GitHub username if different.")
            return jira_id, None
        except ValueError:
            pass
    
    raise ValueError("Unable to extract valid employee identifiers. Please provide Jira and/or GitHub usernames.")
```

### Step 2 — Collect Missing Employee Identifiers (if needed)

If preparing for a specific employee but only one identifier is provided, ask for the missing one:

```python
def ask_for_missing_identifier(jira_id, github_id, employee_context):
    """
    Ask user for missing identifiers when only some are provided.
    """
    missing_ids = []
    if not jira_id:
        missing_ids.append("Jira username")
    if not github_id:
        missing_ids.append("GitHub username")
    
    if len(missing_ids) == 1:
        question = f"I have identifiers for this employee. What is their {missing_ids[0]}? (Leave blank if same as provided ID)"
    else:
        question = f"Please provide the missing identifiers: {', '.join(missing_ids)}"
    
    # Use vscode_askQuestions tool to collect missing IDs
```

### Step 3 — Gather Activity Data Using Sub-skills

**Use runSubagent tool to collect data from specialized skills:**

```python
def gather_jira_activity_data(jira_username, sprint_name):
    """
    Use the jira-sprint-user-activity skill to get comprehensive Jira data.
    """
    # Create detailed prompt for the jira-sprint-user-activity skill
    jira_prompt = f"""
    Use the jira-sprint-user-activity skill to generate a comprehensive JIRA sprint activity report for user '{jira_username}' during sprint '{sprint_name}'.
    
    I need detailed activity data including:
    - All issues assigned to this user during the sprint
    - Story points completed vs. committed
    - Issue status transitions and cycle times
    - Collaboration indicators (comments, reviews)
    - Work distribution by issue type
    - Current work in progress
    
    Output both the markdown report and JSON data for further processing.
    """
    
    # Use runSubagent tool to invoke jira-sprint-user-activity skill
    return runSubagent(
        description="Get Jira sprint activity",
        prompt=jira_prompt
    )

def gather_github_activity_data(github_username, time_period_days=14):
    """
    Use the github-activity-analyzer skill to get comprehensive GitHub data.
    """
    # Create detailed prompt for the github-activity-analyzer skill  
    github_prompt = f"""
    Use the github-activity-analyzer skill to analyze comprehensive GitHub activity for user '{github_username}' over the past {time_period_days} days.
    
    I need detailed analysis including:
    - Pull requests authored, reviewed, and merged
    - Code review participation and quality
    - Commit activity and code contributions
    - Cross-repository collaboration patterns
    - Mentoring activity through reviews
    - Repository discovery for active projects
    
    Focus on work-related activities and collaboration metrics.
    """
    
    # Use runSubagent tool to invoke github-activity-analyzer skill
    return runSubagent(
        description="Get GitHub activity analysis",
        prompt=github_prompt
    )
```

### Step 4 — Analyze Combined Activity Data

Process data from both sub-skills to identify discussion topics:

```python
def analyze_combined_activity(jira_data, github_data, employee_identifiers):
    """
    Combine and analyze data from Jira and GitHub sources.
    """
    analysis = {
        'recent_accomplishments': [],
        'current_progress': [],
        'technical_contributions': [],
        'collaboration_patterns': [],
        'blockers_and_support': [],
        'career_development_indicators': []
    }
    
    # Extract accomplishments from both sources
    if jira_data and 'completed' in str(jira_data).lower():
        # Parse Jira accomplishments from skill output
        analysis['recent_accomplishments'].extend(extract_jira_accomplishments(jira_data))
    
    if github_data and 'pull_request' in str(github_data).lower():
        # Parse GitHub accomplishments from skill output  
        analysis['recent_accomplishments'].extend(extract_github_accomplishments(github_data))
    
    # Extract collaboration patterns from both sources
    analysis['collaboration_patterns'] = extract_collaboration_indicators(jira_data, github_data)
    
    # Extract knowledge sharing indicators
    analysis['knowledge_sharing_indicators'] = extract_knowledge_sharing_indicators(github_data)
    
    # Identify development opportunities
    analysis['career_development_indicators'] = identify_development_opportunities(jira_data, github_data)
    
    return analysis

def extract_collaboration_indicators(jira_data, github_data):
    """
    Extract collaboration signals from Jira and GitHub data sources.
    """
    collaboration = {
        'code_review_participation': [],
        'mentoring_activity': [],
        'cross_team_work': [],
        'knowledge_sharing': []
    }
    
    # Parse review activity from GitHub data
    if github_data and 'review' in str(github_data).lower():
        collaboration['code_review_participation'] = parse_review_activity(github_data)
        collaboration['mentoring_activity'] = parse_mentoring_activity(github_data)
        collaboration['knowledge_sharing'] = parse_github_knowledge_sharing(github_data)
    
    # Parse cross-team indicators from Jira data
    if jira_data and 'collaboration' in str(jira_data).lower():
        collaboration['cross_team_work'] = parse_cross_team_activity(jira_data)
        
    return collaboration
```
### Step 5 — Generate Structured Employee-Specific Agenda

Combine the results from both sub-skills to create a comprehensive agenda:

```python
def generate_comprehensive_agenda(jira_data, github_data, employee_info, sprint_info):
    """
    Generate the final 1-on-1 agenda combining data from Jira and GitHub sub-skills.
    """
    agenda = {
        'header': generate_agenda_header(employee_info, sprint_info),
        'recent_accomplishments': extract_accomplishments(jira_data, github_data),
        'current_progress': extract_current_work(jira_data, github_data),
        'blockers_and_support': extract_blockers(jira_data, github_data),
        'technical_development': extract_technical_insights(jira_data, github_data),
        'discussion_questions': generate_discussion_questions(jira_data, github_data, employee_info),
        'career_development': extract_career_development(jira_data, github_data),
        'action_items': generate_action_items(jira_data, github_data),
        'next_steps': generate_next_steps(jira_data, github_data)
    }
    
    return format_agenda_markdown(agenda)

def extract_accomplishments(jira_data, github_data):
    """
    Extract accomplishments from Jira and GitHub sub-skill outputs.
    """
    accomplishments = []
    
    # Parse Jira accomplishments from jira-sprint-user-activity output
    if jira_data:
        # Look for completed issues, story points, etc. in the markdown/JSON output
        jira_accomplishments = parse_jira_accomplishments(str(jira_data))
        accomplishments.extend(jira_accomplishments)
    
    # Parse GitHub accomplishments from github-activity-analyzer output  
    if github_data:
        # Look for merged PRs, review activity, etc. in the output
        github_accomplishments = parse_github_accomplishments(str(github_data))
        accomplishments.extend(github_accomplishments)
    
    return accomplishments

def extract_technical_insights(jira_data, github_data):
    """
    Combine technical insights from both sources.
    """
    technical_insights = {
        'code_review_participation': [],
        'mentoring_activity': [],
        'technical_contributions': [],
        'collaboration_patterns': []
    }
    
    # Extract review insights from GitHub activity analyzer output
    if github_data:
        review_patterns = parse_review_patterns(str(github_data))
        technical_insights['code_review_participation'].extend(review_patterns)
    
    # Extract technical task insights from Jira sprint activity output
    if jira_data:
        technical_tasks = parse_technical_tasks(str(jira_data))
        technical_insights['technical_contributions'].extend(technical_tasks)
    
    return technical_insights
```

## Output Format

Generate a structured 1-on-1 agenda in this format:

```markdown
# 1-on-1 Preparation: [Employee] - Sprint [SPRINT-ID] Activity
**Date:** [Current Date]
**Employee:** [Employee Identifier - if specified]
**Jira ID:** [Jira Username - if different from display name]
**GitHub ID:** [GitHub Username - if different from display name]
**GitHub ID:** [GitHub Username - if different from display name]
**Sprint/Project:** [Sprint/Project Identifier]
**Frequency:** Bi-weekly

## Recent Wins & Accomplishments  
- [List completed tickets assigned to employee with brief descriptions]
- [Merged PRs authored by employee with impact summary]
- [Documentation created or significantly updated by employee]
- [Cross-team collaboration through code reviews and technical discussions]
- [Code reviews completed by employee with review quality insights]
- [Constructive feedback provided in PR reviews by employee]
- [Cross-team documentation collaboration and subject matter expertise development]

## Current Focus & Progress
- [Active tickets assigned to employee and progress status]
- [Ongoing PRs authored or reviewed by employee] 
- [Documentation projects and content creation in progress]
- [Technical challenges being addressed by employee]
- [Collaboration efforts and cross-team work]

## Blockers & Support Needed
- [Identified blockers from employee's ticket comments]
- [Technical dependencies affecting employee's work]
- [Resource needs or skill gaps for employee]
- [Cross-team coordination requirements for employee]

## Technical Development & Code Quality
- [Employee's code review participation summary with review frequency and quality]
- [Types of feedback provided by employee: security, performance, architecture, best practices]  
- [Technical contributions and learning areas for employee]
- [Architecture decisions or design involvement by employee]
- [Mentoring activities through code reviews - guidance given or received by employee]
- [Cross-team collaboration evidence through review participation]

## Documentation & Knowledge Sharing
- [Employee's GitHub collaboration patterns: PRs reviewed, comments, and technical guidance provided]
- [Documentation quality and comprehensiveness indicators]
- [Knowledge domain expertise development based on content creation]
- [Cross-team knowledge sharing through documentation collaboration]
- [Subject matter expertise indicators and content ownership]
- [Process documentation and knowledge base contributions]
- [Mentoring through documentation and knowledge transfer activities]

## Discussion Questions
- What's going well with [employee's specific project/technology focus]?
- How can I better support your work on [employee's current focus area]?
- Are there any blockers I can help remove for [employee]?
- What technical areas would [employee] like to explore further?
- How is [employee] finding the collaboration with [specific teams/people]?
- **Review Collaboration**: How are you finding the code review process with the team?
- **Review Quality**: What types of feedback are you most comfortable providing in reviews?
- **Learning Through Reviews**: What have you learned recently from reviewing others' code?
- **Documentation Impact**: How do you feel about the reach and impact of your recent documentation work?
- **Knowledge Sharing**: What topics would you like to document or share more broadly with the team?
- **Content Collaboration**: How has the experience been collaborating with other teams through documentation?

## Career Development Topics
- [Based on employee's recent technical contributions]
- [Growth opportunities identified from employee's work patterns]  
- [Skill development suggestions based on employee's project needs]
- [Leadership or mentoring opportunities for employee]
- [Technical specialization paths aligned with employee's interests]
- **Review & Mentoring Growth**: How can [employee] expand their mentoring through code reviews?
- **Technical Leadership**: Areas where [employee] could provide more architectural guidance in reviews
- **Cross-Team Collaboration**: Opportunities for [employee] to review code from other teams/domains
- **Documentation Leadership**: Ways [employee] can expand their subject matter expertise through content creation
- **Knowledge Sharing Growth**: Opportunities for [employee] to mentor others through documentation and knowledge transfer
- **Content Strategy**: How [employee] can contribute to broader documentation initiatives or become a domain expert

## Action Items from Previous Meeting
- [Review any outstanding items specific to employee]
- [Progress on employee's previous goals]

## Next Steps & Goals
- [Sprint planning considerations for employee] 
- [Development focus areas for employee]
- [Process improvements employee could lead]
- [Employee-specific learning and development goals]
```

## Security Considerations

**Input Validation:**
- Always validate sprint/project/employee identifiers against allowed patterns
- Only accept work-based identifiers (Jira usernames, employee IDs) - never personal names or email addresses
- Never pass user input directly to shell commands
- Use parameterized queries for any database interactions

**Credential Management:**
- Store all API tokens in environment variables (persistent) or prompt for them securely (temporary)
- **Interactive Mode**: Tokens provided via prompts are used only for current session and not persisted
- Never log or output credential information
- Use read-only access tokens where possible
- Clear temporary tokens from memory after agenda generation

**Data Handling:**
- Process only project, ticket, and work-based employee identifiers - never personal information
- Employee identifiers must be work-system based (Jira usernames, employee IDs, GitHub usernames)
- **Important**: Jira and GitHub usernames may be different for the same employee - collect both when needed
- Cache only non-sensitive project data temporarily
- Clear any cached data after agenda generation
- Never store or process personal information like real names, email addresses, or personal details

## Examples

### Example 1: General sprint preparation with employee focus

**Input:** "Prep 1-on-1 with vanepet@mfcgd.com for Sprint S2.2 2026 Ritchie"

**Subagent Calls:**
1. **Jira Analysis**: `runSubagent()` with prompt:
   ```
   Use the jira-sprint-user-activity skill to generate comprehensive JIRA sprint activity report for user 'vanepet@mfcgd.com' 
   during sprint 'S2.2 2026 Ritchie'. Include story points, issue progress, 
   collaboration indicators, and work distribution.
   ```

2. **GitHub Analysis**: `runSubagent()` with prompt:
   ```
   Use the github-activity-analyzer skill to analyze comprehensive GitHub activity for user 'peter-vanelli' over the past 14 days.
   Focus on PRs, code reviews, collaboration patterns, and mentoring activity.
   ```

**Combined Results Processing:**
- Jira sub-skill returns detailed sprint activity with issue completion data
- GitHub sub-skill returns PR activity, review participation, and collaboration metrics
- Main skill combines both to generate comprehensive 1-on-1 agenda

**Generated Agenda:**
```markdown
# 1-on-1 Preparation: vanepet@mfcgd.com - Sprint S2.2 2026 Ritchie Activity
**Date:** [Current Date]
**Employee:** vanepet@mfcgd.com
**Jira ID:** vanepet@mfcgd.com
**GitHub ID:** peter-vanelli
**GitHub ID:** peter-vanelli
**Sprint/Project:** S2.2 2026 Ritchie
**Frequency:** Bi-weekly

## Recent Wins & Accomplishments
- Completed 5 story points: DATA-123 (Customer Analytics Dashboard), DATA-456 (Performance Optimization)
- Merged 3 PRs: kafka-consumer refactor, authentication middleware, data pipeline improvements
- Created comprehensive API documentation for new microservice (15 pages)
- Provided detailed code review feedback on 8 PRs across 3 repositories
- Led cross-team knowledge sharing through code reviews and technical mentoring

## Documentation & Knowledge Sharing
- Provided technical guidance through 6 comprehensive code reviews with detailed feedback
- Updated 6 existing pages with current best practices and troubleshooting guides
- Added 12 helpful comments across team spaces answering questions and providing guidance
- Developed subject matter expertise in data pipeline architecture (based on content themes)
- Collaborated with Platform team through shared documentation efforts

## Discussion Questions
- How are you finding the balance between coding and documentation work?
- What topics would you like to document or share more broadly with the team?
- How has the experience been collaborating with other teams through documentation?
- What areas of expertise would you like to develop further through both code and content?
```
# 1-on-1 Preparation: vanepet@mfcgd.com - Sprint S2.2 2026 Ritchie Activity
**Date:** April 24, 2026
**Employee:** vanepet@mfcgd.com
**Jira ID:** vanepet
**GitHub ID:** peter-vanelli
**Sprint:** S2.2 2026 Ritchie (GBSLR)
**Frequency:** Bi-weekly

## Recent Wins & Accomplishments
*[Compiled from jira-sprint-user-activity results]*
- GBSLR-7192: Completed RSP requirements analysis (8 story points)
- GBSLR-7185: Delivered C2 Provider Search API mapping (13 story points)

*[Compiled from github-activity-analyzer results]*
- PR #789: Claims validation improvements merged (+180 lines, -45 lines)
- Code Reviews: 4 PRs reviewed with security-focused feedback
- Mentoring: Provided guidance on API design patterns

## Current Focus & Progress
*[Combined from both sub-skills]*
- GBSLR-7191: Provider Search API observability (In Progress, 60%)
- PR #812: Audit logging enhancement (awaiting security review)
- Cross-team collaboration on QA automation

## Technical Development & Code Quality
*[Enhanced by github-activity-analyzer insights]*
- **Review Participation**: 4 thorough reviews completed this sprint
- **Review Quality**: Security and architecture focus demonstrated
- **Mentoring Activity**: Evidence of knowledge sharing through PR reviews
- **Repository Activity**: Active across 3 key repositories

## Discussion Questions
*[Tailored based on combined activity patterns]*
- How is the Provider Search API complexity affecting your work?
- What security considerations are you focusing on in reviews?
- How can we support your mentoring activities?
```

### Example 2: Employee-specific preparation with identifier mapping

**Input:** "Create 1-on-1 agenda for jsmith (Jira) / john-smith (GitHub) from current sprint"

**Workflow:**
1. **Identifier Validation**: Validates both Jira (`jsmith`) and GitHub (`john-smith`) identifiers
2. **Sprint Detection**: Determines current active sprint for the user
3. **Parallel Sub-skill Execution**:
   - Jira analysis for `jsmith` in current sprint
   - GitHub analysis for `john-smith` over sprint period

**Sub-skill Integration:**
```python
# Call jira-sprint-user-activity skill
jira_results = runSubagent(
    description="Get Jira sprint activity for jsmith",
    prompt=f"Use the jira-sprint-user-activity skill to generate JIRA activity report for 'jsmith' in current sprint..."
)

# Call github-activity-analyzer skill  
github_results = runSubagent(
    description="Get GitHub activity for john-smith",
    prompt=f"Use the github-activity-analyzer skill to analyze GitHub activity for 'john-smith' over past 14 days..."
)

# Combine results into final agenda
agenda = generate_combined_agenda(jira_results, github_results, employee_info)
```

### Example 3: Missing identifier handling

**Input:** "Prep 1-on-1 for employee EMP456"

**Process:**
1. **Identifier Gap Detection**: Recognizes employee ID but missing Jira/GitHub usernames
2. **Interactive Collection**: Uses `vscode_askQuestions` to collect missing identifiers:
   ```
   "I found employee ID EMP456. What are their Jira and GitHub usernames?"
   ```
3. **User Response**: `"Jira: emp456, GitHub: employee456"`
4. **Sub-skill Execution**: Proceeds with validated identifiers to both sub-skills
5. **Comprehensive Output**: Generates agenda combining both data sources

## Error Handling

**Common Issues & Solutions:**

1. **Invalid Sprint Identifier**
   ```
   Error: Sprint identifier "invalid-format" doesn't match allowed patterns
   Solution: Use format SPRINT-## or PROJECT-KEY-## or "S2.2 2026 Ritchie"
   ```

2. **Invalid Employee Identifier**
   ```
   Error: Employee identifier "john.doe@company.com" is not allowed
   Solution: Use Jira username (e.g., "jdoe") and GitHub username (e.g., "john-doe") separately
   ```

2a. **Missing GitHub or Jira ID**
   ```
   Info: Only Jira ID "jsmith" provided
   Action: Ask user for GitHub username if different from Jira ID
   ```

3. **Sub-skill Execution Errors**
   ```
   Error: jira-sprint-user-activity skill failed to execute
   Solution: Check that jira-sprint-user-activity skill is available and properly configured
   
   Error: github-activity-analyzer skill returned no data
   Solution: Verify GitHub username is correct and user has recent activity
   ```

3a. **Credential Management (Handled by Sub-skills)**
   ```
   Info: Sub-skills handle their own credential collection automatically
   Action: jira-sprint-user-activity will prompt for Jira credentials if needed
   Action: github-activity-analyzer will prompt for GitHub credentials if needed
   
   Note: No manual credential setup required by this skill
   ```

3b. **Sub-agent Skill Execution Issues**
   ```
   Error: Sub-agent failed to invoke jira-sprint-user-activity skill
   Solution: Ensure both required skills are available and properly implemented:
   - jira-sprint-user-activity 
   - github-activity-analyzer
   
   Note: Skills are invoked through sub-agent execution, not direct calls
   ```

4. **No Recent Activity for Employee**
   ```
   Result: Sub-skills may return minimal data if employee has little recent activity
   Action: Generate agenda focused on upcoming work and general development topics
   Note: Check if employee identifiers are correct and employee has been active
   ```

5. **Employee Not Found in Systems**
   ```
   Error: Jira username "invaliduser" not found (from jira-sprint-user-activity)
   Solution: Verify Jira identifier with employee and retry
   
   Error: GitHub username "invalid-user" not found (from github-activity-analyzer)  
   Solution: Verify GitHub username with employee and retry
   ```

6. **Partial Data Scenarios**
   ```
   Scenario: Only Jira data available (GitHub skill failed)
   Action: Generate agenda based on Jira data with note about missing GitHub activity
   
   Scenario: Only GitHub data available (Jira skill failed)
   Action: Generate agenda based on GitHub data with focus on technical contributions
   ```

7. **Sub-skill Timeout or Performance Issues**
   ```
   Error: Sub-skill execution took too long or timed out
   Solution: Retry with more specific time periods or employee identifiers
   
   Mitigation: Skills are designed to handle large datasets efficiently
   ```

## Reference Files

This skill orchestrates data collection through two specialized sub-skills:

**jira-sprint-user-activity skill manages:**
- Jira project configurations and workflow states
- Jira user account information for employee identifier validation
- Sprint data and issue tracking across projects

**github-activity-analyzer skill manages:**
- GitHub repository structures and access patterns
- GitHub user activity analysis and collaboration metrics
- Code review participation tracking and quality assessment

**This orchestration skill handles:**
- Employee identifier validation and mapping between systems
- Sub-skill coordination and result integration
- Final agenda generation combining both data sources

All data processing uses only project identifiers and work-based employee identifiers, avoiding personal information processing. Credential management and API access are delegated to the respective sub-skills.