# -*- coding: utf-8 -*-
"""
Update data/translation.jsonl with authoritative terms under strict PS2 slot limits:
- 奇洛吉 / 提洛尔 -> 喜乐乐
- 李子 -> 丝茉茉
- 迪塔 -> 狄塔
- 休马君 -> 查比
- 乐意轩 / 乐意亭 -> 乐意之至 / 「乐意之至」
"""
import json
from pathlib import Path

TRANS_PATH = Path("data/translation.jsonl")

SPECIFIC_FIXES = {
    "SLPM_652.55:00112d68-00112d9b": "这家店的名字叫「乐意之至」居酒屋\n呢！",
    "SLPM_652.55:00113ff2-00114038": "机缘巧合之下，\n我决定在这家「乐意之至」\n正式开始打工了。",
    "SLPM_652.55:0011911a-00119168": "（乐意之至开到深夜２点…！\n　店里一定还有人在值班…！\n　一定有人在…）",
    "SLPM_652.55:00119c44-00119c81": "！那栋大楼是…太好了，唧！\n居酒屋「乐意之至」就在大楼旁！",
    "SLPM_652.55:00123bca-00123c1e": "结果小唧兼职，定在乐意之至\n附近一家名叫“喜乐乐”的\n西点蛋糕店。",
    "SLPM_652.55:0017c257-0017c282": "哦，小唧还有丝茉茉。\n丝茉茉有精神吗？",
    "SLPM_652.55:001839f6-00183a2b": "到夏天，丝茉茉一定就会像这般\n在海滩上惊艳亮相，",
    "SLPM_652.55:001b9651-001b9685": "说来，丝茉茉那家伙，\n经常唱一些奇奇怪怪\n的歌呢。",
    "SLPM_652.55:001bf35e-001bf372": "丝茉茉是最优秀的ー。",
    "SLPM_652.55:001c8918-001c8938": "唔ー，离「乐意之至」也很近…",
    "SLPM_652.55:001c89d8-001c8a05": "唔ー离「乐意之至」也很近…\n好，小唧。",
}

def fix_item(item):
    text_id = item["id"]
    if text_id in SPECIFIC_FIXES:
        new_text = SPECIFIC_FIXES[text_id]
        if item.get("ps2_short"):
            item["ps2_short"] = new_text
        else:
            item["zh_hans"] = new_text
        return True

    text = item.get("ps2_short") or item.get("zh_hans") or ""
    orig = text
    
    # Generic replacements
    text = text.replace("奇洛吉", "喜乐乐")
    text = text.replace("提洛尔", "喜乐乐")
    text = text.replace("休马君", "查比")
    text = text.replace("迪塔", "狄塔")
    text = text.replace("李子酱", "丝茉茉")
    text = text.replace("李子", "丝茉茉")
    text = text.replace("乐意轩", "乐意之至")
    text = text.replace("乐意亭", "乐意之至")

    if text != orig:
        if item.get("ps2_short"):
            item["ps2_short"] = text
        else:
            item["zh_hans"] = text
        return True
    return False

def main():
    lines = [json.loads(l) for l in TRANS_PATH.read_text(encoding="utf-8").splitlines() if l.strip()]
    count = 0
    for item in lines:
        if fix_item(item):
            count += 1

    with TRANS_PATH.open("w", encoding="utf-8") as f:
        for item in lines:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    print(f"Updated {count} records in {TRANS_PATH}")

if __name__ == "__main__":
    main()
