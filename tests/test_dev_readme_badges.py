from dev_readme_badges import audit_readme, ensure_license_footer, upsert_badge
from dev_readme_badges.cli import main

BARE = "# demo\n\nSome text.\n"


def test_audit_flags_gaps():
    report = audit_readme(BARE)
    codes = {i["code"] for i in report["issues"]}
    assert {"missing-quickstart", "missing-license", "missing-badges"} <= codes


def test_fix_badge_and_footer():
    text, added = upsert_badge(BARE, "license", "Apache-2.0", color="blue")
    assert "img.shields.io/badge/license-Apache-2.0-blue" in text
    again, replaced = upsert_badge(text, "license", "MIT", color="green")
    assert replaced is True
    assert again.count("shields.io") == 1
    assert "MIT-green" in again
    fixed, did = ensure_license_footer(again)
    assert did is True and "## License" in fixed
    _, did2 = ensure_license_footer(fixed)
    assert did2 is False


def test_cli(tmp_path, capsys):
    readme = tmp_path / "README.md"
    readme.write_text(BARE)
    assert main(["audit", str(readme), "--json", "--fail-on-issues"]) == 1
    assert (
        main(["fix", str(readme), "--license-footer", "--badge", "build:passing:brightgreen"]) == 0
    )
    text = readme.read_text()
    assert "shields.io" in text and "## License" in text
