"""Patch Horizon so digest/post dates use Asia/Shanghai, not UTC.

Scheduled daily.yml runs at 23:00 UTC = 07:00 Asia/Shanghai. Horizon names
_posts/YYYY-MM-DD-summary-*.md from datetime.now(timezone.utc), so a morning
Shanghai run still writes yesterday's UTC date.

Fetch-window `now - hours` stays UTC.
"""
from pathlib import Path
import sys

IMPORT_NEEDLE = """from datetime import datetime, timedelta, timezone
"""

DATE_NEEDLE = 'datetime.now(timezone.utc).strftime("%Y-%m-%d")'
OLD_SHANGHAI_DATE = 'datetime.now(ZoneInfo("Asia/Shanghai")).strftime("%Y-%m-%d")'
DATE_PATCH = f'(getenv("HORIZON_DIGEST_DATE") or {OLD_SHANGHAI_DATE})'


def main() -> None:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "src/orchestrator.py")
    text = path.read_text()
    if DATE_PATCH in text:
        print(f"already patched: {path}")
        return
    target = OLD_SHANGHAI_DATE if OLD_SHANGHAI_DATE in text else DATE_NEEDLE
    if IMPORT_NEEDLE not in text:
        raise SystemExit(f"import patch target not found in {path}")
    if target not in text:
        raise SystemExit(f"date patch target not found in {path}")
    count = text.count(target)
    imports = IMPORT_NEEDLE + "from os import getenv\n"
    if target == DATE_NEEDLE:
        imports += "from zoneinfo import ZoneInfo\n"
    text = text.replace(IMPORT_NEEDLE, imports, 1)
    text = text.replace(target, DATE_PATCH)
    path.write_text(text)
    print(f"patched {path} digest dates to Asia/Shanghai ({count} occurrence(s))")


if __name__ == "__main__":
    main()
