#!/usr/bin/env python3
"""Basic Markdown structure checks; this is not scientific peer review."""
from pathlib import Path
import argparse
import re
import sys

REQUIRED = ("Abstract", "Introduction", "Methods", "Results", "Discussion", "References")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("manuscript", type=Path)
    path = parser.parse_args().manuscript
    if not path.is_file():
        print(f"ERROR: file not found: {path}")
        return 2
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        print("ERROR: manuscript is empty")
        return 2
    headings = [re.sub(r"^#+\\s*", "", line).strip().lower()
                for line in text.splitlines() if line.startswith("#")]
    missing = [s for s in REQUIRED if s.lower() not in headings]
    warnings = []
    if "TODO" in text or "[INSERT" in text:
        warnings.append("Unresolved placeholders detected.")
    if re.search(r"\\bN\\s*=\\s*\\d+", text):
        warnings.append("Verify every reported count against the underlying records.")
    if missing:
        warnings.append("Missing conventional sections: " + ", ".join(missing))
    for item in warnings:
        print("WARNING:", item)
    if not warnings:
        print("PASS: basic structural checks only; scientific validity is not assessed.")
    return 1 if missing else 0

if __name__ == "__main__":
    sys.exit(main())
