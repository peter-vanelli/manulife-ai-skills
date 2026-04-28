# Manulife Skill Examples

> **This document shows compliant vs non-compliant skill examples to help contributors understand Manulife standards.**

This guide provides concrete examples of what makes a skill compliant with Manulife requirements and what to avoid.

## YAML Frontmatter Examples

### ✅ Compliant Frontmatter

```yaml
---
name: expense-categorizer
description: >
  Automatically categorize business expenses by analyzing descriptions, amounts, 
  and vendors against Manulife's chart of accounts. Use when the user needs to 
  process expense reports, classify transactions, or organize financial data 
  for reporting.
owner: Manulife Financial Corporation
classification: Internal
version: "1.0"
pii_prohibited: true
---
```

**Why this works:**
- Clear, business-function name using kebab-case
- Specific description with trigger contexts
- All required Manulife fields present
- Appropriate classification level

### ❌ Non-Compliant Frontmatter

```yaml
---
name: ExpenseTool
description: Categorizes expenses
license: MIT
compatibility: Requires Python
metadata:
  author: John Smith
  team: Finance
  version: v1.0
---
```

**Problems:**
- Improper naming (PascalCase instead of kebab-case)
- Vague description without trigger contexts
- Missing required Manulife fields (owner, classification, pii_prohibited)
- Uses deprecated metadata format
- Includes unnecessary license and compatibility fields

## Ownership Header Examples

### ✅ Compliant Ownership Header

```markdown
# Expense Categorizer

> **This skill is the property of Manulife Financial Corporation.**
> **It is intended for internal use by authorized Manulife personnel only.**
> **This skill must not process, store, or transmit personally identifiable information (PII).**

Automatically categorize business expenses...
```

**Why this works:**
- Appears immediately after skill title
- Uses exact required text without modifications
- Clearly establishes ownership and PII prohibition

### ❌ Non-Compliant Ownership Header

```markdown
# Expense Categorizer

*This is a Manulife internal tool for expense processing.*

Automatically categorize business expenses...
```

**Problems:**
- Paraphrased instead of using exact required text
- Missing PII prohibition statement
- Doesn't establish clear ownership
- Wrong formatting (italics instead of blockquote)

## Skill Naming Examples

### ✅ Good Skill Names

| Name | Why It Works |
|------|-------------|
| `contract-analyzer` | Business function focused, clear purpose |
| `cost-optimizer` | Action-oriented, describes what it does |
| `compliance-reporter` | Domain-specific, professional |
| `admin-dashboard` | Clear scope, business context |
| `sprint-capacity-forecaster` | Specific functionality, predictive |

### ❌ Poor Skill Names

| Name | Problems |
|------|----------|
| `team-alpha-helper` | Team-specific jargon, not descriptive |
| `ProjectXTool` | Project code reference, PascalCase |
| `manulife-basic-skill` | Redundant prefix, vague |
| `johns-expense-thing` | Personal attribution, unprofessional |
| `ML_Analysis_Tool` | Technical focus, underscores |

## Description Examples

### ✅ Effective Descriptions

```yaml
description: >
  Analyze Databricks usage patterns and costs across multiple environments 
  to identify optimization opportunities. Use when the user needs cost analysis, 
  wants to reduce cloud spending, or asks about Databricks performance and usage 
  trends. Also triggers for resource optimization and budget planning tasks.
```

**Why this works:**
- Explains what the skill does clearly
- Specifies multiple trigger contexts
- Includes related use cases that should trigger the skill
- Uses concrete business terminology

### ❌ Ineffective Descriptions

```yaml
description: "Data analysis tool for cloud costs"
```

**Problems:**
- Too vague and generic
- No trigger contexts specified
- Missing specific use cases
- Doesn't help Claude decide when to use the skill

## Complete Skill Structure Examples

### ✅ Well-Structured Skill

```
databricks-cost-optimizer/
├── SKILL.md                 # Main skill with proper frontmatter and header
├── evals/
│   └── evals.json          # Test cases with realistic prompts
├── scripts/
│   └── cost_analyzer.py    # Reusable analysis script
└── references/
    └── optimization_guide.md # Supporting documentation
```

**SKILL.md structure:**
1. Proper YAML frontmatter
2. Ownership header block
3. Clear "When to Use" section
4. Prerequisites and setup
5. Step-by-step instructions
6. Examples and common workflows
7. Error handling guidance

### ❌ Poorly Structured Skill

```
dataAnalysis/
└── skill.md                # Wrong filename, improper structure
```

**Problems:**
- Incorrect directory naming convention
- Wrong filename (should be SKILL.md)
- No evaluation or testing framework
- Missing supporting materials

## Security Examples

### ✅ Secure Skill Implementation

```markdown
## Prerequisites

1. Set environment variables:
   ```bash
   export DATABRICKS_TOKEN="your-token"
   export DATABRICKS_WORKSPACE="your-workspace-url"
   ```

2. Validate inputs:
   - Check that dates are in valid format
   - Ensure workspace URL is from approved domains
   - Validate token format before use

## Error Handling

- Never log sensitive tokens or credentials
- Use try/except blocks for API calls
- Provide helpful error messages without exposing system details
```

### ❌ Insecure Skill Implementation

```markdown
## Setup

Just hardcode your token: `token = "dapi123456789"`

Run: `curl -H "Authorization: Bearer $USER_INPUT" https://databricks.com/api/...`
```

**Problems:**
- Hardcoded credentials
- Command injection vulnerability (using user input directly in commands)
- No input validation
- No error handling

## Classification Examples

### ✅ Appropriate Classifications

| Skill | Classification | Justification |
|-------|---------------|---------------|
| `expense-categorizer` | Internal | General business workflow, no sensitive data |
| `compliance-reporter` | Confidential | Handles regulatory data, business-sensitive |
| `jira-integration` | Internal | Project management, non-sensitive |
| `financial-calculator` | Confidential | Business-critical calculations |

### ❌ Inappropriate Classifications

| Skill | Wrong Classification | Correct | Why |
|-------|---------------------|---------|-----|
| `employee-data-processor` | Internal | ❌ None (PII prohibited) | Handles personal data |
| `public-api-wrapper` | Confidential | Internal | No sensitive business logic |
| `audit-trail-generator` | Internal | Confidential | Regulatory/compliance sensitive |

## PII Handling Examples

### ✅ PII-Free Skill Design

```markdown
## Cost Analysis by Department

Analyze spending patterns using:
- Department codes (DEPT001, DEPT002)
- Cost center identifiers
- Project numbers
- Anonymized usage metrics

**Input format:**
```json
{
  "department": "DEPT001",
  "period": "2026-Q1",
  "cost_center": "CC-1234",
  "total_spend": 45000
}
```

### ❌ PII-Violating Skill Design

```markdown
## Employee Expense Analysis

Analyze individual employee expenses using:
- Employee names and IDs
- Personal email addresses
- Home addresses for travel calculations
- Social security numbers for validation
```

**Why this violates policy:**
- Processes personal identifiers
- Uses PII for business logic
- No anonymization or aggregation
- Direct handling of sensitive personal data

## Evaluation Examples

### ✅ Good Test Cases

```json
{
  "skill_name": "databricks-cost-optimizer",
  "evals": [
    {
      "id": 1,
      "prompt": "I need to analyze our Databricks costs for last quarter. The finance team is asking why our cloud spend went up 40% and wants specific recommendations to optimize it. Can you help me identify the biggest cost drivers and create a report?",
      "expected_output": "Cost analysis with specific optimization recommendations",
      "assertions": [
        "Contains cost breakdown by cluster type",
        "Includes specific optimization recommendations",
        "Provides quantified savings estimates"
      ]
    }
  ]
}
```

**Why these work:**
- Realistic user language and context
- Specific business scenario
- Clear success criteria
- Measurable outcomes

### ❌ Poor Test Cases

```json
{
  "evals": [
    {
      "id": 1,
      "prompt": "Analyze data",
      "expected_output": "Analysis"
    }
  ]
}
```

**Problems:**
- Too vague and generic
- No business context
- Unmeasurable success criteria
- Doesn't test realistic usage

## Common Mistakes to Avoid

1. **Missing ownership header block** - Always include the exact required text
2. **Wrong naming convention** - Use kebab-case, business-function names
3. **Vague descriptions** - Be specific about trigger contexts
4. **Security vulnerabilities** - Never hardcode credentials, validate inputs
5. **PII handling** - Redesign to avoid personal data entirely
6. **Poor test cases** - Use realistic scenarios with measurable outcomes
7. **Missing classification** - All skills need Internal or Confidential classification
8. **Incomplete YAML** - Include all required Manulife frontmatter fields

## Quick Checklist

Before submitting a skill, verify:

- [ ] YAML frontmatter includes all required Manulife fields
- [ ] Ownership header block uses exact required text
- [ ] Skill name follows kebab-case business-function convention
- [ ] Description includes specific trigger contexts
- [ ] No PII processing anywhere in the skill
- [ ] Security guidelines compliance checked
- [ ] Test cases use realistic scenarios
- [ ] Proper classification assigned (Internal/Confidential)
- [ ] Documentation is clear and professional

## Getting Help

- **Template**: Use [manulife-skill-template.md](.github/skills/manulife-skill-creator/references/manulife-skill-template.md)
- **Creator Tool**: Let the Manulife Skill Creator guide you through the process
- **Questions**: Create an issue with examples of what you're trying to achieve
- **Review**: Maintainers can provide pre-submission feedback on complex skills

---

*This document is updated regularly with new examples based on common submission patterns and feedback.*