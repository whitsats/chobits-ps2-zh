import json
from pathlib import Path

inv_file = Path("local/script/translation-inventory.jsonl")
upstream_file = Path("local/upstream/sam8457-bbb336f/tran_script.json")
trans_file = Path("data/translation.jsonl")

id_to_upstream = {}
upstream_to_id = {}
with inv_file.open(encoding="utf-8") as f:
    for line in f:
        item = json.loads(line)
        u_id = int(item["upstream_id"])
        id_to_upstream[item["id"]] = u_id
        upstream_to_id[u_id] = item["id"]

translated_ids = set()
with trans_file.open(encoding="utf-8") as f:
    for line in f:
        item = json.loads(line)
        if item["id"] in id_to_upstream:
            translated_ids.add(id_to_upstream[item["id"]])

with upstream_file.open(encoding="utf-8") as f:
    upstream_data = json.load(f)

remaining = [int(k) for k in upstream_data.keys() if int(k) not in translated_ids]
print(f"Total entries: {len(upstream_data)}")
print(f"Translated: {len(translated_ids)}")
print(f"Remaining: {len(remaining)} (from {min(remaining)} to {max(remaining)})")

# Analyze repeated Japanese text
orig_to_ids = {}
for u_id in remaining:
    orig = upstream_data[str(u_id)]["orig"]
    orig_to_ids.setdefault(orig, []).append(u_id)

print(f"Unique Japanese texts in remaining: {len(orig_to_ids)}")

# Check if any text in remaining was ALREADY translated in the first 3901 items
already_translated_map = {}
with trans_file.open(encoding="utf-8") as f:
    for line in f:
        item = json.loads(line)
        u_id = id_to_upstream.get(item["id"])
        if u_id is not None and str(u_id) in upstream_data:
            orig = upstream_data[str(u_id)]["orig"]
            zh = item.get("ps2_short") or item.get("zh_hans")
            if orig not in already_translated_map:
                already_translated_map[orig] = zh

can_reuse = sum(1 for orig in orig_to_ids if orig in already_translated_map)
reused_slots = sum(len(orig_to_ids[orig]) for orig in orig_to_ids if orig in already_translated_map)
print(f"Can reuse translation directly for: {reused_slots} slots across {can_reuse} unique texts!")
