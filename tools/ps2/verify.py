"""Verify an existing fixed-size PS2 build against the base ISO and build report."""

import argparse
import hashlib
import json
from pathlib import Path

from tools.disc.manifest import CHUNK_SIZE, SECTOR_SIZE, read_at
from tools.script.extract import ELF_PATH


def verify_iso(source: Path, output: Path, manifest: dict, report: dict) -> None:
    track = manifest["data_track"]
    size = track["bytes"]
    if source.stat().st_size != size or output.stat().st_size != size:
        raise ValueError(f"Both ISOs must have the manifest's data-track size ({size:,} bytes)")
    if report["input_sha256"] != track["sha256"]:
        raise ValueError("Build report and manifest refer to different base images")

    entry = next((file for file in manifest["iso9660"]["files"] if file["path"] == ELF_PATH), None)
    if entry is None:
        raise ValueError(f"Base manifest is missing {ELF_PATH}")
    start = entry["lba"] * SECTOR_SIZE
    end = start + entry["size"]
    if not 0 <= start < end <= size:
        raise ValueError("Manifest ELF extent is outside the data track")
    if (report["elf_lba"], report["elf_size"]) != (entry["lba"], entry["size"]):
        raise ValueError("Build report ELF extent differs from the base manifest")

    source_hash = hashlib.sha256()
    output_hash = hashlib.sha256()
    changed_elf = 0
    with source.open("rb") as original, output.open("rb") as candidate:
        for offset in range(0, size, CHUNK_SIZE):
            length = min(CHUNK_SIZE, size - offset)
            base = read_at(original, offset, length)
            built = read_at(candidate, offset, length)
            source_hash.update(base)
            output_hash.update(built)
            if base == built:
                continue

            left = max(start - offset, 0)
            right = min(end - offset, length)
            if left >= right or base[:left] != built[:left] or base[right:] != built[right:]:
                raise ValueError(f"Bytes differ outside the ELF extent in the block at {offset:#x}")
            changed_elf += sum(a != b for a, b in zip(base[left:right], built[left:right], strict=True))

    if source_hash.hexdigest() != track["sha256"]:
        raise ValueError("Base ISO SHA-256 differs from the manifest")
    if output_hash.hexdigest() != report["output_sha256"]:
        raise ValueError("Built ISO SHA-256 differs from the build report")
    if changed_elf != report["changed_elf_bytes"]:
        raise ValueError(f"ELF changed-byte count differs from the build report ({changed_elf:,} actual)")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Original ISO data track")
    parser.add_argument("output", type=Path, help="Built ISO to verify")
    parser.add_argument("--manifest", type=Path, required=True, help="Source disc manifest JSON")
    parser.add_argument("--report", type=Path, required=True, help="Existing PS2 build report JSON")
    args = parser.parse_args()
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        report = json.loads(args.report.read_text(encoding="utf-8"))
        verify_iso(args.source, args.output, manifest, report)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"PS2 ISO verification failed: {error}\n")
    print(f"Verified both SHA-256 values and {manifest['data_track']['bytes']:,} bytes per ISO.")
    print(f"All {report['changed_elf_bytes']:,} changed bytes are inside the ELF extent.")


if __name__ == "__main__":
    main()
