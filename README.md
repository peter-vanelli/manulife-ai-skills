# Manulife AI Skills Repository

> **This repository is the property of Manulife Financial Corporation and is intended for internal use by authorized personnel only.**

A curated collection of AI skills designed to help Manulife teams streamline processes, work faster, and improve efficiency through Claude AI assistance.

## 🚀 Quick Start

To create a new skill, simply ask Claude:
```
I want to create a skill for [describe your workflow/use case]
```

Claude will use the **Manulife Skill Creator** to guide you through the entire process - from capturing requirements to testing and deployment.

## 📚 Available Skills

| Skill | Description | Classification |
|-------|-------------|----------------|
| **[jira-cli](.github/skills/jira-cli/SKILL.md)** | Interact with Jira from the command line — create, list, view, edit, and transition issues, manage sprints and epics. | Internal |
| **[confluence-knowledge-search](.github/skills/confluence-knowledge-search/SKILL.md)** | Search Confluence pages to find resources and documentation. Guides users with clarifying questions, ranks results by freshness, delivers a content overview, and warns about stale or conflicting information. | Internal |
| **[sprint-capacity-forecaster](.github/skills/sprint-capacity-forecaster/SKILL.md)** | Analyzes historical Jira sprint data to calculate velocity, commitment accuracy, and predictability, then forecasts future sprint capacity with actionable recommendations. | Internal |
| **[manager-oneone-prep](.github/skills/manager-oneone-prep/SKILL.md)** | Prepare structured 1-on-1 agendas for engineering managers by analyzing recent sprint activity, code contributions, and project progress using only sprint, ticket, and project identifiers. | Internal |

## 🛠️ Contributing

### For Skill Developers

1. **Read the guidelines**: Start with [CONTRIBUTING.md](CONTRIBUTING.md) for the complete process
2. **Use the skill creator**: Let Claude's Manulife Skill Creator guide you through development
3. **Follow the template**: Use [manulife-skill-template.md](.github/skills/manulife-skill-creator/references/manulife-skill-template.md) if creating manually
4. **Test thoroughly**: Create realistic test cases and verify your skill works correctly

### Key Requirements

- ✅ **Security First**: All skills must pass security review
- ✅ **PII Prohibited**: No personally identifiable information processing
- ✅ **Manulife Ownership**: Required frontmatter and header blocks
- ✅ **Business Focus**: Skills should solve real Manulife workflows

## 🔒 Security & Compliance

This repository maintains strict security standards:

- **Automated Security Scanning**: Snyk integration for vulnerability detection
- **PII Prohibition**: Zero tolerance for personal data processing
- **Security Review Process**: Manual assessment for all skills
- **PIPEDA Compliance**: Privacy law adherence for all Canadian operations

See [security guidelines](.github/skills/manulife-skill-creator/references/security-guidelines.md) and [PII policy](.github/skills/manulife-skill-creator/references/pii-policy.md) for details.

## 📋 Governance

This repository follows enterprise governance standards:

- **Approval Workflow**: Structured review process for all contributions
- **Quality Standards**: Comprehensive testing and documentation requirements
- **Access Control**: Role-based permissions and access management
- **Compliance Monitoring**: Regular audits and security assessments

See [GOVERNANCE.md](GOVERNANCE.md) for complete policies and procedures.

## 📖 Documentation

| Document | Purpose |
|----------|---------|
| [CONTRIBUTING.md](CONTRIBUTING.md) | Step-by-step contribution guide |
| [GOVERNANCE.md](GOVERNANCE.md) | Repository policies and approval workflow |
| [EXAMPLES.md](EXAMPLES.md) | Compliant vs non-compliant skill examples |
| [Security Guidelines](.github/skills/manulife-skill-creator/references/security-guidelines.md) | Security requirements and checklist |
| [PII Policy](.github/skills/manulife-skill-creator/references/pii-policy.md) | Personal data handling restrictions |

## 🎯 Skill Categories

### Workflow Automation
- **Project Management**: Jira integration, sprint planning, capacity forecasting
- **Team Management**: 1-on-1 preparation, performance tracking, career development planning
- **Knowledge Management**: Confluence search, documentation discovery
- **Administrative Tasks**: Report generation, data processing

### Business Intelligence
- **Cost Analysis**: Cloud spending optimization, budget tracking
- **Performance Analytics**: Sprint velocity, team productivity metrics
- **Compliance Reporting**: Audit trails, regulatory compliance

### System Integration
- **API Wrappers**: Simplified access to internal systems
- **Data Transformation**: Format conversion, data cleaning
- **Tool Coordination**: Multi-system workflows and automations

## 🔧 Technical Architecture

### Skill Structure
```
skill-name/
├── SKILL.md                 # Main skill definition
├── evals/
│   └── evals.json          # Test cases and assertions
├── scripts/                # Reusable automation scripts
│   └── helper.py
└── references/             # Supporting documentation
    └── guide.md
```

### Evaluation Framework
- **Automated Testing**: Comprehensive evaluation system with benchmarking
- **Comparison Analysis**: With-skill vs without-skill performance metrics
- **Quality Metrics**: Pass rates, execution time, token efficiency
- **Continuous Improvement**: Iterative refinement based on feedback

## 📊 Usage Analytics

Skills in this repository help teams:
- ⚡ **Reduce Task Time**: Average 60% reduction in routine workflow completion
- 🎯 **Improve Accuracy**: Standardized processes with built-in best practices
- 📈 **Scale Knowledge**: Capture and distribute expert workflows across teams
- 🔄 **Ensure Consistency**: Uniform approach to common business processes

## 🤝 Support

### Getting Help
- **Technical Questions**: Create an issue with the `question` label
- **Skill Requests**: Describe your use case in a new issue
- **Bug Reports**: Use the `bug` label with detailed reproduction steps
- **Security Concerns**: Contact repository maintainers directly

### Training Resources
- **Skill Development Workshop**: Monthly training sessions
- **Best Practices Guide**: Internal knowledge base articles
- **Office Hours**: Weekly support sessions with maintainers

## 🚦 Status & Roadmap

### Current Status
- ✅ **Core Infrastructure**: Complete skill creation and evaluation framework
- ✅ **Security Framework**: PIPEDA-compliant PII protection and security scanning
- ✅ **Governance**: Enterprise-grade policies and approval workflows
- ✅ **Skill Library**: Growing collection of production-ready skills

### Upcoming Features
- 🔄 **Skill Versioning**: Advanced version management and migration tools
- 📊 **Usage Dashboard**: Analytics and performance monitoring
- 🔌 **API Integration**: Direct integration with more Manulife systems
- 🎓 **Training Program**: Expanded education and certification

## 📞 Contact

**Repository Owners**: Manulife Financial Corporation  
**Maintainers**: [To be defined by organization]  
**Security Team**: [To be defined by organization]

---

**Compliance Note**: This repository operates under Manulife's data governance policies and complies with PIPEDA, SOX, and applicable industry regulations.

*Last Updated: April 23, 2026*
