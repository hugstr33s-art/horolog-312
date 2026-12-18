"""Verify files in an extracted Horolog 312 AI Test Pack."""

import hashlib
import re
import sys
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "AI_TEST_PACK_SHA256.txt"


def main() -> int:
    if not MANIFEST.is_file():
        print("AI_TEST_PACK_SHA256.txt is missing; run this from the extracted AI pack.", file=sys.stderr)
        return 2

    seen: set[str] = set()
    errors: list[str] = []
    checked = 0

    for line_number, line in enumerate(MANIFEST.read_text(encoding="utf-8").splitlines(), start=1):
        if not line:
            continue
        if len(line) < 67 or line[64:66] != "  ":
            errors.append(f"manifest line {line_number}: invalid format")
            continue

        expected = line[:64].lower()
        relative = line[66:]
        if not re.fullmatch(r"[0-9a-f]{64}", expected):
            errors.append(f"manifest line {line_number}: invalid SHA-256 digest")
            continue

        archive_path = PurePosixPath(relative)
        if (
            archive_path.is_absolute()
            or "\\" in relative
            or (archive_path.parts and ":" in archive_path.parts[0])
            or ".." in archive_path.parts
        ):
            errors.append(f"manifest line {line_number}: unsafe path")
            continue
        normalized = archive_path.as_posix()
        if normalized in seen:
            errors.append(f"manifest line {line_number}: duplicate path {relative}")
            continue
        seen.add(normalized)

        candidate = ROOT.joinpath(*archive_path.parts).resolve()
        if candidate == ROOT or ROOT not in candidate.parents:
            errors.append(f"manifest line {line_number}: path escapes package")
            continue
        if not candidate.is_file():
            errors.append(f"missing: {relative}")
            continue

        digest = hashlib.sha256()
        with candidate.open("rb") as file:
            for block in iter(lambda: file.read(1024 * 1024), b""):
                digest.update(block)
        checked += 1
        if digest.hexdigest() != expected:
            errors.append(f"hash mismatch: {relative}")

    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1

    print(f"Verified {checked} AI Test Pack files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
