import json
from pathlib import Path

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

print("=== Cyrillic Ж / Ё sample ===")
for i in [7868, 7905, 7936, 7975, 8000]:
    item = lines[i]
    print(f"#{i} ({item['id']})")
    print("  JA:", item["ja"])
    print("  ZH:", item["pc_zh"])
    print()

print("=== Picture book 'だれもない町' search ===")
for i, item in enumerate(lines):
    if "だれもない町" in item["ja"]:
        print(f"#{i} ({item['id']})")
        print("  JA:", item["ja"])
        print("  ZH:", item["pc_zh"])
        print()
