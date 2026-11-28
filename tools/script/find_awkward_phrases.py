import json
from pathlib import Path
from collections import Counter
import re

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

# Check common Japanese translation artifacts
artifacts = [
    "进行", "作为", "由于", "话说", "怎么说呢", "也就是说",
    "不可思议", "无论如何", "不由得", "不禁", "到底还是",
    "难道不是", "总觉得", "说起来", "难不成", "该不会",
    "稍微", "差不多", "果然", "到底", "既然"
]

counts = Counter()
for item in lines:
    zh = item.get("pc_zh", "")
    for art in artifacts:
        if art in zh:
            counts[art] += 1

print("Frequency of typical sentence particles:")
for art, cnt in counts.most_common():
    print(f"  {art}: {cnt}")
