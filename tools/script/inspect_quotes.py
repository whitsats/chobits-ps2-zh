import json
from pathlib import Path

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

for i in [7216, 7217, 7452, 7453, 7455, 7456]:
    item = lines[i]
    print(f"=== #{i} ({item['id']}) ===")
    print("JA:\n" + item["ja"])
    print("PC_ZH:\n" + item["pc_zh"])
    print()
