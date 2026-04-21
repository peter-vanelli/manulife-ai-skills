---
name: manulife-skill-creator
description: >
  Create, update, review, fix, or improve AI skills for the Manulife admin AI skills repository.
  USE THIS SKILL whenever someone at Manulife wants to build a new skill, iterate on an existing skill,
  run evaluations, benchmark performance, or optimize skill descriptions — especially in the context of
  Manulife admin workflows, internal tooling, or team productivity. This is the Manulife-governed version
  of the generic skill creator and MUST be used instead of the base skill-creator when working in this
  repository. It enforces Manulife ownership markers, security requirements, and PII prohibitions on all
  skills it creates or modifies.
owner: Manulife Financial Corporation
classification: Internal
---

# Manulife Skill Creator

> **This skill is the property of Manulife Financial Corporation. Unauthorized use or distribution outside of authorized Manulife systems and personnel is prohibited.**

This is the Manulife-governed version of the skill creator. It follows the same core workflow as the base skill creator with additional enterprise requirements layered on top.

## Step 1 — Read the base skill first

Before doing anything else, read the full base skill creator at:

```
.github/skills/skill-creator/SKILL.md
```

Follow all instructions in that file as your primary workflow guide. Then return here and apply the Manulife-specific overrides described below. The Manulife requirements take precedence wherever there is a conflict.

---

## Manulife-Specific Overrides

These sections add requirements that are mandatory for every skill created or modified in this repository. They are not optional, and they apply whether you are creating a brand new skill or updating an existing one.

---

### 1. Manulife Ownership on Every Generated Skill

Every skill SKILL.md you create or modify must include these required fields in its YAML frontmatter:

```yaml
---
name: <skill-name>
description: <description>
owner: Manulife Financial Corporation
classification: Internal        # Use "Confidential" for skills handling sensitive business logic
version: "1.0"
pii_prohibited: true
---
```

The body of every skill must begin with this ownership header block immediately after the title:

```
> **This skill is the property of Manulife Financial Corporation.**
> **It is intended for internal use by authorized Manulife personnel only.**
> **This skill must not process, store, or transmit personally identifiable information (PII).**
```

Do not skip this block. Do not summarize or abbreviate it. It must appear verbatim in every skill.

Use `references/manulife-skill-template.md` as the canonical starting template whenever you create a new SKILL.md — it contains the full frontmatter and header block pre-filled.

---

### 2. Security Requirements

Before finalizing any skill, apply the security checklist in `references/security-guidelines.md`. Run through every item and flag any concerns to the user before proceeding.

Key things to look for during skill creation:

- Does the skill instruct Claude to run shell commands, execute scripts, or invoke system tools? If yes, ensure it includes input validation and never accepts user-supplied strings directly in command arguments.
- Does the skill output, generate, or assist with code? Ensure the skill's instructions warn against hardcoded credentials, secrets, or API keys in generated output.
- Does the skill interact with external services or APIs? It must instruct Claude to use environment variables or secret managers for credentials — never inline values.
- Does the skill have potential for privilege escalation, data exfiltration, or bypassing access controls? If yes, redirect the user and do not create the skill.
- Does the skill generate content that could be used as a cyberattack tool (exploit code, DoS scripts, enumeration tools)? Refuse and explain why.

If a skill passes all checks, note in the conversation that the security review is complete. If it fails any check, explain the specific concern and either fix it or ask the user to revise the skill's intent.

For the full checklist, read `references/security-guidelines.md`.

---

### 3. PII Prohibition

Skills in this repository must not process, store, transmit, or instruct Claude to handle personally identifiable information (PII). This applies no matter what the user asks.

**If a user asks you to create a skill that handles PII**, do not create it. Instead:

1. Explain clearly that skills in this repository are prohibited from processing PII under Manulife's data governance policy.
2. Identify which PII types are involved (refer to `references/pii-policy.md` for a full list).
3. Recommend an alternative: either redesigning the skill to work with anonymized or aggregated data, or routing the PII handling to a purpose-built, security-reviewed system outside of this skill framework.
4. Ask the user if they want to proceed with a redesigned, PII-free version of the skill.

The `pii_prohibited: true` field in YAML frontmatter is not just documentation — it also serves as a signal to reviewers and future agents that this requirement was explicitly applied.

For the definition of PII and prohibited data types, read `references/pii-policy.md`.

---

### 4. Skill Naming Convention

Skills in this repository should follow the Manulife naming convention:

- Use lowercase kebab-case: `admin-report-builder`, `expense-categorizer`
- Be descriptive of the business function, not the technology
- Avoid internal team names, project codes, or jargon that wouldn't be meaningful to someone in a different Manulife business unit
- Do not include "manulife" as a prefix unless the skill is itself a meta-skill for Manulife tooling (like this one)

---

### 5. Documenting Business Context

When interviewing the user during the "Capture Intent" phase (described in the base skill), also ask:

- Which Manulife team or business unit will use this skill?
- Is there an existing process or tool this skill replaces or augments?
- Does this skill need to integrate with any Manulife internal systems (e.g., Jira, SharePoint, internal APIs)?

This context helps write better skill descriptions and ensures the skill is scoped correctly for the intended audience.

---

### 6. Skill Review Checklist Before Packaging

Before packaging and delivering any skill, verify all of the following:

- [ ] YAML frontmatter includes `owner`, `classification`, `version`, and `pii_prohibited`
- [ ] Ownership header block appears at the top of the skill body
- [ ] Security checklist from `references/security-guidelines.md` has been reviewed
- [ ] PII prohibition has been applied and no PII-handling logic exists in the skill
- [ ] Skill naming follows the Manulife convention
- [ ] Business context has been captured (team, use case, integrations)
- [ ] The skill has been tested with at least 2-3 realistic prompts

Do not package a skill that fails any item on this checklist without first resolving the issue or getting explicit sign-off from the user.

---

## Reference Files

These files contain supplementary guidance — read them when relevant:

| File | When to Read |
|---|---|
| `.github/skills/skill-creator/SKILL.md` | Always — this is the base workflow |
| `references/manulife-skill-template.md` | When creating a new SKILL.md from scratch |
| `references/security-guidelines.md` | During skill creation security review |
| `references/pii-policy.md` | When a skill might touch personal data |
