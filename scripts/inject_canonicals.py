#!/usr/bin/env python3
"""Add self-referencing canonical link tags to indexable HTML pages."""

from __future__ import annotations

import re
import sys
from pathlib import Path

SITE_ORIGIN = "https://barrybecker4.org"

CANONICAL_RE = re.compile(r"""<link\s+[^>]*rel\s*=\s*["']canonical["']""", re.I)
ROBOTS_SIMPLE = re.compile(
    r"""<meta\s+name=["']robots["']\s+content=["']([^"']+)["']"""
    r"""|<meta\s+content=["']([^"']+)["']\s+name=["']robots["']""",
    re.I,
)
CHARSET_META = re.compile(r"""(<meta\s+charset=["'][^"']+["']\s*/?>\s*)""", re.I)
HEAD_TAG = re.compile(r"(<head[^>]*>\s*)", re.I)


def robots_content(html: str) -> str:
    match = ROBOTS_SIMPLE.search(html)
    if not match:
        return ""
    return (match.group(1) or match.group(2) or "").lower()


def has_noindex(html: str) -> bool:
    return "noindex" in robots_content(html)


def has_canonical(html: str) -> bool:
    return CANONICAL_RE.search(html) is not None


def canonical_url(root: Path, path: Path) -> str:
    rel = path.relative_to(root).as_posix()
    if rel == "index.html":
        return f"{SITE_ORIGIN}/"
    if path.name == "index.html":
        parent = path.parent.relative_to(root).as_posix()
        return f"{SITE_ORIGIN}/{parent}/"
    return f"{SITE_ORIGIN}/{rel}"


def canonical_tag(url: str) -> str:
    return f'<link rel="canonical" href="{url}">\n'


def inject(content: str, url: str) -> tuple[str, bool]:
    if has_canonical(content) or has_noindex(content):
        return content, False

    tag = canonical_tag(url)
    match = CHARSET_META.search(content)
    if match:
        insert_at = match.end()
        return content[:insert_at] + tag + content[insert_at:], True

    match = HEAD_TAG.search(content)
    if match:
        insert_at = match.end()
        return content[:insert_at] + tag + content[insert_at:], True

    return content, False


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "source/html/barrybecker4")
    if not root.is_dir():
        print(f"Directory not found: {root}", file=sys.stderr)
        return 1

    injected = 0
    skipped = 0
    for path in sorted(root.rglob("*.html")):
        content = path.read_text(encoding="utf-8")
        url = canonical_url(root, path)
        updated, changed = inject(content, url)
        if changed:
            path.write_text(updated, encoding="utf-8")
            injected += 1
            print(f"  + {url}")
        else:
            skipped += 1

    print(f"Canonicals: injected {injected} file(s), skipped {skipped} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
