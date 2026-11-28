import json
import sys
from pathlib import Path

def inspect_range(start_idx, end_idx):
    inv_file = Path("local/script/translation-inventory.jsonl")
    trans_file = Path("data/translation.jsonl")

    inv_lines = [json.loads(l) for l in inv_file.read_text(encoding="utf-8").splitlines() if l.strip()]
    trans_lines = [json.loads(l) for l in trans_file.read_text(encoding="utf-8").splitlines() if l.strip()]

    for i in range(start_idx, min(end_idx, len(inv_lines))):
        inv = inv_lines[i]
        tra = trans_lines[i]
        ps2 = tra.get("ps2_short") or tra.get("zh_hans")
        char = inv.get("character_hint") or "None"
        print(f"=== #{i} (ID: {inv['id']}, Char: {char}) ===")
        print("JA:\n" + inv["ja"])
        print("PS2:\n" + ps2)
        print()

if __name__ == "__main__":
    start = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    end = int(sys.argv[2]) if len(sys.argv) > 2 else start + 10
    inspect_range(start, end)
