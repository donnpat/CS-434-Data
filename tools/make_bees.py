"""Build datasets/bumblebees/: a CPU-sized bumblebee photo set for Activity 15 (CNNs).

Source: the lab's iNaturalist US Bombus harvest (soundbendor/datasets/images/iNaturalist-Bombus-US, 2026-12-01).
Rules: research-grade, not captive, identified to species; the first photo of each observation (one photo per
observation, so no near-duplicates leak across splits); CC0, CC BY, CC BY-SA, CC BY-NC or CC BY-NC-SA only (no ND
licenses, because resizing makes a derivative). Each photo is center-cropped to a square, resized to 128 x 128 and
stored as JPEG bytes (quality 90), all in one npz: `jpeg` (the bytes, concatenated) and `offsets` (n + 1 positions).
Species (v2, 2026-12-03): four with clearly different color patterns. Six look-alike species at 64 px were too hard
for a CPU activity (pretrained features 0.26-0.41 accuracy); these four reach about 0.5 with pretrained features.
Usage: python -I tools/make_bees.py [--per-species N]
"""
import argparse
import csv
import io
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image

SRC = Path("/nfs/guille/eecs_research/soundbendor/datasets/images/iNaturalist-Bombus-US")
OUT = Path(__file__).resolve().parent.parent / "datasets" / "bumblebees"
OK = {"cc0", "cc-by", "cc-by-sa", "cc-by-nc", "cc-by-nc-sa"}
SIZE = 128
SPECIES = ["Bombus fervidus", "Bombus impatiens", "Bombus melanopygus", "Bombus ternarius"]

ap = argparse.ArgumentParser()
ap.add_argument("--per-species", type=int, default=1000)
args = ap.parse_args()

obs = pd.read_csv(SRC / "metadata/observations.csv", usecols=["obs_id", "taxon_name", "taxon_rank", "common_name",
                                                               "quality_grade", "captive", "observed_on"])
obs = obs[(obs.taxon_rank == "species") & (obs.quality_grade == "research") & (~obs.captive.astype(bool))]
photos = pd.read_csv(SRC / "metadata/photos.csv", usecols=["photo_id", "obs_id", "position", "license_code", "attribution", "url"])
photos = photos[(photos.position == 0) & photos.license_code.isin(OK)]
files = pd.read_csv(SRC / "metadata/photo_files.csv")
print(files.columns.tolist())
df = obs.merge(photos, on="obs_id")
top = df.taxon_name.value_counts()[SPECIES]
print(top)
rng = np.random.default_rng(434)
picked = []
for name in top.index:
    d = df[df.taxon_name == name]
    picked.append(d.iloc[rng.permutation(len(d))[: int(args.per_species * 1.1)]])  # spares for unreadable files
df = pd.concat(picked)
path_col = [c for c in files.columns if "path" in c or "file" in c][0]
df = df.merge(files[["photo_id", path_col]], on="photo_id")

species = sorted(top.index)
X, y, rows = [], [], []
for name in species:
    n = 0
    for r in df[df.taxon_name == name].itertuples():
        if n == args.per_species:
            break
        try:
            im = Image.open(SRC / getattr(r, path_col)).convert("RGB")
        except Exception as e:
            print("skip", r.photo_id, e)
            continue
        w, h = im.size
        s = min(w, h)
        im = im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s)).resize((SIZE, SIZE), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, format="JPEG", quality=90)
        X.append(np.frombuffer(buf.getvalue(), dtype=np.uint8))
        y.append(species.index(name))
        rows.append(dict(index=len(rows), species=name, common_name=r.common_name, photo_id=r.photo_id,
                         observation=f"https://www.inaturalist.org/observations/{r.obs_id}", observed_on=r.observed_on,
                         license=r.license_code, attribution=r.attribution))
        n += 1
    assert n == args.per_species, (name, n)
OUT.mkdir(parents=True, exist_ok=True)
offsets = np.concatenate([[0], np.cumsum([len(b) for b in X])]).astype(np.int64)
np.savez(OUT / "bumblebees-128.npz", jpeg=np.concatenate(X), offsets=offsets, y=np.array(y, dtype=np.int64),
         species=np.array(species))
pd.DataFrame(rows).to_csv(OUT / "photos.csv", index=False, quoting=csv.QUOTE_MINIMAL)
print("saved", len(X), "photos,", (OUT / "bumblebees-128.npz").stat().st_size, "bytes")
print(pd.DataFrame(rows).groupby(["species", "common_name"]).size())
print(pd.DataFrame(rows).license.value_counts())
