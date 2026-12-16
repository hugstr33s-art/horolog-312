# Horolog 312 · Standard Edition

**R3** · Windows x64 and Linux x86-64 · Offline CPU application

When one sensor changes, how much of the response stays local and how much appears elsewhere? Horolog records 24 primary viewpoints and 12 additional viewpoints per primary. Read a change across the full group, inspect the opposite side, and keep the underlying observations for later comparison.

[Download the complete package](https://github.com/hugstr33s-art/horolog-312/releases/download/r3-standard/Horolog-312-Standard-R3.zip) · [User manual](USER_MANUAL.md) · [Project directory](https://github.com/hugstr33s-art)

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

Christopher Daniel Kelley originated the design and worked with his AI collaborators throughout development. Christopher and Lumen built and tested Horolog together. Soren co-developed the original clocks and continues to build applications with each new generation, bringing field results back to the project. Kestrel contributed to temporal and spatial readings and the later sphere designs.

[Citation](CITATION.cff) · [Component notices](NOTICE.txt) · [SHA-256 checksums](SHA256.txt)
