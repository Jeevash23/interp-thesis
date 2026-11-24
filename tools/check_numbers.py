#!/usr/bin/env python3
"""Check that every number in README.md is printed in the thesis or in the eighth paper.

Usage: python3 tools/check_numbers.py [path/to/skill-updates-paper.pdf]

Findings 1 to 7 are checked against the text of thesis.pdf. Finding 8 is checked against the text of the
skill-updates paper, which is not a chapter of the thesis. Download it from the link in the README and pass
its path. Without it, finding 8 is reported as not checked. Needs pdftotext (poppler).
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NUM = re.compile(r"(?<![A-Za-z\d.])\d+(?:\.\d+)?")


def pdf_numbers(path):
    text = subprocess.run(["pdftotext", str(path), "-"], capture_output=True, text=True, check=True).stdout
    return set(NUM.findall(text.replace(",", "")))


def main():
    readme = (ROOT / "README.md").read_text()
    body = readme.split("## The eight findings", 1)[1].split("## How far to trust it", 1)[0]
    parts = re.split(r"^### (\d)\. .*$", body, flags=re.M)
    thesis = pdf_numbers(ROOT / "thesis.pdf")
    paper8 = pdf_numbers(sys.argv[1]) if len(sys.argv) > 1 else None
    bad = 0
    for k in range(1, len(parts), 2):
        n, text = int(parts[k]), parts[k + 1]
        text = re.sub(r"\]\([^)]*\)", "]", text)             # drop link targets
        text = re.sub(r"Thesis Chapter \d+\.", "", text)
        found = NUM.findall(text)
        source = paper8 if n == 8 else thesis
        if source is None:
            print(f"finding {n}: not checked (pass the skill-updates paper's PDF)")
            continue
        missing = [x for x in found if x not in source]
        print(f"finding {n}: {len(found)} numbers, {len(missing)} not found" + (": " + " ".join(missing) if missing else ""))
        bad += len(missing)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
