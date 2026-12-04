# New York Philharmonic concert programs (Lab 1)

- **Name in loaders:** `nyphil-programs`
- **Source:** New York Philharmonic Performance History, https://github.com/nyphilarchive/PerformanceHistory (commit c3d7132, downloaded 2026-11-25)
- **License:** CC0 1.0 (public domain dedication, New York Philharmonic Leon Levy Digital Archives)
- **Cite:** New York Philharmonic Leon Levy Digital Archives. Performance History [Dataset]. https://github.com/nyphilarchive/PerformanceHistory
- **Used by:** Lab 1
- **Built:** 2026-12-03 by `lab/lab1/make_data.py` in the course repo (a derived subset; see below)

`lab1-train.json.gz`: 12,000 of the 15,083 programs, chosen at random (seed 434), exactly as published (the upstream `{"programs": [...]}` layout, in upstream order). `lab1-messy-sample.json`: 300 of those programs with text and times deliberately roughed up (letter case, extra spaces, other time formats, a few missing times and conductors) and with program ids, seasons and dates removed; `train_index` gives each one's position in the training file. Another 3,000 programs, roughed up the same way, are kept back for grading and are not in this repo.

| File | Bytes | SHA-256 |
|---|---|---|
| `lab1-messy-sample.json` | 442428 | `6d9706ef6e1bad40db41a7ccdbaffbe616c7b2152cdb46bcb75ffa01bdd2f08a` |
| `lab1-train.json.gz` | 2526588 | `28614c9b3e7e061fe017797a2ecb428b6ef1b228cc2f69a7b0e6205e4792f752` |
