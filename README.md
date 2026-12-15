# dev-readme-badges

Audits README quickstart blocks, badges, and license footers across repos, and rewrites them idempotently (CI badge upserts, Apache-2.0 footer). A Python package for developer tooling, ASTs, code generators, and linters that runs locally, with a test suite designed to pass completely offline.

## Problem

Portfolio READMEs drift: missing license sections, stale badges, no quickstart. This tool audits the essentials and fixes the mechanical parts without inventing URLs.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Audit a README:

```bash
dev-readme-badges audit README.md --fail-on-issues
```

3. Fix license footer + a badge:

```bash
dev-readme-badges fix README.md --license-footer --badge "build:passing:brightgreen"
```

## Architecture

Audit checks title, quickstart/install mention, license markers, shields.io badges, and CI badges. Fixes are idempotent: the license footer is appended once, and badge upserts replace the same-label badge in place or insert after the title.

## Usage

```python
from dev_readme_badges import audit_readme, upsert_badge

report = audit_readme(readme_text)
print(report["issues"])
```

CLI commands: `audit README [--json] [--fail-on-issues]` and `fix README [--license-footer] [--badge label:value:color]`.

## License

Apache-2.0. See [LICENSE](LICENSE).
