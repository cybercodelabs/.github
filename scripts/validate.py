#!/usr/bin/env python3
"""Validate the structure and content of this repository."""

import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SELF_URL = re.compile(
    r"^https://(?:github\.com/cybercodelabs/\.github/blob/main"
    r"|raw\.githubusercontent\.com/cybercodelabs/\.github/main)/(.+)$"
)
REQUIRED = (
    "README.md",
    "profile/README.md",
    "CODE_OF_CONDUCT.md",
    "CONTRIBUTING.md",
    "PULL_REQUEST_TEMPLATE.md",
    "SECURITY.md",
    "SUPPORT.md",
    ".github/CODEOWNERS",
    ".github/VULNERABILITY_REPORT.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
)
# Markdown links/images and HTML href/src attributes.
LINK = re.compile(r"\]\(([^)\s]+)\)|(?:href|src)=\"([^\"]+)\"")
ACTION = re.compile(r"^\s*(?:-\s+)?uses:\s*([^\s#]+)", re.MULTILINE)
SECRET = re.compile(
    r"gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{40}|-----BEGIN [A-Z ]*PRIVATE KEY-----"
)
TEXT_SUFFIXES = {".md", ".yml", ".yaml", ".json", ".py", ".svg", ".txt", ""}

errors = []


def report(path, message):
    errors.append(f"{path.relative_to(ROOT).as_posix()}: {message}")


def repository_files():
    for path in ROOT.rglob("*"):
        parts = path.relative_to(ROOT).parts
        if path.is_file() and ".git" not in parts and "__pycache__" not in parts:
            yield path


def check_links(path, text):
    for match in LINK.finditer(text):
        target = match.group(1) or match.group(2)
        own = SELF_URL.match(target)
        if own:
            resolved = ROOT / own.group(1).split("#")[0]
        elif re.match(r"^(https?:|mailto:|#)", target):
            continue
        else:
            resolved = path.parent / target.split("#")[0]
        if not resolved.exists():
            report(path, f"broken link: {target}")


def check_form(path, data):
    for key in ("name", "description", "body"):
        if not data.get(key):
            report(path, f"missing '{key}'")
    identifiers = [item["id"] for item in data.get("body", []) if "id" in item]
    if len(identifiers) != len(set(identifiers)):
        report(path, "duplicate field id")


def main():
    for name in REQUIRED:
        if not (ROOT / name).is_file():
            errors.append(f"{name}: required file is missing")
    if (ROOT / "ISSUE_TEMPLATE").exists():
        errors.append("ISSUE_TEMPLATE: must live in .github/ISSUE_TEMPLATE")

    for path in repository_files():
        if path.suffix not in TEXT_SUFFIXES:
            continue
        text = path.read_text(encoding="utf-8")
        relative = path.relative_to(ROOT).as_posix()
        if SECRET.search(text):
            report(path, "possible secret")
        try:
            if path.suffix in (".yml", ".yaml"):
                data = yaml.safe_load(text)
                is_template = relative.startswith(".github/ISSUE_TEMPLATE/")
                if (is_template and path.name != "config.yml") or path.stem == "VULNERABILITY_REPORT":
                    check_form(path, data)
                for action in ACTION.findall(text):
                    if not action.startswith("./") and not re.search(r"@[0-9a-f]{40}$", action):
                        report(path, f"action is not pinned to a commit SHA: {action}")
            elif path.suffix == ".json":
                json.loads(text)
            elif path.suffix == ".md":
                check_links(path, text)
        except (yaml.YAMLError, ValueError) as error:
            report(path, f"cannot parse: {error}")

    for template in (ROOT / "workflow-templates").glob("*.yml"):
        properties = template.with_name(f"{template.stem}.properties.json")
        if not properties.is_file():
            report(template, "missing .properties.json")
            continue
        metadata = json.loads(properties.read_text(encoding="utf-8"))
        if not metadata.get("name") or not metadata.get("description"):
            report(properties, "name and description are required")

    for error in errors:
        print(error, file=sys.stderr)
    print(f"validation: {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
