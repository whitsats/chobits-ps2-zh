"""Build a local translation inventory from verified Japanese ELF byte ranges."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path

from tools.disc.manifest import read_at, SECTOR_SIZE


ELF_PATH = "SLPM_652.55"

# Verified upstream range corrections and uncovered ELF slots.
UPSTREAM_OVERRIDES = {
    "7714": {
        "end_offset": 0x1778F6,
        "orig_len": 76,
        "orig": "えーっ！オレが？ホントに！？\nそうなんですかー？？？\n…△※＠￥☆£★√∽♪！",
    },
    "12744": {
        "end_offset": 0x1DFC63,
        "orig_len": 136,
        "orig": "メモリーカード##に空き容量が足りません\n本ゲームのデータをセーブするには、\nxxxＫＢ以上必要です。\n　　　##　再チェック　　　##　やめる",
        "custom?": True,
    },
    "12794": {
        "end_offset": 0x1E6BCF,
        "orig_len": 47,
        "orig": "グレートです！\n４マッチングボーナス\u3000１００円！",
    },
}
SUPPLEMENTAL_SLOTS = {
    "local_1e6c40": {
        "end_offset": 0x1E6C7F,
        "orig_len": 63,
        "orig": "うわあっ！アンビリーバボー！\n７マッチングボーナス\u3000３０００円！",
        "custom?": False,
        "name": "System",
    },
}


def extract(image_path, manifest, upstream):
    entry = next(item for item in manifest["iso9660"]["files"] if item["path"] == ELF_PATH)
    with image_path.open("rb") as image:
        elf = read_at(image, entry["lba"] * SECTOR_SIZE, entry["size"])
    if hashlib.sha256(elf).hexdigest() != entry["sha256"] or not elf.startswith(b"\x7fELF"):
        raise ValueError("The selected ELF does not match the disc manifest")

    merged = {
        uid: {**item, **UPSTREAM_OVERRIDES[uid]} if uid in UPSTREAM_OVERRIDES else item
        for uid, item in upstream.items()
    }
    merged.update(SUPPLEMENTAL_SLOTS)

    rows = []
    previous_end = 0
    for upstream_id, item in sorted(
        merged.items(), key=lambda entry: entry[1]["end_offset"] - entry[1]["orig_len"]
    ):
        end = item["end_offset"]
        start = end - item["orig_len"]
        if not previous_end <= start < end <= len(elf):
            raise ValueError(f"Invalid or overlapping ELF range at upstream row {upstream_id}")
        previous_end = end
        source = elf[start:end]
        try:
            japanese = source.decode("shift_jis")
        except UnicodeDecodeError:
            japanese = None
        candidate = item["orig"]
        if item.get("custom?") or "##" in candidate or japanese is None:
            source_status = "custom_encoding"
        elif japanese != candidate:
            source_status = "index_mismatch"
        else:
            source_status = "verified"
        rows.append({
            "id": f"{ELF_PATH}:{start:08x}-{end:08x}",
            "upstream_id": upstream_id,
            "elf_offset": start,
            "byte_length": len(source),
            "source_sha256": hashlib.sha256(source).hexdigest(),
            "source_status": source_status,
            "ja": japanese,
            "character_hint": item.get("name"),
            "event_ids": [],
            "zh_hans": None,
            "ps2_short": None,
            "translation_status": "untranslated",
        })
        if source_status != "verified":
            rows[-1]["source_hex"] = source.hex()
            rows[-1]["index_ja"] = candidate
    return rows


def apply_translations(rows, translation_path):
    by_id = {row["id"]: row for row in rows}
    seen = set()
    with translation_path.open(encoding="utf-8") as translated:
        for line in translated:
            if not line.strip():
                continue
            edit = json.loads(line)
            text_id = edit["id"]
            if text_id in seen:
                raise ValueError(f"Duplicate translation: {text_id}")
            seen.add(text_id)
            source = by_id[text_id]
            if source["ja"] is None or source["source_sha256"] != edit["source_sha256"]:
                raise ValueError(f"Unverified or changed Japanese source: {text_id}")
            source["zh_hans"] = edit["zh_hans"]
            source["ps2_short"] = edit.get("ps2_short")
            source["translation_status"] = edit["translation_status"]
    return len(seen)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--upstream-index", type=Path, required=True)
    parser.add_argument("--translations", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    inputs = (args.image, args.manifest, args.upstream_index, args.translations)
    if args.output.resolve() in {path.resolve() for path in inputs if path}:
        parser.error("Output must be separate from all inputs")
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        upstream = json.loads(args.upstream_index.read_text(encoding="utf-8"))
        rows = extract(args.image, manifest, upstream)
        translated = apply_translations(rows, args.translations) if args.translations else 0
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8", newline="\n") as output:
            for row in rows:
                output.write(json.dumps(row, ensure_ascii=False) + "\n")
    except (OSError, ValueError, KeyError, StopIteration) as error:
        parser.exit(1, f"Translation inventory failed: {error}\n")
    statuses = Counter(row["source_status"] for row in rows)
    print(json.dumps({"records": len(rows), **statuses, "translated": translated}))


if __name__ == "__main__":
    main()
