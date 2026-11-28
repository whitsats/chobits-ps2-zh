import json
from pathlib import Path
import re

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

cyrillic_pattern = re.compile(r"[\u0400-\u04FF]")

for i, item in enumerate(lines):
    zh = item.get("pc_zh", "")
    matches = cyrillic_pattern.findall(zh)
    if matches:
        print(f"#{i} [{item.get('character')}] ({item['id']})")
        print(f"  JA: {repr(item['ja'])}")
        print(f"  ZH: {repr(zh)}")
