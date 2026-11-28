import json
from pathlib import Path

inv_file = Path("local/script/translation-inventory.jsonl")
trans_file = Path("data/translation.jsonl")

inv_lines = [json.loads(l) for l in inv_file.read_text(encoding="utf-8").splitlines() if l.strip()]
trans_lines = [json.loads(l) for l in trans_file.read_text(encoding="utf-8").splitlines() if l.strip()]

print(f"Inventory entries: {len(inv_lines)}")
print(f"Translation entries: {len(trans_lines)}")

# Let's inspect items 0 to 15
for i in range(15):
    inv = inv_lines[i]
    tra = trans_lines[i]
    ps2 = tra.get("ps2_short") or tra.get("zh_hans")
    print(f"=== #{i} (ID: {inv['id']}, Char: {inv.get('character_hint')}) ===")
    print("JA:\n" + inv["ja"])
    print("PS2:\n" + ps2)
    print()
