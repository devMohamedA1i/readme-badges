"""README hygiene audit and badge/license-footer management."""

from __future__ import annotations

import re
from pathlib import Path

LICENSE_MARKERS = ("apache-2.0", "apache license", "## license")
BADGE_RE = re.compile(r"!\[[^\]]*\]\(https://img\.shields\.io/")
CI_BADGE_RE = re.compile(r"github/workflows|actions/workflows|/badge", re.I)


def badge_markdown(label, value, color="blue", href=None):
    alt = f"{label}: {value}"
    url = (
        f"https://img.shields.io/badge/{label.replace(' ', '_')}-{value.replace(' ', '_')}-{color}"
    )
    image = f"![{alt}]({url})"
    return f"[{image}]({href})" if href else image


def upsert_badge(readme_text, label, value, color="blue", href=None):
    badge = badge_markdown(label, value, color=color, href=href)
    lines = str(readme_text).splitlines()
    for idx, line in enumerate(lines):
        if label.lower() in line.lower() and "shields.io" in line:
            lines[idx] = badge
            return "\n".join(lines) + "\n", True
    insert_at = 1
    for idx, line in enumerate(lines):
        if line.startswith("#"):
            insert_at = idx + 1
            break
    lines.insert(insert_at, "")
    lines.insert(insert_at + 1, badge)
    return "\n".join(lines) + "\n", False


def ensure_license_footer(readme_text):
    text = str(readme_text)
    if "apache-2.0" in text.lower() and "## license" in text.lower():
        return text, False
    footer = "\n## License\n\nApache-2.0. See [LICENSE](LICENSE).\n"
    return text.rstrip() + footer, True


def audit_readme(text):
    lowered = str(text).lower()
    issues = []
    if not str(text).lstrip().startswith("#"):
        issues.append({"code": "missing-title", "detail": "README should start with a # title"})
    if "quickstart" not in lowered and "install" not in lowered:
        issues.append(
            {"code": "missing-quickstart", "detail": "no Quickstart/install section found"}
        )
    if not any(marker in lowered for marker in LICENSE_MARKERS):
        issues.append({"code": "missing-license", "detail": "no license section found"})
    if not BADGE_RE.search(str(text)):
        issues.append({"code": "missing-badges", "detail": "no shields.io badges found"})
    if not CI_BADGE_RE.search(str(text)):
        issues.append({"code": "missing-ci-badge", "detail": "no CI badge found"})
    return {"ok": not issues, "issues": issues, "badges": len(BADGE_RE.findall(str(text)))}


def audit_file(path):
    return {**audit_readme(Path(path).read_text(encoding="utf-8")), "path": str(path)}
