"""README badge and license hygiene."""

from .core import audit_file, audit_readme, badge_markdown, ensure_license_footer, upsert_badge

__version__ = "0.1.0"
__all__ = ["audit_file", "audit_readme", "badge_markdown", "ensure_license_footer", "upsert_badge"]
