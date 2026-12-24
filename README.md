# CS 434 Data

Datasets and a small helper package for **CS 434 Machine Learning and Data Mining** (Oregon State
University-Cascades). Every dataset the course uses lives here, so notebooks never depend on upstream sites.

## Datasets

`datasets/<name>/` holds only the files the course notebooks use, exactly as published upstream (files inside zip
archives are extracted on their own), plus each dataset's documentation file, and a
`README.md` card: source, license, citation, which notebooks use it, and SHA-256 checksums. `MANIFEST.csv`
lists every file with its size and checksum. Load a file by URL:

```python
url = 'https://raw.githubusercontent.com/donnpat/CS-434-Data/winter-2027/datasets/wine/wine.data'
df = pd.read_csv(url, header=None)
```

Please cite the original creators (see each card) if you use a dataset outside the course.

## The `cs434` package

```python
!pip install -q git+https://github.com/donnpat/CS-434-Data@winter-2027
import cs434
cs434.setup()                                  # versions vs. the course pins, seeds
cs434.check('A06', '3.5', lambda: df_results.shape)   # activity checkpoint
```

- `setup()` prints where the notebook runs (Colab, local, Gradescope) and package versions, flags versions that
  differ from the course pins (`src/cs434/pins.json`, matched to Colab's current image), and seeds Python, NumPy
  and PyTorch.
- `check(activity, checkpoint, answer)` compares an answer with a hashed key (floats to 3 decimals by default).
  Pass the answer as a `lambda` so a variable that doesn't exist yet gives a message instead of an error.
  Hints are stored with the keys and printed only when an answer is not right yet. `cs434.summary('A05')` reports how many checkpoints passed and how many are needed: an activity is complete when the number passed reaches the number of required checkpoints, and the optional ones (the "If you finish early" exercise) count toward it.
- `data_url(name, file)` gives a file's URL, or a local path when `CS434_DATA_DIR` is set.

## Working on your own computer

Colab has everything already. For VS Code (or any local Jupyter), use Python 3.13 and a virtual environment:

```
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r https://raw.githubusercontent.com/donnpat/CS-434-Data/winter-2027/requirements.txt
```

`requirements.txt` pins the versions Colab has and installs PyTorch's CPU build.

## Maintainers

- `tools/sources.py` lists upstream sources; `tools/fetch.py` snapshots them and rebuilds the cards and manifest.
- Answer keys (`src/cs434/keys/`) are generated from the solution notebooks by the course repo's tools.
