import json
from pathlib import Path
from collections import Counter

inv_file = Path("local/script/translation-inventory.jsonl")
inv_lines = [json.loads(l) for l in inv_file.read_text(encoding="utf-8").splitlines() if l.strip()]

print(f"Total inventory items: {len(inv_lines)}")

# Group by character hint
chars = Counter(item.get("character_hint") or "Unknown" for item in inv_lines)
print("\nCharacter Distribution:")
for c, count in chars.most_common(15):
    print(f"  {c}: {count}")

# Check length distribution of ja
lengths = [len(item["ja"]) for item in inv_lines]
print(f"\nJA Length: min={min(lengths)}, max={max(lengths)}, avg={sum(lengths)/len(lengths):.1f}")
