import json
from pathlib import Path

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

print("=== Search for 絵本 / 本 / 町 in JA ===")
matches = []
for i, item in enumerate(lines):
    ja = item["ja"]
    if "絵本" in ja or "だれも" in ja or "町" in ja:
        matches.append((i, ja, item["pc_zh"]))

print(f"Found {len(matches)} matches.")
for idx, ja, zh in matches[:10]:
    print(f"#{idx}:")
    print("  JA:", ja)
    print("  ZH:", zh)
