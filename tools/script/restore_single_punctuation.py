"""
Restore single punctuation slots (e.g. '。') that were mistakenly stripped.
"""

import json
from pathlib import Path

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

restored_count = 0
for item in lines:
    if not item.get("pc_zh") and item.get("ps2_zh"):
        item["pc_zh"] = item["ps2_zh"]
        restored_count += 1

with open(path, "w", encoding="utf-8") as f:
    for item in lines:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")

print(f"Restored {restored_count} single punctuation entries.")
