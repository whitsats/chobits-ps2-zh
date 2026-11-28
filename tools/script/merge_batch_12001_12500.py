import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from tools.script.data_12001_12100 import BATCH as B1
from tools.script.data_12101_12200 import BATCH as B2
from tools.script.data_12201_12300 import BATCH as B3
from tools.script.data_12301_12400 import BATCH as B4
from tools.script.data_12401_12500 import BATCH as B5

def main():
    inv_path = Path("local/script/translation-inventory.jsonl")
    trans_path = Path("data/translation.jsonl")

    with inv_path.open(encoding="utf-8") as f:
        inv = [json.loads(line) for line in f]

    combined = {}
    combined.update(B1)
    combined.update(B2)
    combined.update(B3)
    combined.update(B4)
    combined.update(B5)

    print(f"Total entries to merge: {len(combined)}")

    errors = []
    records = []

    for idx in sorted(combined.keys()):
        val = combined[idx]
        if isinstance(val, tuple):
            zh_hans, ps2_short = val
        else:
            zh_hans, ps2_short = val, None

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
            if " " in new_l:
                errors.append(f"#{idx} L{l_idx}: contains ascii space")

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
        print(f"FAILED: {len(errors)} validation errors:")
        for err in errors[:20]:
            print(f"  {err}")
        return 1

    with trans_path.open(encoding="utf-8") as f:
        existing = [json.loads(line) for line in f]

    print(f"Existing translations: {len(existing)}")

    trans_map = {r["id"]: r for r in existing}
    for idx, rec in records:
        trans_map[rec["id"]] = rec

    # Order must match translation-inventory.jsonl order
    inv_order = {item["id"]: i for i, item in enumerate(inv)}
    sorted_recs = sorted(trans_map.values(), key=lambda r: inv_order[r["id"]])

    with trans_path.open("w", encoding="utf-8") as f:
        for r in sorted_recs:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"SUCCESS: Now {len(sorted_recs)} records in data/translation.jsonl")
    return 0

if __name__ == "__main__":
    sys.exit(main())
