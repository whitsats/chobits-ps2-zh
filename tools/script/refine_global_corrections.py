"""
Apply global terminology and quotation fixes across data/translation_pc.jsonl.
"""

import json
from pathlib import Path

def apply_global_corrections(pc_file="data/translation_pc.jsonl"):
    path = Path(pc_file)
    lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

    fixed_count = 0

    # Specific broken quote pairs
    quote_fixes = {
        7216: "「独家猛料！",
        7217: "人气偶像休马君与自来也姐妹（姐）爱之过夜旅行！！」据说——",
        7452: "那么就拿着这个篮子，在门外说：\n「现在喜乐乐正举行开店五周年纪念展销活动。",
        7453: "凡购买点心的顾客均可获赠精美礼品一份。」\n能像这样吆喝吗？",
        7455: "「现在喜乐乐开店五周年，正举办纪念展销活动。",
        7456: "凡购买点心的顾客均可获赠精美礼品一份。」\n唧明白了。"
    }

    for idx, new_text in quote_fixes.items():
        lines[idx]["pc_zh"] = new_text
        lines[idx]["notes"] = "修复跨行引号与蛋糕店术语（チロル->喜乐乐）"
        fixed_count += 1

    # Terminology replacements
    for i, item in enumerate(lines):
        text = item.get("pc_zh", "")
        changed = False

        # Tirol bakery: 奇洛吉 -> 喜乐乐
        if "奇洛吉" in text:
            text = text.replace("奇洛吉", "喜乐乐")
            changed = True

        # Chi self-reference: if character is Chi, change '小唧' to '唧'
        char = item.get("character")
        if char == "唧" and "小唧" in text:
            text = text.replace("小唧", "唧")
            changed = True

        if changed:
            item["pc_zh"] = text
            if not item.get("notes"):
                item["notes"] = "术语统一（喜乐乐 / 唧自称）"
            fixed_count += 1

    with open(path, "w", encoding="utf-8") as f:
        for item in lines:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    print(f"Global corrections complete. Updated {fixed_count} items in {pc_file}.")

if __name__ == "__main__":
    apply_global_corrections()
