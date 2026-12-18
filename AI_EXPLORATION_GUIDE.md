# AI exploration guide

This pack contains three distinct ways to work without MCP. Choose one deliberately; their inputs and mathematical scope are not interchangeable.

| Route | What it is for | Scale |
|---|---|---|
| Root `run.py` | Standard Edition capture, view, watch, replay, and read | Fixed 24 primaries + 288 watchers |
| `developer_kit/direct_reader.py` | Create a saved Standard Edition run, then query it from Python, CLI, or a persistent JSON Lines process | One fixed 312-eye recording per run |
| God's Eye Research 2 | Explore temporal windows or coordinate separate seven-seat sources into one coupled assembly | Exactly 1, 4, or 12 sources |

All three use the packaged compiled engines and therefore require the supported Python versions in `AI_TEST_GUIDE.md`. The root `run.py` runtime is not rebuilt by switching to Python 3.13.

## 1. Direct queries and repeatable sessions

The compact pack omits old developer-reader recordings. Create a fresh local run before querying it. This example uses four source frames, the minimum accepted by the direct reader; it keeps the default compact recording and does not request raw watcher matrices.

From the AI pack root:

```sh
python developer_kit/direct_reader.py help
python developer_kit/direct_reader.py capture ai_demo --demo --steps 4 --workers 1
python developer_kit/direct_reader.py runs
python developer_kit/direct_reader.py stream run=ai_demo mode=ordinary limit=2
python developer_kit/direct_reader.py compare run=ai_demo mode=ordinary before=2 after=3
python developer_kit/direct_reader.py stream run=ai_demo mode=signed
python developer_kit/direct_reader.py trace run=ai_demo step=3 native=false limit=2
python developer_kit/direct_reader.py core run=ai_demo step=3 primary=1 watcher=1 seat=Core channel=signed_pac_plus limit=2
python developer_kit/direct_reader.py probe run=ai_demo step=3 primary=9 watcher=3 seat=+Z channel=signed_pac_plus delta=0.1
```

In this four-frame example, ordinary endpoints are 2 and 3, while the only signed endpoint is 3. That's why the `compare` command specifies `mode=ordinary`. Use five frames when you want to compare signed endpoints 3 and 4. `trace` decomposes one saved surface value; `core` can replay only the requested watcher to inspect its native matrices; `probe` changes one recorded signed magnitude in memory and reports the resulting shell change without changing the saved run or rerunning the upstream clocks.

For repeated in-process calls:

```python
import sys
sys.path.insert(0, "developer_kit")
from direct_reader import call

timeline = call("stream", run="ai_demo", mode="ordinary", limit=2)
comparison = call("compare", run="ai_demo", mode="ordinary", before=2, after=3)
print(timeline["windows"][0]["step"], comparison["changes"])
```

Or keep one JSON Lines process open:

```sh
python developer_kit/direct_reader.py jsonl
```

Send one request per line and read one response per line:

```json
{"tool":"runs"}
{"tool":"stream","arguments":{"run":"ai_demo","mode":"ordinary","limit":2}}
{"tool":"compare","arguments":{"run":"ai_demo","mode":"ordinary","before":2,"after":3}}
{"tool":"probe","arguments":{"run":"ai_demo","step":3,"primary":9,"watcher":3,"seat":"+Z","channel":"signed_pac_plus","delta":0.1}}
```

The JSON Lines process is a persistent query session over saved recordings; it does not keep a mutable simulation timeline. Use a new run name and output directory for a separate capture. Default direct-reader capture is compact. `--raw` adds about 1.67 GB per post-calibration frame; leave it off unless repeated native-matrix inspection requires it. A four-frame compact capture took about 10 minutes on one CPU in our constrained Linux test; timings depend on the host. See `developer_kit/README.md` and `developer_kit/START HERE - Linux.md` for the detailed query model and raw-storage notes.

## 2. Explore time in God's Eye Research 2

This is a separate seven-seat research build, not the root Standard Edition. Its `--temporal` option records full-window, earlier-half, and later-half temporal summaries for each seat. Start with the small bundled example:

```sh
cd developer_kit/research_builds/Horolog-R3/gods_eye
python run.py smoke
python run.py live --limit 2 --temporal --out temporal-example
```

The smoke check should end with `status: PASS`. The live command processes two windows without exporting a viewer. Add `--view` only when a browser artifact is useful. Read `temporal-example/windows.jsonl` and `field_summary.json`; `MANUAL.md` documents the temporal fields and labels. A projection is an internal comparison position, not a forecast.

## 3. Coordinate and scale independent sources

The God's Eye Research 2 ensemble accepts exactly 1, 4, or 12 independent seven-seat sources. Each source has its own Home calibration and history; the per-source observations feed one coupled assembly. It processes sources sequentially on CPU. This is not an arbitrary-size army API and does not mean twelve independent full 312-eye Horolog machines.

Start with the same small synthetic input shape used by the package's ensemble manual, but omit `--raw` and `--view` to keep outputs small. Save this as `scale_ensemble.py` in the `gods_eye` directory, then run `python scale_ensemble.py` from that directory. Use fresh output names on each attempt.

```python
from pathlib import Path
import json
import subprocess
import sys
import time

import numpy as np

rng = np.random.default_rng(902)
x = rng.normal(size=(4, 12, 7, 128, 2))
for sources in (1, 4, 12):
    sample = x[:, :sources]
    input_path = Path(f"inputs-{sources}.npz")
    output_path = Path(f"ensemble-{sources}")
    if output_path.exists():
        raise FileExistsError(f"Use a fresh output directory: {output_path}")
    np.savez(input_path, home=sample[:2], live=sample[2:])
    start = time.perf_counter()
    subprocess.run(
        [sys.executable, "ensemble.py", "--input", str(input_path), "--out", str(output_path)],
        check=True,
    )
    elapsed = time.perf_counter() - start
    with (output_path / "field_summary.json").open(encoding="utf-8") as file:
        summary = json.load(file)
    assert summary["sources"] == sources and summary["steps"] == 2
    print("sources", sources, "steps", summary["steps"], "seconds", round(elapsed, 2))

subprocess.run([sys.executable, "check_ensemble.py"], check=True)
```

This is a resource ladder, not a universal capacity guarantee. Try 1 source first, then 4, then 12 only if the previous output completed and scratch space remains. The default omits per-source raw matrices. Keep each output name fresh. `ENSEMBLE.md` describes the array layout, availability masks, and partial-window behavior.

For an in-process session that advances all sources at each synchronized step, run this from the same `gods_eye` directory:

```python
import numpy as np
from ensemble import Ensemble, SEATS

with np.load("inputs-4.npz", allow_pickle=False) as data:
    home, live = data["home"], data["live"]

session = Ensemble([
    {seat: home[:, source, seat_index] for seat_index, seat in enumerate(SEATS)}
    for source in range(home.shape[1])
])

for step, frame in enumerate(live):
    record, source_replies = session.step(
        [{seat: source_frame[seat_index] for seat_index, seat in enumerate(SEATS)}
         for source_frame in frame],
        step,
    )
    print(step, record["available"], record["max_readback_gap"])
    joint_state = session.last
    first_source_state = session.sources[0].last
```

The `Ensemble` object retains Home, source-clock histories, and the previous joint state between `step()` calls. Supply exactly one frame per source, with consecutive indices starting at zero. If a native step is interrupted, the object invalidates that timeline; create a new `Ensemble` from Home and replay rather than continuing from partial state. To branch an experiment, use the same Home with a separate new instance and alternate live frames. Saved CLI runs remain separate on disk.

## 4. Controlled sensitivity, not a chaos claim

The package has no documented command named “chaos gearing.” The closest exposed counterfactual is `probe`: change one signed shell observation while holding the saved run fixed, and compare the direct and opposite responses. A sweep is a useful sensitivity check, but by itself does not demonstrate chaotic dynamics or identify a physical cause.

```python
import sys
sys.path.insert(0, "developer_kit")
from direct_reader import call

for delta in (0.0, 0.1, 0.2):
    response = call(
        "probe", run="ai_demo", step=3, primary=9, watcher=3,
        seat="+Z", channel="signed_pac_plus", delta=delta,
    )
    print(delta, response["direct_peak_change"],
          response["opposite_peak_change"], response["weight_check_gap"])
```

Keep the baseline, input, and endpoint fixed while changing one value. Check the returned weight gap and inverse residual; then make a second saved capture if the question is how a change to the original stimulus propagates through the clocks. `probe` does not rerun or mutate upstream histories.
