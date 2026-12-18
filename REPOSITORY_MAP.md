# Horolog 312 package map

This repository contains the Standard Edition launcher, its two bundled native runtime archives, the user manual, and release metadata. The compact AI Test Pack also includes selected files from a separate developer kit.

## Standard Edition at the package root

- `README.md` — download choices, compatibility limits, and first checks.
- `AI_TEST_GUIDE.md` — setup, offline dependency installation, known-input workflow, and resource boundaries for AI users.
- `AI_EXPLORATION_GUIDE.md` — tested no-MCP workflows for direct queries, persistent JSON Lines sessions, temporal analysis, sensitivity probes, and the 1/4/12-source ensemble.
- `USER_MANUAL.md` — supported inputs, commands, outputs, and interpretation guidance.
- `run.py` — platform/version checks, runtime SHA-256 verification, and command-line launcher.
- `verify_ai_pack.py` — portable verifier for the AI pack's per-file manifest.
- `requirements.txt` — pinned NumPy and SciPy versions, selected by platform.
- `runtime/linux.bin`, `runtime/windows.bin` — compiled platform-specific runtime archives. These are not the application's Python source.
- `SHA256.txt` — hashes for the core repository files listed in that manifest; it does not cover every extra file in the AI Test Pack.
- `AI_TEST_PACK_SHA256.txt` — hashes for the AI package files other than the manifest itself.
- `NOTICE.txt`, `CITATION.cff` — component notices and citation metadata.

The root `run.py` is the tested Standard Edition interface. It supports Linux x86-64 CPython 3.11 and Windows x64 CPython 3.12. Its `live` input uses `home` and `live` arrays shaped `(windows, 25, samples, channels)`.

The source repository also contains `tools/repack_ai_test_pack.py`, a maintainer helper for refreshing package documentation and checksums from a previously verified AI Test Pack ZIP. It is not included in the compact download.

## Developer kit

- `developer_kit/direct_reader.py` and `developer_kit/horolog_tool/` — separate direct-reader interface, query code, tests, and setup documentation. The interface does not require MCP.
- `developer_kit/horolog_tool/runs/` — prior recordings, intentionally omitted from the AI Test Pack. Create a recording before querying this interface.
- `developer_kit/research_builds/Horolog-R3/` — research-build source and supporting files.
- `developer_kit/research_builds/Horolog-R3/gods_eye/` — God's Eye research build, engine/data, and its own documentation. Its input format and commands are separate from the root Standard Edition.
- `developer_kit/START HERE - Linux.md`, `developer_kit/horolog_tool/README.md` — developer-kit setup and direct-reader guidance.
- `developer_kit/cpu_reader/`, `developer_kit/tuning/`, and `developer_kit/experiments/` — supporting developer material.

The direct reader defaults to compact captures. Its optional raw watcher matrices add about 1.67 GB per post-calibration frame. The God's Eye ensemble is a separate stateful API with exactly 1, 4, or 12 seven-seat sources; neither interface changes the root Standard Edition's fixed topology. See `AI_EXPLORATION_GUIDE.md` for working examples and limitations.

## Limits of this map

The root application's runtime is compiled. The AI Test Pack makes its files and interfaces easier to navigate, but does not make the root implementation source-auditable, add Python 3.13 compatibility, or independently validate scientific interpretations.
