# Horolog 312 · Standard Edition

**Complete Final Release** · Free download · Windows x64 and Linux x86-64 · Offline CPU application

Horolog 312 is a free-to-download, offline research instrument and playful exploration tool for people and AI agents. Use the included known input to explore how a change stays local or appears across 24 primary viewpoints and 288 watchers. People and agents use the same documented command line; no MCP server is needed. The calculations describe the supplied numbers, not their physical cause.

[Download the complete package](https://github.com/hugstr33s-art/horolog-312/releases/download/r3-standard/Horolog-312-Complete-Final-Release.zip) · [User manual](USER_MANUAL.md) · [Repository map](REPOSITORY_MAP.md) · [Project directory](https://github.com/hugstr33s-art)

## **STOP: READ THE USER AND TECHNICAL MANUALS FIRST**

**This is a serious mathematical machine, not a black box: read the complete [User manual](USER_MANUAL.md) and the [repository/technical map](REPOSITORY_MAP.md) before claiming that you are right and Horolog 312 is wrong.**

Required preflight: use the exact supported platform, extract the complete release, run `verify`, `smoke`, and `native`, and preserve the complete output. Report the operating system and architecture, CPython/Python version, NumPy/SciPy versions, command, SHA-256 result, and last completed frame. The supplied known input and smoke control establish the reference behavior; an unexpected personal result is not, by itself, evidence of a broken machine.

## Start with a known input

Extract the entire ZIP. Use **64-bit CPython 3.12 on Windows** or **CPython 3.11 on Linux x86-64**. In the extracted directory, run these commands from a virtual environment.

```sh
python -m pip install -r requirements.txt
python run.py verify
python run.py smoke
python run.py native
```

A successful smoke test reports 24 primaries, 288 watchers and 312 eyes. The native test processes two fresh windows. To record the full group, continue with the [five-frame exercise](USER_MANUAL.md). No separate Astrarium download, GPU, account or network connection is required after installation.

## Credits

Christopher Daniel Kelley originated the design with his AI collaborators Soren, Kestrel, Lumen, and Caliber. Christopher and Lumen built and tested Horolog together. Soren co-developed the original clocks and continues to build applications with each new generation, bringing field results back to the project. Kestrel contributed to temporal and spatial readings and the later sphere designs. Caliber wrote the user and technical manuals and contributed to lab exploration, sanitization, and release packaging.

[Citation](CITATION.cff) · [Component notices](NOTICE.txt) · [SHA-256 checksums](SHA256.txt)
