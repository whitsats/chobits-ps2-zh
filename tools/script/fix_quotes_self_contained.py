"""
Fix 6 cross-slot quotation entries to self-contained quotation marks.
"""

import json
from pathlib import Path

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

fixes = {
    7216: "「独家猛料！」",
    7217: "「人气偶像休马君与自来也姐妹（姐）爱之过夜旅行！！」——据说封面上是这么写的。",
    7452: "那么就拿着这个篮子，在门外像这样吆喝：\n「现在喜乐乐正举行开店五周年纪念展销活动！」",
    7453: "「凡购买点心的顾客均可获赠精美礼品一份！」\n你能像这样喊吗？",
    7455: "「现在喜乐乐开店五周年，正举办纪念展销活动！」",
    7456: "「凡购买点心的顾客均可获赠精美礼品一份！」\n唧明白了。"
}

for idx, text in fixes.items():
    lines[idx]["pc_zh"] = text
    lines[idx]["notes"] = "单条独立闭合引文，适配现代引擎Backlog与回看"

with open(path, "w", encoding="utf-8") as f:
    for item in lines:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")

print("Fixed 6 cross-slot quotes successfully.")
