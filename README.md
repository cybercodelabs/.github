# CyberCode Labs — `.github`

Institutional repository of [CyberCode Labs](https://github.com/cybercodelabs). It contains the public organization profile and the default engineering, security and collaboration standards.

The profile visitors see is [profile/README.md](profile/README.md).

## Contents

| Path | Purpose | Applies to |
| ---- | ------- | ---------- |
| [profile/](profile/README.md) | Organization profile | Organization page |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Engineering and collaboration standards | Default for all repositories |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | Community behavior | Default for all repositories |
| [SECURITY.md](SECURITY.md) | Vulnerability reporting policy | Default for all repositories |
| [SUPPORT.md](SUPPORT.md) | Support channels | Default for all repositories |
| [PULL_REQUEST_TEMPLATE.md](PULL_REQUEST_TEMPLATE.md) | Pull request checklist | Default for all repositories |
| [.github/ISSUE_TEMPLATE/](.github/ISSUE_TEMPLATE) | Issue forms | Default for all repositories |
| [.github/VULNERABILITY_REPORT.yml](.github/VULNERABILITY_REPORT.yml) | Private report form | Repositories with private vulnerability reporting enabled |
| [workflow-templates/](workflow-templates) | Starter GitHub Actions workflows | Opt-in per repository |
| [.github/CODEOWNERS](.github/CODEOWNERS) | Review ownership | This repository only |
| [.github/workflows/](.github/workflows) | Repository validation | This repository only |
| [assets/](assets) | Branding | Organization page |
| [scripts/](scripts) | Repository validation script | This repository only |

A repository that defines its own file overrides the default. If it has any content in its own `.github/ISSUE_TEMPLATE/`, none of the default issue forms are used.

Issue forms apply the labels `bug`, `enhancement`, `documentation` and `question`; each target repository needs them.

## Profile statistics

The profile shows two [Shields.io](https://shields.io/) badges built from public GitHub data: no tokens, secrets or scheduled jobs.

| Badge | Definition | Source |
| ----- | ---------- | ------ |
| Public repositories | Public repositories owned by the organization, including `.github` | `public_repos` from the organization API |
| Public commits (all time) | Commits on the default branches of public repositories, including merge commits and `.github`; forks excluded | GitHub commit search |

Limitations:

- Values are cached by Shields.io and GitHub, so they are not real time.
- GitHub's anonymous rate limits can make a badge show `invalid` temporarily.
- Private activity is not collected.
- These counts do not measure progress, productivity or completion.

The profile has no activity chart: none of the free external services tested rendered reliable data for this organization (December 2026).

## Validation

Requires Python 3.13 and PyYAML.

```bash
python -m pip install pyyaml==6.0.3
python scripts/validate.py
```

## Maintainer

Yeremi Tantaraico — [@Jeremias0618](https://github.com/Jeremias0618)

This repository is public. Never commit credentials, client data or private project details.
