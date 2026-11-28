# -*- coding: utf-8 -*-
"""
Fine-tuning and punctuation polishing script for data/translation_pc.jsonl.
1. Normalizes awkward combination punctuations (e.g. '…，', '……，', '…、', '……、') into standard ellipses.
2. Fixes Dita terminology ('迪塔' -> '狄塔') in lines 4401 and 4408 to align with entry 12855 and Tong Li Aizoban.
3. Unifies '图画书' -> '绘本' in lines 7603 and 7604.
4. Cleans up orphaned punctuation artifacts.
"""
import json
import re
from pathlib import Path

PC_FILE = Path("data/translation_pc.jsonl")

def polish_entry(item):
    text = item.get("pc_zh", "")
    if not text:
        return item, False

    orig = text

    # Specific ID fixes
    uid = item.get("upstream_id")
    if uid == 4401:
        text = "没什么，只是因为狄塔太可爱了……"
    elif uid == 4408:
        text = "抱歉啦……狄塔。我还想再多观察一下情况呢……"
    elif uid == 7603:
        text = "没、什么事都没有！\n小唧去看看绘本，好不好呢？"
    elif uid == 7604:
        text = "知道了。唧去看绘本了。"

    # Normalize awkward combined punctuations
    text = re.sub(r'…+，', '……', text)
    text = re.sub(r'…+、', '……', text)
    text = re.sub(r'，+…+', '……', text)
    text = re.sub(r'、+…+', '……', text)
    text = re.sub(r'…+。', '……', text)
    text = re.sub(r'。+…+', '……', text)

    # Clean double commas or double periods if any
    text = re.sub(r'，{2,}', '，', text)
    text = re.sub(r'。{2,}', '。', text)

    # Clean leading punctuation if line starts with comma or period
    # Note: Preserve single-character placeholder entries (e.g. text == "。")
    if len(text.strip()) > 1:
        text = re.sub(r'^[，,、\s]+', '', text)

    if text != orig:
        item["pc_zh"] = text
        return item, True
    return item, False

def main():
    lines = [json.loads(l) for l in PC_FILE.read_text(encoding="utf-8").splitlines() if l.strip()]
    changed = 0

    for i, item in enumerate(lines):
        item, modified = polish_entry(item)
        if modified:
            changed += 1

    with PC_FILE.open("w", encoding="utf-8") as f:
        for item in lines:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    print(f"Polished {changed} entries out of {len(lines)} in {PC_FILE}.")

if __name__ == "__main__":
    main()
