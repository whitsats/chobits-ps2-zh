import json
from pathlib import Path
import re

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

# Match Hiragana and Katakana ranges
kana_pattern = re.compile(r"[\u3040-\u309F\u30A0-\u30FF]")

kana_matches = []
for i, item in enumerate(lines):
    zh = item.get("pc_zh", "")
    matches = kana_pattern.findall(zh)
    if matches:
        kana_matches.append((i, item["id"], "".join(matches), zh, item["ja"]))

print(f"Total entries with untranslated Kana: {len(kana_matches)}")
if kana_matches:
    print("\nFirst 15 entries with Kana:")
    for idx, text_id, kanas, zh, ja in kana_matches[:15]:
        print(f"#{idx} ({text_id}) Kana: '{kanas}'")
        print(f"  ZH: {zh}")
        print(f"  JA: {ja}")
