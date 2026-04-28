# Manulife AI Skills Repository Governance

> **This repository is governed by Manulife Financial Corporation policies and is intended for internal use by authorized personnel only.**

This document defines the governance framework, policies, and procedures for the Manulife AI Skills repository.

## Repository Purpose

This repository provides a curated collection of AI skills that enable Claude to:
- Automate common Manulife workflows
- Integrate with internal systems and tools
- Apply domain-specific knowledge and business logic
- Maintain consistency across team processes

## Governance Structure

### Repository Maintainers
- **Owner**: Manulife Financial Corporation
- **Primary Maintainers**: [To be defined by organization]
- **Security Reviewers**: [To be defined by organization]

### Responsibilities
- **Maintainers**: Repository oversight, final approval, infrastructure maintenance
- **Security Reviewers**: Security and compliance validation
- **Contributors**: Skill development, testing, documentation

## Skill Policies

### Security & Compliance

**Mandatory Requirements**:
- All skills must pass security review before merging
- No skills may process, store, or transmit PII
- All skills must include proper ownership attribution
- Security guidelines compliance is non-negotiable

**Prohibited Content**:
- Personally identifiable information (PII) processing
- Hardcoded credentials, secrets, or API keys
- Command injection vulnerabilities
- Data exfiltration capabilities
- Malware or exploit code

### Content Standards

**Required Elements**:
- Manulife YAML frontmatter with ownership, classification, version, PII prohibition
- Mandatory ownership header block (verbatim, no modifications)
- Clear description of functionality and trigger contexts
- Proper naming following kebab-case business-function conventions
- Appropriate classification (Internal/Confidential)

**Quality Standards**:
- Clear, professional documentation
- Realistic test cases and evaluations
- Error handling and edge case consideration
- Performance consciousness (time/token efficiency)

## Approval Workflow

### Standard Skills (Internal Classification)

1. **Submission**: Contributor creates PR following contribution guidelines
2. **Automated Checks**: 
   - YAML frontmatter validation
   - Security scanning (Snyk)
   - Naming convention compliance
   - PII prohibition verification
3. **Peer Review**: Technical accuracy, documentation quality, test coverage
4. **Security Review**: Manual assessment for security risks
5. **Final Approval**: Repository maintainer approval and merge

**Timeline**: 3-5 business days

### High-Risk Skills (Confidential Classification)

1. **Pre-submission Consultation**: Discuss with maintainers before development
2. **Enhanced Security Review**: Detailed security assessment
3. **Business Stakeholder Review**: Approval from relevant business unit
4. **Extended Timeline**: 5-10 business days

### Emergency Skills

For urgent business needs:
1. **Escalation**: Contact repository maintainers directly
2. **Expedited Review**: Prioritized review process
3. **Provisional Approval**: Temporary approval with post-deployment review
4. **Validation**: Enhanced monitoring and validation post-deployment

## Versioning & Lifecycle

### Version Management
- **Semantic Versioning**: Major.Minor format (e.g., "1.0", "2.1")
- **Major Version**: Significant behavioral changes, breaking changes
- **Minor Version**: Refinements, new features, backward-compatible improvements

### Skill Lifecycle
1. **Development**: Active development, testing, iteration
2. **Production**: Approved, deployed, actively maintained
3. **Deprecated**: Sunset notice, migration guidance provided
4. **Archived**: No longer supported, removed from active skills

### Maintenance Requirements
- **Security Updates**: Apply security patches within 48 hours
- **Bug Fixes**: Address critical bugs within 5 business days
- **Feature Requests**: Evaluate and prioritize quarterly
- **Compatibility**: Maintain compatibility with current Claude versions

## Access & Permissions

### Repository Access
- **Read Access**: All authorized Manulife personnel
- **Write Access**: Approved contributors with training completion
- **Admin Access**: Repository maintainers and security reviewers

### Skill Usage
- **Internal Skills**: Available to all Manulife personnel
- **Confidential Skills**: Restricted to authorized business units
- **External Usage**: Prohibited without explicit authorization

## Risk Management

### Risk Categories

**Low Risk**: Basic workflow automation, read-only operations, data formatting
**Medium Risk**: System integration, data processing, report generation
**High Risk**: Financial calculations, regulatory compliance, sensitive data handling

### Mitigation Strategies
- Mandatory security reviews for medium+ risk skills
- Comprehensive testing requirements
- Monitoring and audit logging
- Incident response procedures

### Incident Response
1. **Detection**: Automated monitoring, user reports, security scanning
2. **Assessment**: Rapid impact assessment and risk categorization
3. **Containment**: Immediate skill disabling if necessary
4. **Resolution**: Fix, test, and redeploy corrected version
5. **Post-Incident**: Review, document lessons learned, improve processes

## Monitoring & Metrics

### Success Metrics
- Skill adoption rates across teams
- Time savings and efficiency improvements
- User satisfaction scores
- Error rates and quality metrics

### Performance Monitoring
- Usage analytics and patterns
- Performance metrics (execution time, token usage)
- Error tracking and analysis
- Security incident tracking

## Training & Certification

### Required Training
- Skill development best practices
- Security and PII requirements
- Repository policies and procedures
- Tool-specific training (Claude, skill creator)

### Certification Levels
- **Basic Contributor**: Can submit standard skills
- **Advanced Contributor**: Can create complex skills with scripts
- **Security Reviewer**: Can perform security assessments
- **Repository Maintainer**: Full repository administration

## Integration Points

### Internal Systems
- **Jira**: Project management and issue tracking
- **Confluence**: Knowledge management and documentation
- **SharePoint**: Document management and collaboration
- **Internal APIs**: System integration capabilities

### Security Tools
- **Snyk**: Security scanning and vulnerability assessment
- **SIEM**: Security monitoring and incident detection
- **Access Management**: Authentication and authorization

## Communication

### Channels
- **Repository Issues**: Technical discussions, feature requests, bug reports
- **Team Meetings**: Regular governance review meetings
- **Security Updates**: Critical security communications
- **Training Sessions**: Skill development workshops

### Documentation
- This governance document
- [Contributing Guidelines](CONTRIBUTING.md)
- [Security Guidelines](.github/skills/manulife-skill-creator/references/security-guidelines.md)
- [PII Policy](.github/skills/manulife-skill-creator/references/pii-policy.md)

## Review & Updates

### Governance Review
- **Quarterly**: Policy effectiveness assessment
- **Annual**: Comprehensive governance review
- **As Needed**: Emergency policy updates

### Document Versioning
This document follows semantic versioning. Current version: 1.0

### Amendment Process
1. **Proposal**: Submit governance change proposal with justification
2. **Review**: Maintainer and stakeholder review
3. **Approval**: Formal approval process
4. **Implementation**: Update documentation and communicate changes

## Compliance

### Regulatory Requirements
- PIPEDA compliance for privacy protection
- SOX compliance for financial controls
- Internal audit requirements
- Industry-specific regulations

### Audit & Reporting
- Regular compliance audits
- Security assessment reports
- Performance and usage reports
- Incident documentation and analysis

---

**Document Owner**: Manulife Financial Corporation  
**Version**: 1.0  
**Last Updated**: April 23, 2026  
**Review Frequency**: Quarterly