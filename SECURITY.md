# Security Policy

CyberCode Labs takes the security of our software, infrastructure and community projects seriously.

This is the default policy for repositories under [cybercodelabs](https://github.com/cybercodelabs). A repository with its own `SECURITY.md` overrides it.

## Supported Versions

Security updates are typically applied to the **latest release** of each public repository, or to its default branch when it has no releases, unless a repository states otherwise.

| Version                              | Supported          |
| ------------------------------------ | ------------------ |
| Latest release                       | :white_check_mark: |
| Default branch (no releases yet)     | :white_check_mark: |
| Older releases                       | :x:                |

## Reporting a Vulnerability

Please **do not** report security vulnerabilities through public issues, pull requests or discussions.

Report privately using one of these channels:

1. **GitHub private vulnerability reporting** (preferred): on the affected repository, use **Security → Report a vulnerability**, when the button is available.
2. **Email:** [contacto@cybercodelabs.com.pe](mailto:contacto@cybercodelabs.com.pe) with the subject `[SECURITY] Short description`.

### What to include

- Affected repository, component or service
- Description of the issue and potential impact
- Steps to reproduce (proof of concept if available)
- Affected versions, commit SHA or deployment context
- Your preferred contact method for follow-up

Redact credentials and personal data. If you find an exposed secret, report where it is; do not use it or copy its value into the report.

### What to expect

- We aim to acknowledge reports within **72 hours**
- We will assess severity and share a remediation plan when possible
- Please give us reasonable time to investigate and patch before any public disclosure
- Credit can be given to reporters who wish to be acknowledged (unless they prefer to remain anonymous)

## Testing Guidelines

- Test only with accounts, data and environments that you own or are authorized to use
- Stop as soon as the issue is demonstrated, especially if you reach other people's data
- Do not modify or delete data, degrade services or establish persistent access

## Scope

In scope (examples):

- Authentication or authorization flaws
- Injection, XSS, SSRF, RCE and similar application vulnerabilities
- Sensitive data or secrets exposed in public repositories or releases
- Insecure GitHub Actions workflows or supply chain risks in our projects
- Misconfigurations with clear security impact in our public projects

Out of scope (examples):

- Social engineering against CyberCode Labs staff or clients
- Denial-of-service testing without prior written approval
- Findings that require physical access or compromised credentials already obtained by other means
- Issues in third-party dependencies with no practical exploit path in our projects (we still appreciate responsible notices)

## Safe Harbor

If you research and report in good faith, without violating privacy, disrupting services or accessing data beyond what is needed to demonstrate the issue, CyberCode Labs will not pursue legal action related to that research.

---

**CyberCode Labs** — Connection. Integration. Innovation.  
[cybercodelabs.com.pe](https://cybercodelabs.com.pe/)
