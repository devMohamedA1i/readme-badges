"""CLI for dev-readme-badges."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import audit_file, ensure_license_footer, upsert_badge


def build_parser():
    p = argparse.ArgumentParser(
        prog="dev-readme-badges", description="Audit READMEs and maintain badges/license footers."
    )
    sub = p.add_subparsers(dest="command", required=True)
    audit = sub.add_parser("audit", help="audit a README")
    audit.add_argument("readme", type=Path)
    audit.add_argument("--json", action="store_true")
    audit.add_argument("--fail-on-issues", action="store_true")
    fix = sub.add_parser("fix", help="rewrite a README in place")
    fix.add_argument("readme", type=Path)
    fix.add_argument("--license-footer", action="store_true")
    fix.add_argument(
        "--badge",
        default=None,
        help="label:value:color badge to upsert, e.g. license:Apache-2.0:blue",
    )
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if args.command == "audit":
            report = audit_file(args.readme)
            if args.json:
                print(json.dumps(report, indent=2))
            else:
                for issue in report["issues"]:
                    print(f"{issue['code']}: {issue['detail']}")
                print(f"issues={len(report['issues'])} badges={report['badges']}")
            return 1 if args.fail_on_issues and not report["ok"] else 0
        text = args.readme.read_text(encoding="utf-8")
        changed = []
        if args.license_footer:
            text, did = ensure_license_footer(text)
            if did:
                changed.append("license-footer")
        if args.badge:
            parts = args.badge.split(":")
            label = parts[0]
            value = parts[1] if len(parts) > 1 else ""
            color = parts[2] if len(parts) > 2 else "blue"
            text, replaced = upsert_badge(text, label, value, color=color)
            changed.append("badge-replaced" if replaced else "badge-added")
        args.readme.write_text(text, encoding="utf-8")
        print(json.dumps({"changed": changed}))
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
