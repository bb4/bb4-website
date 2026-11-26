#!/usr/bin/env python3
"""Replace removed Alien screenplay HTML with soft-redirect stubs to props.html."""

from __future__ import annotations

import sys
from pathlib import Path

TARGET = "https://barrybecker4.org/movies/alien/props.html"

# Historical live URLs Google may still request (archived copies kept under archive/).
STUB_NAMES = (
    "alien_screenplay.html",
    "alien_screenplay6.html",
    "alien_screenplay8.html",
)

STUB_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Alien Screenplay – Moved</title>
<link rel="canonical" href="{TARGET}">
<meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url={TARGET}">
<script>location.replace('{TARGET}');</script>
</head>
<body>
  <p>This page has moved to <a href="{TARGET}">{TARGET}</a>.</p>
</body>
</html>
"""


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "deploy-site")
    alien_dir = root / "movies" / "alien"
    alien_dir.mkdir(parents=True, exist_ok=True)

    written = 0
    for name in STUB_NAMES:
        path = alien_dir / name
        path.write_text(STUB_HTML, encoding="utf-8")
        written += 1
        print(f"  + stub {path}")

    print(f"Screenplay stubs: wrote {written} file(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
