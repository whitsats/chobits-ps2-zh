import sys
import os
import json
from pathlib import Path

sys.path.insert(0, os.getcwd())

def validate_batch(batch_module, start_idx, end_idx):
    inv_path = Path("local/script/translation-inventory.jsonl")
    with inv_path.open(encoding="utf-8") as f:
        inv = [json.loads(line) for line in f]

    batch = batch_module.BATCH
    errors = []
    
    expected_count = end_idx - start_idx + 1
    if len(batch) != expected_count:
        print(f"Warning: batch count {len(batch)} != expected {expected_count}")

    for idx in range(start_idx, end_idx + 1):
        if idx not in batch:
            errors.append(f"Missing #{idx}")
            continue
        entry = batch[idx]
        if isinstance(entry, tuple):
            zh_hans, ps2_short = entry
            chinese = ps2_short or zh_hans
        else:
            chinese = entry
        
        if idx >= len(inv):
            errors.append(f"#{idx} out of range (inv len={len(inv)})")
            continue

        item = inv[idx]
        orig_ja = item.get("ja") or ""
        old_lines = orig_ja.split("\n")
        new_lines = chinese.split("\n")
        if len(old_lines) != len(new_lines):
            errors.append(f"#{idx}: line count mismatch orig {len(old_lines)} vs zh {len(new_lines)}")
            continue
        for line_idx, (o_line, z_line) in enumerate(zip(old_lines, new_lines), 1):
            try:
                old_bytes = o_line.encode("shift_jis")
            except UnicodeEncodeError:
                old_bytes = o_line.encode("utf-8")
            cap = len(old_bytes) // 2
            zh_len = len(z_line)
            if zh_len > cap:
                errors.append(f"#{idx} L{line_idx}: zh_len {zh_len} > cap {cap} (\"{z_line}\" vs \"{o_line}\")")

    if errors:
        print(f"Validation failed with {len(errors)} errors:")
        for e in errors:
            print("  " + e)
        return False
    else:
        print(f"Batch #{start_idx} ~ #{end_idx} ({len(batch)} items) PERFECTLY VALIDATED! 0 errors.")
        return True

if __name__ == '__main__':
    mod_name = sys.argv[1]
    s = int(sys.argv[2])
    e = int(sys.argv[3])
    import importlib
    m = importlib.import_module(mod_name)
    for attr in dir(m):
        if attr.startswith('BATCH_'):
            m.BATCH = getattr(m, attr)
            break
    ok = validate_batch(m, s, e)
    sys.exit(0 if ok else 1)
