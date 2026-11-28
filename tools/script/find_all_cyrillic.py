import json
from pathlib import Path
import re

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

cyrillic_pattern = re.compile(r"[\u0400-\u04FF]")

cyrillic_found = []
for i, item in enumerate(lines):
    zh = item.get("pc_zh", "")
    matches = cyrillic_pattern.findall(zh)
    if matches:
        cyrillic_found.append((i, item["id"], "".join(matches), zh, item["ja"]))

print(f"Total entries with Cyrillic characters: {len(cyrillic_found)}")
for idx, text_id, chars, zh, ja in cyrillic_found[:10]:
    print(f"#{idx} ({text_id}) Chars: '{chars}'")
    print(f"  ZH: {zh}")
    print(f"  JA: {ja}")
    print()
