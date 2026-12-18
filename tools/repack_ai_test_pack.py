#!/usr/bin/env python3
"""Refresh the documentation and checksums in an existing AI Test Pack ZIP."""

import argparse
import hashlib
import os
import tempfile
import zipfile
from pathlib import Path, PurePosixPath


PACKAGE_ROOT = "Horolog-312-AI-Test-Pack/"
REPLACED_FILES = (
    "README.md",
    "AI_TEST_GUIDE.md",
    "AI_EXPLORATION_GUIDE.md",
    "REPOSITORY_MAP.md",
    "USER_MANUAL.md",
    "SHA256.txt",
    "verify_ai_pack.py",
)


def _safe_member(name: str) -> bool:
    path = PurePosixPath(name)
    return (
        not path.is_absolute()
        and "\\" not in name
        and (not path.parts or ":" not in path.parts[0])
        and ".." not in path.parts
    )


def _check_manifest(files: dict[str, bytes], manifest_name: str) -> None:
    manifest = files.get(manifest_name)
    if manifest is None:
        raise ValueError("Source ZIP is missing AI_TEST_PACK_SHA256.txt")

    seen: set[str] = set()
    for line_number, line in enumerate(manifest.decode("utf-8").splitlines(), start=1):
        if not line:
            continue
        if len(line) < 67 or line[64:66] != "  ":
            raise ValueError(f"Invalid source manifest line {line_number}")
        expected, relative = line[:64].lower(), line[66:]
        path = PurePosixPath(relative)
        if len(expected) != 64 or not _safe_member(relative):
            raise ValueError(f"Unsafe or invalid source manifest line {line_number}")
        normalized = path.as_posix()
        if relative != normalized and relative != "./" + normalized:
            raise ValueError(f"Non-canonical source manifest path: {relative}")
        if normalized in seen:
            raise ValueError(f"Duplicate source manifest path: {relative}")
        seen.add(normalized)
        name = PACKAGE_ROOT + normalized
        data = files.get(name)
        if data is None or hashlib.sha256(data).hexdigest() != expected:
            raise ValueError(f"Source package checksum failed: {normalized}")

    actual = {
        name[len(PACKAGE_ROOT) :]
        for name in files
        if name.startswith(PACKAGE_ROOT) and name != manifest_name
    }
    if seen != actual:
        raise ValueError("Source manifest does not cover exactly the package files")


def _manifest(files: dict[str, bytes]) -> bytes:
    lines = []
    for name in sorted(files):
        if not name.startswith(PACKAGE_ROOT) or name.endswith("/"):
            continue
        relative = name[len(PACKAGE_ROOT) :]
        if relative == "AI_TEST_PACK_SHA256.txt":
            continue
        lines.append(f"{hashlib.sha256(files[name]).hexdigest()}  ./{relative}")
    return ("\n".join(lines) + "\n").encode("utf-8")


def _info_for(name: str, original: dict[str, zipfile.ZipInfo]) -> zipfile.ZipInfo:
    previous = original.get(name)
    if previous is not None:
        info = zipfile.ZipInfo(name, previous.date_time)
        info.comment = previous.comment
        info.extra = previous.extra
        info.internal_attr = previous.internal_attr
        info.external_attr = previous.external_attr
        info.create_system = previous.create_system
    else:
        info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
        info.external_attr = 0o100644 << 16
        info.create_system = 3
    info.compress_type = zipfile.ZIP_STORED if name.endswith("/") else zipfile.ZIP_DEFLATED
    return info


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path, help="existing, checksum-valid AI Test Pack ZIP")
    parser.add_argument("--output", required=True, type=Path, help="path for the refreshed ZIP (must not exist)")
    args = parser.parse_args()

    source = args.source.resolve()
    output = args.output.resolve()
    if source == output:
        parser.error("--output must differ from --source")
    if output.exists():
        parser.error(f"output already exists: {output}")

    repo_root = Path(__file__).resolve().parents[1]
    replacement_data = {
        relative: (repo_root / relative).read_bytes()
        for relative in REPLACED_FILES
    }
    manifest_name = PACKAGE_ROOT + "AI_TEST_PACK_SHA256.txt"
    required = {
        PACKAGE_ROOT + name for name in REPLACED_FILES
    } | {
        PACKAGE_ROOT + "run.py",
        PACKAGE_ROOT + "runtime/linux.bin",
        PACKAGE_ROOT + "runtime/windows.bin",
    }

    with zipfile.ZipFile(source) as source_zip:
        bad_member = source_zip.testzip()
        if bad_member:
            raise ValueError(f"Source ZIP has a corrupt member: {bad_member}")
        original_infos = {info.filename: info for info in source_zip.infolist()}
        if len(original_infos) != len(source_zip.infolist()):
            raise ValueError("Source ZIP contains duplicate member names")
        for info in source_zip.infolist():
            if not _safe_member(info.filename) or not info.filename.startswith(PACKAGE_ROOT):
                raise ValueError(f"Unexpected or unsafe source ZIP path: {info.filename}")
        archive_comment = source_zip.comment
        files = {
            info.filename: source_zip.read(info)
            for info in source_zip.infolist()
            if not info.is_dir()
        }
        directories = {info.filename for info in source_zip.infolist() if info.is_dir()}

    _check_manifest(files, manifest_name)
    for relative, data in replacement_data.items():
        files[PACKAGE_ROOT + relative] = data
    if missing := required - files.keys():
        raise ValueError("Source ZIP is missing required files: " + ", ".join(sorted(missing)))
    files[manifest_name] = _manifest(files)
    for name in files:
        parent = PurePosixPath(name).parent
        while parent != PurePosixPath("."):
            directories.add(parent.as_posix().rstrip("/") + "/")
            parent = parent.parent

    output.parent.mkdir(parents=True, exist_ok=True)
    temp_name = None
    try:
        with tempfile.NamedTemporaryFile(dir=output.parent, suffix=".zip", delete=False) as temp:
            temp_name = Path(temp.name)
        with zipfile.ZipFile(temp_name, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as target:
            target.comment = archive_comment
            for name in sorted(directories, key=lambda value: (value.count("/"), value)):
                target.writestr(_info_for(name, original_infos), b"")
            for name in sorted(files):
                target.writestr(_info_for(name, original_infos), files[name])
        with zipfile.ZipFile(temp_name) as rebuilt:
            bad_member = rebuilt.testzip()
            if bad_member:
                raise ValueError(f"Rebuilt ZIP has a corrupt member: {bad_member}")
            rebuilt_files = {
                info.filename: rebuilt.read(info)
                for info in rebuilt.infolist()
                if not info.is_dir()
            }
            _check_manifest(rebuilt_files, manifest_name)
        os.replace(temp_name, output)
    finally:
        if temp_name is not None:
            temp_name.unlink(missing_ok=True)

    print(f"Created {output} ({output.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
