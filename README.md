# CyberCode Labs — `.github`

Institutional repository of [CyberCode Labs](https://github.com/cybercodelabs): the [public organization profile](profile/README.md) and the default engineering, security and collaboration standards.

## Contents

| Path | Purpose | Applies to |
| ---- | ------- | ---------- |
| [profile/](profile/README.md), [assets/](assets) | Organization profile and branding | Organization page |
| [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), [SECURITY.md](SECURITY.md), [SUPPORT.md](SUPPORT.md) | Policies | Default for all repositories |
| [PULL_REQUEST_TEMPLATE.md](PULL_REQUEST_TEMPLATE.md), [.github/ISSUE_TEMPLATE/](.github/ISSUE_TEMPLATE) | Pull request and issue templates | Default for all repositories |
| [.github/VULNERABILITY_REPORT.yml](.github/VULNERABILITY_REPORT.yml) | Private report form | Repositories with private vulnerability reporting enabled |
| [workflow-templates/](workflow-templates) | Starter GitHub Actions workflows | Opt-in per repository |
| [.github/CODEOWNERS](.github/CODEOWNERS), [.github/workflows/](.github/workflows), [scripts/](scripts) | Review ownership and validation | This repository only |

A repository's own file overrides the default. Any content in its own `.github/ISSUE_TEMPLATE/` disables all default issue forms. The forms apply the labels `bug`, `enhancement`, `documentation` and `question`, which each repository needs.

## Validation

Requires Python 3.13.

```bash
python -m pip install pyyaml==6.0.3
python scripts/validate.py
```

## Profile views

Two third-party services count loads of images at the bottom of the profile:

| Service | Identifier | Role |
| ------- | ---------- | ---- |
| [hits.sh](https://hits.sh/) | `github.com/cybercodelabs` | Visible badge ([statistics](https://hits.sh/github.com/cybercodelabs/)) |
| [Komarev](https://github.com/antonkomarev/github-profile-views-counter) | `cybercodelabs` | Invisible backup (`style=pixel`) ([current total](https://komarev.com/ghpvc/?username=cybercodelabs)) |

The histories are independent, so the totals differ. Both include reloads and automated requests; neither measures unique visitors or is exact analytics.

GitHub loads these images through its image proxy. A visit is not guaranteed to increase either counter, and either service may be unavailable. Komarev only records requests from that proxy, so opening the current total link does not add to it.

To switch providers, edit [profile/README.md](profile/README.md):

- **hits.sh fails:** delete its badge. In the Komarev URL, replace `style=pixel` with `style=flat-square&label=Profile+views&color=2563EB`, and set `alt="Profile views"`.
- **Komarev fails:** delete its image.

## License and third-party notices

This repository does not currently include a license for CyberCode Labs' own content or visual identity. Third-party components keep their own terms; see [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). Nothing here sets the license of other repositories in the organization.

## Maintainer

Yeremi Tantaraico — [@Jeremias0618](https://github.com/Jeremias0618)

This repository is public. Never commit credentials, client data or private project details.
