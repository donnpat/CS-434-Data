"""Build datasets/hot100-mood/: song mood descriptions and valence ratings for Activities 17-18 (transformers).

Source: LLM-Hot100-VA 32k (Soundbendor/llm-hot100-va, CC BY-NC 4.0), the lab's GPT-4o-mini emotion labels for
31,606 Billboard Hot 100 songs. For each song we keep the model's one-paragraph mood description ("paragraph"
method) and its separate direct valence and arousal ratings ("direct" method, a different prompt; 0-1 in steps
of 0.1). The task: read the description, predict the direct valence. A random sample of 8,000 songs (seed 434),
so transformers run on a CPU. No lyrics: the descriptions are the model's own words.
"""
import gzip
import json
from pathlib import Path

import numpy as np
import pandas as pd

SRC = Path("/nfs/guille/eecs_research/soundbendor/donnellp/claude/data/brickner-hot100/llm-hot100-va/data")
OUT = Path(__file__).resolve().parent.parent / "datasets" / "hot100-mood"
N = 8000

songs = pd.read_csv(SRC / "songs.csv")
songs = songs[songs.case_duplicate_of.isna()]
lab = pd.read_csv(SRC / "gpt_labels.csv")
direct = lab[lab.method == "direct"][["uid", "valence", "arousal"]].dropna()
text = pd.DataFrame([{"uid": r["uid"], "description": r.get("paragraph")} for r in map(json.loads, gzip.open(SRC / "gpt_text.jsonl.gz", "rt"))])
df = songs.merge(direct, on="uid").merge(text, on="uid").dropna(subset=["description"])
df = df[df.description.str.len() > 100]
df["year"] = df.first_week.str[:4].astype(int)
print(len(df), "songs with a description and a direct rating")
df = df.sample(N, random_state=434).sort_values("uid", key=lambda s: s.str.split(":").str[1].astype(int))
df = df[["uid", "title", "artist", "year", "peak", "weeks_on_chart", "valence", "arousal", "description"]]
OUT.mkdir(parents=True, exist_ok=True)
df.to_csv(OUT / "hot100-mood.csv", index=False)
print(df.shape, (OUT / "hot100-mood.csv").stat().st_size, "bytes")
print(df.valence.value_counts().sort_index())
print(df.description.str.split().str.len().describe())
