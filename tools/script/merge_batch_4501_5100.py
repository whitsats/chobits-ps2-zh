import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.script.data_4501_4650 import BATCH_4501_4650
from tools.script.data_4651_4800 import BATCH_4651_4800
from tools.script.data_4801_4950 import BATCH_4801_4950
from tools.script.data_4951_5100 import BATCH_4951_5100

def main():
    inv_path = Path("local/script/translation-inventory.jsonl")
    trans_path = Path("data/translation.jsonl")

    with inv_path.open(encoding="utf-8") as f:
        inv = [json.loads(line) for line in f]

    combined = {}
    combined.update(BATCH_4501_4650)
    combined.update(BATCH_4651_4800)
    combined.update(BATCH_4801_4950)
    combined.update(BATCH_4951_5100)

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
                old_bytes = old_l.encode("utf-8")
            cap = len(old_bytes) // 2
            if len(new_l) > cap:
                errors.append(f"#{idx} line {l_idx} overflow: cap={cap}, len={len(new_l)} ({new_l})")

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
        for e in errors[:30]:
            print(f"  {e}")
        return 1

    print(f"All {len(records)} records passed budget validation 100%!")

    # Merge into data/translation.jsonl
    existing_map = {}
    if trans_path.exists():
        with trans_path.open(encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    item = json.loads(line)
                    existing_map[item["id"]] = item

    for idx, rec in records:
        existing_map[rec["id"]] = rec

    ordered_records = list(existing_map.values())
    with trans_path.open("w", encoding="utf-8") as f:
        for r in ordered_records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"Merged {len(records)} records into {trans_path} (Total now: {len(ordered_records)})")
    return 0

if __name__ == "__main__":
    sys.exit(main())
