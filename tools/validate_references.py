#!/usr/bin/env python3
"""BibTeX syntax-level checks; does not verify sources or DOI metadata."""
from pathlib import Path
import argparse
import re
import sys

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("bibfile", type=Path)
    path = parser.parse_args().bibfile
    if not path.is_file():
        print(f"ERROR: file not found: {path}")
        return 2
    text = path.read_text(encoding="utf-8")
    entries = re.findall(r"@([A-Za-z]+)\\s*\\{\\s*([^,\\s]+)\\s*,", text)
    if not entries:
        print("ERROR: no BibTeX entries detected")
        return 1
    keys = [key for _, key in entries]
    duplicates = sorted({key for key in keys if keys.count(key) > 1})
    if duplicates:
        print("ERROR: duplicate citation keys: " + ", ".join(duplicates))
        return 1
    print(f"PASS: detected {len(entries)} entries; source metadata still requires independent verification.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
