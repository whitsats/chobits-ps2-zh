import json
from pathlib import Path
from collections import Counter
import re

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

# Check Cyrillic or special button chars
special_chars = Counter()
for item in lines:
    for ch in item["pc_zh"]:
        if ord(ch) in [0x0418, 0x0416, 0x0417, 0x041a]: # И, Ж, З, К
            special_chars[ch] += 1

print("Special PS2 controller symbols found in pc_zh:")
for ch, cnt in special_chars.items():
    print(f"  '{ch}' (U+{ord(ch):04X}): {cnt}")
