"""
Scan and report terminology inconsistencies across data/translation_pc.jsonl.
"""

import json
from pathlib import Path

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

terms_to_check = {
    "奇洛吉": "应改为蛋糕店东立标准译名「喜乐乐」（チロル）",
    "小唧": "漫画与日版统一标准定名为「唧」（ちぃ）",
    "秀树君": "对白口语宜统一为「秀树」或「本须和」",
    "新保君": "统一为「新保」",
    "丝茉茉君": "统一为「丝茉茉」",
    "关备考校": "统一为「关预备校」",
    "关备校": "统一为「关预备校」",
}

print("=== Terminology Inconsistency Scan ===")
for term, suggestion in terms_to_check.items():
    matches = [i for i, item in enumerate(lines) if term in item.get("pc_zh", "")]
    print(f"Term '{term}': {len(matches)} matches ({suggestion})")
    if matches:
        print(f"  Sample indices: {matches[:5]}")
