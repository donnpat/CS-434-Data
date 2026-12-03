"""Helpers for CS 434 notebooks, labs and autograders.

    import cs434
    cs434.setup()                       # versions vs. course pins, seeds, where we are running
    url = cs434.data_url('wine', 'wine.data')
    cs434.check('A07', '3.2', lambda: df_results.shape)   # activity checkpoint

Works the same in Colab, VS Code (local Jupyter) and Gradescope. Standard library only; numpy, pandas and
torch are used when present.
"""
from __future__ import annotations

import hashlib
import importlib
import json
import os
import platform
import random
import sys
from importlib import resources
from pathlib import Path

__version__ = "0.1.0"
__all__ = ["setup", "seed_everything", "where", "data_url", "load_mnist", "check", "summary", "SEED"]

SEED = 434
DATA_BASE = "https://raw.githubusercontent.com/donnpat/CS-434-Data/main/datasets/"
_DIST = {"scikit-learn": "sklearn"}  # distribution name -> import name, where they differ


# ---------------------------------------------------------------- environment

def where() -> str:
    """'colab', 'gradescope' or 'local'."""
    if "google.colab" in sys.modules or os.environ.get("COLAB_RELEASE_TAG"):
        return "colab"
    if Path("/autograder").exists():
        return "gradescope"
    return "local"


def _pins() -> dict:
    return json.loads(resources.files("cs434").joinpath("pins.json").read_text())


def _installed(dist: str):
    try:
        from importlib.metadata import version
        return version(dist)
    except Exception:
        return None


def seed_everything(seed: int = SEED, deterministic: bool = True) -> None:
    """Seed Python, NumPy and PyTorch (if installed); make PyTorch deterministic on CPU."""
    os.environ["PYTHONHASHSEED"] = str(seed)
    random.seed(seed)
    try:
        import numpy as np
        np.random.seed(seed)
    except ImportError:
        pass
    if "torch" in sys.modules or _installed("torch"):
        try:
            import torch
            torch.manual_seed(seed)
            if deterministic:
                torch.use_deterministic_algorithms(True, warn_only=True)
        except ImportError:
            pass


def setup(seed: int = SEED, packages=None, quiet: bool = False) -> dict:
    """Print where we run and the versions of the course packages (marking ones that differ from the
    course pins), then seed everything. Returns {package: (installed, pinned)}."""
    pins = _pins()
    names = packages or [p for p in pins["packages"] if _installed(p)]
    report = {p: (_installed(p), pins["packages"].get(p)) for p in names}
    if not quiet:
        print(f"CS 434 setup: {where()}, Python {platform.python_version()} (course: {pins['python']}), seed {seed}")
        for p, (have, want) in report.items():
            mark = "" if want is None or (have or "").split("+")[0] == want else f"   <- course uses {want}"
            print(f"  {p:14} {have or 'not installed'}{mark}")
        if any(h and w and h.split("+")[0] != w for h, w in report.values()):
            print("  Versions differ from the course pins: results may differ slightly from the answer keys.")
    seed_everything(seed)
    return report


# ---------------------------------------------------------------- data

def data_url(name: str, file: str) -> str:
    """URL (or local path, if CS434_DATA_DIR is set) of a file in the course data repo."""
    local = os.environ.get("CS434_DATA_DIR")
    if local:
        return str(Path(local) / name / file)
    return DATA_BASE + f"{name}/{file}".replace(" ", "%20")


def _open(url_or_path: str):
    if url_or_path.startswith(("http://", "https://")):
        import urllib.request
        return urllib.request.urlopen(url_or_path, timeout=120)
    return open(url_or_path, "rb")


def load_mnist():
    """MNIST from the course data repo as NumPy arrays, like fetch_openml('mnist_784', return_X_y=True):
    X is (70000, 784) float64 in 0..255 (60,000 training images, then 10,000 test images), y is int64."""
    import gzip
    import io
    import numpy as np

    def read(file, offset):
        with _open(data_url("mnist", file)) as f:
            raw = gzip.GzipFile(fileobj=io.BytesIO(f.read())).read()
        return np.frombuffer(raw, dtype=np.uint8, offset=offset)

    X = np.concatenate([read("train-images-idx3-ubyte.gz", 16), read("t10k-images-idx3-ubyte.gz", 16)])
    y = np.concatenate([read("train-labels-idx1-ubyte.gz", 8), read("t10k-labels-idx1-ubyte.gz", 8)])
    return X.reshape(-1, 784).astype(np.float64), y.astype(np.int64)


# ---------------------------------------------------------------- checkpoints

_results: dict = {}
_DIGITS = 3


def _canon(value, digits: int):
    """A canonical, JSON-able form of an answer: floats rounded, arrays/frames as nested lists."""
    try:
        import numpy as np
        if isinstance(value, np.generic):
            value = value.item()
        elif isinstance(value, np.ndarray):
            value = value.tolist()
    except ImportError:
        pass
    try:
        import pandas as pd
        if isinstance(value, (pd.Series, pd.Index)):
            value = value.tolist()
        elif isinstance(value, pd.DataFrame):
            value = value.values.tolist()
    except ImportError:
        pass
    if isinstance(value, bool) or value is None:
        return value
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        r = round(value, digits)
        return 0.0 if r == 0 else r  # no -0.0
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, (set, frozenset)):
        return sorted((_canon(v, digits) for v in value), key=repr)
    if isinstance(value, dict):
        return {str(k): _canon(v, digits) for k, v in sorted(value.items(), key=lambda kv: str(kv[0]))}
    if isinstance(value, (list, tuple)):
        return [_canon(v, digits) for v in value]
    return repr(value)


def _hash(activity: str, cid: str, canon) -> str:
    payload = json.dumps([activity, cid, canon], sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode()).hexdigest()[:24]


def _neighbors(canon, digits: int):
    """The rounded value plus one step either side, so tiny cross-platform differences still match."""
    yield canon
    if isinstance(canon, float):
        step = 10 ** -digits
        for v in (canon - step, canon + step):
            yield round(v, digits)


def _keys(activity: str) -> dict:
    keydir = os.environ.get("CS434_KEYS_DIR")
    if keydir:
        p = Path(keydir) / f"{activity}.json"
        return json.loads(p.read_text()) if p.exists() else {}
    try:
        return json.loads(resources.files("cs434").joinpath(f"keys/{activity}.json").read_text())
    except (FileNotFoundError, OSError):
        return {}


def check(activity: str, cid: str, value, digits: int | None = None, hint: str = "") -> bool:
    """Check an activity answer against its hashed key and print the result.

    Pass the answer as a lambda (check('A01', '1.5', lambda: len(df))): a variable that doesn't exist yet then
    gives a message instead of an error. Hints are stored with the keys and printed only when an answer is not
    right yet (a `hint` argument overrides the stored one).

    When the environment variable CS434_MAKE_KEYS names a folder, record the key instead (run on the
    solution notebook by the course's tools)."""
    make = os.environ.get("CS434_MAKE_KEYS")
    key = None if make else _keys(activity).get(cid)
    hint = hint or (key or {}).get("hint", "")
    tip = f"\n    Hint: {hint}" if hint else ""
    if callable(value):
        try:
            value = value()
        except NameError as e:
            if make:
                raise
            name = str(e).split("'")[1] if "'" in str(e) else str(e)
            print(f"[✗] Checkpoint {cid} not yet: `{name}` doesn't exist yet. Run the tasks above first.")
            _results[(activity, cid)] = False
            return False
        except Exception as e:
            if make:
                raise
            print(f"[✗] Checkpoint {cid} not yet: computing your answer failed ({type(e).__name__}: {e}).{tip}")
            _results[(activity, cid)] = False
            return False
    if make:
        digits = _DIGITS if digits is None else digits
        p = Path(make) / f"{activity}.json"
        keys = json.loads(p.read_text()) if p.exists() else {}
        keys[cid] = {**keys.get(cid, {}), "digits": digits, "hash": _hash(activity, cid, _canon(value, digits))}
        p.write_text(json.dumps(keys, indent=1, sort_keys=True, ensure_ascii=False))
        print(f"key recorded: {activity} {cid}")
        return True
    if key is None:
        print(f"[?] {activity} {cid}: no answer key for this checkpoint yet.")
        return False
    d = key["digits"] if digits is None else digits
    ok = any(_hash(activity, cid, c) == key["hash"] for c in _neighbors(_canon(value, d), d))
    _results[(activity, cid)] = ok
    if ok:
        print(f"[✓] Checkpoint {cid} passed.")
    else:
        print(f"[✗] Checkpoint {cid} not yet. Your answer: {_short(value)}{tip}")
    return ok


def _short(value, n: int = 120) -> str:
    s = repr(value)
    return s if len(s) <= n else s[: n - 3] + "..."


def summary(activity: str | None = None) -> dict:
    """Checkpoints passed in this session: {'passed': n, 'total': m, 'ids': [...]}."""
    items = {k: v for k, v in _results.items() if activity is None or k[0] == activity}
    passed = sorted(cid for (a, cid), ok in items.items() if ok)
    total = len(_keys(activity)) if activity else len(items)
    print(f"{len(passed)} of {total} checkpoints passed.")
    return {"passed": len(passed), "total": total, "ids": passed}
