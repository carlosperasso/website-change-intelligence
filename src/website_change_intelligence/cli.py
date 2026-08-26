import argparse
import json
from pathlib import Path
from .core import compare_snapshots


def main() -> None:
    parser = argparse.ArgumentParser(description="Compare two authorized web-page snapshots.")
    parser.add_argument("old", type=Path)
    parser.add_argument("new", type=Path)
    parser.add_argument("--critical-heading", action="append", default=[])
    args = parser.parse_args()
    report = compare_snapshots(args.old.read_text(encoding="utf-8"), args.new.read_text(encoding="utf-8"), tuple(args.critical_heading))
    print(json.dumps(report.to_dict(), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
