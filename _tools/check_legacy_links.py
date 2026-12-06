"""Check that every published URL in legacy_urls.txt exists in an HTML build.

Usage: python _tools/check_legacy_links.py <html-build-dir>
"""

import pathlib
import re
import sys


def main(build_dir):
    build = pathlib.Path(build_dir)
    inventory = pathlib.Path(__file__).with_name("legacy_urls.txt")
    missing = []
    for line in inventory.read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        page, _, anchor = line.partition("#")
        path = build / page
        if not path.is_file():
            missing.append(line)
        elif anchor and not re.search(
            rf'\sid="{re.escape(anchor)}"', path.read_text()
        ):
            missing.append(line)

    for line in missing:
        print(f"missing: {line}")
    print(f"{len(missing)} legacy link(s) missing")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
