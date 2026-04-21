# Manulife Skill Template

Use this file as the starting point whenever creating a new SKILL.md in this repository. Copy the frontmatter and header block exactly. Fill in the placeholders marked with `<angle brackets>`.

---

## Required Frontmatter

```yaml
---
name: <skill-name>
description: >
  <One to three sentences. Describe what the skill does and when it should trigger.
  Be specific about the contexts and user phrases that should invoke this skill.
  Make the description slightly pushy — Claude tends to undertrigger, so be explicit
  about when this skill should be used even if the user doesn't name it directly.>
owner: Manulife Financial Corporation
classification: Internal
version: "1.0"
pii_prohibited: true
---
```

**Classification values:**
- `Internal` — Default. For skills used by Manulife employees on non-sensitive business data.
- `Confidential` — For skills that touch sensitive business logic, financial data, or regulated information (but never PII — see PII policy).

**Version:** Start at `"1.0"`. Increment the minor version (e.g., `"1.1"`) for refinements; increment the major version (e.g., `"2.0"`) for significant rewrites or behavior changes.

---

## Required Ownership Header Block

Place this immediately after the skill's `# Title` heading, before any other content:

```
> **This skill is the property of Manulife Financial Corporation.**
> **It is intended for internal use by authorized Manulife personnel only.**
> **This skill must not process, store, or transmit personally identifiable information (PII).**
```

Copy the block verbatim. Do not paraphrase or abbreviate it.

---

## Skeleton SKILL.md

Below is a full skeleton you can copy and fill in:

```markdown
---
name: <skill-name>
description: >
  <description>
owner: Manulife Financial Corporation
classification: Internal
version: "1.0"
pii_prohibited: true
---

# <Skill Title>

> **This skill is the property of Manulife Financial Corporation.**
> **It is intended for internal use by authorized Manulife personnel only.**
> **This skill must not process, store, or transmit personally identifiable information (PII).**

<One paragraph explaining what the skill does and why it's useful.>

## When to use this skill

<Describe the specific scenarios, user phrases, or workflow contexts where this skill applies.>

## Prerequisites

<List any tools, file types, access, or context the user needs before starting. Remove this section if there are no prerequisites.>

## Workflow

<Step-by-step instructions for how the skill accomplishes its goal.>

### Step 1 — <Name>

<Instructions.>

### Step 2 — <Name>

<Instructions.>

## Output Format

<Describe the exact format the skill should produce — file type, structure, sections, naming convention, etc.>

## Examples

<Include 1-2 concrete examples that show input and expected output. Use realistic Manulife business scenarios.>

## Reference files

<List any bundled reference files and when Claude should read them. Remove this section if none.>
```

---

## Notes on Writing Good Skill Instructions

- **Use the imperative form:** "Read the file", "Generate a summary", not "You should read" or "Claude will read".
- **Explain the why:** Don't just tell Claude what to do — explain why. A well-reasoned instruction is followed more reliably than a bare command.
- **Avoid heavy-handed all-caps MUSTs** where possible — explain the reasoning instead.
- **Keep SKILL.md under 500 lines.** If you're approaching that limit, split out content into `references/` files and link to them clearly.
- **Use realistic Manulife business language** in examples — team names, process names, data types that match what Manulife admin users actually work with.
