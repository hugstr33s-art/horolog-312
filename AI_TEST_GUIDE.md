# Horolog 312 AI Test Pack

This guide is the shortest reliable route from downloading the AI Test Pack to a checked result. It also calls out compatibility and resource limits up front so an agent can decide whether its environment can run the package before spending its download budget.

## 1. Check the environment first

The bundled Standard Edition runtime supports only:

| Operating system | Required interpreter |
|---|---|
| Linux x86-64 | 64-bit CPython 3.11 |
| Windows x64 | 64-bit CPython 3.12 |

Linux CPython 3.12/3.13, Windows CPython 3.13, macOS, ARM64, PyPy, and 32-bit Python are not supported by these binaries. `run.py` checks this before starting. If the environment has only an unsupported interpreter, do not download dependencies expecting a Python version switch to make the native runtime compatible.

The AI Test Pack is about 25.5 MB compressed and 38.8 MB expanded. It includes the two platform runtime archives and selected developer-kit files, but **not** NumPy/SciPy wheels. A clean Linux install downloaded about 54 MB of pinned wheels in our test; Windows wheel sizes differ. Plan for both the ZIP and dependency downloads, or prepare a wheelhouse on a connected machine first.

## 2. Verify the extracted package

Extract the ZIP, change to its `Horolog-312-AI-Test-Pack` directory, and run:

```sh
python verify_ai_pack.py
```

This checks every packaged file listed in `AI_TEST_PACK_SHA256.txt` and works on supported Windows and Linux Python versions without third-party packages. It detects damaged or missing files; because the manifest is inside the ZIP, it does not by itself authenticate who published the archive. For that, compare the SHA-256 digest shown for the release asset on GitHub.

## 3. Set up dependencies

Use the platform's supported interpreter and create a virtual environment.

**Linux x86-64**

```sh
python3.11 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

**Windows x64 · Command Prompt**

```bat
py -3.12 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```

In PowerShell, activate with `.\.venv\Scripts\Activate.ps1`, or run `.\.venv\Scripts\python.exe` instead of `python`.

**Offline installation:** on a connected machine with the same target OS and architecture, download the pinned wheels:

```sh
python -m pip download --only-binary=:all: -r requirements.txt --dest wheelhouse
```

Transfer both the ZIP and `wheelhouse/`. On the offline target, create the supported virtual environment and install without an index:

```sh
python -m pip install --no-index --find-links=wheelhouse -r requirements.txt
```

Prepare Linux wheels on supported Linux x86-64 for CPython 3.11, and Windows wheels on Windows x64 for CPython 3.12. Do not mix the two wheelhouses.

## 4. Run the preflight

```sh
python run.py verify
python run.py smoke
python run.py native
```

Expected results:

| Command | Expected result |
|---|---|
| `verify` | Reports the selected runtime's matching SHA-256 digest |
| `smoke` | `PASS`, 24 primaries, 288 watchers, 312 eyes |
| `native` | `PASS`, two fresh windows and numerical consistency checks |

The package runs offline after dependencies are installed. Run from a writable directory; the launcher extracts native libraries into a temporary directory.

## 5. Try a known input

The full example first creates six primary frames, then runs the five-frame watcher exercise. Use new output directory names for each attempt.

```sh
python run.py demo --out primary --workers 1
python run.py view --input primary/joint
python run.py watch --input primary --steps 5 --out watchers --workers 1 --no-view
python run.py read --input watchers/analysis
```

`--no-view` avoids generating the large HTML viewer. `read` emits JSON Lines that an AI process can parse. The supplied example contains a polarity reversal; see `USER_MANUAL.md` for the expected interpretation and the limits of that control.

**Resource planning:** in our isolated Linux test, the full five-frame watcher pass completed with 1 GiB RAM, one CPU, and a 512 MiB temporary workspace; it took about 12 minutes. The same run failed for lack of scratch space after 156 of 288 watchers with a 256 MiB workspace. These are measurements from one environment, not universal minimums. Reserve at least 1 GiB of writable scratch space for a full run, and use fewer workers when CPU or memory is constrained. Partial output is not a completed run.

## 6. Try supplied data or your own

For the Standard Edition, `live` accepts an NPZ with `home` and `live` arrays shaped `(windows, 25, samples, channels)`. Use at least 128 samples per window, two channels, finite varying values, and aligned sample times. The 25th trace is the shared reference. See the input example and interpretation notes in `USER_MANUAL.md`.

```sh
python run.py live --input trial.npz --out trial-primary --workers 1
python run.py view --input trial-primary/joint
```

`run.py --help` and `run.py live --help` list the available commands and options. A valid input completing `live` proves the supplied runtime processed that input; it does not establish a physical explanation for its readings.

## What this pack does and does not provide

- The root `run.py` interface runs the fixed Standard Edition topology (24 primary traces and 288 watchers). It is not a generic API for creating or resizing arbitrary instrument armies.
- The developer direct-reader interface is separate from the root CLI and does not require MCP. Historical run recordings are intentionally omitted from this compact ZIP; create a recording before querying it. Default capture is compact; `--raw` adds about 1.67 GB per post-calibration frame.
- The included God's Eye Research 2 build has an `Ensemble` API for exactly 1, 4, or 12 synchronized seven-seat sources. It is a distinct research build, not an arbitrary-size army of full Standard Edition instruments.
- The root runtime is compiled. This pack does not include source that would let an agent rebuild its native runtime for Python 3.13.
- The root CLI can revisit saved output with `view`, `inspect`, `replay`, and `read`; the developer reader adds persistent JSON Lines queries, and the God's Eye `Ensemble` object keeps sequential state in process. See the [AI Exploration Guide](AI_EXPLORATION_GUIDE.md) for examples and the exact boundary of each route.

For Standard Edition commands, array layouts, output fields, and troubleshooting, see `USER_MANUAL.md` and `REPOSITORY_MAP.md`. Keep synthetic test data in prompts and reports; do not share private measurements or outputs without checking them first.
