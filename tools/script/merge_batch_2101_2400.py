import json
import sys
from pathlib import Path

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.script.data_2101_2250 import BATCH_2101_2250
from tools.script.data_2251_2400 import BATCH_2251_2400

def main():
    inv_path = Path("local/script/translation-inventory.jsonl")
    trans_path = Path("data/translation.jsonl")

    with inv_path.open(encoding="utf-8") as f:
        inv = [json.loads(line) for line in f]

    translations = {}
    translations.update(BATCH_2101_2250)
    translations.update(BATCH_2251_2400)

    print(f"Total entries in batch: {len(translations)}")

    errors = []
    records = []

    for idx, (zh_hans, ps2_short) in sorted(translations.items()):
        item = inv[idx]
        orig_ja = item.get("ja") or ""
        old_lines = orig_ja.split("\n")
        chinese = ps2_short or zh_hans
        new_lines = chinese.split("\n")

        if len(old_lines) != len(new_lines):
            errors.append(f"#{idx} line count mismatch: orig={len(old_lines)}, new={len(new_lines)}")
            continue

        for l_idx, (old_l, new_l) in enumerate(zip(old_lines, new_lines), 1):
            cap = len(old_l.encode("shift_jis")) // 2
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
    existing = []
    if trans_path.exists():
        with trans_path.open(encoding="utf-8") as f:
            existing = [json.loads(line) for line in f if line.strip()]

    existing_ids = {r["id"] for r in existing}
    appended = 0
    for idx, rec in records:
        if rec["id"] in existing_ids:
            continue
        existing.append(rec)
        existing_ids.add(rec["id"])
        appended += 1

    with trans_path.open("w", encoding="utf-8") as f:
        for r in existing:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"Appended {appended} new records to {trans_path} (Total now: {len(existing)})")
    return 0

if __name__ == "__main__":
    sys.exit(main())
