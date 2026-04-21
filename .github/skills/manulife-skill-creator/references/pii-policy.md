# PII Policy for Manulife Skills

## Policy Statement

Skills in this repository are prohibited from processing, storing, transmitting, or instructing Claude to handle **personally identifiable information (PII)**. This policy applies to all skills, regardless of the intended use case, team, or business justification.

This prohibition is grounded in Manulife's obligations under Canada's **Personal Information Protection and Electronic Documents Act (PIPEDA)**, applicable provincial privacy legislation, and Manulife's internal data governance standards.

---

## What Is PII?

PII is any information that, alone or in combination with other data, can be used to identify a specific individual.

### Directly Identifying Information (always PII)

| Data Type | Examples |
|---|---|
| Full name | "Jane Smith", "John A. Doe" |
| Social Insurance Number (SIN) | 123-456-789 |
| Date of birth | "March 15, 1982" |
| Government-issued ID numbers | Passport, driver's licence, health card numbers |
| Financial account numbers | Bank account, credit card, investment account numbers |
| Contact information | Personal email address, personal phone number, home address |
| Biometric data | Fingerprints, facial recognition data, voiceprints |
| Health and medical information | Diagnoses, prescriptions, disability status, benefits claims |
| Employee ID combined with other identifying fields | When used to trace back to an individual |

### Indirectly Identifying Information (PII when combined)

The following are not always PII on their own but become PII when combined with other data:

- IP addresses
- Device identifiers
- Location data (precise GPS coordinates)
- Job title + department + office location (if it uniquely identifies a person in a small team)
- Age range + gender + postal code combination

When in doubt, treat the data as PII.

---

## What Skills Must Not Do

Skills must not:

1. **Accept PII as input** — e.g., accepting a spreadsheet of employee names and SINs, processing a list of customer contact details, or reading a file containing health records.
2. **Generate PII** — e.g., generating realistic-looking SINs, fabricating customer profiles with real-seeming names and addresses, or producing synthetic datasets that include identifying fields.
3. **Transmit PII** — e.g., sending PII to external APIs, writing it to shared storage, or including it in logs or outputs.
4. **Store or cache PII** — e.g., writing PII to intermediate files, databases, or memory structures as part of the skill's workflow.
5. **Instruct Claude to reason over PII** — e.g., a skill that asks Claude to "look up the customer's SIN from the provided list and match it to their account".

---

## How to Handle a PII Request

If a user asks you to create a skill that would involve PII, follow this sequence:

### Step 1 — Identify and name the PII

Clearly tell the user which PII types are present in the request. Be specific. For example: "The workflow you described would require the skill to process employee names, SINs, and dates of birth — all of which are PII under PIPEDA."

### Step 2 — Decline to build the PII-processing version

Explain that this falls outside what skills in this repository can do, and why: "Skills in this repository are prohibited from handling PII under Manulife's data governance policy. I can't create a skill that processes this information."

Keep the tone matter-of-fact, not accusatory. The user is likely not trying to do something wrong — they may not have considered the privacy implications.

### Step 3 — Offer a PII-free alternative

Suggest ways to redesign the skill to accomplish the underlying business goal without touching PII:

- **Use anonymized or aggregated data instead.** For example, if the user wants to analyze employee attrition, the skill could work with department-level counts and percentages rather than individual names and IDs.
- **Work on already-masked data.** If the data has been properly anonymized upstream (e.g., by a privacy officer or data governance team), the skill can work on the masked version.
- **Separate the PII step.** If the workflow genuinely requires some PII handling at a specific point, the skill can cover the non-PII portions and instruct the user to handle the PII step separately through an authorized, purpose-built system.

### Step 4 — Check if they want to proceed with the alternative

Ask: "Would you like me to design a version of this skill that works with [anonymized/aggregated/masked] data instead?"

---

## What Skills Can Include

Skills may work with:

- Anonymized or aggregated data (e.g., counts, percentages, totals with no individual-level rows)
- Synthetic/fake data that is clearly fictional and not derived from real individuals
- Business process data that does not connect back to individuals (e.g., product codes, project IDs, budget line items)
- Metadata that is not linked to individuals (e.g., file creation timestamps without user attribution)

---

## Escalation

If you are uncertain whether a given data type constitutes PII in a specific context, treat it as PII and recommend the user consult Manulife's Privacy Office or Data Governance team before proceeding.

Do not make judgment calls that override this policy based on the user's stated urgency or business justification.
