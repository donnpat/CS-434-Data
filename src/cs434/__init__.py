"""Helpers for CS 434 notebooks, labs and autograders.

    import cs434
    cs434.setup()                       # versions vs. course pins, seeds, where we are running
    url = cs434.data_url('wine', 'wine.data')
    cs434.check('A06', '3.5', lambda: {'df_results': df_results})   # activity checkpoint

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

__version__ = "0.2.0"
# RELEASE goes up by one every time the answer keys or the data links change. Each notebook's setup cell
# names the release it needs and prints how to update when the installed helper is older.
RELEASE = 2
__all__ = ["RELEASE", "DATA_BASE", "setup", "seed_everything", "where", "data_url", "load_mnist", "check", "summary", "SEED"]

SEED = 434
DATA_BASE = "https://raw.githubusercontent.com/donnpat/CS-434-Data/winter-2027/datasets/"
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
        print(f"  cs434 helper   release {RELEASE} (version {__version__}), data from {DATA_BASE.split('/')[-3]}")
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


def read_text(url: str, encoding: str = "utf-8") -> str:
    """The text of a file at a URL (or a local path), e.g. a file in the course data repo."""
    with _open(url) as f:
        return f.read().decode(encoding)


def load_bees():
    """The Activity 15 bumblebee photos from the course data repo: X is (4000, 128, 128, 3) uint8 RGB, y is int64
    (species index), species is the list of four species names (alphabetical; y indexes it)."""
    import io
    import numpy as np
    from PIL import Image

    with _open(data_url("bumblebees", "bumblebees-128.npz")) as f:
        d = np.load(io.BytesIO(f.read()))
        jpeg, offsets = d["jpeg"], d["offsets"]
        X = np.stack([np.asarray(Image.open(io.BytesIO(jpeg[a:b].tobytes())).convert("RGB"))
                      for a, b in zip(offsets[:-1], offsets[1:])])
        return X, d["y"].astype(np.int64), [str(s) for s in d["species"]]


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


# ------------------------------------------------------------------------------------------- checkpoints
def _kind(dtype) -> str:
    """A platform-independent name for a column or array type."""
    name = str(dtype)
    if name == "category":
        return "category"
    if name.startswith("datetime"):
        return "datetime"
    return {"i": "int", "u": "int", "f": "float", "b": "bool", "c": "complex", "M": "datetime"}.get(
        getattr(dtype, "kind", "O"), "text")


def _total(v, digits: int):
    """A column total that survives summation order: 6 significant figures, then rounded like any float."""
    if isinstance(v, int):
        return v
    v = float(f"{float(v):.6g}")
    r = round(v, digits)
    return 0.0 if r == 0 else r


def _col_summary(col, digits: int):
    import pandas as pd
    s = pd.Series(col)
    if pd.api.types.is_bool_dtype(s):
        return int(s.sum())
    if pd.api.types.is_numeric_dtype(s):
        t = s.sum()
        return int(t) if pd.api.types.is_integer_dtype(s) else _total(t, digits)
    return sorted(int(n) for n in s.astype(str).value_counts())  # text: how many of each value


def _profile(obj, digits: int):
    """Check a dataframe, series or array by its parts: [(aspect, canonical value, what to show)]."""
    import numpy as np
    import pandas as pd
    if isinstance(obj, pd.DataFrame):
        n, miss = len(obj), int(obj.isna().sum().sum())
        cols = [obj.iloc[:, j] for j in range(obj.shape[1])]
        return [("rows", n, f"{n:,}"),
                ("columns", [str(c) for c in obj.columns], _short([str(c) for c in obj.columns], 90)),
                ("types", [_kind(t) for t in obj.dtypes], None),
                ("missing values", miss, f"{miss:,}"),
                ("first row", _canon(obj.iloc[0].tolist(), digits) if n else None, None),
                ("last row", _canon(obj.iloc[-1].tolist(), digits) if n else None, None),
                ("values", [_col_summary(c, digits) for c in cols], None)]
    if isinstance(obj, pd.Series):
        n, miss = len(obj), int(obj.isna().sum())
        return [("rows", n, f"{n:,}"), ("type", _kind(obj.dtype), _kind(obj.dtype)),
                ("missing values", miss, f"{miss:,}"),
                ("first", _canon(obj.iloc[0], digits) if n else None, None),
                ("last", _canon(obj.iloc[-1], digits) if n else None, None),
                ("values", _col_summary(obj, digits), None)]
    a = np.asarray(obj)
    miss = int(pd.isna(a).sum()) if a.size else 0
    out = [("shape", list(a.shape), str(tuple(a.shape))), ("type", _kind(a.dtype), _kind(a.dtype)),
           ("missing values", miss, f"{miss:,}")]
    if a.ndim >= 1 and len(a):
        out += [("first", _canon(a[0], digits), None), ("last", _canon(a[-1], digits), None)]
    if a.ndim == 2:
        out.append(("values", [_col_summary(a[:, j], digits) for j in range(a.shape[1])], None))
    elif a.ndim == 1:
        out.append(("values", _col_summary(a, digits), None))
    return out


_ASPECTS = ["rows", "shape", "columns", "type", "types", "missing values", "first row", "first", "last row", "last", "values"]
_STRUCTURE = {"rows", "shape", "columns", "type", "types", "missing values"}  # reported first, on their own


def _is_data(v) -> bool:
    try:
        import numpy as np
        import pandas as pd
        return isinstance(v, (pd.DataFrame, pd.Series)) or (isinstance(v, np.ndarray) and v.ndim >= 1)
    except ImportError:
        return False


def _parts(value, digits: int):
    """[(name, aspect, canonical, shown)]. A dict answer is checked name by name; data are checked by aspect."""
    items = value.items() if isinstance(value, dict) else [("answer", value)]
    out = []
    for name, v in items:
        if _is_data(v):
            out += [(str(name), a, c, sh) for a, c, sh in _profile(v, digits)]
        else:
            out.append((str(name), "", _canon(v, digits), _short(v, 80)))
    return out


def _label(name: str, aspect: str) -> str:
    return f"{name}: {aspect}" if aspect else name


def _fail(activity: str, cid: str, msg: str, key: dict | None, hint: str) -> bool:
    _results[(activity, cid)] = False
    print(f"[✗] Checkpoint {cid} not yet" + (f": {msg}" if msg and not msg.startswith("\n") else "." + msg))
    if hint:
        print(f"    Hint: {hint}")
    _gate_notes(activity, cid, key)
    return False


def _gate_notes(activity: str, cid: str, key: dict | None):
    if key and key.get("gate"):
        print("    STOP: the tasks after this one use this data. Fix this checkpoint before you go on.")
    keys = _keys(activity)
    earlier = [c for c, k in keys.items() if k.get("gate") and _order(c) < _order(cid)
               and _results.get((activity, c)) is False]
    if earlier:
        print(f"    Checkpoint {', '.join(earlier)} hasn't passed yet. This one depends on it: fix that first.")


def _order(cid: str):
    return tuple((0, int(x), "") if x.isdigit() else (1, 0, x) for x in cid.split("."))


def check(activity: str, cid: str, value, digits: int | None = None, hint: str = "") -> bool:
    """Check an activity answer against its hashed key and print the result.

        cs434.check('A13', '3.4', lambda: {'score_tol': score_tol, 'score_noreg': score_noreg})
        cs434.check('A01', '1.1', lambda: {'df': df})

    - Pass the answer as a lambda: a variable that doesn't exist yet then gives a message instead of an error.
    - A dict is checked part by part, and the result says which parts are not right yet.
    - A dataframe, series or array is checked by its rows (shape), column names, types, missing values, first
      and last rows, and column totals, so a dropped header, lost rows or a wrong type is named.
    - Hints are stored with the keys and printed only when something is not right yet. A gate checkpoint
      (after loading or cleaning data) says to stop and fix it, and later checkpoints point back to it.

    When the environment variable CS434_MAKE_KEYS names a folder, record the key instead (run on the
    solution notebook by the course's tools)."""
    make = os.environ.get("CS434_MAKE_KEYS")
    key = None if make else _keys(activity).get(cid)
    if callable(value):
        try:
            value = value()
        except NameError as e:
            if make:
                raise
            name = str(e).split("'")[1] if "'" in str(e) else str(e)
            h = (key or {}).get("hint", "")
            return _fail(activity, cid, f"`{name}` doesn't exist yet. Run the tasks above; if one stopped with an "
                         "error, fix that first.", key, hint or (h if isinstance(h, str) else h.get("", "")))
        except Exception as e:
            if make:
                raise
            h = (key or {}).get("hint", "")
            return _fail(activity, cid, f"computing your answer failed ({type(e).__name__}: {e}).", key,
                         hint or (h if isinstance(h, str) else h.get("", "")))
    if make:
        d = _DIGITS if digits is None else digits
        p = Path(make) / f"{activity}.json"
        keys = json.loads(p.read_text()) if p.exists() else {}
        parts = {}
        for name, aspect, canon, shown in _parts(value, d):
            lab = _label(name, aspect)
            parts[lab] = {"hash": _hash(activity, f"{cid}|{lab}", canon)}
            if aspect in ("rows", "shape"):
                parts[lab]["show"] = shown  # the expected size may be shown: it is not an answer
        keys[cid] = {**{k: v for k, v in keys.get(cid, {}).items() if k in ("hint", "gate", "alt")}, "digits": d, "parts": parts}
        p.write_text(json.dumps(keys, indent=1, sort_keys=True, ensure_ascii=False))
        print(f"key recorded: {activity} {cid}")
        return True
    if key is None:
        print(f"[?] {activity} {cid}: no answer key for this checkpoint yet.")
        return False
    d = key["digits"] if digits is None else digits
    mine = {_label(n, a): (n, a, c, sh) for n, a, c, sh in _parts(value, d)}
    bad: dict = {}  # name -> [(aspect, shown, expected)]
    names: list = []
    for lab, k in key["parts"].items():
        n = lab.split(": ")[0] if lab not in mine else mine[lab][0]
        if n not in names:
            names.append(n)
        got = mine.get(lab)
        # "alt": other hashes accepted for a part whose value differs across CPU types (e.g. A09 5.4 religion_f1)
        accepted = {k["hash"], *key.get("alt", {}).get(lab, [])}
        ok = got is not None and any(_hash(activity, f"{cid}|{lab}", c) in accepted for c in _neighbors(got[2], d))
        if not ok:
            aspect = lab[len(n) + 2:] if lab.startswith(n + ": ") else ""
            bad.setdefault(n, []).append((aspect, got[3] if got else None, k.get("show")))
    if not bad:
        _results[(activity, cid)] = True
        print(f"[✓] Checkpoint {cid} passed.")
        return True
    lines = []
    for n, aspects in bad.items():
        shown = []
        structural = [x for x in aspects if x[0] in _STRUCTURE]
        aspects = sorted(structural or aspects, key=lambda x: _ASPECTS.index(x[0]) if x[0] in _ASPECTS else 99)
        for aspect, yours, expected in aspects:
            if aspect in ("rows", "shape") and expected is not None:
                shown.append(f"{aspect} (yours: {yours}, expected: {expected})")
            elif aspect:
                shown.append(aspect)
        if shown:
            lines.append(f"    ✗ {n}: " + ", ".join(shown))
        else:
            yours = aspects[0][1]
            lines.append(f"    ✗ {n}" + (f" (yours: {yours})" if yours is not None else " (missing)"))
    stored = key.get("hint", "")
    if not hint:
        if isinstance(stored, dict):
            hint = " ".join(stored[n] for n in bad if n in stored) or stored.get("", "")
        else:
            hint = stored
    right = len(names) - len(bad)
    msg = f"{right} of {len(names)} right." if len(names) > 1 else ""
    return _fail(activity, cid, msg + "\n" + "\n".join(lines), key, hint)


def _short(value, n: int = 120) -> str:
    s = repr(value)
    return s if len(s) <= n else s[: n - 3] + "..."


def summary(activity: str | None = None) -> dict:
    """Checkpoints passed in this session. An activity is complete when the number passed reaches the number of
    required checkpoints; optional checkpoints (the "If you finish early" exercise) count toward it too.
    Checkpoints on code we provide ("given") don't count either way."""
    keys = _keys(activity) if activity else {}
    items = {k: v for k, v in _results.items()
             if activity is None or (k[0] == activity and not keys.get(k[1], {}).get("given"))}
    passed = sorted((cid for (a, cid), ok in items.items() if ok), key=_order)
    if activity:
        required = sum(1 for k in keys.values() if not k.get("optional") and not k.get("given"))
        optional = sum(1 for k in keys.values() if k.get("optional"))
    else:
        required, optional = len(items), 0
    done = len(passed) >= required
    print(f"{len(passed)} checkpoint{'' if len(passed) == 1 else 's'} passed; {required} needed"
          + (f" (the optional one counts too)" if optional == 1 else f" (the {optional} optional ones count too)" if optional else "") + ".")
    print("[✓] Activity complete." if done else f"    {required - len(passed)} to go.")
    return {"passed": len(passed), "required": required, "optional": optional, "complete": done, "ids": passed}
