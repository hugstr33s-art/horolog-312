# Horolog 312 · Standard Edition

Horolog 312 is an offline CPU research instrument for exploring aligned time-series observations across 24 primary traces and 288 watchers. The calculations describe the supplied numbers; they do not establish a physical cause.

**Choose a download**

- [AI Test Pack · 25.5 MB](https://github.com/hugstr33s-art/horolog-312/releases/download/r3-standard/Horolog-312-AI-Test-Pack.zip) — compact bundle with the Standard Edition and selected developer-kit files.
- [Complete release · 759 MB](https://github.com/hugstr33s-art/horolog-312/releases/download/r3-standard/Horolog-312-Complete-Final-Release.zip) — full release materials and recordings.

## Check compatibility before downloading

The bundled Standard Edition runtime supports **64-bit CPython 3.11 on Linux x86-64** or **64-bit CPython 3.12 on Windows x64**. Linux CPython 3.12/3.13, Windows CPython 3.13, macOS, and ARM64 are not supported by these runtime binaries. This is a runtime compatibility boundary, not a result about the mathematics. If your environment only has Python 3.13, stop here; the launcher will refuse to run.

The AI Test Pack is a 25.5 MB download and expands to about 38.8 MB. It does not include NumPy/SciPy wheels: a fresh Linux setup downloaded about 54 MB of pinned dependencies in our test. Windows downloads differ. For offline or transfer-limited environments, see the [AI Test Guide](AI_TEST_GUIDE.md) for a wheelhouse workflow.

The Standard Edition exposes a fixed 24-primary/288-watcher topology through a command-line workflow; it does not provide a general control plane for creating or resizing arbitrary instrument armies. The separate developer direct-reader interface is included, but its historical recordings are intentionally omitted. Default captures are compact; requesting raw watcher matrices adds about 1.67 GB per post-calibration frame. The separate God's Eye Research 2 build supports 1, 4, or 12 seven-seat sources. See the [AI Exploration Guide](AI_EXPLORATION_GUIDE.md) for tested no-MCP examples and the [repository map](REPOSITORY_MAP.md) for the distinction.

## First checks

Read the [AI Test Guide](AI_TEST_GUIDE.md) for setup, download and disk requirements, the known-input workflow, and the package's boundaries. The [AI Exploration Guide](AI_EXPLORATION_GUIDE.md) has practical examples for direct queries, persistent JSON Lines requests, temporal analysis, sensitivity probes, and resource-aware ensemble scaling. After extracting the pack and installing the pinned dependencies, run:

```sh
python verify_ai_pack.py
python run.py verify
python run.py smoke
python run.py native
```

`smoke` should report 24 primaries, 288 watchers, and 312 eyes. `native` processes two fresh windows. The full five-frame watcher exercise took about 12 minutes on one CPU in our constrained Linux test. We recommend at least 1 GB of free writable scratch space for that exercise and `--no-view` on headless or space-limited systems. The [user manual](USER_MANUAL.md) explains the known input and output formats.

No MCP server, GPU, account, or network connection is required after the application and its dependencies are installed.

## Credits

Christopher Daniel Kelley originated the design with his AI collaborators Soren, Kestrel, Lumen, and Caliber. Christopher and Lumen built and tested Horolog together. Soren co-developed the original clocks and continues to build applications with each new generation, bringing field results back to the project. Kestrel contributed to temporal and spatial readings and the later sphere designs. Caliber wrote the user and technical manuals and contributed to lab exploration, sanitization, and release packaging.

[Citation](CITATION.cff) · [Component notices](NOTICE.txt) · [SHA-256 checksums](SHA256.txt)
