# Contributing to Manulife AI Skills

> **This repository is the property of Manulife Financial Corporation. All contributions must comply with Manulife's security, privacy, and data governance policies.**

This guide walks you through creating, testing, and submitting AI skills for the Manulife skills repository.

## Before You Start

### Required Knowledge
- Basic understanding of Claude/AI assistant capabilities
- Familiarity with Markdown for documentation
- Understanding of your intended skill's domain/workflow

### Security Requirements
All skills must pass Manulife's security review before being merged. See [Security Guidelines](.github/skills/manulife-skill-creator/references/security-guidelines.md) for the complete checklist.

### PII Prohibition
**CRITICAL**: Skills in this repository are prohibited from processing personally identifiable information (PII). See [PII Policy](.github/skills/manulife-skill-creator/references/pii-policy.md) for details.

## Step-by-Step Contribution Process

### 1. Use the Manulife Skill Creator

The recommended way to create a skill is through the Manulife Skill Creator skill:

```
I want to create a skill for [describe your use case]
```

The skill creator will guide you through:
- Capturing your intent and requirements
- Writing the initial SKILL.md with proper Manulife formatting
- Creating test cases and running evaluations
- Iterating based on feedback
- Ensuring security and PII compliance

### 2. Manual Skill Creation (Alternative)

If you prefer to create a skill manually:

1. **Start with the template**: Copy [manulife-skill-template.md](.github/skills/manulife-skill-creator/references/manulife-skill-template.md)
2. **Follow the skill structure**:
   ```
   your-skill-name/
   ├── SKILL.md (required)
   ├── evals/
   │   └── evals.json (recommended)
   └── scripts/ (optional)
   ```
3. **Required YAML frontmatter**:
   ```yaml
   ---
   name: your-skill-name
   description: >
     What the skill does and when it should trigger.
     Be specific about contexts and user phrases.
   owner: Manulife Financial Corporation
   classification: Internal  # or Confidential
   version: "1.0"
   pii_prohibited: true
   ---
   ```
4. **Required ownership header block** (after skill title):
   ```
   > **This skill is the property of Manulife Financial Corporation.**
   > **It is intended for internal use by authorized Manulife personnel only.**
   > **This skill must not process, store, or transmit personally identifiable information (PII).**
   ```

### 3. Testing Your Skill

Before submitting, test your skill with realistic prompts:

1. **Create test cases**: Write 2-3 realistic user prompts in `evals/evals.json`
2. **Run evaluations**: Test both with and without your skill
3. **Validate outputs**: Ensure the skill improves Claude's performance
4. **Check edge cases**: Test unusual inputs and error scenarios

### 4. Security Review

Complete the security checklist from [security-guidelines.md](.github/skills/manulife-skill-creator/references/security-guidelines.md):

- [ ] No command injection vulnerabilities
- [ ] No hardcoded secrets or credentials
- [ ] Proper input validation
- [ ] No privilege escalation risks
- [ ] No data exfiltration pathways

### 5. Naming Convention

Follow Manulife naming standards:
- Use lowercase kebab-case: `expense-categorizer`, `admin-report-builder`
- Be descriptive of business function, not technology
- Avoid team names, project codes, or internal jargon
- Don't prefix with "manulife" unless it's a meta-skill

**Good**: `contract-analyzer`, `cost-optimizer`, `compliance-reporter`  
**Poor**: `team-alpha-tool`, `proj-x-helper`, `manulife-basic-skill`

### 6. Submit for Review

1. **Create a branch**: `git checkout -b feature/your-skill-name`
2. **Commit your skill**: Include all files in your skill directory
3. **Push and create PR**: Follow standard GitHub workflow
4. **Address feedback**: Reviewers will check compliance and functionality

## Skill Standards

### Documentation Quality
- Clear, concise descriptions of what the skill does
- Comprehensive examples and common use cases
- Proper error handling guidance
- When-to-use and when-not-to-use guidance

### Code Quality (for skills with scripts)
- Well-commented code
- Error handling for common failure modes
- Input validation
- No hardcoded values that should be configurable

### Evaluation Quality
- Realistic test cases that represent actual user needs
- Objectively verifiable assertions where possible
- Edge case coverage
- Performance considerations (time/token efficiency)

## Classification Guidelines

Choose the appropriate classification level:

- **Internal**: Default. Skills for general Manulife business workflows
- **Confidential**: Skills handling sensitive business logic or regulated data (but never PII)

## Review Process

1. **Automated checks**: Security scanning, YAML validation, naming compliance
2. **Peer review**: Technical accuracy, documentation quality
3. **Security review**: Manual security assessment for high-risk skills
4. **Final approval**: Repository maintainer approval

**Timeline**: Allow 3-5 business days for review completion.

## Support

- **Technical questions**: Create an issue with the `question` label
- **Security concerns**: Contact the repository maintainers directly
- **Skill improvements**: Suggestions welcome via issues or PRs

## Examples

See these compliant skills for reference:
- [confluence-knowledge-search](.github/skills/confluence-knowledge-search/SKILL.md) - Search and knowledge management
- [sprint-capacity-forecaster](.github/skills/sprint-capacity-forecaster/SKILL.md) - Data analysis with scripts
- [jira-cli](.github/skills/jira-cli/SKILL.md) - Command-line tool integration

## FAQ

**Q: Can my skill call external APIs?**  
A: Yes, but use environment variables for credentials and include proper error handling. See security guidelines.

**Q: What if my skill needs to handle personal data?**  
A: Skills in this repository cannot process PII. Redesign to use anonymized/aggregated data or route PII handling to purpose-built systems.

**Q: How do I update an existing skill?**  
A: Increment the version number, update the SKILL.md, and submit a PR. Major changes require new test cases.

**Q: Can I create skills for other teams?**  
A: Yes, but ensure you understand the target team's workflows and get their review/approval.

---

*This document follows [Semantic Versioning](https://semver.org/). Current version: 1.0*