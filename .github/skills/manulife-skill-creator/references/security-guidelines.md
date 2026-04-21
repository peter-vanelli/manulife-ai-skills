# Security Guidelines for Manulife Skills

All skills created in this repository must pass the following security review before being packaged or released. This checklist is based on the OWASP Top 10 and Manulife's general information security principles.

Work through each section during the skill creation workflow. If any item raises a concern, address it before proceeding.

---

## 1. Injection Prevention

Skills that generate code, run shell commands, construct queries, or build file paths must guard against injection attacks.

**Check:**
- Does the skill instruct Claude to pass user-supplied input directly into shell commands, SQL queries, or file paths?
- Does the skill generate code that concatenates user input into command strings without sanitization?

**Requirement:**
- Skills must instruct Claude to validate and sanitize any user-supplied input before it is used in commands, queries, or paths.
- Generated code should use parameterized queries or equivalent safe patterns, not string concatenation.
- Shell commands that involve user input must be scoped to known-safe values (e.g., a fixed list of allowed arguments).

**Prohibited patterns in generated code:**
```python
# PROHIBITED — user input directly in shell command
os.system(f"process {user_input}")

# REQUIRED — validated or whitelist-checked input only
allowed_values = ["report", "summary"]
if user_input not in allowed_values:
    raise ValueError("Invalid input")
subprocess.run(["process", user_input], check=True)
```

---

## 2. Credentials and Secrets

Skills must never hardcode credentials, API keys, tokens, passwords, or connection strings in skill instructions, generated code, or bundled scripts.

**Check:**
- Does the skill instruct Claude to output or include any credentials inline?
- Does the skill's generated code or templates contain placeholder values that look like secrets (e.g., `apiKey = "abc123"`)?
- Does the skill reference specific Manulife system credentials?

**Requirement:**
- All credentials must be referenced via environment variables or a secrets manager (e.g., Azure Key Vault, environment variables set outside of code).
- Generated code must use `os.environ.get("SECRET_NAME")` or equivalent — never inline values.
- If a skill needs to demonstrate a connection string, use obviously fake placeholder values and a clear comment: `# Replace with your value from Azure Key Vault`.

---

## 3. Broken Access Control

Skills must not help users bypass, circumvent, or work around access controls, authentication mechanisms, or authorization checks in any system.

**Check:**
- Does the skill's purpose involve accessing data or systems beyond the user's authorized scope?
- Does the skill instruct Claude to use admin credentials, service accounts, or elevated permissions for routine tasks?
- Does the skill help the user read, write, or delete data that they would not normally have access to?

**Requirement:**
- Skills must operate within the user's existing access rights. If a task requires elevated permissions, the skill should direct the user to request access through the proper channel — not work around it.
- Skills must not instruct Claude to use shared service accounts or credentials on behalf of arbitrary users.

---

## 4. Data Exfiltration Prevention

Skills must not instruct Claude to copy, transmit, upload, or expose sensitive business data to external systems without explicit authorization.

**Check:**
- Does the skill send data to external URLs, webhooks, or APIs?
- Does the skill write business data to locations outside of the user's designated workspace?
- Does the skill instruct Claude to email or share data externally as part of its workflow?

**Requirement:**
- Any external data transmission must be explicitly described in the skill's description and approved as part of the skill's intended purpose.
- Skills must not silently write data to shared or external locations.
- If a skill integrates with an external service (e.g., Jira, SharePoint), it must only do so with the user's data and through authenticated, authorized API calls.

---

## 5. Malicious or Harmful Content Generation

Skills must not be designed to generate or assist with:
- Exploit code, vulnerability scanners, or automated attack tools
- Social engineering scripts or phishing content
- Malware, ransomware, or any self-replicating code
- Denial-of-service logic
- Content intended to deceive or harm users or third parties

**Check:**
- Is the skill's stated purpose related to security testing, penetration testing, or red-teaming without explicit authorization context?
- Could the skill's outputs be repurposed as attack tools?

**Requirement:**
- Refuse to create any skill whose primary or plausible secondary purpose is to harm systems or people.
- Security testing skills (e.g., for authorized internal use) must include clear scope limitations and authorization requirements in their instructions.

---

## 6. Sensitive Data in Logs and Outputs

Skills that produce output files, logs, or reports must not inadvertently include sensitive data.

**Check:**
- Does the skill instruct Claude to log or echo back input data that might contain sensitive values?
- Does the skill produce output files that could contain sensitive data if the user passes in the wrong input?

**Requirement:**
- Skills that process data should instruct Claude to avoid logging raw input when it might contain sensitive fields.
- Output files produced by the skill should contain only the data necessary for the stated purpose.

---

## 7. Dependency and Script Safety

Bundled scripts in `scripts/` must not introduce vulnerable or untrusted dependencies.

**Check:**
- Do the scripts use third-party packages that have known vulnerabilities?
- Do the scripts download and execute code from external URLs at runtime?
- Do the scripts use `eval()`, `exec()`, or equivalent dynamic code execution on user-supplied input?

**Requirement:**
- Prefer Python standard library functions over third-party packages where feasible.
- Do not download and execute external code at runtime.
- Avoid dynamic code execution (`eval`, `exec`) on user input.

---

## Security Review Sign-Off

When you have worked through this checklist during skill creation, note in the conversation:

> "Security review complete. No issues found." — or — "Security review complete. The following items were addressed: [list]."

If you identified concerns that could not be resolved (e.g., the skill's purpose itself is a security risk), explain this to the user and decline to create or package the skill until the issue is resolved.
