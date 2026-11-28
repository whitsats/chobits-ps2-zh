"""
Clean leading punctuation (such as '、', '，', '。') in data/translation_pc.jsonl.
"""

import json
import re
from pathlib import Path

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

cleaned_count = 0
for item in lines:
    zh = item.get("pc_zh", "")
    orig = zh

    # Strip leading commas, ideographic commas, dots, spaces
    zh = re.sub(r"^[、，,。\.\s]+", "", zh)
    # Also if multi-line, strip leading commas on internal lines
    lines_split = [re.sub(r"^[、，,。\.\s]+", "", l) for l in zh.split("\n")]
    zh = "\n".join(lines_split)

    if zh != orig:
        item["pc_zh"] = zh
        cleaned_count += 1

with open(path, "w", encoding="utf-8") as f:
    for item in lines:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")

print(f"Cleaned leading punctuation in {cleaned_count} entries.")
