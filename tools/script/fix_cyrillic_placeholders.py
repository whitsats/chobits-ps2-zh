"""
Fix all remaining Cyrillic controller icons and UI placeholders in data/translation_pc.jsonl.
"""

import json
import re
from pathlib import Path

path = Path("data/translation_pc.jsonl")
lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]

fixed_count = 0

for item in lines:
    zh = item.get("pc_zh", "")
    orig = zh

    # 1. Memory card icon
    zh = zh.replace("记忆卡ЛМН", "记忆卡")
    zh = zh.replace("ЛМН", "")

    # 2. Cheer symbol
    zh = zh.replace("П呼！！", "欢呼！！")

    # 3. Action button pairs (Ё = Confirm, Ж = Cancel)
    # e.g. "Ё　购买　　Ж　放弃" -> "【确认】购买　　【取消】放弃"
    zh = re.sub(r"Ё\s*购买", "【确认】购买", zh)
    zh = re.sub(r"Ж\s*放弃", "【取消】放弃", zh)
    zh = re.sub(r"Ё\s*租借", "【确认】租借", zh)
    zh = re.sub(r"Ё\s*进行保存", "【确认】保存", zh)
    zh = re.sub(r"Ё\s*保存", "【确认】保存", zh)
    zh = re.sub(r"Ж\s*返回游戏", "【取消】返回游戏", zh)
    zh = re.sub(r"Ё\s*是", "【确认】是", zh)
    zh = re.sub(r"Ж\s*否", "【取消】否", zh)
    zh = re.sub(r"Ё\s*决定", "【确认】确定", zh)
    zh = re.sub(r"Ж\s*取消", "【取消】取消", zh)
    zh = re.sub(r"Ё\s*重试", "【确认】重试", zh)
    zh = re.sub(r"Ё键", "确认键", zh)
    zh = re.sub(r"按按键进行保存", "按确认键保存", zh)

    # 4. Single remaining button letters
    zh = re.sub(r"\bЁ\b", "【确认】", zh)
    zh = re.sub(r"\bЖ\b", "【取消】", zh)

    if zh != orig:
        item["pc_zh"] = zh
        item["notes"] = (item.get("notes") or "") + "；修复PS2控制图标与记忆卡占位"
        fixed_count += 1

with open(path, "w", encoding="utf-8") as f:
    for item in lines:
        f.write(json.dumps(item, ensure_ascii=False) + "\n")

print(f"Fixed controller/placeholder symbols in {fixed_count} entries.")
