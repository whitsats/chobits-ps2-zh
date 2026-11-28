"""Finalize PS2 and shared PC translations for clean release closure.

Applies verified ELF slot errata (0x1e6ba0 and 0x1e6c40), eliminates
disallowed Japanese kana/marks while respecting strict per-line PS2 byte
budgets, unifies glossary terms across translation.jsonl and
translation_pc.jsonl, and marks translation_status as reviewed.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from tools.disc.manifest import SECTOR_SIZE, read_at
from tools.script.extract import ELF_PATH

ROOT = Path(__file__).resolve().parents[2]
TRANS_PATH = ROOT / "data/translation.jsonl"
PC_PATH = ROOT / "data/translation_pc.jsonl"
MANIFEST_PATH = ROOT / "local/disc/manifest.json"
JP_ISO_PATH = ROOT / "local/disc/SLPM-65255-JP.iso"

TERM_FIXES = (
    ("吉玛", "齐玛"),
    ("季马", "齐玛"),
    ("齐洛尔", "喜乐乐"),
    ("蒂罗尔", "喜乐乐"),
    ("休马", "查比"),
)

PS2_SPECIFIC = {
    "SLPM_652.55:0012db81-0012db89": "诶诶！！",
    "SLPM_652.55:00154fe2-00154fea": "唧！",
    "SLPM_652.55:00155a58-00155a60": "唧！",
    "SLPM_652.55:00155bca-00155bd2": "唧！",
    "SLPM_652.55:0015858a-00158592": "唧！",
    "SLPM_652.55:001dfd6b-001dfd7d": "保存完毕。",
    "SLPM_652.55:0011adf9-0011ae37": "结果，这天的充电费\n≪２１４５０元≫，\n全付给了日比谷小姐。",
}


def load_elf_bytes() -> bytes:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    entry = next(item for item in manifest["iso9660"]["files"] if item["path"] == ELF_PATH)
    with JP_ISO_PATH.open("rb") as fh:
        return read_at(fh, entry["lba"] * SECTOR_SIZE, entry["size"])


def normalize_ps2_text(text: str, orig_bytes: bytes) -> str:
    for old, new in TERM_FIXES:
        text = text.replace(old, new)
    text = text.replace("・", "·")
    if "ー" not in text:
        return text
    orig_lines = orig_bytes.split(b"\x0a")
    new_lines = text.split("\n")
    if len(orig_lines) != len(new_lines):
        return text.replace("ー", "～")
    fixed_lines = []
    for old_line, new_line in zip(orig_lines, new_lines, strict=True):
        if "ー" not in new_line:
            fixed_lines.append(new_line)
            continue
        emdash = new_line.replace("ー", "——")
        if 2 * len(emdash) <= len(old_line):
            fixed_lines.append(emdash)
        else:
            fixed_lines.append(new_line.replace("ー", "～"))
    return "\n".join(fixed_lines)


def main() -> None:
    elf = load_elf_bytes()
    rows = [json.loads(line) for line in TRANS_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]

    updated_rows = []
    has_7match = any(row["id"] == "SLPM_652.55:001e6c40-001e6c7f" for row in rows)
    for row in rows:
        if row["id"] == "SLPM_652.55:001e6ba2-001e6bcf":
            start, end = 0x1E6BA0, 0x1E6BCF
            row = {
                **row,
                "id": f"{ELF_PATH}:{start:08x}-{end:08x}",
                "source_sha256": hashlib.sha256(elf[start:end]).hexdigest(),
                "zh_hans": "太棒了！\n４连消除奖励\u3000１００元！",
                "ps2_short": None,
            }
        start, end = (int(x, 16) for x in row["id"].split(":")[1].split("-"))
        orig_bytes = elf[start:end]

        if row["id"] in PS2_SPECIFIC:
            target = PS2_SPECIFIC[row["id"]]
            if row.get("ps2_short"):
                row["ps2_short"] = target
            else:
                row["zh_hans"] = target
        else:
            if row.get("ps2_short"):
                row["ps2_short"] = normalize_ps2_text(row["ps2_short"], orig_bytes)
            if row.get("zh_hans"):
                row["zh_hans"] = normalize_ps2_text(row["zh_hans"], orig_bytes)

        row["translation_status"] = "reviewed"
        updated_rows.append(row)

        if not has_7match and row["id"] == "SLPM_652.55:001e6c00-001e6c39":
            s7, e7 = 0x1E6C40, 0x1E6C7F
            updated_rows.append({
                "id": f"{ELF_PATH}:{s7:08x}-{e7:08x}",
                "upstream_id": "local_1e6c40",
                "source_sha256": hashlib.sha256(elf[s7:e7]).hexdigest(),
                "character_hint": "System",
                "translation_status": "reviewed",
                "zh_hans": "哇啊！简直难以置信！\n７连消除奖励\u3000３０００元！",
                "ps2_short": None,
            })
            has_7match = True

    TRANS_PATH.write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in updated_rows),
        encoding="utf-8",
        newline="\n",
    )

    ps2_by_id = {row["id"]: (row.get("ps2_short") or row["zh_hans"]) for row in updated_rows}
    pc_rows = [json.loads(line) for line in PC_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]
    for row in pc_rows:
        pc_zh = row.get("pc_zh") or ""
        for old, new in (*TERM_FIXES, ("乐意轩", "乐意之至"), ("保存完毕。、", "保存完毕。"), ("唧！。", "唧！")):
            pc_zh = pc_zh.replace(old, new)
        row["pc_zh"] = pc_zh
        if row["id"] in ps2_by_id:
            row["ps2_zh"] = ps2_by_id[row["id"]]
    PC_PATH.write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in pc_rows),
        encoding="utf-8",
        newline="\n",
    )
    print(f"Finalized {len(updated_rows)} PS2 records and {len(pc_rows)} PC records.")


if __name__ == "__main__":
    main()
