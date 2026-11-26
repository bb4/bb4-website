#!/usr/bin/env python3
"""Add noindex to thin crawlable pages that should not compete for indexing."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROBOTS_SIMPLE = re.compile(
    r"""<meta\s+name=["']robots["']\s+content=["']([^"']+)["']"""
    r"""|<meta\s+content=["']([^"']+)["']\s+name=["']robots["']""",
    re.I,
)
CHARSET_META = re.compile(r"""(<meta\s+charset=["'][^"']+["']\s*/?>\s*)""", re.I)
HEAD_TAG = re.compile(r"(<head[^>]*>\s*)", re.I)

NOINDEX_TAG = '<meta name="robots" content="noindex, follow">\n'

# Relative paths under the site root (posix).
EXPLICIT_FILES = {
    "complete-links-list.html",
    "personal/bookmarks/myBookmarks.html",
    "programming-projects/economy-simulation/economy-analysis-AI-btc-old.html",
}

# Directory prefixes (trailing slash) whose HTML files should be noindexed.
DIR_PREFIXES = (
    "school/math/amsMathLeague/quizes/",
    "school/math/amsMathLeague/tests/",
)


def already_has_robots(html: str) -> bool:
    return ROBOTS_SIMPLE.search(html) is not None


def should_noindex(rel: str) -> bool:
    if rel in EXPLICIT_FILES:
        return True
    return any(rel.startswith(prefix) for prefix in DIR_PREFIXES)


def inject_noindex(content: str) -> tuple[str, bool]:
    if already_has_robots(content):
        return content, False

    match = CHARSET_META.search(content)
    if match:
        insert_at = match.end()
        return content[:insert_at] + NOINDEX_TAG + content[insert_at:], True

    match = HEAD_TAG.search(content)
    if match:
        insert_at = match.end()
        return content[:insert_at] + NOINDEX_TAG + content[insert_at:], True

    return content, False


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "source/html/barrybecker4")
    if not root.is_dir():
        print(f"Directory not found: {root}", file=sys.stderr)
        return 1

    updated_count = 0
    skipped = 0
    for path in sorted(root.rglob("*.html")):
        rel = path.relative_to(root).as_posix()
        if not should_noindex(rel):
            continue
        content = path.read_text(encoding="utf-8")
        updated, changed = inject_noindex(content)
        if changed:
            path.write_text(updated, encoding="utf-8")
            updated_count += 1
            print(f"  + noindex {rel}")
        else:
            skipped += 1
            print(f"  = skip (robots already set) {rel}")

    print(f"Thin noindex: updated {updated_count} file(s), skipped {skipped} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
