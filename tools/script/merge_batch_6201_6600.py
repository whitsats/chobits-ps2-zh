import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.script.data_6201_6300 import BATCH_6201_6300
from tools.script.data_6301_6400 import BATCH_6301_6400
from tools.script.data_6401_6500 import BATCH_6401_6500
from tools.script.data_6501_6600 import BATCH_6501_6600

def main():
    inv_path = Path("local/script/translation-inventory.jsonl")
    trans_path = Path("data/translation.jsonl")

    with inv_path.open(encoding="utf-8") as f:
        inv = [json.loads(line) for line in f]

    combined = {}
    combined.update(BATCH_6201_6300)
    combined.update(BATCH_6301_6400)
    combined.update(BATCH_6401_6500)
    combined.update(BATCH_6501_6600)

    print(f"Total entries to merge: {len(combined)}")

    errors = []
    records = []

    for idx, (zh_hans, ps2_short) in sorted(combined.items()):
        item = inv[idx]
        orig_ja = item.get("ja") or ""
        old_lines = orig_ja.split("\n")
        chinese = ps2_short or zh_hans
        new_lines = chinese.split("\n")

        if len(old_lines) != len(new_lines):
            errors.append(f"#{idx} line count mismatch: orig={len(old_lines)}, new={len(new_lines)}")
            continue

        for l_idx, (old_l, new_l) in enumerate(zip(old_lines, new_lines), 1):
            try:
                old_bytes = old_l.encode("shift_jis")
            except UnicodeEncodeError:
                old_bytes = old_l.encode("cp932", errors="replace")
            cap = len(old_bytes) // 2
            if len(new_l) > cap:
                errors.append(f"#{idx} L{l_idx}: len {len(new_l)} > cap {cap} (text: {new_l})")

        rec = {
            "id": item["id"],
            "upstream_id": item["upstream_id"],
            "source_sha256": item["source_sha256"],
            "character_hint": item.get("character_hint"),
            "translation_status": "draft_review_pending",
            "zh_hans": zh_hans,
            "ps2_short": ps2_short,
        }
        records.append((idx, rec))

    if errors:
        print(f"Validation FAILED with {len(errors)} errors:")
        for err in errors[:20]:
            print(f"  {err}")
        return 1

    print(f"All {len(records)} records passed budget validation 100%!")

    # Merge into data/translation.jsonl
    existing_map = {}
    if trans_path.exists():
        with trans_path.open(encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    it = json.loads(line)
                    existing_map[it["id"]] = it

    print(f"Existing entries before merge: {len(existing_map)}")

    for idx, rec in records:
        existing_map[rec["id"]] = rec

    ordered_records = list(existing_map.values())
    with trans_path.open("w", encoding="utf-8") as f:
        for r in ordered_records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"Merge successful! Total entries now: {len(ordered_records)}")
    return 0

if __name__ == "__main__":
    main()
