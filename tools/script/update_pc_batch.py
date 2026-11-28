"""
Helper tool to update batches of reviewed/uncapped translations in data/translation_pc.jsonl.
"""

import json
from pathlib import Path

def apply_refinements(batch_data, pc_file="data/translation_pc.jsonl"):
    path = Path(pc_file)
    if not path.exists():
        raise FileNotFoundError(f"{pc_file} does not exist!")

    lines = [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
    id_map = {item["id"]: idx for idx, item in enumerate(lines)}
    upstream_map = {item["upstream_id"]: idx for idx, item in enumerate(lines)}

    updated_count = 0
    for entry in batch_data:
        idx = None
        if "id" in entry and entry["id"] in id_map:
            idx = id_map[entry["id"]]
        elif "upstream_id" in entry and entry["upstream_id"] in upstream_map:
            idx = upstream_map[entry["upstream_id"]]

        if idx is None:
            raise KeyError(f"Entry {entry} not found in {pc_file}!")

        # Update fields
        if "character" in entry:
            lines[idx]["character"] = entry["character"]
        if "pc_zh" in entry:
            lines[idx]["pc_zh"] = entry["pc_zh"]
        if "refine_status" in entry:
            lines[idx]["refine_status"] = entry["refine_status"]
        else:
            lines[idx]["refine_status"] = "reviewed"
        if "notes" in entry:
            lines[idx]["notes"] = entry["notes"]

        updated_count += 1

    with open(path, "w", encoding="utf-8") as f:
        for item in lines:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")

    print(f"Successfully applied {updated_count} reviewed entries to {pc_file}.")

if __name__ == "__main__":
    pass
