"""Download the upstream files listed in sources.py into datasets/<name>/, once, then write each
dataset's card (README.md) and the repo-wide manifest (MANIFEST.csv: name, file, bytes, sha256).

Usage: python -I tools/fetch.py [REPO_DIR] [--only NAME ...] [--refresh]
Existing files are kept unless --refresh (we snapshot; we don't track upstream). Files inside zip archives
are extracted on their own (the archives aren't kept).
"""
import argparse
import csv
import hashlib
import io
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sources import DATASETS  # noqa: E402

UA = "CS434-course-data-snapshot (+https://www.soundbendor.org)"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


_zips = {}


def download(url, dest):
    if "#" in url:  # one member of a zip archive
        zurl, member = url.split("#", 1)
        if zurl not in _zips:
            tmp = dest.parent / ".download.zip"
            download(zurl, tmp)
            _zips[zurl] = tmp.read_bytes()
            tmp.unlink()
        with zipfile.ZipFile(io.BytesIO(_zips[zurl])) as zf:
            dest.write_bytes(zf.read(member))
        return
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as r, open(dest, "wb") as f:
                f.write(r.read())
            return
        except Exception as e:  # retry transient failures
            if attempt == 2:
                raise
            print(f"   retry {url}: {e}", flush=True)
            time.sleep(5)


def card(name, d, rows):
    lines = [f"# {d['title']}", "",
             f"- **Name in loaders:** `{name}`",
             f"- **Source:** {d['source']}",
             f"- **License:** {d['license']}",
             f"- **Cite:** {d['citation']}",
             f"- **Used by:** {d['used_by']}",
             (f"- **Built:** {time.strftime('%Y-%m-%d')} by `{d['built_by']}`{' in ' + d['built_in'] if d.get('built_in') else ''} (a derived subset; see below)"
              if d.get("built_by") else
              f"- **Snapshot:** {time.strftime('%Y-%m-%d')} (files as downloaded, unchanged)"), ""]
    if d.get("about"):
        lines += [d["about"], ""]
    lines += ["| File | Bytes | SHA-256 |", "|---|---|---|"]
    lines += [f"| `{r['file']}` | {r['bytes']} | `{r['sha256']}` |" for r in rows]
    text = "\n".join(lines) + "\n"
    old = Path(__file__).resolve().parent.parent / "datasets" / name / "README.md"
    if old.exists():  # same files (same hashes): keep the old card's date, even if other card text changed
        prev = old.read_text()
        date_line = next((l for l in prev.splitlines() if l.startswith(("- **Snapshot:**", "- **Built:**"))), None)
        new_line = next(l for l in text.splitlines() if l.startswith(("- **Snapshot:**", "- **Built:**")))
        table = lambda t: [l for l in t.splitlines() if l.startswith("| `")]
        if date_line and date_line.split(":**")[0] == new_line.split(":**")[0] and table(prev) == table(text):
            return text.replace(new_line, date_line)
    return text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", nargs="?", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--refresh", action="store_true")
    a = ap.parse_args()
    root = Path(a.repo) / "datasets"
    failures = []
    for name, d in DATASETS.items():
        if a.only and name not in a.only:
            continue
        out = root / name
        out.mkdir(parents=True, exist_ok=True)
        for fname, url in d.get("files", {}).items():  # built datasets have no files to download
            dest = out / fname
            if dest.exists() and not a.refresh:
                continue
            print(f"-> {name}/{fname}", flush=True)
            try:
                download(url, dest)
            except Exception as e:
                failures.append((name, fname, url, str(e)))
                print(f"!! {name}/{fname}: {e}", flush=True)
    # cards and manifest from what is on disk
    manifest = []
    for name, d in DATASETS.items():
        out = root / name
        rows = [{"name": name, "file": p.name, "bytes": p.stat().st_size, "sha256": sha256(p)}
                for p in sorted(out.iterdir()) if p.is_file() and p.name != "README.md"] if out.exists() else []
        if rows:
            (out / "README.md").write_text(card(name, d, rows))
        manifest += rows
    with open(Path(a.repo) / "MANIFEST.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["name", "file", "bytes", "sha256"])
        w.writeheader()
        w.writerows(manifest)
    print(f"{len(manifest)} files in manifest; {len(failures)} failures")
    for fl in failures:
        print("FAILED", *fl)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
