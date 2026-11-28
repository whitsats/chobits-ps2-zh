import json
from pathlib import Path

inv_path = Path("local/script/translation-inventory.jsonl")
up_path = Path("local/upstream/sam8457-bbb336f/tran_script.json")

with inv_path.open(encoding="utf-8") as f:
    inv = [json.loads(line) for line in f]

with up_path.open(encoding="utf-8") as f:
    up = json.load(f)

with open("local/tmp/dump_1501_1800_exact.txt", "w", encoding="utf-8") as out:
    for idx in range(1501, 1801):
        item = inv[idx]
        uid = item["upstream_id"]
        u = up.get(uid, {})
        orig_ja = item.get("ja") or ""
        en = u.get("tran") or ""
        caps = [len(l.encode("shift_jis")) // 2 for l in orig_ja.split("\n")]
        ch = item.get("character_hint") or "None"
        out.write(f"#{idx} [{ch}] caps={caps}\n")
        out.write(f"  JA: {repr(orig_ja)}\n")
        out.write(f"  EN: {repr(en)}\n")

print("Dumped 1501-1800 exact to local/tmp/dump_1501_1800_exact.txt")
