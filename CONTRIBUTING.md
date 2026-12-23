# Contributing to CyberCode Labs

Thank you for your interest in contributing. These guidelines apply by default to repositories under [cybercodelabs](https://github.com/cybercodelabs). A repository may override them with its own `CONTRIBUTING.md`.

## Code of Conduct

Participation is governed by our [Code of Conduct](https://github.com/cybercodelabs/.github/blob/main/CODE_OF_CONDUCT.md). By contributing, you agree to follow it.

## How you can contribute

- Report bugs with clear reproduction steps
- Suggest features with problem context and proposed value
- Improve documentation, examples and readability
- Submit pull requests for bug fixes or small, well-scoped improvements

For larger changes, open an issue first so we can align on scope and approach.

## Workflow

1. Fork the repository (or work on a branch if you have write access)
2. Create a branch from the default branch (`main` unless stated otherwise)
3. Make focused changes with a clear purpose
4. Test your changes and update the documentation
5. Open a pull request using the PR template
6. Address review feedback before merging; do not push directly to the default branch

## Branch naming

- `fix/<short-description>`
- `feat/<short-description>`
- `docs/<short-description>`
- `chore/<short-description>`

## Commit messages

Follow [Conventional Commits](https://www.conventionalcommits.org/) with concise, imperative messages:

- `fix: correct null check in auth middleware`
- `feat: add health endpoint`
- `docs: clarify setup steps`

Mark breaking changes with `!` (for example `feat!: remove legacy endpoint`) and explain the migration.

## Pull requests

- Keep PRs small and reviewable
- Describe **what** changed and **why**
- Link related issues
- Obtain at least one review from a maintainer or code owner, when one other than the author is available
- Ensure automated checks pass
- Do not include secrets, credentials, client data or private infrastructure details

## Engineering standards

A repository's own standards take precedence. Otherwise:

### Code quality

- Use clear naming and a readable structure
- Follow the formatter and linter configured in the project
- Add or update tests for behavior changes; bug fixes should include a regression test when practical
- Handle errors explicitly and log without sensitive data
- Document non-obvious decisions and configuration

### Security

- Never commit secrets; load them from the environment or a secret store
- Validate external input and use parameterized queries
- Enforce authentication and authorization on the server side
- Apply least privilege to users, services and tokens
- Add dependencies only when needed, commit lock files and review known vulnerabilities

### Automation

- Declare the minimum `permissions` in every GitHub Actions workflow
- Pin third-party actions to a full commit SHA
- Do not expose secrets to workflows triggered by untrusted code

### Releases

- Prefer [Semantic Versioning](https://semver.org/)
- Publish release notes that highlight breaking and security-related changes

## Issues

Use the provided issue templates: **Bug report**, **Feature request**, **Documentation** or **Question**.

Security issues must follow the [Security Policy](https://github.com/cybercodelabs/.github/blob/main/SECURITY.md).

## Questions

- Project support: see [Support](https://github.com/cybercodelabs/.github/blob/main/SUPPORT.md)
- General contact: [contacto@cybercodelabs.com.pe](mailto:contacto@cybercodelabs.com.pe)

---

**CyberCode Labs** — Connection. Integration. Innovation.
