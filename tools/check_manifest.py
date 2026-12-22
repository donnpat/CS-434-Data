"""Check that MANIFEST.csv matches the files in datasets/, or rewrite the entries that don't.

    python tools/check_manifest.py            exits 1 and lists every stale, missing or unlisted file
    python tools/check_manifest.py --update   rewrites MANIFEST.csv from the files on disk
"""
import csv
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ["name", "file", "bytes", "sha256"]


def main():
    disk = {(p.parent.name, p.name): {"name": p.parent.name, "file": p.name, "bytes": str(p.stat().st_size),
                                      "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
            for p in sorted((ROOT / "datasets").glob("*/*")) if p.is_file() and p.name != "README.md"}
    with open(ROOT / "MANIFEST.csv", newline="") as f:
        listed = {(r["name"], r["file"]): r for r in csv.DictReader(f)}
    problems = [f"not listed: {'/'.join(k)}" for k in disk if k not in listed]
    problems += [f"file missing: {'/'.join(k)}" for k in listed if k not in disk]
    problems += [f"stale entry: {'/'.join(k)}" for k in listed if k in disk and listed[k] != disk[k]]
    print("\n".join(problems) or f"MANIFEST.csv matches all {len(disk)} files")
    if "--update" in sys.argv and problems:
        order = [k for k in listed if k in disk] + [k for k in disk if k not in listed]
        with open(ROOT / "MANIFEST.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            w.writeheader()
            w.writerows(disk[k] for k in order)
        print("MANIFEST.csv updated")
        return 0
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
