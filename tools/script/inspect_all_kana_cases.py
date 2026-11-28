import json
from pathlib import Path
import re

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

kana_pattern = re.compile(r"[\u3040-\u309F\u30A0-\u30FF]")

real_kana = []
for i, item in enumerate(lines):
    zh = item.get("pc_zh", "")
    # ignore katakana middle dot
    cleaned = zh.replace("・", "")
    matches = kana_pattern.findall(cleaned)
    if matches:
        real_kana.append((i, item["id"], "".join(matches), zh, item["ja"]))

print(f"Entries with real Kana (excluding middle dot): {len(real_kana)}")
for idx, text_id, kanas, zh, ja in real_kana:
    print(f"#{idx} ({text_id}) Kana: '{kanas}'")
    print(f"  ZH: {zh}")
    print(f"  JA: {ja}")
