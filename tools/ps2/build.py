"""Build a local PS2 sample ISO with fixed-size, verified Chinese dialogue edits."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import tempfile

from tools.disc.manifest import CHUNK_SIZE, SECTOR_SIZE, read_at, sha256_extent
from tools.ps2.font import BLANK, allocate, in_font_table
from tools.script.extract import ELF_PATH


TEXT_ID = re.compile(r"SLPM_652\.55:([0-9a-f]{8})-([0-9a-f]{8})\Z")
LITERAL_TOKENS = ("xxx",)
DISALLOWED_KANA = re.compile(r"[\u3041-\u309f\u30a1-\u30fc]")


def _tokenize_line(old_line, new_line, text_id, line_index):
    """Split a PS2 line into preserved ASCII literal tokens and 2-byte glyph segments."""
    active = [tok for tok in LITERAL_TOKENS if tok.encode("ascii") in old_line]
    if not active:
        if any(ord(ch) < 128 for ch in new_line):
            raise ValueError(f"Unexpected ASCII character in {text_id}, line {line_index}: {new_line!r}")
        return [(False, new_line)]
    pattern = re.compile("(" + "|".join(re.escape(tok) for tok in active) + ")")
    segments = []
    for part in pattern.split(new_line):
        if not part:
            continue
        if part in active:
            segments.append((True, part))
        else:
            if any(ord(ch) < 128 for ch in part):
                raise ValueError(f"Unexpected ASCII character in {text_id}, line {line_index}: {new_line!r}")
            segments.append((False, part))
    for tok in active:
        if new_line.count(tok) != old_line.count(tok.encode("ascii")):
            raise ValueError(f"Literal token {tok!r} count mismatch in {text_id}, line {line_index}")
    return segments


def _encoded_length(segments):
    return sum(len(seg) if is_lit else 2 * len(seg) for is_lit, seg in segments)


def read_text_edits(elf, lines, verify_complete=False):
    edits = []
    seen_ids = set()
    previous_end = 0
    for record in lines:
        text_id = record["id"]
        if text_id in seen_ids:
            raise ValueError(f"Duplicate translation ID: {text_id}")
        seen_ids.add(text_id)
        match = TEXT_ID.fullmatch(text_id)
        if not match:
            raise ValueError(f"Invalid original text ID: {text_id}")
        start, end = (int(offset, 16) for offset in match.groups())
        if not previous_end <= start < end <= len(elf):
            raise ValueError(f"Out-of-order or overlapping text slot: {text_id}")
        previous_end = end
        original = elf[start:end]
        if hashlib.sha256(original).hexdigest() != record["source_sha256"]:
            raise ValueError(f"Original text bytes do not match: {text_id}")
        trailing_nuls = len(original) - len(original.rstrip(b"\x00"))
        body = original[:len(original) - trailing_nuls]
        if b"\x00" in body:
            raise ValueError(f"Interior NUL byte in text slot: {text_id}")
        body.decode("shift_jis")
        chinese = record["ps2_short"] or record["zh_hans"]
        if (body.strip() and not chinese.strip()) or any(ord(char) < 32 and char != "\n" for char in chinese):
            raise ValueError(f"Unusable Chinese dialogue: {text_id}")
        if verify_complete and DISALLOWED_KANA.search(chinese):
            raise ValueError(f"Disallowed Japanese kana/mark remains in {text_id}: {chinese!r}")
        old_lines = original.split(b"\x0a")
        new_lines = chinese.split("\n")
        if len(old_lines) != len(new_lines):
            raise ValueError(f"Original line breaks differ: {text_id}")
        if trailing_nuls and len(old_lines) != 1:
            raise ValueError(f"Unexpected multiline NUL-terminated slot: {text_id}")
        tokenized = []
        for index, (old_line, new_line) in enumerate(zip(old_lines, new_lines, strict=True), 1):
            segments = _tokenize_line(old_line, new_line, text_id, index)
            enc_len = _encoded_length(segments)
            if trailing_nuls:
                if enc_len >= len(old_line) or (len(old_line) - enc_len) < 1:
                    raise ValueError(f"NUL-terminated slot lacks terminator space: {text_id}")
            elif (len(old_line) - enc_len) % 2 or enc_len > len(old_line):
                raise ValueError(f"Invalid or overflowing byte slot: {text_id}, line {index}")
            tokenized.append((segments, enc_len))
        edits.append((text_id, start, end, old_lines, new_lines, tokenized, trailing_nuls > 0))
    if not edits:
        raise ValueError("The translation file has no dialogue")
    return edits


def patch_elf(elf, edits, font_path, weight=None):
    chars = "".join(
        seg
        for *_, tokenized, _ in edits
        for segments, _ in tokenized
        for is_lit, seg in segments
        if not is_lit
    )
    codes, glyphs = allocate(elf, chars, font_path, weight)
    for char, code in codes.items():
        if not in_font_table(code):
            raise ValueError(f"Allocated out-of-table glyph code {code.hex()} for {char!r}")
    patched = bytearray(elf)
    for start, glyph in glyphs.items():
        patched[start:start + len(glyph)] = glyph

    inverse = {code: char for char, code in codes.items()}
    inverse[BLANK] = "　"
    for text_id, start, end, old_lines, new_lines, tokenized, keep_nul in edits:
        result = []
        for old, (segments, enc_len) in zip(old_lines, tokenized, strict=True):
            encoded = b"".join(
                seg.encode("ascii") if is_lit else b"".join(codes[ch] for ch in seg)
                for is_lit, seg in segments
            )
            pad = b"\x00" * (len(old) - enc_len) if keep_nul else BLANK * ((len(old) - enc_len) // 2)
            result.append(encoded + pad)
        replacement = b"\x0a".join(result)
        if len(replacement) != end - start:
            raise ValueError(f"Text write would resize the ELF: {text_id}")
        patched[start:end] = replacement
        for actual, expected, (segments, enc_len) in zip(
            patched[start:end].split(b"\x0a"), new_lines, tokenized, strict=True
        ):
            if keep_nul:
                if not actual.endswith(b"\x00"):
                    raise ValueError(f"NUL terminator lost in {text_id}")
                body_bytes = actual.rstrip(b"\x00")
                decoded = "".join(inverse[bytes(body_bytes[i:i + 2])] for i in range(0, len(body_bytes), 2))
                if decoded != expected:
                    raise ValueError(f"Text round-trip differs: {text_id}")
                continue
            tokens = [seg.encode("ascii") for is_lit, seg in segments if is_lit]
            decoded_parts = []
            pos = 0
            while pos < len(actual):
                matched = next((tok for tok in tokens if actual[pos:pos + len(tok)] == tok), None)
                if matched:
                    decoded_parts.append(matched.decode("ascii"))
                    pos += len(matched)
                else:
                    decoded_parts.append(inverse[bytes(actual[pos:pos + 2])])
                    pos += 2
            pad_chars = "　" * ((len(actual) - enc_len) // 2)
            if "".join(decoded_parts) != expected + pad_chars:
                raise ValueError(f"Text round-trip differs: {text_id}")

    return bytes(patched), codes, glyphs


def build_iso(source, destination, manifest, translations, font, weight=None, verify_complete=False):
    if destination.exists() or source.resolve() == destination.resolve():
        raise ValueError("Choose a new path for the Chinese sample ISO")
    entry = next(item for item in manifest["iso9660"]["files"] if item["path"] == ELF_PATH)
    start = entry["lba"] * SECTOR_SIZE
    size = manifest["data_track"]["bytes"]
    source_sha = manifest["data_track"]["sha256"]
    if source.stat().st_size != size:
        raise ValueError("Input must be the verified ISO data track")
    with source.open("rb") as image:
        original = read_at(image, start, entry["size"])
        if hashlib.sha256(original).hexdigest() != entry["sha256"]:
            raise ValueError("ELF does not match the JP disc manifest")
        edits = read_text_edits(original, translations, verify_complete=verify_complete)
        modified, codes, glyphs = patch_elf(original, edits, font, weight)
        image.seek(0)
        checked = hashlib.sha256()
        expected = hashlib.sha256()
        destination.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=destination.parent, prefix="sample-") as folder:
            staged = Path(folder) / "sample.iso"
            with staged.open("wb") as output:
                for offset in range(0, size, CHUNK_SIZE):
                    chunk = image.read(min(CHUNK_SIZE, size - offset))
                    checked.update(chunk)
                    left = max(start, offset)
                    right = min(start + len(modified), offset + len(chunk))
                    if left < right:
                        chunk = chunk[:left - offset] + modified[left - start:right - start] + chunk[right - offset:]
                    expected.update(chunk)
                    output.write(chunk)
            if checked.hexdigest() != source_sha:
                raise ValueError("Input ISO checksum does not match the JP disc manifest")
            with staged.open("rb") as output:
                if sha256_extent(output, 0, size) != expected.hexdigest():
                    raise ValueError("The written ISO differs from the constructed image")
                if read_at(output, start, len(modified)) != modified:
                    raise ValueError("Unable to read the patched ELF back from the ISO")
            if destination.exists():
                raise ValueError(f"Output was created by another process: {destination}")
            staged.rename(destination)
    return {
        "input_sha256": source_sha,
        "output_sha256": expected.hexdigest(),
        "elf_lba": entry["lba"],
        "elf_size": entry["size"],
        "text_rows": len(edits),
        "nul_terminated_slots": sum(1 for item in edits if item[-1]),
        "replaced_font_cells": len(glyphs),
        "font_weight": weight,
        "verify_complete": verify_complete,
        "changed_elf_bytes": sum(a != b for a, b in zip(original, modified, strict=True)),
        "codes": {char: code.hex() for char, code in codes.items()},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--translations", type=Path, required=True)
    parser.add_argument("--font", type=Path, required=True)
    parser.add_argument("--font-weight", type=int, help="Weight axis value for a variable font")
    parser.add_argument("--limit", type=int, help="Build the first N translated records")
    parser.add_argument("--verify-complete", action="store_true", help="Enforce zero kana and complete translation checks")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    inputs = {path.resolve() for path in (args.image, args.manifest, args.translations, args.font)}
    outputs = {args.output.resolve(), args.report.resolve()}
    if len(outputs) != 2 or outputs & inputs or args.report.exists():
        parser.error("Choose distinct, unused output paths for the ISO and report")
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be greater than zero")
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        lines = [json.loads(line) for line in args.translations.read_text(encoding="utf-8").splitlines() if line]
        report = build_iso(
            args.image,
            args.output,
            manifest,
            lines[:args.limit],
            args.font,
            args.font_weight,
            verify_complete=args.verify_complete,
        )
        with args.report.open("x", encoding="utf-8", newline="\n") as output:
            json.dump(report, output, ensure_ascii=False, indent=2)
            output.write("\n")
    except (OSError, ValueError, KeyError, StopIteration) as error:
        parser.exit(1, f"PS2 sample build failed: {error}\n")
    print(f"Re-read {report['text_rows']} translated slots and {report['replaced_font_cells']} new glyphs.")
    print(f"Sample ISO SHA-256: {report['output_sha256']}")


if __name__ == "__main__":
    main()
