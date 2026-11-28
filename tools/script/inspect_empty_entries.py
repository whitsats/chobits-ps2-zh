import json
from pathlib import Path

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

empty_indices = [411, 413, 415, 1702, 1934]
for i in empty_indices:
    item = lines[i]
    print(f"#{i} ({item['id']})")
    print("  JA:", repr(item["ja"]))
    print("  PS2_ZH:", repr(item["ps2_zh"]))
    print("  PC_ZH:", repr(item["pc_zh"]))
    print()
