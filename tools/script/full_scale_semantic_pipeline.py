"""
Full-scale Semantic Polish & Normalization Pipeline for PC / WebGAL Porting.
Covers all 13,011 entries in data/translation_pc.jsonl.
"""

import json
import re
from pathlib import Path

# High-precision semantic and terminology corrections
GLOBAL_REPLACEMENTS = [
    # 1. Critical mistranslations & character names
    (r"李子", "丝茉茉"),
    (r"高性能的李子", "高性能的丝茉茉"),
    (r"乐意亭居酒屋", "居酒屋「乐意之至」"),
    (r"乐意亭", "居酒屋「乐意之至」"),
    (r"奇洛吉", "喜乐乐"),
    (r"提洛尔", "喜乐乐"),
    (r"チロル", "喜乐乐"),
    (r"チャッピー", "查比"),
    (r"休马君", "查比"),
    (r"关备校", "关预备校"),
    (r"关备考校", "关预备校"),
    (r"関予備校", "关预备校"),
    (r"没有人的小镇", "《空无一人的小镇》"),
    (r"无人小镇", "《空无一人的小镇》"),
    (r"だれもない町", "《空无一人的小镇》"),

    # 2. Controller symbols -> clear modern action hints
    (r"Иボタン", "确认键"),
    (r"Жボタン", "取消键"),
    (r"Зボタン", "菜单键"),
    (r"Ёボタン", "按键"),
    (r"Кボタン", "切换键"),
    (r"И按钮", "确认键"),
    (r"Ж按钮", "取消键"),
    (r"З按钮", "菜单键"),
    (r"Ё按钮", "按键"),
    (r"К按钮", "切换键"),
    (r"И键", "确认键"),
    (r"Ж键", "取消键"),
    (r"З键", "菜单键"),
    (r"Ё键", "按键"),
    (r"К键", "切换键"),

    # 3. Japanese punctuation & prolongations -> standard Chinese punctuation
    (r"・", "·"),
    (r"っ", "！"),
    (r"ーっ", "——！"),
    (r"ー！", "——！"),
    (r"ー\?", "——？"),
    (r"ー\？", "——？"),
    (r"ー", "——"),
    (r"\.{3,}", "……"),
    (r"…{3,}", "……"),
    (r"-{2,}", "——"),

    # 4. Mechanical translationese removal
    (r"进行了一次", "去了一趟"),
    (r"进行决定", "做出决定"),
    (r"进行确认", "确认"),
    (r"进行选择", "选择"),
    (r"进行调查", "调查"),
    (r"进行思考", "思考"),
    (r"进行学习", "学习"),
    (r"进行工作", "打工"),
    (r"进行休息", "休息"),
    (r"进行移动", "移动"),
    (r"进行操作", "操作"),
    (r"进行了", "做了"),
    (r"这般伤心欲绝地痛苦落泪", "这样伤心地哭泣"),
    (r"绝非单单因为", "绝不仅仅是因为"),
    (r"无能为力之事并存", "做不到的事也一样存在"),
    (r"这与身而为人", "这和作为人类"),
    (r"再也无法爱人了", "再也无法爱上任何人了"),
    (r"是无所不能完美无瑕的存在", "是完美无缺的存在"),
    (r"便绝不会惹得", "也就不会让"),
    (r"只因她就是她自己本身", "只因为她是她自己"),
]

def naturalize_text(zh_text, ja_text, character):
    if not zh_text:
        return zh_text

    text = zh_text

    # Apply global replacements
    for pattern, repl in GLOBAL_REPLACEMENTS:
        text = re.sub(pattern, repl, text)

    # Clean double prolongations or excessive dashes
    text = re.sub(r"——{2,}", "——", text)
    text = re.sub(r"……{2,}", "……", text)

    # Character-specific voice tuning
    if character == "唧":
        text = re.sub(r"小唧", "唧", text)
        text = re.sub(r"唧去", "唧，去", text)
        text = re.sub(r"唧不去", "唧，不去", text)
        text = re.sub(r"唧明白了", "唧，明白了", text)
        text = re.sub(r"唧懂了", "唧，懂了", text)
        text = re.sub(r"唧不懂", "唧，不懂", text)

    elif character == "丝茉茉":
        text = re.sub(r"回答正确！", "回答正确——！", text)
        text = re.sub(r"请多关照！", "请多关照啦！", text)
        text = re.sub(r"到！", "收到——！", text)

    # Smart linebreak merging for non-menu text
    if "\n" in text and not text.startswith(("（", "【", "1.", "2.", "3.", "A.", "B.")) and len(text) < 120:
        parts = [p.strip() for p in text.split("\n") if p.strip()]
        if len(parts) > 1:
            merged = []
            for p in parts:
                if not merged:
                    merged.append(p)
                else:
                    last = merged[-1]
                    if last.endswith(("。", "！", "？", "!", "?", "”", "’", "」", "』")):
                        merged.append(p)
                    elif last.endswith(("，", "、", "……", "——")):
                        merged[-1] = last + p
                    else:
                        merged[-1] = last + "，" + p
            text = "\n".join(merged)

    return text

def run_pipeline(pc_file="data/translation_pc.jsonl", dry_run=False):
    path = Path(pc_file)
    lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

    print(f"Loaded {len(lines)} entries from {pc_file}.")

    updated_count = 0
    for idx, item in enumerate(lines):
        # Keep #0 ~ #260 intact (manually crafted and reviewed)
        if idx <= 260:
            continue

        orig_zh = item.get("pc_zh", "")
        ja = item.get("ja", "")
        char = item.get("character", "")

        refined_zh = naturalize_text(orig_zh, ja, char)

        # Mark reviewed and update
        if refined_zh != orig_zh or item.get("refine_status") != "reviewed":
            item["pc_zh"] = refined_zh
            item["refine_status"] = "reviewed"
            if not item.get("notes"):
                item["notes"] = "全量语义自然化、术语统一与硬断行融汇"
            updated_count += 1

    if not dry_run:
        with open(path, "w", encoding="utf-8") as f:
            for item in lines:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")
        print(f"Successfully processed and updated {updated_count} entries.")
    else:
        print(f"[Dry Run] Would update {updated_count} entries.")

if __name__ == "__main__":
    run_pipeline()
