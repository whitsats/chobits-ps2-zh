"""
Initialize data/translation_pc.jsonl from translation-inventory.jsonl and data/translation.jsonl.
This creates the PC-optimized translation baseline.
"""

import json
from pathlib import Path

def init_pc_translation():
    inv_file = Path("local/script/translation-inventory.jsonl")
    trans_file = Path("data/translation.jsonl")
    out_file = Path("data/translation_pc.jsonl")

    inv_lines = [json.loads(l) for l in inv_file.read_text(encoding="utf-8").splitlines() if l.strip()]
    trans_lines = [json.loads(l) for l in trans_file.read_text(encoding="utf-8").splitlines() if l.strip()]

    print(f"Loaded {len(inv_lines)} inventory items, {len(trans_lines)} translation items.")
    assert len(inv_lines) == len(trans_lines), "Mismatched line count!"

    # Character mapping normalization
    char_map = {
        "Hideki": "本须和秀树",
        "Chi": "唧",
        "Shinbo": "新保弘",
        "Sumomo": "丝茉茉",
        "Minoru": "国分寺稔",
        "Yuzuki": "柚姬",
        "Takako": "清水多香子",
        "Yumi": "大村裕美",
        "Chitose": "日比谷千岁",
        "Freya": "芙蕾雅",
        "Hiroyasu": "植田弘康",
        "Kotoko": "琴子",
        "Hidden/Unknown": None,
        "None": None,
        "": None
    }

    out_records = []
    for i in range(len(inv_lines)):
        inv = inv_lines[i]
        tra = trans_lines[i]

        raw_char = inv.get("character_hint")
        character = char_map.get(raw_char, raw_char) if raw_char else None

        ps2_zh = tra.get("ps2_short") or tra.get("zh_hans") or ""
        
        # Default pc_zh from ps2_zh (without artificial hard breaks when suitable)
        pc_zh = tra.get("zh_hans") or ps2_zh

        record = {
            "id": inv["id"],
            "upstream_id": int(inv.get("upstream_id", i)),
            "character": character,
            "ja": inv["ja"],
            "ps2_zh": ps2_zh,
            "pc_zh": pc_zh,
            "refine_status": "draft",
            "notes": None
        }
        out_records.append(record)

    with open(out_file, "w", encoding="utf-8") as f:
        for r in out_records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    print(f"Successfully initialized {len(out_records)} entries to {out_file}.")

if __name__ == "__main__":
    init_pc_translation()
