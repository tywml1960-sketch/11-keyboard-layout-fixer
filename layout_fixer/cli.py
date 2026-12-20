"""CLI: fix a string or a file typed on the wrong keyboard layout."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .convert import detect_direction, fix


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="layout-fixer", description="صلّح لغة الكيبورد")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text")
    group.add_argument("--file")
    parser.add_argument("--direction", choices=["auto", "to_arabic", "to_latin"], default="auto")
    args = parser.parse_args(argv)

    if args.file:
        path = Path(args.file)
        if not path.exists():
            print(f"الملف مش موجود: {path}", file=sys.stderr)
            return 2
        text = path.read_text(encoding="utf-8")
    else:
        text = args.text

    if args.direction == "auto" and detect_direction(text) == "unknown":
        print("مش قادر أحدد اللغة. حددها بـ --direction.", file=sys.stderr)
        return 1
    print(fix(text, args.direction))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
