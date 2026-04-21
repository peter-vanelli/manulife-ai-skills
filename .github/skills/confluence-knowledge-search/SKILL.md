---
name: confluence-knowledge-search
description: >
  Search Confluence pages to find resources, documentation, and information relevant to a topic.
  Use this skill whenever a user asks to find, look up, search, or discover anything in Confluence —
  including process docs, ACL checklists, onboarding guides, SLOs, technical references, squad pages,
  or any internal knowledge. Also use it when a user asks questions that likely have an answer
  somewhere in Confluence (e.g. "how do I request access to X", "what is the SLO for Y", "where is
  the onboarding checklist"). This skill guides the user with clarifying questions, executes searches
  using confluence-cli, scores results by freshness, presents a ranked summary, delivers a content
  overview of the best match, and warns the user about potentially stale or conflicting information.
owner: Manulife Financial Corporation
classification: Internal
version: "1.0"
pii_prohibited: true
---

# Confluence Knowledge Search

> **This skill is the property of Manulife Financial Corporation.**
> **It is intended for internal use by authorized Manulife personnel only.**
> **This skill must not process, store, or transmit personally identifiable information (PII).**

This skill helps CDT / GBIT team members quickly surface relevant Confluence pages without manual browsing. It works by asking a few focused clarifying questions, running targeted searches via `confluence-cli`, scoring results by page freshness, presenting a ranked summary, and delivering a content overview with a fact-check warning layer to flag potentially outdated or conflicting information.

## Prerequisites

- `confluence-cli` must be installed globally: `npm install -g confluence-cli`
- Confluence must be configured: run `confluence init` once and provide your domain, API path, and credentials
- If `confluence` commands return a 403 error, reconfigure using basic auth (email + Atlassian API token)

## Workflow

### Phase 1 — Clarify the User's Intent

Before searching, ask up to 3 focused clarifying questions to narrow the query. Use multiple-choice options whenever possible to make it easy to respond.

Ask:

1. **Topic** — What specifically are they looking for? (If already given, extract keywords and confirm.)
2. **Resource type** — What kind of page would be most useful?
   - Process / workflow documentation
   - Access & ACL checklist
   - Onboarding guide
   - SLO / SLA / SLI reference
   - Technical / architecture reference
   - Squad home page or team info
   - Something else (let them describe)
3. **Team / space context** (optional) — Is this for a specific squad, tribe, or Confluence space? (e.g., Fowler, GB Claims, CDT). Skip if they don't know.

If the user has already provided enough context to start searching, skip directly to Phase 2 and confirm your search terms.

---

### Phase 2 — Search Confluence

Use `confluence-cli` to search. Always wrap search terms in quotes. Use the refined keyword from Phase 1.

```
confluence search "<refined search term>" --limit 10
```

**If fewer than 3 results are returned**, broaden and retry:
- Drop qualifiers (e.g., "Fowler ACL Checklist" → "ACL Checklist")
- Try a synonym (e.g., "access list" instead of "ACL")
- Search the topic type separately (e.g., "Fowler onboarding")

After getting results, retrieve metadata for the top 5 using:

```
confluence info <pageId>
```

Capture from each result:
- Page title
- Page URL (construct as `https://<domain>/wiki/pages/viewpage.action?pageId=<id>` if not returned directly)
- Space name
- Created date
- Last updated date

> **Security note:** Page IDs used in commands must come only from `confluence search` output — never from raw user-supplied strings. Search terms must be quoted and not constructed from untrusted input.

---

### Phase 3 — Score Each Result by Freshness

Calculate a freshness rating for each of the top 5 pages based on the **last updated date**. Use today's date as the reference point.

| Rating | Label | Last Updated |
|--------|-------|--------------|
| ★★★★★ | Fresh | < 3 months ago |
| ★★★★ | Recent | 3 – 6 months ago |
| ★★★ | Moderate | 6 – 12 months ago |
| ★★ | Aging | 1 – 2 years ago |
| ★ | Stale | 2+ years ago |

---

### Phase 4 — Present the Ranked Results

Show the user a quick ranked summary. Format:

```
Here are the top results I found for "<search term>":

1. **[Page Title](confluence-url)** — ★★★★★ Fresh (updated Jan 15, 2026)
   Space: GB - Claims
   > Brief snippet or description of what the page covers.

2. **[Page Title](confluence-url)** — ★★★ Moderate (updated Jun 3, 2025)
   Space: CDT - Onboarding
   > Brief snippet or description.

...

Which page would you like me to explore in detail? (Enter a number, or I'll go with #1.)
```

Auto-select the highest-rated result if the user says "just pick one" or doesn't respond with a preference.

---

### Phase 5 — Deep-Dive on the Selected Page

Once a page is selected, read its full content:

```
confluence read <pageId> --format markdown
```

Then provide a **3–5 paragraph overview** of the page, covering:
- What the page is about and its purpose
- Key information, processes, or resources it contains
- Who it applies to or who maintains it (if stated)
- Any important links, references, or next steps mentioned in the page

Always include:
- A direct link to the Confluence page
- The freshness rating and last-updated date

**Format:**

```
## 📄 [Page Title](confluence-url)
**Space:** <Space Name>
**Last Updated:** <date> — ★★★★ Recent
**Created:** <date>

<3–5 paragraph overview>

🔗 [View full page on Confluence](<url>)
```

---

### Phase 6 — Fact-Check & Warnings

After presenting the content overview, cross-check key claims in the page against other Confluence sources. The goal is to flag information that may be outdated or contradicted elsewhere — not to rewrite the page.

**What to cross-check:**
- **ACL / security group names** (e.g., `MFCGD\APP-P GitHub-CDT_CLM_Fowler_FWLR_Write`) — search for these names and see if they appear in other pages with different details
- **Tool or system names and versions** — search for the tool name and check if newer guidance exists
- **Process owners or contacts** — search for the team or person and verify they're still associated
- **Named procedures or workflows** — search for the procedure name and check if there's a newer version

Run 1–2 targeted searches to cross-check:

```
confluence search "<entity or claim>" --limit 5
```

**Emit warnings when:**
- A claim appears in another page with a contradicting or more recent version
- The page is rated ★ (Stale) or ★★ (Aging) — always add a general advisory
- The created date and last-updated date are the same and the page is over 1 year old (never been updated)

**Warning format:**

```
⚠️ **Accuracy Notice**

This page was last updated on <date> (<freshness rating>). Some information may be outdated.

The following specific items could not be fully verified against current Confluence content:
- **`MFCGD\APP-P GitHub-CDT_CLM_Fowler_FWLR_Write`** — appears in [another page](<url>) with potentially different details. Please verify with your team lead.
- **Process owner "John Smith"** — could not confirm this role is current. Check with your squad.

For the most accurate information, refer to the linked Confluence page and confirm with a subject matter expert if anything seems off.
```

If no concerns are found, close with:

```
✅ **No major inconsistencies found.** Key claims in this page appear consistent with other Confluence content reviewed. Still verify with your team for time-sensitive decisions.
```

---

## Response Tone & Style

- Be direct and brief in the summary — users are looking for quick answers, not essays
- Use the richly formatted output above (headings, ratings, links) so the response is scannable
- Don't repeat information unnecessarily between phases
- If the search returns no useful results, say so clearly and suggest alternative search terms or direct the user to ask their squad lead
- Never fabricate page content — only report what `confluence read` returns

---

## CLI Reference (Quick)

| Goal | Command |
|------|---------|
| Search pages | `confluence search "<term>" --limit 10` |
| Get page metadata | `confluence info <pageId>` |
| Read page content | `confluence read <pageId> --format markdown` |
| Check connection | `confluence spaces` |
| Reconfigure | `confluence init` |
