# Horolog 312 · User manual

> **STOP: READ THE USER AND TECHNICAL MANUALS COMPLETELY. THIS MATHEMATICAL MACHINE IS PRECISE: YOU MAY BE WRONG BEFORE IT IS WRONG.** Read this manual completely before reporting a problem or claiming that the instrument or native runtime is broken. Also read [README.md](README.md) and [REPOSITORY_MAP.md](REPOSITORY_MAP.md), run every preflight check, and distinguish a known-input control from an unrelated measurement.

## Complete Final Release

**A first experiment** · Follow a controlled change from a primary observation into the full field. The supplied demonstration includes a polarity inversion. It gives you a way to check what a reading means before interpreting unfamiliar data.

### 1 · Prepare a local folder

Extract the package into a writable directory. Keep `run.py` and `runtime/` together. Both operating systems are included. If you transfer files individually, the matching `runtime/windows.bin` or `runtime/linux.bin` is sufficient. Use a temporary directory that allows native libraries to load.

**Windows x64 · Command Prompt**

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

In PowerShell use `.\.venv\Scripts\Activate.ps1` for activation, or use `.\.venv\Scripts\python.exe` in place of `python` throughout.

**Linux x86-64 · Debian 12**

```sh
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

An existing CPython 3.11 environment with NumPy 2.1.3 and SciPy 1.15.2 also works on Linux. The Windows distribution uses CPython 3.12, NumPy 2.5.5 and SciPy 1.18.1.

### 2 · Check the application

```sh
python run.py verify
python run.py smoke
python run.py native
```

| Check | Expected result |
|---|---|
| `verify` | A matching SHA-256 digest for the selected runtime |
| `smoke` | PASS with 312 eyes, 60 contacts and 6,912 transfer paths |
| `native` | PASS with two fresh windows and numerical consistency checks |

A successful check establishes that the supplied controls ran correctly. Validate the meanings of readings separately for each application.

### 3 · Record the example

Use fresh output directories. The first command creates six primary frames. The second reads their joint view. The third uses the first five frames for a full-group exercise. Allow several minutes for the 288 additional observations. The final command verifies and prints the signed intervals.

```sh
python run.py demo --out primary --workers 2
python run.py view --input primary/joint
python run.py watch --input primary --steps 5 --out watchers --workers 2
python run.py read --input watchers/analysis
```

Open `watchers/analysis/Horolog-312.html` in a local browser. The primary views are in `primary/joint/`. The viewer reads saved data offline. Generated viewers can exceed 10 MB. The five-frame group viewer was 27,337,066 bytes on the Windows test machine. For a small transfer, share the numerical summary or readback output only after checking that it is appropriate to share. Use `--no-view` with `watch` on a headless machine to skip the HTML export. Generate the analysis and viewer again with `python run.py inspect --input watchers --out second-look`. That command reads existing evidence without starting another capture.

The two initial frames calibrate the watchers. Frames 2, 3 and 4 supply three ordinary readings and two signed comparisons ending at 3 and 4. For the full demo use `--steps 6` with another output directory. The initial watcher history includes a reversed starting sweep. Keep that in mind when comparing the first and later intervals.

### 4 · Find and interpret the change

The demo reverses the sign of every input sample at primary frame 3 relative to frame 2. Examine the comparison ending at 3, then compare it with the following interval.

1. Open `watchers/analysis/all_eyes.json`. For the first interval, compare `primary.present`, `watchers.present` and `positions.present`. Read the maximum and RMS residuals and their `minimum_ties`. The primary and watcher summaries describe different inputs. In the five-frame exercise, the primary group reports 168 inverted seats at frame 3 and its RMS minimum is `polarity`. The watcher and whole-group RMS minima both say `repeat`. The two readings apply to different parts of the field. For this known input, using just the pooled result would miss the inversion.
2. Read the JSON lines from `read`. Each gives the source endpoint, primary, watcher if present, seat, channel and largest present magnitude. A null watcher identifies the primary. A peak identifies the strongest response, which can be away from the physical input that changed.
3. Inspect `inverse`, `opposite_gap` and `surface_gap`. These numbers check how closely the saved field reproduces the readings. Keep small residuals, exact zeros and tied candidates distinct. A close reconstruction cannot identify a physical cause on its own.
4. Compare the full surfaces and their opposites. A single view can hide motion elsewhere. Treat “projected” as an internal comparison position. Measure forecasting performance against withheld observations before making a predictive claim.

**Try a second control.** Replace the inversion with an exact repeat in your own input and compare the same endpoints. Keep all other rows, sample spacing, Home data and channel order fixed for this comparison.

### 5 · Supply measurements

Save a NumPy NPZ with `home` and `live` arrays. Both have shape `(windows, 25, samples, channels)`. The 24 primary traces occupy columns 0–23. Column 24 is the shared reference trace. Each trace must cover the same sample times. Keep a consistent assignment and document the units. Use one or more representative Home windows, at least 128 samples per window, and at least two channels. Use finite, varying real data. Investigate gaps and flat channels before analysis.

Here is a reproducible example to save as `prepare.py`. Substitute your own aligned arrays after checking the example.

```python
import numpy as np
rng = np.random.default_rng(1618)
x = rng.normal(size=(7, 25, 128, 2))
home = x[:2]
live = np.stack([x[2], x[3], x[4], -x[4], x[5]])
with open("trial.npz", "xb") as f:
    np.savez(f, home=home, live=live)
```

```sh
python prepare.py
python run.py live --input trial.npz --out trial-primary --workers 2
python run.py watch --input trial-primary --steps 5 --out trial-watch --workers 2 --no-view
python run.py read --input trial-watch/analysis
```

Use `python run.py live --help` for options. Match `--steps` to the available frames. Use a new output name for every attempt. To replay primary evidence alone, run `python run.py replay --input primary --out primary-replay`.

### 6 · Read the numerical files

| File in `watchers/analysis/` | What it contains |
|---|---|
| `summary.json` | Recording and consistency information |
| `observations.npz` | Ordinary departures, signed channels and endpoint labels |
| `collective.npz` | Full surfaces, opposite values and reconstruction terms |
| `all_eyes.json` | Comparisons by primary, watcher and whole group |

```python
import numpy as np
with np.load("watchers/analysis/observations.npz", allow_pickle=False) as z:
    print(z["signed_ends"])
    values = z["signed_channels"]
    print(values.shape)
    print(values[0, 0, 1, :, 1])
```

The axes are comparison, eye, seat, channel and position. Eyes 0–23 are primaries. The next 288 are grouped by primary, twelve watchers at a time. Seat order is Core, +X, -X, +Y, -Y, +Z, -Z. Signed channels are PAC difference, PAC sum, other difference and other sum. Positions are past, present and projected. Terminal primary and watcher labels start at 1. Python array indices start at 0. Numerical data cover 282 surface directions and their opposites.

### Troubleshooting

- **Unexpected runtime or digest.** Check `python -c "import sys,platform; print(sys.version,platform.machine())"`. Extract the matching runtime again from the release.
- **Low disk space.** Start with default recording options. `watch --raw` saves additional native matrices, over 5 GB for the five-frame exercise. Even the standard workflow needs local scratch space. Use fewer workers on a memory-constrained system.
- **Incomplete run.** Preserve the partial files for diagnosis. Check the last completed frame and retry the same sequence with a fresh name. A directory alone is insufficient evidence of completion.
- **Unexpected measurement.** Compare adjacent frames and the opposite surface, then check the raw input and a known control. Keep the command, versions and endpoint labels. Use synthetic examples when reporting a problem publicly.

This is a research instrument. Validate conclusions independently before relying on them for decisions.

[Overview](README.md) · [Citation](CITATION.cff)
