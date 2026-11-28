"""Validate line break consistency and per-line byte/character budgets for PS2 translations."""

import json
from pathlib import Path

def validate_translation_record(record, orig_ja):
    """
    Check if a translation record matches the original Japanese slot constraints.
    Returns: (is_valid, list_of_errors)
    """
    text_id = record.get("id")
    zh_hans = record.get("zh_hans")
    ps2_short = record.get("ps2_short")
    
    if not zh_hans and not ps2_short:
        return False, ["Both zh_hans and ps2_short are empty"]
    
    chinese = ps2_short or zh_hans
    
    # Check illegal control chars
    for char in chinese:
        if ord(char) < 32 and char != "\n":
            return False, [f"Illegal control char 0x{ord(char):02x}"]
            
    old_lines = orig_ja.split("\n")
    new_lines = chinese.split("\n")
    
    if len(old_lines) != len(new_lines):
        return False, [f"Line count mismatch: orig has {len(old_lines)} lines, translation has {len(new_lines)} lines"]
        
    errors = []
    for idx, (old_line, new_line) in enumerate(zip(old_lines, new_lines), 1):
        try:
            old_bytes = old_line.encode("shift_jis")
        except UnicodeEncodeError:
            old_bytes = old_line.encode("utf-8") # fallback
            
        cap_chars = len(old_bytes) // 2
        cur_chars = len(new_line)
        if cur_chars > cap_chars:
            errors.append(f"Line {idx} overflow: capacity is {cap_chars} chars, got {cur_chars} chars ({new_line})")
            
    return len(errors) == 0, errors

if __name__ == "__main__":
    import sys
    trans_file = Path("data/translation.jsonl")
    inv_file = Path("local/script/translation-inventory.jsonl")
    
    inv = {}
    for l in inv_file.read_text(encoding="utf-8").splitlines():
        if not l.strip(): continue
        item = json.loads(l)
        key = item.get("id", item.get("index"))
        inv[key] = item

    lines = [json.loads(l) for l in trans_file.read_text(encoding="utf-8").splitlines() if l.strip()]
    
    total_checked = 0
    total_errors = 0
    space_errors = 0
    for r in lines:
        tid = r.get("id", r.get("index"))
        if tid not in inv:
            print(f"Unknown ID: {tid}")
            total_errors += 1
            continue
        ja = inv[tid]["ja"]
        if not ja:
            continue
        ok, errs = validate_translation_record(r, ja)
        total_checked += 1
        if not ok:
            total_errors += 1
            print(f"Error in {tid}: {errs}")
            
        zh = r.get("ps2_short") or r.get("zh_hans", "")
        if " " in zh:
            space_errors += 1
            print(f"Space error in {tid}: {repr(zh)}")
            
    print(f"Checked {total_checked} records, {total_errors} length errors, {space_errors} space errors found.")
