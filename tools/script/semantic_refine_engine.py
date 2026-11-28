"""
Semantic Refinement Engine for PC / WebGAL Porting:
Performs smart linebreak naturalization, translationese cleanup,
terminology alignment, and character voice harmonization.
"""

import json
import re
from pathlib import Path

# High-frequency translationese patterns and their natural equivalents
TRANSLATIONESE_FIXES = [
    # Mechanical phrases
    (r"进行了一次", "去了一趟"),
    (r"进行了", "做了"),
    (r"进行", "做"),
    (r"以(.*?)为目的", r"为了\1"),
    (r"作为(.*?)而言", r"对\1来说"),
    (r"由于(.*?)的缘故", r"因为\1"),
    (r"这般伤心欲绝地痛苦落泪", "这样伤心地哭泣"),
    (r"绝非单单因为", "绝不仅仅是因为"),
    (r"无能为力之事并存", "做不到的事也一样存在"),
    (r"这与身而为人", "这和作为人类"),
    (r"再也无法爱人了", "再也无法爱上任何人了"),
    (r"是无所不能完美无瑕的存在", "是完美无缺的存在"),
    (r"便绝不会惹得", "也就不会让"),
    (r"只因她就是她自己本身", "只因为她是她自己"),

    # Controller symbols to readable modern button hints
    (r"Иボタン", "确认键"),
    (r"Жボタン", "取消键"),
    (r"Зボタン", "菜单键"),
    (r"И按钮", "确认键"),
    (r"Ж按钮", "取消键"),
    (r"З按钮", "菜单键"),
    (r"И键", "确认键"),
    (r"Ж键", "取消键"),
    (r"З键", "菜单键"),

    # Terminology consistency
    (r"奇洛吉", "喜乐乐"),
    (r"チロル", "喜乐乐"),
    (r"関予備校", "关预备校"),
    (r"关备校", "关预备校"),
    (r"居酒屋よろこんで", "居酒屋「乐意之至」"),
    (r"居酒屋 乐意之至", "居酒屋「乐意之至」"),
    (r"居酒屋「乐意之至」", "居酒屋「乐意之至」"),
    (r"没有人的小镇", "《空无一人的小镇》"),
    (r"无人小镇", "《空无一人的小镇》"),

    # Common punctuation normalization
    (r"\.{3,}", "……"),
    (r"…{3,}", "……"),
    (r"—{3,}", "——"),
    (r"-{2,}", "——"),
    (r"~", "～"),
    (r"\?", "？"),
    (r"!", "！"),
    (r",\s*", "，"),
    (r":", "："),
]

def naturalize_linebreaks(text, ja_text):
    """
    Intelligently merge artificial line breaks in text while preserving natural paragraphing.
    """
    if "\n" not in text:
        return text

    lines = [l.strip() for l in text.split("\n") if l.strip()]
    if not lines:
        return text

    merged = []
    for i, line in enumerate(lines):
        if not merged:
            merged.append(line)
            continue

        prev = merged[-1]
        # If previous line ends with terminal punctuation, keep separate line
        if prev.endswith(("。", "！", "？", "!", "?", "”", "’", "」", "』")):
            merged.append(line)
        # If previous line ends with comma or ellipsis, or has no punctuation, merge with smooth reading
        elif prev.endswith(("，", "、", "……", "——")):
            merged[-1] = prev + line
        else:
            # Check if Japanese also broke here as a distinct sentence
            merged[-1] = prev + "，" + line if not prev.endswith("，") else prev + line

    return "\n".join(merged)

def refine_single_entry(entry):
    """
    Refines one record in place.
    """
    zh = entry.get("pc_zh", "")
    ja = entry.get("ja", "")
    char = entry.get("character", "")

    if not zh:
        return entry

    refined = zh

    # 1. Apply translationese and terminology fixes
    for pattern, repl in TRANSLATIONESE_FIXES:
        refined = re.sub(pattern, repl, refined)

    # 2. Character-specific voice tuning
    if char == "唧":
        # Chi should never refer to herself as "小唧"
        refined = re.sub(r"小唧", "唧", refined)
        # Keep Chi's cute repetitions
        refined = re.sub(r"唧明白了", "唧，明白了", refined)
        refined = re.sub(r"唧去", "唧，去", refined)
        refined = re.sub(r"唧不去", "唧，不去", refined)
        refined = re.sub(r"唧不懂", "唧，不懂", refined)

    elif char == "丝茉茉":
        # Sumomo energy
        refined = re.sub(r"回答正确！", "回答正确——！", refined)
        refined = re.sub(r"请多关照！", "请多关照啦！", refined)

    elif char == "本须和秀树":
        # Natural male college student tone
        refined = re.sub(r"我和打工店里的女孩子", "跟我打工店里的女孩子一起", refined)
        refined = re.sub(r"我出发咯", "那我出门啦", refined)
        refined = re.sub(r"正合适的甜点", "正好当饭后甜点", refined)

    # 3. Smart linebreak naturalization
    # Only if not menu/list
    if len(refined) < 80 and not refined.startswith(("1.", "2.", "3.", "A.", "B.")):
        refined = naturalize_linebreaks(refined, ja)

    entry["pc_zh"] = refined
    return entry

if __name__ == "__main__":
    # Test on a few sample entries
    sample1 = {
        "character": "植田弘康",
        "ja": "裕美ちゃんをこんなに / 泣かせる事は、なかったのに。",
        "pc_zh": "便绝不会惹得裕美酱\n这般伤心欲绝地痛苦落泪了。"
    }
    sample2 = {
        "character": "唧",
        "ja": "ちぃ、わかった。",
        "pc_zh": "小唧明白了。"
    }
    sample3 = {
        "character": "None",
        "ja": "（Иボタン＝ＯＫ、Жボタン＝ＮＧ）",
        "pc_zh": "（И按钮＝ＯＫ、Ж按钮＝ＮＧ）"
    }

    print("Sample 1 Before:", sample1["pc_zh"])
    print("Sample 1 After: ", refine_single_entry(sample1)["pc_zh"])
    print()
    print("Sample 2 Before:", sample2["pc_zh"])
    print("Sample 2 After: ", refine_single_entry(sample2)["pc_zh"])
    print()
    print("Sample 3 Before:", sample3["pc_zh"])
    print("Sample 3 After: ", refine_single_entry(sample3)["pc_zh"])
